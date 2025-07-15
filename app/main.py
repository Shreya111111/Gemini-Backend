from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, user, chatroom, subscription, webhook
from app.core.database import engine
from app.models import user as user_model, chatroom as chatroom_model, message as message_model, otp as otp_model

# Create database tables
user_model.Base.metadata.create_all(bind=engine)
chatroom_model.Base.metadata.create_all(bind=engine)
message_model.Base.metadata.create_all(bind=engine)
otp_model.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Gemini Backend Clone", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(user.router)
app.include_router(chatroom.router)
app.include_router(subscription.router)
app.include_router(webhook.router)

@app.get("/")
def root():
    return {"message": "Gemini Backend Clone API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}