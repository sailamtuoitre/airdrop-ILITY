import os
import random
import string
from PIL import Image

def generate_random_name(length=None):
    if length is None:
        length = random.randint(6, 10)
    return "".join(random.choices(string.ascii_letters + string.digits, k=length))

def generate_random_text(word_count=50):
    words = ["crypto", "blockchain", "DeFi", "trading", "asset", "protocol", "smart-contract", "layer2", "staking", "yield", "farming", "liquidity", "pool"]
    # Trả về chuỗi sao cho độ dài dưới 240 ký tự (theo yêu cầu b2.4)
    text = " ".join(random.choices(words, k=word_count))
    return text[:235] + "..."

def create_sample_image(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        img = Image.new('RGB', (200, 200), color=(random.randint(0,255), random.randint(0,255), random.randint(0,255)))
        img.save(path)
        return True
    return False
