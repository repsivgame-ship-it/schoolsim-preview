def patch064(s):
 def rep(a,b,n=1):
  nonlocal s
  if a not in s: raise RuntimeError('missing patch '+a[:120])
  s=s.replace(a,b,n)
 s=s.replace('v0.6.3','v0.6.4').replace('Lehrer-Simulator 0.6.3','Lehrer-Simulator 0.6.4')
 rep('artifact:offlineArtifact(i,topic,kind,t,material),source:\'Offline-Entwurf\'','artifact:state.gameMode===\'online\'?{title:topic,slides:[{title:topic,lines:[],note:\'\'}],code:\'\'}:offlineArtifact(i,topic,kind,t,material),source:state.gameMode===\'online\'?\'KI ausstehend\':\'Offline-Entwurf\'')
 rep("state.gameMode==='online'&&state.strictOnline060&&p.source==='Offline-Entwurf'&&p.aiState!=='none'","state.gameMode==='online'&&p.source!=='Online-KI'")
 rep("if(auto&&state.gameMode==='online'&&state.strictOnline060&&original.source==='Offline-Entwurf'&&original.aiState!=='none')","if(state.gameMode==='online'&&original.source!=='Online-KI')")
 rep("p.status='paused';p.aiState='none'","p.status='paused';if(state.gameMode==='offline')p.aiState='none'")
 rep("if(state.gameMode==='online'&&!p.submitted)c.append(btn('Online-KI ausarbeiten / erneut versuchen'","if(state.gameMode==='online'&&p.source!=='Online-KI')c.append(btn('Online-KI ausarbeiten / erneut versuchen'")
 rep("if(greeting063&&realismCommand(text,id))return;if(explicit063&&realismCommand(text,id))return;","if(greeting063&&state.gameMode==='offline'&&realismCommand(text,id))return;if(!greeting063&&explicit063&&realismCommand(text,id))return;")
 rep("if(!calling063&&!directQuestion063(text)","if(!greeting063&&!calling063&&!directQuestion063(text)")
 rep("else if(state.strictOnline060){status('Online-KI nicht erreichbar · keine Ersatzantwort')","else if(state.gameMode==='online'){status('Online-KI nicht erreichbar · keine Ersatzantwort')")
 rep("if(!e.message.includes('abgebrochen')&&!state.strictOnline060)","if(!e.message.includes('abgebrochen')&&state.gameMode==='offline')")
 rep("if(state.strictOnline060){showEvent('Keine KI-Antwort. Erneut versuchen.');return}","if(state.gameMode==='online'){showEvent('Keine KI-Antwort. Erneut versuchen.');return}")
 rep("const strictBox=mk('input',{type:'checkbox',id:'strictOnline060'});strictBox.checked=!!state.strictOnline060;","const strictBox=mk('input',{type:'checkbox',id:'strictOnline060'});strictBox.checked=true;strictBox.disabled=true;state.strictOnline060=true;")
 rep("applyStrict060(data);strictBox.checked=!!state.strictOnline060","applyStrict060(data);state.strictOnline060=true;strictBox.checked=true")
 rep("if(m.progress>=100&&!m.text){m.text=groupContribution060(m,g);m.source='Offline-Modell';}","if(m.progress>=100&&!m.text){if(g.mode==='online'){m.source='KI ausstehend'}else{m.text=groupContribution060(m,g);m.source='Offline-Modell'}}")
 rep("m.text=m.progress>15?groupContribution060(m,g):'';m.source='Offline-Modell';","if(g.mode==='online'){m.source=m.progress>15?'KI ausstehend':'Nicht bearbeitet'}else{m.text=m.progress>15?groupContribution060(m,g):'';m.source='Offline-Modell';}")
 rep("let text=m?mathAnswer(i,m,true):offlineWork(i,q.question);r.answers.push({question:q.question,text,source:'Offline-Modell',points:null})","let text=e.mode==='online'?'':m?mathAnswer(i,m,true):offlineWork(i,q.question);r.answers.push({question:q.question,text,source:e.mode==='online'?'KI ausstehend':'Offline-Modell',points:null})")
 rep("if(peer&&r.risk>.94&&r.answers.length&&peer.answers.length>=r.answers.length)","if(peer&&r.risk>.94&&r.answers.length&&peer.answers.length>=r.answers.length&&peer.answers[r.answers.length-1]?.text)")
 rep("const leader=team.members.find(m=>m.role==='Vortrag')||team.members[0];","if(state.gameMode==='online'&&team.members.some(m=>m.source!=='Online-KI')){showEvent('KI-Gruppenbeiträge fehlen noch. Keine Offline-Folien.');return}const leader=team.members.find(m=>m.role==='Vortrag')||team.members[0];")
 rep("p?p.artifact.slides.flatMap(s=>s.lines).slice(0,3).join('\\n'):offlineWork(id,state.topic)","p&&(state.gameMode==='offline'||p.source==='Online-KI')?p.artifact.slides.flatMap(s=>s.lines).slice(0,3).join('\\n'):state.gameMode==='online'?'':offlineWork(id,state.topic)")
 rep("state.boardNotes=(state.boardNotes+'\\n'+answer).trim().slice(-350);","if(!answer&&state.gameMode==='online'){boardAnswer064(id,t);return true}state.boardNotes=(state.boardNotes+'\\n'+answer).trim().slice(-350);")
 rep("if(!source||!source.startsWith('Online-KI'))t=ageSlang(i,t,whisper);","if(state.gameMode==='online'&&(!source||!source.startsWith('Online-KI'))){if(!whisper)reaction064(i);return}if(!source||!source.startsWith('Online-KI'))t=ageSlang(i,t,whisper);")
 rep("let usable=order.filter(i=>health[i].until<Date.now());if(!usable.length)usable=order.slice();","let usable=order.filter(i=>health[i].until<Date.now());if(!usable.length)throw Error('Alle Online-Routen im Cooldown. Bitte erneut versuchen.');")
 rep("budget=fast?9500:24000,perRoute=fast?4200:8500","budget=proxy?56000:31000,perRoute=10500")
 rep("fast?300:600","fast?350:1000")
 rep("fast?650:1500","650")
 rep("detail.includes('429')?90000:15000","detail.includes('429')?90000:2500")
 # Independent background route race; same endpoints and validation, every eligible route.
 a=s.index(' async function pumpProjectQueue(){');b=s.index('\n setInterval(()=>{if(projectJob',a)
 s=s[:a]+r"""
 async function pumpProjectQueue(){if(state.gameMode!=='online'||$('audioStart')||busy||document.hidden||state.completed||projectJob)return;const p=state.projects.find(x=>x.source!=='Online-KI'&&(x.aiState==='queued'||x.aiState==='running'));if(!p){pumpOther064();return}const owner=state;projectJob=new AbortController();projectJobState=owner;const controller=projectJob;p.aiState='running';paintProject(p);save();try{const result=await requestAll064(queueMessages(p),v=>{const a=safeArtifact(JSON.parse(v.slice(v.indexOf('{'),v.lastIndexOf('}')+1)));if(!a.slides.some(sl=>sl.lines.some(t=>t.trim().length>4)))throw Error('Leere Folien');return a},controller.signal);if(state===owner&&state.projects.includes(p)&&state.gameMode==='online'){p.artifact=result.value;p.source='Online-KI';p.provider=result.provider;p.aiState='done'}}catch(e){if(state===owner)p.aiState=controller.signal.aborted?'queued':'failed'}finally{if(state===owner){paintProject(p);save();if(state.selected===p.student&&p.aiState==='done')showEvent(profiles[p.student][0]+' hat KI-Inhalte erstellt.')}if(projectJob===controller){projectJob=null;projectJobState=null}}}
""" +s[b:]
 # Old prepared preview text must never be shown in online exam or group views.
 rep("box.append(mk('p',{},m.text||'Kein Ergebnis'),note(m.source||'Nicht bearbeitet'));","box.append(mk('p',{},state.gameMode==='online'&&m.source!=='Online-KI'?'KI-Beitrag liegt noch nicht vor.':m.text||'Kein Ergebnis'),note(m.source||'Nicht bearbeitet'));")
 rep("mk('p',{},a?a.text:'Nicht bearbeitet')","mk('p',{},a?(state.gameMode==='online'&&a.source!=='Online-KI'?'KI-Antwort liegt noch nicht vor.':a.text):'Nicht bearbeitet')")
 rep("points.disabled=!a;","points.disabled=!a||(state.gameMode==='online'&&a.source!=='Online-KI');")
 rep("btn('Bewertung speichern',()=>{let sum=0;","btn('Bewertung speichern',()=>{if(state.gameMode==='online'&&r.answers.some(a=>a.source!=='Online-KI')){showEvent('Zuerst die echte KI-Arbeit abrufen.');return}let sum=0;")
 rep("if(r.answer)box.append(mk('p',{},r.answer),note('Quelle: '+r.source));","if(r.answer&&(state.gameMode==='offline'||r.source==='Online-KI'))box.append(mk('p',{},r.answer),note('Quelle: '+r.source));")
 rep("if(h.mode==='online'&&!r.answer)","if(h.mode==='online'&&r.source!=='Online-KI')")
 s=s.replace('Bei Online-Ausfällen kann die Simulation übernehmen.','Bei Online-Ausfällen werden alle verfügbaren Online-Routen versucht. Keine Offline-Ersatzantworten.').replace('Offline-Entwurf bleibt gekennzeichnet.','Keine Ersatzarbeit wurde erzeugt.')
 inject=r"""
 // Strict content generation: visual simulation is independent of AI text.
 async function requestAll064(messages,validate=x=>x,parent){
   const proxy=location.protocol!=='file:'&&window.__proxy===true;
   let order=proxy?[2,1,6,7,3,8,5,10,0,9,4,11]:[1,8,4,2,5,11];
   if(order.includes(lastRoute))order=[lastRoute,...order.filter(i=>i!==lastRoute)];
   order=order.filter(i=>health[i].until<Date.now());if(!order.length)throw Error('Online-Routen im Cooldown');
   return new Promise((resolve,reject)=>{let next=0,pending=0,done=false;const controllers=new Set();let timer;
    function finish(err,val){if(done)return;done=true;clearInterval(timer);parent?.removeEventListener('abort',cancel);for(const c of controllers)c.abort();err?reject(err):resolve(val)}
    function cancel(){finish(Error('abgebrochen'))}
    if(parent?.aborted)return cancel();parent?.addEventListener('abort',cancel,{once:true});
    function launch(){if(done||pending>=3||next>=order.length)return;const i=order[next++],c=new AbortController();controllers.add(c);pending++;const limit=setTimeout(()=>c.abort(),10500);
      request(routes[i],messages,c.signal,1100).then(r=>{if(done||c.signal.aborted)return;const value=validate(r.text);health[i]={status:'OK · KI-Werkstatt',until:0};lastRoute=i;finish(null,{value,provider:routes[i][0]+' / '+r.model})}).catch(e=>{if(!done)health[i]={status:String(e.message).slice(0,100),until:Date.now()+(String(e.message).includes('429')?90000:2500)}}).finally(()=>{clearTimeout(limit);pending--;controllers.delete(c);if(!done){if(next<order.length)launch();else if(!pending)finish(Error('Alle verfügbaren Online-Routen ohne gültiges Ergebnis.'))}})}
    launch();timer=setInterval(launch,650);
   })
 }
 let otherBusy064=false,reactions064=[];
 function reaction064(i){const last=state.history.filter(m=>m.role==='Du').at(-1);if(!last||reactions064.some(q=>q.owner===state&&q.i===i))return;reactions064.push({owner:state,i,day:state.day,minute:state.minute,text:last.text,event:$('sceneEvent').textContent});if(reactions064.length>5)reactions064.shift()}
 async function boardAnswer064(i,t){const owner=state;try{const r=await requestAll064([{role:'system',content:'Du bist '+profiles[i][0]+', '+schoolContext(state.schoolLevel)+'. Schreibe nur eine kurze eigene Antwort für die Tafel. Kein Dialog.'},{role:'user',content:t+'\nThema: '+state.topic+'\nTafel: '+state.boardNotes}]);if(state!==owner)return;state.boardNotes=(state.boardNotes+'\n'+r.value.slice(0,300)).trim().slice(-350);$('boardNotes').value=state.boardNotes;view='board';update();audioFX('chalk')}catch(e){showEvent('Keine KI-Tafelantwort verfügbar. Erneut versuchen.')}} 
 async function pumpOther064(){if(otherBusy064||busy||state.gameMode!=='online')return;const owner=state;let messages,commit,fail;
  while(reactions064.length&&(!presentIds().includes(reactions064[0].i)||reactions064[0].owner!==state||reactions064[0].day!==state.day||state.minute-reactions064[0].minute>8))reactions064.shift();
  const reaction=reactions064.shift();
  if(reaction){const i=reaction.i,p=realPersonal(i);messages=[{role:'system',content:'Du bist '+profiles[i][0]+', '+schoolContext(state.schoolLevel)+'. Persönlichkeit '+profiles[i][1]+'. Sympathie '+p.like+', Respekt '+p.respect+'. Antworte nur kurz als diese Person auf die konkrete Anweisung. Keine erfundenen Aktionen. Maximal 10 Wörter.'},{role:'user',content:reaction.text+'\nTatsächliche Spielsituation: '+reaction.event+'\nVergessenes Material: '+p.forgotten.map(k=>materialNames[k]).join(', ')}];commit=r=>{if(presentIds().includes(i)&&state.day===reaction.day&&state.minute-reaction.minute<=8)studentLine(i,r.value.slice(0,160),false,'Online-KI · '+r.provider)};fail=()=>{}}
  else {outer:for(const g of career060().groups){if(g.mode!=='online')continue;for(const team of g.teams)for(const m of team.members){if(m.source!=='KI ausstehend')continue;messages=[{role:'system',content:'Du bist '+profiles[m.student][0]+', '+schoolContext(state.schoolLevel)+'. Gruppenrolle '+m.role+'. Arbeitsstand '+Math.round(m.progress)+' %. Gib nur deinen individuellen, konkreten Beitrag, 1–3 kurze Sätze.'},{role:'user',content:g.task}];commit=r=>{m.text=r.value.slice(0,3000);m.source='Online-KI';m.provider=r.provider};fail=()=>m.source='KI fehlgeschlagen';break outer}}
   if(!messages){outer:for(const e of career060().exams){if(e.mode!=='online'||e.status==='running')continue;for(const r of e.results){if(!r.answers.some(a=>a.source==='KI ausstehend'))continue;messages=[{role:'system',content:'Du bist '+profiles[r.student][0]+', '+schoolContext(state.schoolLevel)+'. Wissensstand '+Math.round(knowledge059(r.student,e.subject).score)+'/100. Löse als Schüler genau '+r.answers.length+' Aufgaben mit individuellen Fehlern. JSON {"answers":["..."]}, in Reihenfolge, jede Antwort nicht leer.'},{role:'user',content:r.answers.map(a=>a.question).join('\n')}];commit=x=>{r.answers.forEach((a,i)=>{a.text=x.value[i].slice(0,4000);a.source='Online-KI';a.provider=x.provider})};fail=()=>r.answers.forEach(a=>{if(a.source==='KI ausstehend')a.source='KI fehlgeschlagen'});break outer}}}
   if(!messages){outer:for(const h of state.homeworks059){if(h.mode!=='online'||h.due>state.day)continue;for(const r of h.results){if(r.answer||r.source==='KI fehlgeschlagen'||!['done','partial'].includes(r.status))continue;messages=[{role:'system',content:'Du bist '+profiles[r.student][0]+', '+schoolContext(state.schoolLevel)+'. Arbeitsstand '+r.completion+' %. Schreibe nur deinen tatsächlich bearbeiteten Teil der Hausaufgabe, altersgerecht und mit möglichen Fehlern.'},{role:'user',content:h.text+'\n'+h.materialText}];commit=x=>{r.answer=x.value.slice(0,6000);r.source='Online-KI';r.provider=x.provider};fail=()=>r.source='KI fehlgeschlagen';break outer}}}}
  if(!messages)return;otherBusy064=true;
  try{const json=messages[0].content.includes('JSON {"answers"');const count=json?+messages[0].content.match(/genau (\d+) Aufgaben/)[1]:0;const r=await requestAll064(messages,v=>{if(!json){if(!v.trim())throw Error('Leere Antwort');return v}const a=JSON.parse(v.slice(v.indexOf('{'),v.lastIndexOf('}')+1));if(!Array.isArray(a.answers)||a.answers.length!==count||!a.answers.every(t=>typeof t==='string'&&t.trim()))throw Error('Ungültige Arbeit');return a.answers});if(state===owner&&state.gameMode==='online'){commit(r);save()}}catch(e){if(state===owner){fail();save()}}finally{otherBusy064=false}
 }
 window.strictRouter064={requestAll:requestAll064};
"""
 # Function declarations are hoisted; initialization happens before timers fire.
 rep("</script></body></html>",inject+"\n</script></body></html>")
 return s
