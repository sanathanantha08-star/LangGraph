# =========================================================
# INSTALL
# =========================================================
#
# pip install langgraph langchain langchain-core
# pip install langchain-cohere cohere python-dotenv
#
# =========================================================


# =========================================================
# IMPORTS
# =========================================================

import os

from typing import TypedDict, List

from dotenv import load_dotenv

from langgraph.graph import StateGraph, END

from langchain_core.messages import HumanMessage, SystemMessage

from langchain_cohere import ChatCohere


# =========================================================
# LOAD ENV
# =========================================================

load_dotenv()


# =========================================================
# LLM
# =========================================================

llm = ChatCohere(
    model="command-r-plus",
    temperature=0
)


# =========================================================
# GLOBAL STATE
# =========================================================

class AgentState(TypedDict):

    # user input
    user_query: str

    # planner output
    plan: List[str]

    # execution
    current_step_index: int
    current_step: str

    # react loop
    thought: str
    action: str
    action_input: str
    observation: str

    # scratchpad
    scratchpad: List[str]

    # completed tasks
    completed_steps: List[str]

    # final output
    final_answer: str


# =========================================================
# STUB TOOLS
# =========================================================

def search_flights(destination):

    print("\n[TOOL] search_flights called")

    return f"""
    Flights found to {destination}

    Airline: ANA
    Price: $620
    """


def search_hotels(destination):

    print("\n[TOOL] search_hotels called")

    return f"""
    Hotels found in {destination}

    Hotel: Sakura Inn
    Price: $450
    """


def generate_itinerary(destination):

    print("\n[TOOL] generate_itinerary called")

    return f"""
    Day 1 -> Tokyo
    Day 2 -> Kyoto
    Day 3 -> Osaka
    """


TOOLS = {
    "search_flights": search_flights,
    "search_hotels": search_hotels,
    "generate_itinerary": generate_itinerary
}


# =========================================================
# PLANNER NODE
# =========================================================

def planner_node(state: AgentState):

    print("\n========== PLANNER NODE ==========")

    query = state["user_query"]

    system_prompt = """
    You are a planning agent.

    Break the user request into small sequential tasks.

    Return ONLY numbered steps.

    Example:

    1. Find flights
    2. Find hotels
    3. Generate itinerary
    """

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=query)
    ])

    raw_plan = response.content

    print("\nLLM GENERATED PLAN:\n")
    print(raw_plan)

    # parse plan
    plan = []

    for line in raw_plan.split("\n"):

        line = line.strip()

        if "." in line:

            step = line.split(".", 1)[1].strip()

            if step:
                plan.append(step)

    return {
        "plan": plan,
        "current_step_index": 0,
        "completed_steps": [],
        "scratchpad": []
    }


# =========================================================
# EXECUTOR NODE
# =========================================================

def executor_node(state: AgentState):

    print("\n========== EXECUTOR NODE ==========")

    # current index
    step_index = state["current_step_index"]

    print(f"\nCurrent Step Index: {step_index}")

    print("\nFULL PLAN:")
    print(state["plan"])

    # pick ONE task from plan
    current_step = state["plan"][step_index]

    print(f"\nCURRENT TASK:")
    print(current_step)

    return {
        "current_step": current_step
    }


# =========================================================
# REACT THINK NODE
# =========================================================

def react_think_node(state: AgentState):

    print("\n========== REACT THINK NODE ==========")

    current_task = state["current_step"]

    scratchpad = "\n".join(state["scratchpad"])

    print("\nCURRENT TASK:")
    print(current_task)

    print("\nSCRATCHPAD:")
    print(scratchpad)

    system_prompt = """
    You are a ReAct agent.

    You must reason step-by-step.

    Available tools:
    - search_flights
    - search_hotels
    - generate_itinerary

    IMPORTANT:

    If enough information is gathered,
    return:

    Thought: task complete
    Action: finish
    Action Input: done

    OTHERWISE return:

    Thought: your reasoning
    Action: tool_name
    Action Input: input
    """

    user_prompt = f"""
    TASK:
    {current_task}

    PREVIOUS REASONING:
    {scratchpad}
    """

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt)
    ])

    output = response.content

    print("\nLLM RESPONSE:\n")
    print(output)

    thought = ""
    action = ""
    action_input = ""

    for line in output.split("\n"):

        if line.startswith("Thought:"):

            thought = line.replace(
                "Thought:",
                ""
            ).strip()

        elif line.startswith("Action:"):

            action = line.replace(
                "Action:",
                ""
            ).strip()

        elif line.startswith("Action Input:"):

            action_input = line.replace(
                "Action Input:",
                ""
            ).strip()

    return {
        "thought": thought,
        "action": action,
        "action_input": action_input
    }


