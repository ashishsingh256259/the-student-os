'use strict';
const c=require('node:crypto'),{promisify}=require('node:util'),store=require('./admin-store.cjs'),scrypt=promisify(c.scrypt);
const origin='https://the-student-os-seven.vercel.app',name='__Host-studentos-owner-v15',accountPath='private/admin-account-v15.json',limitPath='private/admin-login-limit-v15.json';
const cfg=()=>!!(process.env.BLOB_READ_WRITE_TOKEN&&process.env.ADMIN_USERNAME&&/^[a-f0-9]{32}:[a-f0-9]{128}$/.test(process.env.ADMIN_PASSWORD_HASH||'')&&(process.env.ADMIN_SESSION_SECRET||'').length>=32);
function err(status,message){return Object.assign(new Error(message),{status})}
function headers(res){res.setHeader('Cache-Control','no-store');res.setHeader('Referrer-Policy','no-referrer');res.setHeader('X-Content-Type-Options','nosniff')}
function sameOrigin(req){return req.headers.origin===origin}
function parseBody(req){if(!String(req.headers['content-type']||'').startsWith('application/json'))throw err(415,'JSON required.');try{const b=typeof req.body==='string'?JSON.parse(req.body):req.body;if(!b||typeof b!=='object'||Array.isArray(b))throw Error();return b}catch{throw err(400,'Invalid request.')}}
function cookie(req){return String(req.headers.cookie||'').split(';').map(x=>x.trim()).find(x=>x.startsWith(name+'='))?.slice(name.length+1)}
function setCookie(v,seconds){return name+'='+v+'; Path=/; Secure; HttpOnly; SameSite=Strict; Max-Age='+seconds}
function sign(v){return c.createHmac('sha256',process.env.ADMIN_SESSION_SECRET).update('student-os-owner-v15:'+v).digest('base64url')}
function equal(a,b){const x=Buffer.from(a),y=Buffer.from(b);return x.length===y.length&&c.timingSafeEqual(x,y)}
function fingerprint(account){return c.createHash('sha256').update(account.username+'\0'+account.hash).digest('hex')}
async function account(){if(!cfg())throw err(503,'Admin configuration unavailable.');const r=await store.read(accountPath);const a=r?.value||{username:process.env.ADMIN_USERNAME,hash:process.env.ADMIN_PASSWORD_HASH};if(typeof a.username!=='string'||!/^[a-f0-9]{32}:[a-f0-9]{128}$/.test(a.hash||''))throw err(503,'Admin account unavailable.');return {username:a.username,hash:a.hash,etag:r?.etag||null}}
async function checkPassword(password,hash){if(typeof password!=='string'||password.length>256)return false;const [salt,wanted]=hash.split(':');const result=await scrypt(password,Buffer.from(salt,'hex'),64,{N:32768,r:8,p:1,maxmem:67108864});return c.timingSafeEqual(result,Buffer.from(wanted,'hex'))}
async function hashPassword(password){const salt=c.randomBytes(16),result=await scrypt(password,salt,64,{N:32768,r:8,p:1,maxmem:67108864});return salt.toString('hex')+':'+result.toString('hex')}
function issue(a){const v=Buffer.from(JSON.stringify({sub:a.username,rev:fingerprint(a),exp:Date.now()+7200000,nonce:c.randomBytes(16).toString('hex')})).toString('base64url');return v+'.'+sign(v)}
async function session(req){if(!cfg())throw err(503,'Admin configuration unavailable.');try{const raw=cookie(req);if(!raw||raw.length>2000)return null;const [v,s,...rest]=raw.split('.');if(rest.length||!s||!equal(s,sign(v)))return null;const p=JSON.parse(Buffer.from(v,'base64url').toString());if(!Number.isFinite(p.exp)||p.exp<=Date.now())return null;const a=await account();return p.sub===a.username&&p.rev===fingerprint(a)?a:null}catch(e){if(e.status===503)throw e;return null}}
async function reserveAttempt(){for(let i=0;i<4;i++){const r=await store.read(limitPath),now=Date.now(),v=r?.value;const next=v&&v.until>now?{until:v.until,count:v.count+1}:{until:now+600000,count:1};if(next.count>10)throw err(429,'Too many login attempts. Try again in 10 minutes.');try{await store.write(limitPath,next,r?.etag);return}catch(e){if(i===3)throw err(503,'Login temporarily unavailable. Retry shortly.')}}}
module.exports={cfg,err,headers,sameOrigin,parseBody,setCookie,account,checkPassword,hashPassword,issue,session,reserveAttempt,accountPath,store};
