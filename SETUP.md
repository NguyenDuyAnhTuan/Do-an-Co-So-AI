# 🚀 Hướng dẫn Setup Dự án - AI Slide Chatbot

## ⚠️ Yêu cầu trước khi bắt đầu

- ✅ **Python 3.10 - 3.12** (khuyến nghị 3.10 hoặc 3.11)
- ✅ **PostgreSQL 15+** đã cài đặt
- ✅ **Node.js 18+** đã cài đặt
- ✅ **Google Gemini API Key** (miễn phí)
- ⚠️ **TeX Live** hoặc **MiKTeX** (optional, để export PDF)

---

## 1️⃣ Tạo môi trường ảo (Virtual Environment)

```powershell
# Di chuyển vào thư mục dự án
cd Do-an-Co-So-AI

# Tạo venv
python -m venv venv
```

**✅ Kết quả:** Thư mục `venv/` được tạo (đã bị git ignore)

---

## 2️⃣ Kích hoạt môi trường ảo

```powershell
# Windows PowerShell
.\venv\Scripts\Activate.ps1
```

**Nếu gặp lỗi execution policy:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
# Sau đó chạy lại: .\venv\Scripts\Activate.ps1
```

**✅ Kiểm tra:** Prompt sẽ có `(venv)` ở đầu
```
(venv) PS C:\Users\Admin\Desktop\doancoso\Do-an-Co-So-AI>
```

---

## 3️⃣ Cài đặt thư viện Backend

```powershell
# Di chuyển vào thư mục backend
cd backend

# Upgrade pip lên version mới nhất
python -m pip install --upgrade pip

# Cài đặt tất cả dependencies (có thể mất 3-5 phút)
pip install -r requirements.txt
```

**✅ Packages được cài:**
- FastAPI, Uvicorn (Web server)
- LangChain + Google Gemini AI
- PostgreSQL driver (psycopg)
- FAISS (Vector store)
- PyPDF, python-docx (Document processing)
- BeautifulSoup4, Selenium (Web scraping)
- PyLaTeX (LaTeX generation)

---

## 4️⃣ Cấu hình PostgreSQL

### A. Cài đặt PostgreSQL (nếu chưa có)

**Cách 1: Download installer**
```powershell
# Tải từ: https://www.postgresql.org/download/windows/
# Chọn phiên bản 15 hoặc mới hơn
# Trong quá trình cài, nhớ password của user postgres
```

**Cách 2: Dùng Chocolatey**
```powershell
choco install postgresql
```

### B. Khởi động PostgreSQL service

```powershell
# Kiểm tra service có chạy không
Get-Service postgresql*

# Quay về thư mục gốc
cd ..

# Copy file .env.example thành .env
cp .env.example .env
```

**Mở file `.env` và chỉnh sửa:**

### 🔑 Bắt buộc thay đổi:

#### 1. **Google Gemini API Key**
```env
GOOGLE_API_KEY=your-actual-gemini-api-key-here
```

**Lấy API key:**
1. Truy cập: https://makersuite.google.com/app/apikey
2. Đăng nhập Google Account
3. Click **"Create API Key"**
4. Copy và paste vào `.env`

#### 2. **Database URL**
```env
DATABASE_URL=postgresql://postgres:your_postgres_password@localhost:5432/ai_slide_db
```
Thay `your_postgres_password` bằng password PostgreSQL của bạn

#### 3. **Secret Key** (cho JWT)
```env
SECRET_KEY=your-random-secret-key-minimum-32-characters-long
```
Tạo random string bằng:
```powershell
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 📝 Có thể giữ nguyên (hoặc tùy chỉnh):
```env
DEBUG=True
BACKEND_PORT=8000
FRONTEND_URL=http://localhost:3000
GEMINI_MODEL=gemini-1.5-pro
```

**✅ Kết quả:** File `.env` đã cấu hình xong (không bị push lên Git)

---6️⃣ Chạy Database Migrations

```powershell
# Đảm bảo đang trong thư mục backend với venv đã kích hoạt
cd backend

# Chạy migrations (tạo tables trong database)
alembic upgrade head
```

**✅ Kết quả:** Database schema được tạo (users, documents, slides, etc.)

---

## 7️⃣ Chạy Backend Server

