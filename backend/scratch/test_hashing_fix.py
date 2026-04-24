from passlib.context import CryptContext

# Use the same context as in auth.py
pwd_context = CryptContext(schemes=["sha256_crypt", "bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

# Test case
password = "testpassword123"
hashed = hash_password(password)
print(f"Password: {password}")
print(f"Hashed: {hashed}")

is_match = verify_password(password, hashed)
print(f"Verification match: {is_match}")

# Test with a known bcrypt hash if possible, or just verify the logic works.
assert is_match == True
print("Logic verified!")
