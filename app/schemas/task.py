from fastapi import FastAPI 
from typing import Optional
from pydantic import BaseModel,Field,ConfigDict
# request Body
class TaskCreate(BaseModel):
    tittle:str 
    description:str
    priority:int 
    completed:bool
 
class TaskCreate(BaseModel):
    tittle:str = Field(min_length=3,max_length=100)
    description:str | None
    priority:int = Field(default=None,ge=1,le=5)
    completed:bool | None

class TaskUpdate(BaseModel):
    tittle:str = Field(min_length=3,max_length=100)
    description:str | None
    priority:int = Field(default=None,ge=1,le=5)
    completed:bool | None=None

# response body 
class TaskResponse(BaseModel):
    id: int 
    tittle:str 
    description:str 
    priority:int 
    completed:bool
    model_config = ConfigDict(from_attributes=True)