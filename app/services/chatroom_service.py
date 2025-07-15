from sqlalchemy.orm import Session
from app.models.chatroom import Chatroom
from app.models.message import Message
from app.core.redis_client import redis_client
import json

class ChatroomService:
    @staticmethod
    def create_chatroom(db: Session, user_id: int, name: str):
        chatroom = Chatroom(name=name, user_id=user_id)
        db.add(chatroom)
        db.commit()
        db.refresh(chatroom)
        return chatroom
    
    @staticmethod
    def get_user_chatrooms(db: Session, user_id: int):
        chatrooms = db.query(Chatroom).filter(Chatroom.user_id == user_id).all()
        return chatrooms
    
    @staticmethod
    def get_chatroom_by_id(db: Session, chatroom_id: int, user_id: int):
        return db.query(Chatroom).filter(
            Chatroom.id == chatroom_id,
            Chatroom.user_id == user_id
        ).first()
    
    @staticmethod
    def add_message(db: Session, chatroom_id: int, content: str, is_user_message: bool = True):
        message = Message(
            chatroom_id=chatroom_id,
            content=content,
            is_user_message=is_user_message
        )
        db.add(message)
        db.commit()
        db.refresh(message)
        return message