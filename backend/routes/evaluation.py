from flask import Blueprint, request, jsonify
from models.interview import InterviewManager
from models.ai_service import AIService

evaluation_bp = Blueprint('evaluation', __name__)
interview_manager = InterviewManager()
ai_service = AIService()

@evaluation_bp.route('/api/evaluations', methods=['GET'])
def get_evaluations():
    """Get all completed interview evaluations for recruiter dashboard"""
    try:
        completed_interviews = interview_manager.get_completed_interviews()
        
        evaluations = []
        for interview in completed_interviews:
            if interview.evaluation:
                evaluations.append({
                    'interview_id': interview.id,
                    'candidate_name': interview.candidate_name,
                    'candidate_email': interview.candidate_email,
                    'role_title': interview.role_title,
                    'created_at': interview.created_at,
                    'overall_score': interview.evaluation.get('overall_score'),
                    'recommendation': interview.evaluation.get('recommendation'),
                    'summary': interview.evaluation.get('summary'),
                    'skill_ratings': interview.evaluation.get('skill_ratings', {}),
                    'total_questions': len(interview.questions),
                    'total_responses': len(interview.responses)
                })
        
        # Sort by overall score (descending)
        evaluations.sort(key=lambda x: x['overall_score'] or 0, reverse=True)
        
        return jsonify(evaluations)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@evaluation_bp.route('/api/evaluations/<interview_id>', methods=['GET'])
def get_detailed_evaluation(interview_id):
    """Get detailed evaluation for a specific interview"""
    try:
        interview = interview_manager.get_interview(interview_id)
        if not interview:
            return jsonify({'error': 'Interview not found'}), 404
        
        if not interview.evaluation:
            return jsonify({'error': 'Interview not yet evaluated'}), 400
        
        # Combine all interview data with detailed evaluation
        detailed_evaluation = {
            'interview_id': interview.id,
            'candidate_info': {
                'name': interview.candidate_name,
                'email': interview.candidate_email
            },
            'role_info': {
                'title': interview.role_title,
                'description': interview.role_description
            },
            'interview_data': {
                'created_at': interview.created_at,
                'status': interview.status,
                'questions': interview.questions,
                'responses': interview.responses,
                'transcriptions': interview.transcriptions
            },
            'evaluation': interview.evaluation,
            'questions_and_answers': []
        }
        
        # Combine questions with transcriptions for easy review
        for i, question in enumerate(interview.questions):
            qa_pair = {
                'question_number': i + 1,
                'question': question,
                'transcription': interview.transcriptions[i] if i < len(interview.transcriptions) else "No transcription available",
                'response_timestamp': interview.responses[i]['timestamp'] if i < len(interview.responses) else None
            }
            detailed_evaluation['questions_and_answers'].append(qa_pair)
        
        return jsonify(detailed_evaluation)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@evaluation_bp.route('/api/evaluations/<interview_id>/regenerate', methods=['POST'])
