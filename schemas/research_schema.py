from pydantic import BaseModel
from typing import List


class Competitor(BaseModel):
    name: str
    url: str
    description: str


class BuyerPersona(BaseModel):
    age_range: str
    profession: str
    pain_points: List[str]


class ResearchOutput(BaseModel):

    market_trends: List[str]
    competitors: List[Competitor]
    buyer_persona: BuyerPersona
    recommended_channels_based_on_market: List[str]
    sources: List[str]