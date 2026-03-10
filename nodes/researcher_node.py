from agents.research_agent import researcher_agent
from states.state import MarketingState

async def researcher_node(state: MarketingState):

    result = await researcher_agent.run(
        state["user_prompt"]
    )

    return {
        "research_data": result.model_dump()
    }