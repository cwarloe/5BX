const assert=require('assert'),fs=require('fs'),os=require('os'),path=require('path'),{check,sha}=require('../tools/robbie-preflight.js');
const f=path.join(os.tmpdir(),'rp.bin');fs.writeFileSync(f,'x');const s=sha(Buffer.from('x'));
const man={character:'Robbie 1961',status:'TEST',budget_credits:20,stills:{a:{sha256:s},b:{sha256:s}},clips:{c:{start:'a',end:'b',max_credits:12}}};
const ok=()=>({repo_head:'h',clip:'c',start:'a',end:'b',local_files:{a:f,b:f},credits:9,spent:0,prompt:'He lowers himself calmly. '.repeat(5),review:{face_matches:true,collar_and_sleeve_rings:true,high_tops_both_feet:true,safe_form:true,same_camera:true}});
const run=(p,c='1',w='1')=>check(p,man,'h',c,w).length;
assert.equal(run(ok()),0);
for(const m of [p=>p.repo_head='z',p=>p.clip='q',p=>p.end='a',p=>p.credits=13,p=>p.spent=15,p=>p.prompt+=' small bounce',p=>p.review.safe_form=false,p=>p.local_files.a='/none'])
  {const p=ok();m(p);assert.ok(run(p)>0,m.toString())}
assert.ok(run(ok(),'1','2')>0);console.log('robbie-preflight: 10 checks passed');
