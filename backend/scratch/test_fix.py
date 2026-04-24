from passlib.context import CryptContext

# Use the same scheme as in security.py
pwd_context = CryptContext(schemes=["sha256_crypt"], deprecated="auto")

try:
    password = "password123"
    print(f"Testing with password: {password}")
    
    # Test hashing
    hashed = pwd_context.hash(password)
    print(f"Hashed: {hashed}")
    
    # Test verification
    verified = pwd_context.verify(password, hashed)
    print(f"Verified: {verified}")
    
    if verified:
        print("SUCCESS: Hashing and verification working perfectly!")
    else:
        print("FAILURE: Verification failed.")

    # Test longer password
    long_password = "a" * 100
    print(f"\nTesting with long password (100 chars)")
    safe_password = long_password[:72]
    hashed_long = pwd_context.hash(safe_password)
    print(f"Hashed long: {hashed_long}")
    verified_long = pwd_context.verify(safe_password, hashed_long)
    print(f"Verified long: {verified_long}")

except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
