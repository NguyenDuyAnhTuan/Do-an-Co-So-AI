# 🎓 AI Slide Chatbot - Economics Assistant

AI-powered chatbot chuyên về Kinh tế học, tự động tạo slide LaTeX Beamer từ tài liệu và web.

## 📋 Tính năng chính

### 💬 **Chatbot Kinh tế thông minh**
- Trả lời câu hỏi về Kinh tế, Tài chính, Kinh doanh, Marketing
- Sử dụng Google Gemini 1.5 Pro
- Hỗ trợ tiếng Việt và tiếng Anh
- Giữ ngữ cảnh cuộc hội thoại

### 📚 **RAG System - Học từ tài liệu**
- **Upload tài liệu**: PDF, DOCX, TXT, CSV
- Tự động chunking văn bản thành các đoạn nhỏ
- Embedding với Google Gemini và lưu vào FAISS vector store
- **Persistent storage**: Dữ liệu được lưu vĩnh viễn, không mất khi restart
- Retrieve context thông minh khi trả lời

### 🎨 **Tạo slide tự động**
- Generate LaTeX Beamer slides với cấu trúc hoàn chỉnh
- Tùy chỉnh: theme, số slide, mức độ (basic/intermediate/advanced)
- Anti-overflow: Tự động chia content thành nhiều slide
- Export PDF (cần TeX Live hoặc MiKTeX)

### 🔐 **Quản lý người dùng**
- Đăng ký, đăng nhập với JWT
- Dashboard cá nhân
- Lịch sử chat và slide riêng biệt

## 🏗️ Kiến trúc hệ thống

```
Do-an-Co-So-AI/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI entry point
│   │   ├── core/                # Config, security, dependencies
│   │   ├── api/v1/              # REST API endpoints
│   │   ├── agents/              # LangChain agents (chat, slide)
│   │   ├── rag/                 # RAG system (loader, splitter, embeddings, vector_store, web_scraper)
│   │   ├── services/            # Business logic (LLM service)
│   │   ├── models/              # SQLAlchemy models
│   │   ├── schemas/             # Pydantic schemas
│   │   └── crud/                # Database operations
│ **Python 3.10 - 3.12** (khuyến nghị 3.10 hoặc 3.11)
  - ⚠️ Python 3.13+ có issue với một số dependencies
- **PostgreSQL 15+**
- **TeX Live** hoặc **MiKTeX** (để compile PDF từ LaTeX)

### Frontend
- **Node.js 18+**
- **npm** hoặc **yarn**

### API Keys
- **Google Gemini API Key** (miễn phí): https://makersuite.google.com/app/apikeyvices/            # API client, auth
│   │   └── contexts/            # React contexts
│   └── package.json
│
├── data/
│   ├── uploads/                 # User uploaded files
│   ├── vector_store/            # FAISS embeddings
│   └── web_cache/               # Scraped websites cache
│
├── outputs/
│   ├── latex/                   # Generated .tex files
│   └── pdf/                     # Compiled PDF slides
│
└── logs/                        # Application logs
```

## 🚀 Yêu cầu hệ thống

### Backend
- Python 3.10+
- PostgreSQL 15+
- TeX Live (cho pdflatex)

### Frontend
- Node.js 18+
- npm hoặc yarn

## ⚙️ Cài đặt

### 1. Clone repository

```bash
git cloTạo môi trường ảo và cài đặt Backend

```powershell
# Tạo virtual environment
python -m venv venv

# Kích hoạt venv (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# Nếu bị lỗi execution policy:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Di chuyển vào backend và cài đặt
cd backend
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Cấu hình Database và API Keys

```powershell
# Tạo PostgreSQL database
psql -U postgres
CREATE DATABASE ai_slide_db;
\q

# Copy và cấu hình .env
cd ..
cp .env.example .env
```

**Chỉnh sửa file `.env`:**
```env
# Thay đổi những dòng sau
GOOGLE_API_KEY=your-actual-gemini-api-key-here
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/ai_slide_db
SECRET_KEY=your-random-secret-key-at-least-32-chars
```

### 4. Chạy Database Migrations

```powershell
cd backend
alembic upgrade head
``` chi tiết

### Gemini API Key

1. Truy cập: https://makersuite.google.com/app/apikey
2. Đăng nhập Google Account
3. Nhấn **"Create API Key"**
4. Copy key và paste vào `.env`:
   ```env
   GOOGLE_API_KEY=AIzaSy...
   ```

### PostgreSQL Setup

**Windows:**
```powershell
# Download: https://www.postgresql.org/download/windows/
# Hoặc dùng chocolatey:
choco install postgresql

# Khởi động service
Start-Service postgresql-x64-15

# Tạo database
psql -U postgres
CREATE DATABASE ai_slide_db;
\q
```

