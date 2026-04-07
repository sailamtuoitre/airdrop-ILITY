# Mô Tả Hệ Thống (System Description) - Auto Airdrop Tool (V3 - Integrated Ref)

## 1. Tổng quan hệ thống (Overview)

**Mục đích:** Hệ thống tự động hóa hoàn toàn quy trình tương tác và claim airdrop trên hai nền tảng mục tiêu:
1. [https://hub.ility.xyz/trade](https://hub.ility.xyz/trade) (Luồng gốc ILITY).
2. [https://airdrop.ility.xyz](https://airdrop.ility.xyz) (Kịch bản tích hợp Ref).

Hệ thống tích hợp sâu với trình duyệt Genlogin để quản lý profile chống phát hiện.

**Công nghệ lõi:**
- **Ngôn ngữ:** Python 3.9+
- **Thư viện điều khiển:** `DrissionPage`. Sử dụng cơ chế điều khiển trình duyệt hiện đại (CDP), không phụ thuộc WebDriver, giúp vượt qua các rào cản anti-bot (Cloudflare, v.v.).

**Tính năng nâng cao (Rà soát V3):**
- **Smart Interaction:** Tự động cuộn (`scroll.to_see()`) tới phần tử trước khi thao tác. Cơ chế **Smart Click** tự động chuyển sang JavaScript click nếu click chuột thông thường bị che khuất.
- **Simulate Human Actions:** Giả lập thao tác bàn phím thực tế, đặc biệt là tổ hợp phím **Ctrl + V** để dán nội dung từ clipboard một cách tự nhiên.
- **Anti-Bot Evasion:** Vô hiệu hóa `AutomationControlled` và các cờ nhận diện bot của trình duyệt.
- **Automated Genlogin Auth:** Thay thế Token tĩnh bằng cơ chế đăng nhập Username/Password tự động để lấy Token mới nhất và khởi chạy Profile ID theo yêu cầu.

---

## 2. Kiến trúc thư mục (Directory Structure)

Dự án được tinh gọn, loại bỏ các thành phần dư thừa để tránh xung đột:

```text
airdrop_tool/
├── .env                    # Cấu hình tài khoản, Profile ID và môi trường.
├── .gitignore              # Bảo vệ các file nhạy cảm (.env, logs, __pycache__).
├── main.py                 # Entry point khởi chạy toàn bộ hệ thống.
├── SYSTEM_DESCRIPTION.md   # Tài liệu mô tả hệ thống (file này).
├── config/                 
│   └── settings.py         # Quản lý tập trung XPath (Locators) cho cả ILITY và REF.
├── core/
│   ├── browser.py          # BrowserManager: Quản lý kết nối Genlogin và các hàm Smart Click/Input.
│   ├── genlogin.py         # GenloginAuth: Tự động đăng nhập API và quản lý Profile.
│   ├── actions.py          # AirdropActions: Logic nghiệp vụ cho ILITY (b1, b2) và REF (b0-b3).
│   ├── workflow.py         # Bộ điều phối luồng (Orchestrator) chạy nối tiếp 2 kịch bản.
│   └── logger.py           # Hệ thống ghi log (Console + File).
├── utils/
│   ├── random_data.py      # Sinh tên và nội dung văn bản (<240 từ) ngẫu nhiên.
│   └── file_upload.py      # Tự động tạo ảnh đại diện placeholder (Pillow).
├── logs/                   # Lưu trữ lịch sử chạy (airdrop_tool.log).
└── temp_images/            # Lưu trữ ảnh tạm thời để upload.
```

---

## 3. Luồng xử lý chính (Main Workflow)

### Giai đoạn 0: Khởi động (Pre-init)
1. Script thực hiện login vào Genlogin API bằng **Username/Password**.
2. Lấy Access Token và gửi lệnh **Start Profile** cho ID tương ứng.
3. Trình duyệt mở ra, `DrissionPage` kết nối thông qua địa chỉ Remote Debugging.

### Giai đoạn 1: Cập nhật Profile ILITY (Step 1)
- **1.1 - 1.2:** Mở menu, sinh và nhập **Tên ngẫu nhiên** (6-10 ký tự).
- **1.3:** Tự động tạo ảnh màu ngẫu nhiên (nếu chưa có) và thực hiện **Upload** thông qua cơ chế `set.upload_files()`.
- **1.4 - 1.6:** Thực hiện chuỗi xác nhận hoàn tất thông tin cá nhân.

### Giai đoạn 2: Tương tác nội dung ILITY (Step 2)
- **2.1 - 2.3:** Mở phần đăng bài, tick checkbox chấp thuận và chuyển bước.
- **2.4:** Sinh nội dung mô tả crypto ngẫu nhiên và nhập vào `textarea` (Sử dụng `clear()` và `input()`).
- **2.5:** Click **Submit** để gửi dữ liệu lên hệ thống.

### Giai đoạn 3: Kịch bản tích hợp Ref (Step 3)
- **3.1 (b0):** Điều hướng sang `https://airdrop.ility.xyz` và click vào link mục tiêu.
- **3.2 (b1):** Click nút **Copy** để lấy dữ liệu vào clipboard.
- **3.3 (b2):** Click vào ô TextBox đích và thực hiện tổ hợp phím **Ctrl + V** để dán nội dung vừa copy.
- **3.4 (b3):** Click nút **Enter** để hoàn tất nhiệm vụ.

---

## 4. Cơ chế tương tác thông minh (Smart Mechanism)

### 4.1. BrowserManager (`core/browser.py`)
- **wait_and_click:**
    1. Chờ phần tử hiển thị.
    2. Cuộn phần tử vào vùng nhìn thấy.
    3. Click chuột. Nếu lỗi, click bằng JavaScript (`by_js=True`).
- **wait_and_input:**
    1. Click để focus.
    2. Xóa sạch nội dung cũ bằng `clear()`.
    3. Nhập dữ liệu mới.

### 4.2. Giả lập Bàn phím (Keyboard Simulation)
- Sử dụng `ele.input((Keys.CTRL, 'v'))` để thực hiện thao tác dán nội dung từ clipboard hệ thống vào các phần tử nhập liệu, vượt qua một số rào cản kiểm soát sự kiện nhập liệu của các framework web hiện đại.

### 4.3. Genlogin Auth (`core/genlogin.py`)
- Tự động hóa hoàn toàn việc quản lý phiên đăng nhập Genlogin.
- Trả về địa chỉ Debug để trình duyệt kết nối trực tiếp vào Profile đang chạy, giữ nguyên session và cookie của người dùng.

---

## 5. Cấu hình (.env)

Hệ thống yêu cầu các thông tin sau trong file `.env`:

```ini
GENLOGIN_USERNAME=email@example.com
GENLOGIN_PASSWORD=mat_khau_cua_ban
GENLOGIN_PROFILE_ID=25840666  # ID profile thực tế của bạn

HEADLESS=False
TIMEOUT=15
DEFAULT_AVATAR_PATH=temp_images/default_avatar.png
```

---

## 6. Xử lý lỗi và An toàn dữ liệu

- **Logging:** Mọi bước đi của bot đều được ghi lại với nhãn thời gian và mức độ quan trọng (INFO, WARNING, ERROR).
- **Graceful Shutdown:** Luôn đảm bảo tài nguyên được giải phóng khi kết thúc quy trình hoặc gặp lỗi ngoại lệ.
- **Git Safety:** File `.gitignore` được thiết lập nghiêm ngặt để không bao giờ đẩy thông tin đăng nhập cá nhân lên các kho lưu trữ công khai.

---

## 7. Hướng dẫn chạy nhanh

1. Cài đặt Python 3.9+.
2. Cài đặt thư viện: `pip install DrissionPage requests python-dotenv Pillow`.
3. Điền thông tin vào `.env`.
4. Chạy lệnh: `python main.py`.
