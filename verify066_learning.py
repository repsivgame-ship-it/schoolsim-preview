import os, json, zipfile, time, threading, urllib.request, urllib.error, subprocess, pathlib, signal
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path.cwd()
raw=(ROOT/'capture066-core.html').read_text()
z=zipfile.ZipFile('mespeak-original.zip')
core=z.read('mespeak/mespeak.full.js').decode('utf-8')
core=core.replace('loadConfig: loadConfig,','loadConfig: loadConfig,\n    loadEmbeddedConfig: setConfigData,').replace('loadVoice: loadVoice,','loadVoice: loadVoice,\n    loadEmbeddedVoice: setVoiceData,')
cfg=z.read('mespeak/mespeak_config.json').decode('utf-8')
voice=z.read('mespeak/voices/de.json').decode('utf-8')
engine='<script>\n'+core+'\n</script><script>function initSimpleVoice(){if(!meSpeak.isConfigLoaded())meSpeak.loadEmbeddedConfig('+cfg+');if(!meSpeak.isVoiceLoaded("de"))meSpeak.loadEmbeddedVoice('+voice+');}</script>'
raw=raw.replace('<!--MESPEAK060-->',engine).replace('const classroomRecording="ROOMTONE060";',(ROOT/'capture060-room.js').read_text())
raw=raw.replace("let order=proxy?[1,6,7,3,8,10,0,9,2,5,4,11]","let order=proxy?[2,1,6,7,3,8,5,10,0,9,4,11]")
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
   payload={'model':model,'messages':req['messages'],'max_tokens':min(1800,max(100,int(req.get('maxTokens',600)))),'temperature':.65,'stream':False}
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
 browser=pw.chromium.launch(executable_path='/usr/bin/google-chrome',headless=False,args=['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required','--kiosk','--window-size=1280,720'])
 page=browser.new_page(viewport={'width':1280,'height':720});page.set_default_timeout(6000);page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto('http://127.0.0.1:8765/index.html',wait_until='load')
 page.locator('#quickLevel060').select_option('9')
 page.locator('#quickCount060').fill('6')
 page.locator('#quickNew060').click()
 page.locator('#startOnline').click(timeout=15000)
 page.wait_for_timeout(1500)
 page.evaluate("""() => {state.customPlan=[{subject:'Biologie',topic:'Fotosynthese',duration:90},{subject:'Deutsch',topic:'Argumentieren',duration:90}];schedule=resolvePlan(state.schoolLevel,state.customPlan);state.minute=480;state.subject='Biologie';state.topic='Fotosynthese';state.boardNotes='';state.lessonStarted=false;career060().intro065={subject:state.subject,topic:state.topic};$('topic').value=state.topic;ensureSubject();update();save()}""")
 ff=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','warning','-y','-f','x11grab','-framerate','30','-video_size','1280x720','-i',os.environ['DISPLAY']+'+0,0','-f','pulse','-i','game.monitor','-c:v','libx264','-preset','ultrafast','-crf','25','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','gameplay-live.mp4'],stdin=subprocess.PIPE)
 start=time.monotonic()
 def ev(s):return page.evaluate(s)
 def pause(n=3000):page.wait_for_timeout(n)
 def talk(q):
  ev("document.querySelector('#panel066')?.remove();roomUI.close();select(-1,true)")
  page.locator('#say').fill(q);page.locator('#send').click();pause(300)
  page.wait_for_function('!busy',timeout=65000)
  try:page.wait_for_function('!voiceRunning && voiceQueue.length===0',timeout=20000)
  except:pass
  actions.append({'q':q,'history':ev('state.history.slice(-4)'),'voice':ev('window.lastVoice061||null')});pause(2300)
 def step(name,f):
  print('SCENE',name,flush=True)
  try:f();actions.append({'scene':name,'second':round(time.monotonic()-start,1),'ok':True})
  except Exception as e:actions.append({'scene':name,'ok':False,'error':str(e)[:250]})
 try:
  step('Before instruction',lambda:talk('Mina, was weißt du schon über Fotosynthese?'))
  step('Teacher explains',lambda:talk('Merkt euch: Pflanzen nutzen Licht, Wasser und Kohlendioxid. Sie bilden Zucker und geben Sauerstoff ab.'))
  step('Recall Mina',lambda:talk('Mina, was brauchen Pflanzen für die Fotosynthese?'))
  step('Recall Emir',lambda:talk('Emir, was haben wir gerade gelernt?'))
  step('Individual memories',lambda:(ev('v066.profile(0)'),pause(4500),ev('v066.profile(1)'),pause(4500)))
  def ai():
   ev('v066.ai(1)')
   page.locator('#panel066 textarea').fill('Erkläre mir Fotosynthese in zwei einfachen Sätzen.')
   page.locator('#panel066').get_by_role('button',name='Fragen',exact=True).click()
   page.wait_for_function('v066.pupil(1).ai.length>0',timeout=65000);pause(6500)
  step('LENQ AI',ai)
  step('Homework',lambda:talk('Hausaufgabe: Schreibe zwei Sätze über die Fotosynthese.'))
  step('Second subject',lambda:ev("""state.subject='Deutsch';state.topic='Argumentieren';$('topic').value=state.topic;state.boardNotes='';ensureSubject();update()"""))
  step('Deutsch explanation',lambda:talk('Merkt euch: Ein Argument begründet eine Meinung. Ein Gegenargument spricht dagegen.'))
  step('Deutsch recall',lambda:talk('Emir, was ist ein Gegenargument?'))
 finally:
  if ff.poll() is None:ff.stdin.write(b'q\n');ff.stdin.flush();ff.wait(timeout=45)
  (ROOT/'capture-log.json').write_text(json.dumps({'actions':actions,'errors':errors,'memory':ev('v066.db()'),'history':ev('state.history'),'mode':ev('state.gameMode')},ensure_ascii=False,indent=2))
  browser.close()
print('SUCCESSFUL_UPSTREAM',sum(1 for r in audit if r.get('http')==200 and r.get('reply')),flush=True)
print('PAGE_ERRORS',json.dumps(errors),flush=True)
