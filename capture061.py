import os, json, zipfile, time, threading, urllib.request, urllib.error, subprocess, pathlib, signal
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path.cwd()
raw=(ROOT/'capture061-core.html').read_text()
z=zipfile.ZipFile('mespeak-original.zip')
core=z.read('mespeak/mespeak.full.js').decode('utf-8')
cfg=z.read('mespeak/mespeak_config.json').decode('utf-8')
voice=z.read('mespeak/voices/de.json').decode('utf-8')
engine='<script>\n'+core+'\n</script><script>function initSimpleVoice(){if(!meSpeak.isConfigLoaded())meSpeak.loadEmbeddedConfig('+cfg+');if(!meSpeak.isVoiceLoaded("de"))meSpeak.loadEmbeddedVoice('+voice+');}</script>'
raw=raw.replace('<!--MESPEAK060-->',engine).replace('const classroomRecording="ROOMTONE060";',(ROOT/'capture060-room.js').read_text())
patch=(ROOT/'voice061.js').read_text()
raw=raw[:raw.index('function fallbackVoice(')]+patch+'\n'+raw[raw.index('function previewVoice('):]
raw=raw.replace('function cancelSimple(){voiceTicket++;','function cancelSimple(){voiceTicket++;clearMedia061();').replace("if(voiceRunning&&$('voice').checked)level*=whisperTurn?.72:.38;","if(voiceRunning&&$('voice').checked)level*=whisperTurn?.45:.16;").replace("master.gain.value=0.25;","master.gain.value=audioOn?+$('volume').value/100:0;").replace('v0.6.0','v0.6.1')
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
 ctx=browser.new_context(viewport={'width':1280,'height':720},accept_downloads=True)
 page=ctx.new_page();page.set_default_timeout(2200);page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept('Emir' if 'tausch' in d.message.lower() else 'Beobachtung aus dem Unterricht'))
 page.goto('http://127.0.0.1:8765/index.html',wait_until='load');page.wait_for_timeout(1600)
 command=['ffmpeg','-hide_banner','-loglevel','warning','-y','-f','x11grab','-draw_mouse','1','-framerate','20','-video_size','1280x720','-i',os.environ['DISPLAY']+'+0,0']
 pulse=subprocess.run(['pactl','list','short','sources'],capture_output=True,text=True)
 if 'game.monitor' in pulse.stdout:command+=['-f','pulse','-i','game.monitor']
 command+=['-c:v','libx264','-preset','ultrafast','-crf','25','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart','gameplay-live.mp4']
 ff=subprocess.Popen(command,stdin=subprocess.PIPE);started=time.monotonic()
 def pause(ms=1600):page.wait_for_timeout(ms)
 def ev(s):return page.evaluate(s)
 def btn(t,scope='body'):page.locator(scope).get_by_role('button',name=t,exact=True).first.click()
 def close():ev('roomUI.close()')
 def label(t):
  page.evaluate("""t=>{let e=document.querySelector('#captureCaption');if(!e){e=document.createElement('div');e.id='captureCaption';e.style.cssText='position:fixed;top:3px;left:50%;transform:translateX(-50%);z-index:999999;background:#20372c;color:white;font:600 14px system-ui;padding:5px 12px;border-radius:4px;pointer-events:none';document.body.append(e)}e.textContent=t}""",t)
 def step(t,fn,hold=1800):
  a={'section':t,'second':round(time.monotonic()-started,1)}
  label(t)
  try:fn();pause(hold);a['status']='ok'
  except Exception as e:a['status']='failed';a['error']=str(e)[:400];print('STEP_FAIL',t,a['error'],flush=True)
  actions.append(a);print('STEP',json.dumps(a,ensure_ascii=False),flush=True)
 def talk(q):
  close();ev('select(-1,true)');page.locator('#say').fill(q);page.locator('#send').click();pause(250)
  page.wait_for_function('!busy',timeout=19000)
  try:page.wait_for_function('!voiceRunning && voiceQueue.length===0',timeout=12000)
  except:pass
  actions.append({'question':q,'status':page.locator('#status').text_content(),'history':ev('state.history.slice(-3)'),'voice':ev('window.lastVoice061||null')})
 def menu(t):
  ev('roomUI.open("menu");document.querySelectorAll("#menu details").forEach(d=>d.open=true)');btn(t,'#menu')
 def advance(n):ev('advance('+str(n)+')')
 try:
  step('01 · Start und Setup',lambda:None)
  step('02 · Online spielen · echte KI, ohne Ersatzantworten',lambda:(page.locator('#startOnline').click(timeout=15000),pause(900),ev('state.strictOnline060=true;save();$("volume").value=85;$("volume").dispatchEvent(new Event("input"))')))
  step('03 · Begrüßung und deutsche meSpeak-Stimmen',lambda:talk('Guten Morgen, liebe Klasse 7B!'))
  step('04 · Live-KI: Mina',lambda:talk('Mina, was bedeutet 25 Prozent?'))
  step('05 · Live-KI: Emir',lambda:talk('Emir, wie viel sind 25 Prozent von 80 Euro?'))
  step('06 · Material holen',lambda:talk('Holt bitte eure Tablets und Taschenrechner raus.'))
  step('07 · Melden und drannehmen',lambda:talk('Wer kann mir sagen, was ein Rabatt ist? Bitte meldet euch.'))
  step('08 · Klassenregeln und Beziehungen',lambda:(menu('Beziehungen, Regeln & Dienste'),page.locator('#relationsPanel input[placeholder="Neue Klassenregel"]').fill('Wir lassen einander ausreden.'),btn('Hinzufügen','#relationsPanel')))
  step('09 · Klassendienst',lambda:talk('Mina, du hast heute Tafeldienst.'))
  step('10 · Sitzplatzwechsel',lambda:talk('Mina, tausche deinen Platz mit Emir.'))
  step('11 · Zum Schülertisch',lambda:(close(),ev('select(0);creativeUI.goNear(0)')))
  step('12 · Einzelhilfe',lambda:(menu('Beim Arbeiten helfen'),pause(800),close(),ev('document.getElementById("frontBack")?.click()')))
  step('13 · Whiteboard und Beamer',lambda:(close(),page.locator('#boardRemote').click(),pause(600),btn('Whiteboard'),btn('✎ Schreiben'),page.mouse.move(350,290),page.mouse.down(),page.mouse.move(620,290,steps=10),page.mouse.move(620,350,steps=8),page.mouse.up()))
  step('14 · Präsentationsauftrag',lambda:(ev('view="front";renderRoom()'),talk('Mina, erstelle eine Präsentation über Prozentrechnung.')))
  step('15 · Schülerarbeit öffnen und zeigen',lambda:(advance(5),advance(5),advance(5),advance(5),advance(5),ev('creativeUI.openProjects()'),pause(700),ev('creativeUI.present(state.projects.find(x=>x.student===0).id,0,true)')))
  step('16 · Zweite Folie',lambda:(btn('›'),pause(1100),btn('Beamer aus ×'),close()))
  step('17 · Eigenes Arbeitsblatt importieren',lambda:(ev('creativeUI.openMaterials()'),page.locator('#materialUpload').set_input_files({'name':'Rabatt.txt','mimeType':'text/plain','buffer':b'Berechne 25 Prozent von 80 Euro und erklaere deinen Rechenweg.'})))
  step('18 · Unterrichtsablauf erstellen',lambda:(close(),ev('school058.lessons()'),page.locator('#lesson058 input[placeholder="Titel"]').fill('Rabatte im Alltag'),page.locator('#lesson058 textarea[placeholder="Lernziele"]').fill('Rabatt berechnen und erklären'),page.locator('#lesson058 textarea[placeholder="Arbeitsauftrag / Ablauf"]').first.fill('Was bedeutet 25 Prozent?'),btn('Speichern','#lesson058')))
  step('19 · Ablauf starten und Phase wechseln',lambda:(btn('Ablauf starten','#lesson058'),pause(1000),btn('Nächste Phase','#lesson058')))
  step('20 · Arbeitsblatt drucken',lambda:(close(),ev('school058.printer(state.materials[0].id)'),page.locator('#printCopies058').fill('3'),btn('Drucken','#printer058')),hold=3500)
  step('21 · Gedruckte Blätter austeilen',lambda:btn('An Klasse austeilen','#printer058'))
  step('22 · Fünf Minuten Arbeitszeit',lambda:talk('Erstellt einen Lernzettel über Prozentrechnung. Ihr habt fünf Minuten Zeit.'))
  step('23 · Abgabefrist und individuelle Ergebnisse',lambda:(advance(5),ev('creativeUI.openProjects()')))
  step('24 · Einzelarbeit korrigieren',lambda:(close(),ev('select(0);roomUI.open("work")'),page.locator('#task').fill('25 Prozent von 80 Euro'),page.locator('#makeWork').click(),page.wait_for_function('!busy',timeout=30000)))
  step('25 · Note speichern',lambda:(page.locator('#points').fill('8'),page.locator('#maxpoints').fill('10'),page.locator('#saveWork').click()))
  step('26 · PultOS: Dateien und Notizen',lambda:(close(),ev('realismUI.device(0,"Dateien")'),pause(1100),btn('Notizen','#devicePanel'),btn('Tafel abschreiben','#devicePanel')))
  step('27 · Taschenrechner',lambda:(btn('Rechner','#devicePanel'),page.locator('#devicePanel input[placeholder="z. B. 7 * 8"]').fill('7 * 8'),btn('Berechnen','#devicePanel')))
  step('28 · Quiz und Browser',lambda:(btn('Quiz','#devicePanel'),pause(900),btn('Browser','#devicePanel')))
  step('29 · LENQ spielen',lambda:(btn('LENQ','#devicePanel'),btn('LENQ aktiv nutzen','#devicePanel'),btn('Ziel treffen'),btn('Ziel treffen')))
  step('30 · Eigenes Lehrergerät und Videos',lambda:(ev('realismUI.teacher("Start")'),pause(600),btn('LENQ','#devicePanel'),btn('Videos','#devicePanel'),ev('document.querySelector(".lenqVideo")?.play().catch(()=>{})')),hold=2300)
  step('31 · Stundenplan und eigenes Modul',lambda:(ev('creativeUI.openPlan()'),btn('Automatisch erzeugen','#planPanel'),btn('+ Eigenes Modul','#planPanel'),page.locator('#planPanel input[placeholder="Modulname"]').last.fill('Projektzeit'),page.locator('#planPanel input[placeholder="Thema / Inhalt"]').last.fill('Eigene Ideen umsetzen'),btn('Plan übernehmen','#planPanel')))
  step('32 · Code-Labor',lambda:(menu('Code-Labor'),page.locator('#labCode').fill('console.log(7 * 8);'),btn('Code ausführen','#codePanel')))
  step('33 · Vogelperspektive und Third Person',lambda:(close(),ev('view="top";state.cameraView=view;renderRoom()'),pause(1500),ev('view="tp";state.cameraView=view;renderRoom()'),pause(1500),ev('view="front";state.cameraView=view;renderRoom()')))
  step('34 · Hausaufgabe erteilen',lambda:talk('Hausaufgabe: Berechnet 25 Prozent von 80 Euro bis morgen.'))
  step('35 · Nächster Schultag',lambda:(close(),ev('school059.nextDay()'),pause(600),ev('school059.homework()')))
  step('36 · Lernentwicklung und Schulwoche',lambda:(menu('Lernentwicklung'),pause(1300),menu('Schulwoche & Archiv')))
  step('37 · Gruppen bilden und Aufgaben verteilen',lambda:(close(),ev('school060.startGroup("Erstellt ein Plakat über Prozentrechnung",3,30);school060.group()'),pause(1000),advance(10)))
  step('38 · Gruppenarbeit abgeben',lambda:(ev('groupStep060(20);update();school060.group(career060().groups.at(-1).id)')))
  step('39 · Echter KI-Gruppenbeitrag',lambda:(page.locator('#groups060').get_by_role('button',name='KI-Beitrag ausarbeiten',exact=True).first.click(),pause(200),page.wait_for_function('!busy',timeout=35000)))
  step('40 · Gemeinsame Präsentation',lambda:(page.locator('#groups060').get_by_role('button',name='Gemeinsam präsentieren',exact=True).first.click(),pause(2500),btn('Beamer aus ×'),close()))
  step('41 · 90-Minuten-Klassenarbeit starten',lambda:(close(),ev('school060.startExam("Prozentrechnung","Mathematik",90,"25 % von 80 Euro | 20 Euro | 5\\n15 % von 60 Euro | 9 Euro | 5\\n50 % von 20 Euro | 10 Euro | 5\\n10 % von 60 Euro | 6 Euro | 5")'),advance(45)))
  step('42 · Prüfungsfortschritt und Einsammeln',lambda:(advance(45),ev('school060.exam(career060().exams.at(-1).id)'),page.locator('#exams060 details').first.locator('summary').click()))
  step('43 · Klassenarbeit bewerten',lambda:(page.locator('#exams060 details').first.locator('input').first.fill('5'),page.locator('#exams060 details').first.get_by_role('button',name='Bewertung speichern').click()))
  step('44 · Schülergespräch',lambda:(ev('school060.meeting()'),btn('Gespräch beginnen','#meetings060'),page.locator('#meetings060 textarea').first.fill('Was ist dir heute gut gelungen?'),btn('Sprechen','#meetings060'),page.wait_for_function('!busy',timeout=25000)))
  step('45 · Elternsprechtag',lambda:(ev('school060.meeting()'),page.locator('#meetings060 select').first.select_option(index=1),btn('Gespräch beginnen','#meetings060')))
  step('46 · Zeugniskonferenz',lambda:(ev('school060.reports()'),btn('Halbjahreskonferenz','#reports060'),page.locator('#reports060 details').first.locator('summary').click()))
  step('47 · Schuljahreswechsel',lambda:(ev('school060.reports()'),btn('Schuljahreswechsel','#reports060'),btn('Wechsel bestätigen','#reports060')))
  step('48 · Einstellungen, Mikrofon und KI-Routen',lambda:(ev('roomUI.open("settingsPanel")'),pause(900),ev('roomUI.open("ai")')))
  step('49 · Spielstände erstellen',lambda:(ev('roomUI.open("savePanel")'),page.locator('#newSaveName056').fill('Testklasse'),page.locator('#newGame').click(),pause(600),ev('roomUI.open("savePanel")')))
  step('50 · Alten Spielstand wieder laden',lambda:(page.locator('[data-load-slot]').first.click(),ev('roomUI.open("savePanel")')))
  step('51 · Klasseneditor: Klasse 13, 30 Schüler',lambda:(menu('Klasseneditor'),page.locator('#classCount').fill('30'),page.locator('#classCount').dispatch_event('change'),page.locator('#schoolLevel').select_option('13'),pause(900),btn('Klasse übernehmen','#classEditor'),close(),ev('view="front";renderRoom()')))
 except Exception as e:errors.append(str(e));print('capture issue',e,flush=True)
 finally:
  pause(1200)
  if ff.poll() is None:ff.stdin.write(b'q\n');ff.stdin.flush();ff.wait(timeout=45)
  (ROOT/'capture-log.json').write_text(json.dumps({'actions':actions,'errors':errors,'voice':ev('window.lastVoice061||null'),'history':ev('state.history'),'mode':ev('state.gameMode')},ensure_ascii=False,indent=2))
  browser.close()
print('SUCCESSFUL_UPSTREAM',sum(1 for r in audit if r.get('http')==200 and r.get('reply')),flush=True)
print('PAGE_ERRORS',json.dumps(errors),flush=True)
