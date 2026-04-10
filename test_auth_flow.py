import subprocess
import time
import requests
import os
import uuid

def run_tests():
    print("Starting Flask app...")
    venv_python = os.path.join(".venv", "Scripts", "python.exe")
    server_proc = subprocess.Popen(
        [venv_python, "app.py"], 
        stdout=subprocess.PIPE, 
        stderr=subprocess.PIPE, 
        text=True
    )
    
    time.sleep(3)
    
    base_url = "http://127.0.0.1:5000"
    unique_id = str(uuid.uuid4())[:8]
    test_data = {"email": f"test_{unique_id}@dungeon.com", "password": "securepassword"}
    
    try:
        # 1. Register
        print("\n--- Testing Register ---")
        reg_res = requests.post(f"{base_url}/auth/register", json=test_data)
        print(f"Status: {reg_res.status_code}")
        print(f"Response: {reg_res.json()}")

        # 2. Login
        print("\n--- Testing Login ---")
        login_res = requests.post(f"{base_url}/auth/login", json=test_data)
        print(f"Status: {login_res.status_code}")
        token_data = login_res.json()
        print(f"Response: {token_data}")
        # Note: on utilise maintenant 'access_token'
        token = token_data.get("access_token")

        if token:
            # 3. Get Me
            print("\n--- Testing Me ---")
            headers = {"Authorization": f"Bearer {token}"}
            me_res = requests.get(f"{base_url}/auth/me", headers=headers)
            print(f"Status: {me_res.status_code}")
            print(f"Response: {me_res.json()}")
        else:
            print("Login failed, no token received.")

    except Exception as e:
        print(f"Error: {e}")
    finally:
        print("\n--- Cleanup ---")
        server_proc.terminate()
        stdout, stderr = server_proc.communicate()
        if server_proc.returncode != 0 and server_proc.returncode is not None:
             print("SERVER STDERR:", stderr)
        print("Done.")

if __name__ == "__main__":
    run_tests()
