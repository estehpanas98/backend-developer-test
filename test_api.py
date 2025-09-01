import requests
import json
import sys

BASE_URL = "http://localhost:5000"


def test_server_health():
    """Test if server is running"""
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("✅ Server is running")
            print(f"Response: {response.json()}")
            return True
        else:
            print(f"❌ Server health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Server is not running or not accessible")
        return False


def test_root_endpoint():
    """Test root endpoint"""
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            print("✅ Root endpoint working")
            data = response.json()
            print(f"API Message: {data.get('message')}")
            return True
        else:
            print(f"❌ Root endpoint failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Root endpoint error: {e}")
        return False


def test_authentication():
    """Test authentication endpoints"""
    print("\n--- Testing Authentication ---")

    # Test login with correct credentials
    login_data = {"username": "admin", "password": "password"}
    try:
        response = requests.post(f"{BASE_URL}/api/auth/login", json=login_data)
        if response.status_code == 200:
            print("✅ Login with correct credentials successful")
            print(f"Response: {response.json()}")
        else:
            print(f"❌ Login failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Login error: {e}")

    # Test login with incorrect credentials
    wrong_login_data = {"username": "wrong", "password": "wrong"}
    try:
        response = requests.post(
            f"{BASE_URL}/api/auth/login", json=wrong_login_data)
        if response.status_code == 401:
            print("✅ Login with wrong credentials correctly rejected")
        else:
            print(
                f"❌ Wrong credentials should return 401, got: {response.status_code}")
    except Exception as e:
        print(f"❌ Wrong login test error: {e}")

    # Test logout
    try:
        response = requests.post(f"{BASE_URL}/api/auth/logout")
        if response.status_code == 200:
            print("✅ Logout successful")
        else:
            print(f"❌ Logout failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Logout error: {e}")


def test_review_endpoints():
    """Test review-related endpoints"""
    print("\n--- Testing Review Endpoints ---")

    # Test creating a review
    review_data = {
        "employee_id": 1,
        "reviewer_id": 2,
        "cycle_id": 1,
        "review_type": "manager",
        "scores": [
            {"criteria": "technical", "score": 8,
                "comments": "Good technical skills"},
            {"criteria": "communication", "score": 7,
                "comments": "Needs improvement"}
        ]
    }

    try:
        response = requests.post(f"{BASE_URL}/api/reviews", json=review_data)
        if response.status_code == 201:
            print("✅ Review creation successful")
            data = response.json()
            review_id = data.get("review_id")
            print(f"Created review ID: {review_id}")
            return review_id
        else:
            print(f"❌ Review creation failed: {response.status_code}")
            print(f"Response: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Review creation error: {e}")
        return None


def test_employee_endpoints():
    """Test employee-related endpoints"""
    print("\n--- Testing Employee Endpoints ---")

    # Test getting employee review history
    try:
        response = requests.get(f"{BASE_URL}/api/employees/1/reviews")
        if response.status_code == 200:
            print("✅ Employee review history retrieved")
            data = response.json()
            print(f"Number of reviews: {len(data)}")
        else:
            print(f"❌ Employee review history failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Employee review history error: {e}")

    # Test getting performance trend
    try:
        response = requests.get(
            f"{BASE_URL}/api/employees/1/performance-trend")
        if response.status_code == 200:
            print("✅ Performance trend retrieved")
            data = response.json()
            print(f"Trend data: {data}")
        else:
            print(f"❌ Performance trend failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Performance trend error: {e}")

    # Test getting employee goals
    try:
        response = requests.get(f"{BASE_URL}/api/employees/1/goals")
        # 404 is acceptable if no active cycle
        if response.status_code in [200, 404]:
            print("✅ Employee goals endpoint working")
            if response.status_code == 404:
                print("Note: No active review cycle found (expected)")
        else:
            print(f"❌ Employee goals failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Employee goals error: {e}")


def test_department_endpoints():
    """Test department-related endpoints"""
    print("\n--- Testing Department Endpoints ---")

    try:
        response = requests.get(
            f"{BASE_URL}/api/departments/Engineering/summary")
        if response.status_code in [200, 404]:  # 404 is acceptable if no data
            print("✅ Department summary endpoint working")
            if response.status_code == 200:
                data = response.json()
                print(f"Department summary: {data}")
            else:
                print("Note: No department data found (expected for new database)")
        else:
            print(f"❌ Department summary failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Department summary error: {e}")


def test_error_handling():
    """Test error handling"""
    print("\n--- Testing Error Handling ---")

    # Test non-existent endpoint
    try:
        response = requests.get(f"{BASE_URL}/api/nonexistent")
        if response.status_code == 404:
            print("✅ Non-existent endpoint correctly returns 404")
        else:
            print(
                f"❌ Expected 404 for non-existent endpoint, got: {response.status_code}")
    except Exception as e:
        print(f"❌ Non-existent endpoint test error: {e}")

    # Test invalid review data
    invalid_review_data = {"employee_id": 1}  # Missing required fields
    try:
        response = requests.post(
            f"{BASE_URL}/api/reviews", json=invalid_review_data)
        if response.status_code == 400:
            print("✅ Invalid review data correctly returns 400")
        else:
            print(
                f"❌ Expected 400 for invalid data, got: {response.status_code}")
    except Exception as e:
        print(f"❌ Invalid review data test error: {e}")


def run_all_tests():
    """Run all tests"""
    print("🚀 Starting API Tests...")
    print("=" * 50)

    # Test server health first
    if not test_server_health():
        print("\n❌ Server is not running. Please start the server first:")
        print("python run.py")
        sys.exit(1)

    print("\n--- Testing Root Endpoint ---")
    test_root_endpoint()

    # Test all endpoints
    test_authentication()
    test_review_endpoints()
    test_employee_endpoints()
    test_department_endpoints()
    test_error_handling()

    print("\n" + "=" * 50)
    print("🎉 API Tests Completed!")
    print("\nNote: Some tests may show 404 errors for empty database - this is normal.")
    print("To fully test with data, you need to:")
    print("1. Initialize database: flask init-db")
    print("2. Add sample data to the database")


if __name__ == "__main__":
    run_all_tests()
