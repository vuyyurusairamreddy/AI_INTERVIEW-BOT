import openai
import json
import os
import random
from typing import List, Dict, Any

class AIService:
    def __init__(self):
        self.api_key = os.getenv('OPENAI_API_KEY')
        self.demo_mode = not bool(self.api_key and self.api_key.strip())
        
        if not self.demo_mode:
            openai.api_key = self.api_key
            self.client = openai.OpenAI()
        else:
            print("Running in DEMO MODE - AI features will use fallback responses")

    def generate_introduction(self, role_title: str, role_description: str) -> str:
        """Generate a personalized introduction for the interview"""
        if self.demo_mode:
            return f"Welcome to your {role_title} interview! I'm an AI interview assistant and I'll be guiding you through this process today.\n\nI'll be asking you 5 thoughtful questions about your experience and qualifications for this role. Each question will be displayed one at a time, and you can record your video response using your camera and microphone.\n\nTake your time to think about each answer - there's no rush. This is your opportunity to showcase your skills and experience. When you're ready, we can begin!\n\n[Note: This is running in demo mode - AI features are limited without an OpenAI API key]"
        
        prompt = f"""
        You are an AI interview bot conducting a video interview for a {role_title} position.
        
        Role Description: {role_description}
        
        Generate a warm, professional introduction that:
        1. Welcomes the candidate
        2. Mentions the specific role they're applying for
        3. Explains the interview process (5-7 questions, video recording)
        4. Encourages them to be authentic and detailed in responses
        5. Keeps it under 150 words
        
        Make it conversational and encouraging.
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=200,
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"Error generating introduction: {e}")
            return f"Welcome to your {role_title} interview! I'll be asking you a series of questions to better understand your qualifications and experience. Please answer each question thoroughly, and don't worry - this is your opportunity to showcase your skills!"

    def generate_interview_questions(self, role_title: str, role_description: str) -> List[Dict[str, Any]]:
        """Generate 5-7 role-specific interview questions"""
        prompt = f"""
        Generate 6 interview questions for a {role_title} position.
        
        Role Description: {role_description}
        
        Create a mix of:
        - 2-3 technical/role-specific questions
        - 2-3 behavioral/experience questions  
        - 1 situational/problem-solving question
        
        Format as JSON array with this structure:
        [
            {{
                "id": 1,
                "question": "Question text here",
                "type": "technical|behavioral|situational",
                "focus_area": "specific skill or competency"
            }}
        ]
        
        Make questions specific to the role and engaging.
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=800,
                temperature=0.8
            )
            
            content = response.choices[0].message.content.strip()
            # Extract JSON from response
            start_idx = content.find('[')
            end_idx = content.rfind(']') + 1
            json_str = content[start_idx:end_idx]
            
            questions = json.loads(json_str)
            return questions
        except Exception as e:
            print(f"Error generating questions: {e}")
            # Fallback questions
            return [
                {
                    "id": 1,
                    "question": f"Tell me about your experience relevant to this {role_title} position.",
                    "type": "behavioral",
                    "focus_area": "experience"
                },
                {
                    "id": 2,
                    "question": "What interests you most about this role and our company?",
                    "type": "behavioral", 
                    "focus_area": "motivation"
                },
                {
                    "id": 3,
                    "question": "Describe a challenging project you've worked on. How did you overcome obstacles?",
                    "type": "situational",
                    "focus_area": "problem_solving"
                },
                {
                    "id": 4,
                    "question": f"What technical skills do you have that make you suitable for this {role_title} position?",
                    "type": "technical",
                    "focus_area": "technical_skills"
                },
                {
                    "id": 5,
                    "question": "How do you handle working under pressure or tight deadlines?",
                    "type": "behavioral",
                    "focus_area": "stress_management"
                }
            ]

    def _generate_random_transcription(self, question_text: str) -> str:
        """Generate realistic demo transcription based on question type"""
        sample_responses = {
            "experience": [
                "I have about 3 years of experience in this field, working primarily with modern frameworks and technologies. In my previous role at TechCorp, I was responsible for developing and maintaining web applications that served thousands of users daily.",
                "My background includes 5 years in software development, with a focus on full-stack applications. I've worked on projects ranging from small startups to enterprise-level solutions, which has given me exposure to different architectures and best practices.",
                "I started my career 2 years ago as a junior developer and have been steadily growing my skills. I've worked on several challenging projects including an e-commerce platform and a real-time chat application."
            ],
            "motivation": [
                "What excites me most about this role is the opportunity to work with cutting-edge technology and contribute to meaningful projects. I'm particularly interested in your company's commitment to innovation and the collaborative team environment.",
                "I'm drawn to this position because it aligns perfectly with my career goals and interests. The chance to work on scalable solutions and learn from experienced team members is very appealing to me.",
                "This role represents exactly the kind of challenge I'm looking for. I'm excited about the possibility of contributing to your team's success while continuing to develop my technical and professional skills."
            ],
            "problem_solving": [
                "One challenging project I worked on involved optimizing a slow-performing database query that was affecting user experience. I approached it systematically - first identifying the bottleneck, then researching different optimization techniques, and finally implementing an indexing strategy that improved performance by 80%.",
                "I faced a difficult situation when our deployment pipeline broke right before a major release. I quickly organized the team, identified the root cause in our CI/CD configuration, and implemented a temporary workaround while developing a permanent fix. We managed to deploy on schedule.",
                "Recently, I had to debug a complex memory leak in our application. I used profiling tools to identify the issue, collaborated with senior developers to understand the root cause, and implemented a solution that not only fixed the leak but also improved overall application stability."
            ],
            "technical_skills": [
                "I'm proficient in JavaScript, Python, and React. I have experience with cloud platforms like AWS, and I'm comfortable working with both SQL and NoSQL databases. I also have knowledge of containerization with Docker and basic DevOps practices.",
                "My technical stack includes Java, Spring Boot, and Angular on the frontend. I'm experienced with microservices architecture, REST API development, and have worked extensively with PostgreSQL and Redis. I'm also familiar with Kubernetes and CI/CD pipelines.",
                "I specialize in Python and Django for backend development, with React for frontend work. I have experience with machine learning libraries like TensorFlow and scikit-learn, and I'm comfortable working with both relational and graph databases."
            ],
            "stress_management": [
                "When working under pressure, I focus on prioritizing tasks and breaking complex problems into smaller, manageable pieces. I communicate regularly with my team about progress and potential roadblocks, and I'm not afraid to ask for help when needed.",
                "I handle tight deadlines by staying organized and maintaining clear communication with stakeholders. I use time-boxing techniques to stay focused, and I always build in small buffers for unexpected issues. Regular breaks also help me maintain clarity and avoid burnout.",
                "Under pressure, I rely on my experience and established processes. I make sure to document my approach, keep stakeholders informed of progress, and focus on delivering the most critical features first. I've found that staying calm and methodical is key to success."
            ],
            "default": [
                "That's a great question. Based on my experience and background, I believe I can bring significant value to this role through my technical skills and collaborative approach.",
                "I think this touches on something really important. From my perspective, the key is to balance technical excellence with practical business needs and team collaboration.",
                "This is definitely an area I'm passionate about. I've had experience with similar challenges in my previous roles and I'm confident I can apply those lessons here."
            ]
        }
        
        # Determine response category based on question content
        question_lower = question_text.lower()
        if "experience" in question_lower or "background" in question_lower:
            category = "experience"
        elif "interest" in question_lower or "why" in question_lower or "company" in question_lower:
            category = "motivation"
        elif "challenging" in question_lower or "problem" in question_lower or "obstacle" in question_lower:
            category = "problem_solving"
        elif "technical" in question_lower or "skill" in question_lower or "technology" in question_lower:
            category = "technical_skills"
        elif "pressure" in question_lower or "deadline" in question_lower or "stress" in question_lower:
            category = "stress_management"
        else:
            category = "default"
        
        return random.choice(sample_responses[category])
    
    def _generate_random_evaluation(self, role_title: str, questions: List[Dict], transcriptions: List[str]) -> Dict[str, Any]:
        """Generate a realistic randomized evaluation for demo mode"""
        
        # Randomize overall performance
        performance_level = random.choice(["excellent", "good", "average", "below_average"])
        
        if performance_level == "excellent":
            overall_score = random.choice([4, 5])
            recommendation = random.choice(["strong_hire", "hire"])
        elif performance_level == "good":
            overall_score = random.choice([3, 4])
            recommendation = random.choice(["hire", "maybe"])
        elif performance_level == "average":
            overall_score = 3
            recommendation = "maybe"
        else:
            overall_score = random.choice([1, 2])
            recommendation = "no_hire"
        
        # Generate skill ratings with some variance
        base_score = overall_score
        skill_ratings = {}
        for skill in ["technical_skills", "communication", "problem_solving", "experience_relevance", "cultural_fit"]:
            # Add some randomness around the base score
            variance = random.randint(-1, 1)
            score = max(1, min(5, base_score + variance))
            skill_ratings[skill] = score
        
        # Generate strengths based on performance level
        strength_pools = {
            "excellent": [
                "Exceptional technical knowledge and problem-solving abilities",
                "Outstanding communication skills and articulation of complex concepts",
                "Demonstrated strong leadership potential and team collaboration",
                "Impressive portfolio of relevant projects and achievements",
                "Shows great enthusiasm and cultural alignment with company values",
                "Highly analytical approach to problem-solving",
                "Excellent understanding of industry best practices",
                "Strong ability to learn and adapt to new technologies"
            ],
            "good": [
                "Solid technical foundation with room for growth",
                "Good communication skills and professional demeanor",
                "Relevant experience that aligns well with role requirements",
                "Demonstrates problem-solving capabilities and logical thinking",
                "Shows genuine interest in the role and company mission",
                "Collaborative mindset and team-oriented approach",
                "Good understanding of current industry trends",
                "Proactive attitude toward learning and development"
            ],
            "average": [
                "Basic technical skills relevant to the position",
                "Adequate communication and presentation abilities",
                "Some relevant experience, though limited in scope",
                "Shows willingness to learn and grow in the role",
                "Demonstrates basic understanding of role requirements",
                "Friendly personality and positive attitude"
            ],
            "below_average": [
                "Shows up prepared for the interview",
                "Demonstrates basic understanding of the field",
                "Willing to learn and accept feedback"
            ]
        }
        
        # Generate weaknesses/areas for improvement
        weakness_pools = {
            "excellent": [
                "Could benefit from more experience with specific industry tools",
                "Might want to develop stronger presentation skills for client-facing work"
            ],
            "good": [
                "Could benefit from more hands-on experience with advanced technologies",
                "Would benefit from exposure to larger-scale project management",
                "Could strengthen knowledge in specific technical areas relevant to role",
                "Might benefit from more experience in agile development methodologies"
            ],
            "average": [
                "Needs to develop stronger technical depth in key areas",
                "Could improve confidence in articulating technical concepts",
                "Would benefit from more practical experience with real-world projects",
                "Needs to strengthen problem-solving approach and methodology"
            ],
            "below_average": [
                "Significant gaps in required technical knowledge",
                "Needs substantial improvement in communication and presentation skills",
                "Lacks sufficient relevant experience for the role level",
                "Would require extensive training and mentorship"
            ]
        }
        
        # Select random strengths and weaknesses
        strengths = random.sample(strength_pools[performance_level], 
                                random.randint(3, min(5, len(strength_pools[performance_level]))))
        weaknesses = random.sample(weakness_pools[performance_level], 
                                 random.randint(2, min(4, len(weakness_pools[performance_level]))))
        
        # Generate detailed feedback
        feedback_templates = {
            "excellent": f"The candidate demonstrated exceptional qualifications for the {role_title} position. Their responses showed deep technical knowledge, excellent problem-solving abilities, and strong communication skills. They provided specific, relevant examples from their experience and showed genuine enthusiasm for the role. The candidate's approach to technical challenges was methodical and well-reasoned, indicating they would be a valuable addition to the team. Their cultural fit appears strong based on their values alignment and collaborative mindset.",
            
            "good": f"The candidate shows solid potential for the {role_title} role. They demonstrated good technical fundamentals and relevant experience, though some areas could benefit from further development. Their communication was clear and professional, and they showed genuine interest in the position. While they may need some initial guidance in certain technical areas, their willingness to learn and positive attitude suggest they would grow well within the role. Overall, they present a good balance of skills and cultural fit.",
            
            "average": f"The candidate meets basic requirements for the {role_title} position but shows limited depth in key areas. While they demonstrate fundamental understanding of relevant technologies and concepts, their responses lacked the detail and specificity expected for this role level. They would likely require significant onboarding and mentorship to reach full productivity. However, their attitude toward learning is positive, which could facilitate growth with proper support.",
            
            "below_average": f"The candidate shows interest in the {role_title} position but currently lacks the technical depth and experience required for success in this role. Their responses indicated significant knowledge gaps in key areas, and they would need extensive training to meet role expectations. While their enthusiasm is appreciated, the level of support required may not align with current team capacity and project timelines."
        }
        
        # Generate key concerns
        concern_pools = {
            "excellent": [],
            "good": [
                "May need time to ramp up on specific company technologies",
                "Initial learning curve expected in some advanced areas"
            ],
            "average": [
                "Significant onboarding time will be required",
                "May struggle with complex technical challenges initially",
                "Will need close mentorship for first few months"
            ],
            "below_average": [
                "Substantial skill gaps in core technical areas",
                "May not meet performance expectations within reasonable timeframe",
                "Extensive training investment required with uncertain ROI"
            ]
        }
        
        concerns = concern_pools[performance_level]
        
        # Generate summary
        summary_templates = {
            "excellent": f"Exceptional candidate for {role_title} with strong technical skills and excellent cultural fit.",
            "good": f"Solid candidate for {role_title} with good potential for growth and contribution.",
            "average": f"Average candidate for {role_title} who meets basic requirements but would need significant development.",
            "below_average": f"Candidate lacks sufficient qualifications for {role_title} at this time."
        }
        
        return {
            "overall_score": overall_score,
            "recommendation": recommendation,
            "strengths": strengths,
            "weaknesses": weaknesses,
            "skill_ratings": skill_ratings,
            "detailed_feedback": feedback_templates[performance_level],
            "key_concerns": concerns,
            "summary": summary_templates[performance_level]
        }

    def transcribe_audio(self, audio_file_path: str, question_text: str = "") -> str:
        """Transcribe audio using OpenAI Whisper"""
        if self.demo_mode:
            # Generate realistic transcription based on question content
            if question_text:
                return self._generate_random_transcription(question_text)
            else:
                return "Thank you for the question. I'm excited to share my experience and discuss how I can contribute to this role."
        
        try:
            with open(audio_file_path, 'rb') as audio_file:
                transcript = self.client.audio.transcriptions.create(
                    model="whisper-1",
                    file=audio_file
                )
                return transcript.text
        except Exception as e:
            print(f"Error transcribing audio: {e}")
            return "Transcription failed. Please try recording again."

    def evaluate_candidate(self, role_title: str, role_description: str, 
                         questions: List[Dict], transcriptions: List[str]) -> Dict[str, Any]:
        """Generate comprehensive candidate evaluation"""
        
        if self.demo_mode:
            return self._generate_random_evaluation(role_title, questions, transcriptions)
        
        # Combine questions with transcriptions
        qa_pairs = []
        for i, question in enumerate(questions):
            transcription = transcriptions[i] if i < len(transcriptions) else "No response provided"
            qa_pairs.append(f"Q{i+1}: {question['question']}\nA{i+1}: {transcription}\n")
        
        qa_text = "\n".join(qa_pairs)
        
        prompt = f"""
        Evaluate this candidate interview for a {role_title} position.
        
        Role Description: {role_description}
        
        Interview Q&A:
        {qa_text}
        
        Provide a comprehensive evaluation in JSON format:
        {{
            "overall_score": <1-5 integer>,
            "recommendation": "strong_hire|hire|maybe|no_hire",
            "strengths": [list of 3-5 key strengths],
            "weaknesses": [list of 2-4 areas for improvement],
            "skill_ratings": {{
                "technical_skills": <1-5>,
                "communication": <1-5>,
                "problem_solving": <1-5>,
                "experience_relevance": <1-5>,
                "cultural_fit": <1-5>
            }},
            "detailed_feedback": "2-3 paragraph detailed analysis",
            "key_concerns": [list of main concerns if any],
            "summary": "Brief 1-2 sentence summary"
        }}
        
        Base evaluation on:
        - Relevance of experience to role
        - Quality and depth of responses  
        - Communication clarity
        - Technical knowledge demonstrated
        - Problem-solving approach
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=1200,
                temperature=0.3
            )
            
            content = response.choices[0].message.content.strip()
            # Extract JSON from response
            start_idx = content.find('{')
            end_idx = content.rfind('}') + 1
            json_str = content[start_idx:end_idx]
            
            evaluation = json.loads(json_str)
            return evaluation
        except Exception as e:
            print(f"Error evaluating candidate: {e}")
            # Fallback evaluation
            return {
                "overall_score": 3,
                "recommendation": "maybe",
                "strengths": ["Participated in interview", "Provided responses"],
                "weaknesses": ["Evaluation could not be completed"],
                "skill_ratings": {
                    "technical_skills": 3,
                    "communication": 3, 
                    "problem_solving": 3,
                    "experience_relevance": 3,
                    "cultural_fit": 3
                },
                "detailed_feedback": "Technical evaluation could not be completed due to processing error.",
                "key_concerns": ["Unable to properly assess responses"],
                "summary": "Evaluation incomplete due to technical issues."
            }
