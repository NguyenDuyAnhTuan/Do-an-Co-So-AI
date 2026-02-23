"""
Environment configuration validator
Run this before starting the application to ensure all configs are valid
"""
import sys
from pathlib import Path
from app.core.config import settings
from app.utils.logger import logger

def validate_google_api_key():
    """Validate Google API key"""
    if not settings.GOOGLE_API_KEY or settings.GOOGLE_API_KEY == "":
        logger.error("❌ GOOGLE_API_KEY is not set in .env file")
        return False
    
    if len(settings.GOOGLE_API_KEY) < 30:
        logger.error("❌ GOOGLE_API_KEY appears to be invalid (too short)")
        return False
    
    logger.info("✅ GOOGLE_API_KEY is configured")
    return True

def validate_secret_key():
    """Validate JWT secret key"""
    if not settings.SECRET_KEY or settings.SECRET_KEY == "your-secret-key-here-change-in-production":
        logger.error("❌ SECRET_KEY is using default value - SECURITY RISK!")
        return False
    
    if len(settings.SECRET_KEY) < 32:
        logger.error("❌ SECRET_KEY is too short (minimum 32 characters)")
        return False
    
    logger.info("✅ SECRET_KEY is configured securely")
    return True

def validate_directories():
    """Validate required directories exist"""
    required_dirs = [
        settings.UPLOAD_DIR,
        settings.VECTOR_STORE_PATH,
        settings.LATEX_OUTPUT_DIR,
        settings.PDF_OUTPUT_DIR
    ]
    
    all_exist = True
    for dir_path in required_dirs:
        path = Path(dir_path)
        if not path.exists():
            logger.warning(f"⚠️  Directory does not exist: {dir_path} - Creating it...")
            path.mkdir(parents=True, exist_ok=True)
        logger.info(f"✅ Directory exists: {dir_path}")
    
    return all_exist

def validate_database():
    """Validate database connection"""
    try:
        from app.database.db import SessionLocal, engine
        from sqlalchemy import text
        
        db = SessionLocal()
        result = db.execute(text("SELECT 1"))
        db.close()
        logger.info("✅ Database connection successful")
        return True
    except Exception as e:
        logger.error(f"❌ Database connection failed: {str(e)}")
        return False

def run_validation():
    """Run all validations"""
    logger.info("=" * 60)
    logger.info("🔍 ENVIRONMENT VALIDATION")
    logger.info("=" * 60)
    
    results = {
        "Google API Key": validate_google_api_key(),
        "Secret Key": validate_secret_key(),
        "Directories": validate_directories(),
        "Database": validate_database()
    }
    
    logger.info("\n" + "=" * 60)
    logger.info("📊 VALIDATION RESULTS")
    logger.info("=" * 60)
    
    for check, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        logger.info(f"{status} - {check}")
    
    all_passed = all(results.values())
    
    if all_passed:
        logger.info("\n🎉 All validations passed! Safe to start the application.")
        return 0
    else:
        logger.error("\n⚠️  Some validations failed. Please fix the issues before starting.")
        return 1

if __name__ == "__main__":
    sys.exit(run_validation())
