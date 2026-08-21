from datetime import datetime
from typing import List, Literal, Optional
from pydantic import BaseModel


class ExtractedTask(BaseModel):
    title: str
    description: Optional[str] = None
    deadline: Optional[datetime] = None
    priority: Literal["High", "Medium", "Low"] = "Medium"
    confidence: float


class TaskExtraction(BaseModel):
    tasks: List[ExtractedTask]