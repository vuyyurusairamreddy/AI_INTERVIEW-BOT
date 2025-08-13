#!/usr/bin/env python3
"""
Test script to demonstrate the enhanced randomized evaluation system
"""

import requests
import json
import time

# Configuration
BASE_URL = "http://localhost:5000"

def test_randomized_evaluations():
    """Test the randomized evaluation system by creating multiple interviews"""
    print("🎲 Testing Enhanced Demo Mode with Randomized Evaluations")
    print("=" * 60)
    
    # Sample role for testing
    role_title = "Full Stack Developer"
    role_description = """
    We are seeking a talented Full Stack Developer to join our growing team. 
    The ideal candidate will have experience with React, Node.js, and database technologies. 
    You'll be responsible for developing scalable web applications, collaborating with 
    cross-functional teams, and maintaining high code quality standards.
    """
    
    # Create multiple interviews to show variety in evaluations
    candidates = [
        {"name": "Alice Smith", "email": "alice@example.com", "mobile": "+1-555-0001"},
        {"name": "Bob Johnson", "email": "bob@example.com", "mobile": "+1-555-0002"},
        {"name": "Carol Davis", "email": "carol@example.com", "mobile": "+1-555-0003"},
        {"name": "David Wilson", "email": "david@example.com", "mobile": "+1-555-0004"},
        {"name": "Eva Brown", "email": "eva@example.com", "mobile": "+1-555-0005"},
    ]
    
    interview_results = []
    
    for i, candidate in enumerate(candidates, 1):
        print(f"\n{i}️⃣ Creating interview for {candidate['name']}...")
        
        try:
            # Create interview
            create_response = requests.post(f"{BASE_URL}/api/interviews", json={
                "role_title": role_title,
                "role_description": role_description
            })
            create_response.raise_for_status()
            interview_data = create_response.json()
            interview_id = interview_data['interview_id']
            print(f"   ✅ Interview created: {interview_id[:8]}...")
            
            # Set candidate info
            candidate_response = requests.post(
                f"{BASE_URL}/api/interviews/{interview_id}/candidate",
                json=candidate
            )
            candidate_response.raise_for_status()
            print(f"   👤 Candidate: {candidate['name']}")
            
            # Simulate answering questions
            questions = interview_data['questions']
            print(f"   📝 Answering {len(questions)} questions...")
            
            # Get questions and simulate responses
            for q_num in range(len(questions)):
                # Get current question
                question_response = requests.get(f"{BASE_URL}/api/interviews/{interview_id}/current-question")
                question_response.raise_for_status()
                current_q = question_response.json()
                
                if current_q.get('completed'):
                    break
                    
                # Create a dummy video file for demo
                dummy_video = b"dummy video content for demo purposes"
                files = {'video': ('demo.webm', dummy_video, 'video/webm')}
                
                # Submit response
                response_submit = requests.post(
                    f"{BASE_URL}/api/interviews/{interview_id}/responses",
                    files=files
                )
                response_submit.raise_for_status()
                response_data = response_submit.json()
                print(f"     Q{q_num+1}: {response_data.get('transcription', 'No transcription')[:50]}...")
            
            # Complete interview and get evaluation
            print(f"   🔄 Generating evaluation...")
            complete_response = requests.post(f"{BASE_URL}/api/interviews/{interview_id}/complete")
            complete_response.raise_for_status()
            evaluation_data = complete_response.json()
            
            evaluation = evaluation_data['evaluation']
            interview_results.append({
                'candidate': candidate['name'],
                'interview_id': interview_id,
                'evaluation': evaluation
            })
            
            print(f"   ⭐ Overall Score: {evaluation['overall_score']}/5")
            print(f"   📊 Recommendation: {evaluation['recommendation'].replace('_', ' ').title()}")
            print(f"   💪 Top Strength: {evaluation['strengths'][0] if evaluation['strengths'] else 'N/A'}")
            
        except Exception as e:
            print(f"   ❌ Error: {str(e)}")
            continue
    
    # Display summary of all evaluations
    print("\n" + "=" * 60)
    print("📊 EVALUATION SUMMARY")
    print("=" * 60)
    
    # Sort by overall score
    interview_results.sort(key=lambda x: x['evaluation']['overall_score'], reverse=True)
    
    print(f"{'Rank':<4} {'Candidate':<15} {'Score':<6} {'Recommendation':<12} {'Key Strength'}")
    print("-" * 80)
    
    for rank, result in enumerate(interview_results, 1):
        eval_data = result['evaluation']
        candidate = result['candidate']
        score = f"{eval_data['overall_score']}/5"
        recommendation = eval_data['recommendation'].replace('_', ' ')[:10]
        strength = eval_data['strengths'][0][:30] + "..." if eval_data['strengths'] and len(eval_data['strengths'][0]) > 30 else eval_data['strengths'][0] if eval_data['strengths'] else "N/A"
        
        print(f"{rank:<4} {candidate:<15} {score:<6} {recommendation:<12} {strength}")
    
    # Show detailed evaluation for top candidate
    if interview_results:
        print(f"\n🏆 DETAILED EVALUATION - Top Candidate: {interview_results[0]['candidate']}")
        print("-" * 60)
        top_eval = interview_results[0]['evaluation']
        
        print(f"Overall Score: {top_eval['overall_score']}/5")
        print(f"Recommendation: {top_eval['recommendation'].replace('_', ' ').title()}")
        
        print(f"\nStrengths:")
        for i, strength in enumerate(top_eval['strengths'], 1):
            print(f"  {i}. {strength}")
        
        print(f"\nAreas for Improvement:")
        for i, weakness in enumerate(top_eval['weaknesses'], 1):
            print(f"  {i}. {weakness}")
        
        print(f"\nSkill Ratings:")
        for skill, rating in top_eval['skill_ratings'].items():
            skill_name = skill.replace('_', ' ').title()
            stars = "★" * rating + "☆" * (5 - rating)
            print(f"  {skill_name}: {stars} ({rating}/5)")
        
        print(f"\nDetailed Feedback:")
        print(f"  {top_eval['detailed_feedback']}")
        
        if top_eval['key_concerns']:
            print(f"\nKey Concerns:")
            for i, concern in enumerate(top_eval['key_concerns'], 1):
                print(f"  {i}. {concern}")
    
    print(f"\n✅ Randomized Evaluation Test Complete!")
    print(f"🎯 Generated {len(interview_results)} unique evaluations with varied scores and feedback")
    print(f"📈 Demonstrated realistic range of candidate assessment results")

if __name__ == "__main__":
    try:
        # Check if backend is running
        health_response = requests.get(f"{BASE_URL}/api/health", timeout=5)
        health_data = health_response.json()
        
        if health_data.get('status') == 'healthy':
            print(f"🟢 Backend is running in {'Demo Mode' if not health_data.get('openai_configured') else 'AI Mode'}")
            test_randomized_evaluations()
        else:
            print("❌ Backend is not healthy")
    except requests.exceptions.RequestException:
        print("❌ Backend is not running. Please start the Flask server first.")
        print("   Command: python backend/app.py")
