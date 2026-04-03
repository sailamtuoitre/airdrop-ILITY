import random
import string

def random_name(min_len=6, max_len=10):
    length = random.randint(min_len, max_len)
    return "".join(random.choices(string.ascii_letters + string.digits, k=length))

def random_text(max_words=100):
    words = ["crypto", "blockchain", "DeFi", "trading", "asset", "protocol", "smart-contract", "layer2", 
             "staking", "yield", "farming", "liquidity", "pool", "ecosystem", "network", "token", "swap", "bridge"]
    text = " ".join(random.choices(words, k=max_words))
    # Đảm bảo dưới 240 ký tự
    return text[:235] + "..."
