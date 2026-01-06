"""
Slide Generation Agent using Gemini
"""
from app.services.llm_service import llm_service
from app.utils.logger import logger

SLIDE_GENERATION_PROMPT = """Bạn là chuyên gia tạo slide LaTeX Beamer về Kinh tế học.

Nhiệm vụ: Tạo bài trình bày LaTeX Beamer hoàn chỉnh theo yêu cầu.

QUY TẮC QUAN TRỌNG:
1. Mỗi slide chỉ tập trung 1 ý tưởng
2. Tối đa 5 điểm/slide, tối đa 12 từ/điểm
3. Tự động chia thành nhiều slide nếu nội dung nhiều
4. Sử dụng \\alert{{}} để làm nổi bật khái niệm quan trọng
5. Công thức chỉ dùng khi cần thiết

CẤU TRÚC BẮT BUỘC:
- Title slide
- Agenda/Outline slide  
- Concept slides (lý thuyết)
- Analysis/data slide (nếu có)
- Example/case study slide
- Conclusion slide

OUTPUT: CHỈ mã LaTeX thuần, KHÔNG có giải thích, KHÔNG có markdown.

Chủ đề: {topic}
Số slide mong muốn: {num_slides}
Theme: {theme}
Mức độ: {level}
Ngôn ngữ: {language}
"""

class SlideAgent:
    """Agent for generating LaTeX Beamer slides"""
    
    def __init__(self):
        self.llm = llm_service.llm
    
    async def generate_slides(
        self,
        topic: str,
        num_slides: int = 10,
        theme: str = "Madrid",
        level: str = "intermediate",
        language: str = "vietnamese",
        include_examples: bool = True
    ) -> str:
        """
        Generate LaTeX Beamer slides
        
        Args:
            topic: Slide topic
            num_slides: Desired number of slides
            theme: Beamer theme (Madrid, Berlin, CambridgeUS, etc.)
            level: Content level (basic, intermediate, advanced)
            language: Language (vietnamese, english)
            include_examples: Whether to include examples
        
        Returns:
            Complete LaTeX code
        """
        try:
            # Build prompt
            prompt = SLIDE_GENERATION_PROMPT.format(
                topic=topic,
                num_slides=num_slides,
                theme=theme,
                level=level,
                language=language
            )
            
            if not include_examples:
                prompt += "\n\nLưu ý: KHÔNG thêm slide ví dụ/case study."
            
            # Generate LaTeX
            latex_code = llm_service.generate_response(
                prompt=prompt,
                system_message="Bạn là chuyên gia tạo slide LaTeX Beamer. Chỉ output mã LaTeX, không giải thích."
            )
            
            # Clean up the response (remove markdown code blocks if any)
            latex_code = latex_code.replace("```latex", "").replace("```", "").strip()
            
            logger.info(f"Slides generated successfully for topic: {topic}")
            return latex_code
        
        except Exception as e:
            logger.error(f"Error generating slides: {str(e)}")
            raise

# Singleton instance
slide_agent = SlideAgent()
