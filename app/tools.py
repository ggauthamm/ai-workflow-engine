def extract(state):
    state["functions"] = state.get("code", "").count("def ")
    return state

def complexity(state):
    state["complexity"] = max(1, len(state.get("code", "")) // 50)
    return state

def detect(state):
    state["issues"] = 1 if "print(" in state.get("code", "") else 0
    return state

def suggest(state):
    penalty = state.get("complexity", 1) * 3 + state.get("issues", 0) * 10
    state["quality_score"] = max(0, 100 - penalty)
    return state

tools = {
    "extract": extract,
    "complexity": complexity,
    "detect": detect,
    "suggest": suggest,
}
