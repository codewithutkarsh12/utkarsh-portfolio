const test=require('node:test');const assert=require('node:assert/strict');const {clamp,progress,chapter,phase}=require('../assets/brand.js');
test('progress is bounded and handles invalid input',()=>{assert.equal(clamp(-1),0);assert.equal(clamp(2),1);assert.equal(clamp(NaN),0);assert.equal(progress(50,100),.5);assert.equal(progress(0,0),0)});
test('chapter follows reading line and skips hidden sections',()=>{assert.equal(chapter([{top:-50,bottom:100},{top:100,bottom:500}],200),1);assert.equal(chapter([{top:20,bottom:20},{top:60,bottom:200}],100),1);assert.equal(chapter([],100),-1)});
test('chapter falls back to closest preceding section in gaps',()=>{assert.equal(chapter([{top:-50,bottom:10},{top:300,bottom:500}],100),0);assert.equal(chapter([{top:300,bottom:500}],100),-1)});
test('phase describes entry and exit without overshoot',()=>{assert.equal(phase(900,300,900),0);assert.equal(phase(-300,300,900),1);assert.equal(phase(300,300,900),.5);assert.equal(phase(0,0,900),0)});
