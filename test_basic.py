#!/usr/bin/env python3
"""
Basic test without database connection
"""
import sys

def test_core_imports():
    """Test core functionality without database"""
    try:
        from app.core.config import Settings
        from app.schemas.user import UserSignup
        from app.services.auth_service import AuthService
        from fastapi import FastAPI
        print("[OK] Core imports successful!")
        return True
    except Exception as e:
        print(f"[FAIL] Core imports: {e}")
        return False

def test_api_structure():
    """Test API structure"""
    try:
        from app.api import auth, user, chatroom, subscription, webhook
        print("[OK] API structure correct!")
        return True
    except Exception as e:
        print(f"[FAIL] API structure: {e}")
        return False

if __name__ == "__main__":
    print("Testing Basic Setup...")
    print("=" * 30)
    
    success = True
    success &= test_core_imports()
    success &= test_api_structure()
    
    if success:
        print("\n[SUCCESS] Basic setup verified!")
        print("Ready for deployment!")
    else:
        print("\n[ERROR] Setup failed!")
        sys.exit(1)