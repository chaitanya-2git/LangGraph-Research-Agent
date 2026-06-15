from tools.llm import llm

def evaluator_node(state):

    article = state["article"]

    prompt = f"""
    Evaluate the quality of this article.

    Give only a number between 1 and 100.

    Article:
    {article}
    """

    response = llm.invoke(prompt)

    score = response.content.strip()

    try:
        score = int(score)
    except:
        score = 50

    return {
        "score": score
    }