import os
import tempfile
import shutil
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pytubefix import YouTube
from pytubefix.cli import on_progress
from openai import OpenAI
from dotenv import load_dotenv

# Load .env (make sure OPENAI_API_KEY is set there)
load_dotenv()

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# Initialize OpenAI client only if API key is provided
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key) if api_key else None

class VideoRequest(BaseModel):
    url: str

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.post("/transcribe")
async def transcribe_video(request: VideoRequest):
    try:
        url = request.url
        yt = YouTube(url, on_progress_callback=on_progress)

        # create a temp directory
        with tempfile.TemporaryDirectory() as tmpdir:
            # download audio only
            ys = yt.streams.filter(only_audio=True).first()
            out_file = ys.download(output_path=tmpdir)

            # rename to .mp3
            base, _ = os.path.splitext(out_file)
            audio_path = base + ".mp3"
            os.rename(out_file, audio_path)

            # send to OpenAI Whisper
            if not client:
                raise HTTPException(status_code=500, detail="OpenAI API key not configured")
            
            with open(audio_path, "rb") as f:
                transcript = client.audio.transcriptions.create(
                    model="whisper-1",
                    file=f
                )

            # return result
            return {
                "title": yt.title,
                "transcript": transcript.text
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
