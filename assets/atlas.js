/* Core — system appearance and finite two-dimensional interactions. */
(()=>{'use strict';
const progress=(v,start,end)=>[v,start,end].every(Number.isFinite)&&end>start?Math.max(0,Math.min(1,(v-start)/(end-start))):0;
const canAnimate=(choice,reduced)=>choice==='on'&&!reduced;
// Reveal below the fold, remain readable after passing above it, and reset on the return trip.
const revealPending=(entry,viewport,enabled)=>Boolean(enabled&&Number.isFinite(entry.top)&&Number.isFinite(entry.bottom)&&Number.isFinite(viewport)&&viewport>0&&entry.bottom>0&&entry.top>viewport*.5&&(!entry.isIntersecting||entry.intersectionRatio<.08));
if(typeof module==='object'&&module.exports){module.exports={progress,canAnimate,revealPending};return;}
const root=document.documentElement,reduced=matchMedia('(prefers-reduced-motion: reduce)');
const light=matchMedia('(prefers-color-scheme: light)');
function syncScheme(){root.dataset.theme=light.matches?'light':'dark';}
syncScheme();
light.addEventListener('change',syncScheme);
document.addEventListener('DOMContentLoaded',()=>{
const enabled=()=>canAnimate(root.dataset.motion,reduced.matches),animations=new Map();
if('IntersectionObserver'in window){
 const pages=new IntersectionObserver(entries=>{
   for(const entry of entries) entry.target.classList.toggle('page-in',entry.isIntersecting && enabled());
 },{rootMargin:'0px 0px -12% 0px'});
 document.querySelectorAll('main > .section').forEach(el=>pages.observe(el));
 const selector='.section-head,.reveal,.project-body,.project-cover,.journey-item,.toolkit-card,.press-panel,.creative-case,.hackathon-grid .stack-card,.ledger-item,.credential,.story-copy';
 const targets=[...document.querySelectorAll(selector)].filter(el=>!el.parentElement.closest(selector));
 const states=new Map();
 function render(el,e){const pending=revealPending({top:e.boundingClientRect.top,bottom:e.boundingClientRect.bottom,isIntersecting:e.isIntersecting,intersectionRatio:e.intersectionRatio},innerHeight,enabled());el.classList.add('scroll-ready');el.classList.toggle('scroll-pending',pending);el.classList.toggle('seen',!pending);}
 const observer=new IntersectionObserver(entries=>{for(const e of entries){states.set(e.target,e);render(e.target,e);}},{threshold:[0,.08],rootMargin:'0px 0px -24px 0px'});
 targets.forEach((el,i)=>{el.style.setProperty('--repeat-delay',`${(i%3)*35}ms`);observer.observe(el);});
 function reset(){if(!enabled())states.forEach((e,el)=>render(el,e));else{targets.forEach(el=>{observer.unobserve(el);observer.observe(el);});}}
 reduced.addEventListener('change',reset);new MutationObserver(reset).observe(root,{attributes:true,attributeFilter:['data-motion']});
}
function cancel(){if(!enabled()){animations.forEach(a=>a.cancel());animations.clear();}}
reduced.addEventListener('change',cancel);new MutationObserver(cancel).observe(root,{attributes:true,attributeFilter:['data-motion']});
// AUTO lab press and elastic recipes, reduced travel for navigation.
function labFrames(primary){
 return primary ? [
  {transform:'none'},
  {transform:'translateY(3px) scale(.976)',offset:.35},
  {transform:'translateY(3px) scale(.976)',offset:.50},
  {transform:'none'}
 ] : [
  {transform:'none'},
  {transform:'scale(1.022,.966)',offset:.30},
  {transform:'scale(.982,1.018)',offset:.65},
  {transform:'none'}
 ];
}
document.addEventListener('click',event=>{
 const el=event.target.closest('button:not(:disabled),a.btn,.nav-cta,.hero-actions a,.project-links a,.hackathon-links a,.latest-link');
 if(!el||!enabled()||typeof el.animate!=='function')return;
 animations.get(el)?.cancel();
 const primary=el.matches('.btn,.nav-cta');
 const a=el.animate(labFrames(primary),{duration:primary?235:310,easing:'ease-out'});
 animations.set(el,a);
 const clean=()=>{if(animations.get(el)===a)animations.delete(el);};
 a.onfinish=clean;a.oncancel=clean;
});
});})();
