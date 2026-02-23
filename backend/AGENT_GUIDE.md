# 🤖 Hướng Dẫn Sử Dụng Lõi AI Agent Tạo Slide Kinh Tế

## 📖 Tổng Quan

Lõi AI Agent được thiết kế với **kiến trúc 3 giai đoạn (Multi-Stage Pipeline)** để tạo slide LaTeX Beamer chất lượng cao về các chủ đề Kinh tế học.

### 🏗️ Kiến Trúc Hệ Thống

```
┌─────────────────────────────────────────────────────────┐
│          ECONOMICS AI SLIDE GENERATION AGENT             │
└─────────────────────────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│   STAGE 1    │    │   STAGE 2    │    │   STAGE 3    │
│   Planning   │───▶│  Generation  │───▶│   Assembly   │
│              │    │              │    │              │
│ • Phân tích  │    │ • Tạo từng   │    │ • Kết hợp    │
│   chủ đề     │    │   slide      │    │   slides     │
│ • Lập outline│    │ • Validate   │    │ • Optimize   │
│ • Phân loại  │    │   LaTeX      │    │ • Export     │
└──────────────┘    └──────────────┘    └──────────────┘
        │                   │                   │
        └───────────────────┴───────────────────┘
                            │
                            ▼
                    ┌──────────────┐
                    │ LaTeX Output │
                    │   + Outline  │
                    └──────────────┘
```

## 🎯 Các Tính Năng Chính

### 1. **Multi-Stage Pipeline**

#### Stage 1: Content Planning
- Phân tích chủ đề và phân loại (Micro/Macro/Finance/Marketing)
- Tạo outline chi tiết với JSON structure
- Xác định loại slide phù hợp (concept, theory, analysis, example, case_study)
- Phân bổ nội dung theo mức độ (basic/intermediate/advanced)

#### Stage 2: Slide Generation
- Tạo từng slide riêng lẻ với prompt chuyên biệt
- Áp dụng template theo loại slide
- Validation và cleanup LaTeX code
- Fallback mechanism khi generation thất bại

#### Stage 3: Document Assembly
- Kết hợp tất cả slides thành document hoàn chỉnh
- Thêm preamble, packages, theme
- Optimize code (remove duplicates, fix formatting)
- Final validation

### 2. **Economics Knowledge Base**

Hệ thống kiến thức chuyên ngành với:
- **Topic Categories**: Micro, Macro, Finance, Marketing, Business, Econometrics
- **Domain Templates**: Cấu trúc slide theo từng lĩnh vực
- **Formula Library**: Công thức phổ biến (GDP, Elasticity, NPV, CAPM, etc.)
- **Concept Maps**: Khái niệm liên quan và keyword mapping

### 3. **RAG Integration**

- Tích hợp với vector store để lấy context từ tài liệu
- Enhance prompt với thông tin relevant từ PDF/DOCX
- Personalized content dựa trên tài liệu người dùng upload

### 4. **Adaptive Content Generation**

- **Level Adaptation**:
  - `basic`: Khái niệm cơ bản, định nghĩa đơn giản
  - `intermediate`: Thêm phân tích, công thức, ví dụ
  - `advanced`: Case study, mô hình phức tạp, nghiên cứu

- **Language Support**: Vietnamese (primary), English (secondary)

## 📂 Cấu Trúc File

```
backend/app/agents/
├── economics_slide_agent.py      # Main agent với multi-stage pipeline
├── economics_knowledge.py        # Domain knowledge base
├── slide_agent.py                # Legacy agent (fallback)
└── chat_agent.py                 # Chat agent (separate)
```

## 🚀 Cách Sử Dụng

### 1. Import Agent

```python
from app.agents.economics_slide_agent import economics_slide_agent
from app.agents.economics_knowledge import economics_kb
```

### 2. Tạo Slide Cơ Bản

```python
result = await economics_slide_agent.generate_slides(
    topic="Cung và Cầu trong Kinh tế Vi mô",
    num_slides=10,
    theme="Madrid",
    level="intermediate",
    language="vietnamese",
    include_examples=True
)

# Kết quả trả về
{
    "latex_code": "\\documentclass[aspectratio=169]{beamer}...",
    "outline": {
        "title": "Cung và Cầu trong Kinh tế Vi mô",
        "slides": [...]
    },
    "num_slides": 10,
    "metadata": {
        "topic": "...",
        "theme": "Madrid",
        "level": "intermediate"
    }
}
```

### 3. Tạo Slide Với RAG Context

```python
# Lấy context từ vector store
from app.services.document_service import DocumentService

doc_service = DocumentService()
search_results = doc_service.search_documents("cung cầu", k=5)
context = "\n\n".join([r["content"] for r in search_results])

# Generate với context
result = await economics_slide_agent.generate_slides(
    topic="Cung và Cầu",
    num_slides=12,
    level="advanced",
    context=context  # ← RAG context
)
```

