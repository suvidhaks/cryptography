from Crypto.Cipher import Blowfish
from Crypto.Util.Padding import pad, unpad
import base64

# Key (must be between 4 and 56 bytes)
key = b"MySecretKey"

# Create Blowfish cipher
cipher = Blowfish.new(key, Blowfish.MODE_CBC)

# Plaintext
plaintext = input("Enter the message: ")

# Encrypt
data = pad(plaintext.encode(), Blowfish.block_size)
ciphertext = cipher.encrypt(data)

# Store IV + Ciphertext
encrypted_data = cipher.iv + ciphertext

# Convert to Base64 for display
encoded = base64.b64encode(encrypted_data).decode()

print("\nEncrypted Text:")
print(encoded)

# ---------------- Decryption ----------------

# Decode Base64
decoded_data = base64.b64decode(encoded)

# Extract IV
iv = decoded_data[:8]
ciphertext = decoded_data[8:]

# Create cipher for decryption
decrypt_cipher = Blowfish.new(key, Blowfish.MODE_CBC, iv)

# Decrypt
decrypted = unpad(decrypt_cipher.decrypt(ciphertext), Blowfish.block_size)

print("\nDecrypted Text:")
print(decrypted.decode())