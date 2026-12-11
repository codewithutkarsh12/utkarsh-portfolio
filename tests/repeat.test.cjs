const {test}=require('node:test');const assert=require('node:assert/strict');
const {revealPending}=require('../assets/atlas.js');
test('below the viewport is pending; entering reveals; returning below resets',()=>{
 assert.equal(revealPending({top:920,bottom:1200,isIntersecting:false,intersectionRatio:0},900,true),true);
 assert.equal(revealPending({top:650,bottom:930,isIntersecting:true,intersectionRatio:.8},900,true),false);
 assert.equal(revealPending({top:895,bottom:1175,isIntersecting:true,intersectionRatio:.02},900,true),true);
});
test('passed content, paused motion and invalid geometry remain readable',()=>{
 assert.equal(revealPending({top:-400,bottom:-10,isIntersecting:false,intersectionRatio:0},900,true),false);
 assert.equal(revealPending({top:920,bottom:1200,isIntersecting:false,intersectionRatio:0},900,false),false);
 assert.equal(revealPending({top:NaN,bottom:1000,isIntersecting:false,intersectionRatio:0},900,true),false);
});
