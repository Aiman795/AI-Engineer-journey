from fastapi import FastAPI
from typing import Annotated

import time
from pwdlib import PasswordHash

import os
from dotenv import load_dotenv

load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")


# 1. Create the hasher using the recommended settings (Argon2)
password_hash = PasswordHash.recommended()

plain_password = "my_secret_password_123"
wrong_password = "wrong_password_456"

# 2. Hash the password the first time (and time it)
start_time = time.perf_counter()
hash_1 = password_hash.hash(plain_password)
end_time = time.perf_counter()
elapsed_time = end_time - start_time

print(f"Hash 1: {hash_1}")
print(f"Length: {len(hash_1)} characters")
print(f"Time taken to hash: {elapsed_time:.4f} seconds\n")

# 3. Hash the exact same password a second time
hash_2 = password_hash.hash(plain_password)
print(f"Hash 2: {hash_2}\n")

# 4. Verify the right and wrong passwords against both hashes
print("--- Verification Results ---")
print(f"Right password vs Hash 1: {password_hash.verify(plain_password, hash_1)}")
print(f"Right password vs Hash 2: {password_hash.verify(plain_password, hash_2)}")
print(f"Wrong password vs Hash 1: {password_hash.verify(wrong_password, hash_1)}")
print(f"Wrong password vs Hash 2: {password_hash.verify(wrong_password, hash_2)}")
