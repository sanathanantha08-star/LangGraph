# LangGraph Learning Repository

This repository is my personal learning space for experimenting with and understanding LangGraph, Agentic AI systems, and LLM orchestration patterns.

The goal of this repo is not to build production projects, but to document my daily learning journey while exploring concepts such as:

- ReAct Agents
- Plan-and-Execute Architectures
- Multi-Agent Systems
- Subgraphs
- State Management
- Tool Calling
- Conditional Edges
- Memory & Scratchpads
- Autonomous Agent Loops
- Supervisor Architectures
- Reflection Patterns
- Human-in-the-Loop Workflows

---

# Purpose

I created this repository as a hands-on playground to:

- deeply understand LangGraph internals
- practice implementing agentic workflows from scratch
- experiment with orchestration patterns
- visualize execution flow and state transitions
- build intuition around how modern AI agents work

Most implementations here use:
- stub/mock tools
- simplified workflows
- experimental architectures
- verbose logging for learning purposes

---

# Current Learnings
---

## 1. Orchestrator-Worker Architecture with Subgraphs

Implemented:
- dynamic task decomposition using an orchestrator agent
- dynamic worker spawning using `Send()`
- parallel worker execution
- worker subgraphs
- graph-native ReAct loops
- isolated worker state management
- autonomous tool-using workers
- scheduler and aggregation layers
- reducers for merging parallel outputs

This was my first deeper exploration into how multi-agent orchestration systems are structured internally using LangGraph.

The architecture consists of a main orchestration graph and multiple autonomous worker subgraphs.

### Main Graph

The main graph acts as the coordination layer.

Responsibilities:
- understand the high-level user goal
- break the goal into smaller specialized tasks
- dynamically spawn worker agents
- collect outputs from all workers
- organize and aggregate results

Flow:

```text
Orchestrator
    ↓
Parallel Worker Subgraphs
    ↓
Scheduler
    ↓
Aggregator

## ReAct Agent

Implemented:
- iterative reasoning loop
- tool execution cycle
- scratchpad memory
- LLM-driven action selection
- conditional routing

Flow:

```text
Thought → Action → Observation → Thought
```

---

## 2. Plan-and-Execute Agent

Implemented:
- planner node
- executor node
- task decomposition
- step-wise execution
- separate ReAct loop per task

Flow:

```text
Planner
   ↓
Executor
   ↓
ReAct Worker Loop
```

---
---

## 3. Reason-and-Act Agent with Reflexion

Implemented:
- graph-native ReAct loop
- autonomous debugging agent
- iterative reasoning and tool usage
- reflection-based validation
- retry and self-correction loops
- escalation workflow
- scratchpad memory
- conditional routing
- validation-driven retries

This implementation was focused on understanding how autonomous agents can:
- reason through problems
- use tools iteratively
- validate their own outputs
- retry failed solutions
- escalate when confidence is low

The project simulates an AI debugging support agent capable of analyzing technical issues, proposing fixes, validating them, and retrying if necessary.

Flow:

```text
Classify
    ↓
ReAct Agent
    ↓
Tool Execution
    ↓
Reflection
    ↓
Retry OR Finalize

# Repository Structure

```text
.
├── plan_execute_reAct_Agent.py
├── requirements.txt
├── .gitignore
└── README.md
```
## 4. Plan-and-Execute Agent with Human-in-the-Loop (HITL)

Implemented:
- LLM-powered planning
- dynamic task generation
- sequential task execution
- human approval checkpoints
- graph interrupts
- workflow resumption
- checkpointing
- state persistence
- conditional routing
- execution logging

Flow:

```text
Planner
   ↓
Executor
   ↓
Approval Check

  ↙       ↘

Continue  Human Review
              ↓
           Resume
              ↓
           Executor
```

As I continue learning, this repository will evolve with:
- new architectures
- more advanced workflows
- experiments
- notes
- debugging patterns
- execution visualizations

---

# Tech Stack

- Python
- LangGraph
- LangChain
- Cohere / OpenAI
- Agentic AI Patterns

---

# Setup

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

### Mac/Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Add API Key

Create a `.env` file:

```env
COHERE_API_KEY=your_api_key
```

or

```env
OPENAI_API_KEY=your_api_key
```

---

# Notes

This repo is intentionally experimental and learning-focused.

The code may:
- prioritize clarity over optimization
- use mock tools instead of real APIs
- contain multiple architecture variations
- evolve frequently as I learn new concepts

---

# Learning Philosophy

Instead of only consuming tutorials, I want to:
- build systems manually
- understand graph execution deeply
- trace state transitions
- reason about orchestration
- experiment with architectures firsthand

This repository acts as my running notebook for that process.

---
