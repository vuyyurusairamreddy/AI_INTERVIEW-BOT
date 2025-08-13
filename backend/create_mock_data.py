#!/usr/bin/env python3
"""
Create mock interview data for testing the recruiter dashboard
"""

import json
import uuid
from datetime import datetime, timedelta
import os

# Mock candidates data
MOCK_CANDIDATES = [
    {
        "name": "John Smith",
        "email": "john.smith@email.com",
        "mobile": "+1-555-0123",
        "role": "Frontend Developer",
        "score": 4,
        "recommendation": "hire"
    },
    {
        "name": "Sarah Johnson", 
        "email": "sarah.johnson@email.com",
        "mobile": "+1-555-0124",
        "role": "Backend Developer",
        "score": 5,
        "recommendation": "strong_hire"
    },
    {
        "name": "Mike Chen",
        "email": "mike.chen@email.com", 
        "mobile": "+1-555-0125",
        "role": "Data Scientist",
        "score": 3,
        "recommendation": "maybe"
    },
    {
        "name": "Emily Davis",
        "email": "emily.davis@email.com",
        "mobile": "+1-555-0126", 
        "role": "Product Manager",
        "score": 4,
        "recommendation": "hire"
    },
    {
        "name": "Alex Rodriguez",
        "email": "alex.rodriguez@email.com",
        "mobile": "+1-555-0127",
        "role": "Frontend Developer", 
        "score": 2,
        "recommendation": "no_hire"
    }
]

# Sample questions for different roles
ROLE_QUESTIONS = {
    "Frontend Developer": [
        {"id": 1, "question": "Tell me about your experience with React and modern JavaScript frameworks.", "type": "technical", "focus_area": "technical_skills"},
        {"id": 2, "question": "How do you ensure cross-browser compatibility in your applications?", "type": "technical", "focus_area": "technical_skills"},
        {"id": 3, "question": "Describe a challenging UI/UX problem you solved recently.", "type": "behavioral", "focus_area": "problem_solving"},
        {"id": 4, "question": "How do you handle state management in large React applications?", "type": "technical", "focus_area": "technical_skills"},
        {"id": 5, "question": "What motivates you to work in frontend development?", "type": "behavioral", "focus_area": "motivation"}
    ],
    "Backend Developer": [
        {"id": 1, "question": "Explain your experience with API design and RESTful services.", "type": "technical", "focus_area": "technical_skills"},
        {"id": 2, "question": "How do you handle database optimization and scalability?", "type": "technical", "focus_area": "technical_skills"},
        {"id": 3, "question": "Describe a time you had to debug a production issue.", "type": "behavioral", "focus_area": "problem_solving"},
        {"id": 4, "question": "What's your approach to writing maintainable code?", "type": "behavioral", "focus_area": "technical_skills"},
        {"id": 5, "question": "How do you ensure security in your backend applications?", "type": "technical", "focus_area": "technical_skills"}
    ],
    "Data Scientist": [
        {"id": 1, "question": "Tell me about your experience with machine learning algorithms.", "type": "technical", "focus_area": "technical_skills"},
        {"id": 2, "question": "How do you approach data cleaning and preprocessing?", "type": "technical", "focus_area": "technical_skills"},
        {"id": 3, "question": "Describe a data science project that had business impact.", "type": "behavioral", "focus_area": "experience"},
        {"id": 4, "question": "How do you communicate complex findings to non-technical stakeholders?", "type": "behavioral", "focus_area": "communication"},
        {"id": 5, "question": "What tools and libraries do you prefer for data analysis?", "type": "technical", "focus_area": "technical_skills"}
    ],
    "Product Manager": [
        {"id": 1, "question": "How do you prioritize features in a product roadmap?", "type": "behavioral", "focus_area": "strategic_thinking"},
        {"id": 2, "question": "Tell me about a product launch you managed from start to finish.", "type": "behavioral", "focus_area": "experience"},
        {"id": 3, "question": "How do you gather and validate customer requirements?", "type": "behavioral", "focus_area": "customer_focus"},
        {"id": 4, "question": "Describe how you would handle conflicting stakeholder priorities.", "type": "situational", "focus_area": "problem_solving"},
        {"id": 5, "question": "What metrics do you use to measure product success?", "type": "technical", "focus_area": "analytical_skills"}
    ]
}

