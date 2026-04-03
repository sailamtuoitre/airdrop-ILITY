import time
import os
from DrissionPage import ChromiumPage, ChromiumOptions
from core.logger import logger
from config import settings

class BrowserManager:
    def __init__(self):
        self.options = ChromiumOptions()
        if settings.HEADLESS:
            self.options.set_argument('--headless')
        self.options.set_argument('--no-sandbox')
        
        user_data = os.getenv('BROWSER_USER_DATA_DIR')
        if user_data:
            self.options.set_user_data_path(user_data)
            
        self.page = ChromiumPage(self.options)

    def wait_and_click(self, xpath, name, timeout=None):
        timeout = timeout or settings.TIMEOUT
        logger.info(f"Đang chờ click: {name}")
        ele = self.page.wait.ele_displayed(xpath, timeout=timeout)
        if ele:
            try:
                ele.click()
            except Exception:
                logger.warning(f"Click bình thường thất bại cho {name}, thử lại bằng JS.")
                ele.click(by_js=True)
            time.sleep(0.5)
            return ele
        else:
            raise Exception(f"Thất bại: Không thấy {name} ({xpath}) sau {timeout}s")

    def wait_and_input(self, xpath, text, name, timeout=None):
        timeout = timeout or settings.TIMEOUT
        logger.info(f"Đang nhập liệu {name}")
        ele = self.page.wait.ele_displayed(xpath, timeout=timeout)
        if ele:
            ele.click()
            ele.input(text)
            time.sleep(0.5)
            return ele
        else:
            raise Exception(f"Thất bại: Không thấy ô nhập {name} ({xpath})")
            
    def close(self):
        self.page.quit()
