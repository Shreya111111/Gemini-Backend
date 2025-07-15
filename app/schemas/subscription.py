from pydantic import BaseModel
from enum import Enum

class SubscriptionTier(str, Enum):
    BASIC = "basic"
    PRO = "pro"

class SubscriptionStatus(BaseModel):
    subscription_tier: SubscriptionTier
    subscription_active: bool
    daily_message_count: int
    daily_limit: int