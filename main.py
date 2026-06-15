from graph.builder import graph


def run_sample():
    result = graph.invoke({"topic": "AI Agents"})
    print(result)


if __name__ == "__main__":
    run_sample()
