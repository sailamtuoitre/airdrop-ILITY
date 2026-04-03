# Mô Tả Hệ Thống (System Description) - Auto Airdrop Tool

## 1. Tổng quan hệ thống (Overview)

**Mục đích:** Hệ thống được xây dựng nhằm mục đích tự động hóa quá trình tương tác và claim airdrop trên nền tảng [https://hub.ility.xyz/trade](https://hub.ility.xyz/trade). 

**Công nghệ lõi:**
- **Ngôn ngữ:** Python 3.9+
- **Thư viện điều khiển trình duyệt:** `DrissionPage`.

**Đặc điểm nổi bật:**
- **Mô phỏng hành vi thực:** Hệ thống thực hiện các thao tác click, nhập liệu dựa trên bộ định vị (XPath) được cấu hình sẵn.
- **Sinh dữ liệu động:** Hỗ trợ tạo tên người dùng ngẫu nhiên và các đoạn văn bản mô tả ngẫu nhiên.
- **Xử lý tệp tin:** Tự động tạo và upload ảnh đại diện (avatar).

---

## 2. Kiến trúc thư mục (Directory Structure)

```text
airdrop_tool/
├── .env                    # (Bỏ qua trên git) Chứa cấu hình nhạy cảm.
├── .env.example            # Mẫu file cấu hình môi trường.
├── requirements.txt        # Thư viện Python cần thiết.
├── main.py                 # Entry point để khởi chạy công cụ.
├── SYSTEM_DESCRIPTION.md   # Tài liệu mô tả kiến trúc hệ thống (file này).
├── config/                 
│   └── settings.py         # Quản lý cấu hình, định nghĩa XPath.
├── core/
│   ├── browser.py          # Lớp quản lý trình duyệt.
│   ├── actions.py          # Hành động cụ thể từng bước.
│   ├── workflow.py         # Điều phối luồng chạy chính.
│   └── logger.py           # Logging hệ thống.
├── utils/
│   ├── random_data.py      # Sinh dữ liệu ngẫu nhiên.
│   └── file_upload.py      # Tiện ích xử lý file và ảnh.
├── logs/                   # Log file.
└── temp_images/            # Ảnh mẫu tạm thời.
```

---

## 3. Luồng xử lý chính (Main Workflow)

1. **Khởi tạo:** Mở trình duyệt, truy cập `https://hub.ility.xyz/trade`.
2. **Giai đoạn B1:** 
   - 1.1: Click Main Button.
   - 1.2: Nhập Tên ngẫu nhiên.
   - 1.3: Upload Ảnh profile (sinh tự động nếu chưa có).
   - 1.4-1.6: Thực hiện các click xác nhận.
3. **Giai đoạn B2:**
   - 2.1-2.3: Mở section, tick checkbox, nhấn Next.
   - 2.4: Nhập Mô tả ngẫu nhiên (< 240 ký tự).
   - 2.5: Nhấn Submit hoàn tất.

---

## 4. Hướng dẫn cài đặt và chạy (Setup & Run)

**Yêu cầu:** Python 3.9+ và Chrome/Chromium.

1. **Cài đặt thư viện:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Cấu hình môi trường:**
   - Copy `.env.example` thành `.env` và sửa thông tin nếu cần.

3. **Chạy tool:**
   ```bash
   python main.py
   ```
