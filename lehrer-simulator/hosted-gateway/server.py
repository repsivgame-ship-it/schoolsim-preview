"""SchoolSim optional hosted speech/AI gateway. Use only fictional game data."""
import os, io, json, time, threading, secrets, subprocess
from collections import defaultdict, deque
from pathlib import Path
import numpy as np
from fastapi import FastAPI, Request, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from scipy.io.wavfile import write
import httpx
import torch
from pocket_tts import TTSModel

ACCESS = os.environ.get("SCHOOLSIM_ACCESS_CODE", "")
if len(ACCESS) < 16:
    raise RuntimeError("Set SCHOOLSIM_ACCESS_CODE to a private random value (>=16 characters)")
ORIGIN = os.environ.get("SCHOOLSIM_ORIGIN", "https://repsivgame-ship-it.github.io")
STT = os.environ.get("ENABLE_STT", "1") == "1"
ROUTES = {r["id"]: r for r in json.loads(Path(__file__).with_name("routes.json").read_text())}
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
app.add_middleware(CORSMiddleware, allow_origins=[ORIGIN], allow_methods=["GET","POST"], allow_headers=["Content-Type","X-SchoolSim-Access","X-SchoolSim-Names"], expose_headers=["X-SchoolSim-TTS","Retry-After"])
torch.set_num_threads(min(4, os.cpu_count() or 2))
model = TTSModel.load_model(language="german")
voices = {v:model.get_state_for_audio_prompt(v) for v in ("alba","anna","vera","charles","paul","juergen")}
model.generate_audio(voices["juergen"], "Guten Morgen.")
tts_lock, stt_lock, rate_lock = threading.Lock(), threading.Lock(), threading.Lock()
requests = defaultdict(deque)
stt_model = None
def auth(req, kind, limit):
    if not secrets.compare_digest(req.headers.get("X-SchoolSim-Access",""), ACCESS):
        raise HTTPException(401, "Zugangscode erforderlich")
    now = time.monotonic()
    with rate_lock:
        q = requests[kind]
        while q and now-q[0] > 60: q.popleft()
        if len(q) >= limit: raise HTTPException(429,"Bitte kurz warten",headers={"Retry-After":"60"})
        q.append(now)
async def read_limited(req, maximum):
    b = bytearray()
    async for chunk in req.stream():
        b.extend(chunk)
        if len(b) > maximum: raise HTTPException(413,"Anfrage zu groß")
    return bytes(b)
@app.get("/api/speech-status")
def status(req: Request):
    auth(req,"status",30)
    return {"tts":True,"stt":STT,"synthesizer":"Pocket TTS"}
@app.post("/api/tts")
async def tts(req: Request):
    auth(req,"tts",20)
    try: data=json.loads(await read_limited(req,12000))
    except (ValueError,TypeError): raise HTTPException(400,"Ungültige Eingabe")
    text,voice=data.get("text"),data.get("voice")
    if not isinstance(text,str) or not text.strip() or len(text)>400 or voice not in voices: raise HTTPException(400,"Ungültiger Text oder Stimme")
    def synth():
        with tts_lock:
            audio=model.generate_audio(voices[voice],text)
        out=io.BytesIO()
        write(out,model.sample_rate,audio.detach().cpu().numpy())
        return out.getvalue()
    from starlette.concurrency import run_in_threadpool
    return Response(await run_in_threadpool(synth), media_type="audio/wav",headers={"X-SchoolSim-TTS":"Pocket TTS","Cache-Control":"no-store"})
@app.post("/api/stt")
async def stt(req: Request):
    global stt_model
    auth(req,"stt",8)
    if not STT: raise HTTPException(503,"Spracherkennung deaktiviert")
    b=await read_limited(req,2_000_000)
    names=req.headers.get("X-SchoolSim-Names","")[:300]
    def recognize():
        global stt_model
        from faster_whisper import WhisperModel
        pcm=subprocess.run(["ffmpeg","-v","error","-i","pipe:0","-t","20","-ac","1","-ar","16000","-f","s16le","pipe:1"],input=b,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,timeout=15,check=True).stdout
        samples=np.frombuffer(pcm,dtype=np.int16).astype(np.float32)/32768
        with stt_lock:
            if stt_model is None: stt_model=WhisperModel("small",device="cpu",compute_type="int8")
            seg,_=stt_model.transcribe(samples,language="de",beam_size=3,initial_prompt="Schülernamen: "+names)
            return " ".join(s.text.strip() for s in seg).strip()
    from starlette.concurrency import run_in_threadpool
    try: return {"text":await run_in_threadpool(recognize)}
    except Exception: raise HTTPException(422,"Spracherkennung fehlgeschlagen")
@app.post("/api/chat/{route}")
async def chat(route:str,req:Request):
    auth(req,"chat",40)
    p=ROUTES.get(route)
    if not p: raise HTTPException(404,"Unbekannte Route")
    try: b=json.loads(await read_limited(req,200000))
    except (ValueError,TypeError): raise HTTPException(400,"Ungültige Eingabe")
    messages=b.get("messages")
    if not isinstance(messages,list) or len(messages)>15 or any(not isinstance(m,dict) or m.get("role") not in ("system","user","assistant") or not isinstance(m.get("content"),str) or len(m["content"])>15000 for m in messages): raise HTTPException(400,"Ungültige Nachrichten")
    headers={"Content-Type":"application/json","User-Agent":"SchoolSim/0.26"}
    if p.get("publicToken"): headers["Authorization"]="Bearer "+p["publicToken"]
    try:
        async with httpx.AsyncClient(timeout=min(32,max(5,p["timeout"]/1000-1)),follow_redirects=False) as client:
            target=p["model"]
            if p.get("catalog"):
                catalog=await client.get(p["catalog"]);catalog.raise_for_status()
                target=catalog.json()["data"][0]["id"]
            body={"model":target,"messages":messages,"max_tokens":min(2000,max(1,int(b.get("max_tokens",150)))),"temperature":0.75,"stream":False}
            r=await client.post(p["url"],json=body,headers=headers)
            return Response(r.content[:1_000_000],status_code=r.status_code,media_type="application/json",headers={"Cache-Control":"no-store",**({"Retry-After":r.headers["Retry-After"]} if "Retry-After" in r.headers else {})})
    except Exception: raise HTTPException(502,"KI-Anbieter nicht erreichbar")
