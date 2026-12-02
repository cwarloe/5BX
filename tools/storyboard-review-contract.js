'use strict';
const fs=require('node:fs');
const crypto=require('node:crypto');
function validate(m,r){
 const errors=[];const need=(ok,msg)=>{if(!ok)errors.push(msg)}; const sha=s=>typeof s==="string"&&/^[a-f0-9]{64}$/.test(s); const id=s=>typeof s==="string"&&/^[A-Za-z0-9_-]+$/.test(s); const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 need(m.mark_version==="1.6","identity must be Mark v1.6");need(Number.isInteger(m.chart)&&m.chart>=1&&m.chart<=6,"chart 1–6 required");need(Array.isArray(m.exercises)&&m.exercises.length>0,"ordered exercises required");
 const ordered=[];const names=new Set();
 for(const e of m.exercises||[]){
  need(!names.has(e.id)&&id(e.id),"duplicate/invalid exercise ID");names.add(e.id);
  need(["portrait","landscape"].includes(e.orientation),`${e.id}: orientation required`);
  need(["native","low-res"].includes(e.stage),`${e.id}: stage required`);
  need(Array.isArray(e.slots)&&e.slots.length>0,`${e.id}: empty slots`);
  const seq=(e.slots||[]).map((s,i)=>{
   need(s.index===i+1&&id(s.drive_id)&&sha(s.sha256)&&!!s.phase,`${e.id}: invalid slot ${i+1}`);
   if(s.repeat_of!=null){const p=e.slots[s.repeat_of-1];need(Number.isInteger(s.repeat_of)&&s.repeat_of>=1&&s.repeat_of<=i&&p?.drive_id===s.drive_id&&p?.sha256===s.sha256,`${e.id}: repeat mismatch at ${i+1}`)}
   return [e.id,s.index,s.drive_id,s.sha256];
  });ordered.push(...seq);
  const actual=r.exercises?.[e.id];
  need(!!actual,`${e.id}: missing receipt`); if(!actual)continue;
  need(eq(actual.sequence,seq),`${e.id}: stale flipbook sequence`);
  need(id(actual.flipbook?.drive_id)&&sha(actual.flipbook?.sha256)&&actual.flipbook?.codec==="h264"&&actual.flipbook?.audio==="none"&&actual.flipbook?.decode==="PASS",`${e.id}: invalid flipbook declaration`);
  need(Array.isArray(actual.previews)&&actual.previews.length===seq.length,`${e.id}: preview count mismatch`);
  for(let i=0;i<seq.length;i++){const p=actual.previews?.[i],s=e.slots[i];need(p?.index===s.index&&p?.drive_id===s.drive_id&&p?.source_sha256===s.sha256,`${e.id}: stale preview ${i+1}`);need(p?.orientation===e.orientation,`${e.id}: mixed preview orientation ${i+1}`);need(e.stage!=="native"||["native-original","native-derived"].includes(p?.kind),`${e.id}: non-native preview ${i+1}`)}
 }
 need(eq(r.combined?.sequence,ordered),"combined sequence mismatch");need(id(r.combined?.drive_id)&&sha(r.combined?.sha256)&&r.combined?.codec==="h264"&&r.combined?.audio==="none"&&r.combined?.decode==="PASS","invalid combined flipbook declaration");
 need(eq(r.storyboard?.sequence,ordered),"storyboard sequence mismatch");need(r.storyboard?.chart===m.chart,"storyboard chart mismatch");need(r.hub?.chart===m.chart&&r.hub?.storyboard===r.storyboard?.url&&r.hub?.combined_drive_id===r.combined?.drive_id,"hub links stale");
 return errors;
}
function sequenceDigest(sequence){return crypto.createHash('sha256').update(JSON.stringify(sequence)).digest('hex')}
function verify(m,r){const errors=validate(m,r); const expected=sequenceDigest((m.exercises||[]).flatMap(e=>(e.slots||[]).map(s=>[e.id,s.index,s.drive_id,s.sha256]))); if(r.storyboard?.sequence_sha256!==expected||r.combined?.sequence_sha256!==expected)errors.push('combined/storyboard source sequence digest mismatch');for(const e of m.exercises||[]){const a=r.exercises?.[e.id];if(a?.sequence_sha256!==sequenceDigest((e.slots||[]).map(s=>[e.id,s.index,s.drive_id,s.sha256])))errors.push(e.id+': exercise source sequence digest mismatch')}return errors}
module.exports={validate,verify,sequenceDigest};
if(require.main===module){try{const [m,r]=process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')));const errors=verify(m,r);if(errors.length){console.error(errors.join('\n'));process.exitCode=1}else console.log('PASS: review metadata agrees; media and browser QA still required')}catch(e){console.error(e.message);process.exitCode=1}}
