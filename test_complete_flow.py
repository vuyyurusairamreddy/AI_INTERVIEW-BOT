#!/usr/bin/env python3
"""
End-to-end test for the complete interview flow including mobile number functionality
"""
import requests
import time

def test_complete_interview_flow():
    """Test the complete interview flow with mobile number integration"""
    print("🚀 Testing Complete Interview Flow...\n")
    
    base_url = "http://localhost:5000"
    
    try:
        # Step 1: Create Interview
        print("1️⃣ Creating interview...")
        interview_data = {
            "role_title": "Senior Python Developer",
            "role_description": "We are looking for a senior Python developer with 5+ years of experience to join our team."
        }
        response = requests.post(f"{base_url}/api/interviews", json=interview_data)
        if response.status_code == 200:
            interview = response.json()
            interview_id = interview['interview_id']
            print(f"   ✅ Interview created: {interview_id[:8]}...")
            print(f"   📝 Questions generated: {interview['total_questions']}")
        else:
            print(f"   ❌ Failed to create interview: {response.status_code}")
            return False
        
        # Step 2: Set Candidate Info (including mobile)
        print("\n2️⃣ Setting candidate information...")
        candidate_data = {
            "name": "Alex Johnson",
            "email": "alex.johnson@example.com",
            "mobile": "+1-555-0123"
        }
        response = requests.post(f"{base_url}/api/interviews/{interview_id}/candidate", json=candidate_data)
        if response.status_code == 200:
            print("   ✅ Candidate info saved successfully")
            print(f"   👤 Name: {candidate_data['name']}")
            print(f"   📧 Email: {candidate_data['email']}")
            print(f"   📱 Mobile: {candidate_data['mobile']}")
        else:
            print(f"   ❌ Failed to set candidate info: {response.status_code}")
            return False
        
        # Step 3: Verify Interview Data
        print("\n3️⃣ Verifying interview data...")
        response = requests.get(f"{base_url}/api/interviews/{interview_id}")
        if response.status_code == 200:
            interview_details = response.json()
            print("   ✅ Interview data retrieved")
            print(f"   📊 Status: {interview_details.get('status', 'unknown')}")
            print(f"   👤 Candidate: {interview_details.get('candidate_name', 'N/A')}")
            print(f"   📧 Email: {interview_details.get('candidate_email', 'N/A')}")
            print(f"   📱 Mobile: {interview_details.get('candidate_mobile', 'N/A')}")
            
            # Check mobile number is properly stored
            if interview_details.get('candidate_mobile') == candidate_data['mobile']:
                print("   ✅ Mobile number correctly stored and retrieved")
            else:
                print("   ❌ Mobile number storage issue")
                return False
        else:
            print(f"   ❌ Failed to get interview details: {response.status_code}")
            return False
        
        # Step 4: Test Current Question
        print("\n4️⃣ Getting current question...")
        response = requests.get(f"{base_url}/api/interviews/{interview_id}/current-question")
        if response.status_code == 200:
            question_data = response.json()
            print("   ✅ Current question retrieved")
            print(f"   ❓ Question {question_data.get('question_number', 'N/A')}/{question_data.get('total_questions', 'N/A')}")
            print(f"   📝 Type: {question_data.get('question', {}).get('type', 'N/A')}")
            print(f"   🎯 Focus: {question_data.get('question', {}).get('focus_area', 'N/A')}")
        else:
            print(f"   ❌ Failed to get current question: {response.status_code}")
            return False
        
        # Step 5: Test Interview List (for dashboard)
        print("\n5️⃣ Testing interview list (dashboard)...")
        response = requests.get(f"{base_url}/api/interviews")
        if response.status_code == 200:
            interviews = response.json()
            print(f"   ✅ Interview list retrieved ({len(interviews)} interviews)")
            
            # Find our interview
            our_interview = None
            for int_item in interviews:
                if int_item['id'] == interview_id:
                    our_interview = int_item
                    break
            
            if our_interview:
                print("   ✅ Our interview found in list")
                print(f"   📊 Status: {our_interview.get('status', 'unknown')}")
                print(f"   👤 Candidate: {our_interview.get('candidate_name', 'N/A')}")
            else:
                print("   ❌ Our interview not found in list")
                return False
        else:
            print(f"   ❌ Failed to get interview list: {response.status_code}")
            return False
        
        # Step 6: Test Frontend Endpoints
        print("\n6️⃣ Testing frontend connectivity...")
        try:
            response = requests.get("http://localhost:3000", timeout=5)
            if response.status_code == 200:
                print("   ✅ Frontend is accessible")
                print("   🌐 Interview URL: http://localhost:3000/interview/" + interview_id)
                print("   🎥 Video Test URL: http://localhost:3000/video-test")
                print("   📊 Recruiter Dashboard: http://localhost:3000/recruiter")
            else:
                print(f"   ⚠️ Frontend returned status: {response.status_code}")
        except requests.exceptions.RequestException:
            print("   ⚠️ Frontend not accessible (may not be running)")
        
        print("\n🎉 Complete Interview Flow Test: PASSED ✅")
        print("\n📋 Test Summary:")
        print(f"   • Interview ID: {interview_id}")
        print(f"   • Candidate: {candidate_data['name']}")
        print(f"   • Email: {candidate_data['email']}")
        print(f"   • Mobile: {candidate_data['mobile']}")
        print(f"   • Questions: {interview['total_questions']}")
        print(f"   • Status: Ready for recording")
        
        print("\n🚀 Next Steps:")
        print("   1. Open browser and go to: http://localhost:3000/video-test")
        print("   2. Test video recording functionality")
        print("   3. Go to: http://localhost:3000/interview/" + interview_id)
        print("   4. Complete the interview with video recording")
        print("   5. Check evaluation results")
        
        return True
        
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend. Make sure it's running on port 5000")
        return False
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        return False

if __name__ == "__main__":
    success = test_complete_interview_flow()
    exit(0 if success else 1)
