import React, { useState } from 'react';
import VideoRecorder from '../components/VideoRecorder';

const VideoTestPage = () => {
  const [recordedVideos, setRecordedVideos] = useState([]);
  const [testStatus, setTestStatus] = useState('');

  const handleRecordingComplete = (videoBlob) => {
    console.log('Recording completed:', {
      size: videoBlob.size,
      type: videoBlob.type
    });
    
    const videoUrl = URL.createObjectURL(videoBlob);
    const newVideo = {
      id: Date.now(),
      blob: videoBlob,
      url: videoUrl,
      size: Math.round(videoBlob.size / 1024), // Size in KB
      type: videoBlob.type,
      timestamp: new Date().toLocaleTimeString()
    };
    
    setRecordedVideos(prev => [...prev, newVideo]);
    setTestStatus(`✅ Recording saved! Size: ${newVideo.size}KB, Type: ${newVideo.type}`);
    
    // Clear status after 3 seconds
    setTimeout(() => setTestStatus(''), 3000);
  };

  const downloadVideo = (video) => {
    const a = document.createElement('a');
    a.href = video.url;
    a.download = `test-recording-${video.id}.webm`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
  };

  const deleteVideo = (videoId) => {
    setRecordedVideos(prev => {
      const video = prev.find(v => v.id === videoId);
      if (video) {
        URL.revokeObjectURL(video.url); // Clean up memory
      }
      return prev.filter(v => v.id !== videoId);
    });
  };

  // Browser compatibility check
  const checkBrowserSupport = () => {
    const support = {
      getUserMedia: !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia),
      MediaRecorder: !!(window.MediaRecorder),
      webmVP9: MediaRecorder.isTypeSupported('video/webm;codecs=vp9'),
      webmVP8: MediaRecorder.isTypeSupported('video/webm;codecs=vp8'),
      webm: MediaRecorder.isTypeSupported('video/webm'),
      mp4: MediaRecorder.isTypeSupported('video/mp4')
    };
    return support;
  };

  const support = checkBrowserSupport();

  return (
    <div className="min-h-screen bg-gray-50 py-8 px-4">
      <div className="max-w-4xl mx-auto">
        {/* Header */}
        <div className="bg-white rounded-lg shadow-md p-6 mb-6">
          <h1 className="text-2xl font-bold text-gray-900 mb-2">
            Video Recording Test Page
          </h1>
          <p className="text-gray-600">
            Test the video recording functionality and browser compatibility
          </p>
          
          {testStatus && (
            <div className="mt-4 p-3 bg-green-50 border border-green-200 rounded-lg">
              <p className="text-green-800">{testStatus}</p>
            </div>
          )}
        </div>

        {/* Browser Support Check */}
        <div className="bg-white rounded-lg shadow-md p-6 mb-6">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Browser Support</h2>
          <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
            {Object.entries(support).map(([feature, supported]) => (
              <div key={feature} className="flex items-center space-x-2">
                <div className={`w-3 h-3 rounded-full ${supported ? 'bg-green-500' : 'bg-red-500'}`}></div>
                <span className="text-sm text-gray-700">{feature.replace(/([A-Z])/g, ' $1')}</span>
              </div>
            ))}
          </div>
          
          {!support.getUserMedia && (
            <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg">
              <p className="text-red-800">
                ❌ Your browser doesn't support camera/microphone access. Please use a modern browser.
              </p>
            </div>
          )}
          
          {!support.MediaRecorder && (
            <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg">
              <p className="text-red-800">
                ❌ Your browser doesn't support video recording. Please use Chrome, Firefox, or Safari.
              </p>
            </div>
          )}
        </div>

        {/* Video Recorder */}
        <div className="bg-white rounded-lg shadow-md p-6 mb-6">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Record a Test Video</h2>
          <VideoRecorder onRecordingComplete={handleRecordingComplete} />
        </div>

        {/* Recorded Videos */}
        {recordedVideos.length > 0 && (
          <div className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-lg font-semibold text-gray-900 mb-4">
              Recorded Videos ({recordedVideos.length})
            </h2>
            <div className="space-y-4">
              {recordedVideos.map((video) => (
                <div key={video.id} className="border border-gray-200 rounded-lg p-4">
                  <div className="flex flex-col md:flex-row md:items-center md:justify-between space-y-4 md:space-y-0">
                    <div className="flex-1">
                      <video
                        src={video.url}
                        controls
                        className="w-full max-w-sm bg-gray-900 rounded"
                        style={{ maxHeight: '200px' }}
                      >
                        Your browser doesn't support video playback.
                      </video>
                    </div>
                    
                    <div className="md:ml-6 space-y-2">
                      <div className="text-sm text-gray-600">
                        <p><strong>Time:</strong> {video.timestamp}</p>
                        <p><strong>Size:</strong> {video.size} KB</p>
                        <p><strong>Type:</strong> {video.type}</p>
                      </div>
                      
                      <div className="flex space-x-2">
                        <button
                          onClick={() => downloadVideo(video)}
                          className="px-3 py-1 text-sm bg-blue-600 text-white rounded hover:bg-blue-700 transition-colors"
                        >
                          Download
                        </button>
                        <button
                          onClick={() => deleteVideo(video.id)}
                          className="px-3 py-1 text-sm bg-red-600 text-white rounded hover:bg-red-700 transition-colors"
                        >
                          Delete
                        </button>
                      </div>
                    </div>
                  </div>
                </div>
              ))}
            </div>
            
            {recordedVideos.length > 0 && (
              <div className="mt-4 p-4 bg-blue-50 border border-blue-200 rounded-lg">
                <p className="text-blue-800 text-sm">
                  💡 If videos play correctly here but not in the interview, there may be a specific compatibility issue. 
                  Check the console for error messages.
                </p>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
};

export default VideoTestPage;
