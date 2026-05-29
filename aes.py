from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64

# 16-byte secret key
key = b'1234567890abcdef'

# Message
message = "Hello AES Encryption"

# Create AES cipher
cipher = AES.new(key, AES.MODE_CBC)

# Encrypt
cipher_text = cipher.encrypt(pad(message.encode(), AES.block_size))

# Encode to base64
encrypted = base64.b64encode(cipher.iv + cipher_text)
print(message)
print("Encrypted Text:")
print(encrypted.decode())

# ---------------- DECRYPTION ----------------

data = base64.b64decode(encrypted)

iv = data[:16]
actual_cipher = data[16:]

decrypt_cipher = AES.new(key, AES.MODE_CBC, iv)

decrypted = unpad(
    decrypt_cipher.decrypt(actual_cipher),
    AES.block_size
)

print("\nDecrypted Text:")
print(decrypted.decode())