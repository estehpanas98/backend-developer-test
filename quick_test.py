import urllib.request
import urllib.parse
import json
import sys


def test_endpoint(url, method="GET", data=None):
    """Simple HTTP request function using only standard library"""
    try:
        if method == "GET":
            with urllib.request.urlopen(url) as response:
                result = response.read().decode('utf-8')
                return response.getcode(), result

        elif method == "POST":
            if data:
                json_data = json.dumps(data).encode('utf-8')
                req = urllib.request.Request(url, data=json_data)
                req.add_header('Content-Type', 'application/json')
            else:
                req = urllib.request.Request(url, data=b'')
            req.get_method = lambda: 'POST'

            with urllib.request.urlopen(req) as response:
                result = response.read().decode('utf-8')
                return response.getcode(), result

    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8')
    except urllib.error.URLError as e:
        return None, str(e)
    except Exception as e:
        return None, str(e)


def quick_test():
    """Quick test using only Python standard library"""
    base_url = "http://localhost:5000"

    print("🔍 Quick API Test (using standard library only)")
    print("=" * 50)

    # Test 1: Server health
    print("\n1. Testing server health...")
    status, response = test_endpoint(f"{base_url}/health")
    if status == 200:
        print("✅ Server is running")
        try:
            data = json.loads(response)
            print(f"   Status: {data.get('status')}")
        except:
            print(f"   Response: {response}")
    elif status is None:
        print("❌ Server is not running or not accessible")
        print("   Please start server: python run.py")
        return False
    else:
        print(f"❌ Health check failed with status: {status}")

    # Test 2: Root endpoint
    print("\n2. Testing root endpoint...")
    status, response = test_endpoint(f"{base_url}/")
    if status == 200:
        print("✅ Root endpoint working")
        try:
            data = json.loads(response)
            print(f"   Message: {data.get('message')}")
        except:
            print(f"   Response: {response[:100]}...")
    else:
        print(f"❌ Root endpoint failed with status: {status}")

    # Test 3: Authentication
    print("\n3. Testing authentication...")
    login_data = {"username": "admin", "password": "password"}
    status, response = test_endpoint(
        f"{base_url}/api/auth/login", "POST", login_data)
    if status == 200:
        print("✅ Login successful")
        try:
            data = json.loads(response)
            print(f"   Message: {data.get('message')}")
        except:
            print(f"   Response: {response}")
    else:
        print(f"❌ Login failed with status: {status}")
        print(f"   Response: {response}")

    # Test 4: Wrong credentials
    print("\n4. Testing wrong credentials...")
    wrong_data = {"username": "wrong", "password": "wrong"}
    status, response = test_endpoint(
        f"{base_url}/api/auth/login", "POST", wrong_data)
    if status == 401:
        print("✅ Wrong credentials correctly rejected")
    else:
        print(f"❌ Expected 401, got status: {status}")

    # Test 5: Non-existent endpoint
    print("\n5. Testing error handling...")
    status, response = test_endpoint(f"{base_url}/api/nonexistent")
    if status == 404:
        print("✅ Non-existent endpoint correctly returns 404")
    else:
        print(f"❌ Expected 404, got status: {status}")

    print("\n" + "=" * 50)
    print("🎉 Quick test completed!")
    print("\nFor comprehensive testing:")
    print("1. Install requests: pip install requests")
    print("2. Run: python test_api.py")
    print("3. Or use manual guide: python manual_testing_guide.py")

    return True


if __name__ == "__main__":
    quick_test()
