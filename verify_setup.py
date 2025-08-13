#!/usr/bin/env python3
"""
Verify that both frontend and backend are working correctly
"""
import requests
import time

def verify_setup():
    """Verify the complete setup"""
    print("🔍 Verifying AI Interview Bot Setup...\n")
    
    # Check Backend
    print("1. Testing Backend (http://localhost:5000)")
    try:
        response = requests.get('http://localhost:5000/api/health', timeout=5)
        if response.status_code == 200:
            health = response.json()
            print(f"   ✅ Backend: {health['status']}")
            print(f"   📁 Upload folder: {health['upload_folder']}")
            print(f"   🤖 OpenAI configured: {health['openai_configured']}")
        else:
            print(f"   ❌ Backend health check failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Cannot connect to backend: {e}")
        return False
    
    # Check Sample Roles
    print("\n2. Testing Sample Roles")
    try:
        response = requests.get('http://localhost:5000/api/sample-roles', timeout=5)
        if response.status_code == 200:
            roles = response.json()
            print(f"   ✅ Sample roles available: {len(roles)}")
            for role_id, role in roles.items():
                print(f"   - {role['title']}")
        else:
            print(f"   ❌ Sample roles failed: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Sample roles error: {e}")
    
    # Test Interview Creation
    print("\n3. Testing Interview Creation")
    try:
        data = {
            "role_title": "Verification Test Role",
            "role_description": "This is a test role to verify the system is working correctly."
        }
        response = requests.post('http://localhost:5000/api/interviews', json=data, timeout=10)
        if response.status_code == 200:
            result = response.json()
            print(f"   ✅ Interview created: {result['interview_id'][:8]}...")
            print(f"   📝 Questions generated: {result['total_questions']}")
        else:
            print(f"   ❌ Interview creation failed: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Interview creation error: {e}")
    
    # Check Frontend
    print("\n4. Testing Frontend (http://localhost:3000)")
    try:
        response = requests.get('http://localhost:3000', timeout=5)
        if response.status_code == 200:
            print("   ✅ Frontend is running")
        else:
            print(f"   ❌ Frontend returned: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Cannot connect to frontend: {e}")
        print("   💡 Make sure to run 'npm start' in the frontend directory")
    
    print("\n🎉 System Verification Complete!")
    print("\nNext Steps:")
    print("1. Open http://localhost:3000 in your browser")
    print("2. Create a new interview (sample or custom role)")
    print("3. Test the candidate information form with mobile number")
    print("4. Check the recruiter dashboard at http://localhost:3000/recruiter")
    
    return True

if __name__ == "__main__":
    verify_setup()