```powershell
# Từ thư mục backend (venv đã kích hoạt)
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**✅ Backend chạy thành công khi thấy:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

**🔗 Truy cập:**
- API: http://localhost:8000
- Swagger Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

**⚠️ Lưu ý:** Giữ terminal này mở, mở terminal mới cho bước tiếp theo

---
\q
```

**✅ Kết quả:** Database `ai_slide_db` đã được tạo

---

## 5️⃣ Cấu hình Environment Variables

## 5️⃣ Cấu hình Environment Variables

```powershell
# File .env đã đư
# Di chuyển vào thư mục frontend
cd frontend

# Cài đặt dependencies (có thể mất 2-3 phút)
npm install

# Chạy development server
npm run dev
```

**✅ Frontend chạy thành công khi thấy:**
```
VITE v5.0.11  ready in 1234 ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
  ➜  press h + enter to show help
```

**🔗 Truy cập:** http://localhost:3000

---

## 9️⃣ Kiểm tra hệ thống

### ✅ Backend Health Check
```powershell
curl http://localhost:8000/health
# Kết quả: {"status":"healthy"}
```

### ✅ API Documentation
Truy cập: http://localhost:8000/docs
- Xem tất cả API endpoints
- Test API trực tiếp trên Swagger UI

### ✅ Frontend
Truy cập: http://localhost:3000
- Màn hình Login/Register
- UI hiển thị đúng

---

## 🔟 (Optional) Cài đặt LaTeX để export PDF

### MiKTeX (khuyến nghị - nhỏ gọn)
```powershell
choco install miktex

# Sau khi cài xong, kiểm tra:
pdflatex --version
```

### TeX Live (đầy đủ hơn nhưng nặng ~4GB)
```powershell
choco install texlive
```

**✅ Sau khi cài:** Có thể export slide ra PDF trực tiếp

---

## 🎯 Tóm tắt các lệnh chính

```powershell
# Setup một lần
python -m venv venv
.\venv\Scripts\Activate.ps1
cd backend
pip install -r requirements.txt
cd ..
cp .env.example .env
# (Edit .env file)
cd backend
alembic upgrade head

# Chạy hàng ngày
# Terminal 1 - Backend:
.\venv\Scripts\Activate.ps1
cd backend
uvicorn app.main:app --reload

# Terminal 2 - Frontend:
cd frontend
npm run dev
```

---

Backend sẽ chạy tại: http://localhost:8000

## 8️⃣ Setup Frontend

```powershell
# Mở terminal mới, cd vào thư mục gốc
cd frontend

# Cài đặt dependencies
npm install

# Chạy dev server
npm run dev
```

Frontend sẽ chạy tại: http://localhost:3000

## 9️⃣ Kiểm tra API

Truy cập: http://localhost:8000/docs để xem API documentation (Swagger UI)

## 🔟 Git Workflow

```powershell
# .env và venv đã được ignore, an toàn để commit
git add .
git commit -m "Initial setup"
git push origin main
```

## ✅ Checklist

- [ ] Python 3.10+ đã cài
- [ ] PostgreSQL 15+ đã cài và chạy
- [ ] Virtual environment đã tạo và kích hoạt
- [ ] Backend dependencies đã cài (pip install -r requirements.txt)
- [ ] Frontend dependencies đã cài (npm install)
- [ ] File .env đã cấu hình với Gemini API key
- [ ] Database đã tạo
- [ ] Backend server chạy được (port 8000)
- [ ] Frontend server chạy được (port 3000)

## 🐛 Troubleshooting

### Lỗi "cannot be loaded because running scripts is disabled"
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Lỗi kết nối PostgreSQL
- Kiểm tra PostgreSQL service đã chạy chưa
- Kiểm tra username/password trong DATABASE_URL
- Thử: `psql -U postgres -d ai_slide_db` để test connection

### Lỗi import module
```powershell
# Đảm bảo venv đã kích hoạt
.\venv\Scripts\Activate.ps1

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

## 📚 Next Steps

Sau khi setup xong, bạn có thể:
1. Test API tại http://localhost:8000/docs
2. Bắt đầu implement các endpoints trong `backend/app/api/v1/`
3. Xây dựng UI components trong `frontend/src/components/`
4. Upload tài liệu để train RAG system
