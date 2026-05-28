# =========================================================
# AI DEBUGGING SUPPORT AGENT
# REASON AND ACT WITH REFLEXION PATTERN
# =========================================================
from typing import TypedDict, Optional, List

from langgraph.graph import StateGraph, END

from langchain_cohere import ChatCohere

import os
import re

llm = ChatCohere(

    model="command-r-plus-08-2024",

    temperature=0
)

class DebugAgentState(TypedDict):
    user_issue:str
    scratchpad:List[str]#thought
    action: Optional[str] #tool selected
    action_input: Optional[str]#tool inputs
    observation: Optional[str]
    proposed_solution: Optional[str]
    solution_valid: Optional[bool]#for the reflexion node
    retyr_count: int #for the router node to exclate if max retries reached
    logs:List[str]#to keep track of the agent's reasoning and actions for debugging purposes
    final_response: Optional[str]#to store the final response to the user after validation


# =========================================================
# MOCK TOOLS
# =========================================================

# ---------------------------------------------------------
# TOOL 1
# STACK TRACE PARSER
# ---------------------------------------------------------

def stacktrace_parser_tool(query):

    print("\n[TOOL] STACKTRACE PARSER")

    return """
Detected:
- SQLAlchemy Session Error
- Session accessed after request ended
- Likely dependency injection lifecycle issue
"""


# ---------------------------------------------------------
# TOOL 2
# DOCUMENTATION SEARCH
# ---------------------------------------------------------

def documentation_search_tool(query):

    print("\n[TOOL] DOCUMENTATION SEARCH")

    return """
FastAPI recommends:
Use Depends(get_db)
for SQLAlchemy session management.
"""


# ---------------------------------------------------------
# TOOL 3
# KNOWN FIXES TOOL
# ---------------------------------------------------------

def known_fixes_tool(query):

    print("\n[TOOL] KNOWN FIXES TOOL")

    return """
Common Fix:
Use session inside request lifecycle only.
"""


# ---------------------------------------------------------
# TOOL 4
# CODE ANALYSIS TOOL
# ---------------------------------------------------------

def code_analysis_tool(query):

    print("\n[TOOL] CODE ANALYSIS TOOL")

    return """
Potential Issue:
Database session created globally instead of per request.
"""


# ---------------------------------------------------------
# TOOL 5
# VALIDATION TOOL
# ---------------------------------------------------------

def validation_tool(solution):

    print("\n[TOOL] VALIDATION TOOL")

    if "Depends(get_db)" in solution:

        return "VALID"

    return "INVALID"


# =========================================================
# TOOL MAP
# =========================================================

TOOLS = {

    "stacktrace_parser_tool": stacktrace_parser_tool,

    "documentation_search_tool": documentation_search_tool,

    "known_fixes_tool": known_fixes_tool,

    "code_analysis_tool": code_analysis_tool
}

# =========================================================
# NODE 1
# CLASSIFICATION NODE
# =========================================================
def classify_node(state: DebugAgentState):

    print("\n[NODE] CLASSIFICATION NODE RUNNING")
    logs = state.get("logs", [])

    logs.append("Issue classified as technical debugging issue")

    return {

        **state,

        "logs": logs
    }


# =========================================================
# NODE 2
# REACT AGENT NODE
# =========================================================
def react_agent_node(state: DebugAgentState):

    print("\n[NODE] REACT AGENT NODE RUNNING")
    logs = state.get("logs", [])
    scratchpad = "\n".join(
        state.get("scratchpad", [])
    )
    prompt = f"""You are an expert software debugging assistant.

AVAILABLE TOOLS:

1. stacktrace_parser_tool
Use for:
- understanding stack traces
- identifying root errors

2. documentation_search_tool
Use for:
- framework best practices
- official docs

3. known_fixes_tool
Use for:
- common debugging fixes

4. code_analysis_tool
Use for:
- code architecture analysis

You MUST follow EXACTLY:

Thought: reasoning

Action: tool_name

Action Input: input

OR

Final Answer: final fix

You must always reason based on the user issue and previous observations from the SCRATCHPAD.
--------------------------------

USER ISSUE:
{state['user_issue']}

SCRATCHPAD:
{scratchpad}
"""
    
    result = llm.invoke(prompt)

    response = result.content

    print("\nLLM RESPONSE:\n")
    print(response)

    logs = state.get("logs", [])

    logs.append("Agent reasoning iteration")

    # =====================================================
    # FINAL ANSWER DETECTED
    # =====================================================

    if "Final Answer:" in response:

        final_answer = response.split(
            "Final Answer:"
        )[-1].strip()

        return {

            **state,

            "proposed_solution": final_answer,

            "logs": logs
        }
    
    action_match = re.search(
        r"Action:\s*(.*)",
        response
    )

    input_match = re.search(
        r"Action Input:\s*(.*)",
        response
    )

    action = action_match.group(1).strip()

    action_input = input_match.group(1).strip()

    scratchpad_list = state.get("scratchpad", [])

    scratchpad_list.append(response)

    return {

        **state,

        "action": action,

        "action_input": action_input,

        "scratchpad": scratchpad_list,

        "logs": logs
    }

