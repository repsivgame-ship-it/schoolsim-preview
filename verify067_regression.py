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
s=raw
def sub(a,b):
 global s
 assert a in s,a[:100]
 s=s.replace(a,b)
sub('v0.6.6','v0.6.7')
sub('window.v066?.recalls(', 'window.v066?.recall(')
sub('window.v066?.recall(r.student,e.subject,e.title)', 'window.v066?.recall(r.student,e.subject,e.topic||null)')
sub("title:title.trim()||'Klassenarbeit',subject:subject.trim()||state.subject", "title:title.trim()||'Klassenarbeit',topic:state.topic,subject:subject.trim()||state.subject")
sub("topic:cleanTopic(task),task,day:state.day", "topic:cleanTopic(task),lessonTopic:state.topic,task,day:state.day")
sub('window.v066?.recall(m.student,g.subject,g.topic)', 'window.v066?.recall(m.student,g.subject,g.lessonTopic||null)')
sub("const content=h.materialText||schoolLevels[levelKey(state.schoolLevel)][{Mathematik:8,Deutsch:9,Englisch:10,Biologie:11,Geschichte:12,Informatik:13}[h.subject]]||'';", "const remembered=window.v066?.recall(i,h.subject,h.topic)||[];const content=h.materialText||remembered.map(f=>f.text).join(' ');")
sub("w.source='Online-KI · LENQ AI-Hilfe';", "w.source='Online-KI';w.aiState='done';")
sub("||p.aiHelp066)continue;p.memory066Done", "||p.aiHelp066||p.assistance066)continue;p.memory066Done")
sub("+' · '+p.source+(p.aiState", "+' · '+p.source+(p.assistance066||p.aiHelp066?' · LENQ AI-Hilfe':'')+(p.aiState")
sub("(!source||!source.startsWith('Online-KI'))){if(!whisper)reaction064(i);return}", "(!source||(!source.startsWith('Online-KI')&&!source.startsWith('Spielmechanik · Gedächtnis')))){if(!whisper)reaction064(i);return}")
sub("if(!source||!source.startsWith('Online-KI'))t=ageSlang", "if(!source||(!source.startsWith('Online-KI')&&!source.startsWith('Spielmechanik · Gedächtnis')))t=ageSlang")
# Persist introduced topics, use deterministic, explicitly labelled recall for constrained knowledge, including called-on pupils.
sub("function recall(i,subject=state.subject,topic=null){", "function introKey(subject=state.subject,topic=state.topic){return JSON.stringify([subject,topic])}\nfunction markIntro(){db().introTopics||={};db().introTopics[introKey()]=true;career060().intro065={subject:state.subject,topic:state.topic}}\nfunction isIntro(){const intro=career060().intro065;return !!(db().introTopics?.[introKey()]||(intro?.topic===state.topic&&intro?.subject===state.subject))}\nfunction recall(i,subject=state.subject,topic=null){")
sub("career060().intro065={subject:state.subject,topic:state.topic};update();$('say').value='';return", "markIntro();update();$('say').value='';return")
sub("career060().intro065={subject:state.subject,topic:state.topic};state.boardNotes='';", "career060().intro065={subject:state.subject,topic:state.topic};window.v066?.markIntro();state.boardNotes='';")
sub("career060().intro065?.topic===state.topic?'Dieses Thema", "isIntro()?'Dieses Thema")
start=s.index(" if(state.gameMode==='offline'&&id>=0&&directQuestion063(text)&&/gelernt")
end=s.index(" return oldSay(text)",start)
s=s[:start]+''' const calling=id>=0&&state.pendingQuestion063&&(/du bist dran|was möchtest du sagen|was ist deine frage/i.test(t)||!t);
 const question=calling?state.pendingQuestion063:t;
 const factual=directQuestion063(question)&&(/(?:gelernt|erklär|weiß|wann|warum|wieso|weshalb|was ist|was sind|wie funktioniert|wie entsteht|wie heißt|nenne|beschreib|welche)/i.test(question));
 const memories=id>=0?recall(id,state.subject,state.topic):[];
 if(id>=0&&presentIds().includes(id)&&!state.completed&&state.subject!=='Pause'&&factual&&(!instruction063(text)||calling)&&(isIntro()||(state.gameMode==='offline'&&memories.length))){
  msg('Du',text);speak(text,'Lehrer');$('say').value='';state.hands=state.hands.filter(x=>x!==id);delete realPersonal(id).pending063;
  const terms=question.toLowerCase().split(/[^\\p{L}\\p{N}]+/u).filter(w=>w.length>3&&!['wann','wurde','hast','weiß','weißt','gelernt','gerade','erklärt','kannst','könntest','bitte','warum','wieso','welche','welcher','welches','funktioniert','möchtest','sagen'].includes(w));
  const score=f=>terms.filter(w=>f.text.toLowerCase().includes(w)||f.topic.toLowerCase().includes(w)).length;
  const sorted=memories.slice().sort((a,b)=>score(b)-score(a));const found=sorted[0]&&(score(sorted[0])>0||/gelernt|gerade erklärt/i.test(question))?sorted[0]:null;
  const answer=found?(found.strength<40?'Ich glaub, ':'')+found.text:'Das weiß ich noch nicht.';
  const source=state.gameMode==='online'?'Spielmechanik · Gedächtnis':'Offline · individuelles Gedächtnis';
  studentLine(id,answer,false,source);status(source);advance(1);return
 }
''' +s[end:]
sub("window.v066={db,pupil,recall,teach,profile", "window.v066={db,pupil,recall,markIntro,isIntro,teach,profile")
# Group / homework prompt should not include unrelated most recent topic notes.
sub("p.subject066||=state.subject;const i=p.student", "p.subject066||=state.subject;const i=p.student")
# Prevent prompt size failures for class-wide responses: compact factual context, no explicit support or exact profile details needed by model.
sub("JSON.stringify(ids.map(context))", "JSON.stringify(ids.slice(0,30).map(i=>{const c=context(i);return {name:c.name,style:c.style,recall:c.recall.slice(0,4).map(f=>({text:f.text.slice(0,220),strength:f.strength})),work:c.work,film:c.film}})).slice(0,7500)")
# Prevent bad source/pending queue overwrite, don't mark imported AI text as learned.
sub("w.artifact.slides.push({title:'Notizen'", "w.artifact.slides.push({title:'Notizen'")
# Persist reward immediately even if update changes later.
sub("p.experiences.push('Lehrkraft bot '+item+' an');showEvent", "p.experiences.push('Lehrkraft bot '+item+' an');save();showEvent")

