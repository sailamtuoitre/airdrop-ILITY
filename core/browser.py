import os
import time

from DrissionPage import ChromiumOptions, ChromiumPage

from config import settings
from core.genlogin import GenloginAuth
from core.logger import logger


class BrowserManager:
    def __init__(self):
        self.options = ChromiumOptions()
        self.page = None

        # 1. Tích hợp Genlogin (Bắt buộc)
        logger.info("Bắt đầu quá trình khởi tạo kết nối với Genlogin...")
        profile_id = os.getenv("GENLOGIN_PROFILE_ID")
        
        if not profile_id:
            logger.error("Không tìm thấy GENLOGIN_PROFILE_ID trong cấu hình môi trường (.env).")
            raise ValueError("Lỗi: Không tìm thấy GENLOGIN_PROFILE_ID trong .env. Tool này yêu cầu chạy qua Genlogin.")

        logger.info(f"Phát hiện GENLOGIN_PROFILE_ID: {profile_id}. Đang tiến hành xác thực...")
        gen_auth = GenloginAuth()
        
        try:
            logger.info("Đang gọi API để khởi chạy Profile trên Genlogin...")
            start_time = time.time()
            remote_addr = gen_auth.start_profile(profile_id)
            elapsed_time = time.time() - start_time
            logger.info(f"Thời gian chờ Genlogin phản hồi: {elapsed_time:.2f} giây.")
        except Exception as e:
            logger.error(f"Ngoại lệ (Exception) xảy ra trong quá trình gọi Genlogin: {str(e)}")
            raise Exception(f"Lỗi hệ thống khi tương tác với Genlogin: {str(e)}")
        
        if not remote_addr:
            logger.error("Genlogin không trả về địa chỉ kết nối (remote_addr là None hoặc rỗng).")
            raise Exception("Lỗi: Không thể khởi chạy hoặc kết nối tới Genlogin. Vui lòng kiểm tra lại Username, Password và Profile ID trong file .env.")

        logger.info(f"Profile đã sẵn sàng. Kết nối DrissionPage tới địa chỉ: {remote_addr}")
        self.options.set_address(remote_addr)

        # 2. Khởi tạo ChromiumPage
        try:
            self.page = ChromiumPage(self.options)
            logger.info("Kết nối trình duyệt Genlogin thành công.")
        except Exception as e:
            logger.error(f"Lỗi khởi tạo trình duyệt kết nối với Genlogin: {str(e)}")
            raise

    def wait_and_click(self, locator, name, timeout=None):
        """Hàm click thông minh sử dụng DrissionPage."""
        timeout = timeout or settings.TIMEOUT
        logger.info(f"Đang thao tác: {name}")

        # Chờ phần tử xuất hiện
        ele = self.page.wait.ele_displayed(locator, timeout=timeout)
        if ele:
            try:
                # Cuộn tới phần tử để đảm bảo nó nằm trong vùng nhìn thấy
                ele.scroll.to_see()
                # Thử click bình thường
                ele.click(timeout=2)
            except Exception:
                logger.warning(
                    f"Click thường thất bại cho {name}, thử click bằng JavaScript."
                )
                ele.click(by_js=True)

            time.sleep(0.5)  # Để giao diện phản hồi
            return ele
        else:
            raise Exception(
                f"Lỗi: Không tìm thấy {name} với locator [{locator}] sau {timeout}s"
            )

    def wait_and_input(self, locator, text, name, timeout=None):
        """Hàm nhập liệu thông minh sử dụng DrissionPage."""
        timeout = timeout or settings.TIMEOUT
        logger.info(f"Nhập dữ liệu vào {name}")

        ele = self.page.wait.ele_displayed(locator, timeout=timeout)
        if ele:
            ele.scroll.to_see()
            ele.click()  # Click để focus
            ele.clear()  # Xóa nội dung cũ
            ele.input(text)
            return ele
        else:
            raise Exception(f"Lỗi: Không thấy ô nhập {name} với locator [{locator}]")

    def close(self):
        if self.page:
            self.page.quit()
            logger.info("Đã đóng trình duyệt.")
