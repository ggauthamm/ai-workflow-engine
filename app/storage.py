from typing import Dict, Any
from .models import GraphCreateRequest

graphs: Dict[str, Dict[str, Any]] = {}
runs: Dict[str, Dict[str, Any]] = {}

def create_graph(request: GraphCreateRequest):
    graphs[request.graph_id] = {
        "nodes": request.nodes,
        "edges": request.edges
    }
    return {"graph_id": request.graph_id}

def get_run_state(run_id: str):
    return runs.get(run_id, {})