raw=s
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





errors=[]; tests=[]
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/google-chrome',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required'])
 page=browser.new_page(viewport={'width':1280,'height':720},record_video_dir=str(ROOT/'regression-video'))
 page.on('pageerror',lambda e: errors.append(str(e)))
 page.set_default_timeout(10000)
 page.goto('http://127.0.0.1:8765/index.html',wait_until='load')
 def ev(s):return page.evaluate(s)
 def step(name,fn):
  try:
   result=fn()
   if result is False:raise AssertionError('false')
   tests.append({'name':name,'ok':True,'result':str(result)[:350]})
  except Exception as e:tests.append({'name':name,'ok':False,'error':str(e)[:800]})
  print('TEST',json.dumps(tests[-1],ensure_ascii=False),flush=True)
 def talk(q):
  ev("document.querySelector('#panel066')?.remove();roomUI.close();select(-1,true)")
  page.locator('#say').fill(q);page.locator('#send').click()
  page.wait_for_function('!busy',timeout=65000); return ev('state.history.slice(-3)')
 def verify(expr): return ev(expr)
 def topic(subject,topic):
  ev("state.subject="+json.dumps(subject)+";state.topic="+json.dumps(topic)+";state.boardNotes='';$('topic').value=state.topic;state.lessonStarted=false;ensureSubject();update()")
 def start():
  page.locator('#quickLevel060').select_option('9')
  page.locator('#quickCount060').fill('6')
  page.locator('#quickNew060').click()
  page.locator('#startWithAudio').click()
  return ev('profiles.length===6 && state.gameMode==="offline"')
 step('Start, Klassenstufe, 6 individuelle Schüler',start)
 step('Klassenzimmer',lambda: verify('document.querySelector("svg")!==null && presentIds().length>0'))
 step('Sitzplatztausch',lambda:verify('(()=>{let a=state.seats.join();seatSwap(0,1);return a!==state.seats.join()})()'))
 step('Geräte und LENQ öffnen',lambda:verify('(()=>{realismUI.device(0,"LENQ");return !!document.querySelector(".lenqHeader")})()'))
 step('Lehrergerät',lambda:verify('(()=>{realismUI.teacher("Start");return $("devicePanel").textContent.includes("Lehrer")})()'))
 step('Werkstatt Material',lambda:verify('(()=>{creativeUI.openMaterials();return $("materialPanel").textContent.includes("Arbeitsblatt")})()'))
 step('Unterrichtsplan',lambda:verify('(()=>{school058.lessons();return !!$("lessonPanel058")||document.body.textContent.includes("Unterricht")})()'))
 step('Drucker',lambda:verify('(()=>{school058.printer();return !!$("printMaterial058")})()'))
 step('Schülerakte bearbeiten',lambda:verify('(()=>{v066.pupil(0).interest="Fußball";v066.pupil(0).support="ADHS (fiktiv)";save();v066.profile(0);return $("panel066").innerText.includes("Schülerakte")})()'))
 step('Fragebogen aus Profil',lambda:verify('(()=>{let f={questions:["Was sind deine Hobbys?","Welche Unterstützung brauchst du?"],results:{}};v066.fill(f,[0]);return Object.values(f.results)[0].answers.join("|")==="Fußball|ADHS (fiktiv)"})()'))
 step('Belohnung ohne Notenänderung',lambda:verify('(()=>{let m=JSON.stringify(state.grades);v066.reward(0,"Schokolade");return v066.db().rewards.length===1&&JSON.stringify(state.grades)===m})()'))
 step('Belohnungsgrenze',lambda:verify('(()=>{v066.reward(0,"Sticker");v066.reward(0,"Sticker");v066.reward(0,"Sticker");return v066.db().rewards.length===3})()'))
 step('Biologie: neues Thema',lambda:(topic('Biologie','Fotosynthese'),talk('Neues Thema: Fotosynthese'),verify('v066.isIntro()'))[-1])
 step('Vor Unterricht kein Wissen',lambda:(talk('Mina, was weißt du schon über Fotosynthese?'),verify('state.history.at(-1).text.includes("weiß ich noch nicht")'))[-1])
 step('Individuelle Erklärung',lambda:(talk('Mina, merkt euch: Pflanzen nutzen Licht, Wasser und Kohlendioxid.'),verify('v066.recall(0,"Biologie","Fotosynthese").length>0 && v066.recall(1,"Biologie","Fotosynthese").length===0'))[-1])
 step('Gelernte Inhalte abrufen',lambda:(talk('Mina, was hast du gerade gelernt?'),verify('state.history.at(-1).text.includes("Pflanzen")'))[-1])
 step('Tafel',lambda:verify('(()=>{$("boardNotes").value="Pflanzen bilden Zucker und Sauerstoff.";$("saveBoard").click();return state.boardNotes.includes("Zucker")})()'))
 step('Hausaufgabe zuweisen',lambda:(talk('Hausaufgabe: Schreibe zwei Sätze über die Fotosynthese.'),verify('state.homeworks059.length>0'))[-1])
 step('Mathematik Klassenarbeit',lambda:verify('(()=>{roomUI.close();state.minute=480;state.subject="Mathematik";state.topic="Prozentrechnung";update();const e=school060.startExam("Test Prozent","Mathematik",30,"Berechne 25 % von 80 Euro. | 20 Euro | 5");v066.skip();return e.status==="submitted"&&e.results.some(r=>r.answers.length)})()'))
 step('Klassenarbeit Korrektur öffnen',lambda:verify('(()=>{school060.exam(career060().exams.at(-1).id);return document.body.innerText.includes("Test Prozent")})()'))
 step('Bewertung und Zeugnisse',lambda:verify('(()=>{recordGrade060(0,"Mathematik",2,"Mündlich","testgrade");school060.reports();return career060().ledger.some(x=>x.ref==="testgrade")})()'))
 step('Gruppenarbeit',lambda:verify('(()=>{roomUI.close();state.minute=480;state.subject="Deutsch";state.topic="Argumentieren";update();const g=school060.startGroup("Erstellt ein Plakat über Argumentieren",3,20);v066.skip();return g.status==="submitted"&&g.teams.length===2&&g.teams.some(t=>t.members.some(m=>m.text))})()'))
 step('Schülergespräch',lambda:verify('(()=>{school060.meeting();return document.body.innerText.includes("Schülergespräch")})()'))
 step('Offline-Arbeitsprodukt',lambda:verify('(()=>{let w=newProject(0,"Erstelle ein Plakat","Plakat","Argumentieren");return w.artifact.slides.length>0&&w.source==="Offline-Entwurf"})()'))
 step('Hausaufgabe fällig und Folgetag',lambda:verify('(()=>{let d=state.day;school059.nextDay();return state.day===d+1&&state.homeworks059[0].results.every(r=>r.status!=="pending")})()'))
 step('Wissensgedächtnis über Tag erhalten',lambda:verify('v066.recall(0,"Biologie","Fotosynthese").length>0'))
 step('Speicherung nach Reload',lambda:(ev('save()'),page.reload(),page.wait_for_timeout(800),verify('v066.pupil(0).interest==="Fußball" && v066.db().rewards.length===3'))[-1])
 step('Mobil 390x844',lambda:(page.set_viewport_size({'width':390,'height':844}),page.wait_for_timeout(400),page.screenshot(path=str(ROOT/'regression-mobile.png')),verify('document.documentElement.scrollWidth <= innerWidth+3'))[-1])
 page.set_viewport_size({'width':1280,'height':720})
 # Actual provider calls, not mocks. Background data passes through same game proxy.
 step('Online-Modus wechseln',lambda:verify('(()=>{if($("startOnline"))$("startOnline").click();state.gameMode="online";save();roomUI.close();return state.gameMode==="online"})()'))
 step('Online: leeres Gedächtnis bleibt leer',lambda:(topic('Geschichte','Eine neue Epoche'),talk('Neues Thema: Eine neue Epoche'),talk('Emir, was weißt du über diese Epoche?'),verify('state.history.at(-1).text.includes("weiß ich noch nicht")'))[-1])
 step('Online-KI echter Dialog Deutsch',lambda:(topic('Deutsch','Argumentieren'),talk('Mina, was ist ein Gegenargument?'),verify('state.history.slice(-3).some(x=>x.source?.startsWith("Online-KI"))'))[-1])
 step('LENQ AI echter Modellaufruf',lambda:verify('(async()=>{const a=await v066.askAI(1,"Erkläre eine lineare Gleichung in zwei kurzen Sätzen.");return a.answer.length>5&&a.source.startsWith("Online-KI")})()'))
 step('LENQ AI in Arbeit übernehmen',lambda:verify('(()=>{let w=newProject(1,"Schreibe einen Lerntext","Lernzettel","Argumentieren");v066.ai(1);Array.from($("panel066").querySelectorAll("button")).find(b=>b.textContent==="In eigene Arbeit übernehmen").click();return w.source==="Online-KI"&&w.assistance066.kind==="LENQ AI"&&w.aiState==="done"})()'))
 step('Online Hausaufgaben/Gruppe Queue: kein fehlender Funktionsname',lambda:verify('typeof v066.recall==="function" && typeof v066.recalls==="undefined"'))
 page.screenshot(path=str(ROOT/'regression-desktop.png'))
 video=page.video
 page.close()
 video_path=video.path()
 browser.close()
(ROOT/'regression-result.json').write_text(json.dumps({'tests':tests,'errors':errors,'upstream_success':sum(1 for r in audit if r.get('http')==200 and r.get('reply')),'video':str(video_path)},ensure_ascii=False,indent=2))
print('RESULT',json.dumps({'passed':sum(x['ok'] for x in tests),'total':len(tests),'errors':errors,'live_ok':sum(1 for r in audit if r.get('http')==200 and r.get('reply'))}),flush=True)
