import os, json, zipfile, time, threading, urllib.request, urllib.error, subprocess, pathlib, signal
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path.cwd()
raw=(ROOT/'capture064-core.html').read_text()
z=zipfile.ZipFile('mespeak-original.zip')
core=z.read('mespeak/mespeak.full.js').decode('utf-8')
core=core.replace('loadConfig: loadConfig,','loadConfig: loadConfig,\n    loadEmbeddedConfig: setConfigData,').replace('loadVoice: loadVoice,','loadVoice: loadVoice,\n    loadEmbeddedVoice: setVoiceData,')
cfg=z.read('mespeak/mespeak_config.json').decode('utf-8')
voice=z.read('mespeak/voices/de.json').decode('utf-8')
engine='<script>\n'+core+'\n</script><script>function initSimpleVoice(){if(!meSpeak.isConfigLoaded())meSpeak.loadEmbeddedConfig('+cfg+');if(!meSpeak.isVoiceLoaded("de"))meSpeak.loadEmbeddedVoice('+voice+');}</script>'
raw=raw.replace('<!--MESPEAK060-->',engine).replace('const classroomRecording="ROOMTONE060";',(ROOT/'capture060-room.js').read_text())
raw=raw.replace("let order=proxy?[1,6,7,3,8,10,0,9,2,5,4,11]","let order=proxy?[2,1,6,7,3,8,5,10,0,9,4,11]")
from patch064 import patch064
raw=patch064(raw)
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
   payload={'model':model,'messages':req['messages'],'max_tokens':min(1200,max(100,int(req.get('maxTokens',600)))),'temperature':.65,'stream':False}
   headers={'Content-Type':'application/json'}
   if url==H: headers['Authorization']='Bearer 0000000000'
   if url==O:payload['reasoning_effort']='low'
   r=urllib.request.Request(url,data=json.dumps(payload).encode(),headers=headers)
   with urllib.request.urlopen(r,timeout=12) as f: data=f.read(); code=f.status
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
 page=ctx.new_page();page.set_default_timeout(10000);page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto('http://127.0.0.1:8765/index.html',wait_until='load');page.wait_for_timeout(1200)
 page.locator('#startOnline').click(timeout=15000)
 page.wait_for_timeout(800)
 page.evaluate("state.strictOnline060=true; $('volume').value=95; $('volume').dispatchEvent(new Event('input'))")
 page.wait_for_timeout(1500)
 command=['ffmpeg','-hide_banner','-loglevel','warning','-y','-f','x11grab','-draw_mouse','1','-framerate','20','-video_size','1280x720','-i',os.environ['DISPLAY']+'+0,0']
 pulse=subprocess.run(['pactl','list','short','sources'],capture_output=True,text=True)
 if 'game.monitor' in pulse.stdout:command+=['-f','pulse','-i','game.monitor']
 command+=['-c:v','libx264','-preset','ultrafast','-crf','25','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart','gameplay-live.mp4']
 ff=subprocess.Popen(command,stdin=subprocess.PIPE);started=time.monotonic()
 def pause(ms=2000):page.wait_for_timeout(ms)
 def ev(s):return page.evaluate(s)
 def speakwait():
  try:page.wait_for_function('!voiceRunning && voiceQueue.length===0',timeout=20000)
  except:pass
 def talk(q,wait=True):
  page.locator('#say').fill(q);page.locator('#send').click();pause(250)
  if wait:
   page.wait_for_function('!busy',timeout=65000);speakwait()
  actions.append({'t':round(time.monotonic()-started,1),'question':q,'status':page.locator('#status').text_content(),'history':ev('state.history.slice(-4)'),'voice':ev('window.lastVoice061||null')})
  pause(1100)
 def select_class():
  if ev('state.selected')>=0:page.locator('#all').click()
 def close():ev('roomUI.close()')
 def student(i):
  page.locator('#desks .student[data-id="'+str(i)+'"]').click()
 def stage(name,fn):
  print('SCENE',name,flush=True)
  try:fn();actions.append({'scene':name,'t':round(time.monotonic()-started,1),'ok':True})
  except Exception as e:errors.append(name+': '+str(e)[:250]);print('SCENE_FAILED',name,e,flush=True)
 try:
  stage('Begrüßung',lambda:talk('Guten Morgen, liebe Klasse 7B!'))
  stage('Einstieg',lambda:talk('Heute geht es um Rabatte. 25 Prozent sind ein Viertel.'))
  stage('Meldungen',lambda:talk('Wer kann mir sagen, was ein Rabatt ist? Bitte meldet euch.'))
  def call():
   hs=ev('state.hands')
   if not hs:talk('Wer hat eine Idee? Meldet euch bitte.');hs=ev('state.hands')
   if hs:
    student(hs[0]);page.get_by_role('button',name='Drannehmen',exact=True).filter(visible=True).last.click(timeout=5000)
    pause(300);page.wait_for_function('!busy',timeout=65000);speakwait()
   select_class()
  stage('Drannehmen',call)
  stage('Mina nachfragen',lambda:talk('Mina, hast du schon mal etwas im Sale gekauft?'))
  stage('Tablets und Rechner',lambda:talk('Holt bitte eure Tablets und Taschenrechner raus.'))
  stage('Emir rechnet',lambda:talk('Emir, eine Jacke kostet 80 Euro. Wie viel sind 25 Prozent davon?'))
  stage('Echter Präsentationsauftrag',lambda:talk('Mina, erstelle bitte eine Präsentation mit drei kurzen Folien über Rabatte im Alltag.'))
  stage('Nicht automatisch präsentieren',lambda:talk('Mina, wie weit bist du schon mit deiner Präsentation?'))
  def finish_project():
   # Advance the actual simulation's classroom time, without providing content.
   ev('advance(20)');pause(800)
   page.wait_for_function("state.projects.some(p=>p.student===0&&p.source==='Online-KI'&&p.aiState==='done')",timeout=65000)
   ev('advance(15)');pause(700)
   if ev('state.subject==="Pause"||state.completed'):raise RuntimeError('Unterricht gewechselt')
   select_class();talk('Mina, präsentiere bitte deine Präsentation am Beamer.')
   page.locator('#projectorRoom').wait_for(state='visible',timeout=10000)
   speakwait();pause(3000)
   for i in range(2):
    if ev("document.querySelector('#projectorRoom').hidden"):break
    page.get_by_role('button',name='›',exact=True).click();speakwait();pause(3000)
   page.get_by_role('button',name='Beamer aus ×',exact=True).click()
  stage('Vortrag mit tatsächlich erzeugten KI-Folien',finish_project)
  stage('Abschlussfrage',lambda:(select_class(),talk('Emir, was kostet die Jacke nach dem Rabatt?')))
  stage('Hausaufgabe',lambda:(select_class(),talk('Hausaufgabe: Berechnet 15 Prozent von 60 Euro bis morgen.')))
  pause(2000)
 finally:
  if ff.poll() is None:ff.stdin.write(b'q\n');ff.stdin.flush();ff.wait(timeout=45)
  (ROOT/'capture-log.json').write_text(json.dumps({'actions':actions,'errors':errors,'voice':ev('window.lastVoice061||null'),'history':ev('state.history'),'projects':ev('state.projects.map(p=>({student:p.student,source:p.source,provider:p.provider,progress:p.progress,artifact:p.artifact,aiState:p.aiState}))'),'mode':ev('state.gameMode')},ensure_ascii=False,indent=2))
  browser.close()
print('SUCCESSFUL_UPSTREAM',sum(1 for r in audit if r.get('http')==200 and r.get('reply')),flush=True)
print('PAGE_ERRORS',json.dumps(errors),flush=True)
print('FINAL_LOG',(ROOT/'capture-log.json').read_text()[-12000:],flush=True)
