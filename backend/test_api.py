import requests
import time

BASE_URL = "http://127.0.0.1:8000"

def print_response(step, response):
    print(f"\n--- {step} ---")
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response JSON: {response.json()}")
    except requests.exceptions.JSONDecodeError:
        print(f"Response Text: {response.text}")

def run_tests():
    print("Starting API Tests...")
    
    email = "testuser1@gmail.com"
    password = "test1234"
    
    # 1. Register User
    register_data = {
        "name": "TestUser",
        "email": email,
        "password": password
    }
    try:
        register_response = requests.post(f"{BASE_URL}/auth/register", json=register_data)
        print_response("Register User", register_response)
        
        # We allow 400 in case the user is already registered from a previous test run
        if register_response.status_code not in (200, 201, 400): 
            print("Failed to register user or unexpected error. Stopping tests.")
            return
            
    except requests.exceptions.RequestException as e:
        print(f"Connection error: {e}")
        return

    # 2. Login User
    login_data = {
        "email": email,
        "password": password
    }
    try:
        login_response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
        print_response("Login User", login_response)
        
        if login_response.status_code != 200:
            print("Failed to log in. Stopping tests.")
            return
            
        login_json = login_response.json()
        
        # Store user_id from login response
        user_id = login_json.get("user_id") 
        
        if user_id is None:
            print("Could not find 'user_id' in login response. Please check the backend login output.")
            return
            
        print(f"\n[!] Stored User ID: {user_id}")
            
    except requests.exceptions.RequestException as e:
        print(f"Connection error: {e}")
        return

    # 3. Get Balance
    try:
        balance_response = requests.get(f"{BASE_URL}/transactions/balance", params={"user_id": user_id})
        print_response("Get Balance", balance_response)
    except requests.exceptions.RequestException as e:
        print(f"Connection error: {e}")

    # 4. Deposit
    deposit_data = {
        "user_id": user_id,
        "amount": 500
    }
    try:
        deposit_response = requests.post(f"{BASE_URL}/transactions/deposit", json=deposit_data)
        print_response("Deposit Funds", deposit_response)
    except requests.exceptions.RequestException as e:
        print(f"Connection error: {e}")

    # 5. Withdraw
    withdraw_data = {
        "user_id": user_id,
        "amount": 200
    }
    try:
        withdraw_response = requests.post(f"{BASE_URL}/transactions/withdraw", json=withdraw_data)
        print_response("Withdraw Funds", withdraw_response)
    except requests.exceptions.RequestException as e:
        print(f"Connection error: {e}")
        
    print("\nTests Complete!")

if __name__ == "__main__":
    run_tests()
