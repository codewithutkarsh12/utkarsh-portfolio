const {test}=require('node:test');
const assert=require('node:assert/strict');
const {depthProgress,depthPose,stagger}=require('../assets/depth.js');
test('manual depth is independent of scroll until automatic is restored',()=>{
 assert.equal(depthProgress('manual',.3,900,900),.3);
 assert.equal(depthProgress('auto',.3,600,900),0);
 assert.equal(depthProgress('auto',.3,180,900),1);
});
test('invalid manual depth safely clamps',()=>{
 assert.equal(depthProgress('manual',-4,0,900),0);
 assert.equal(depthProgress('manual',3,0,900),1);
 assert.equal(depthProgress('manual',NaN,0,900),1);
});
test('desktop diagram has room between layers and stays bounded',()=>{
 for(const p of [0,.25,.5,.75,1]){
  const pose=depthPose(p,true);
  assert.ok(pose.gap>=86&&pose.gap<=118);
  assert.ok(pose.angle>=55&&pose.angle<=62);
 }
 assert.deepEqual(depthPose(.5,false),{gap:0,angle:0,turn:0});
});
