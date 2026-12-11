/* Original UB fieldmark and chapter choreography. Pure functions are tested in Node. */
(()=>{'use strict';
const clamp=n=>Number.isFinite(n)?Math.max(0,Math.min(1,n)):0;
const progress=(n,max)=>Number.isFinite(max)&&max>0?clamp(n/max):0;
const chapter=(rects,line)=>{let current=-1;rects.forEach((r,i)=>{if(r.bottom>r.top&&r.top<=line)current=i;});return current;};
const phase=(top,height,viewport)=>[top,height,viewport].every(Number.isFinite)&&height>0&&viewport>0?clamp((viewport-top)/(viewport+height)):0;
if(typeof module==='object'&&module.exports){module.exports={clamp,progress,chapter,phase};return;}
document.addEventListener('DOMContentLoaded',()=>{
 const root=document.documentElement,rail=document.querySelector('#chapter-rail');if(!rail)return;
 const links=[...rail.querySelectorAll('a')],sections=links.map(a=>document.getElementById(a.hash.slice(1)));
 if(sections.some(s=>!s))return;
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');let frame=0,last=-2;
 const enabled=()=>root.dataset.motion==='on'&&!reduced.matches;
 function update(){frame=0;const viewport=innerHeight,rects=sections.map(s=>s.getBoundingClientRect());const index=chapter(rects,viewport*.35);
  if(index!==last){links.forEach((a,i)=>{if(i===index)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current');});last=index;}
  root.style.setProperty('--chapter-progress',progress(scrollY,root.scrollHeight-viewport).toFixed(4));
  sections.forEach((s,i)=>{const r=rects[i],p=phase(r.top,r.height,viewport);s.style.setProperty('--chapter-phase',enabled()?p.toFixed(4):'1');s.dataset.chapterState=r.bottom<=0?'exit':r.top>=viewport?'entry':'active';});
 }
 function queue(){if(!frame)frame=requestAnimationFrame(update);}
 addEventListener('scroll',queue,{passive:true});addEventListener('resize',queue,{passive:true});reduced.addEventListener('change',queue);new MutationObserver(queue).observe(root,{attributes:true,attributeFilter:['data-motion']});queue();
});})();
