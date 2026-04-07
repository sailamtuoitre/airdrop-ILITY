import os

from dotenv import load_dotenv

load_dotenv(override=True)

# Cấu hình chung
HEADLESS = os.getenv("HEADLESS", "False").lower() == "true"
TIMEOUT = int(os.getenv("TIMEOUT", "15"))
DEFAULT_AVATAR_PATH = os.path.abspath(
    os.getenv("DEFAULT_AVATAR_PATH", "temp_images/default_avatar.png")
)
TARGET_URL = "https://hub.ility.xyz/trade"
REF_TARGET_URL = "https://airdrop.ility.xyz"

# Bộ định vị XPath
LOCATORS = {
    # Bước 1
    "b1_intro_next_1": "text:NEXT",
    "b1_intro_next_2": "text:NEXT",
    "b1_intro_close": "xpath://img[@alt='close']",
    "b1_main": "text:Profile",
    "b1_1": "text:Settings",
    "b1_2_input": "xpath:(//input[contains(@class, 'focus:outline-none')])[2]",
    "b1_3_avatar": "xpath://label[@for='imgFile']",
    "b1_4_confirm": "text:Save",
    "b1_5_faucet": "text:Faucet",
    "b1_6_get_ily": "text:Get ILY",
    "b1_faucet_ok": "text:OK",
    # Bước 2
    "b2_section": "xpath://div[contains(@class, 'items-center') and .//img[contains(@src, 'community')]]",
    "b2_1_row": "xpath://button[contains(., 'Posting')]",
    "b2_wallet_okx": "xpath://div[contains(., 'OKX Wallet') and contains(@class, 'point')]",
    "b2_wallet_continue": "xpath://button[contains(., 'Continue')]",
    "b2_2_checkbox": "xpath://img[contains(@src, 'checkbox')]",
    "b2_3_next": "xpath://button[contains(., 'Next') or contains(., 'Continue')]",
    "b2_4_textarea": "xpath:/html/body/div[4]/div/form/div[1]/div[1]/div[1]/textarea",
    "b2_5_submit": "xpath://button[contains(., 'Post') or contains(., 'Submit')]",
    # Các bước cho kịch bản ref
    "ref_b0_link": "xpath:/html/body/div[2]/main/div[1]/a",
    "ref_b1_copy": "xpath://button[contains(., 'Copy')]",
    "ref_b2_input": "xpath://input",
    "ref_b3_enter": "xpath://button[contains(., 'Enter')]",
}
