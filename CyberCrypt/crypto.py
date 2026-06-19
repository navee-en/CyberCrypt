from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import hashlib
import base64
import os

# ==============================
# AES KEY
# ==============================

KEY = b'1234567890ABCDEF'

# ==============================
# CREATE OUTPUT FOLDER
# ==============================

if not os.path.exists("encrypted_files"):
    os.makedirs("encrypted_files")

# ==============================
# PADDING FUNCTIONS
# ==============================

def pad(data):
    padding = 16 - len(data) % 16
    return data + bytes([padding]) * padding

def unpad(data):
    padding = data[-1]
    return data[:-padding]

# ==============================
# FILE ENCRYPTION
# ==============================

def encrypt_file(filepath):

    try:

        with open(filepath, "rb") as f:
            data = f.read()

        iv = get_random_bytes(16)

        cipher = AES.new(
            KEY,
            AES.MODE_CBC,
            iv
        )

        encrypted_data = cipher.encrypt(
            pad(data)
        )

        filename = os.path.basename(filepath)

        output_file = os.path.join(
            "encrypted_files",
            filename + ".enc"
        )

        with open(output_file, "wb") as f:
            f.write(iv)
            f.write(encrypted_data)

        return output_file

    except Exception as e:
        return str(e)

# ==============================
# FILE DECRYPTION
# ==============================

def decrypt_file(filepath):

    try:

        with open(filepath, "rb") as f:

            iv = f.read(16)

            encrypted_data = f.read()

        cipher = AES.new(
            KEY,
            AES.MODE_CBC,
            iv
        )

        decrypted_data = unpad(
            cipher.decrypt(encrypted_data)
        )

        filename = os.path.basename(filepath)

        if filename.endswith(".enc"):
            filename = filename[:-4]

        output_file = os.path.join(
            "encrypted_files",
            "decrypted_" + filename
        )

        with open(output_file, "wb") as f:
            f.write(decrypted_data)

        return output_file

    except Exception as e:
        return str(e)

# ==============================
# TEXT ENCRYPTION
# ==============================

def encrypt_aes(text):

    cipher = AES.new(
        KEY,
        AES.MODE_EAX
    )

    nonce = cipher.nonce

    ciphertext, tag = cipher.encrypt_and_digest(
        text.encode()
    )

    encrypted = base64.b64encode(
        nonce + ciphertext
    )

    return encrypted.decode()

# ==============================
# TEXT DECRYPTION
# ==============================

def decrypt_aes(data):

    raw = base64.b64decode(data)

    nonce = raw[:16]

    ciphertext = raw[16:]

    cipher = AES.new(
        KEY,
        AES.MODE_EAX,
        nonce=nonce
    )

    decrypted = cipher.decrypt(
        ciphertext
    )

    return decrypted.decode()

# ==============================
# SHA256 HASHING
# ==============================

def sha256_hash(text):

    return hashlib.sha256(
        text.encode()
    ).hexdigest()