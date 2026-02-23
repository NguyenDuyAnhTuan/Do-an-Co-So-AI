"""
Create database tables and test connection
"""
import sys
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent))

from app.database.db import Base, engine, SessionLocal
from app.models import User, ChatMessage, ChatSession, Slide, Document
from sqlalchemy import text

def test_connection():
    """Test database connection"""
    try:
        db = SessionLocal()
        result = db.execute(text("SELECT 1"))
        db.close()
        print("✅ Database connection successful!")
        return True
    except Exception as e:
        print(f"❌ Database connection failed: {str(e)}")
        print("\n🔧 Please check:")
        print("   1. PostgreSQL is running")
        print("   2. Database exists (ai_slide_db)")
        print("   3. Username/password in .env is correct")
        print("   4. DATABASE_URL in .env is correct")
        return False

def create_tables():
    """Create all tables from models"""
    try:
        print("\n📊 Creating tables...")
        Base.metadata.create_all(bind=engine)
        
        # List created tables
        from sqlalchemy import inspect
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        
        print(f"\n✅ Successfully created {len(tables)} tables:")
        for table in tables:
            print(f"   - {table}")
        
        return True
    except Exception as e:
        print(f"\n❌ Failed to create tables: {str(e)}")
        return False

if __name__ == "__main__":
    print("="*60)
    print("🚀 Database Setup Script")
    print("="*60)
    
    # Step 1: Test connection
    if not test_connection():
        sys.exit(1)
    
    # Step 2: Create tables
    if not create_tables():
        sys.exit(1)
    
    print("\n" + "="*60)
    print("🎉 Database setup completed successfully!")
    print("="*60)
    print("\n📝 Next steps:")
    print("   1. Start the backend: uvicorn app.main:app --reload")
    print("   2. Access API docs: http://localhost:8000/docs")
