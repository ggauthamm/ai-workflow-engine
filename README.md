# AI Workflow Engine – Code Review Mini-Agent

This project is a minimal workflow / graph execution engine built using FastAPI as part of an AI Engineering backend assignment.

It allows defining:
- Nodes as Python functions
- Edges to control execution order
- A shared state dictionary that flows through all nodes

A sample Code Review Mini-Agent is implemented to demonstrate the system.

This is a pure backend project (no frontend, no ML or RL).

------------------------------------------------------------

PROJECT STRUCTURE

ai-workflow-engine/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── engine.py
│   ├── tools.py
│   ├── storage.py
│   └── models.py
├── venv/        (local only, not committed)
└── README.md

------------------------------------------------------------

HOW TO RUN

cd C:\Users\HP\Desktop\ai-workflow-engine
py -m venv venv
venv\Scripts\activate
pip install fastapi "uvicorn[standard]"
uvicorn app.main:app

Open in browser:
http://127.0.0.1:8000/docs

------------------------------------------------------------

API ENDPOINTS

POST /graph/create

{
  "graph_id": "code-review",
  "nodes": ["extract", "complexity", "detect", "suggest"],
  "edges": {
    "extract": "complexity",
    "complexity": "detect",
    "detect": "suggest"
  }
}

POST /graph/run

{
  "graph_id": "code-review",
  "state": {
    "code": "def add(a, b):\n    print(a + b)\n    return a + b\n"
  }
}

GET /graph/state/{run_id}

------------------------------------------------------------

ENGINE FEATURES

- Node-based workflow execution
- Shared mutable state across nodes
- Tool registry for node functions
- Execution logging with run IDs
- In-memory graph and run storage
- REST APIs using FastAPI

------------------------------------------------------------

IMPROVEMENTS WITH MORE TIME

- Add persistent database (SQLite/PostgreSQL)
- Add branching and looping
- Add background execution
- Add WebSocket-based live logs

------------------------------------------------------------

SHORT INTERVIEW EXPLANATION

I built a mini workflow engine using FastAPI where each step is a node that modifies a shared state. I implemented a code review agent with multiple steps and exposed the workflow through APIs. Each execution is tracked using a run ID with full logging.
