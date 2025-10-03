# YouTube Audio Parser

A FastAPI application that downloads YouTube videos and transcribes their audio using OpenAI's Whisper API.

## Features

- Download audio from YouTube videos
- Transcribe audio using OpenAI Whisper
- RESTful API with FastAPI
- CORS enabled for frontend integration

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment variables:**
   - Copy `env.example` to `.env`
   - Add your OpenAI API key to the `.env` file:
     ```
     OPENAI_API_KEY=your_openai_api_key_here
     ```

3. **Run the application:**
   ```bash
   uvicorn main:app --reload
   ```

## API Usage

### POST /transcribe

Transcribe a YouTube video's audio.

**Request Body:**
```json
{
  "url": "https://www.youtube.com/watch?v=VIDEO_ID"
}
```

**Response:**
```json
{
  "title": "Video Title",
  "transcript": "Transcribed text content..."
}
```

## Example

```bash
curl -X POST "http://localhost:8000/transcribe" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'
```

## Requirements

- Python 3.8+
- OpenAI API key
- Internet connection for downloading YouTube videos
