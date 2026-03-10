from agents.critic_agent import critic_agent
from states.state import MarketingState

async def critic_node(state: MarketingState):

    result = await critic_agent.run(
        state["strategy_data"]
    )

    loop_count = state.get("critic_loops", 0) + 1

    return {
        "critic_data": result.model_dump(),
        "critic_loops": loop_count
    }

def should_continue(state: MarketingState):

    approved = state["critic_data"]["approved"]
    loops = state.get("critic_loops", 0)

    if approved:
        return "exit"

    if loops >= 3:
        print("Max loops reached, forcing exit")
        return "exit"

    return "loop"