# =========================================================
# TOOL NODE
# =========================================================

def tool_node(state: AgentState):

    print("\n========== TOOL NODE ==========")

    action = state["action"]

    action_input = state["action_input"]

    print(f"\nACTION: {action}")

    print(f"\nACTION INPUT: {action_input}")

    # if react loop finished
    if action == "finish":

        return {
            "observation": "Task completed"
        }

    # execute tool
    tool = TOOLS[action]

    result = tool(action_input)

    print("\nTOOL RESULT:\n")
    print(result)

    # update scratchpad
    scratchpad = state["scratchpad"]

    scratchpad.append(f"""
    Thought: {state['thought']}
    Action: {action}
    Observation: {result}
    """)

    return {
        "observation": result,
        "scratchpad": scratchpad
    }


# =========================================================
# REACT ROUTER
# =========================================================

def react_router(state: AgentState):

    print("\n========== REACT ROUTER ==========")

    action = state["action"]

    # continue loop?
    if action == "finish":

        print("\nREACT LOOP FINISHED")

        return "complete_step"

    else:

        print("\nCONTINUE REACT LOOP")

        return "tool"


# =========================================================
# COMPLETE STEP NODE
# =========================================================

def complete_step_node(state: AgentState):

    print("\n========== COMPLETE STEP NODE ==========")

    completed_steps = state["completed_steps"]

    completed_steps.append(f"""
    TASK:
    {state['current_step']}

    RESULT:
    {state['observation']}
    """)

    print("\nCOMPLETED TASK:")
    print(state["current_step"])

    # move to next step
    next_step = state["current_step_index"] + 1

    print(f"\nNEXT STEP INDEX: {next_step}")

    return {
        "completed_steps": completed_steps,
        "current_step_index": next_step,

        # reset scratchpad for next task
        "scratchpad": []
    }


# =========================================================
# PLAN ROUTER
# =========================================================

def plan_router(state: AgentState):

    print("\n========== PLAN ROUTER ==========")

    current_index = state["current_step_index"]

    total_steps = len(state["plan"])

    print(f"\nCURRENT INDEX: {current_index}")
    print(f"TOTAL STEPS: {total_steps}")

    # more tasks remaining?
    if current_index < total_steps:

        print("\nGO BACK TO EXECUTOR")

        return "executor"

    else:

        print("\nALL TASKS COMPLETED")

        return "final_answer"


# =========================================================
# FINAL ANSWER NODE
# =========================================================

def final_answer_node(state: AgentState):

    print("\n========== FINAL ANSWER NODE ==========")

    completed = "\n".join(state["completed_steps"])

    system_prompt = """
    Create a polished final response
    using the completed execution steps.
    """

    user_prompt = f"""
    USER REQUEST:
    {state['user_query']}

    COMPLETED TASKS:
    {completed}
    """

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt)
    ])

    return {
        "final_answer": response.content
    }


# =========================================================
# BUILD GRAPH
# =========================================================

builder = StateGraph(AgentState)


# =========================================================
# ADD NODES
# =========================================================

builder.add_node("planner", planner_node)

builder.add_node("executor", executor_node)

builder.add_node("react_think", react_think_node)

builder.add_node("tool", tool_node)

builder.add_node("complete_step", complete_step_node)

builder.add_node("final_answer", final_answer_node)


# =========================================================
# ENTRY
# =========================================================

builder.set_entry_point("planner")


# =========================================================
# FLOW
# =========================================================

builder.add_edge("planner", "executor")

builder.add_edge("executor", "react_think")


# =========================================================
# REACT LOOP
# =========================================================

builder.add_conditional_edges(
    "react_think",
    react_router,
    {
        "tool": "tool",
        "complete_step": "complete_step"
    }
)

# THIS CREATES THE LOOP
builder.add_edge("tool", "react_think")


# =========================================================
# PLAN EXECUTION LOOP
# =========================================================

builder.add_conditional_edges(
    "complete_step",
    plan_router,
    {
        "executor": "executor",
        "final_answer": "final_answer"
    }
)


# =========================================================
# END
# =========================================================

builder.add_edge("final_answer", END)


# =========================================================
# COMPILE
# =========================================================

graph = builder.compile()


# =========================================================
# RUN
# =========================================================

result = graph.invoke({
    "user_query": "Plan a 3-day Japan trip under $1500"
})


# =========================================================
# FINAL OUTPUT
# =========================================================

print("\n\n========================================")
print("FINAL ANSWER")
print("========================================\n")

print(result["final_answer"])