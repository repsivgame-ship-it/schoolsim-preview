#!/usr/bin/env python3
"""Optional loopback server for SchoolSim. No account or API keys required.
Run with Python 3; for local speech install vosk and ffmpeg, download and unpack
vosk-model-small-de-0.15, set SCHOOLSIM_VOSK to its path. For TTS install
espeak-ng (fallback) or use existing Pocket TTS launcher. Do not expose port 8765 publicly.
"""
import io, json, os, re, shutil, subprocess, tempfile, urllib.request, urllib.error, wave, threading
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
ROOT=Path(__file__).resolve().parent
try:
    import voice_engine as pocket
except ImportError:
    pocket=None
WHISPER_CPP=Path(os.environ.get("SCHOOLSIM_WHISPER_CPP",str(ROOT/"whisper-linux"/"whisper-cli")))
WHISPER_MODEL=Path(os.environ.get("SCHOOLSIM_WHISPER_MODEL",str(ROOT/"whisper-linux"/"ggml-base-q5_1.bin")))
CPP_READY=WHISPER_CPP.is_file() and WHISPER_MODEL.is_file() and bool(shutil.which("ffmpeg"))
HTML=ROOT/'index.html'
ROUTES={r['id']:r for r in json.loads(re.search(r'const providers=(\[.*?\]);',HTML.read_text(encoding='utf-8'),re.S).group(1))}
MODEL=None
try:
    from vosk import Model, KaldiRecognizer, SetLogLevel
    SetLogLevel(-1)
    modelpath=os.environ.get('SCHOOLSIM_VOSK','vosk-model-small-de-0.15')
    if Path(modelpath).is_dir() and shutil.which('ffmpeg'): MODEL=Model(modelpath)
except Exception as exc:
    print('Local STT disabled:',exc,flush=True)
WHISPER=None
if os.environ.get('SCHOOLSIM_WHISPER'):
    try:
        from faster_whisper import WhisperModel
        WHISPER=WhisperModel(os.environ['SCHOOLSIM_WHISPER'],device='cpu',compute_type='int8',cpu_threads=4)
    except Exception as exc: print('Whisper unavailable:',exc,flush=True)
PIPER={}
if os.environ.get('SCHOOLSIM_PIPER'):
    try:
        try: from piper import PiperVoice
        except ImportError: from piper_tts import PiperVoice
        for key in ('male','female'):
            path=Path(os.environ['SCHOOLSIM_PIPER'])/('de_DE-thorsten-medium.onnx' if key=='male' else 'de_DE-kerstin-low.onnx')
            if path.exists(): PIPER[key]=PiperVoice.load(str(path))
    except Exception as exc: print('Piper unavailable:',exc,flush=True)
