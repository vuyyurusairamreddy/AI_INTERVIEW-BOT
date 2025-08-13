import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { interviewAPI, healthCheck } from '../services/api';

const HomePage = () => {
  const navigate = useNavigate();
  const [sampleRoles, setSampleRoles] = useState({});
  const [customRole, setCustomRole] = useState({ title: '', description: '' });
  const [selectedRole, setSelectedRole] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [systemStatus, setSystemStatus] = useState(null);
  const [showCustomForm, setShowCustomForm] = useState(false);

  useEffect(() => {
    loadSampleRoles();
    checkSystemHealth();
  }, []);

  const checkSystemHealth = async () => {
    try {
      const status = await healthCheck();
      setSystemStatus(status);
    } catch (error) {
      console.error('System health check failed:', error);
      setSystemStatus({ status: 'unhealthy', openai_configured: false });
    }
  };

  const loadSampleRoles = async () => {
    try {
      const roles = await interviewAPI.getSampleRoles();
      setSampleRoles(roles);
    } catch (error) {
      console.error('Error loading sample roles:', error);
      setError('Failed to load sample roles.');
    }
  };

  const handleCreateInterview = async () => {
    if (!selectedRole && !showCustomForm) {
      setError('Please select a role or create a custom one.');
      return;
    }

    if (showCustomForm && (!customRole.title.trim() || !customRole.description.trim())) {
      setError('Please fill in both role title and description for custom role.');
      return;
    }

    setLoading(true);
    setError('');

    try {
      let roleTitle, roleDescription;
      
      if (showCustomForm) {
        roleTitle = customRole.title.trim();
        roleDescription = customRole.description.trim();
      } else {
        const role = sampleRoles[selectedRole];
        roleTitle = role.title;
        roleDescription = role.description;
      }

      const response = await interviewAPI.createInterview(roleTitle, roleDescription);
      
      // Redirect to interview page
      navigate(`/interview/${response.interview_id}`);
    } catch (error) {
      console.error('Error creating interview:', error);
      setError('Failed to create interview. Please check your connection and try again.');
    } finally {
      setLoading(false);
    }
  };

  const handleRoleSelect = (roleKey) => {
    setSelectedRole(roleKey);
    setShowCustomForm(false);
    setError('');
  };

  const handleCustomRoleToggle = () => {
    setShowCustomForm(!showCustomForm);
    setSelectedRole('');
    setError('');
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-6">
            <div className="flex items-center">
              <div className="w-8 h-8 bg-primary-600 rounded-lg flex items-center justify-center mr-3">
                <svg className="w-5 h-5 text-white" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M18 10c0 3.866-3.582 7-8 7a8.841 8.841 0 01-4.083-.98L2 17l1.338-3.123C2.493 12.767 2 11.434 2 10c0-3.866 3.582-7 8-7s8 3.134 8 7zM7 9H5v2h2V9zm8 0h-2v2h2V9zM9 9h2v2H9V9z" clipRule="evenodd" />
                </svg>
              </div>
              <h1 className="text-2xl font-bold text-gray-900">AI Interview Bot</h1>
            </div>
            
            <div className="flex items-center space-x-4">
              <button
                onClick={() => navigate('/recruiter')}
                className="text-gray-600 hover:text-gray-900 font-medium"
              >
                Recruiter Dashboard
              </button>
              
              {systemStatus && (
                <div className={`flex items-center space-x-2 px-3 py-1 rounded-full text-sm ${
                  systemStatus.status === 'healthy' 
                    ? 'bg-green-100 text-green-800' 
                    : 'bg-red-100 text-red-800'
                }`}>
                  <div className={`w-2 h-2 rounded-full ${
                    systemStatus.status === 'healthy' ? 'bg-green-400' : 'bg-red-400'
                  }`}></div>
                  <span>{systemStatus.status === 'healthy' ? 'Online' : 'Offline'}</span>
                </div>
              )}
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-4xl mx-auto py-12 px-4 sm:px-6 lg:px-8">
        {/* Hero Section */}
        <div className="text-center mb-12">
          <h2 className="text-4xl font-bold text-gray-900 mb-4">
            AI-Powered Video Interviews
          </h2>
          <p className="text-xl text-gray-600 mb-8 max-w-3xl mx-auto">
            Streamline your hiring process with personalized, AI-generated interview questions, 
            automatic transcription, and intelligent candidate evaluation.
          </p>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 max-w-3xl mx-auto">
            <div className="bg-white p-6 rounded-lg shadow-md">
              <div className="w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center mx-auto mb-4">
                <svg className="w-6 h-6 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8.228 9c.549-1.165 2.03-2 3.772-2 2.21 0 4 1.343 4 3 0 1.4-1.278 2.575-3.006 2.907-.542.104-.994.54-.994 1.093m0 3h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              </div>
              <h3 className="font-semibold text-gray-900 mb-2">AI-Generated Questions</h3>
              <p className="text-gray-600 text-sm">Dynamic, role-specific questions tailored to your job requirements</p>
            </div>
            
            <div className="bg-white p-6 rounded-lg shadow-md">
              <div className="w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center mx-auto mb-4">
                <svg className="w-6 h-6 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z" />
                </svg>
              </div>
              <h3 className="font-semibold text-gray-900 mb-2">Video Recording</h3>
              <p className="text-gray-600 text-sm">Browser-based recording with automatic transcription</p>
            </div>
            
            <div className="bg-white p-6 rounded-lg shadow-md">
              <div className="w-12 h-12 bg-purple-100 rounded-lg flex items-center justify-center mx-auto mb-4">
                <svg className="w-6 h-6 text-purple-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                </svg>
              </div>
              <h3 className="font-semibold text-gray-900 mb-2">AI Evaluation</h3>
              <p className="text-gray-600 text-sm">Comprehensive skill assessment and candidate scoring</p>
            </div>
          </div>
        </div>

        {/* System Status Warning */}
        {systemStatus && !systemStatus.openai_configured && (
          <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4 mb-8">
            <div className="flex items-start">
              <svg className="w-5 h-5 text-yellow-600 mt-0.5 mr-3 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clipRule="evenodd" />
              </svg>
              <div className="text-sm text-yellow-800">
                <p className="font-medium mb-1">OpenAI API Key Not Configured</p>
                <p>Please configure your OpenAI API key in the backend to use AI features.</p>
              </div>
            </div>
          </div>
        )}

        {/* Interview Creation */}
        <div className="bg-white rounded-lg shadow-md p-8">
          <h3 className="text-2xl font-bold text-gray-900 mb-6 text-center">
            Create New Interview
          </h3>

          {error && (
            <div className="bg-red-50 border border-red-200 rounded-lg p-4 mb-6">
              <div className="flex items-center">
                <svg className="w-5 h-5 text-red-600 mr-2" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clipRule="evenodd" />
                </svg>
                <span className="text-red-800">{error}</span>
              </div>
            </div>
          )}

          {/* Role Selection Tabs */}
          <div className="mb-8">
            <div className="border-b border-gray-200">
              <nav className="-mb-px flex space-x-8">
                <button
                  onClick={() => handleCustomRoleToggle()}
                  className={`py-2 px-1 border-b-2 font-medium text-sm ${
                    !showCustomForm
                      ? 'border-primary-500 text-primary-600'
                      : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                  }`}
                >
                  Sample Roles
                </button>
                <button
                  onClick={() => handleCustomRoleToggle()}
                  className={`py-2 px-1 border-b-2 font-medium text-sm ${
                    showCustomForm
                      ? 'border-primary-500 text-primary-600'
                      : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                  }`}
                >
                  Custom Role
                </button>
              </nav>
            </div>
          </div>

          {/* Sample Roles */}
          {!showCustomForm && (
            <div className="mb-8">
              <h4 className="text-lg font-medium text-gray-900 mb-4">Choose a sample role:</h4>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {Object.entries(sampleRoles).map(([key, role]) => (
                  <div
                    key={key}
                    onClick={() => handleRoleSelect(key)}
                    className={`p-4 border-2 rounded-lg cursor-pointer transition-all ${
                      selectedRole === key
                        ? 'border-primary-500 bg-primary-50'
                        : 'border-gray-200 hover:border-gray-300'
                    }`}
                  >
                    <h5 className="font-semibold text-gray-900 mb-2">{role.title}</h5>
                    <p className="text-sm text-gray-600 line-clamp-3">{role.description}</p>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Custom Role Form */}
          {showCustomForm && (
            <div className="mb-8">
              <h4 className="text-lg font-medium text-gray-900 mb-4">Create custom role:</h4>
              <div className="space-y-4">
                <div>
                  <label htmlFor="roleTitle" className="block text-sm font-medium text-gray-700 mb-2">
                    Role Title *
                  </label>
                  <input
                    id="roleTitle"
                    type="text"
                    value={customRole.title}
                    onChange={(e) => setCustomRole({ ...customRole, title: e.target.value })}
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                    placeholder="e.g., Senior Software Engineer"
                  />
                </div>
                
                <div>
                  <label htmlFor="roleDescription" className="block text-sm font-medium text-gray-700 mb-2">
                    Role Description *
                  </label>
                  <textarea
                    id="roleDescription"
                    rows={6}
                    value={customRole.description}
                    onChange={(e) => setCustomRole({ ...customRole, description: e.target.value })}
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                    placeholder="Describe the role requirements, responsibilities, and desired skills..."
                  />
                </div>
              </div>
            </div>
          )}

          {/* Create Interview Button */}
          <div className="text-center">
            <button
              onClick={handleCreateInterview}
              disabled={loading || (!selectedRole && !showCustomForm)}
              className="bg-primary-600 text-white px-8 py-3 rounded-lg hover:bg-primary-700 disabled:bg-gray-400 disabled:cursor-not-allowed focus:outline-none focus:ring-2 focus:ring-primary-500 focus:ring-offset-2 transition-colors font-medium text-lg inline-flex items-center"
            >
              {loading ? (
                <>
                  <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white mr-2"></div>
                  Creating Interview...
                </>
              ) : (
                <>
                  <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
                  </svg>
                  Create Interview
                </>
              )}
            </button>
          </div>

          <p className="text-sm text-gray-500 text-center mt-4">
            The interview will be generated with AI-powered questions specific to your role.
          </p>
        </div>
      </main>
    </div>
  );
};

export default HomePage;
