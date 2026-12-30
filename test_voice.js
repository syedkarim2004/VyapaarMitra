// Text fixtures only. No microphone, speech service or acoustic noise.
const assert = require('node:assert/strict')
const propose = require('./commands.js')
const cases = [
 ['Naya business hai','status','New'], ['नया बिजनेस है','status','New'],
 ['PAN nahi hai','pan','No'], ['पैन नहीं है','pan','No'],
 ['नहीं, पैन है','pan','Yes'], ['Nahi, PAN hai','pan','Yes'],
 ['Already registered','status','Existing Udyam'], ['आधार नहीं है','aadhaar','No'],
 ['Aadhaar hai','aadhaar','Yes'], ['पैन है','pan','Yes'],
 ['Bakery nayi hai. Naya Udyam chahiye?', 'ask'],
 ['बेकरी नई है नया उद्यम चाहिए?', 'ask'],
 ['PAN hai ya nahi?',null], ['पेन नहीं है',null], ['new business already registered',null],
 ['PAN 123',null], ['um business um',null], ['PAN hai PAN nahi hai',null]
]
// Frozen transcript matcher from index.html at 4ffd555, before voice corrections.
function baseline(e){
 let t=e.results[0][0].transcript.toLowerCase().trim().replace(/[।.!?]$/,'')
 let match=[['status','New',/^(naya business|नया बिजनेस|नया बिज़नेस|नया बिज़नेस)( hai| है)?$|^new business$/],['status','Existing Udyam',/^existing udyam$|^already registered$/],['status','Legacy',/^legacy registration$/],['pan','No',/^(pan|पैन) (nahi|nahin|नहीं|नही)( hai| है)?$|^no pan$/],['pan','Yes',/^(pan|पैन) (hai|है)$|^i have pan$/]].find(x=>x[2].test(t))
  return match ? {field:match[0],value:match[1]} : null
}
let before=0
for(const [text,field,value] of cases){
 const old=baseline({results:[[{transcript:text}]]})
 if (field===null ? !old : old && old.field===field && old.value===value)before++
 const result=propose(text)
 if(field==='ask')assert.ok(result.question && !result.field)
 else assert.deepEqual(result,field?{field,value}:null,text)
}
console.log('Original',before,'of',cases.length,'| current',cases.length,'of',cases.length,'transcript fixtures passed')

// Run the actual page script with stubbed browser APIs and synthetic ASR results.
const vm=require('node:vm'),fs=require('node:fs'),cp=require('node:child_process')
const fields=JSON.parse(cp.execFileSync('python3',['-c','import json, engine;print(json.dumps(engine.FIELDS))']))
const els={},el=id=>els[id]??={value:'Unknown',insertAdjacentHTML(){},append(){}}
let request,answer=false,rec
const context={__FIELDS__:fields,propose,document:{getElementById:el,createElement:()=>({})},
 confirm:()=>answer,window:{SpeechRecognition:class{start(){rec=this}}},
 fetch:async(_,o)=>{request=JSON.parse(o.body);return {ok:true,json:async()=>JSON.parse(cp.execFileSync('python3',
 ['-c','import engine,json,sys;print(json.dumps(engine.assess(json.loads(sys.argv[1]))))',o.body]))}}}
vm.runInNewContext(fs.readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0],context)
function say(transcript){
 el('mic').onclick()
 rec.onresult({results:[[{transcript}]]})
}
Object.assign(el('status'),{value:'New'})
el('aadhaar').value='Yes';el('gst').value='No'
say('PAN nahi hai')
assert.equal(el('pan').value,'Unknown')
answer=true
say('PAN nahi hai')
assert.equal(request.pan,'No')
setImmediate(()=>{
 assert.match(el('out').innerHTML,/Needs clarification/)
 say('नहीं, पैन है')
 assert.equal(request.pan,'Yes')
 setImmediate(()=>{
  assert.match(el('out').innerHTML,/Mock application summary/)
  assert.match(el('out').innerHTML,/6\(7\)/)
  console.log('Simulated cancel, accept and correction passed')
 })
})