def regenerate_evaluation(interview_id):
    """Regenerate evaluation for an interview (in case of updates or improvements)"""
    try:
        interview = interview_manager.get_interview(interview_id)
        if not interview:
            return jsonify({'error': 'Interview not found'}), 404
        
        if not interview.is_complete():
            return jsonify({'error': 'Interview is not complete'}), 400
        
        # Regenerate evaluation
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
            'message': 'Evaluation regenerated successfully',
            'evaluation': evaluation
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@evaluation_bp.route('/api/evaluations/stats', methods=['GET'])
def get_evaluation_stats():
    """Get statistics for recruiter dashboard"""
    try:
        all_interviews = interview_manager.get_all_interviews()
        completed_interviews = interview_manager.get_completed_interviews()
        
        # Calculate statistics
        total_interviews = len(all_interviews)
        total_completed = len(completed_interviews)
        
        # Status distribution
        status_counts = {}
        for interview in all_interviews:
            status = interview.status
            status_counts[status] = status_counts.get(status, 0) + 1
        
        # Recommendation distribution
        recommendation_counts = {}
        score_distribution = {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}
        
        for interview in completed_interviews:
            if interview.evaluation:
                recommendation = interview.evaluation.get('recommendation', 'unknown')
                recommendation_counts[recommendation] = recommendation_counts.get(recommendation, 0) + 1
                
                score = str(interview.evaluation.get('overall_score', 0))
                if score in score_distribution:
                    score_distribution[score] += 1
        
        # Role distribution
        role_counts = {}
        for interview in all_interviews:
            role = interview.role_title
            role_counts[role] = role_counts.get(role, 0) + 1
        
        # Average scores by skill
        skill_averages = {}
        if completed_interviews:
            skills = ['technical_skills', 'communication', 'problem_solving', 'experience_relevance', 'cultural_fit']
            
            for skill in skills:
                total_score = 0
                count = 0
                for interview in completed_interviews:
                    if interview.evaluation and 'skill_ratings' in interview.evaluation:
                        skill_rating = interview.evaluation['skill_ratings'].get(skill)
                        if skill_rating is not None:
                            total_score += skill_rating
                            count += 1
                
                skill_averages[skill] = round(total_score / count, 2) if count > 0 else 0
        
        stats = {
            'total_interviews': total_interviews,
            'completed_interviews': total_completed,
            'completion_rate': round((total_completed / total_interviews * 100), 2) if total_interviews > 0 else 0,
            'status_distribution': status_counts,
            'recommendation_distribution': recommendation_counts,
            'score_distribution': score_distribution,
            'role_distribution': role_counts,
            'skill_averages': skill_averages
        }
        
        return jsonify(stats)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@evaluation_bp.route('/api/evaluations/export/<interview_id>', methods=['GET'])
def export_evaluation(interview_id):
    """Export evaluation as a formatted report"""
    try:
        interview = interview_manager.get_interview(interview_id)
        if not interview:
            return jsonify({'error': 'Interview not found'}), 404
        
        if not interview.evaluation:
            return jsonify({'error': 'Interview not yet evaluated'}), 400
        
        # Generate a formatted report
        report = f"""
INTERVIEW EVALUATION REPORT
{'=' * 50}

CANDIDATE INFORMATION
Name: {interview.candidate_name}
Email: {interview.candidate_email}
Interview Date: {interview.created_at}

ROLE INFORMATION
Position: {interview.role_title}
Description: {interview.role_description}

OVERALL ASSESSMENT
Overall Score: {interview.evaluation.get('overall_score', 'N/A')}/5
Recommendation: {interview.evaluation.get('recommendation', 'N/A').replace('_', ' ').title()}

SKILL RATINGS
"""
        
        skill_ratings = interview.evaluation.get('skill_ratings', {})
        for skill, rating in skill_ratings.items():
            skill_name = skill.replace('_', ' ').title()
            report += f"{skill_name}: {rating}/5\n"
        
        report += f"\nSTRENGTHS\n"
        strengths = interview.evaluation.get('strengths', [])
        for i, strength in enumerate(strengths, 1):
            report += f"{i}. {strength}\n"
        
        report += f"\nAREAS FOR IMPROVEMENT\n"
        weaknesses = interview.evaluation.get('weaknesses', [])
        for i, weakness in enumerate(weaknesses, 1):
            report += f"{i}. {weakness}\n"
        
        if interview.evaluation.get('key_concerns'):
            report += f"\nKEY CONCERNS\n"
            concerns = interview.evaluation.get('key_concerns', [])
            for i, concern in enumerate(concerns, 1):
                report += f"{i}. {concern}\n"
        
        report += f"\nDETAILED FEEDBACK\n{interview.evaluation.get('detailed_feedback', 'N/A')}\n"
        
        report += f"\nQUESTIONS AND RESPONSES\n{'=' * 30}\n"
        
        for i, question in enumerate(interview.questions):
            transcription = interview.transcriptions[i] if i < len(interview.transcriptions) else "No transcription available"
            report += f"\nQ{i+1}: {question['question']}\n"
            report += f"Response: {transcription}\n"
        
        return jsonify({
            'report': report,
            'filename': f"interview_report_{interview.candidate_name.replace(' ', '_')}_{interview.id[:8]}.txt"
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