VOICE_LOCK=threading.Lock()
STT_LOCK=threading.Lock()
ESPEAK=None  # Robotic synthesis is not a fallback
class Handler(BaseHTTPRequestHandler):
    def out(self,status,data,typ='application/json'):
        self.send_response(status);self.send_header('Content-Type',typ);self.send_header('Content-Length',str(len(data)));self.send_header('Cache-Control','no-store');
        if typ=='audio/wav':self.send_header('X-SchoolSim-TTS','Pocket TTS')
        self.end_headers();self.wfile.write(data)
    def js(self,status,data): self.out(status,json.dumps(data,ensure_ascii=False).encode(), 'application/json; charset=utf-8')
    def do_GET(self):
        if self.path=='/api/speech-status':return self.js(200,{'stt':CPP_READY or WHISPER is not None or MODEL is not None,'tts':bool(pocket and pocket.available()),'recognizer':'whisper.cpp' if CPP_READY else 'Whisper' if WHISPER else 'Vosk' if MODEL else None,'synthesizer':'Pocket TTS' if pocket and pocket.available() else None})
        if self.path=='/':return self.out(200,HTML.read_bytes(),'text/html; charset=utf-8')
        if self.path=='/old' and os.environ.get('SCHOOLSIM_QA_OLD'):return self.out(200,Path(os.environ['SCHOOLSIM_QA_OLD']).read_bytes(),'text/html; charset=utf-8')
        self.send_error(404)
    def do_POST(self):
        try:
            if self.headers.get('Host') not in ('127.0.0.1:8765','localhost:8765'):return self.js(403,{'error':'Host'})
            if self.headers.get('Origin') not in (None,'http://127.0.0.1:8765','http://localhost:8765'):return self.js(403,{'error':'Origin'})
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=6000000:return self.send_error(413)
            data=self.rfile.read(n)
            if self.path=='/api/stt':
                raw=subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-i','pipe:0','-ar','16000','-ac','1','-f','s16le','pipe:1'],input=data,capture_output=True,timeout=18,check=True).stdout
                if CPP_READY:
                    try:
                        with tempfile.TemporaryDirectory() as td:
                            wav=Path(td)/'speech.wav'; out=Path(td)/'result'
                            with wave.open(str(wav),'wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(16000);f.writeframes(raw)
                            with STT_LOCK:subprocess.run([str(WHISPER_CPP.resolve()),'-m',str(WHISPER_MODEL.resolve()),'-f',str(wav),'-l','de','-t','4','-otxt','-of',str(out),'-nt'],capture_output=True,timeout=40,check=True)
                            text=out.with_suffix('.txt').read_text(encoding='utf-8').strip()
                            if text:return self.js(200,{'text':text,'engine':'whisper.cpp'})
                    except Exception as exc:print('whisper.cpp error',repr(exc),flush=True)
                if WHISPER is not None:
                    try:
                        import numpy as np, math
                        pcm=np.frombuffer(raw,dtype='<i2').astype(np.float32)/32768.0
                        with STT_LOCK:
                            segs,_=WHISPER.transcribe(pcm,language='de',beam_size=3,condition_on_previous_text=False,vad_filter=False)
                            ss=list(segs)
                        t=' '.join(s.text.strip() for s in ss).strip()
                        confidence=sum(math.exp(min(0,s.avg_logprob)) for s in ss)/len(ss) if ss else 0
                        if t:
                            print('WHISPER_AUDIO:',t,'CONF',round(confidence,3),flush=True)
                            return self.js(200,{'text':t,'confidence':confidence,'engine':'Whisper'})
                    except Exception as exc:
                        print('Whisper decode failed; falling back:',repr(exc),flush=True)
                if MODEL is None:return self.js(503,{'error':'Local STT unavailable; use browser speech or text input'})
                rec=KaldiRecognizer(MODEL,16000);rec.SetWords(True);parts=[];confs=[]
                for i in range(0,len(raw),8000):
                    if rec.AcceptWaveform(raw[i:i+8000]):
                        obj=json.loads(rec.Result());parts.append(obj.get('text',''));confs.extend(x.get('conf',0) for x in obj.get('result',[]))
                obj=json.loads(rec.FinalResult());parts.append(obj.get('text',''));confs.extend(x.get('conf',0) for x in obj.get('result',[]));t=' '.join(x for x in parts if x).strip()
                print('STT_AUDIO:',t,flush=True)
                return self.js(200,{'text':t,'confidence':sum(confs)/len(confs) if confs else 0,'engine':'Vosk'})
            if self.path=='/api/tts':
                if not pocket or not pocket.available():return self.js(503,{'error':'Original Pocket TTS pack or dependencies missing'})
                body=json.loads(data);text=str(body.get('text','')).strip()[:400];voice=str(body.get('voice','anna'))
                if voice not in ('alba','anna','vera','charles','paul','juergen'):return self.js(400,{'error':'Unknown preset'})
                return self.out(200,pocket.generate(text,voice),'audio/wav')
            p=ROUTES.get(self.path.removeprefix('/api/chat/'))
            if not p:return self.send_error(404)
            if n>40000:return self.send_error(413)
            body=json.loads(data);headers={'Content-Type':'application/json','User-Agent':'SchoolSim/1.0'}
            if p.get('publicToken'):headers['Authorization']='Bearer '+p['publicToken']
            if p.get('catalog'):
                with urllib.request.urlopen(p['catalog'],timeout=5) as r:body['model']=json.load(r)['data'][0]['id']
            with urllib.request.urlopen(urllib.request.Request(p['url'],json.dumps(body).encode(),headers),timeout=max(5,p['timeout']/1000-1)) as r:self.out(r.status,r.read(1000000))
        except urllib.error.HTTPError as e:self.out(e.code,e.read(100000))
        except Exception as e:
            print('Gateway error:',repr(e),flush=True);self.js(502,{'error':str(e)})
if __name__=='__main__':
    print('SchoolSim http://127.0.0.1:8765; local STT:',bool(WHISPER or MODEL),'local TTS:',bool(PIPER or ESPEAK),flush=True)
    ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()
