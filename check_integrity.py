# LAB INSTRUCTION: 
# 1. Run this script once and look at the SHA-256 Hash.
# 2. Open 'logs.txt', change just ONE character (e.g., change 08:00:00 to 08:00:01).
# 3. Run this script again and compare the old hash with the new hash.

import hashlib

def calculate_sha256(filename):
    sha256_hash = hashlib.sha256()
    with open(filename, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

file_hash = calculate_sha256("logs.txt")
print("\n" + "="*50)
print(f"SHA-256 Hash for logs.txt:\n{file_hash}")
print("="*50 + "\n")
