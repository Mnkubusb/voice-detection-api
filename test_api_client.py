import base64
import requests
import io
from pydub import AudioSegment

def generate_sample_audio():
    # Create a 1 second silent audio segment
    silent_audio = AudioSegment.silent(duration=1000)
    buf = io.BytesIO()
    silent_audio.export(buf, format="mp3")
    return base64.b64encode(buf.getvalue()).decode('utf-8')

def test_voice_detection():
    url = "http://127.0.0.1:8000/api/voice-detection"
    headers = {
        "x-api-key": "sk_test_123456789",
        "Content-Type": "application/json"
    }
    
    payload = {
        "language": "Tamil",
        "audioFormat": "mp3",
        "audioBase64": generate_sample_audio()
    }
    
    print("Sending request to API...")
    try:
        response = requests.post(url, json=payload, headers=headers)
        if response.status_code == 200:
            print("Success!")
            print(response.json())
        else:
            print(f"Error: {response.status_code}")
            print(response.json())
    except Exception as e:
        print(f"Failed to connect to API: {e}")

if __name__ == "__main__":
    test_voice_detection()