### 4. Sử Dụng Knowledge Base

```python
# Detect topic category
category = economics_kb.get_topic_category("lạm phát và thất nghiệp")
# Output: "macroeconomics"

# Get recommended concepts
concepts = economics_kb.get_recommended_concepts("finance")
# Output: ["Time Value of Money", "Risk & Return", ...]

# Get formulas
formulas = economics_kb.get_relevant_formulas("macroeconomics")
# Output: {"gdp": "GDP = C + I + G + (X - M)", ...}
```

## 🎨 Supported Themes

LaTeX Beamer themes:
- **Madrid** (default)
- Berlin
- CambridgeUS
- Warsaw
- Copenhagen
- Singapore

## 📊 Slide Types

1. **title** - Title slide với tên bài trình bày
2. **outline** - Table of contents
3. **concept** - Định nghĩa khái niệm
4. **theory** - Lý thuyết và mô hình
5. **analysis** - Phân tích dữ liệu
6. **example** - Ví dụ thực tế
7. **case_study** - Nghiên cứu tình huống
8. **data** - Biểu đồ và số liệu
9. **conclusion** - Kết luận và tóm tắt

## 🔧 Advanced Features

### Custom Slide Structure

```python
# Agent tự động áp dụng structure template
structure = economics_kb.get_slide_structure("concept_definition")
# Returns: [
#   "Định nghĩa chính thức",
#   "Giải thích đơn giản",
#   "Các yếu tố cấu thành",
#   "Ví dụ minh họa",
#   "Ý nghĩa"
# ]
```

### Fallback Mechanism

Agent có 2 tầng fallback:
1. **Outline Fallback**: Nếu AI planning thất bại → sử dụng template outline
2. **Frame Fallback**: Nếu slide generation thất bại → tạo simple frame với itemize

### Optimization

Tự động:
- Remove markdown artifacts (```latex)
- Fix escape characters
- Remove excessive newlines
- Validate frame structure
- Ensure UTF-8 encoding

## 📝 Ví Dụ Thực Tế

### Ví dụ 1: Slide Microeconomics

```python
result = await economics_slide_agent.generate_slides(
    topic="Độ co giãn của cầu",
    num_slides=8,
    theme="Berlin",
    level="intermediate",
    language="vietnamese",
    include_examples=True
)

# Slides tự động bao gồm:
# 1. Title: "Độ co giãn của cầu"
# 2. Outline
# 3. Định nghĩa độ co giãn
# 4. Công thức Ed = %ΔQd / %ΔP
# 5. Phân loại: co giãn đàn hồi, không đàn hồi
# 6. Các yếu tố ảnh hưởng
# 7. Ví dụ thực tế (điện thoại, muối ăn)
# 8. Kết luận
```

### Ví dụ 2: Slide Finance với RAG

```python
# User đã upload tài liệu về CAPM
result = await economics_slide_agent.generate_slides(
    topic="Capital Asset Pricing Model",
    num_slides=15,
    level="advanced",
    language="vietnamese",
    context=uploaded_document_context
)

# Slides sẽ dựa trên nội dung tài liệu đã upload
```

## 🐛 Debugging & Logging

Agent có logging chi tiết:

```python
# Logs hiển thị:
# 🎯 Starting slide generation for: {topic} ({level})
# 📋 Content outline created: {num} slides
#   ✓ Slide 1: {title}
#   ✓ Slide 2: {title}
# ✅ Generated {num} slides successfully
```

## 🔐 Best Practices

1. **Always specify level**: Basic cho sinh viên, Advanced cho nghiên cứu
2. **Use RAG when available**: Context từ tài liệu giúp slide chất lượng hơn
3. **Keep num_slides reasonable**: 8-15 slides optimal
4. **Include examples**: `include_examples=True` cho slide dễ hiểu
5. **Match theme with purpose**: Madrid (professional), Berlin (academic)

## 🚨 Error Handling

Agent tự động xử lý lỗi:
- JSON parsing errors → Fallback outline
- LaTeX generation errors → Fallback frames
- API timeout → Retry với simplified prompt
- Empty context → Generate without RAG

## 📈 Performance

- **Average generation time**: 15-30s cho 10 slides
- **Success rate**: 95%+ với fallback mechanism
- **Token usage**: ~2000-5000 tokens per generation
- **Cache**: Outline được cache để tái sử dụng

## 🔮 Future Enhancements

- [ ] Diagram generation (TikZ plots)
- [ ] Multi-language support (English, Chinese)
- [ ] Interactive slides với animations
- [ ] Custom template upload
- [ ] Slide versioning và editing

## 📞 Support

Nếu gặp vấn đề:
1. Check logs: `./logs/app.log`
2. Validate `.env` có `GOOGLE_API_KEY`
3. Test với simple topic trước
4. Fallback sang `slide_agent.py` nếu cần

---

**Version**: 1.0.0  
**Last Updated**: January 2026  
**Author**: AI Economics Assistant Team
