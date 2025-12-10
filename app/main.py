from fastapi import FastAPI, HTTPException
from .engine import run_graph
from .storage import create_graph, get_run_state
from .models import GraphCreateRequest, GraphRunRequest

app = FastAPI(title="AI Workflow Engine")

@app.post("/graph/create")
def create_graph_api(request: GraphCreateRequest):
    return create_graph(request)

@app.post("/graph/run")
async def run_graph_api(request: GraphRunRequest):
    try:
        return await run_graph(request)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/graph/state/{run_id}")
def get_state(run_id: str):
    state = get_run_state(run_id)
    if not state:
        raise HTTPException(status_code=404, detail="Run not found")
    return state
