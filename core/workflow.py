from core.browser import BrowserManager
from core.actions import AirdropActions
from core.logger import logger
from config import settings

def run_workflow():
    browser = None
    try:
        browser = BrowserManager()
        actions = AirdropActions(browser)
        
        logger.info(f"Điều hướng tới: {settings.TARGET_URL}")
        browser.page.get(settings.TARGET_URL)
        # Chờ trang load ổn định
        import time
        time.sleep(3)  # Chờ trang load
        logger.info("Trang đã tải xong, bắt đầu quy trình...")
        
        # Thực hiện các giai đoạn
        actions.execute_step_1()
        actions.execute_step_2()
        
        logger.info("Chuyển sang chạy kịch bản tích hợp ref...")
        actions.execute_ref_steps()
        
        logger.info("Hoàn thành toàn bộ quy trình thành công!")
        
    except Exception as e:
        logger.error(f"LỖI WORKFLOW: {str(e)}")
    finally:
        if browser:
            logger.info("Hoàn tất. Đóng trình duyệt (hoặc giữ lại để kiểm tra).")
            # browser.close()
