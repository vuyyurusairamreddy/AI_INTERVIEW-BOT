import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Interview API functions
export const interviewAPI = {
  // Get sample roles for testing
  getSampleRoles: async () => {
    const response = await api.get('/api/sample-roles');
    return response.data;
  },

  // Create new interview session
  createInterview: async (roleTitle, roleDescription) => {
    const response = await api.post('/api/interviews', {
      role_title: roleTitle,
      role_description: roleDescription,
    });
    return response.data;
  },

  // Get interview details
  getInterview: async (interviewId) => {
    const response = await api.get(`/api/interviews/${interviewId}`);
    return response.data;
  },

  // Set candidate information
  setCandidateInfo: async (interviewId, name, email, mobile) => {
    const response = await api.post(`/api/interviews/${interviewId}/candidate`, {
      name,
      email,
      mobile,
    });
    return response.data;
  },

  // Get current question
  getCurrentQuestion: async (interviewId) => {
    const response = await api.get(`/api/interviews/${interviewId}/current-question`);
    return response.data;
  },

  // Submit video response
  submitResponse: async (interviewId, videoBlob) => {
    const formData = new FormData();
    formData.append('video', videoBlob, 'response.webm');

    const response = await api.post(
      `/api/interviews/${interviewId}/responses`,
      formData,
      {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      }
    );
    return response.data;
  },

  // Complete interview
  completeInterview: async (interviewId) => {
    const response = await api.post(`/api/interviews/${interviewId}/complete`);
    return response.data;
  },

  // Get list of interviews
  getInterviews: async () => {
    const response = await api.get('/api/interviews');
    return response.data;
  },
};

// Evaluation API functions
export const evaluationAPI = {
  // Get all evaluations
  getEvaluations: async () => {
    const response = await api.get('/api/evaluations');
    return response.data;
  },

  // Get detailed evaluation
  getDetailedEvaluation: async (interviewId) => {
    const response = await api.get(`/api/evaluations/${interviewId}`);
    return response.data;
  },

  // Regenerate evaluation
  regenerateEvaluation: async (interviewId) => {
    const response = await api.post(`/api/evaluations/${interviewId}/regenerate`);
    return response.data;
  },

  // Get evaluation statistics
  getStats: async () => {
    const response = await api.get('/api/evaluations/stats');
    return response.data;
  },

  // Export evaluation report
  exportEvaluation: async (interviewId) => {
    const response = await api.get(`/api/evaluations/export/${interviewId}`);
    return response.data;
  },
};

// Health check
export const healthCheck = async () => {
  const response = await api.get('/api/health');
  return response.data;
};

export default api;
