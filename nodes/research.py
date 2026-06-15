from tools.llm import llm
from tools.search import search_web

def research_node(state):

    topic = state["topic"]

    search_results = search_web(topic)

    context = ""

    for result in search_results["results"]:
        context += f"""
        Title: {result['title']}
        Content: {result['content']}
        """

    prompt = f"""
    Topic:
    {topic}

    Web Search Results:
    {context}

    Create a detailed research report.
    """

    response = llm.invoke(prompt)

    return {
        "research": response.content
    }