# AI Voice Detection API

This is a production-ready REST API for detecting whether a voice recording is AI-generated or human, supporting Tamil, English, Hindi, Malayalam, and Telugu.

## Features
- **High Performance:** Built with FastAPI for asynchronous request handling.
- **Robust Audio Processing:** Uses Librosa and Pydub for precise feature extraction.
- **Secure:** Protected by API Key authentication.
- **Production Ready:** Includes Dockerfile for easy deployment.

## Tech Stack
- **Framework:** FastAPI
- **Audio Logic:** Librosa, Pydub, PyTorch
- **Containerization:** Docker

## Setup & Running

### 1. Manual Installation
```bash
cd voice-detection-api
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
pip install -r requirements.txt
# Ensure ffmpeg is installed on your system
```

### 2. Run the API
```bash
uvicorn app.main:app --reload
```

### 3. Run with Docker
```bash
docker build -t voice-detection-api .
docker run -p 8000:8000 voice-detection-api
```

## API Usage

### Endpoint
`POST /api/voice-detection`

### Headers
`x-api-key: sk_test_123456789`

### Request Body
```json
{
  "language": "Tamil",
  "audioFormat": "mp3",
  "audioBase64": "..."
}
```

### Response
```json
{
  "status": "success",
  "language": "Tamil",
  "classification": "AI_GENERATED",
  "confidenceScore": 0.91,
  "explanation": "Unnatural pitch consistency and robotic speech patterns detected"
}
```

## Testing
A test script `test_api_client.py` is provided to verify the endpoint.
