// Public, non-secret, versioned content from the admin console.
const siteConfig = globalThis.studentPublishedContent?.version===1 ? globalThis.studentPublishedContent : typeof studentSiteContent==='object' && studentSiteContent?.version===1 ? studentSiteContent : {notice:'',disabled:[],resources:[],prompts:[],practice:[]};
function applyContentRows(target,rows){for(const original of (Array.isArray(rows)?rows:[])){let row=original;if(target===learningItems&&resourceReplacements[original.id]){const id=resourceReplacements[original.id],base=target.find(x=>x.id===id);if(base)row={...original,id,filename:base.filename,edition:base.edition,description:base.description}}const index=target.findIndex(x=>x.id===row.id);if(index>=0)Object.assign(target[index],row);else target.push(row)}}
applyContentRows(learningItems,siteConfig.resources);
applyContentRows(detailedPrompts,siteConfig.prompts);
applyContentRows(practiceQuestions,siteConfig.practice);
const disabledSiteModules=new Set(siteConfig.disabled||[]);
function isSiteRouteDisabled(hash){const [root,sub]=String(hash||'').replace(/^#/,'').split('/');return disabledSiteModules.has(root)||(root==='resources'&&sub==='practice'&&disabledSiteModules.has('practice'))||(root==='tools'&&sub==='prompts'&&disabledSiteModules.has('prompts'))}
function publicResourceCount(){return learningItems.filter(r=>!r.adminHidden).length}
function applySiteVisibility(){const notice=document.getElementById('siteNotice');if(notice){notice.textContent=siteConfig.notice||'';notice.hidden=!siteConfig.notice}for(const a of document.querySelectorAll('a[href^="#"],button[data-view]')){const route=a.dataset.view?'#'+a.dataset.view:a.getAttribute('href');a.classList.toggle('site-disabled',isSiteRouteDisabled(route))}for(const id of ['homeResourceCount','libraryResourceCount']){const n=document.getElementById(id);if(n)n.textContent=publicResourceCount()}}
