import os
import random
from PIL import Image

def ensure_sample_image(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        # Tạo ảnh giả ngẫu nhiên màu sắc
        img = Image.new('RGB', (256, 256), 
                        color=(random.randint(0,255), 
                               random.randint(0,255), 
                               random.randint(0,255)))
        img.save(path)
        return True
    return False
