import React, { useState, useRef, useEffect } from 'react';

const VideoRecorder = ({ onRecordingComplete, disabled = false }) => {
  const [isRecording, setIsRecording] = useState(false);
  const [recordingDuration, setRecordingDuration] = useState(0);
  const [mediaRecorder, setMediaRecorder] = useState(null);
  const [stream, setStream] = useState(null);
  const [recordedBlob, setRecordedBlob] = useState(null);
  const [hasPermission, setHasPermission] = useState(null);
  const [isPlaying, setIsPlaying] = useState(false);
  
  const videoRef = useRef(null);
  const playbackRef = useRef(null);
  const intervalRef = useRef(null);
  const chunksRef = useRef([]);

  useEffect(() => {
    checkPermissions();
    return () => {
      // Cleanup
      if (stream) {
        stream.getTracks().forEach(track => track.stop());
      }
      if (intervalRef.current) {
        clearInterval(intervalRef.current);
      }
    };
  }, [stream]);

  const checkPermissions = async () => {
    try {
      const permissionStatus = await navigator.permissions.query({ name: 'camera' });
      const micPermission = await navigator.permissions.query({ name: 'microphone' });
      
      if (permissionStatus.state === 'granted' && micPermission.state === 'granted') {
        setHasPermission(true);
      } else if (permissionStatus.state === 'denied' || micPermission.state === 'denied') {
        setHasPermission(false);
      } else {
        setHasPermission(null);
      }
    } catch (error) {
      console.warn('Permission API not supported, will prompt when needed');
      setHasPermission(null);
    }
  };

  const startRecording = async () => {
    try {
      chunksRef.current = [];
      
      const mediaStream = await navigator.mediaDevices.getUserMedia({
        video: { width: 640, height: 480 },
        audio: true
      });
      
      setStream(mediaStream);
      setHasPermission(true);
      
      if (videoRef.current) {
        videoRef.current.srcObject = mediaStream;
      }

      // Try different MIME types for browser compatibility
      let mimeType = 'video/webm';
      if (MediaRecorder.isTypeSupported('video/webm;codecs=vp9')) {
        mimeType = 'video/webm;codecs=vp9';
      } else if (MediaRecorder.isTypeSupported('video/webm;codecs=vp8')) {
        mimeType = 'video/webm;codecs=vp8';
      } else if (MediaRecorder.isTypeSupported('video/mp4')) {
        mimeType = 'video/mp4';
      }
      
      console.log('Using MIME type:', mimeType);
      const recorder = new MediaRecorder(mediaStream, { mimeType });

      recorder.ondataavailable = (event) => {
        if (event.data.size > 0) {
          chunksRef.current.push(event.data);
        }
      };

      recorder.onstop = () => {
        const blob = new Blob(chunksRef.current, { type: mimeType });
        setRecordedBlob(blob);
        
        // Create object URL for playback with cleanup
        if (playbackRef.current) {
          // Clean up previous URL to prevent memory leaks
          if (playbackRef.current.src) {
            URL.revokeObjectURL(playbackRef.current.src);
          }
          playbackRef.current.src = URL.createObjectURL(blob);
          playbackRef.current.load(); // Force reload with new source
        }
        
        // Stop all tracks
        mediaStream.getTracks().forEach(track => track.stop());
        setStream(null);
        
        if (onRecordingComplete) {
          onRecordingComplete(blob);
        }
      };

      setMediaRecorder(recorder);
      recorder.start();
      setIsRecording(true);
      setRecordingDuration(0);

      // Start duration timer
      intervalRef.current = setInterval(() => {
        setRecordingDuration(prev => prev + 1);
      }, 1000);

    } catch (error) {
      console.error('Error starting recording:', error);
      setHasPermission(false);
      alert('Could not access camera and microphone. Please ensure permissions are granted.');
    }
  };

  const stopRecording = () => {
    if (mediaRecorder && mediaRecorder.state === 'recording') {
      mediaRecorder.stop();
      setIsRecording(false);
      
      if (intervalRef.current) {
        clearInterval(intervalRef.current);
      }
    }
  };

  const retakeRecording = () => {
    setRecordedBlob(null);
    setRecordingDuration(0);
    if (playbackRef.current) {
      // Clean up the object URL to prevent memory leaks
      if (playbackRef.current.src) {
        URL.revokeObjectURL(playbackRef.current.src);
      }
      playbackRef.current.src = '';
      playbackRef.current.load();
    }
  };

  const playRecording = async () => {
    if (playbackRef.current && recordedBlob) {
      try {
        await playbackRef.current.play();
        setIsPlaying(true);
      } catch (error) {
        console.error('Error playing video:', error);
        alert('Unable to play the recorded video. This may be due to browser compatibility issues.');
      }
    }
  };

  const pausePlayback = () => {
    if (playbackRef.current) {
      playbackRef.current.pause();
      setIsPlaying(false);
    }
  };

  const formatTime = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
  };

  if (hasPermission === false) {
    return (
      <div className="bg-red-50 border border-red-200 rounded-lg p-6 text-center">
        <div className="text-red-600 mb-4">
          <svg className="mx-auto h-12 w-12" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-2.5L13.732 4c-.77-.833-1.966-.833-2.736 0L4.078 16.5c-.77.833.192 2.5 1.732 2.5z" />
          </svg>
        </div>
        <h3 className="text-lg font-medium text-red-800 mb-2">Camera and Microphone Access Required</h3>
        <p className="text-red-600 mb-4">
          This interview requires access to your camera and microphone to record your responses. 
          Please grant permissions and refresh the page.
        </p>
        <button
          onClick={checkPermissions}
          className="bg-red-600 text-white px-4 py-2 rounded-lg hover:bg-red-700 transition-colors"
        >
          Check Permissions Again
        </button>
      </div>
    );
  }

  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      {/* Live Preview */}
      {isRecording && (
        <div className="mb-6">
          <div className="relative">
            <video
              ref={videoRef}
              autoPlay
              muted
              playsInline
              className="w-full max-w-md mx-auto bg-gray-900 rounded-lg"
            />
            <div className="absolute top-4 left-4 bg-red-600 text-white px-3 py-1 rounded-full text-sm font-medium flex items-center">
              <div className="w-2 h-2 bg-white rounded-full mr-2 animate-pulse"></div>
              REC {formatTime(recordingDuration)}
            </div>
          </div>
        </div>
      )}

      {/* Playback Preview */}
      {recordedBlob && (
        <div className="mb-6">
          <div className="relative">
            <video
              ref={playbackRef}
              controls={false}
              playsInline
              muted={false}
              preload="metadata"
              className="w-full max-w-md mx-auto bg-gray-900 rounded-lg"
              onEnded={() => setIsPlaying(false)}
              onError={(e) => {
                console.error('Video playback error:', e);
                alert('Error playing video. The recording may not be compatible with your browser.');
              }}
            />
            <div className="absolute inset-0 flex items-center justify-center">
              <button
                onClick={isPlaying ? pausePlayback : playRecording}
                className="bg-primary-600 hover:bg-primary-700 text-white p-4 rounded-full shadow-lg transition-colors"
              >
                {isPlaying ? (
                  <svg className="w-8 h-8" fill="currentColor" viewBox="0 0 20 20">
                    <path fillRule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zM7 8a1 1 0 012 0v4a1 1 0 11-2 0V8zm5-1a1 1 0 00-1 1v4a1 1 0 102 0V8a1 1 0 00-1-1z" clipRule="evenodd" />
                  </svg>
                ) : (
                  <svg className="w-8 h-8" fill="currentColor" viewBox="0 0 20 20">
                    <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM9.555 7.168A1 1 0 008 8v4a1 1 0 001.555.832l3-2a1 1 0 000-1.664l-3-2z" clipRule="evenodd" />
                  </svg>
                )}
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Controls */}
      <div className="text-center space-y-4">
        {!isRecording && !recordedBlob && (
          <div>
            <button
              onClick={startRecording}
              disabled={disabled}
              className="bg-red-600 hover:bg-red-700 disabled:bg-gray-400 text-white px-8 py-3 rounded-lg font-medium text-lg transition-colors inline-flex items-center space-x-2"
            >
              <svg className="w-6 h-6" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M7 4a3 3 0 016 0v4a3 3 0 11-6 0V4zm4 10.93A7.001 7.001 0 0017 8a1 1 0 10-2 0A5 5 0 015 8a1 1 0 00-2 0 7.001 7.001 0 006 6.93V17H6a1 1 0 100 2h8a1 1 0 100-2h-3v-2.07z" clipRule="evenodd" />
              </svg>
              <span>Start Recording</span>
            </button>
            <p className="text-gray-600 mt-2">Click to start recording your response</p>
          </div>
        )}

        {isRecording && (
          <div>
            <button
              onClick={stopRecording}
              className="bg-gray-600 hover:bg-gray-700 text-white px-8 py-3 rounded-lg font-medium text-lg transition-colors inline-flex items-center space-x-2"
            >
              <svg className="w-6 h-6" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8 7a1 1 0 00-1 1v4a1 1 0 001 1h4a1 1 0 001-1V8a1 1 0 00-1-1H8z" clipRule="evenodd" />
              </svg>
              <span>Stop Recording</span>
            </button>
            <p className="text-gray-600 mt-2">Recording in progress: {formatTime(recordingDuration)}</p>
          </div>
        )}

        {recordedBlob && (
          <div className="space-x-4">
            <button
              onClick={retakeRecording}
              className="bg-gray-500 hover:bg-gray-600 text-white px-6 py-2 rounded-lg font-medium transition-colors"
            >
              Retake
            </button>
            <span className="text-gray-600">Recording duration: {formatTime(recordingDuration)}</span>
          </div>
        )}
      </div>

      {/* Instructions */}
      <div className="mt-6 bg-blue-50 border border-blue-200 rounded-lg p-4">
        <div className="flex items-start">
          <svg className="w-5 h-5 text-blue-600 mt-0.5 mr-3 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
            <path fillRule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clipRule="evenodd" />
          </svg>
          <div className="text-sm text-blue-800">
            <p className="font-medium mb-1">Recording Tips:</p>
            <ul className="list-disc list-inside space-y-1">
              <li>Ensure good lighting and a quiet environment</li>
              <li>Look directly at the camera when speaking</li>
              <li>Take your time to think before answering</li>
              <li>You can retake your recording if needed</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};

export default VideoRecorder;
