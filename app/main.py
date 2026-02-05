import base64
import io
import os
import uuid
from typing import Optional
from fastapi import FastAPI, Header, HTTPException, Depends, status
from pydantic import BaseModel, Field
from .detector import VoiceDetector

# Initialize FastAPI app
app = FastAPI(title="AI Voice Detection API", version="1.0.0")

# Initialize the detector
detector = VoiceDetector()

# Configuration
API_KEY = os.getenv("VOICE_DETECTION_API_KEY", "sk_test_123456789")

class DetectionRequest(BaseModel):
    language: str = Field(..., description="Tamil / English / Hindi / Malayalam / Telugu")
    audioFormat: str = Field("mp3", description="Always mp3")
    audioBase64: str = Field(..., description="Base64-encoded MP3 audio")

class DetectionResponse(BaseModel):
    status: str
    language: str
    classification: str
    confidenceScore: float
    explanation: str

class ErrorResponse(BaseModel):
    status: str = "error"
    message: str

async def verify_api_key(x_api_key: Optional[str] = Header(None)):
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key or malformed request"
        )
    return x_api_key

@app.post("/api/voice-detection", 
          response_model=DetectionResponse, 
          responses={401: {"model": ErrorResponse}})
async def detect_voice(
    request: DetectionRequest, 
    api_key: str = Depends(verify_api_key)
):
    try:
        # 1. Basic Validation
        supported_languages = ["Tamil", "English", "Hindi", "Malayalam", "Telugu"]
        if request.language not in supported_languages:
            raise HTTPException(status_code=400, detail=f"Language '{request.language}' is not supported.")

        if request.audioFormat.lower() != "mp3":
            raise HTTPException(status_code=400, detail="Only MP3 format is supported.")

        # 2. Decode Base64
        try:
            audio_data = base64.b64decode(request.audioBase64)
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid Base64 string.")

        # 3. Process and Classify
        result = await detector.classify(audio_data, request.language)

        return DetectionResponse(
            status="success",
            language=request.language,
            classification=result["classification"],
            confidenceScore=result["confidenceScore"],
            explanation=result["explanation"]
        )

    except HTTPException as he:
        # Re-raise HTTP exceptions to be handled by FastAPI
        raise he
    except Exception as e:
        # Generic error handler
        return DetectionResponse(
            status="error",
            message=str(e)
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
