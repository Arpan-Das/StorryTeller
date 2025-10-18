from typing import List, Optional, Dict
from datetime import datetime
from pydantic import BaseModel



class StoryOtionsSchema(BaseModel):
    text: str
    node_id: Optional[int] = None


class StoryNodeBase(BaseModel):
    content: str
    is_ending:bool = False
    is_winning_ending : bool=False


class CompleteStoryNodeResonse(StoryNodeBase):
    id: int
    options: List[StoryOtionsSchema] = []

    class Config:
        from_attributes = True

class StoryBase(BaseModel):
    title: str
    session_id: Optional[str] = None

    class Config:
        from_attributes  = True

class CreateStoryRequest(BaseModel):
    theme: str

class ComleteStoryResonse(StoryBase):
    id: int
    created_at: datetime
    root_node: CompleteStoryNodeResonse
    all_nodes: Dict[int, CompleteStoryNodeResonse]

    class Config:
        from_attributes  = True