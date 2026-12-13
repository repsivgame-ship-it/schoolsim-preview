#!/usr/bin/env python3
"""Optional loopback server for SchoolSim. No account or API keys required.
Run with Python 3; for local speech install vosk and ffmpeg, download and unpack
vosk-model-small-de-0.15, set SCHOOLSIM_VOSK to its path. For TTS install
espeak-ng (fallback) or use existing Pocket TTS launcher. Do not expose port 8765 publicly.
"""
import json, os, re, shutil, subprocess, tempfile, urllib.request, urllib.error
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
ROOT=Path(__file__).resolve().parent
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
ESPEAK=shutil.which('espeak-ng') or shutil.which('espeak')
class Handler(BaseHTTPRequestHandler):
    def out(self,status,data,typ='application/json'):
        self.send_response(status);self.send_header('Content-Type',typ);self.send_header('Content-Length',str(len(data)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(data)
    def js(self,status,data): self.out(status,json.dumps(data,ensure_ascii=False).encode(), 'application/json; charset=utf-8')
    def do_GET(self):
        if self.path=='/api/speech-status':return self.js(200,{'stt':MODEL is not None,'tts':bool(ESPEAK)})
        if self.path=='/':return self.out(200,HTML.read_bytes(),'text/html; charset=utf-8')
        if self.path=='/old' and os.environ.get('SCHOOLSIM_QA_OLD'):return self.out(200,Path(os.environ['SCHOOLSIM_QA_OLD']).read_bytes(),'text/html; charset=utf-8')
        self.send_error(404)
    def do_POST(self):
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=6000000:return self.send_error(413)
            data=self.rfile.read(n)
            if self.path=='/api/stt':
                if MODEL is None:return self.js(503,{'error':'Local STT unavailable'})
                raw=subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-i','pipe:0','-ar','16000','-ac','1','-f','s16le','pipe:1'],input=data,capture_output=True,timeout=18,check=True).stdout
                rec=KaldiRecognizer(MODEL,16000);parts=[]
                for i in range(0,len(raw),8000):
                    if rec.AcceptWaveform(raw[i:i+8000]):parts.append(json.loads(rec.Result()).get('text',''))
                parts.append(json.loads(rec.FinalResult()).get('text',''));t=' '.join(x for x in parts if x).strip()
                print('STT_AUDIO:',t,flush=True)
                return self.js(200,{'text':t})
            if self.path=='/api/tts':
                if not ESPEAK:return self.js(503,{'error':'Local TTS unavailable'})
                body=json.loads(data);text=str(body.get('text',''))[:550];voice=str(body.get('voice',''))
                variant='de+f3' if voice in ('alba','anna','vera') else 'de+m3'
                wav=subprocess.run([ESPEAK,'-v',variant,'-s','155','-a','105','--stdout',text],capture_output=True,timeout=15,check=True).stdout
                print('TTS_AUDIO:',len(wav),flush=True);return self.out(200,wav,'audio/wav')
            p=ROUTES.get(self.path.removeprefix('/api/chat/'))
            if not p:return self.send_error(404)
            if n>40000:return self.send_error(413)
            body=json.loads(data);headers={'Content-Type':'application/json','User-Agent':'SchoolSim/1.0'}
            if p.get('publicToken'):headers['Authorization']='Bearer '+p['publicToken']
            if p.get('catalog'):
                with urllib.request.urlopen(p['catalog'],timeout=5) as r:body['model']=json.load(r)['data'][0]['id']
            with urllib.request.urlopen(urllib.request.Request(p['url'],json.dumps(body).encode(),headers),timeout=max(5,p['timeout']/1000-1)) as r:self.out(r.status,r.read(1000000))
        except urllib.error.HTTPError as e:self.out(e.code,e.read(100000))
        except Exception as e:self.js(502,{'error':str(e)})
if __name__=='__main__':
    print('SchoolSim http://127.0.0.1:8765; local STT:',bool(MODEL),'local TTS:',bool(ESPEAK),flush=True)
    ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()
