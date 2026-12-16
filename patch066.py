from patch065 import patch065
from pathlib import Path
def patch066(s):
 s=patch065(s)
 s=s.replace('v0.6.5','v0.6.6').replace('(now-w.start)/1650','(now-w.start)/4300')
 s=s.replace("async function pumpProjectQueue(){","async function pumpProjectQueue(){",1)
 old="try{const result=await requestAll064(queueMessages(p),"
 assert old in s
 s=s.replace(old,"try{if(window.v066)await window.v066.projectAssist(p);const result=await requestAll064(queueMessages(p),",1)
 old="Textmaterial: '+p.material.slice(0,1800)}]}"
 assert old in s
 s=s.replace(old,"Textmaterial: '+p.material.slice(0,1800)+(window.v066?.artifactContext(p)||'')}]}",1)
 old="p.source='Online-KI';p.provider=result.provider;p.aiState='done'"
 assert old in s
 s=s.replace(old,"p.source='Online-KI';p.provider=result.provider;p.aiState='done';if(p.aiHelp066)p.helpEvidence066=true",1)
 s=s.replace("const p=realPersonal(i);p.progress=0;if(!p.forgotten","a.subject066=state.subject;const p=realPersonal(i);p.progress=0;if(!p.forgotten",1)
 # Film instructions are tied to the actual subject, not a hard-coded history lesson.
 s=s.replace('Sie haben vor dieser Stunde keinerlei Unterrichtswissen zum Thema Zweiter Weltkrieg, arbeiten jetzt erstmals mit dem bereitgestellten historischen Material.','Nutze den tatsächlichen Unterrichtsstand und die Erinnerungen der Gruppenmitglieder. Arbeitet mit dem bereitgestellten Material.')
 s=s.replace("'Schülerrollen: '+names","'Schülerrollen: '+names")
 s=s.replace("'\\nGebt einen selbst formulierten, einfachen historischen Überblick.'","'\\nGebt einen selbst formulierten, einfachen Überblick zum Auftrag. Persönliche Erinnerungen: '+JSON.stringify(t.members.map(m=>window.v066?.recalls(m.student,g.subject,g.topic)||[]))")
 s=s.replace("</script></body></html>",Path('extension066.js').read_text()+"\n</script></body></html>")
 return s
