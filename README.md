# 🧠 AI Customer Support Agent (LangGraph)

A production-style AI agent built with **LangGraph + GPT-4o** that automates customer support workflows with intelligent decision-making, human-in-the-loop control, and structured state management.


## 🚀 Overview

This project demonstrates how to design and implement a **real-world AI agent system** using LangGraph.

The agent can:

- Read incoming customer emails
- Classify intent and urgency using LLMs
- Route requests dynamically (docs, bug tracking, or escalation)
- Generate responses using contextual reasoning
- Pause for human approval (human-in-the-loop)
- Resume execution seamlessly and send final replies

## 🧩 Architecture

The system is built as a **stateful graph-based agent**:

START → Read Email → Classify Intent


↓


┌─────────────┼─────────────┐
↓             ↓             ↓


Search Docs    Bug Tracking   Human Review


↓             ↓             ↓


→ Draft Response →


↓


Human Review (optional)


↓


Send Reply → END


## 🛠️ Tech Stack

- **LangGraph** – agent workflow orchestration  
- **OpenAI GPT-4o** – reasoning + classification  
- **LangChain** – LLM integrations  
- **Streamlit** – interactive UI  
- **Python** – backend logic  

## ⚡ Key Features

### 1. Intelligent Routing
The agent dynamically decides what to do based on intent:
- Questions → documentation search
- Bugs → ticket creation
- Billing/critical → human escalation

### 2. Human-in-the-Loop
Uses LangGraph `interrupt()` to:
- pause execution
- request human approval
- resume from the same state

---

### 3. Stateful Architecture
All steps share structured memory:
- email content
- classification
- search results
- draft response

---

### 4. Error Handling Strategy
- Retry policies for transient failures
- LLM-aware recovery loops
- Human escalation for complex cases

---

### 5. Visual Workflow Representation
The full agent flow is exported as a **Mermaid diagram** for easy visualization.

---
