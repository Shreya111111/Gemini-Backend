from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum

class SubscriptionTier(str, Enum):
    BASIC = "basic"
    PRO = "pro"

class UserSignup(BaseModel):
    mobile_number: str
    password: Optional[str] = None

class SendOTP(BaseModel):
    mobile_number: str

class VerifyOTP(BaseModel):
    mobile_number: str
    otp_code: str

class ChangePassword(BaseModel):
    old_password: str
    new_password: str

class UserResponse(BaseModel):
    id: int
    mobile_number: str
    subscription_tier: SubscriptionTier
    subscription_active: bool
    daily_message_count: int
    created_at: datetime
    
    class Config:
        from_attributes = True