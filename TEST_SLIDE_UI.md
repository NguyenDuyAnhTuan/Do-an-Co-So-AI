# 🎨 Test UI for Slide Generation

Đã tạo **2 giao diện** đơn giản để test tính năng tạo slide:

## 1️⃣ Streamlit App (Khuyến nghị) 🌟

### Ưu điểm:
- ✅ Giao diện đẹp, dễ sử dụng
- ✅ Không cần backend API (gọi trực tiếp agent)
- ✅ Real-time preview
- ✅ Download LaTeX file ngay

### Cách chạy:

```powershell
# Cài Streamlit (nếu chưa có)
pip install streamlit

# Chạy app
cd backend
streamlit run test_slide_ui.py
```

**Trình duyệt sẽ tự động mở:** `http://localhost:8501`

### Tính năng:
- 📝 Nhập topic và config
- 📊 Xem outline chi tiết từng slide
- 💻 Preview LaTeX code
- 📥 Download file .tex
- 📈 Metadata và stats

---

## 2️⃣ HTML Standalone (Nếu muốn test với API)

### File: `frontend/test_slide.html`

### Cách dùng:

1. **Chạy backend trước:**
```powershell
cd backend
uvicorn app.main:app --reload
```

2. **Mở file HTML:**
- Double-click `test_slide.html`
- Hoặc: Click chuột phải → Open with → Chrome/Edge

3. **Cần sửa token:**
Mở file HTML, tìm dòng:
```javascript
'Authorization': 'Bearer YOUR_TOKEN_HERE'
```
Thay bằng JWT token thật (lấy từ login API)

### Tính năng:
- 🎨 Giao diện đẹp với gradient
- 📱 Responsive design
- 🔄 Call API real-time
- 📥 Download LaTeX

---

## 🎯 So sánh 2 giao diện

| Tính năng | Streamlit | HTML |
|-----------|-----------|------|
| Cần backend | ❌ Không | ✅ Có |
| Cần login | ❌ Không | ✅ Có |
| Dễ setup | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| Preview outline | ✅ Chi tiết | ❌ Giới hạn |
| Download | ✅ 1 click | ✅ 1 click |
| Real-time | ✅ Có | ✅ Có |

---

## 🚀 Khuyến nghị

**Dùng Streamlit** để test nhanh agent mà không cần:
- Setup database
- Login authentication  
- Chạy full backend

Chỉ cần:
```powershell
pip install streamlit
streamlit run backend/test_slide_ui.py
```

Và nhập topic để test ngay! 🎓

---

## 📸 Screenshots

### Streamlit UI:
- Sidebar: Config parameters
- Main: Outline + LaTeX preview
- Footer: Metadata stats

### HTML UI:
- Form đơn giản
- 3 tabs: Outline, LaTeX, Metadata
- Modern gradient design

---

## 💡 Tips

1. **Test nhanh:** Dùng Streamlit với 8-10 slides
2. **Full test:** Dùng HTML với backend đầy đủ
3. **Debug:** Check console logs trong browser (F12)
4. **LaTeX compile:** Save .tex file → compile với `pdflatex`

---

## ⚠️ Lưu ý

- Streamlit: Cần `GOOGLE_API_KEY` trong `.env`
- HTML: Cần backend running + valid JWT token
- Cả 2 đều cần dependencies được cài (`pip install -r requirements.txt`)
