# LangGraph Learning Repository

This repository is my personal learning space for experimenting with and understanding LangGraph, Agentic AI systems, and modern LLM orchestration patterns.

The purpose of this repository is not to build production-ready applications, but to deeply understand how autonomous AI systems work internally by implementing architectures from scratch, visualizing execution flow, and experimenting with different orchestration strategies.

---

Replace your **“What I’m Exploring”** section with this updated version:

---

# What I’m Exploring

This repository contains implementations and experiments around:

* ReAct Agents
* Plan-and-Execute Architectures
* Reflection & Self-Correction Loops
* Multi-Agent Systems
* Supervisor Architectures
* Human-in-the-Loop (HITL) Workflows
* Tool Calling
* State Management
* Scratchpads & Memory
* Long-Term Memory Architectures
* Persistence
* Durable Execution
* Fault Tolerance
* Event Streaming
* Interrupts & Resumable Workflows
* Time Travel & State Replay
* Conditional Routing
* Autonomous Agent Loops
* Subgraphs & Modular Graph Design
* Retry & Validation Mechanisms
* Structured Agent State using TypedDict / Pydantic

---


# Purpose

I created this repository as a hands-on playground to:

* deeply understand LangGraph internals
* implement agentic workflows manually from scratch
* understand graph execution and state transitions
* experiment with orchestration patterns
* learn how reasoning loops function internally
* build intuition around autonomous AI systems
* explore how modern AI agents coordinate tools, memory, and planning

Most workflows in this repository intentionally use:

* stub/mock tools
* simplified agent loops
* experimental graph architectures
* verbose logging for debugging and learning
* manually designed reasoning flows

The focus is clarity and understanding rather than optimization.

---

# Current Implementations

## ReAct Agent

Implemented:

* iterative reasoning loops
* tool execution cycles
* scratchpad-based memory
* LLM-driven action selection
* conditional edges and routing
* observation-feedback cycles

Flow:

```text
Thought → Action → Observation → Thought
```

---

## Plan-and-Execute Agent

Implemented:

* planner node
* executor node
* task decomposition
* iterative task execution
* separate worker reasoning loops
* dynamic execution flow

Flow:

```text
Planner
   ↓
Executor
   ↓
ReAct Worker Loop
```

---

## Reflection / Self-Correction Workflow

Implemented:

* validation node
* retry mechanism
* inner reflection loop
* solution evaluation
* corrective reasoning cycles
* retry-based routing

Flow:

```text
Reason → Act → Reflect → Retry/Finalize
```

---

# Repository Structure

```text
.
├── plan_execute_reAct_Agent.py
├── Reason_and_Act_with_Reflexion_pattern.py
├── requirements.txt
├── .gitignore
└── README.md
```

As I continue learning, this repository will evolve with:

* advanced orchestration patterns
* multi-agent coordination systems
* memory architectures
* graph visualizations
* debugging utilities
* execution tracing
* experimental workflows
* stateful autonomous systems

---

# Tech Stack

* Python
* LangGraph
* LangChain
* OpenAI Models
* Cohere Models
* Agentic AI Design Patterns

---

# Setup

## Create Virtual Environment

```bash
python -m venv venv
```

---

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

## Configure API Keys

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

This repository is intentionally experimental and learning-focused.

The code may:

* prioritize readability over optimization
* use mock tools instead of real APIs
* contain multiple variations of the same architecture
* evolve frequently as I learn new concepts
* include verbose logging and debugging traces
* focus more on orchestration logic than UI or deployment

---

# Learning Philosophy

Instead of only consuming tutorials, I prefer learning by building systems manually.

My approach is to:

* implement workflows from scratch
* understand how graphs execute internally
* trace state changes step-by-step
* visualize orchestration behavior
* experiment with architectural patterns
* study how reasoning loops emerge
* understand how agents coordinate memory, planning, and tools

This repository acts as my running notebook for exploring Agentic AI systems and orchestration frameworks.

---
