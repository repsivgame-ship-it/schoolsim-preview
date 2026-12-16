from patch064 import patch064
from pathlib import Path
def patch065(s):
 s=patch064(s)
 def rep(a,b,n=1):
  nonlocal s
  if a not in s: raise RuntimeError('missing '+a[:120])
  s=s.replace(a,b,n)
 s=s.replace('v0.6.4','v0.6.5')
 s=s.replace("const oldMsg=msg;msg=function(role,text){oldMsg(role,text);","const oldMsg=msg;msg=function(role,text,source){oldMsg(role,text,source);")
 s=s.replace("' Lernstand: '+schoolLevels[k].slice(1,7).join(', ')+'.'","' Lernstand: '+schoolLevels[k].slice(1,7).join(', ')+'.'+(typeof state!=='undefined'&&state.career060?.intro065?.topic===state.topic?' WICHTIG: Thema im Unterricht neu. Vor der ersten Tafelanschrift keinerlei Fachwissen. Behaupte nicht, es bereits im Unterricht gelernt zu haben. Nachher nur Unterrichtsmaterial und besprochene Inhalte verwenden.':'')")
 rep("return {title:a.title.slice(0,150),slides,code:","return {title:a.title.slice(0,150),style:['schulheft','minimal','bunt','zeitung','skizze','klassisch','collage'].includes(a.style)?a.style:'klassisch',slides,code:")
 rep("Gib ausschließlich JSON mit title, slides (Array aus title, lines als String-Array, note als gesprochener Text)","Wähle individuell ein passendes Layout (style: schulheft, minimal, bunt, zeitung, skizze, klassisch, collage). Befolge ausdrückliche Gestaltungsanweisungen. Gib ausschließlich JSON mit title, style, slides (Array aus title, lines als String-Array, note als gesprochener Text)")
 rep("p.artifact=result.value;p.source='Online-KI';","p.artifact=result.value;if(/handschrift|mit der hand|ins heft/i.test(p.instruction))p.artifact.style='schulheft';p.source='Online-KI';")
 rep("if(state===owner)p.aiState=controller.signal.aborted?'queued':'failed'","if(state===owner){p.aiState=controller.signal.aborted?'queued':'failed';if(!controller.signal.aborted&&window.v065LastResort?.()){p.artifact=offlineArtifact(p.student,p.topic,p.kind,p.instruction,p.material);p.source='Vorgefertigter letzter Ausweg';p.aiState='done'}}")
 # Avoid trying to regenerate a fallback product forever.
 rep("x.source!=='Online-KI'&&(x.aiState==='queued'||x.aiState==='running')","x.source!=='Online-KI'&&(x.aiState==='queued'||x.aiState==='running')")
 # Display the last resort product only with its provenance.
 s=s.replace("state.gameMode==='online'&&p.source!=='Online-KI'","state.gameMode==='online'&&p.source!=='Online-KI'&&p.source!=='Vorgefertigter letzter Ausweg'")
 s=s.replace("state.gameMode==='online'&&original.source!=='Online-KI'","state.gameMode==='online'&&original.source!=='Online-KI'&&original.source!=='Vorgefertigter letzter Ausweg'")
 rep("slide.append(mk('small',{},p.kind+' · '+(index+1)+'/'+p.artifact.slides.length)","slide.dataset.style=/handschrift|mit der hand|ins heft/i.test(p.instruction)?'schulheft':p.artifact.style||'klassisch';slide.append(mk('small',{},p.kind+' · '+(index+1)+'/'+p.artifact.slides.length)")
 rep("['Präsentation','Lernzettel','Plakat','Arbeitsblatt','Kreativarbeit','Code'].forEach","['Präsentation','Lernzettel','Plakat','Arbeitsblatt','Kreativarbeit','Code','Zeitungsartikel','Tagebucheintrag','Interview','Comic','Mindmap','Zeitleiste','Podcast-Skript','Brief','Versuchsprotokoll','Handschriftliches Heft'].forEach")
 rep("function projectKind(t){return /präsentation","function projectKind(t){const types=[[/zeitungsartikel|zeitungsbericht/i,'Zeitungsartikel'],[/tagebuch/i,'Tagebucheintrag'],[/interview/i,'Interview'],[/comic/i,'Comic'],[/mindmap/i,'Mindmap'],[/zeitstrahl|zeitleiste/i,'Zeitleiste'],[/podcast/i,'Podcast-Skript'],[/brief/i,'Brief'],[/versuchsprotokoll/i,'Versuchsprotokoll'],[/handschrift|ins heft/i,'Handschriftliches Heft']];for(const [r,k] of types)if(r.test(t))return k;return /präsentation")
 rep("|gedicht|modell|projekt)/i.test(t);if(create)","|gedicht|modell|projekt|zeitungsartikel|zeitungsbericht|tagebuch|interview|comic|mindmap|zeitstrahl|zeitleiste|podcast|brief|versuchsprotokoll|handschrift|ins heft)/i.test(t);if(create)")
 rep("else if(state.gameMode==='online'){status('Online-KI nicht erreichbar · keine Ersatzantwort');showEvent('Keine KI-Antwort. Erneut versuchen.');}","else if(state.gameMode==='online'){if(window.v065LastResort?.()){status('Alle Online-Routen fehlgeschlagen · letzter Ausweg');fallbackOrigin063='Vorgefertigter letzter Ausweg';try{offlineTalk(responseText063,id)}finally{fallbackOrigin063=''}advance(1)}else{status('Online-KI nicht erreichbar · keine Ersatzantwort');showEvent('Keine KI-Antwort. Erneut versuchen.');}}")
 rep("if(state.gameMode==='online'&&(!source||!source.startsWith('Online-KI'))){if(!whisper)reaction064(i);return}","if(state.gameMode==='online'&&fallbackOrigin063!=='Vorgefertigter letzter Ausweg'&&(!source||!source.startsWith('Online-KI'))){if(!whisper)reaction064(i);return}if(fallbackOrigin063==='Vorgefertigter letzter Ausweg')source=fallbackOrigin063;")
 rep("msg(r.name,r.text,'Online-KI · '+(routes[lastRoute]?.[0]||'Modell'))","msg(r.name,r.text,'Online-KI · '+(window.v065RouteLabel?.()||routes[lastRoute]?.[0]||'Modell'))")
 # Source data for video projects stays in career060, which is already serialized.
 # No hard-coded WWII facts, only teacher-provided material.
 rep("const reaction=reactions064.shift();","const reaction=reactions064.shift();")
 # Prevent original group writer from overwriting film contributions.
 rep("if(g.mode!=='online')continue;for(const team of g.teams)","if(g.mode!=='online'||g.video065)continue;for(const team of g.teams)")
 # New group film mode is explicit; regular group panel still works.
 rep("</script></body></html>",Path('extension065.js').read_text()+"\n</script></body></html>")
 return s
