from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.schemas.chatroom import ChatroomCreate, ChatroomResponse, ChatroomListResponse, MessageCreate
from app.services.chatroom_service import ChatroomService
from app.services.subscription_service import SubscriptionService
from app.api.dependencies import get_current_user
from app.tasks.gemini_tasks import process_gemini_message

router = APIRouter(prefix="/chatroom", tags=["Chatroom"])

@router.post("", response_model=ChatroomResponse)
def create_chatroom(
    chatroom_data: ChatroomCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    chatroom = ChatroomService.create_chatroom(db, current_user.id, chatroom_data.name)
    return chatroom

@router.get("", response_model=List[ChatroomListResponse])
def get_chatrooms(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    chatrooms = ChatroomService.get_user_chatrooms(db, current_user.id)
    return chatrooms

@router.get("/{chatroom_id}", response_model=ChatroomResponse)
def get_chatroom(
    chatroom_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    from app.models.chatroom import Chatroom
    from sqlalchemy.orm import joinedload
    chatroom = db.query(Chatroom).options(joinedload(Chatroom.messages)).filter(
        Chatroom.id == chatroom_id,
        Chatroom.user_id == current_user.id
    ).first()
    if not chatroom:
        raise HTTPException(status_code=404, detail="Chatroom not found")
    return chatroom

@router.post("/{chatroom_id}/message")
def send_message(
    chatroom_id: int,
    message_data: MessageCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Check if chatroom exists and belongs to user
    chatroom = ChatroomService.get_chatroom_by_id(db, chatroom_id, current_user.id)
    if not chatroom:
        raise HTTPException(status_code=404, detail="Chatroom not found")
    
    # Check daily limit
    if not SubscriptionService.check_daily_limit(db, current_user):
        raise HTTPException(status_code=429, detail="Daily message limit exceeded")
    
    # Save user message
    user_message = ChatroomService.add_message(db, chatroom_id, message_data.content, True)
    
    # Process AI response synchronously (for testing without Redis)
    try:
        from app.services.gemini_service import GeminiService
        ai_response = GeminiService.generate_response(message_data.content)
        ChatroomService.add_message(db, chatroom_id, ai_response, False)
    except Exception as e:
        # If Gemini fails, add a mock response
        ChatroomService.add_message(db, chatroom_id, f"AI Response: {message_data.content}", False)
    
    return {"message": "Message sent successfully", "message_id": user_message.id}