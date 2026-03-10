from langgraph.graph import StateGraph, END
from nodes.researcher_node import researcher_node
from nodes.strategy_node import strategy_node
from nodes.critic_node import critic_node, should_continue
from nodes.creative_node import creative_node
from states.state import MarketingState

builder = StateGraph(MarketingState)

builder.add_node("researcher", researcher_node)
builder.add_node("strategy", strategy_node)
builder.add_node("critic", critic_node)
builder.add_node("creative", creative_node)

builder.set_entry_point("researcher")

builder.add_edge("researcher", "strategy")
builder.add_edge("strategy", "critic")
builder.add_conditional_edges(
    "critic", 
    should_continue,
    {
        "loop": "strategy",
        "exit": "creative"
    }
)

builder.add_edge("creative", END)

marketing_graph = builder.compile()