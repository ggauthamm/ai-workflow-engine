import uuid
from .storage import graphs, runs
from .tools import tools
from .models import GraphRunRequest

async def run_graph(request: GraphRunRequest):
    if request.graph_id not in graphs:
        raise ValueError("Graph not found")

    graph = graphs[request.graph_id]
    state = dict(request.state)
    nodes = graph["nodes"]
    edges = graph["edges"]
    current = nodes[0]

    run_id = str(uuid.uuid4())
    log = []
    max_iterations = 20
    iterations = 0

    while current and iterations < max_iterations:
        iterations += 1
        func = tools[current]
        state = func(state)

        log.append({
            "step": iterations,
            "node": current,
            "state": state.copy()
        })

        if "quality_score" in state and state["quality_score"] >= 90:
            break

        current = edges.get(current)

    runs[run_id] = {"state": state, "log": log}
    return {"run_id": run_id, "final_state": state, "log": log}
