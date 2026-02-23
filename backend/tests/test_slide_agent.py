"""
Test script for Economics Slide Agent
Run this to test the AI agent locally
"""
import asyncio
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.agents.economics_slide_agent import economics_slide_agent
from app.agents.economics_knowledge import economics_kb
from app.utils.logger import logger


async def test_basic_generation():
    """Test 1: Basic slide generation"""
    print("\n" + "="*60)
    print("🧪 TEST 1: Basic Slide Generation")
    print("="*60)
    
    result = await economics_slide_agent.generate_slides(
        topic="Cung và Cầu trong Kinh tế Vi mô",
        num_slides=8,
        theme="Madrid",
        level="intermediate",
        language="vietnamese",
        include_examples=True
    )
    
    print(f"✅ Generated {result['num_slides']} slides")
    print(f"📋 Title: {result['outline'].get('title')}")
    print(f"📄 LaTeX code length: {len(result['latex_code'])} characters")
    
    # Save to file for inspection
    with open("test_output_basic.tex", "w", encoding="utf-8") as f:
        f.write(result['latex_code'])
    print("💾 Saved to: test_output_basic.tex")
    
    return result


async def test_advanced_generation():
    """Test 2: Advanced level with finance topic"""
    print("\n" + "="*60)
    print("🧪 TEST 2: Advanced Finance Slide")
    print("="*60)
    
    result = await economics_slide_agent.generate_slides(
        topic="Capital Asset Pricing Model (CAPM)",
        num_slides=12,
        theme="Berlin",
        level="advanced",
        language="vietnamese",
        include_examples=True
    )
    
    print(f"✅ Generated {result['num_slides']} slides")
    print(f"📊 Metadata: {result['metadata']}")
    
    with open("test_output_advanced.tex", "w", encoding="utf-8") as f:
        f.write(result['latex_code'])
    print("💾 Saved to: test_output_advanced.tex")
    
    return result


async def test_knowledge_base():
    """Test 3: Knowledge Base utilities"""
    print("\n" + "="*60)
    print("🧪 TEST 3: Economics Knowledge Base")
    print("="*60)
    
    # Test topic categorization
    topics = [
        "Lạm phát và tăng trưởng kinh tế",
        "Độ co giãn của cầu",
        "Định giá quyền chọn",
        "Chiến lược Marketing 4P"
    ]
    
    for topic in topics:
        category = economics_kb.get_topic_category(topic)
        concepts = economics_kb.get_recommended_concepts(category)
        print(f"\n📌 Topic: {topic}")
        print(f"   Category: {category}")
        print(f"   Concepts: {', '.join(concepts[:3])}")
    
    # Test formulas
    print("\n📐 Available formulas for Macroeconomics:")
    formulas = economics_kb.get_relevant_formulas("macroeconomics")
    for name, formula in formulas.items():
        print(f"   {name}: {formula}")


async def test_with_context():
    """Test 4: Generation with custom context"""
    print("\n" + "="*60)
    print("🧪 TEST 4: Generation with Context")
    print("="*60)
    
    # Simulate RAG context
    context = """
    Cung và cầu là hai khái niệm cơ bản trong kinh tế học.
    Đường cầu thể hiện mối quan hệ nghịch chiều giữa giá và lượng cầu.
    Đường cung thể hiện mối quan hệ đồng biến giữa giá và lượng cung.
    Điểm cân bằng thị trường là giao điểm của đường cung và cầu.
    """
    
    result = await economics_slide_agent.generate_slides(
        topic="Cung và Cầu",
        num_slides=10,
        level="basic",
        context=context
    )
    
    print(f"✅ Generated with context")
    print(f"📄 Slides: {result['num_slides']}")
    
    with open("test_output_context.tex", "w", encoding="utf-8") as f:
        f.write(result['latex_code'])
    print("💾 Saved to: test_output_context.tex")


async def test_error_handling():
    """Test 5: Error handling and fallback"""
    print("\n" + "="*60)
    print("🧪 TEST 5: Error Handling (Fallback Mechanism)")
    print("="*60)
    
    try:
        # Test with minimal slides (might trigger fallback)
        result = await economics_slide_agent.generate_slides(
            topic="Test Topic",
            num_slides=3,
            level="basic"
        )
        print(f"✅ Fallback worked! Generated {result['num_slides']} slides")
    except Exception as e:
        print(f"❌ Error: {e}")


async def run_all_tests():
    """Run all tests"""
    print("\n" + "="*60)
    print("🚀 ECONOMICS SLIDE AGENT - TEST SUITE")
    print("="*60)
    
    try:
        # Test 1: Basic
        await test_basic_generation()
        await asyncio.sleep(2)  # Rate limiting
        
        # Test 2: Advanced
        await test_advanced_generation()
        await asyncio.sleep(2)
        
        # Test 3: Knowledge Base
        await test_knowledge_base()
        
        # Test 4: With Context
        await test_with_context()
        await asyncio.sleep(2)
        
        # Test 5: Error Handling
        await test_error_handling()
        
        print("\n" + "="*60)
        print("✅ ALL TESTS COMPLETED")
        print("="*60)
        print("\n📁 Output files:")
        print("   - test_output_basic.tex")
        print("   - test_output_advanced.tex")
        print("   - test_output_context.tex")
        print("\n💡 Compile with: pdflatex test_output_basic.tex")
        
    except Exception as e:
        print(f"\n❌ Test suite failed: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    print("🤖 Testing Economics Slide Agent...")
    print("⚠️  Make sure you have GOOGLE_API_KEY set in .env file")
    print()
    
    # Run tests
    asyncio.run(run_all_tests())
