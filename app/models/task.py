from datetime import datetime
from pydantic import BaseModel, Field
from uuid import uuid4

class Task(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    title: str = Field(min_length=1)
    createdAt: datetime = Field(default_factory=datetime.utcnow)

class CreateTaskRequest(BaseModel):
    title: str = Field(min_length=1)
