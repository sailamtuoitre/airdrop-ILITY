from config.settings import LOCATORS
from utils.random_data import random_name, random_text
from utils.file_upload import ensure_sample_image
from config import settings
from core.logger import logger

class AirdropActions:
    def __init__(self, browser):
        self.browser = browser

    def execute_step_1(self):
        logger.info("--- BẮT ĐẦU BƯỚC 1 (b1) ---")
        
        # 1.0 Đóng các popup giới thiệu (intro) - Optional
        try:
            self.browser.page.run_js('document.querySelector("body > div.fixed.inset-0.z-\\\\[100\\\\].flex.items-center.justify-center.bg-black\\\\/40.dark\\\\:bg-black\\\\/60.p-4.overflow-y-auto > div > div.flex.items-center.justify-between.px-5.pb-5 > div > button").click()')
        except Exception:
            logger.info("Không tìm thấy nút NEXT lần 1, bỏ qua.")
            
        try:
            self.browser.wait_and_click(LOCATORS["b1_intro_next_2"], "b1.0: Click NEXT lần 2", timeout=8)
        except Exception:
            logger.info("Không tìm thấy nút NEXT lần 2, bỏ qua.")
            
        try:
            self.browser.wait_and_click(LOCATORS["b1_intro_close"], "b1.0: Click CLOSE", timeout=8)
        except Exception:
            logger.info("Không tìm thấy nút CLOSE, bỏ qua.")
        
        # 1.1 Mở bảng thông tin
        self.browser.wait_and_click(LOCATORS["b1_main"], "b1: Mở menu thông tin")
        
        # 1.2 Nhập tên mới
        self.browser.wait_and_click(LOCATORS["b1_1"], "b1.1: Click vào phần tử đầu")
        name = random_name()
        self.browser.wait_and_input(LOCATORS["b1_2_input"], name, "b1.2: Nhập Tên Ngẫu Nhiên")
        
        # 1.3 Upload ảnh Profile (DrissionPage can thiệp upload tại đây)
        logger.info("b1.3: Đang chuẩn bị tệp ảnh để upload.")
        ensure_sample_image(settings.DEFAULT_AVATAR_PATH)
        
        # Thiết lập tệp trước khi click nút kích hoạt hộp thoại chọn file
        self.browser.page.set.upload_files(settings.DEFAULT_AVATAR_PATH)
        self.browser.wait_and_click(LOCATORS["b1_3_avatar"], "b1.3: Click vào ảnh đại diện để upload")
        
        # 1.4 Xác nhận cập nhật
        self.browser.wait_and_click(LOCATORS["b1_4_confirm"], "b1.4: Nút Save")
        
        # 1.5 Chuyển sang phần Faucet
        self.browser.wait_and_click(LOCATORS["b1_5_faucet"], "b1.5: Mở Faucet")
        
        # 1.6 Nhận token testnet
        self.browser.wait_and_click(LOCATORS["b1_6_get_ily"], "b1.6: Nút Get ILY")
        
        # 1.6.1 Đóng popup "Already claimed" nếu có
        try:
            self.browser.wait_and_click(LOCATORS["b1_faucet_ok"], "b1.6.1: Đóng popup Faucet", timeout=5)
        except Exception:
            logger.info("Không thấy popup thông báo Faucet, tiếp tục...")

    def execute_step_2(self):
        logger.info("--- BẮT ĐẦU BƯỚC 2 (b2) ---")
        
        # 2.1 Mở section đăng bài
        self.browser.wait_and_click(LOCATORS["b2_section"], "b2: Section Đăng bài")
        import time
        time.sleep(5)  # Chờ trang Community load hoàn toàn
        
        # 2.2 Mở Form đăng bài
        try:
            self.browser.page.run_js('document.querySelector("button.bg-key, button:has(span:contains(\'Posting\'))").click()')
            logger.info("b2.1: Đã nhấn nút Posting bằng JS.")
        except Exception:
            self.browser.wait_and_click(LOCATORS["b2_1_row"], "b2.1: Mở Form Posting")
        
        # 2.2.1 Xử lý hộp thoại Select Wallet nếu xuất hiện
        try:
            if self.browser.page.wait.ele_displayed(LOCATORS["b2_wallet_continue"], timeout=5):
                logger.info("b2.1.1: Phát hiện hộp thoại Select Wallet.")
                try:
                    self.browser.wait_and_click(LOCATORS["b2_wallet_okx"], "Chọn OKX Wallet", timeout=3)
                except:
                    logger.info("Ví đã được chọn hoặc không tìm thấy locator ví, tiếp tục...")
                self.browser.wait_and_click(LOCATORS["b2_wallet_continue"], "b2.1.2: Nút Continue (Select Wallet)")
                time.sleep(3)
        except Exception as e:
            logger.info(f"Không có hộp thoại Select Wallet hoặc lỗi: {e}")

        # 2.3 Tick Checkbox (Optional nếu không thấy)
        try:
            self.browser.wait_and_click(LOCATORS["b2_2_checkbox"], "b2.2: Tick vào Checkbox", timeout=5)
        except Exception:
            logger.info("Không tìm thấy Checkbox hoặc đã được tích sẵn, bỏ qua...")
        
        # 2.4 Chuyển bước tiếp (Sửa thành Optional)
        try:
            self.browser.wait_and_click(LOCATORS["b2_3_next"], "b2.3: Nút Chuyển tiếp", timeout=5)
            time.sleep(2)  # Chờ textarea hiện ra
        except Exception:
            logger.info("Không tìm thấy nút Next/Continue (Có thể đã vào thẳng form Posting), bỏ qua...")

        # 2.5 Nhập nội dung đăng bài
        description = random_text()
        # Gọi trực tiếp hàm wait_and_input của DrissionPage để gõ phím như người thật (Native Keypress)
        # Giúp web framework React/Vue nhận diện nội dung và kích hoạt nút Post
        self.browser.wait_and_input(LOCATORS["b2_4_textarea"], description, "b2.4: Nhập nội dung văn bản")
        
        # 2.6 Nút Post cuối cùng
        time.sleep(2) # Chờ 2s để framework web nhận diện nội dung và nút Post sáng lên
        
        # Sử dụng wait_and_click bằng thao tác click native
        self.browser.wait_and_click(LOCATORS["b2_5_submit"], "b2.5: Gửi bài (Post)")

    def execute_ref_steps(self):
        logger.info("--- BẮT ĐẦU KỊCH BẢN TÍCH HỢP REF ---")
        import time
        
        # Mở trang airdrop.ility.xyz
        logger.info(f"Điều hướng tới: {settings.REF_TARGET_URL}")
        self.browser.page.get(settings.REF_TARGET_URL)
        time.sleep(3)
        
        # ref_b0: Click link mục tiêu
        self.browser.wait_and_click(LOCATORS["ref_b0_link"], "ref_b0: Click vào link mục tiêu", timeout=10)
        time.sleep(2)
        
        # ref_b1: Click nút Copy
        try:
            self.browser.wait_and_click(LOCATORS["ref_b1_copy"], "ref_b1: Click nút Copy", timeout=5)
        except Exception:
            logger.info("Không tìm thấy nút Copy hoặc đã xử lý...")
        time.sleep(1)
        
        # ref_b2: Click textbox và giả lập Ctrl+V
        logger.info("ref_b2: Click vào textbox và dán nội dung (Ctrl+V)")
        try:
            ele_input = self.browser.page.wait.ele_displayed(LOCATORS["ref_b2_input"], timeout=5)
            if ele_input:
                ele_input.click()
                from DrissionPage.common import Keys
                ele_input.input((Keys.CTRL, 'v'))
        except Exception as e:
            logger.info(f"Lỗi khi dán nội dung (Ctrl+V): {e}")
        time.sleep(1)
        
        # ref_b3: Click nút Enter
        try:
            self.browser.wait_and_click(LOCATORS["ref_b3_enter"], "ref_b3: Click nút Enter", timeout=5)
        except Exception:
            logger.info("Không tìm thấy nút Enter hoặc đã tự động submit...")
        time.sleep(2)
        logger.info("--- HOÀN TẤT KỊCH BẢN REF ---")
