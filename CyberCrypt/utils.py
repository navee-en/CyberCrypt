from Crypto.Random import get_random_bytes
import base64

# Generate secure 16-byte AES key
def generate_key():
    return get_random_bytes(16)

# Padding (for AES block size 16)
def pad(data):
    pad_len = 16 - (len(data) % 16)
    return data + bytes([pad_len]) * pad_len

#  Unpadding
def unpad(data):
    pad_len = data[-1]
    return data[:-pad_len]

# Encode bytes → string
def encode(data):
    return base64.b64encode(data).decode()

#  Decode string → bytes
def decode(data):
    return base64.b64decode(data)