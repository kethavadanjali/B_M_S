import requests
import sys

BASE_URL = "http://127.0.0.1:8000"

class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def print_header(title):
    print(f"\n{Colors.HEADER}{Colors.BOLD}={'='*50}{Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD} {title} {Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}={'='*50}{Colors.ENDC}")

def print_result(step_name, response, expected_statuses):
    """Helper function to print response details clearly and determine Pass/Fail"""
    is_pass = response.status_code in expected_statuses
    
    status_color = Colors.OKGREEN if is_pass else Colors.FAIL
    status_text = "[PASS]" if is_pass else "[FAIL]"
    
    print(f"\n{Colors.OKCYAN}{Colors.BOLD}[TEST] {step_name}{Colors.ENDC}")
    print(f"Status: {status_color}{status_text} (Code: {response.status_code}){Colors.ENDC}")
    
    try:
        json_data = response.json()
        # Truncate long responses (like tokens) for cleaner output if needed, but here we just print it
        print(f"Response: {json_data}")
    except requests.exceptions.JSONDecodeError:
        print(f"Response: {response.text}")
        
    return is_pass

def run_tests():
    print_header("Bank Management System - API Test Suite")
    
    # ---------------------------------------------------------
    # 1. Register
    # ---------------------------------------------------------
    register_data = {
        "name": "TestUser",
        "email": "testuser1@gmail.com",
        "password": "test1234"
    }
    try:
        register_response = requests.post(f"{BASE_URL}/auth/register", json=register_data)
        # 201 Created, or 400 if already exists
        print_result("Register User", register_response, expected_statuses=[201, 400])
    except requests.exceptions.RequestException as e:
        print(f"{Colors.FAIL}[ERROR] Error connecting to server: {e}{Colors.ENDC}")
        sys.exit(1)

    # ---------------------------------------------------------
    # 2. Login
    # ---------------------------------------------------------
    login_data = {
        "username": "testuser1@gmail.com",
        "password": "test1234"
    }
    try:
        login_response = requests.post(f"{BASE_URL}/auth/login", data=login_data)
        login_passed = print_result("Login User", login_response, expected_statuses=[200])
        
        if not login_passed:
            print(f"\n{Colors.FAIL}[FAIL] Login failed. Cannot continue tests.{Colors.ENDC}")
            sys.exit(1)
            
        response_json = login_response.json()
        
        user_id = response_json.get("user_id") or response_json.get("id")
            
        if not user_id:
            print(f"\n{Colors.FAIL}[ERROR] Could not extract user_id from login response.{Colors.ENDC}")
            sys.exit(1)
            
        print(f"{Colors.OKBLUE}>> Extracted user_id: {user_id}{Colors.ENDC}")
        
    except requests.exceptions.RequestException as e:
        print(f"{Colors.FAIL}[ERROR] Error during login: {e}{Colors.ENDC}")
        sys.exit(1)

    # ---------------------------------------------------------
    # 3. Check Balance
    # ---------------------------------------------------------
    try:
        balance_response = requests.get(f"{BASE_URL}/transactions/balance", params={"user_id": user_id})
        print_result("Check Balance", balance_response, expected_statuses=[200])
    except requests.exceptions.RequestException as e:
        print(f"{Colors.FAIL}[ERROR] Error checking balance: {e}{Colors.ENDC}")

    # ---------------------------------------------------------
    # 4. Deposit Money
    # ---------------------------------------------------------
    deposit_data = {
        "user_id": user_id,
        "amount": 500
    }
    try:
        deposit_response = requests.post(f"{BASE_URL}/transactions/deposit", json=deposit_data)
        print_result("Deposit Money", deposit_response, expected_statuses=[200])
    except requests.exceptions.RequestException as e:
        print(f"{Colors.FAIL}[ERROR] Error depositing money: {e}{Colors.ENDC}")

    # ---------------------------------------------------------
    # 5. Withdraw Money
    # ---------------------------------------------------------
    withdraw_data = {
        "user_id": user_id,
        "amount": 200
    }
    try:
        withdraw_response = requests.post(f"{BASE_URL}/transactions/withdraw", json=withdraw_data)
        print_result("Withdraw Money", withdraw_response, expected_statuses=[200])
    except requests.exceptions.RequestException as e:
        print(f"{Colors.FAIL}[ERROR] Error withdrawing money: {e}{Colors.ENDC}")
        
    print_header("API Tests Completed Successfully!")

if __name__ == "__main__":
    run_tests()
