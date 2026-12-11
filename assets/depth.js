/* Original Cobalt Press depth choreography. No external dependencies. */
(()=>{'use strict';
const clamp=x=>Number.isFinite(x)?Math.max(0,Math.min(1,x)):1;
const scrollProgress=(top,viewport)=>Number.isFinite(top)&&Number.isFinite(viewport)&&viewport>0?clamp((viewport*2/3-top)/(viewport*(2/3-.2))):1;
const depthProgress=(mode,manual,top,viewport)=>mode==='manual'?clamp(manual):scrollProgress(top,viewport);
const depthPose=(progress,enabled)=>{const p=clamp(progress);return enabled?{gap:86+32*p,angle:55+7*p,turn:-5-8*p}:{gap:0,angle:0,turn:0};};
const stagger=index=>Math.min(3,Math.max(0,Number.isFinite(index)?Math.floor(index):0))*60;
if(typeof module==='object'&&module.exports){module.exports={scrollProgress,depthProgress,depthPose,stagger};return;}
document.addEventListener('DOMContentLoaded',()=>{
 const root=document.documentElement,figure=document.querySelector('#depth-exhibit');if(!figure)return;
 const reduced=matchMedia('(prefers-reduced-motion: reduce)'),wide=matchMedia('(min-width: 701px)');
 const enabled=()=>root.dataset.motion==='on'&&!reduced.matches;
 const spatial=()=>enabled()&&wide.matches&&CSS.supports('transform-style','preserve-3d');
 const controls=document.querySelector('#depth-controls'),range=document.querySelector('#depth-range'),auto=document.querySelector('#depth-auto'),status=document.querySelector('#depth-status');
 let frame=0,visible=true,mode='auto',manual=.5;
 function update(){frame=0;const active=spatial();figure.classList.toggle('depth-active',active);
 if(controls){if(!active&&!controls.hidden&&controls.contains(document.activeElement)){document.querySelector('#motion')?.focus({preventScroll:true});}controls.hidden=!active;}
 if(!active){mode='auto';return;}
 if(!visible&&mode==='auto')return;
 const p=depthProgress(mode,manual,figure.getBoundingClientRect().top,innerHeight),pose=depthPose(p,true);
 figure.style.setProperty('--depth-gap',`${pose.gap.toFixed(2)}px`);figure.style.setProperty('--depth-angle',`${pose.angle.toFixed(2)}deg`);figure.style.setProperty('--depth-turn',`${pose.turn.toFixed(2)}deg`);
 if(range){range.value=String(Math.round(p*100));range.setAttribute('aria-valuetext',`${range.value} percent separation`);}
 if(auto)auto.setAttribute('aria-pressed',String(mode==='auto'));
 if(status){const text=mode==='auto'?'Automatic scroll mode':'Manual exploration';if(status.textContent!==text)status.textContent=text;}
 }
 function queue(){if(!frame)frame=requestAnimationFrame(update);}
 range?.addEventListener('input',()=>{mode='manual';manual=clamp(Number(range.value)/100);queue();});
 auto?.addEventListener('click',()=>{mode='auto';queue();});
 addEventListener('scroll',()=>{if(visible&&spatial()&&mode==='auto')queue();},{passive:true});addEventListener('resize',queue,{passive:true});reduced.addEventListener('change',queue);wide.addEventListener('change',queue);new MutationObserver(queue).observe(root,{attributes:true,attributeFilter:['data-motion']});
 if('IntersectionObserver'in window){new IntersectionObserver(entries=>{visible=entries.some(e=>e.isIntersecting);queue();},{rootMargin:'160px'}).observe(figure);}
 queue();
 // Finite, progressive enhancement; content remains readable before JS or on failure.
 if('IntersectionObserver'in window){const observer=new IntersectionObserver(entries=>{for(const e of entries){if(!e.isIntersecting)continue;observer.unobserve(e.target);if(enabled())e.target.classList.add('depth-arrived');}},{threshold:.07});
 document.querySelectorAll('.project-cover,.hackathon-grid .stack-card,.ledger-item,.credential,.story-copy').forEach((el,i)=>{el.style.setProperty('--depth-delay',`${stagger(i%4)}ms`);observer.observe(el);});}
});})();
