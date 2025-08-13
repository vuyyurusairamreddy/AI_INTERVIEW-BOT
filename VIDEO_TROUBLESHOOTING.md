# Video Recording Troubleshooting Guide

## Issues Fixed

### 1. Video Recording Problems
- **Black screen during recording** - Fixed MIME type compatibility issues
- **Timer not moving** - Improved state management and timer handling
- **Playback errors** - Added proper video element error handling and fallback MIME types
- **Memory leaks** - Added proper URL cleanup with `revokeObjectURL`

### 2. Mobile Number Integration
- **Missing mobile number field** - Added to candidate info collection
- **Backend storage** - Updated Interview model and API to store mobile numbers
- **Frontend display** - Updated evaluation page to show mobile numbers

### 3. Browser Compatibility
The video recorder now supports multiple MIME types in order of preference:
1. `video/webm;codecs=vp9` (best quality)
2. `video/webm;codecs=vp8` (good compatibility)
3. `video/webm` (basic webm)
4. `video/mp4` (fallback for some browsers)

## Testing Instructions

### 1. Test Video Recording
1. Visit: http://localhost:3000/video-test
2. Check browser support indicators (should show green dots)
3. Grant camera/microphone permissions
4. Record a test video
5. Verify playback works

### 2. Test Full Interview Flow
1. Go to: http://localhost:3000
2. Create a new interview (sample or custom)
3. Fill in candidate info including mobile number
4. Complete the interview recording process
5. Check that evaluation shows mobile number

## Common Issues & Solutions

### Video Shows Black Screen
- **Cause**: Browser doesn't support the selected MIME type
- **Solution**: The component now auto-detects supported formats
- **Check**: Browser console for MIME type selection logs

### Timer Not Moving
- **Cause**: State update issues or component unmounting
- **Solution**: Improved timer management with proper cleanup
- **Check**: Component should log recording duration updates

### Playback Fails
- **Cause**: Incompatible video format for playback
- **Solution**: Added error handling and fallback mechanisms
- **Check**: Console errors when clicking play button

### "Failed to Load Evaluation Result"
- **Cause**: Backend evaluation API not responding or interview not completed
- **Solution**: Ensure interview is properly completed and backend is running
- **Check**: Network tab in developer tools for API call failures

## Browser Support

### Recommended Browsers
- ✅ Chrome 60+ (full support)
- ✅ Firefox 70+ (full support)
- ✅ Safari 14+ (full support)
- ⚠️ Edge 80+ (basic support)

### Known Limitations
- Older browsers may not support advanced codecs
- Mobile browsers may have different permission models
- Some corporate networks may block media streams

## Debugging Steps

1. **Check Browser Console**: Look for JavaScript errors
2. **Test Video Page**: Use `/video-test` route for isolated testing
3. **Verify Permissions**: Ensure camera/microphone access is granted
4. **Check Network**: Verify backend API is responding
5. **Test Different Browsers**: Try Chrome/Firefox if issues persist

## Production Considerations

- Add user-friendly error messages for unsupported browsers
- Implement automatic quality detection based on network speed
- Consider adding video compression for large files
- Add progress indicators for long recordings
- Implement retry mechanisms for failed uploads
