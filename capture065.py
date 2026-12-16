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
from patch065 import patch065
raw=patch065(raw)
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
 browser=pw.chromium.launch(executable_path='/usr/bin/google-chrome',headless=False,args=['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required','--kiosk','--window-position=0,0','--window-size=1280,720'])
 ctx=browser.new_context(viewport={'width':1280,'height':720})
 page=ctx.new_page();page.set_default_timeout(10000);page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto('http://127.0.0.1:8765/index.html',wait_until='load');page.wait_for_timeout(1200)
 page.locator('#quickLevel060').select_option('9')
 page.locator('#quickCount060').fill('9')
 page.locator('#quickNew060').click()
 page.wait_for_timeout(1000)
 page.locator('#startOnline').click(timeout=15000)
 page.wait_for_timeout(1000)
 page.evaluate("""() => {state.customPlan=[{subject:'Geschichte',topic:'Zweiter Weltkrieg',duration:90},{subject:'Deutsch',topic:'Argumentieren',duration:45}];schedule=resolvePlan(state.schoolLevel,state.customPlan);state.minute=480;state.subject='Geschichte';state.topic='Zweiter Weltkrieg';state.boardNotes='';state.lessonStarted=false;for(const i of presentIds()){const k=knowledge059(i,'Geschichte');k.score=0;k.start=0;k.minutes=0}career060().intro065={subject:'Geschichte',topic:'Zweiter Weltkrieg'};$('topic').value=state.topic;$('boardNotes').value='';ensureSubject();$('volume').value=90;$('volume').dispatchEvent(new Event('input'));update();save()}""")
 page.wait_for_timeout(1000)
 command=['ffmpeg','-hide_banner','-loglevel','warning','-y','-f','x11grab','-draw_mouse','1','-framerate','20','-video_size','1280x720','-i',os.environ['DISPLAY']+'+0,0']
 pulse=subprocess.run(['pactl','list','short','sources'],capture_output=True,text=True)
 if 'game.monitor' in pulse.stdout:command+=['-f','pulse','-i','game.monitor']
 command+=['-c:v','libx264','-preset','ultrafast','-crf','25','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart','gameplay-live.mp4']
 ff=subprocess.Popen(command,stdin=subprocess.PIPE);started=time.monotonic()
 def pause(ms=2000):page.wait_for_timeout(ms)
 def ev(s):return page.evaluate(s)
 def speakwait():
  try:page.wait_for_function('!voiceRunning && voiceQueue.length===0',timeout=45000)
  except:pass
 def talk(q,wait=True):
  page.locator('#say').fill(q);page.locator('#send').click();pause(250)
  if wait:
   page.wait_for_function('!busy',timeout=90000);speakwait()
  actions.append({'t':round(time.monotonic()-started,1),'question':q,'status':page.locator('#status').text_content(),'history':ev('state.history.slice(-4)'),'voice':ev('window.lastVoice061||null')})
  pause(1700)
 def stage(name,fn):
  print('SCENE',name,flush=True)
  try:fn();actions.append({'scene':name,'t':round(time.monotonic()-started,1),'ok':True})
  except Exception as e:errors.append(name+': '+str(e)[:250]);print('SCENE_FAILED',name,e,flush=True)
 def group():
  return ev('career060().groups.at(-1)')
 try:
  stage('Begrüßung und Einstieg',lambda:talk('Guten Morgen, liebe Klasse 9B!'))
  stage('Vorwissen abfragen',lambda:talk('Mina, hast du schon einmal vom Zweiten Weltkrieg gehört? Was weißt du darüber?'))
  stage('Zweite Schülerantwort',lambda:talk('Emir, hast du dazu schon eine Idee oder ist das Thema neu für dich?'))
  stage('Einführung',lambda:talk('Heute beginnen wir mit dem Zweiten Weltkrieg. Ich gebe euch zunächst einen kurzen historischen Überblick.'))
  def board():
   ev("window.roomUI.open('boardPanel')")
   page.locator('#boardNotes').fill('1939 begann der Krieg in Europa mit dem deutschen Überfall auf Polen. Die nationalsozialistische Diktatur strebte Expansion an. Millionen Menschen litten unter Krieg und Verfolgung. Der Holocaust war der systematische Mord an den europäischen Juden. 1945 endete der Krieg. Danach entstanden neue internationale Institutionen.')
   page.locator('#saveBoard').click();pause(3500);ev('view="front";renderRoom()')
  stage('Quellenblatt an der Tafel',board)
  stage('Arbeitsauftrag und animierter Gruppenplatzwechsel',lambda:talk('Bildet bitte Gruppen zu je 3 Schülern, setzt euch zusammen und dreht ein kleines Video zum Zweiten Weltkrieg. Filmt euch gegenseitig und erklärt mit dem Quellenblatt, was ihr verstanden habt. Ihr habt 20 Minuten.'))
  stage('Gruppen arbeiten',lambda:(pause(3000),ev('advance(5)'),pause(2500)))
  def film():
   page.wait_for_function("career060().groups.at(-1)?.teams.some(t=>t.film065?.source==='Online-KI'&&t.film065.scenes)",timeout=85000)
   t=ev("career060().groups.at(-1).teams.find(t=>t.film065?.source==='Online-KI').number")
   # Read one real script and inspect its recording in the in-game camera app.
   ev('advance(3)');pause(3500)
   page.wait_for_function("career060().groups.at(-1).teams.some(t=>t.film065?.source==='Online-KI'&&t.film065.data)",timeout=85000)
   n=ev("career060().groups.at(-1).teams.find(t=>t.film065?.source==='Online-KI'&&t.film065.data).number")
   ev('window.v065.openFilm(-1)');pause(4500)
   page.locator('#panel065').get_by_role('button',name='Schließen ×',exact=True).click()
   ev('advance(20)');pause(2000)
   talk('Gruppe '+str(n)+', zeigt bitte jetzt euren Film am Beamer.')
   page.locator('#projectorRoom').wait_for(state='visible',timeout=12000)
   page.wait_for_function("document.querySelector('#filmPlayback065')?.ended===true",timeout=60000)
   pause(2500)
   page.locator('#projectorRoom').get_by_role('button',name='Beamer aus ×',exact=True).click()
  stage('Echtes KI-Drehbuch, in-game Film und Vorführung',film)
  stage('Nachbesprechung',lambda:talk('Mina, was hast du durch die Gruppenarbeit gelernt? Was ist dir noch nicht klar?'))
  stage('Handschriftliches Heft',lambda:talk('Schreibt bitte einen kurzen handschriftlichen Lernzettel zum Zweiten Weltkrieg in euer Heft.'))
  def showstyle():
   ev('advance(10)');page.wait_for_function("state.projects.some(p=>p.source==='Online-KI'&&p.artifact.style==='schulheft')",timeout=80000);ev("window.creativeUI.present(state.projects.find(p=>p.source==='Online-KI').id,0,false)");pause(5000);page.locator('#projectorRoom').get_by_role('button',name='Beamer aus ×',exact=True).click()
  stage('Individuell gestaltete Schülerarbeit',showstyle)
  stage('Abschluss',lambda:talk('Emir, welche Frage würdest du in der nächsten Geschichtsstunde gerne klären?'))
  pause(2500)
 finally:
  if ff.poll() is None:ff.stdin.write(b'q\n');ff.stdin.flush();ff.wait(timeout=45)
  log={'actions':actions,'errors':errors,'voice':ev('window.lastVoice061||null'),'history':ev('state.history'),'groups':ev("career060().groups.map(g=>({topic:g.topic,status:g.status,originalSeats:g.originalSeats,groupSeats:g.groupSeats,teams:g.teams.map(t=>({number:t.number,members:t.members,film:t.film065?{...t.film065,data:undefined}:null,recordError:t.recordError065}))}))"),'projects':ev('state.projects.map(p=>({student:p.student,source:p.source,artifact:p.artifact,progress:p.progress}))'),'mode':ev('state.gameMode')}
  (ROOT/'capture-log.json').write_text(json.dumps(log,ensure_ascii=False,indent=2))
  for g in ev("career060().groups.filter(g=>g.video065).map(g=>({teams:g.teams.map(t=>({number:t.number,data:t.film065?.data||''}))}))"):
   for t in g['teams']:
    if t['data']:
     import base64
     (ROOT/('Gruppe-'+str(t['number'])+'.webm')).write_bytes(base64.b64decode(t['data'].split(',')[1]))
  browser.close()
print('SUCCESSFUL_UPSTREAM',sum(1 for r in audit if r.get('http')==200 and r.get('reply')),flush=True)
print('PAGE_ERRORS',json.dumps(errors),flush=True)
print('FINAL_LOG',(ROOT/'capture-log.json').read_text()[-16000:],flush=True)
