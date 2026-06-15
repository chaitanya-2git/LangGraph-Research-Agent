from tools.llm import llm

def rewrite_node(state):

    article = state["article"]

    prompt = f"""
    Improve this article.
    
    Make it:
    - More professional
    - Better structured
    - More detailed
    
    Article:
    {article}
    """

    response = llm.invoke(prompt)

    return {
        "article": response.content
    }