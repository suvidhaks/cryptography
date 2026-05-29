from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
import base64

# DES key must be exactly 8 bytes
key = b'12345678'

# Create DES cipher
cipher = DES.new(key, DES.MODE_ECB)

# Plain text
plaintext = input("Enter the message: ")

# Encrypt
padded_text = pad(plaintext.encode(), DES.block_size)
encrypted_text = cipher.encrypt(padded_text)

# Convert encrypted text to Base64 for readable format
encrypted_base64 = base64.b64encode(encrypted_text).decode()

print("\nEncrypted Text:", encrypted_base64)

# Decrypt
decoded_encrypted = base64.b64decode(encrypted_base64)
decrypted_text = unpad(cipher.decrypt(decoded_encrypted), DES.block_size)

print("Decrypted Text:", decrypted_text.decode())