def route_decision(state):

    score = int(state["score"])

    if score >= 80:
        return "approved"

    return "rewrite"