def tool_execution_node(state: DebugAgentState):

    print("\n===== TOOL EXECUTION NODE =====")

    action = state["action"]

    action_input = state["action_input"]

    print(f"\nACTION: {action}")
    print(f"ACTION INPUT: {action_input}")

    tool = TOOLS[action]

    observation = tool(action_input)

    print("\nOBSERVATION:\n")
    print(observation)

    # =====================================================
    # STORE OBSERVATION
    # FOR NEXT REASONING ITERATION
    # =====================================================

    scratchpad_list = state.get("scratchpad", [])

    scratchpad_list.append(

        f"Observation: {observation}"
    )

    logs = state.get("logs", [])

    logs.append(
        f"Executed tool: {action}"
    )

    return {

        **state,

        "observation": observation,

        "scratchpad": scratchpad_list,

        "logs": logs
    }



# =========================================================
# ROUTER
# =========================================================

def react_router(state: DebugAgentState):
    print("\n===== REACT ROUTER =====")
    if state.get("proposed_solution"):

        return "reflect"
    else:
        return "continue_react_loop"
    
# =========================================================
# NODE 4
# REFLECTION NODE
# =========================================================

def reflection_node(state: DebugAgentState):
    print("\n===== REFLECTION NODE =====")
    solution=state["proposed_solution"]
    validation=validation_tool(solution)
    logs = state.get("logs", [])    
    if validation == "VALID":

        logs.append("Proposed solution validated successfully.")

       

        return {

            **state,

            "solution_valid": True,

            "logs": logs,

           
        }
    else:

        logs.append("Proposed solution failed validation. Retrying...")

        return {

            **state,

            "solution_valid": False,

            "retry_count": state.get("retry_count", 0) + 1,

            "logs": logs,

            "proposed_solution": None,

            "scratchpad": state.get("scratchpad", []) + [f"Reflection: Proposed solution '{solution}' failed validation. Retrying..."]
        }
    
# =========================================================
# REFLECTION ROUTER
# =========================================================

def reflection_router(state: DebugAgentState):
    print("\n===== REFLECTION ROUTER =====")
    if state.get("solution_valid"):

        return "final_response_node"
    elif state.get("retry_count", 0) >= 3:

        return "escalation_node"
    else:
        return "react_agent_node"
    # =========================================================
# NODE 5
# ESCALATION NODE
# =========================================================

def escalation_node(state: DebugAgentState):

    print("\n===== ESCALATION NODE =====")

    response = """
Unable to confidently resolve issue.

Escalating to senior engineer.
"""

    logs = state.get("logs", [])

    logs.append("Escalated to human engineer")

    return {

        **state,

        "final_response": response,

        "logs": logs
    }


# =========================================================
# NODE 6
# FINAL RESPONSE NODE
# =========================================================

def final_response_node(state: DebugAgentState):

    print("\n===== FINAL RESPONSE NODE =====")

    response = f"""
ISSUE ANALYSIS COMPLETE

PROPOSED FIX:

{state['proposed_solution']}
"""

    logs = state.get("logs", [])

    logs.append("Final solution response generated")

    return {

        **state,

        "final_response": response,

        "logs": logs
    }


# =========================================================
# BUILD GRAPH
# =========================================================
graph=StateGraph(DebugAgentState)
graph.add_node(
    "classify_node",
    classify_node
)
graph.add_node(
    "react_agent_node",
    react_agent_node
)
graph.add_node(
    "tool_execution_node",
    tool_execution_node
)
graph.add_node(
    "reflection_node",
    reflection_node
)
graph.add_node(
    "escalation_node",
    escalation_node
)
graph.add_node(
    "final_response_node",
    final_response_node
)

graph.set_entry_point("classify_node")
graph.add_edge(
    "classify_node",
    "react_agent_node"
)
graph.add_edge(
    "react_agent_node",
    "tool_execution_node",
    
)
graph.add_conditional_edges(
    "tool_execution_node",
    react_router,
    {
        "reflect": "reflection_node",
        "continue_react_loop": "react_agent_node"
    }
    )

graph.add_conditional_edges(
    "reflection_node",
    reflection_router,
    {
        "final_response_node": "final_response_node",
        "escalation_node": "escalation_node",
        "react_agent_node": "react_agent_node"
    })
graph.add_edge(
    "final_response_node",
    END
)
graph.add_edge(
    "escalation_node",
    END
)   

# =========================================================
# COMPILE
# =========================================================

app = graph.compile()


# =========================================================
# DYNAMIC INPUT
# =========================================================

while True:

    print("\n" + "=" * 80)

    user_input = input(
        "\nEnter debugging issue (or type exit):\n\n"
    )

    if user_input.lower() == "exit":
        break

    initial_state = {

        "user_issue": user_input,

        "scratchpad": [],

        "retry_count": 0,

        "logs": []
    }

    result = app.invoke(initial_state)

    print("\n")
    print("=" * 80)
    print("FINAL RESPONSE")
    print("=" * 80)

    print(result["final_response"])

    print("\n")
    print("=" * 80)
    print("SCRATCHPAD")
    print("=" * 80)

    for s in result["scratchpad"]:

        print("\n-------------------\n")

        print(s)

    print("\n")
    print("=" * 80)
    print("LOGS")
    print("=" * 80)

    for log in result["logs"]:

        print(log)

