const {test}=require('node:test');
const assert=require('node:assert/strict');
const respond=require(process.env.GUIDE_MODULE || '../assets/guide.js');
const cases=[['AI Skills Passport',/certificate/i],['What programming languages do you use?',/programming|foundations/i],['Which spoken languages?',/Marathi/],['GitHub profile',/github.com\/codewithutkarsh12/],['keyboard',/documented|Unknown/],['automatic cars',/documented|Unknown/],['AUTO Orchestrator',/Python/],['CampusResolve AI',/synthetic/],['RepRise',/Kotlin/],['BCA education',/2029/],['contact',/contact|email/i]];
for(const [q,expected] of cases)test(q,()=>assert.match(respond(q),expected));
for(const [q,expected] of [['What languages?',/Do you mean/],['What languages do you code in?',/Programming/],['Where is your GitHub?',/github.com/],['CampusResolve GitHub repository',/campusresolve-ai/],['How much money?',/documented/],['',/documented/],['EY Microsoft certificate',/certificate/],['  AI SKILLS PASSPORT!  ',/certificate/]])test(q||'Empty input',()=>assert.match(respond(q),expected));

for(const [q,expected] of [['What does AUTO Python project do?',/dependency-aware/],['CampusResolve JavaScript stack',/synthetic/],['RepRise Kotlin project',/offline-first/]])test(q,()=>assert.match(respond(q),expected));

test('Badge and existing certificate remain discoverable',()=>{
  assert.match(respond('Claude 101'), /December 19, 2026/);
  assert.match(respond('credentials'), /Claude Academy.*AI Skills Passport/);
  assert.match(respond('EY certificate'), /verification is pending/);
});
