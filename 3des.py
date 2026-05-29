from Crypto.Cipher import DES3
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import base64

# Message to encrypt
data = "Hello World"

# Generate a valid 24-byte key
while True:
    try:
        key = DES3.adjust_key_parity(get_random_bytes(24))
        break
    except ValueError:
        pass

# Initialization Vector (IV)
iv = get_random_bytes(8)

# Create cipher object
cipher = DES3.new(key, DES3.MODE_CBC, iv)

# Encrypt data
padded_text = pad(data.encode(), DES3.block_size)
encrypted_text = cipher.encrypt(padded_text)

# Convert encrypted data to Base64 for display
encrypted_base64 = base64.b64encode(encrypted_text).decode()

print("Original Text :", data)
print("Encrypted Text:", encrypted_base64)

# ---------------- Decryption ----------------

# Create decipher object
decipher = DES3.new(key, DES3.MODE_CBC, iv)

# Decrypt data
decrypted_padded = decipher.decrypt(encrypted_text)
decrypted_text = unpad(decrypted_padded, DES3.block_size).decode()

print("Decrypted Text:", decrypted_text)