from typing import TypedDict
from typing import List
from typing import Optional

from langgraph.graph import StateGraph, END
from langgraph.types import interrupt, Command

from langchain_cohere import ChatCohere


llm = ChatCohere(
    model="command-r-plus-08-2024",
    temperature=0
)


class TravelState(TypedDict):

    request: str

    plan: List[str]

    current_step: int

    current_task: Optional[str]

    logs: List[str]

    final_response: Optional[str]


# -----------------------------
# Mock Tools
# -----------------------------

def search_flights():

    return "Found flight for $1200"


def book_flight():

    return "Flight booked successfully"


def search_hotels():

    return "Found hotel near city center"


def book_hotel():

    return "Hotel booked successfully"


def generate_itinerary():

    return "Generated 5-day itinerary"


# -----------------------------
# Planner
# -----------------------------

def planner(state: TravelState):

    print("\n===== PLANNER =====")

    prompt = f"""
You are a travel planning agent.

User Request:
{state['request']}

Create a step-by-step travel booking plan.

Rules:
- one task per line
- no numbering
- no explanations

Example:

Search Flights
Book Flight
Search Hotels
Book Hotel
Generate Itinerary
"""

    result = llm.invoke(prompt)

    plan = []

    for line in result.content.split("\n"):

        line = line.strip()

        if line:

            plan.append(line)

    print("\nGenerated Plan:\n")

    for task in plan:

        print("-", task)

    return {

        **state,

        "plan": plan,

        "current_step": 0,

        "logs": []
    }


# -----------------------------
# Executor
# -----------------------------

def executor(state: TravelState):

    print("\n===== EXECUTOR =====")

    current_step = state["current_step"]

    if current_step >= len(state["plan"]):

        return {

            **state,

            "final_response":
            "\n".join(state["logs"])
        }

    task = state["plan"][current_step]

    print(f"\nExecuting: {task}")

    task_lower = task.lower()

    if "flight" in task_lower and "search" in task_lower:

        result = search_flights()

    elif "flight" in task_lower and "book" in task_lower:

        result = book_flight()

    elif "hotel" in task_lower and "search" in task_lower:

        result = search_hotels()

    elif "hotel" in task_lower and "book" in task_lower:

        result = book_hotel()

    elif "itinerary" in task_lower:

        result = generate_itinerary()

    else:

        result = f"Executed: {task}"

    logs = state["logs"] + [

        f"{task} -> {result}"
    ]

    return {

        **state,

        "current_task": task,

        "current_step": current_step + 1,

        "logs": logs
    }


# -----------------------------
# Router
# -----------------------------

def router(state: TravelState):

    if state.get("final_response"):

        return "finish"

    task = state["current_task"].lower()

    approval_keywords = [

        "book flight",

        "purchase flight",

        "reserve flight",

        "make flight payment"
    ]

    for keyword in approval_keywords:

        if keyword in task:

            return "approval"

    return "continue"


# -----------------------------
# HITL Node
# -----------------------------

def human_review(state: TravelState):

    print("\n===== HUMAN REVIEW =====")

    decision = interrupt(

        {

            "message":
            "Flight booking requires approval",

            "task":
            state["current_task"]
        }
    )

    if decision.lower() != "yes":

        return {

            **state,

            "final_response":
            "User rejected flight booking."
        }

    logs = state["logs"] + [

        f"Human approved: {state['current_task']}"
    ]

    return {

        **state,

        "logs": logs
    }


# -----------------------------
# Finish
# -----------------------------

def finish(state: TravelState):

    print("\n===== FINISH =====")

    return state


# -----------------------------
# Build Graph
# -----------------------------

graph = StateGraph(TravelState)

graph.add_node(
    "planner",
    planner
)

graph.add_node(
    "executor",
    executor
)

graph.add_node(
    "human_review",
    human_review
)

graph.add_node(
    "finish",
    finish
)

graph.set_entry_point(
    "planner"
)

graph.add_edge(
    "planner",
    "executor"
)

graph.add_conditional_edges(

    "executor",

    router,

    {

        "approval":
        "human_review",

        "continue":
        "executor",

        "finish":
        "finish"
    }
)

graph.add_edge(
    "human_review",
    "executor"
)

graph.add_edge(
    "finish",
    END
)

app = graph.compile()


# -----------------------------
# Run
# -----------------------------

result = app.invoke({

    "request":
    "Book me a 5 day trip to Tokyo",

    "plan": [],

    "current_step": 0,

    "logs": []
})

print(result)