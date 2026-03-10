from typing import TypedDict
from schemas.critic_schema import CriticSchema
from schemas.strategy_schema import StrategyOutput
from schemas.research_schema import ResearchOutput
from schemas.creative_schema import CreativeOutputSchema

class MarketingState(TypedDict):

    user_prompt: str
    research_data: ResearchOutput
    strategy_data: StrategyOutput
    critic_data: CriticSchema
    creative_data: CreativeOutputSchema
    critic_loops: int
