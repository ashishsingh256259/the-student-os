'use strict';
let sdk;
async function client(){return sdk||(sdk=await import('@vercel/blob'))}
async function read(path){const {get}=await client();const r=await get(path,{access:'private',useCache:false});if(!r)return null;if(r.statusCode!==200||!r.stream)throw Error('Storage read failed');return {value:JSON.parse(await new Response(r.stream).text()),etag:r.blob.etag}}
async function write(path,value,etag){const {put}=await client();return put(path,JSON.stringify(value),{access:'private',addRandomSuffix:false,allowOverwrite:!!etag,...(etag?{ifMatch:etag}:{}),contentType:'application/json',cacheControlMaxAge:60})}
module.exports={read,write};
