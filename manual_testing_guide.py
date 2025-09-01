#!/usr/bin/env python3

"""
Manual Testing Guide for Performance Management API

This script provides step-by-step manual testing instructions.
Run this script to get testing commands you can execute manually.
"""

import json


def print_separator(title):
    print("\n" + "="*60)
    print(f" {title}")
    print("="*60)


def print_curl_command(method, endpoint, data=None, description=""):
    base_url = "http://localhost:5000"
    full_url = f"{base_url}{endpoint}"

    print(f"\n📝 {description}")
    print("-" * 40)

    if method.upper() == "GET":
        print(f"curl -X GET {full_url}")
    elif method.upper() == "POST":
        if data:
            json_data = json.dumps(data, indent=2)
            print(f'curl -X POST {full_url} \\')
            print(f'  -H "Content-Type: application/json" \\')
            print(f"  -d '{json_data}'")
        else:
            print(f"curl -X POST {full_url}")
    elif method.upper() == "PUT":
        if data:
            json_data = json.dumps(data, indent=2)
            print(f'curl -X PUT {full_url} \\')
            print(f'  -H "Content-Type: application/json" \\')
            print(f"  -d '{json_data}'")
        else:
            print(f"curl -X PUT {full_url}")


def generate_testing_guide():
    print("🚀 Performance Management API - Manual Testing Guide")

    print_separator("STEP 1: Start the Server")
    print("Before testing, make sure your server is running:")
    print("python run.py")
    print("\nThe server should show:")
    print("* Running on http://127.0.0.1:5000")
    print("* Debug mode: on")

    print_separator("STEP 2: Basic Health Checks")

    print_curl_command(
        "GET", "/", description="Test root endpoint - should show API info")
    print("\n✅ Expected: JSON response with API information and available endpoints")

    print_curl_command("GET", "/health", description="Test health endpoint")
    print("\n✅ Expected: JSON with status 'healthy' and timestamp")

    print_separator("STEP 3: Authentication Testing")

    # Correct login
    login_data = {"username": "admin", "password": "password"}
    print_curl_command("POST", "/api/auth/login", login_data,
                       "Test login with correct credentials")
    print("\n✅ Expected: 200 status with success message and token")

    # Wrong login
    wrong_login = {"username": "wrong", "password": "wrong"}
    print_curl_command("POST", "/api/auth/login", wrong_login,
                       "Test login with wrong credentials")
    print("\n✅ Expected: 401 status with error message")

    # Logout
    print_curl_command("POST", "/api/auth/logout", description="Test logout")
    print("\n✅ Expected: 200 status with logout success message")

    print_separator("STEP 4: Review Management Testing")

    # Create review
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
    print_curl_command("POST", "/api/reviews",
                       review_data, "Create a new review")
    print("\n✅ Expected: 201 status with review_id")
    print("💡 Note the review_id from response for next tests")

    # Get review details (replace 1 with actual review_id)
    print_curl_command("GET", "/api/reviews/1",
                       description="Get review details")
    print("\n✅ Expected: 200 status with review details, or 404 if review doesn't exist")

    # Submit review
    print_curl_command("PUT", "/api/reviews/1/submit",
                       description="Submit a review")
    print("\n✅ Expected: 200 status with submit confirmation, or 404 if review doesn't exist")

    print_separator("STEP 5: Employee Data Testing")

    print_curl_command("GET", "/api/employees/1/reviews",
                       description="Get employee review history")
    print("\n✅ Expected: 200 status with array of reviews (may be empty)")

    print_curl_command("GET", "/api/employees/1/performance-trend",
                       description="Get performance trend")
    print("\n✅ Expected: 200 status with trend data (may be empty array)")

    print_curl_command("GET", "/api/employees/1/goals",
                       description="Get employee goals")
    print("\n✅ Expected: 200 status with goals array, or 404 if no active cycle")

    print_separator("STEP 6: Department Analytics Testing")

    print_curl_command("GET", "/api/departments/Engineering/summary",
                       description="Get department summary")
    print("\n✅ Expected: 200 status with department analytics, or 404 if no data")

    print_separator("STEP 7: Error Handling Testing")

    print_curl_command("GET", "/api/nonexistent",
                       description="Test non-existent endpoint")
    print("\n✅ Expected: 404 status")

    # Invalid review data
    invalid_data = {"employee_id": 1}  # Missing required fields
    print_curl_command("POST", "/api/reviews", invalid_data,
                       "Test with invalid review data")
    print("\n✅ Expected: 400 status with error message about missing fields")

    print_separator("STEP 8: Database Testing")
    print("\n📝 Test database initialization")
    print("-" * 40)
    print("flask init-db")
    print("\n✅ Expected: 'Database has been initialized.' message")

    print("\n📝 Check if database tables are created")
    print("-" * 40)
    print("You can check your MySQL database to see if tables are created:")
    print("- employees")
    print("- review_cycles")
    print("- reviews")
    print("- scores")
    print("- goals")
    print("- users")
    print("- score_audit_log")

    print_separator("VERIFICATION CHECKLIST")
    print("\n✅ Server starts without errors")
    print("✅ Root endpoint (/) returns API information")
    print("✅ Health endpoint (/health) returns healthy status")
    print("✅ Login works with correct credentials")
    print("✅ Login fails with wrong credentials")
    print("✅ Logout works")
    print("✅ Review creation endpoint accepts valid data")
    print("✅ Review creation rejects invalid data")
    print("✅ Employee endpoints return appropriate responses")
    print("✅ Department endpoints work")
    print("✅ Non-existent endpoints return 404")
    print("✅ Database initialization works")

    print_separator("COMMON ISSUES & SOLUTIONS")
    print("\n❌ Connection refused / Server not accessible:")
    print("   → Make sure server is running: python run.py")
    print("   → Check if port 5000 is available")

    print("\n❌ Database connection errors:")
    print("   → Check .env file configuration")
    print("   → Ensure MySQL server is running")
    print("   → Verify database credentials")

    print("\n❌ Import errors:")
    print("   → Install requirements: pip install -r requirements.txt")
    print("   → Activate virtual environment")

    print("\n❌ 500 Internal Server Error:")
    print("   → Check server logs for detailed error")
    print("   → Database might not be initialized: flask init-db")

    print_separator("AUTOMATED TESTING")
    print("\nFor automated testing, install requests library:")
    print("pip install requests")
    print("\nThen run:")
    print("python test_api.py")


if __name__ == "__main__":
    generate_testing_guide()
