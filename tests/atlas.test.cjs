const {test}=require('node:test');const assert=require('node:assert/strict');
const {progress,canAnimate}=require('../assets/atlas.js');
test('scroll progress clamps bounds and handles degenerate ranges',()=>{assert.equal(progress(5,0,10),.5);assert.equal(progress(-2,0,10),0);assert.equal(progress(22,0,10),1);assert.equal(progress(1,1,1),0);assert.equal(progress(NaN,0,1),0)});
test('motion follows manual and system preferences',()=>{assert.equal(canAnimate('on',false),true);assert.equal(canAnimate('off',false),false);assert.equal(canAnimate('on',true),false)});

test('Lab click effects return to rest with bounded travel',()=>{
 const text=require('node:fs').readFileSync(__dirname+'/../assets/atlas.js','utf8');
 const lab=require('node:vm').runInNewContext('('+text.match(/function labFrames[\s\S]+?\n\}/)[0]+')');
 for(const primary of [true,false]){
  const frames=lab(primary);
  assert.equal(frames[0].transform,'none');
  assert.equal(frames.at(-1).transform,'none');
  assert.ok(frames[1].offset<frames[2].offset);
  assert.match(frames[1].transform,primary?/translateY\(3px\)/:/scale\(/);
 }
});
