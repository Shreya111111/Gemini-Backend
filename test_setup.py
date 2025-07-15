#!/usr/bin/env python3
"""
Simple test script to verify the setup
"""
import sys
import importlib.util

def test_imports():
    """Test if all required modules can be imported"""
    modules = [
        'fastapi',
        'sqlalchemy',
        'redis',
        'celery',
        'stripe',
        'google.generativeai',
        'jose',
        'passlib'
    ]
    
    failed = []
    for module in modules:
        try:
            importlib.import_module(module)
            print(f"[OK] {module}")
        except ImportError as e:
            print(f"[FAIL] {module}: {e}")
            failed.append(module)
    
    if failed:
        print(f"\nFailed to import: {', '.join(failed)}")
        print("Run: pip install -r requirements.txt")
        return False
    
    print("\n[OK] All imports successful!")
    return True

def test_app_structure():
    """Test if app structure is correct"""
    try:
        from app.main import app
        from app.core.config import settings
        from app.models.user import User
        from app.services.auth_service import AuthService
        print("[OK] App structure is correct!")
        return True
    except Exception as e:
        print(f"[FAIL] App structure error: {e}")
        return False

if __name__ == "__main__":
    print("Testing Gemini Backend Setup...")
    print("=" * 40)
    
    success = True
    success &= test_imports()
    success &= test_app_structure()
    
    if success:
        print("\n[SUCCESS] Setup verification completed successfully!")
        print("You can now run: python run.py")
    else:
        print("\n[ERROR] Setup verification failed!")
        sys.exit(1)