# AI-Powered Video Interview Bot MVP

A browser-based interview bot that conducts personalized video interviews using AI to generate questions, transcribe responses, and evaluate candidates.

## Tech Stack

### Backend
- **Flask**: Python web framework for API endpoints
- **OpenAI GPT-4**: LLM for generating interview questions, summaries, and evaluations
- **OpenAI Whisper**: Speech-to-text transcription
- **Flask-CORS**: Cross-origin resource sharing
- **Python-dotenv**: Environment variable management

### Frontend
- **React**: Frontend framework
- **MediaRecorder API**: Browser-based video recording
- **Axios**: HTTP client for API calls
- **Tailwind CSS**: Styling framework
- **React Router**: Navigation

## Features

1. **AI-Generated Introduction**: Personalized greeting based on role description
2. **Dynamic Question Generation**: 5-7 role-specific interview questions
3. **Video Recording**: Browser-based recording with MediaRecorder API
4. **Speech-to-Text Transcription**: AI-powered transcription of responses
5. **AI Evaluation**: Structured skill assessment and candidate summary
6. **Recruiter Dashboard**: View transcriptions and evaluations

## Prompt Design Approach

### Question Generation
- Role-specific prompts that incorporate job title and description
- Structured output format for consistent question types
- Mix of technical and behavioral questions

### Evaluation Prompts
- Multi-criteria assessment (technical skills, communication, experience)
- Scoring rubric (1-5 scale) with detailed feedback
- Structured JSON output for easy parsing

### Summary Generation
- Key strengths and weaknesses identification
- Overall recommendation
- Specific examples from candidate responses

## Setup Instructions

### Prerequisites
- Node.js (v16+)
- Python 3.8+
- OpenAI API key

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # Mac/Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file:
```
OPENAI_API_KEY=your_openai_api_key_here
```

5. Run the Flask server:
```bash
python app.py
```

Backend will run on http://localhost:5000

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

Frontend will run on http://localhost:3000

## Usage

1. **Start Interview**: Enter role title and description
2. **AI Introduction**: Bot provides personalized greeting
3. **Question Flow**: Answer 5-7 AI-generated questions via video recording
4. **Transcription**: Responses are automatically transcribed
5. **Evaluation**: Receive AI-generated skill assessment and summary
6. **Recruiter View**: Access candidate reports and evaluations

## Project Structure

```
ai-interview-bot/
├── backend/
│   ├── app.py                 # Flask application
│   ├── models/
│   │   ├── interview.py       # Interview logic
│   │   └── ai_service.py      # AI integrations
│   ├── routes/
│   │   ├── interview.py       # Interview endpoints
│   │   └── evaluation.py      # Evaluation endpoints
│   ├── requirements.txt       # Python dependencies
│   └── .env                   # Environment variables
├── frontend/
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── pages/            # Page components
│   │   ├── services/         # API services
│   │   └── utils/            # Utility functions
│   ├── package.json          # Node dependencies
│   └── tailwind.config.js    # Tailwind configuration
└── README.md                 # This file
```

## Mock Data

The application includes mock role descriptions and sample data for testing:
- Frontend Developer
- Backend Developer
- Product Manager
- Data Scientist

## Scalability Features

- Modular AI service architecture
- Template-based question generation
- Configurable evaluation criteria
- Easy addition of new roles and question types

## Future Enhancements

- Multi-language support
- Advanced recruiter dashboard
- Custom scoring rubrics
- Integration with ATS systems
- Real-time interview feedback
