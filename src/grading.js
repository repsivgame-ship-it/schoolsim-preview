/* Fictional configurable grading scales, not official examination regulations. */
(function(root){'use strict';
const systems={de6:{label:'Noten 1–6 (1 = beste)',values:[1,2,3,4,5,6],thresholds:[92,81,67,50,25,0]},de4:{label:'Noten 1–4 (1 = beste)',values:[1,2,3,4],thresholds:[90,70,50,0]},points15:{label:'Oberstufe: 15–0 Punkte',values:Array.from({length:16},(_,i)=>15-i),thresholds:[95,90,85,80,75,70,65,60,55,50,45,40,33,27,20,0]},percent:{label:'100–0 %',values:Array.from({length:101},(_,i)=>100-i),thresholds:Array.from({length:101},(_,i)=>100-i)}};
function normalize(id){return Object.hasOwn(systems,id)?id:'de6';}
function system(id){return systems[normalize(id)];}
function grade(points,max,id){const scale=system(id),pct=max>0?Math.max(0,Math.min(100,100*points/max)):0;return scale.values[scale.thresholds.findIndex(t=>pct+1e-9>=t)];}
function valid(g,id){return Number.isFinite(g)&&system(id).values.includes(g);}
function quality(g,id){const a=system(id).values,i=a.indexOf(g);return i<0?0:1-i/(a.length-1);}
function label(g,id){return g==null?'Noch nicht bewertet':normalize(id)==='points15'?g+' Punkte':normalize(id)==='percent'?g+' %':'Note '+g;}
function average(records){const groups={};for(const g of records){const id=normalize(g.gradeSystem);if(valid(g.grade,id))(groups[id]??=[]).push(g.grade);}return Object.entries(groups).map(([id,a])=>{const n=(a.reduce((x,y)=>x+y,0)/a.length).toFixed(1).replace('.',',');return label(n,id);}).join(' / ');}
const api={systems,normalize,system,grade,valid,quality,label,average};if(typeof module==='object')module.exports=api;else root.SchoolGrading=api;})(typeof window==='undefined'?globalThis:window);
