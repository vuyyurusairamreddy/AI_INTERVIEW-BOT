from flask import Blueprint, request, jsonify, send_file
import os
import tempfile
from models.interview import InterviewManager, SAMPLE_ROLES
from models.ai_service import AIService

interview_bp = Blueprint('interview', __name__)
interview_manager = InterviewManager()
ai_service = AIService()

@interview_bp.route('/api/sample-roles', methods=['GET'])
def get_sample_roles():
    """Get sample role descriptions for testing"""
    return jsonify(SAMPLE_ROLES)

@interview_bp.route('/api/interviews', methods=['POST'])
def create_interview():
    """Create a new interview session"""
    try:
        data = request.get_json()
        role_title = data.get('role_title', '')
        role_description = data.get('role_description', '')
        
        if not role_title or not role_description:
            return jsonify({'error': 'Role title and description are required'}), 400
        
        # Create interview
        interview = interview_manager.create_interview(role_title, role_description)
        
        # Generate AI introduction
        introduction = ai_service.generate_introduction(role_title, role_description)
        interview.set_introduction(introduction)
        
        # Generate interview questions
        questions = ai_service.generate_interview_questions(role_title, role_description)
        interview.set_questions(questions)
        
        interview.status = "ready"
        interview_manager.update_interview(interview)
        
        return jsonify({
            'interview_id': interview.id,
            'introduction': introduction,
            'questions': questions,
            'total_questions': len(questions)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@interview_bp.route('/api/interviews/<interview_id>', methods=['GET'])
def get_interview(interview_id):
    """Get interview details"""
    interview = interview_manager.get_interview(interview_id)
    if not interview:
        return jsonify({'error': 'Interview not found'}), 404
    
    return jsonify(interview.to_dict())

@interview_bp.route('/api/interviews/<interview_id>/candidate', methods=['POST'])
def set_candidate_info(interview_id):
    """Set candidate information for interview"""
    try:
        interview = interview_manager.get_interview(interview_id)
        if not interview:
            return jsonify({'error': 'Interview not found'}), 404
        
        data = request.get_json()
        name = data.get('name', '')
        email = data.get('email', '')
        mobile = data.get('mobile', '')
        
        interview.set_candidate_info(name, email)
        if mobile:
            interview.candidate_mobile = mobile
        interview.status = "in_progress"
        interview_manager.update_interview(interview)
        
        return jsonify({'success': True})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@interview_bp.route('/api/interviews/<interview_id>/current-question', methods=['GET'])
def get_current_question(interview_id):
    """Get the current question for the interview"""
    interview = interview_manager.get_interview(interview_id)
    if not interview:
        return jsonify({'error': 'Interview not found'}), 404
    
    current_question = interview.get_current_question()
    if not current_question:
        return jsonify({
            'completed': True,
            'message': 'Interview completed',
            'total_responses': len(interview.responses)
        })
    
    return jsonify({
        'question': current_question,
        'question_number': interview.current_question_index + 1,
        'total_questions': len(interview.questions),
        'completed': False
    })

@interview_bp.route('/api/interviews/<interview_id>/responses', methods=['POST'])
def submit_response(interview_id):
    """Submit a video response for the current question"""
    try:
        interview = interview_manager.get_interview(interview_id)
        if not interview:
            return jsonify({'error': 'Interview not found'}), 404
        
        current_question = interview.get_current_question()
        if not current_question:
            return jsonify({'error': 'No current question available'}), 400
        
        # Get video file from request
        if 'video' not in request.files:
            return jsonify({'error': 'No video file provided'}), 400
        
        video_file = request.files['video']
        if video_file.filename == '':
            return jsonify({'error': 'No video file selected'}), 400
        
        # Read video data
        video_data = video_file.read()
        
        # Create temporary file for transcription
        with tempfile.NamedTemporaryFile(delete=False, suffix='.webm') as temp_file:
            temp_file.write(video_data)
            temp_file_path = temp_file.name
        
        try:
            # Transcribe the audio with question context for better demo responses
            question_text = current_question.get('question', '')
            transcription = ai_service.transcribe_audio(temp_file_path, question_text)
        except Exception as e:
            print(f"Transcription error: {e}")
            transcription = "Transcription failed - please ensure audio is clear"
        finally:
            # Clean up temporary file
            if os.path.exists(temp_file_path):
                os.unlink(temp_file_path)
        
        # Add response to interview
        interview.add_response(current_question['id'], video_data, transcription)
        
        # Move to next question
        has_next = interview.move_to_next_question()
        
        # Check if interview is complete
        if not has_next:
            interview.status = "completed"
        
        interview_manager.update_interview(interview)
        
        return jsonify({
            'success': True,
            'transcription': transcription,
            'has_next_question': has_next,
            'completed': not has_next
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@interview_bp.route('/api/interviews/<interview_id>/next-question', methods=['POST'])
def next_question(interview_id):
    """Move to next question (alternative endpoint)"""
    interview = interview_manager.get_interview(interview_id)
    if not interview:
        return jsonify({'error': 'Interview not found'}), 404
    
    has_next = interview.move_to_next_question()
    interview_manager.update_interview(interview)
    
    return jsonify({
        'has_next': has_next,
        'current_question_index': interview.current_question_index
    })

@interview_bp.route('/api/interviews/<interview_id>/complete', methods=['POST'])
def complete_interview(interview_id):
    """Mark interview as completed and trigger evaluation"""
    try:
        interview = interview_manager.get_interview(interview_id)
        if not interview:
            return jsonify({'error': 'Interview not found'}), 404
        
        if not interview.is_complete():
            return jsonify({'error': 'Interview is not complete'}), 400
        
        # Generate evaluation
        evaluation = ai_service.evaluate_candidate(
            interview.role_title,
            interview.role_description,
            interview.questions,
            interview.transcriptions
        )
        
        interview.set_evaluation(evaluation)
        interview_manager.update_interview(interview)
        
        return jsonify({
            'success': True,
            'evaluation': evaluation
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@interview_bp.route('/api/interviews', methods=['GET'])
def list_interviews():
    """Get list of all interviews"""
    interviews = interview_manager.get_all_interviews()
    
    # Return basic info for listing
    interview_list = []
    for interview in interviews:
        interview_list.append({
            'id': interview.id,
            'role_title': interview.role_title,
            'candidate_name': interview.candidate_name,
            'created_at': interview.created_at,
            'status': interview.status,
            'total_questions': len(interview.questions),
            'total_responses': len(interview.responses)
        })
    
    return jsonify(interview_list)

@interview_bp.route('/api/interviews/<interview_id>/video/<int:question_id>', methods=['GET'])
def get_video_response(interview_id, question_id):
    """Get video response for a specific question"""
    interview = interview_manager.get_interview(interview_id)
    if not interview:
        return jsonify({'error': 'Interview not found'}), 404
    
    # Find the response for this question
    response = None
    for r in interview.responses:
        if r['question_id'] == question_id:
            response = r
            break
    
    if not response:
        return jsonify({'error': 'Response not found'}), 404
    
    video_path = f'uploads/{interview_id}/{response["video_filename"]}'
    if not os.path.exists(video_path):
        return jsonify({'error': 'Video file not found'}), 404
    
    return send_file(video_path, mimetype='video/webm')
