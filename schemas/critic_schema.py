from pydantic import BaseModel
from typing import List

class CriticSchema(BaseModel):
    approved: bool
    comments: List[str]