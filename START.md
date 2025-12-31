# Quick Start Guide

## Issue: Backend Not Running

The backend server must be running for image processing and camera features to work.

## Starting the Application

### Step 1: Start Backend Server

Open a terminal and run:

```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### Step 2: Start Frontend Server

Open a **second terminal** and run:

```bash
cd frontend
npm run dev
```

You should see:
```
ready - started server on 0.0.0.0:3000, url: http://localhost:3000
```

### Step 3: Open in Browser

Navigate to: **http://localhost:3000**

## Troubleshooting

### Camera Not Opening

1. **Browser Permissions**: Make sure you've allowed camera access when prompted
2. **HTTPS Required**: Some browsers require HTTPS for camera access. If testing locally, use `http://localhost` (not `127.0.0.1`)
3. **Camera in Use**: Close other applications using the camera
4. **Browser Support**: Use a modern browser (Chrome, Firefox, Edge, Safari)

### Image Processing Failing

1. **Check Backend**: Make sure the backend is running on port 8000
   ```bash
   curl http://localhost:8000/health
   ```
   Should return: `{"status":"healthy"}`

2. **Check Console**: Open browser DevTools (F12) and check the Console tab for errors

3. **Image Requirements**:
   - Format: JPG or PNG
   - Minimum size: 256x256 pixels
   - Maximum size: 10MB

4. **CORS Issues**: Make sure backend CORS is configured for `http://localhost:3000`

### Common Errors

**"Connection refused"**: Backend is not running
**"Failed to fetch"**: Backend is not accessible or CORS issue
**"Camera API not supported"**: Browser doesn't support getUserMedia
**"Permission denied"**: Camera permissions not granted

## Testing the Backend

Test the API directly:

```bash
# Health check
curl http://localhost:8000/health

# Test with an image
curl -X POST http://localhost:8000/analyze \
  -F "file=@/path/to/your/image.jpg"
```

## Notes

- Both servers must be running simultaneously
- Backend runs on port 8000
- Frontend runs on port 3000
- Keep both terminal windows open while using the app


