const test=require('node:test');const assert=require('node:assert/strict');const fs=require('node:fs');const vm=require('node:vm');
const source=fs.readFileSync(__dirname+'/index.html','utf8');
function extract(name){let i=source.indexOf('function '+name+'('),open=source.indexOf('{',i),n=0;assert(i>0);for(let j=open;j<source.length;j++){if(source[j]==='{')n++;else if(source[j]==='}'&&!--n)return source.slice(i,j+1)}throw Error(name)}
test('new classroom details fit the built room and create student-specific belongings',()=>{
 let calls=[];let students=Array.from({length:15},(_,i)=>({i,x:-4+i%5*2,z:-3+Math.floor(i/5)*2}));let c={students};vm.createContext(c);vm.runInContext(extract('addClassroomDetails29'),c);c.addClassroomDetails29({box:(...a)=>calls.push(a),ell:(...a)=>calls.push(a)});
 assert(calls.length>100);assert(calls.some(a=>a.includes('#536373')));assert(calls.some(a=>a.includes('#66816e')));
});
test('attention changes do not override raised hands, walking or speaking',()=>{
 let c={students:[]};vm.createContext(c);vm.runInContext(extract('idleMotion29'),c);
 assert.equal(c.idleMotion29({i:0,focus:50,raised:false,walking:false,out:false,pending:false},0),'glanceLeft');
 for(let change of [{raised:true},{walking:true},{out:true},{pending:true},{focus:90}])assert.equal(c.idleMotion29({i:0,focus:50,...change},0),'idle');
 c.students=[{i:1,x:-2,out:false,talkUntil09:1000}];assert.equal(c.idleMotion29({i:0,x:2,focus:80,out:false},100),'glanceLeft');
});
test('published entrypoint and beta contain the same scene',()=>assert.equal(source,fs.readFileSync(__dirname+'/beta.html','utf8')));
