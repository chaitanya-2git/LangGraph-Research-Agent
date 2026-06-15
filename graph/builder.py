from typing import TypedDict
from langgraph.graph import StateGraph, END

from nodes.planner import planner_node
from nodes.research import research_node
from nodes.writer import writer_node
from nodes.evaluator import evaluator_node
from nodes.rewrite import rewrite_node
from graph.router import route_decision
from graph.memory import memory


class State(TypedDict):
    topic: str
    research: str
    article: str
    score: str


builder = StateGraph(State)

builder.add_node("planner", planner_node)
builder.add_node("research", research_node)
builder.add_node("writer", writer_node)
builder.add_node("evaluator", evaluator_node)
builder.add_conditional_edges(
    "evaluator",
    route_decision,
    {
        "approved": END,
        "rewrite": "rewrite"
    }
)
builder.add_node("rewrite", rewrite_node)

builder.set_entry_point("planner")

builder.add_edge("planner", "research")
builder.add_edge("research", "writer")
builder.add_edge("writer", "evaluator")
builder.add_edge("rewrite", "evaluator")

graph = builder.compile()