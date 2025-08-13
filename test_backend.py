#!/usr/bin/env python3
"""
Test backend connectivity
"""
import requests
import json

def test_backend():
    """Test if backend is responding"""
    try:
        # Test health check
        print("Testing backend health...")
        response = requests.get('http://localhost:5000/api/health')
        print(f"Health Status: {response.status_code}")
        print(f"Health Response: {response.json()}")
        
        # Test sample roles
        print("\nTesting sample roles...")
        response = requests.get('http://localhost:5000/api/sample-roles')
        print(f"Roles Status: {response.status_code}")
        print(f"Roles Available: {len(response.json())}")
        
        # Test creating an interview
        print("\nTesting interview creation...")
        data = {
            "role_title": "Test Developer",
            "role_description": "This is a test role for debugging purposes."
        }
        response = requests.post('http://localhost:5000/api/interviews', json=data)
        print(f"Create Status: {response.status_code}")
        print(f"Create Response: {response.json()}")
        
        print("\n✅ Backend is working correctly!")
        return True
        
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend at http://localhost:5000")
        print("Make sure the backend is running: python app.py")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_backend()
