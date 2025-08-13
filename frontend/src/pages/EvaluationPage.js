import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { evaluationAPI } from '../services/api';

const EvaluationPage = () => {
  const { interviewId } = useParams();
  const navigate = useNavigate();
  const [evaluation, setEvaluation] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [activeTab, setActiveTab] = useState('overview');

  useEffect(() => {
    loadEvaluation();
  }, [interviewId]);

  const loadEvaluation = async () => {
    try {
      setLoading(true);
      const evaluationData = await evaluationAPI.getDetailedEvaluation(interviewId);
      setEvaluation(evaluationData);
    } catch (error) {
      console.error('Error loading evaluation:', error);
      setError('Failed to load evaluation results.');
    } finally {
      setLoading(false);
    }
  };

  const getRecommendationColor = (recommendation) => {
    switch (recommendation) {
      case 'strong_hire':
        return 'bg-green-100 text-green-800 border-green-200';
      case 'hire':
        return 'bg-blue-100 text-blue-800 border-blue-200';
      case 'maybe':
        return 'bg-yellow-100 text-yellow-800 border-yellow-200';
      case 'no_hire':
        return 'bg-red-100 text-red-800 border-red-200';
      default:
        return 'bg-gray-100 text-gray-800 border-gray-200';
    }
  };

  const getScoreColor = (score) => {
    if (score >= 4) return 'text-green-600';
    if (score >= 3) return 'text-yellow-600';
    return 'text-red-600';
  };

  const formatRecommendation = (recommendation) => {
    return recommendation?.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase()) || 'N/A';
  };

  const renderSkillBar = (skill, rating) => {
    const percentage = (rating / 5) * 100;
    return (
      <div key={skill} className="mb-4">
        <div className="flex justify-between text-sm mb-1">
          <span className="font-medium text-gray-700 capitalize">
            {skill.replace('_', ' ')}
          </span>
          <span className={`font-semibold ${getScoreColor(rating)}`}>
            {rating}/5
          </span>
        </div>
        <div className="w-full bg-gray-200 rounded-full h-2">
          <div
            className={`h-2 rounded-full transition-all duration-300 ${
              rating >= 4 ? 'bg-green-500' : 
              rating >= 3 ? 'bg-yellow-500' : 
              'bg-red-500'
            }`}
            style={{ width: `${percentage}%` }}
          ></div>
        </div>
      </div>
    );
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading evaluation results...</p>
        </div>
      </div>
    );
  }

  if (error || !evaluation) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="bg-red-50 border border-red-200 rounded-lg p-8 max-w-md mx-auto">
          <div className="text-red-600 mb-4">
            <svg className="mx-auto h-12 w-12" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-2.5L13.732 4c-.77-.833-1.966-.833-2.736 0L4.078 16.5c-.77.833.192 2.5 1.732 2.5z" />
            </svg>
          </div>
          <h3 className="text-lg font-medium text-red-800 mb-2">Error</h3>
          <p className="text-red-600 mb-4">{error}</p>
          <button
            onClick={() => navigate('/')}
            className="bg-red-600 text-white px-4 py-2 rounded-lg hover:bg-red-700 transition-colors"
          >
            Back to Home
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-6">
            <div>
              <h1 className="text-2xl font-bold text-gray-900">Interview Evaluation</h1>
              <p className="text-gray-600">{evaluation.role_info.title} - {evaluation.candidate_info.name}</p>
            </div>
            <div className="flex items-center space-x-4">
              <button
                onClick={() => navigate('/')}
                className="text-gray-600 hover:text-gray-900 font-medium"
              >
                New Interview
              </button>
              <button
                onClick={() => navigate('/recruiter')}
                className="bg-primary-600 text-white px-4 py-2 rounded-lg hover:bg-primary-700 transition-colors"
              >
                Recruiter Dashboard
              </button>
            </div>
          </div>
        </div>
      </header>

      <div className="max-w-7xl mx-auto py-8 px-4 sm:px-6 lg:px-8">
        {/* Overall Score Card */}
        <div className="bg-white rounded-lg shadow-md p-6 mb-8">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-4">
              <div className="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center">
                <span className="text-2xl font-bold text-primary-600">
                  {evaluation.evaluation.overall_score}/5
                </span>
              </div>
              <div>
                <h2 className="text-xl font-semibold text-gray-900">Overall Assessment</h2>
                <p className="text-gray-600">{evaluation.evaluation.summary}</p>
              </div>
            </div>
            
            <div className={`px-4 py-2 rounded-lg border-2 font-semibold ${getRecommendationColor(evaluation.evaluation.recommendation)}`}>
              {formatRecommendation(evaluation.evaluation.recommendation)}
            </div>
          </div>
        </div>

        {/* Tabs */}
        <div className="bg-white rounded-lg shadow-md overflow-hidden">
          <div className="border-b border-gray-200">
            <nav className="flex space-x-8 px-6">
              {[
                { id: 'overview', name: 'Overview' },
                { id: 'responses', name: 'Q&A Responses' },
                { id: 'details', name: 'Detailed Feedback' }
              ].map((tab) => (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`py-4 px-1 border-b-2 font-medium text-sm ${
                    activeTab === tab.id
                      ? 'border-primary-500 text-primary-600'
                      : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                  }`}
                >
                  {tab.name}
                </button>
              ))}
            </nav>
          </div>

          <div className="p-6">
            {/* Overview Tab */}
            {activeTab === 'overview' && (
              <div className="space-y-6">
                {/* Skill Ratings */}
                <div>
                  <h3 className="text-lg font-semibold text-gray-900 mb-4">Skill Assessment</h3>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <div className="space-y-4">
                      {Object.entries(evaluation.evaluation.skill_ratings || {})
                        .slice(0, Math.ceil(Object.keys(evaluation.evaluation.skill_ratings || {}).length / 2))
                        .map(([skill, rating]) => renderSkillBar(skill, rating))}
                    </div>
                    <div className="space-y-4">
                      {Object.entries(evaluation.evaluation.skill_ratings || {})
                        .slice(Math.ceil(Object.keys(evaluation.evaluation.skill_ratings || {}).length / 2))
                        .map(([skill, rating]) => renderSkillBar(skill, rating))}
                    </div>
                  </div>
                </div>

                {/* Strengths and Weaknesses */}
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                  <div>
                    <h4 className="text-lg font-semibold text-gray-900 mb-3">Strengths</h4>
                    <div className="space-y-2">
                      {evaluation.evaluation.strengths?.map((strength, index) => (
                        <div key={index} className="flex items-start space-x-2">
                          <svg className="w-5 h-5 text-green-500 mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                            <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                          </svg>
                          <span className="text-gray-700">{strength}</span>
                        </div>
                      ))}
                    </div>
                  </div>

                  <div>
                    <h4 className="text-lg font-semibold text-gray-900 mb-3">Areas for Improvement</h4>
                    <div className="space-y-2">
                      {evaluation.evaluation.weaknesses?.map((weakness, index) => (
                        <div key={index} className="flex items-start space-x-2">
                          <svg className="w-5 h-5 text-yellow-500 mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                            <path fillRule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clipRule="evenodd" />
                          </svg>
                          <span className="text-gray-700">{weakness}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                </div>

                {/* Key Concerns */}
                {evaluation.evaluation.key_concerns?.length > 0 && (
                  <div>
                    <h4 className="text-lg font-semibold text-gray-900 mb-3">Key Concerns</h4>
                    <div className="bg-red-50 border border-red-200 rounded-lg p-4">
                      <div className="space-y-2">
                        {evaluation.evaluation.key_concerns.map((concern, index) => (
                          <div key={index} className="flex items-start space-x-2">
                            <svg className="w-5 h-5 text-red-500 mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                              <path fillRule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7 4a1 1 0 11-2 0 1 1 0 012 0zm-1-9a1 1 0 00-1 1v4a1 1 0 102 0V6a1 1 0 00-1-1z" clipRule="evenodd" />
                            </svg>
                            <span className="text-red-700">{concern}</span>
                          </div>
                        ))}
                      </div>
                    </div>
                  </div>
                )}
              </div>
            )}

            {/* Q&A Responses Tab */}
            {activeTab === 'responses' && (
              <div className="space-y-6">
                {evaluation.questions_and_answers?.map((qa, index) => (
                  <div key={index} className="border-b border-gray-200 pb-6 last:border-b-0">
                    <div className="flex items-start space-x-3 mb-3">
                      <div className="flex-shrink-0 w-8 h-8 bg-primary-600 text-white rounded-full flex items-center justify-center font-semibold text-sm">
                        {qa.question_number}
                      </div>
                      <div className="flex-1">
                        <div className="flex items-center space-x-2 mb-2">
                          <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800">
                            {qa.question.type}
                          </span>
                          <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                            {qa.question.focus_area?.replace('_', ' ')}
                          </span>
                        </div>
                        <h4 className="font-semibold text-gray-900 mb-2">
                          {qa.question.question}
                        </h4>
                      </div>
                    </div>
                    
                    <div className="ml-11">
                      <div className="bg-gray-50 border border-gray-200 rounded-lg p-4">
                        <h5 className="text-sm font-medium text-gray-700 mb-2">Response Transcription:</h5>
                        <p className="text-gray-800 italic leading-relaxed">
                          "{qa.transcription}"
                        </p>
                        {qa.response_timestamp && (
                          <p className="text-xs text-gray-500 mt-2">
                            Recorded: {new Date(qa.response_timestamp).toLocaleString()}
                          </p>
                        )}
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            )}

            {/* Detailed Feedback Tab */}
            {activeTab === 'details' && (
              <div className="space-y-6">
                <div>
                  <h3 className="text-lg font-semibold text-gray-900 mb-4">Detailed Analysis</h3>
                  <div className="bg-gray-50 border border-gray-200 rounded-lg p-6">
                    <div className="whitespace-pre-line text-gray-800 leading-relaxed">
                      {evaluation.evaluation.detailed_feedback}
                    </div>
                  </div>
                </div>

                <div>
                  <h4 className="text-lg font-semibold text-gray-900 mb-3">Interview Information</h4>
                  <div className="bg-white border border-gray-200 rounded-lg divide-y divide-gray-200">
                    <div className="px-4 py-3 flex justify-between">
                      <span className="font-medium text-gray-700">Candidate:</span>
                      <span className="text-gray-900">{evaluation.candidate_info.name}</span>
                    </div>
                    {evaluation.candidate_info.email && (
                      <div className="px-4 py-3 flex justify-between">
                        <span className="font-medium text-gray-700">Email:</span>
                        <span className="text-gray-900">{evaluation.candidate_info.email}</span>
                      </div>
                    )}
                    {evaluation.candidate_info.mobile && (
                      <div className="px-4 py-3 flex justify-between">
                        <span className="font-medium text-gray-700">Mobile:</span>
                        <span className="text-gray-900">{evaluation.candidate_info.mobile}</span>
                      </div>
                    )}
                    <div className="px-4 py-3 flex justify-between">
                      <span className="font-medium text-gray-700">Position:</span>
                      <span className="text-gray-900">{evaluation.role_info.title}</span>
                    </div>
                    <div className="px-4 py-3 flex justify-between">
                      <span className="font-medium text-gray-700">Interview Date:</span>
                      <span className="text-gray-900">
                        {new Date(evaluation.interview_data.created_at).toLocaleDateString()}
                      </span>
                    </div>
                    <div className="px-4 py-3 flex justify-between">
                      <span className="font-medium text-gray-700">Questions Answered:</span>
                      <span className="text-gray-900">
                        {evaluation.interview_data.responses.length} / {evaluation.interview_data.questions.length}
                      </span>
                    </div>
                  </div>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default EvaluationPage;
