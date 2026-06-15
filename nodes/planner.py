from tools.llm import llm

def planner_node(state):

    topic = state["topic"]

    prompt = f"""
    Create a detailed research plan about:
    {topic}
    """

    response = llm.invoke(prompt)

    return {
        "research": response.content
    }