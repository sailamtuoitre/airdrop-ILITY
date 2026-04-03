import os
from dotenv import load_dotenv

load_dotenv()

# Cấu hình chung
HEADLESS = os.getenv("HEADLESS", "False").lower() == "true"
TIMEOUT = int(os.getenv("TIMEOUT", "15"))
DEFAULT_AVATAR_PATH = os.path.abspath(os.getenv("DEFAULT_AVATAR_PATH", "temp_images/default_avatar.png"))
TARGET_URL = "https://hub.ility.xyz/trade"

# Bộ định vị XPath
LOCATORS = {
    # Bước 1
    "b1_main": '//*[@class="text-sm dark:bg-white/15 flex items-center point gap-x-4 rounded-2xl p-4.5 bg-black/4"]',
    "b1_1": '(//*[@class="leading-4.5"])[1]',
    "b1_2_input": '(//*[@class="focus:outline-none disabled:cursor-not-allowed px-4 py-5 border border-white/20 bg-black/10 dark:bg-black/40 placeholder:text-black/40 dark:placeholder:text-white/40 h-12 text-sm rounded-2xl w-full max-w-[35.438rem]"])[1]',
    "b1_3_avatar": '(//img[@alt="myProfileImage" and contains(@src, "profile")])[1]',
    "b1_4_confirm": "(//*[contains(@class, 'rounded-full') and contains(@class, 'bg-key') and contains(@class, 'w-35') and contains(@class, 'text-white')])[1]",
    "b1_5_action": "(//*[contains(@class, 'border-key!') and contains(@class, 'rounded-2xl')])[1]",
    "b1_6_final": "(//*[contains(@class, 'rounded-full') and contains(@class, 'w-35') and contains(@class, 'disabled:text-w20')])[1]",
    
    # Bước 2
    "b2_section": '(//*[@class="text-sm dark:bg-white/15 flex items-center point gap-x-4 rounded-2xl p-4.5 bg-black/4"])[1]',
    "b2_1_row": "(//*[contains(@class, 'row-start') and contains(@class, 'gap-x-2.5')])[1]",
    "b2_2_checkbox": '(//img[@src="https://hub.ility.xyz/assets/images/checkbox_empty_light.svg"])[1]',
    "b2_3_next": "(//*[contains(@class, 'bg-key') and contains(@class, 'rounded-full') and contains(@class, 'w-35')])[1]",
    "b2_4_textarea": '(//textarea[@placeholder="Up to 240 characters allowed."])[1]',
    "b2_5_submit": "(//*[contains(@class, 'rounded-full') and contains(@class, 'w-35')])[2]"
}
