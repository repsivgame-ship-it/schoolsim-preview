FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg libgomp1 && rm -rf /var/lib/apt/lists/*
WORKDIR /app
RUN pip install --no-cache-dir torch torchaudio --index-url https://download.pytorch.org/whl/cpu
RUN pip install --no-cache-dir pocket-tts==4.0.1 scipy fastapi uvicorn httpx faster-whisper
COPY server.py routes.json ./
EXPOSE 7860
CMD ["uvicorn","server:app","--host","0.0.0.0","--port","7860","--no-access-log"]