**Config trong `.env`:**
```env
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/ai_slide_db
```

### LaTeX Setup (Optional - cho PDF export)

**Windows:**
```powershell
# MiKTeX (nhỏ gọn, ~200MB)
choco install miktex

# Hoặc TeX Live (đầy đủ, ~4GB)
choco install texlive
```powershell
# Mở terminal mới
cd frontend

# Cài Hướng dẫn sử dụng

### 1️⃣ Đăng ký và đăng nhập

1. Truy cập http://localhost:3000
2. Đăng ký tài khoản mới
3. Đăng nhập vào Dashboard

### 2️⃣ Upload tài liệu

```bash
# Via Web UI
Dashboard → Upload File → Chọn file PDF/DOCX/TXT/CSV

# Via API
curl -X POST http://localhost:8000/api/v1/documents/upload \
  -F "file=@giaotrinhkinhtehoc.pdf"
```

**✅ Hỗ trợ nhiều file:**
- Upload 1 file hoặc 50 file đều được
- Mỗi file tự động:
  1. Parse nội dung (PDF/DOCX/TXT/CSV)
  2. Chia thành chunks (1000 chars/chunk, overlap 200)
  3. Embedding với Gemini
  4. Lưu vào FAISS vector store tại `data/vector_store/`
  5. Metadata lưu vào PostgreSQL

**💾 Persistent Storage:**
- File gốc: `data/uploads/` (không mất)
- Embeddings: `data/vector_store/` (FAISS index lưu vĩnh viễn)
- Metadata: PostgreSQL database
- ⚠️ Restart server → Tự động load lại tất cả dữ liệu

### 3️⃣ Chat với AI

Đặt câu hỏi về Kinh tế:
```
- "Giải thích về lạm phát ở Việt Nam"
- "So sánh GDP và GNP, cho ví dụ"
- "Phân tích cung cầu thị trường lao động"
- "Tổng hợp thông tin từ tài liệu đã upload"
```

AI sẽ trả lời dựa trên:
- Kiến thức của Gemini
- Tài liệu bạn đã upload
- Dữ liệu từ web đã scrape

### 4️⃣ Tạo slide tự động

```bash
# Via Web UI
Chat → Nhập: "Tạo slide về Lý thuyết Cung Cầu, 10 slides, theme Madrid"

# Via API
curl -X POST http://localhost:8000/api/v1/slides/generate \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Lý thuyết Cung - Cầu",
    "num_slides": 10,
    "theme": "Madrid",
    "level": "intermediate",
    "language": "vietnamese",
    "include_examples": true
  }'
```

**Output:**
- File `.tex` trong `outputs/latex framework
- **Google Gemini 1.5 Pro**: Chat completion và embeddings
- **PostgreSQL**: Relational database
- **SQLAlchemy + Alembic**: ORM và migrations
- **FAISS**: Vector database cho RAG (persistent storage)
- **PyPDF, python-docx**: Document parsing
- **PyLaTeX**: LaTeX generation
## 📖 Sử dụng

### 1. Đăng ký / Đăng nhập

Truy cập `http://localhost:3000` và tạo tài khoản.

### 2. Upload tài liệu

- Vào Dashboard → Upload File
- Hỗ trợ: PDF, DOCX, TXT, CSV
- Tài liệu sẽ được xử lý và lưu vào vector database

### 3. Chat với AI

Đặt câu hỏi về Kinh tế, ví dụ:
- "Giải thích về lạm phát"
- "So sánh GDP và GNP"
- "Phân tích cung cầu thị trường"

### 4. Tạo slide

```
Tạo slide về "Lý thuyết Cung - Cầu", 10 slides, theme Madrid
```

AI sẽ tạo file LaTeX và PDF tự động.

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## 📚 Tech Stack

### Backend
- **FastAPI**: Web framework
- **LangChain**: LLM orchestration
- **Google Gemini**: LLM và embeddings
- **SQLAlchemy**: ORM
- **Alembic**: Database migrations
- **PostgreSQL**: Database
- **FAISS**: Vector store
- **PyPDF2**: PDF processing
- **python-docx**: DOCX processing

### Frontend
- **React 18**: UI framework
- **Vite**: Build tool
- **React Router**: Routing
- **Axios**: HTTP client
- **TailwindCSS**: Styling

## 🛣️ Roadmap

- [ ] Hỗ trợ multiple LLM providers
- [ ] Web scraping từ trang kinh tế
- [ ] Export PowerPoint (.pptx)
- [ ] Voice input/output
- [ ] Mobile app

## 📄 License

MIT License

## 👥 Contributors

- Nguyen Duy Anh Tuan

## 📧 Liên hệ

- GitHub: [@NguyenDuyAnhTuan](https://github.com/NguyenDuyAnhTuan)

---

Made with ❤️ for Economics students
