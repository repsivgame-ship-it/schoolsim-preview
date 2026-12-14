const test=require('node:test');const assert=require('node:assert/strict');const fs=require('node:fs');const vm=require('node:vm');
const source=fs.readFileSync(__dirname+'/index.html','utf8');
const levelCode=source.match(/roomLevel25=function\(phase,locked,active,dialogue,paused\)\{[^}]+\};/)?.[0];
assert(levelCode,'room level override exists');
function level(preference){let ctx={audioPrefs13:{roomLevel30:preference},roomLevelBefore30:(phase,locked,active,dialogue,paused)=>!active||locked||dialogue||paused?0:/Gruppenarbeit/.test(phase)?.13:0};vm.createContext(ctx);vm.runInContext(levelCode,ctx);return ctx.roomLevel25}
test('the classroom has a quiet floor, ducks for speech, and honors mute',()=>{
 let room=level(70),lecture=room('Lehrgespräch',false,true,false,false),talk=room('Lehrgespräch',false,true,true,false),group=room('Gruppenarbeit',false,true,false,false);
 assert(lecture>0&&talk>0&&talk<lecture&&group>lecture);
 assert(room('Lehrgespräch',true,true,false,false)>0);
 assert.equal(room('Lehrgespräch',false,false,false,false),0);
 assert.equal(level(0)('Gruppenarbeit',false,true,false,false),0);
});
test('both game entrypoints contain identical sound controls',()=>assert.equal(source,fs.readFileSync(__dirname+'/beta.html','utf8')));
test('raised hand action is available only for a live classroom question',()=>{
 let code=source.match(/function handCandidate30\(\)\{[^}]+\}/)?.[0];assert(code);
 let ctx={started09:true,lesson20:{active:true},phase:'Lehrgespräch',talking20:false,question13:{until:1000},performance:{now:()=>100},$:()=>({hidden:true}),students:[{name:'Mila',raised:false},{name:'Noah',raised:true,out:false,absent24:false,pending:false}]};vm.createContext(ctx);vm.runInContext(code,ctx);
 assert.equal(ctx.handCandidate30().name,'Noah');ctx.question13.until=50;assert.equal(ctx.handCandidate30(),null);
 ctx.question13.until=1000;ctx.students[1].out=true;assert.equal(ctx.handCandidate30(),null);
});
