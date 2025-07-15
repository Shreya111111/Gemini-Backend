import stripe
from datetime import datetime, date
from sqlalchemy.orm import Session
from app.models.user import User, SubscriptionTier
from app.core.config import settings

stripe.api_key = settings.STRIPE_SECRET_KEY

class SubscriptionService:
    @staticmethod
    def create_checkout_session(user: User):
        try:
            if not user.stripe_customer_id:
                customer = stripe.Customer.create(phone=user.mobile_number)
                user.stripe_customer_id = customer.id
            
            session = stripe.checkout.Session.create(
                customer=user.stripe_customer_id,
                payment_method_types=['card'],
                line_items=[{
                    'price': settings.STRIPE_PRICE_ID_PRO,
                    'quantity': 1,
                }],
                mode='subscription',
                success_url='https://your-app.com/success',
                cancel_url='https://your-app.com/cancel',
                metadata={'user_id': user.id}
            )
            return session.url
        except Exception as e:
            return None
    
    @staticmethod
    def handle_webhook_event(event_type: str, data: dict, db: Session):
        if event_type == 'checkout.session.completed':
            user_id = data.get('metadata', {}).get('user_id')
            if user_id:
                user = db.query(User).filter(User.id == user_id).first()
                if user:
                    user.subscription_tier = SubscriptionTier.PRO
                    user.subscription_active = True
                    db.commit()
        
        elif event_type == 'invoice.payment_failed':
            customer_id = data.get('customer')
            user = db.query(User).filter(User.stripe_customer_id == customer_id).first()
            if user:
                user.subscription_active = False
                db.commit()
    
    @staticmethod
    def check_daily_limit(db: Session, user: User):
        today = date.today()
        if user.last_message_date and user.last_message_date.date() == today:
            if user.subscription_tier == SubscriptionTier.BASIC and user.daily_message_count >= settings.BASIC_DAILY_LIMIT:
                return False
        else:
            user.daily_message_count = 0
            user.last_message_date = datetime.utcnow()
        
        user.daily_message_count += 1
        db.commit()
        return True