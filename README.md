# Gemini Backend Clone

A FastAPI-based backend system that provides OTP-based authentication, chatroom management, AI-powered conversations using Google Gemini API, and subscription handling via Stripe.

## 🚀 Features

- **OTP-based Authentication**: Mobile number registration with OTP verification (mocked)
- **JWT Token Management**: Secure authentication using JWT tokens
- **Chatroom Management**: Create and manage multiple chatrooms per user
- **AI Conversations**: Integration with Google Gemini API for AI responses
- **Message Processing**: Synchronous message handling with AI responses
- **Subscription System**: Stripe integration with Basic (free) and Pro (paid) tiers
- **Rate Limiting**: Daily message limits for Basic tier users (5 messages/day)
- **Database**: SQLite for easy setup and testing

## 🛠 Technologies Used

### Core Technologies
- **FastAPI 0.104.1** - Modern, fast web framework for building APIs
- **Python 3.11+** - Programming language
- **SQLAlchemy 2.0.23** - SQL toolkit and ORM
- **SQLite** - Lightweight database for development
- **Pydantic 2.5.0** - Data validation using Python type annotations

### Authentication & Security
- **python-jose 3.3.0** - JWT token handling
- **passlib 1.7.4** - Password hashing with bcrypt
- **bcrypt 4.0.1** - Secure password hashing

### External Integrations
- **google-generativeai 0.4.1** - Google Gemini API integration
- **stripe 7.8.0** - Payment processing
- **redis 4.6.0** - Caching (optional)
- **celery 5.3.4** - Task queue (optional)

### Development & Deployment
- **uvicorn 0.24.0** - ASGI server
- **alembic 1.12.1** - Database migrations
- **python-dotenv 1.0.0** - Environment variable management
- **Docker** - Containerization

## 📁 Project Structure
```
gemini-backend/
├── app/
│   ├── api/              # API route handlers
│   │   ├── auth.py       # Authentication endpoints
│   │   ├── user.py       # User management
│   │   ├── chatroom.py   # Chatroom operations
│   │   ├── subscription.py # Stripe subscriptions
│   │   └── webhook.py    # Stripe webhooks
│   ├── core/             # Core configurations
│   │   ├── config.py     # App settings
│   │   ├── database.py   # Database setup
│   │   └── security.py   # JWT & password utils
│   ├── models/           # SQLAlchemy models
│   │   ├── user.py       # User model
│   │   ├── chatroom.py   # Chatroom model
│   │   ├── message.py    # Message model
│   │   └── otp.py        # OTP model
│   ├── schemas/          # Pydantic schemas
│   ├── services/         # Business logic
│   └── tasks/            # Background tasks
├── alembic/              # Database migrations
├── postman_collection.json # API testing
├── requirements-clean.txt  # Dependencies
├── docker-compose.yml    # Docker setup
└── README.md            # This file
```

## 🔧 Installation & Setup

### Prerequisites
- Python 3.11+
- Git

### Quick Start (Recommended)

1. **Clone Repository**
```bash
git clone <repository-url>
cd gemini-backend
```

2. **Install Dependencies**
```bash
pip install -r requirements-clean.txt
```

3. **Setup Environment**
```bash
cp .env.example .env
# Edit .env with your API keys (optional for basic testing)
```

4. **Generate JWT Secret**
```bash
python generate_secret.py
# Copy the generated key to .env
```

5. **Start Application**
```bash
python run.py
```

6. **Verify Setup**
```bash
python test_basic.py
```

### Environment Variables
```bash
DATABASE_URL=sqlite:///./test.db
REDIS_URL=redis://localhost:6379
JWT_SECRET_KEY=your-generated-secret-key
GEMINI_API_KEY=your-gemini-api-key  # Optional
STRIPE_SECRET_KEY=sk_test_your-key   # Optional
STRIPE_WEBHOOK_SECRET=whsec_secret   # Optional
STRIPE_PRICE_ID_PRO=price_id         # Optional
```

## 📡 API Endpoints

### Authentication Endpoints
| Method | Endpoint | Auth Required | Description |
|--------|----------|---------------|-------------|
| POST | `/auth/signup` | ❌ | Register new user with mobile number |
| POST | `/auth/send-otp` | ❌ | Send OTP to mobile (returns OTP in response) |
| POST | `/auth/verify-otp` | ❌ | Verify OTP and get JWT token |
| POST | `/auth/forgot-password` | ❌ | Send OTP for password reset |
| POST | `/auth/change-password` | ✅ | Change password while logged in |

### User Management
| Method | Endpoint | Auth Required | Description |
|--------|----------|---------------|-------------|
| GET | `/user/me` | ✅ | Get current user details |

