import uuid
import json
import os
from datetime import datetime
from typing import Dict, List, Any, Optional

class Interview:
    def __init__(self, role_title: str, role_description: str):
        self.id = str(uuid.uuid4())
        self.role_title = role_title
        self.role_description = role_description
        self.candidate_name = ""
        self.candidate_email = ""
        self.candidate_mobile = ""
        self.created_at = datetime.now().isoformat()
        self.status = "created"  # created, in_progress, completed, evaluated
        self.introduction = ""
        self.questions = []
        self.responses = []  # List of response objects
        self.transcriptions = []
        self.evaluation = None
        self.current_question_index = 0

    def to_dict(self) -> Dict[str, Any]:
        """Convert interview to dictionary"""
        return {
            'id': self.id,
            'role_title': self.role_title,
            'role_description': self.role_description,
            'candidate_name': self.candidate_name,
            'candidate_email': self.candidate_email,
            'candidate_mobile': self.candidate_mobile,
            'created_at': self.created_at,
            'status': self.status,
            'introduction': self.introduction,
            'questions': self.questions,
            'responses': self.responses,
            'transcriptions': self.transcriptions,
            'evaluation': self.evaluation,
            'current_question_index': self.current_question_index
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Interview':
        """Create interview from dictionary"""
        interview = cls(data['role_title'], data['role_description'])
        interview.id = data['id']
        interview.candidate_name = data.get('candidate_name', '')
        interview.candidate_email = data.get('candidate_email', '')
        interview.candidate_mobile = data.get('candidate_mobile', '')
        interview.created_at = data['created_at']
        interview.status = data['status']
        interview.introduction = data.get('introduction', '')
        interview.questions = data.get('questions', [])
        interview.responses = data.get('responses', [])
        interview.transcriptions = data.get('transcriptions', [])
        interview.evaluation = data.get('evaluation')
        interview.current_question_index = data.get('current_question_index', 0)
        return interview

    def set_candidate_info(self, name: str, email: str):
        """Set candidate information"""
        self.candidate_name = name
        self.candidate_email = email

    def set_introduction(self, introduction: str):
        """Set AI-generated introduction"""
        self.introduction = introduction

    def set_questions(self, questions: List[Dict[str, Any]]):
        """Set interview questions"""
        self.questions = questions

    def add_response(self, question_id: int, video_blob: bytes, transcription: str = ""):
        """Add a response for a specific question"""
        response = {
            'question_id': question_id,
            'video_filename': f"response_{self.id}_{question_id}.webm",
            'transcription': transcription,
            'timestamp': datetime.now().isoformat()
        }
        
        # Save video blob to file
        os.makedirs(f'uploads/{self.id}', exist_ok=True)
        video_path = f'uploads/{self.id}/{response["video_filename"]}'
        with open(video_path, 'wb') as f:
            f.write(video_blob)
        
        self.responses.append(response)
        if transcription:
            self.transcriptions.append(transcription)

    def get_current_question(self) -> Optional[Dict[str, Any]]:
        """Get the current question"""
        if self.current_question_index < len(self.questions):
            return self.questions[self.current_question_index]
        return None

    def move_to_next_question(self) -> bool:
        """Move to next question. Returns True if moved, False if at end"""
        if self.current_question_index < len(self.questions) - 1:
            self.current_question_index += 1
            return True
        return False

    def is_complete(self) -> bool:
        """Check if interview is complete"""
        return len(self.responses) >= len(self.questions)

    def set_evaluation(self, evaluation: Dict[str, Any]):
        """Set candidate evaluation"""
        self.evaluation = evaluation
        self.status = "evaluated"

class InterviewManager:
    """Manages multiple interview sessions"""
    
    def __init__(self):
        self.interviews: Dict[str, Interview] = {}
        self.data_file = 'interviews.json'
        self.load_interviews()

    def create_interview(self, role_title: str, role_description: str) -> Interview:
        """Create new interview session"""
        interview = Interview(role_title, role_description)
        self.interviews[interview.id] = interview
        self.save_interviews()
        return interview

    def get_interview(self, interview_id: str) -> Optional[Interview]:
        """Get interview by ID"""
        return self.interviews.get(interview_id)

    def update_interview(self, interview: Interview):
        """Update existing interview"""
        self.interviews[interview.id] = interview
        self.save_interviews()

    def get_all_interviews(self) -> List[Interview]:
        """Get all interviews"""
        return list(self.interviews.values())

    def get_completed_interviews(self) -> List[Interview]:
        """Get completed interviews with evaluations"""
        return [i for i in self.interviews.values() if i.status == "evaluated"]

    def save_interviews(self):
        """Save interviews to JSON file"""
        try:
            data = {id: interview.to_dict() for id, interview in self.interviews.items()}
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving interviews: {e}")

    def load_interviews(self):
        """Load interviews from JSON file"""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    self.interviews = {
                        id: Interview.from_dict(interview_data) 
                        for id, interview_data in data.items()
                    }
        except Exception as e:
            print(f"Error loading interviews: {e}")
            self.interviews = {}

# Sample role descriptions for testing
SAMPLE_ROLES = {
    "frontend_developer": {
        "title": "Frontend Developer",
        "description": "We are looking for a skilled Frontend Developer to join our team. The ideal candidate will have experience with React, TypeScript, and modern CSS frameworks. You will be responsible for building responsive, user-friendly web applications and collaborating with designers and backend developers. Experience with state management (Redux/Context API), testing frameworks (Jest, React Testing Library), and version control (Git) is required."
    },
    "backend_developer": {
        "title": "Backend Developer", 
        "description": "Join our backend team as a Python/Node.js Developer. You will design and implement scalable APIs, work with databases (PostgreSQL, MongoDB), and ensure system reliability and performance. The role requires experience with cloud platforms (AWS/GCP), containerization (Docker), and API design principles. Knowledge of microservices architecture and CI/CD pipelines is a plus."
    },
    "product_manager": {
        "title": "Product Manager",
        "description": "We are seeking an experienced Product Manager to drive product strategy and execution. You will work cross-functionally with engineering, design, and business teams to define product requirements, prioritize features, and deliver exceptional user experiences. The ideal candidate has experience with agile methodologies, user research, data analysis, and product roadmap planning."
    },
    "data_scientist": {
        "title": "Data Scientist",
        "description": "Looking for a Data Scientist to join our analytics team. You will work with large datasets, build predictive models, and provide actionable insights to drive business decisions. Required skills include Python/R, SQL, machine learning libraries (scikit-learn, pandas, numpy), and experience with data visualization tools. Knowledge of statistical analysis and A/B testing is essential."
    }
}
