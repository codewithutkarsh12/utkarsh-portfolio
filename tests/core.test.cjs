const {test}=require('node:test');
const assert=require('node:assert/strict');
const {readFileSync}=require('node:fs');
const vm=require('node:vm');

function fixture() {
  const nodes=new Map();
  function element() {
    const events={}, attrs={}, classes=new Set();
    return {
      hidden:true, style:{setProperty(k,v){this[k]=v}},
      classList:{toggle(k,b){ if(b)classes.add(k);else classes.delete(k); },contains:k=>classes.has(k)},
      addEventListener(k,f){events[k]=f}, fire(k,e){events[k](e)},
      setAttribute(k,v){attrs[k]=v}, getAttribute(k){return attrs[k]},
      click(){this.fire('click')}, setPointerCapture(){}, focus(){this.focused=true},
      cloneNode:element,append(x){this.firstChild=x},
      showModal(){this.open=true}, close(){this.open=false;this.fire('close')}
    };
  }
  function q(s){if(!nodes.has(s))nodes.set(s,element());return nodes.get(s)}
  q('.badge-print').protocol='data:';
  const stops=['about','education','stack'].map(id=>{const a=element();a.setAttribute('href','#'+id);a.textContent=id;return a});
  vm.runInNewContext(readFileSync(__dirname+'/../assets/core.js','utf8'),{
    document:{querySelector:q,querySelectorAll:s=>s==='.still'?[]:stops,documentElement:{dataset:{motion:'off'}}},
    window:element(),matchMedia:element,MutationObserver:class{observe(){}},requestAnimationFrame:f=>f()
  });
  return q;
}

test('Offline preview opens original, toggles zoom, restores focus and resets on reopen',()=>{
  const q=fixture();
  let handled=false;
  q('.badge-print').fire('click',{preventDefault(){handled=true}});
  assert.ok(handled && q('#original').open);
  assert.equal(q('.viewport').firstChild.loading,'eager');
  q('#zoom').fire('click');
  assert.equal(q('#zoom').getAttribute('aria-pressed'),'true');
  q('#dismiss').fire('click');
  assert.ok(q('.enlarge').focused && !q('#original').open);
  q('.enlarge').fire('click');
  assert.equal(q('#zoom').getAttribute('aria-pressed'),'false');
});
test('Missing original gives recovery guidance',()=>{
  const q=fixture();
  q('.enlarge').fire('click');
  q('.viewport').firstChild.fire('error');
  assert.match(q('.viewport').textContent,/verification link/);
  assert.equal(q('#zoom').hidden,true);
});
test('Claude guide covers learning and issue date',()=>{
  const answer=require('../assets/guide.js')('What did you learn in Claude 101?');
  for(const term of ['December 19, 2026','prompt refinement','Claude Projects','Artifacts'])assert.ok(answer.includes(term));
});
test('Chapter keyboard wrap, swipe, vertical scroll, cancel and motion pause',()=>{
 const q=fixture(), dial=q('.instrument'), link=q('#dial-link');
 q('.press-panel').fire('keydown',{key:'ArrowLeft',preventDefault(){}});
 assert.equal(link.href,'#stack');
 q('#next-stop').click();
 const event=(x,y)=>({isPrimary:true,clientX:x,clientY:y,pointerId:2});
 dial.fire('pointerdown',event(80,100));dial.fire('pointerup',event(30,200));
 assert.equal(link.href,'#about');
 dial.fire('pointerdown',event(80,100));dial.fire('pointercancel');dial.fire('pointerup',event(30,100));
 assert.equal(link.href,'#about');
 dial.fire('pointerdown',event(80,100));dial.fire('pointerup',event(30,100));
 assert.equal(link.href,'#education');
 assert.equal(q('.graduations').style['--bearing'],'0deg');
});
test('Attendance example recalculates both range endpoints',()=>{
 const q=fixture(), input=q('#missed');
 for(const [value,percent,needed] of [[0,'72.0',6],[2,'69.2',12],[6,'64.3',24]]){
   input.value=value;
   input.fire('input');
   assert.equal(q('#scenario-result').textContent,value+' missed · '+percent+'% projected');
   assert.equal(q('#recovery').textContent,'Attend the next '+needed+' classes to reach 75%.');
 }
});
