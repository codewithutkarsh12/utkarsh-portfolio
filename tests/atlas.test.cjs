const {test}=require('node:test');const assert=require('node:assert/strict');
const {progress,canAnimate}=require('../assets/atlas.js');
test('scroll progress clamps bounds and handles degenerate ranges',()=>{assert.equal(progress(5,0,10),.5);assert.equal(progress(-2,0,10),0);assert.equal(progress(22,0,10),1);assert.equal(progress(1,1,1),0);assert.equal(progress(NaN,0,1),0)});
test('motion follows manual and system preferences',()=>{assert.equal(canAnimate('on',false),true);assert.equal(canAnimate('off',false),false);assert.equal(canAnimate('on',true),false)});
