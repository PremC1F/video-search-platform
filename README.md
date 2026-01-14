# Video Search Platform

Semantic video search engine using vision transformers for scene understanding and natural language queries.

## Architecture

Videos are processed through scene detection and CLIP embeddings. Each scene is stored in Qdrant vector database. Search queries are embedded using CLIP text encoder and matched against scene embeddings for semantic similarity.

## Features

- Automatic scene detection in uploaded videos
- Semantic search using natural language queries
- Timestamped results with similarity scores
- Real-time video processing

## Tech Stack

Backend: FastAPI, CLIP, PyTorch, Qdrant, OpenCV, FFmpeg
Frontend: React, Vite, Axios

## Setup

Clone repository:
```bash
git clone https://github.com/yourusername/video-search-platform.git
cd video-search-platform
```

Run with Docker:
```bash
docker-compose up
```

Or run locally:

Backend:
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
uvicorn src.main:app --reload
```

Frontend:
```bash
cd frontend
npm install
npm run dev
```

## Usage

1. Upload a video through the web interface
2. Wait for processing to complete
3. Search using natural language: "person jumping", "car chase scene", etc.
4. View timestamped results ordered by similarity

## Performance

- Scene detection: 2-5 seconds per minute of video
- Search latency: 200-500ms
- Embedding dimension: 512
- Average scenes per video: 15-30

## Future Improvements

- Add video preview thumbnails
- Support batch video uploads
- Implement scene captioning with BLIP
- Add temporal context to embeddings
