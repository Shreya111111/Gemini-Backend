# Deployment Guide

## Quick Start (Local Development)

1. **Clone and Setup**
```bash
git clone <your-repo-url>
cd gemini-backend
pip install -r requirements.txt
```

2. **Environment Setup**
```bash
cp .env.example .env
# Edit .env with your actual values
```

3. **Start Services**
```bash
# Option 1: Using Docker Compose (Recommended)
docker-compose up

# Option 2: Manual Setup
# Start PostgreSQL and Redis locally
python run.py  # In one terminal
python start_celery.py  # In another terminal
```

4. **Verify Setup**
```bash
python test_setup.py
```

## Production Deployment

### Railway Deployment

1. **Create Railway Project**
```bash
npm install -g @railway/cli
railway login
railway init
```

2. **Add Services**
- PostgreSQL database
- Redis service
- Web service (auto-detected from Dockerfile)

3. **Set Environment Variables**
```bash
railway variables set DATABASE_URL=<postgres-url>
railway variables set REDIS_URL=<redis-url>
railway variables set JWT_SECRET_KEY=<your-secret>
railway variables set GEMINI_API_KEY=<your-key>
railway variables set STRIPE_SECRET_KEY=<your-stripe-key>
railway variables set STRIPE_WEBHOOK_SECRET=<webhook-secret>
railway variables set STRIPE_PRICE_ID_PRO=<price-id>
```

4. **Deploy**
```bash
railway up
```

### Render Deployment

1. **Connect Repository**
- Go to Render dashboard
- Connect your GitHub repository
- Use `render.yaml` for configuration

2. **Set Environment Variables**
- Add all required environment variables in Render dashboard
- Database and Redis URLs are auto-configured

3. **Deploy**
- Render will auto-deploy on git push

### Manual VPS Deployment

1. **Server Setup**
```bash
# Install Docker and Docker Compose
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh
sudo curl -L "https://github.com/docker/compose/releases/download/v2.20.0/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

2. **Application Setup**
```bash
git clone <your-repo>
cd gemini-backend
cp .env.example .env
# Edit .env with production values
```

3. **Deploy**
```bash
docker-compose -f docker-compose.prod.yml up -d
```

## Environment Variables Reference

### Required
- `DATABASE_URL`: PostgreSQL connection string
- `REDIS_URL`: Redis connection string
- `JWT_SECRET_KEY`: Secret key for JWT tokens
- `GEMINI_API_KEY`: Google Gemini API key
- `STRIPE_SECRET_KEY`: Stripe secret key
- `STRIPE_WEBHOOK_SECRET`: Stripe webhook secret
- `STRIPE_PRICE_ID_PRO`: Stripe price ID for Pro subscription

### Optional
- `JWT_EXPIRE_MINUTES`: Token expiration (default: 1440)
- `BASIC_DAILY_LIMIT`: Daily message limit for basic users (default: 5)

## Post-Deployment Setup

### 1. Database Migration
```bash
# If using Alembic
alembic upgrade head

# Or let the app create tables automatically (development only)
```

### 2. Stripe Webhook Setup
1. Go to Stripe Dashboard → Webhooks
2. Add endpoint: `https://your-domain.com/webhook/stripe`
3. Select events: `checkout.session.completed`, `invoice.payment_failed`
4. Copy webhook secret to environment variables

### 3. Create Stripe Products
```bash
# Create Pro subscription product in Stripe dashboard
# Copy the price ID to STRIPE_PRICE_ID_PRO
```

### 4. Test Deployment
```bash
curl https://your-domain.com/health
# Should return: {"status": "healthy"}
```

## Monitoring and Maintenance

### Health Checks
- `/health` - Basic health check
- `/` - API info

### Logs
```bash
# Docker logs
docker-compose logs -f app
docker-compose logs -f celery

# Railway logs
railway logs

# Render logs
Available in dashboard
```

### Database Backup
```bash
# PostgreSQL backup
pg_dump $DATABASE_URL > backup.sql

# Restore
psql $DATABASE_URL < backup.sql
```

### Scaling
- **Railway**: Auto-scaling available
- **Render**: Horizontal scaling in dashboard
- **Manual**: Use Docker Swarm or Kubernetes

## Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Check DATABASE_URL format
   - Ensure database is accessible
   - Verify credentials

2. **Redis Connection Error**
   - Check REDIS_URL format
   - Ensure Redis is running
   - Check network connectivity

3. **Celery Tasks Not Processing**
   - Ensure Redis is accessible
   - Check Celery worker logs
   - Verify task queue configuration

4. **Stripe Webhook Failures**
   - Verify webhook URL is accessible
   - Check webhook secret
   - Ensure HTTPS in production

5. **Gemini API Errors**
   - Verify API key is valid
   - Check API quotas and limits
   - Handle rate limiting in code

### Performance Optimization

1. **Database**
   - Add indexes for frequently queried fields
   - Use connection pooling
   - Monitor query performance

2. **Redis**
   - Monitor memory usage
   - Set appropriate TTL for cached data
   - Use Redis clustering for high load

3. **Application**
   - Use async/await for I/O operations
   - Implement proper error handling
   - Monitor response times

## Security Checklist

- [ ] Use HTTPS in production
- [ ] Set strong JWT secret key
- [ ] Validate all input data
- [ ] Implement rate limiting
- [ ] Use environment variables for secrets
- [ ] Regular security updates
- [ ] Monitor for suspicious activity
- [ ] Backup data regularly