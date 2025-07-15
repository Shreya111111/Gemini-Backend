from fastapi import APIRouter, Depends
from app.schemas.user import UserResponse
from app.api.dependencies import get_current_user

router = APIRouter(prefix="/user", tags=["User"])

@router.get("/me", response_model=UserResponse)
def get_current_user_info(current_user = Depends(get_current_user)):
    return current_user