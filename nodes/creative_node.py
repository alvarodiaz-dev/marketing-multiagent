from agents.creative_agent import creative_agent
from states.state import MarketingState

async def creative_node(state: MarketingState):

    input_data = {
        "strategy": state["strategy_data"],
        "critic_feedback": state.get("critic_data")
    }

    result = await creative_agent.run(input_data)

    return {
        "creative_data": result.model_dump()
    }