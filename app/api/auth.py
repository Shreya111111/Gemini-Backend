from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.user import UserSignup, SendOTP, VerifyOTP, ChangePassword, UserResponse
from app.services.auth_service import AuthService
from app.api.dependencies import get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/signup")
def signup(user_data: UserSignup, db: Session = Depends(get_db)):
    existing_user = AuthService.get_user_by_mobile(db, user_data.mobile_number)
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")
    
    user = AuthService.create_user(db, user_data.mobile_number, user_data.password)
    return {"message": "User created successfully", "user_id": user.id}

@router.post("/send-otp")
def send_otp(otp_data: SendOTP, db: Session = Depends(get_db)):
    otp_code = AuthService.send_otp(db, otp_data.mobile_number)
    return {"message": "OTP sent successfully", "otp": otp_code}

@router.post("/verify-otp")
def verify_otp(otp_data: VerifyOTP, db: Session = Depends(get_db)):
    if not AuthService.verify_otp(db, otp_data.mobile_number, otp_data.otp_code):
        raise HTTPException(status_code=400, detail="Invalid or expired OTP")
    
    user = AuthService.get_user_by_mobile(db, otp_data.mobile_number)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    token = AuthService.create_token(user.id)
    return {"access_token": token, "token_type": "bearer"}

@router.post("/forgot-password")
def forgot_password(otp_data: SendOTP, db: Session = Depends(get_db)):
    user = AuthService.get_user_by_mobile(db, otp_data.mobile_number)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    otp_code = AuthService.send_otp(db, otp_data.mobile_number)
    return {"message": "OTP sent for password reset", "otp": otp_code}

@router.post("/change-password")
def change_password(
    password_data: ChangePassword,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if not AuthService.change_password(db, current_user, password_data.old_password, password_data.new_password):
        raise HTTPException(status_code=400, detail="Invalid old password")
    
    return {"message": "Password changed successfully"}