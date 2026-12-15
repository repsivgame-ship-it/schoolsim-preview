import os, json, zipfile, time, threading, urllib.request, urllib.error, subprocess, pathlib, signal
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path.cwd()
raw=(ROOT/'capture060-core.html').read_text()
z=zipfile.ZipFile('mespeak-original.zip')
core=z.read('mespeak/mespeak.full.js').decode('utf-8')
cfg=z.read('mespeak/mespeak_config.json').decode('utf-8')
voice=z.read('mespeak/voices/de.json').decode('utf-8')
engine='<script>\n'+core+'\n</script><script>function initSimpleVoice(){if(!meSpeak.isConfigLoaded())meSpeak.loadEmbeddedConfig('+cfg+');if(!meSpeak.isVoiceLoaded("de"))meSpeak.loadEmbeddedVoice('+voice+');}</script>'
raw=raw.replace('<!--MESPEAK060-->',engine).replace('const classroomRecording="ROOMTONE060";',(ROOT/'capture060-room.js').read_text())
(ROOT/'index.html').write_text(raw)
B='https://blockrun.ai/api/v1/chat/completions'; K='https://ai-gateway.kilo.ai/api/v1/chat/completions'; O='https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/chat/completions'; H='https://oai.stablehorde.net/v1/chat/completions'
ROUTES=[(B,'nvidia/nemotron-3.5-bolt'),(K,'kilo-auto/free'),(O,'gpt-oss-120b'),(B,'nvidia/minimax-m3.1-flash'),(K,'google/gemma-4-26b-a4b-it:free'),(O,'gpt-oss-20b'),(B,'nvidia/nemotron-3.5-lightning'),(B,'stepfun/step-5-preview'),(K,'nvidia/nemotron-3.5-lightning:free'),(B,'thinkingmachines/inkling-2-small'),(B,'nvidia/nemotron-3-super-120b'),(H,'auto')]
audit=[]; lock=threading.Lock()
class Handler(SimpleHTTPRequestHandler):
 def do_GET(self):
  if self.path=='/api/health':
   self.send_response(200);self.send_header('Content-Type','application/json');self.end_headers();self.wfile.write(b'{"proxy":true}');return
  return super().do_GET()
 def do_POST(self):
  if self.path!='/api/chat': self.send_error(404);return
  t=time.monotonic(); row={}
  try:
   req=json.loads(self.rfile.read(int(self.headers['Content-Length']))); url,model=ROUTES[req['route']]; row={'time':time.time(),'model':model,'request':req['messages'][-1]['content'][-800:]}
   payload={'model':model,'messages':req['messages'],'max_tokens':min(600,max(100,int(req.get('maxTokens',600)))),'temperature':.65,'stream':False}
   headers={'Content-Type':'application/json'}
   if url==H: headers['Authorization']='Bearer 0000000000'
   if url==O:payload['reasoning_effort']='low'
   r=urllib.request.Request(url,data=json.dumps(payload).encode(),headers=headers)
   with urllib.request.urlopen(r,timeout=10) as f: data=f.read(); code=f.status
   try: row['reply']=json.loads(data)['choices'][0]['message']['content']
   except Exception: pass
  except urllib.error.HTTPError as e:code=e.code;data=e.read();row['error']=str(e)
  except Exception as e:code=502;data=json.dumps({'error':str(e)}).encode();row['error']=str(e)
  row['http']=code;row['seconds']=round(time.monotonic()-t,2)
  with lock:audit.append(row);(ROOT/'live-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2))
  try:self.send_response(code);self.send_header('Content-Type','application/json');self.end_headers();self.wfile.write(data)
  except (BrokenPipeError,ConnectionResetError):pass
server=ThreadingHTTPServer(('127.0.0.1',8765),Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
errors=[]; actions=[]
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/google-chrome',headless=False,args=['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required','--kiosk','--window-position=0,0','--window-size=1280,720'])
 ctx=browser.new_context(viewport={'width':1280,'height':720})
 page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto('http://127.0.0.1:8765/index.html',wait_until='load');page.wait_for_timeout(1500)
 page.locator('#startOnline').click(timeout=15000);page.wait_for_timeout(1200)
 page.evaluate("state.strictOnline060=true;save()")
 # Record real browser display continuously. No prerecorded replies or synthetic video.
 command=['ffmpeg','-hide_banner','-loglevel','warning','-y','-f','x11grab','-draw_mouse','1','-framerate','20','-video_size','1280x720','-i',os.environ['DISPLAY']+'+0,0']
 pulse=subprocess.run(['pactl','list','short','sources'],capture_output=True,text=True)
 if 'game.monitor' in pulse.stdout:command+=['-f','pulse','-i','game.monitor']
 command+=['-c:v','libx264','-preset','ultrafast','-crf','25','-pix_fmt','yuv420p','-c:a','aac','-b:a','112k','-movflags','+faststart','gameplay-live.mp4']
 ff=subprocess.Popen(command,stdin=subprocess.PIPE)
 def pause(ms=2000):page.wait_for_timeout(ms)
 def talk(q):
  page.evaluate("select(-1,true)");page.locator('#say').fill(q);page.locator('#send').click(timeout=15000)
  pause(700);page.wait_for_function('!busy',timeout=20000);pause(6500)
  actions.append({'question':q,'status':page.locator('#status').text_content(),'history':page.evaluate('state.history.slice(-4)')})
 try:
  pause(2500)
  talk('Mina, was bedeutet 25 Prozent?')
  talk('Emir, wie viel sind 25 Prozent von 80 Euro?')
  talk('Aylin, was ist bei Prozentrechnung für dich schwierig?')
  talk('Lotta, kannst du mir ein Beispiel für Rabatt im Alltag geben?')
  # Actual game controls: open group tool, assign groups, advance simulation.
  page.locator('#quickbar060').get_by_role('button',name='Gruppen',exact=True).click();pause(2200)
  page.locator('#groups060 textarea').fill('Erstellt ein Plakat über Prozentrechnung mit einem Rabattbeispiel.');page.locator('#groups060').get_by_role('button',name='Gruppen bilden & starten').click();pause(3000)
  page.locator('#live060').get_by_role('button',name='+5 Min.',exact=True).click();pause(1800);page.locator('#live060').get_by_role('button',name='Details',exact=True).click();pause(2500)
  page.locator('#groups060').get_by_role('button',name='Abgeben',exact=True).click();pause(1500)
  # Fetch one actual individual group contribution via game's online function.
  page.locator('#groups060').get_by_role('button',name='KI-Beitrag ausarbeiten',exact=True).first.click();pause(700);page.wait_for_function('!busy',timeout=35000);pause(5500)
  page.locator('#groups060').get_by_role('button',name='Gemeinsam präsentieren',exact=True).first.click();pause(4500)
  page.locator('#projector').get_by_role('button',name='Beamer aus ×').click(timeout=8000) if page.locator('#projector').count() else page.get_by_role('button',name='Beamer aus ×').click(timeout=8000)
  page.locator('#quickbar060').get_by_role('button',name='Klassenarbeit',exact=True).click();pause(2000)
  page.locator('#exams060').get_by_role('button',name='Arbeit austeilen & starten').click();pause(4000)
  page.locator('#live060').get_by_role('button',name='+5 Min.',exact=True).click();pause(3000)
  page.locator('#live060').get_by_role('button',name='Details',exact=True).click();pause(2500)
  page.locator('#exams060').get_by_role('button',name='+15 Min.',exact=True).click();pause(1500)
  page.locator('#exams060').get_by_role('button',name='Einsammeln',exact=True).click();pause(3500)
 except Exception as e:errors.append(str(e));print('capture action issue',e,flush=True)
 finally:
  pause(1500)
  if ff.poll() is None:ff.stdin.write(b'q\n');ff.stdin.flush();ff.wait(timeout=45)
  (ROOT/'capture-log.json').write_text(json.dumps({'actions':actions,'errors':errors,'history':page.evaluate('state.history'),'groups':page.evaluate('career060().groups'),'mode':page.evaluate('state.gameMode')},ensure_ascii=False,indent=2))
  browser.close()
print('LIVE_CAPTURE_ACTIONS',json.dumps(actions,ensure_ascii=False),flush=True)
print('SUCCESSFUL_UPSTREAM',sum(1 for r in audit if r.get('http')==200 and r.get('reply')),flush=True)
print('PAGE_ERRORS',json.dumps(errors),flush=True)
