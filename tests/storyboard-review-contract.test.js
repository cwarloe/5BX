'use strict';
const assert=require('node:assert/strict');
const {validate,verify,sequenceDigest}=require('../tools/storyboard-review-contract');
function fixture(){const h="a".repeat(64),k="b".repeat(64),seq=[["ex1",1,"first",h],["ex1",2,"second",k],["ex1",3,"first",h]];const m={chart:2,mark_version:"1.6",exercises:[{id:"ex1",orientation:"portrait",stage:"native",slots:[{index:1,phase:"T01",drive_id:"first",sha256:h},{index:2,phase:"T02",drive_id:"second",sha256:k},{index:3,phase:"T03",drive_id:"first",sha256:h,repeat_of:1}]}]};const flip={drive_id:"flip",sha256:k,codec:"h264",audio:"none",decode:"PASS"};const r={exercises:{ex1:{sequence:seq,flipbook:flip,previews:seq.map((s)=>({index:s[1],drive_id:s[2],source_sha256:s[3],orientation:"portrait",kind:"native-derived"}))}},combined:{...flip,drive_id:"combined",sequence:seq},storyboard:{chart:2,url:"chart2-storyboard.html",sequence:seq},hub:{chart:2,storyboard:"chart2-storyboard.html",combined_drive_id:"combined"}};return {m,r}}
const mutations=[(m,r)=>{r.exercises.ex1.previews[1].kind="video-frame"},
(m,r)=>{r.exercises.ex1.previews[1].orientation="landscape"},
(m,r)=>{m.exercises[0].slots[0].drive_id="new"},
(m,r)=>{m.exercises[0].slots[2].repeat_of=2},
(m,r)=>{r.combined.sequence=[]},
(m,r)=>{r.hub.storyboard="old.html"},
(m,r)=>{r.exercises.ex1.flipbook={...r.exercises.ex1.flipbook,audio:"present"}},
(m,r)=>{r.storyboard.sequence=[]}];
const good=fixture();assert.deepEqual(validate(good.m,good.r),[]); for(const mutate of mutations){const {m,r}=fixture();mutate(m,r);assert.ok(validate(m,r).length)}
for(const part of [good.r.combined,good.r.storyboard,...Object.values(good.r.exercises)])part.sequence_sha256=sequenceDigest(part.sequence);assert.deepEqual(verify(good.m,good.r),[]);good.r.combined.sequence_sha256='0'.repeat(64);assert.ok(verify(good.m,good.r).length);console.log('Storyboard contract fixtures passed');