### Chatroom Operations
| Method | Endpoint | Auth Required | Description |
|--------|----------|---------------|-------------|
| POST | `/chatroom` | ✅ | Create new chatroom |
| GET | `/chatroom` | ✅ | List user's chatrooms |
| GET | `/chatroom/{id}` | ✅ | Get chatroom details with messages |
| POST | `/chatroom/{id}/message` | ✅ | Send message and get AI response |

### Subscription Management
| Method | Endpoint | Auth Required | Description |
|--------|----------|---------------|-------------|
| POST | `/subscribe/pro` | ✅ | Start Pro subscription via Stripe |
| GET | `/subscription/status` | ✅ | Check subscription tier and usage |
| POST | `/webhook/stripe` | ❌ | Handle Stripe webhook events |

### Additional Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API information |
| GET | `/health` | Health check |
| GET | `/docs` | Interactive API documentation |

## 🧪 Testing with Postman

### Setup
1. Import `postman_collection.json` into Postman
2. Set `base_url` variable to `http://127.0.0.1:8000`
3. Follow the authentication flow to get JWT token

### Testing Flow
1. **Authentication**
   - Send OTP → Copy OTP from response
   - Verify OTP → Token auto-saves to collection
   
2. **User Operations**
   - Get current user details
   - Check subscription status
   
3. **Chatroom Operations**
   - Create chatroom
   - List chatrooms
   - Send messages
   - View conversation history

## 🔑 Key Features

### Authentication System
- **OTP-based Login**: Mobile number + OTP verification
- **JWT Tokens**: Secure stateless authentication
- **Password Management**: Optional password with secure hashing

### Message System
- **Real-time Processing**: Synchronous AI response generation
- **Conversation History**: Complete message history per chatroom
- **Rate Limiting**: 5 messages/day for Basic users

### Subscription Tiers
- **Basic (Free)**: 5 messages per day
- **Pro (Paid)**: Unlimited messages via Stripe
- **Usage Tracking**: Daily message count with automatic reset

### Security Features
- JWT token authentication
- Bcrypt password hashing
- Input validation with Pydantic
- Stripe webhook signature verification

## 🚀 Deployment Options

### Local Development
```bash
python run.py  # Starts on http://127.0.0.1:8000
```

### Docker Deployment
```bash
docker-compose up --build
```

### Cloud Platforms
- **Railway**: Use `railway.json` configuration
- **Render**: Use `render.yaml` configuration  
- **Heroku**: Standard Python buildpack
- **AWS/GCP**: Docker container deployment

## 🏗 Architecture Decisions

### Why These Technologies?
1. **FastAPI**: Modern, fast, automatic API docs, async support
2. **SQLite**: Simple setup, no external dependencies for development
3. **Synchronous Processing**: Simplified architecture, easier debugging
4. **JWT Authentication**: Stateless, scalable, industry standard
5. **Pydantic**: Type safety, automatic validation, great developer experience

### Simplified Implementation
- **No Redis dependency**: Direct database operations for easier setup
- **Synchronous AI calls**: Immediate response, simpler error handling
- **SQLite database**: Zero-configuration database for development
- **Mocked OTP**: Returns OTP in API response for testing

## 📋 Requirements.txt

```txt
fastapi==0.104.1          # Web framework
uvicorn[standard]==0.24.0 # ASGI server
sqlalchemy==2.0.23        # ORM
psycopg2-binary==2.9.9    # PostgreSQL adapter
alembic==1.12.1           # Database migrations
pydantic==2.5.0           # Data validation
python-jose[cryptography]==3.3.0  # JWT handling
passlib[bcrypt]==1.7.4    # Password hashing
bcrypt==4.0.1             # Secure hashing
python-multipart==0.0.6   # Form data parsing
redis==4.6.0              # Caching (optional)
celery[redis]==5.3.4      # Task queue (optional)
stripe==7.8.0             # Payment processing
google-generativeai==0.4.1 # Gemini API
python-dotenv==1.0.0      # Environment variables
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is MIT License

## 🆘 Troubleshooting

### Common Issues
- **Import Errors**: Run `pip install -r requirements-clean.txt`
- **Database Issues**: Delete `test.db` and restart application
- **Token Issues**: Generate new JWT secret with `python generate_secret.py`
- **Port Issues**: Change port in `run.py` if 8000 is occupied

### Getting Help
- Check server logs for detailed error messages
- Use `/docs` endpoint for interactive API testing
- Verify environment variables in `.env` file

---

**Built with ❤️ using FastAPI and modern Python technologies**