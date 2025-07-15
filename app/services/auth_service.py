import random
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.models.user import User
from app.models.otp import OTP
from app.core.security import hash_password, verify_password, create_access_token

class AuthService:
    @staticmethod
    def generate_otp():
        return str(random.randint(100000, 999999))
    
    @staticmethod
    def create_user(db: Session, mobile_number: str, password: str = None):
        hashed_password = hash_password(password) if password else None
        user = User(mobile_number=mobile_number, password=hashed_password)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    
    @staticmethod
    def get_user_by_mobile(db: Session, mobile_number: str):
        return db.query(User).filter(User.mobile_number == mobile_number).first()
    
    @staticmethod
    def send_otp(db: Session, mobile_number: str):
        otp_code = AuthService.generate_otp()
        expires_at = datetime.utcnow() + timedelta(minutes=5)
        
        # Invalidate previous OTPs
        db.query(OTP).filter(OTP.mobile_number == mobile_number).update({"is_used": True})
        
        otp = OTP(mobile_number=mobile_number, otp_code=otp_code, expires_at=expires_at)
        db.add(otp)
        db.commit()
        return otp_code
    
    @staticmethod
    def verify_otp(db: Session, mobile_number: str, otp_code: str):
        otp = db.query(OTP).filter(
            OTP.mobile_number == mobile_number,
            OTP.otp_code == otp_code,
            OTP.is_used == False,
            OTP.expires_at > datetime.utcnow()
        ).first()
        
        if otp:
            otp.is_used = True
            db.commit()
            return True
        return False
    
    @staticmethod
    def create_token(user_id: int):
        return create_access_token({"sub": str(user_id)})
    
    @staticmethod
    def change_password(db: Session, user: User, old_password: str, new_password: str):
        if not verify_password(old_password, user.password):
            return False
        user.password = hash_password(new_password)
        db.commit()
        return True