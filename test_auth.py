import requests

API_URL = "http://127.0.0.1:8000/api"

def test_signup():
    print("Testing Signup...")
    email = "testuser@example.com"
    password = "password123"
    name = "Test User"
    
    try:
        resp = requests.post(f"{API_URL}/auth/signup", json={
            "email": email,
            "password": password,
            "name": name
        })
        if resp.status_code == 200:
            print("✅ Signup successful")
            return True
        else:
            if "Email already registered" in resp.text:
                 print("✅ User already exists (Signup handled)")
                 return True
            print(f"❌ Signup failed: {resp.status_code} - {resp.text}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_login_email():
    print("\nTesting Email Login...")
    email = "testuser@example.com"
    password = "password123"
    
    try:
        resp = requests.post(f"{API_URL}/auth/login", json={
            "email": email,
            "password": password
        })
        if resp.status_code == 200:
            print("✅ Login successful")
            return True
        else:
            print(f"❌ Login failed: {resp.status_code} - {resp.text}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_login_mock():
    print("\nTesting Mock Login...")
    user_id = 1
    
    try:
        resp = requests.post(f"{API_URL}/auth/login", json={
            "user_id": user_id
        })
        if resp.status_code == 200:
            print("✅ Mock Login successful")
            return True
        else:
            print(f"❌ Mock Login failed: {resp.status_code} - {resp.text}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    s = test_signup()
    l = test_login_email()
    m = test_login_mock()
    
    if s and l and m:
        print("\n🎉 ALL TESTS PASSED")
    else:
        print("\n⚠️ SOME TESTS FAILED")
