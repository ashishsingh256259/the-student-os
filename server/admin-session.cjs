'use strict';
const crypto=require('node:crypto');
const origin='https://the-student-os-seven.vercel.app', callback=origin+'/api/admin-auth', owner=230792616, repo='ashishsingh256259/the-student-os';
const sessionName='__Host-studentos-admin',stateName='__Host-studentos-oauth';
function configured(){return !!(process.env.ADMIN_GITHUB_CLIENT_ID&&process.env.ADMIN_GITHUB_CLIENT_SECRET&&(process.env.ADMIN_SESSION_SECRET||'').length>=32)}
function key(){if(!configured())throw Error('Admin sign-in is not configured');return crypto.createHash('sha256').update('StudentOS/admin/session/v1\0').update(process.env.ADMIN_SESSION_SECRET).digest()}
function seal(data){const iv=crypto.randomBytes(12),c=crypto.createCipheriv('aes-256-gcm',key(),iv),v=Buffer.concat([c.update(JSON.stringify(data),'utf8'),c.final()]);return Buffer.concat([iv,c.getAuthTag(),v]).toString('base64url')}
function open(value){try{if(typeof value!=='string'||value.length>3500)return null;const b=Buffer.from(value,'base64url'),d=crypto.createDecipheriv('aes-256-gcm',key(),b.subarray(0,12));d.setAuthTag(b.subarray(12,28));const x=JSON.parse(Buffer.concat([d.update(b.subarray(28)),d.final()]).toString());return x.exp>Date.now()?x:null}catch{return null}}
function cookie(req,name){return String(req.headers.cookie||'').split(';').map(x=>x.trim()).find(x=>x.startsWith(name+'='))?.slice(name.length+1)}
function setCookie(name,value,seconds){return name+'='+value+'; Path=/; Secure; HttpOnly; SameSite=Lax; Max-Age='+seconds}
function session(req){const s=open(cookie(req,sessionName));return s?.kind==='session'&&s.owner===owner?s:null}
function headers(res){res.setHeader('Cache-Control','no-store');res.setHeader('Referrer-Policy','no-referrer');res.setHeader('X-Content-Type-Options','nosniff')}
function sameOrigin(req){return req.headers.origin===origin}
async function github(access,path,options={}){const r=await fetch('https://api.github.com'+path,{...options,headers:{Accept:'application/vnd.github+json',Authorization:'Bearer '+access,'X-GitHub-Api-Version':'2022-11-28','User-Agent':'Student-OS-Admin',...(options.body?{'Content-Type':'application/json'}:{})},redirect:'error',signal:AbortSignal.timeout(12000)});let body;try{body=await r.json()}catch{body={}}if(!r.ok){const e=new Error(r.status===401||r.status===403?'GitHub authorization expired or permission denied.':r.status===409||r.status===422?'Content changed or publish was rejected. Reload before trying again.':'GitHub request failed.');e.status=[401,403,409].includes(r.status)?r.status:r.status===422?409:502;throw e}return body}
async function verifyOwner(access){const u=await github(access,'/user');if(u.id!==owner||u.login.toLowerCase()!=='ashishsingh256259'){const e=new Error('This GitHub account is not authorized.');e.status=403;throw e}const r=await github(access,'/repos/'+repo);if(!r.permissions?.push||r.owner?.id!==owner){const e=new Error('Install the GitHub App on the Student OS repository with Contents write access.');e.status=403;throw e}return u.login}
module.exports={origin,callback,owner,repo,sessionName,stateName,configured,seal,open,cookie,setCookie,session,headers,sameOrigin,github,verifyOwner};
