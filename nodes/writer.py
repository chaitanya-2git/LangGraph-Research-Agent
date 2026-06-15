from tools.llm import llm

def writer_node(state):

    research = state["research"]

    prompt = f"""
    Write a professional article based on:

    {research}
    """

    response = llm.invoke(prompt)

    return {
        "article": response.content
    }