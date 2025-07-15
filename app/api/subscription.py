from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.subscription import SubscriptionStatus
from app.services.subscription_service import SubscriptionService
from app.api.dependencies import get_current_user
from app.core.config import settings
from app.models.user import SubscriptionTier

router = APIRouter(tags=["Subscription"])

@router.post("/subscribe/pro")
def subscribe_pro(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    checkout_url = SubscriptionService.create_checkout_session(current_user)
    if not checkout_url:
        raise HTTPException(status_code=500, detail="Failed to create checkout session")
    
    db.commit()  # Save stripe_customer_id if created
    return {"checkout_url": checkout_url}

@router.get("/subscription/status", response_model=SubscriptionStatus)
def get_subscription_status(current_user = Depends(get_current_user)):
    daily_limit = -1 if current_user.subscription_tier == SubscriptionTier.PRO else settings.BASIC_DAILY_LIMIT
    
    return SubscriptionStatus(
        subscription_tier=current_user.subscription_tier,
        subscription_active=current_user.subscription_active,
        daily_message_count=current_user.daily_message_count,
        daily_limit=daily_limit
    )