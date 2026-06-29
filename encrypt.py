# CHALLENGE: Modify this script to encrypt 'data.txt' 
# You need to install cryptography library first: pip install cryptography

from cryptography.fernet import Fernet

# 1. Generate and save a key
key = Fernet.generate_key()
cipher = Fernet(key)

# 2. Read the confidential data
with open("data.txt", "rb") as file:
    original_data = file.read()

print(f"Original Text: {original_data.decode()}")

# --------------------------------------------------
# TODO: Encrypt the data using the 'cipher' object
# Hint: encrypted_data = cipher.encrypt(original_data)
# --------------------------------------------------

# 3. Write the encrypted data back to data.txt
# Uncomment the lines below when you solve it:

# with open("data.txt", "wb") as file:
#     file.write(encrypted_data)
# print("Data successfully encrypted! Confidentiality secured.")
