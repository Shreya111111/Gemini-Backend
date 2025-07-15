from .celery_app import celery_app
from app.services.gemini_service import GeminiService
from app.services.chatroom_service import ChatroomService
from app.core.database import SessionLocal

@celery_app.task
def process_gemini_message(chatroom_id: int, user_message: str):
    db = SessionLocal()
    try:
        # Generate AI response
        ai_response = GeminiService.generate_response(user_message)
        
        # Save AI response to database
        ChatroomService.add_message(db, chatroom_id, ai_response, is_user_message=False)
        
        return {"status": "success", "response": ai_response}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    finally:
        db.close()