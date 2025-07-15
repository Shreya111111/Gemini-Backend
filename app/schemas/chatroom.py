from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class ChatroomCreate(BaseModel):
    name: str

class MessageCreate(BaseModel):
    content: str

class MessageResponse(BaseModel):
    id: int
    content: str
    is_user_message: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class ChatroomResponse(BaseModel):
    id: int
    name: str
    created_at: datetime
    updated_at: datetime
    messages: Optional[List[MessageResponse]] = []
    
    class Config:
        from_attributes = True

class ChatroomListResponse(BaseModel):
    id: int
    name: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True