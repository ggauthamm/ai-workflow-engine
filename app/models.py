from pydantic import BaseModel
from typing import Dict, List, Any

class GraphCreateRequest(BaseModel):
    graph_id: str
    nodes: List[str]
    edges: Dict[str, str]

class GraphRunRequest(BaseModel):
    graph_id: str
    state: Dict[str, Any]
