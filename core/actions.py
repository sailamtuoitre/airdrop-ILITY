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
        self.browser.wait_and_click(LOCATORS["b1_main"], "b1: Main Button")
        self.browser.wait_and_click(LOCATORS["b1_1"], "b1.1: Leading")
        
        name = random_name()
        self.browser.wait_and_input(LOCATORS["b1_2_input"], name, "b1.2: Random Name")
        
        logger.info("b1.3: Upload ảnh profile")
        ensure_sample_image(settings.DEFAULT_AVATAR_PATH)
        self.browser.page.set.upload_files(settings.DEFAULT_AVATAR_PATH)
        self.browser.wait_and_click(LOCATORS["b1_3_avatar"], "b1.3: Avatar Click (Upload)")
        
        self.browser.wait_and_click(LOCATORS["b1_4_confirm"], "b1.4: Confirm")
        self.browser.wait_and_click(LOCATORS["b1_5_action"], "b1.5: Action")
        self.browser.wait_and_click(LOCATORS["b1_6_final"], "b1.6: Final")

    def execute_step_2(self):
        logger.info("--- BẮT ĐẦU BƯỚC 2 (b2) ---")
        self.browser.wait_and_click(LOCATORS["b2_section"], "b2: Section")
        self.browser.wait_and_click(LOCATORS["b2_1_row"], "b2.1: Row")
        self.browser.wait_and_click(LOCATORS["b2_2_checkbox"], "b2.2: Checkbox")
        self.browser.wait_and_click(LOCATORS["b2_3_next"], "b2.3: Next")
        
        description = random_text()
        self.browser.wait_and_input(LOCATORS["b2_4_textarea"], description, "b2.4: Textarea")
        
        self.browser.wait_and_click(LOCATORS["b2_5_submit"], "b2.5: Submit")
