from states.state import MarketingState
from agents.strategy_agent import strategy_agent

async def strategy_node(state: MarketingState):

    input_data = {
        "research": state["research_data"],
        "critic_feedback": state.get("critic_data")
    }

    result = await strategy_agent.run(
       input_data
    )

    return {
        "strategy_data": result.model_dump()
    }