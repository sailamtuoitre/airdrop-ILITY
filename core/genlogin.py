import os

import requests

from core.logger import logger


class GenloginAuth:
    def __init__(self):
        self.base_url = os.getenv("GENLOGIN_BASE_URL", "http://localhost:55550")
        self.username = os.getenv("GENLOGIN_USERNAME")
        self.password = os.getenv("GENLOGIN_PASSWORD")
        self.token = None

    def login(self):
        """Đăng nhập bằng Username/Password để lấy Token mới."""
        logger.info(f"Đang thực hiện đăng nhập Genlogin cho tài khoản: {self.username}")
        url = f"{self.base_url}/backend/auth/login"
        payload = {"username": self.username, "password": self.password}
        try:
            response = requests.post(url, json=payload, timeout=10)
            if response.status_code == 200:
                data = response.json()
                self.token = data.get("data", {}).get("access_token")
                if self.token:
                    logger.info("Đăng nhập Genlogin thành công. Đã lấy được Access Token.")
                    return self.token
                else:
                    logger.error("Đăng nhập thành công nhưng không tìm thấy access_token trong response.")
                    return None
            else:
                logger.error(
                    f"Đăng nhập thất bại: {response.status_code} - {response.text}"
                )
                return None
        except Exception as e:
            logger.error(f"Lỗi khi kết nối tới Genlogin API: {str(e)}")
            return None

    def start_profile(self, profile_id):
        """Khởi chạy profile qua Genlogin Local API."""
        if not self.token:
            if not self.login():
                return None

        logger.info(f"Đang khởi chạy Genlogin Profile ID: {profile_id}")
        url = f"{self.base_url}/backend/profiles/{profile_id}/start"
        headers = {"Authorization": f"Bearer {self.token}"}

        try:
            response = requests.put(url, headers=headers, timeout=15)
            if response.status_code == 200:
                data = response.json()
                # Genlogin trả về dữ liệu profile, ta cần lấy port hoặc remote_debugging_address
                profile_data = data.get("data", {})
                port = profile_data.get("port")
                
                # Cố gắng lấy địa chỉ debug
                debug_address = profile_data.get("remote_debugging_address")
                if not debug_address and port:
                    debug_address = f"127.0.0.1:{port}"
                    
                if debug_address:
                    logger.info(f"Profile đã khởi chạy tại: {debug_address}")
                    return debug_address
                else:
                    logger.error("Không tìm thấy thông tin port hoặc địa chỉ debug trong response từ Genlogin.")
                    return None
            else:
                logger.error(
                    f"Không thể khởi chạy profile: {response.status_code} - {response.text}"
                )
                return None
        except Exception as e:
            logger.error(f"Lỗi khi khởi chạy Genlogin profile: {str(e)}")
            return None