def generate_mock_evaluation(candidate, questions):
    """Generate mock evaluation for a candidate"""
    base_scores = {
        "technical_skills": candidate["score"],
        "communication": max(1, candidate["score"] - 0.5),
        "problem_solving": candidate["score"],
        "experience_relevance": max(1, candidate["score"] - 1),
        "cultural_fit": min(5, candidate["score"] + 0.5)
    }
    
    # Add some randomness
    import random
    for skill in base_scores:
        base_scores[skill] = max(1, min(5, base_scores[skill] + random.uniform(-0.5, 0.5)))
        base_scores[skill] = round(base_scores[skill])
    
    strengths_map = {
        5: ["Exceptional technical expertise", "Outstanding communication skills", "Innovative problem-solving approach", "Strong leadership potential"],
        4: ["Solid technical foundation", "Clear communication", "Good analytical thinking", "Team collaboration skills"],
        3: ["Basic technical competency", "Adequate communication", "Standard problem-solving", "Willing to learn"],
        2: ["Limited technical experience", "Needs improvement in communication", "Basic problem-solving skills"],
        1: ["Insufficient technical skills", "Poor communication", "Lacks problem-solving ability"]
    }
    
    weaknesses_map = {
        5: ["Could benefit from more leadership experience"],
        4: ["Minor gaps in advanced concepts", "Could improve presentation skills"],
        3: ["Needs more hands-on experience", "Communication could be clearer", "Problem-solving needs development"],
        2: ["Significant technical gaps", "Communication needs major improvement", "Limited practical experience"],
        1: ["Major technical deficiencies", "Poor communication skills", "Lacks relevant experience"]
    }
    
    return {
        "overall_score": candidate["score"],
        "recommendation": candidate["recommendation"],
        "strengths": strengths_map[candidate["score"]][:3],
        "weaknesses": weaknesses_map[candidate["score"]][:2],
        "skill_ratings": base_scores,
        "detailed_feedback": f"The candidate demonstrated {'strong' if candidate['score'] >= 4 else 'adequate' if candidate['score'] >= 3 else 'limited'} competency in the {candidate['role']} position. Their responses showed {'excellent' if candidate['score'] >= 4 else 'good' if candidate['score'] >= 3 else 'basic'} understanding of key concepts and {'strong' if candidate['score'] >= 4 else 'acceptable' if candidate['score'] >= 3 else 'weak'} communication skills. {'Highly recommended for the position.' if candidate['score'] >= 4 else 'Suitable candidate with room for growth.' if candidate['score'] >= 3 else 'May need additional training or experience.'}",
        "key_concerns": [] if candidate["score"] >= 4 else ["Needs more experience"] if candidate["score"] >= 3 else ["Technical skills gap", "Limited relevant experience"],
        "summary": f"{'Strong' if candidate['score'] >= 4 else 'Adequate' if candidate['score'] >= 3 else 'Weak'} candidate for {candidate['role']} position with {'excellent' if candidate['score'] >= 4 else 'good' if candidate['score'] >= 3 else 'limited'} technical skills."
    }

def create_mock_interviews():
    """Create mock interview data"""
    interviews = {}
    
    for i, candidate in enumerate(MOCK_CANDIDATES):
        # Create interview
        interview_id = str(uuid.uuid4())
        questions = ROLE_QUESTIONS.get(candidate["role"], ROLE_QUESTIONS["Frontend Developer"])
        
        # Create interview data
        interview = {
            "id": interview_id,
            "role_title": candidate["role"],
            "role_description": f"We are looking for an experienced {candidate['role']} to join our team. This role requires strong technical skills and excellent communication abilities.",
            "candidate_name": candidate["name"],
            "candidate_email": candidate["email"],
            "candidate_mobile": candidate["mobile"],
            "created_at": (datetime.now() - timedelta(days=i+1)).isoformat(),
            "status": "evaluated",
            "introduction": f"Welcome to your {candidate['role']} interview! I'm an AI interview assistant and I'll be guiding you through this process today.",
            "questions": questions,
            "responses": [
                {
                    "question_id": q["id"],
                    "video_filename": f"response_{interview_id}_{q['id']}.webm",
                    "transcription": f"[Demo Mode] Simulated response to: {q['question']}",
                    "timestamp": (datetime.now() - timedelta(hours=i+1)).isoformat()
                }
                for q in questions
            ],
            "transcriptions": [
                f"[Demo Mode] Simulated response to: {q['question']}"
                for q in questions
            ],
            "evaluation": generate_mock_evaluation(candidate, questions),
            "current_question_index": len(questions)
        }
        
        interviews[interview_id] = interview
    
    return interviews

def main():
    """Create and save mock data"""
    print("Creating mock interview data...")
    
    # Create mock interviews
    interviews = create_mock_interviews()
    
    # Save to interviews.json
    with open('interviews.json', 'w') as f:
        json.dump(interviews, f, indent=2)
    
    print(f"✅ Created {len(interviews)} mock interviews")
    print("✅ Mock data saved to interviews.json")
    print("\nMock candidates created:")
    for interview in interviews.values():
        print(f"  - {interview['candidate_name']} ({interview['role_title']}) - Score: {interview['evaluation']['overall_score']}/5")
    
    print(f"\n🎯 Now you can test the recruiter dashboard!")
    print("📊 Go to: http://localhost:3000/recruiter")

if __name__ == "__main__":
    main()
