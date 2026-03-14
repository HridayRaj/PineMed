# Autonomous Medicine Purchase Agent

This repository contains a demo FastAPI backend, a React frontend, and small mocked pharmacy datasets. An LLM-based orchestrator agent selects the best pharmacy and initiates payments via Pine Labs (MCP) APIs.

Project layout
- `server/`: FastAPI backend, agents, services, tools, and mock pharmacy data.
- `frontend/`: React UI (chat interface, orders, subscriptions pages).

Quick overview
- User submits a medicine request (chat or form) from the frontend.
- The agent extracts the medicine name, calls tools to search pharmacies, checks insurance, selects the best option, and initiates a Pine Labs checkout or autopay mandate.
- Orders and subscriptions are persisted in a local SQLite DB (`server/app.db`). A background scheduler runs the subscription charging agent.

Important files
- Backend entry: [server/main.py](server/main.py)
- DB models: [server/models/db_models.py](server/models/db_models.py)
- Pharmacy tools: [server/tools/pharmacy_tool.py](server/tools/pharmacy_tool.py)
- Pine Labs wrapper: [server/services/pinelabs_service.py](server/services/pinelabs_service.py)
- Orchestrator agent: [server/agent/orchestrator_agent.py](server/agent/orchestrator_agent.py)
- Orchestrator routes: [server/routes/orchestrator_routes.py](server/routes/orchestrator_routes.py)
- Mock data folder: [server/mock_data](server/mock_data)

Requirements
- Python 3.10+ (recommend using a venv)
- Node.js + npm (for frontend)

Environment
Copy `.env.example` to `.env` and fill required values (Pine Labs credentials, Gemini/API keys if you will use the real LLM). See [server/.env.example](server/.env.example).

Backend: setup & run
1. Create and activate a Python venv

    Windows (PowerShell):

        python -m venv .venv
        .\.venv\Scripts\Activate.ps1

2. Install Python requirements

        pip install -r server/requirements.txt

3. Start the server (uvicorn)

        uvicorn server.main:app --reload --host 0.0.0.0 --port 8000

Frontend: setup & run
1. Install dependencies

        cd frontend
        npm install

2. Start the frontend (project uses a simple React setup)

        npm start

APIs (high level)
- POST `/chat` — chat endpoint handled by the commerce agent. See [server/main.py](server/main.py)
- POST `/orders/agent-create` — agent-based one-time purchase flow. See [server/routes/agent_routes.py](server/routes/agent_routes.py)
- POST `/subscription/create` — create subscription and generate autopay mandate. See [server/routes/subscription_routes.py](server/routes/subscription_routes.py)
- Orchestrator agent route: POST `/agent/order` — higher-level LLM-driven orchestration. See [server/routes/orchestrator_routes.py](server/routes/orchestrator_routes.py)

Notes & development
- Mock pharmacies: `server/mock_data` contains multiple JSON files (Apollo, MedPlus, Tata) used by `server/tools/pharmacy_tool.py`.
- Pine Labs integration in `server/services/pinelabs_service.py` requires valid credentials and network access. For local testing you can mock those calls or enable a mock-mode.
- Subscription activation currently expects a mandate approval flow; a webhook to mark mandates active may be required for end-to-end autopay demos.

Testing & utilities
- Database is SQLite (`server/app.db`) and auto-created on startup by SQLAlchemy.
- Scheduler uses APScheduler and starts at FastAPI startup (see `server/tasks/scheduler.py`).

Next recommended steps
- Add a local mock-mode for Pine Labs responses so the frontend and agent flows can be demoed without credentials.
- Add unit tests for the agent and tools and a simple Postman collection for the core routes.

License & credits
- This code was scaffolded for the Pine hackathon demo and is intended for educational/demonstration purposes.
