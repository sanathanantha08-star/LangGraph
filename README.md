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

## Plan-and-Execute Agent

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

# Repository Structure

```text
.
├── plan_execute_reAct_Agent.py
├── requirements.txt
├── .gitignore
└── README.md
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
