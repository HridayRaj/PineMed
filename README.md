# Autonomous Medicine Purchase Agent

An **AI-powered autonomous commerce system** that helps patients automatically refill essential medicines by discovering pharmacies, comparing prices, checking insurance eligibility, and completing payments through Pine Labs.

This project demonstrates how **AI agents can understand intent, make decisions, and autonomously execute commerce and payment actions**.

---

# Problem

Patients with **chronic illnesses** (diabetes, hypertension, thyroid disorders, etc.) require **regular medication refills**.

Today the process is fragmented and manual:

- Patients must search across multiple pharmacy platforms  
- Compare medicine availability and pricing  
- Check whether medicines are insurance-covered  
- Manually place orders and complete payments  

For elderly patients or those with multiple medications, this becomes **time-consuming, repetitive, and error-prone**.

In many cases, missed refills can lead to **serious health risks**.

---

# Solution

This project introduces an **Autonomous Medicine Purchase Agent** that automates the entire refill process.

The system uses **AI agents and intelligent payment orchestration** to:

1. Understand a patient's medication request
2. Search multiple pharmacies
3. Compare prices and availability
4. Check insurance eligibility
5. Select the best purchasing option
6. Initiate secure checkout using Pine Labs payment APIs

Instead of the user navigating multiple platforms, the **AI agent performs the entire commerce workflow autonomously**.

---

# How AI is Used

The system uses an **LLM-powered orchestration agent** that coordinates multiple tools to execute the commerce workflow.

The agent can:

- Interpret natural language medicine requests  
- Plan multi-step actions  
- Call tools for pharmacy search and insurance checks  
- Compare options and choose the optimal purchase  
- Initiate payments automatically  

This demonstrates **agentic commerce**, where AI systems can make decisions and perform transactions on behalf of users.

---

# Pine Labs Payment Integration

Payments are executed through **Pine Labs APIs via MCP integration**.

Once the AI agent selects the optimal pharmacy option:

1. The agent generates a payment request  
2. Pine Labs creates a checkout session  
3. The user completes payment securely  
4. The order is confirmed and processed  

This allows the system to connect **AI-driven decision making with real-world payment infrastructure**.

---

# Architecture Overview

### Frontend
React-based UI for chat, orders, and subscriptions.

### Backend
FastAPI service responsible for agent orchestration and tool execution.

### AI Agent
LLM-powered orchestration agent that plans and executes the commerce workflow.

### Tools Layer
Modules used by the agent to interact with external systems:

- Pharmacy Search Tool  
- Insurance Coverage Tool  
- Pharmacy Selection Tool  
- Pine Labs Payment Tool  

### Mock Data Layer
Simulated pharmacy inventories used during development.

---

# Agent Workflow

Example flow:

User Request  
"Refill Metformin"

AI Agent executes:

1. Extract medicine name from request  
2. Search multiple pharmacies for availability  
3. Compare prices and delivery times  
4. Check insurance eligibility  
5. Select the best option  
6. Create payment request via Pine Labs  
7. Redirect user to secure checkout  

This demonstrates **end-to-end autonomous commerce execution**.

---

# Project Structure


Lightweight FastAPI scaffold for the AI commerce orchestration backend.

To run locally (from this folder):

```bash
pip install -r requirements.txt
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Endpoints:
- `POST /chat` — accept `user_message` and returns `payment_link`
- `GET /orders` — list placed orders
- `GET /subscriptions` — list recurring subscriptions

### Key Files

Backend Entry  
`server/main.py`

Orchestrator Agent  
`server/agent/orchestrator_agent.py`

Pharmacy Tools  
`server/tools/pharmacy_tool.py`

Pine Labs Service  
`server/services/pinelabs_service.py`

Database Models  
`server/models/db_models.py`

---

# Technology Stack

### Backend
- Python
- FastAPI
- SQLAlchemy
- APScheduler

### AI
- LLM-based orchestration agent
- Tool calling architecture

### Frontend
- React

### Payments
- Pine Labs APIs (via MCP integration)

### Infrastructure
- AWS services (Bedrock for LLM calls)

---

# Key Features

- AI-powered medicine ordering
- Autonomous decision-making agent
- Multi-pharmacy price comparison
- Insurance eligibility checks
- Secure payments via Pine Labs
- Subscription support for recurring medicines

---

# Demo Scenarios

### Medicine Purchase

User asks the system to refill a medicine.

The AI agent searches pharmacies, compares prices, and initiates payment through Pine Labs.

### Medicine Subscription

Users can create recurring subscriptions for long-term medications.  
The system automatically triggers periodic payments and refills.

---

# Future Improvements

- Integration with real pharmacy APIs
- Insurance provider APIs for real eligibility checks
- Prescription verification workflows
- Automated doctor reminders and follow-ups

---

# Why This Matters

This project demonstrates the potential of **Agentic Commerce**, where AI systems can independently perform real-world economic actions.

By combining **AI agents with payment infrastructure**, we can create systems that move beyond recommendations to **fully automated commerce execution**.

---

# License

This project was built for the **Pine Labs Hackathon** and is intended for demonstration and educational purposes.