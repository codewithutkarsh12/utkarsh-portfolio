/* Cobalt Press — fixed light appearance and finite two-dimensional interactions. */
(()=>{'use strict';
const progress=(v,start,end)=>[v,start,end].every(Number.isFinite)&&end>start?Math.max(0,Math.min(1,(v-start)/(end-start))):0;
const canAnimate=(choice,reduced)=>choice==='on'&&!reduced;
if(typeof module==='object'&&module.exports){module.exports={progress,canAnimate};return;}
const root=document.documentElement,reduced=matchMedia('(prefers-reduced-motion: reduce)');
root.dataset.theme='light';
document.addEventListener('DOMContentLoaded',()=>{
const enabled=()=>canAnimate(root.dataset.motion,reduced.matches),animations=new Map();
if('IntersectionObserver'in window){const observer=new IntersectionObserver(entries=>{for(const e of entries)if(e.isIntersecting){e.target.classList.add('press-arrived');observer.unobserve(e.target);}},{threshold:.1});document.querySelectorAll('.section-head,.project-body,.journey-item,.toolkit-card,.press-panel,.creative-case').forEach(el=>observer.observe(el));}
function cancel(){if(!enabled()){animations.forEach(a=>a.cancel());animations.clear();}}
reduced.addEventListener('change',cancel);new MutationObserver(cancel).observe(root,{attributes:true,attributeFilter:['data-motion']});
document.addEventListener('click',event=>{const el=event.target.closest('button:not(:disabled),a.btn,.project-links a,.hackathon-links a,.latest-link');if(!el||!enabled()||typeof el.animate!=='function')return;animations.get(el)?.cancel();const a=el.animate([{boxShadow:'0 0 0 0 transparent'},{boxShadow:'0 0 0 3px var(--accent)',offset:.25},{boxShadow:'0 0 0 7px transparent'}],{duration:340,easing:'ease-out'});animations.set(el,a);const clean=()=>{if(animations.get(el)===a)animations.delete(el);};a.onfinish=clean;a.oncancel=clean;});
});})();
