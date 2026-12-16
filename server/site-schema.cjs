'use strict';
const kinds=["Guide","Book","Practice","Tracker","Tool","Code","Template","Reference","Ideas","Prompts","Checklist"],types=["PDF","TXT","XLSX","HTML","PY","CSV","DOCX","MD","JAVA","SQL","PPTX"],modules=["tools","apply","career","build","resources","practice","prompts"];
const topics=Array.from({length:14},(_,i)=>String(i).padStart(2,'0'));
class HttpError extends Error{constructor(status,message){super(message);this.status=status}}
function text(v,max,required=false){if(typeof v!=='string'||v.length>max||(required&&!v.trim()))throw new HttpError(400,'Invalid or oversized content field.');return v.trim()}
function id(v){if(typeof v!=='string'||!/^[A-Za-z0-9_-]{2,160}$/.test(v))throw new HttpError(400,'Invalid resource or content ID.');return v}
function pick(v,allowed){if(!allowed.includes(v))throw new HttpError(400,'Invalid category or content type.');return v}
function rows(v,max,fn){if(!Array.isArray(v)||v.length>max)throw new HttpError(400,'Invalid content list.');const out=v.map(fn);if(new Set(out.map(x=>x.id)).size!==out.length)throw new HttpError(400,'Duplicate content IDs.');return out}
function sanitize(c){if(!c||c.version!==1)throw new HttpError(400,'Invalid content version.');return {version:1,notice:text(c.notice,600),disabled:[...new Set(rowsDisabled(c.disabled))],resources:rows(c.resources,300,r=>({id:id(r.id),title:text(r.title,160,true),filename:text(r.filename,200,true),topic:pick(r.topic,topics),kind:pick(r.kind,kinds),type:pick(r.type,types),description:text(r.description,1200),adminHidden:r.adminHidden===true,...(r.edition?{edition:text(r.edition,30)}:{})})),prompts:rows(c.prompts,150,p=>({id:id(p.id),group:text(p.group,100,true),title:text(p.title,160,true),text:text(p.text,10000,true),adminHidden:p.adminHidden===true})),practice:rows(c.practice,300,q=>({id:id(q.id),topic:pick(q.topic,topics),group:text(q.group,100,true),title:text(q.title,160,true),question:text(q.question,4000,true),example:text(q.example,4000),steps:rowsSteps(q.steps),code:text(q.code||'',10000),answer:text(q.answer,4000,true),tip:text(q.tip,4000),adminHidden:q.adminHidden===true}))}}
function rowsDisabled(v){if(!Array.isArray(v)||v.length>modules.length)throw new HttpError(400,'Invalid disabled modules.');return v.map(x=>pick(x,modules))}
function rowsSteps(v){if(!Array.isArray(v)||!v.length||v.length>30)throw new HttpError(400,'Add 1–30 solution steps.');return v.map(x=>text(x,2000,true))}

const empty=()=>({version:1,notice:'',disabled:[],resources:[],prompts:[],practice:[]});
module.exports={sanitize,empty};
