from pydantic import BaseModel
from typing import List

class StrategyOutput(BaseModel):
    channels: List[str]
    tone: str
    budget: int
    steps: List[str]