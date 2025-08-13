import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import HomePage from './pages/HomePage';
import InterviewPage from './pages/InterviewPage';
import EvaluationPage from './pages/EvaluationPage';
import RecruiterDashboard from './pages/RecruiterDashboard';
import VideoTestPage from './pages/VideoTestPage';
import './App.css';

function App() {
  return (
    <Router>
      <div className="App">
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/interview/:interviewId" element={<InterviewPage />} />
          <Route path="/evaluation/:interviewId" element={<EvaluationPage />} />
          <Route path="/recruiter" element={<RecruiterDashboard />} />
          <Route path="/video-test" element={<VideoTestPage />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
