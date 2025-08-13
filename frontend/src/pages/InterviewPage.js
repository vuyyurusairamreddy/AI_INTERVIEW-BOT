import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { interviewAPI } from '../services/api';
import VideoRecorder from '../components/VideoRecorder';

const InterviewPage = () => {
  const { interviewId } = useParams();
  const navigate = useNavigate();
  
  const [interview, setInterview] = useState(null);
  const [currentQuestion, setCurrentQuestion] = useState(null);
  const [currentQuestionData, setCurrentQuestionData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [showIntroduction, setShowIntroduction] = useState(true);
  const [candidateInfo, setCandidateInfo] = useState({ name: '', email: '', mobile: '' });
  const [candidateInfoSet, setCandidateInfoSet] = useState(false);
  const [error, setError] = useState('');
  const [transcription, setTranscription] = useState('');
  const [interviewComplete, setInterviewComplete] = useState(false);

  useEffect(() => {
    loadInterview();
  }, [interviewId]);

  const loadInterview = async () => {
    try {
      setLoading(true);
      const interviewData = await interviewAPI.getInterview(interviewId);
      setInterview(interviewData);
      
      if (interviewData.candidate_name) {
        setCandidateInfo({
          name: interviewData.candidate_name,
          email: interviewData.candidate_email || '',
          mobile: interviewData.candidate_mobile || ''
        });
        setCandidateInfoSet(true);
        loadCurrentQuestion();
      }
    } catch (error) {
      console.error('Error loading interview:', error);
      setError('Failed to load interview. Please check your link and try again.');
    } finally {
      setLoading(false);
    }
  };

  const loadCurrentQuestion = async () => {
    try {
      const questionData = await interviewAPI.getCurrentQuestion(interviewId);
      
      if (questionData.completed) {
        setInterviewComplete(true);
        setCurrentQuestion(null);
      } else {
        setCurrentQuestion(questionData);
        setCurrentQuestionData(questionData.question);
      }
    } catch (error) {
      console.error('Error loading current question:', error);
      setError('Failed to load question.');
    }
  };

  const handleCandidateInfoSubmit = async (e) => {
    e.preventDefault();
    if (!candidateInfo.name.trim()) {
      setError('Please enter your name.');
      return;
    }
    
    try {
      await interviewAPI.setCandidateInfo(
        interviewId,
        candidateInfo.name.trim(),
        candidateInfo.email.trim(),
        candidateInfo.mobile.trim()
      );
      setCandidateInfoSet(true);
      setShowIntroduction(true);
      setError('');
    } catch (error) {
      console.error('Error setting candidate info:', error);
      setError('Failed to save your information. Please try again.');
    }
  };

  const handleStartInterview = () => {
    setShowIntroduction(false);
    loadCurrentQuestion();
  };

  const handleRecordingComplete = async (videoBlob) => {
    setSubmitting(true);
    try {
      const response = await interviewAPI.submitResponse(interviewId, videoBlob);
      setTranscription(response.transcription);
      
      if (response.completed) {
        // Interview is complete
        setInterviewComplete(true);
        setCurrentQuestion(null);
        
        // Automatically complete and evaluate
        setTimeout(async () => {
          try {
            await interviewAPI.completeInterview(interviewId);
            navigate(`/evaluation/${interviewId}`);
          } catch (error) {
            console.error('Error completing interview:', error);
          }
        }, 2000);
      } else {
        // Move to next question after showing transcription
        setTimeout(() => {
          setTranscription('');
          loadCurrentQuestion();
        }, 3000);
      }
    } catch (error) {
      console.error('Error submitting response:', error);
      setError('Failed to submit your response. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading interview...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="bg-red-50 border border-red-200 rounded-lg p-8 max-w-md mx-auto">
          <div className="text-red-600 mb-4">
            <svg className="mx-auto h-12 w-12" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-2.5L13.732 4c-.77-.833-1.966-.833-2.736 0L4.078 16.5c-.77.833.192 2.5 1.732 2.5z" />
            </svg>
          </div>
          <h3 className="text-lg font-medium text-red-800 mb-2">Error</h3>
          <p className="text-red-600">{error}</p>
          <button
            onClick={() => window.location.reload()}
            className="mt-4 bg-red-600 text-white px-4 py-2 rounded-lg hover:bg-red-700 transition-colors"
          >
            Try Again
          </button>
        </div>
      </div>
    );
  }

  if (!interview) {
    return null;
  }

  // Candidate info form
  if (!candidateInfoSet) {
    return (
      <div className="min-h-screen bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
        <div className="max-w-md mx-auto bg-white rounded-lg shadow-md">
          <div className="px-6 py-8">
            <div className="text-center mb-8">
              <h1 className="text-2xl font-bold text-gray-900">
                {interview.role_title} Interview
              </h1>
              <p className="text-gray-600 mt-2">
                Please provide your information to begin
              </p>
            </div>

            <form onSubmit={handleCandidateInfoSubmit} className="space-y-6">
              <div>
                <label htmlFor="name" className="block text-sm font-medium text-gray-700 mb-2">
                  Full Name *
                </label>
                <input
                  id="name"
                  type="text"
                  required
                  value={candidateInfo.name}
                  onChange={(e) => setCandidateInfo({ ...candidateInfo, name: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                  placeholder="Enter your full name"
                />
              </div>

              <div>
                <label htmlFor="mobile" className="block text-sm font-medium text-gray-700 mb-2">
                  Mobile Number *
                </label>
                <input
                  id="mobile"
                  type="tel"
                  required
                  value={candidateInfo.mobile}
                  onChange={(e) => setCandidateInfo({ ...candidateInfo, mobile: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                  placeholder="Enter your mobile number"
                />
              </div>

              <div>
                <label htmlFor="email" className="block text-sm font-medium text-gray-700 mb-2">
                  Email Address *
                </label>
                <input
                  id="email"
                  type="email"
                  required
                  value={candidateInfo.email}
                  onChange={(e) => setCandidateInfo({ ...candidateInfo, email: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                  placeholder="Enter your email address"
                />
              </div>

              <button
                type="submit"
                className="w-full bg-primary-600 text-white py-2 px-4 rounded-lg hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-primary-500 focus:ring-offset-2 transition-colors"
              >
                Continue to Interview
              </button>
            </form>
          </div>
        </div>
      </div>
    );
  }

  // AI Introduction
  if (showIntroduction) {
    return (
      <div className="min-h-screen bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
        <div className="max-w-2xl mx-auto">
          <div className="bg-white rounded-lg shadow-md p-8">
            <div className="text-center mb-8">
              <div className="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
                <svg className="w-8 h-8 text-primary-600" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M18 10c0 3.866-3.582 7-8 7a8.841 8.841 0 01-4.083-.98L2 17l1.338-3.123C2.493 12.767 2 11.434 2 10c0-3.866 3.582-7 8-7s8 3.134 8 7zM7 9H5v2h2V9zm8 0h-2v2h2V9zM9 9h2v2H9V9z" clipRule="evenodd" />
                </svg>
              </div>
              <h1 className="text-2xl font-bold text-gray-900 mb-2">
                Welcome, {candidateInfo.name}!
              </h1>
              <p className="text-gray-600">AI Interview Assistant</p>
            </div>

            <div className="bg-blue-50 border border-blue-200 rounded-lg p-6 mb-8">
              <div className="whitespace-pre-line text-gray-800 leading-relaxed">
                {interview.introduction}
              </div>
            </div>

            <div className="text-center">
              <button
                onClick={handleStartInterview}
                className="bg-primary-600 text-white px-8 py-3 rounded-lg hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-primary-500 focus:ring-offset-2 transition-colors font-medium text-lg"
              >
                Start Interview
              </button>
            </div>
          </div>
        </div>
      </div>
    );
  }

  // Interview Complete
  if (interviewComplete) {
    return (
      <div className="min-h-screen bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
        <div className="max-w-2xl mx-auto">
          <div className="bg-white rounded-lg shadow-md p-8 text-center">
            <div className="w-16 h-16 bg-green-100 rounded-full flex items-center justify-center mx-auto mb-4">
              <svg className="w-8 h-8 text-green-600" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
              </svg>
            </div>
            
            <h1 className="text-2xl font-bold text-gray-900 mb-4">
              Interview Complete!
            </h1>
            
            <p className="text-gray-600 mb-6">
              Thank you for completing the interview. Your responses have been recorded and will be reviewed by our team. 
              We're now generating your evaluation report...
            </p>

            <div className="flex items-center justify-center space-x-3 mb-6">
              <div className="animate-spin rounded-full h-6 w-6 border-b-2 border-primary-600"></div>
              <span className="text-primary-600 font-medium">Processing responses...</span>
            </div>

            <p className="text-sm text-gray-500">
              You will be redirected to your evaluation results shortly.
            </p>
          </div>
        </div>
      </div>
    );
  }

  // Interview Question
  return (
    <div className="min-h-screen bg-gray-50 py-8 px-4 sm:px-6 lg:px-8">
      <div className="max-w-4xl mx-auto">
        {/* Header */}
        <div className="bg-white rounded-lg shadow-md p-6 mb-6">
          <div className="flex justify-between items-center">
            <div>
              <h1 className="text-xl font-bold text-gray-900">
                {interview.role_title} Interview
              </h1>
              <p className="text-gray-600">Candidate: {candidateInfo.name}</p>
            </div>
            <div className="text-right">
              <div className="text-sm text-gray-500">Progress</div>
              <div className="text-lg font-semibold text-primary-600">
                {currentQuestion ? `${currentQuestion.question_number} of ${currentQuestion.total_questions}` : ''}
              </div>
            </div>
          </div>
          
          {currentQuestion && (
            <div className="mt-4">
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div 
                  className="bg-primary-600 h-2 rounded-full transition-all duration-300"
                  style={{ 
                    width: `${(currentQuestion.question_number / currentQuestion.total_questions) * 100}%` 
                  }}
                ></div>
              </div>
            </div>
          )}
        </div>

        {/* Current Question */}
        {currentQuestionData && (
          <div className="bg-white rounded-lg shadow-md p-6 mb-6">
            <div className="mb-6">
              <div className="flex items-start space-x-3">
                <div className="flex-shrink-0 w-8 h-8 bg-primary-600 text-white rounded-full flex items-center justify-center font-semibold">
                  {currentQuestion.question_number}
                </div>
                <div className="flex-1">
                  <div className="flex items-center space-x-2 mb-2">
                    <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800">
                      {currentQuestionData.type}
                    </span>
                    <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                      {currentQuestionData.focus_area?.replace('_', ' ')}
                    </span>
                  </div>
                  <h2 className="text-lg font-medium text-gray-900 mb-3">
                    {currentQuestionData.question}
                  </h2>
                </div>
              </div>
            </div>

            {/* Show transcription if available */}
            {transcription && (
              <div className="mb-6 bg-green-50 border border-green-200 rounded-lg p-4">
                <h4 className="text-sm font-medium text-green-800 mb-2">Response Transcription:</h4>
                <p className="text-green-700 italic">"{transcription}"</p>
                <p className="text-green-600 text-sm mt-2">Moving to next question...</p>
              </div>
            )}

            {/* Video Recorder */}
            <VideoRecorder
              onRecordingComplete={handleRecordingComplete}
              disabled={submitting}
            />

            {submitting && (
              <div className="mt-4 text-center">
                <div className="inline-flex items-center space-x-2 text-primary-600">
                  <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-primary-600"></div>
                  <span>Processing your response...</span>
                </div>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
};

export default InterviewPage;
