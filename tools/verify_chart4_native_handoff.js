#!/usr/bin/env node
// Fail-closed reconciliation of 35 Chart 4 chronological frames to 29 exact
// native PNG identities. Optional source map checks local bytes + video files.
'use strict';
const fs=require('node:fs');
const path=require('node:path');
const crypto=require('node:crypto');
const cp=require('node:child_process');
const root=path.resolve(__dirname,'..');
const manifest=JSON.parse(fs.readFileSync(path.join(root,'photo-traveler/chart4_native_highres_current_TEST.json'),'utf8'));
const args=process.argv.slice(2);
function option(key){const i=args.indexOf(key);return i>=0?args[i+1]:null;}
function fail(msg){throw Error('Chart 4 native handoff FAIL: '+msg);}
function assert(condition,msg){if(!condition)fail(msg);}
const expected={
  '01':['T01','T02','T03','T04','T05','T06','T07'],
  '02':['S01','S02','S03','S04','S05'],
  '03':['B01','B02','B03','B04'],
  '04':['P01','P02','P03','P04','P05'],
  '05':['R01','R02','R03','R04','R05','EXIT','REENTER'],
  '06':['J01','J02','J03','J04','J05','J06','J07']
};
const returns={'04_EX01_T07':'04_EX01_T01','04_EX02_S05':'04_EX02_S01','04_EX03_B04':'04_EX03_B01','04_EX04_P05':'04_EX04_P01','04_EX05_R05':'04_EX05_R01','04_EX06_J07':'04_EX06_J01'};
const all=Object.entries(expected).flatMap(([ex,phases])=>phases.map(phase=>({exercise:ex,phase})));
const sources=manifest.production_assets, slots=manifest.chronological_slots;
assert(manifest.gates.video.startsWith('HOLD'),'video gate must remain held');
assert(manifest.number_distinct_native_sources===29&&sources.length===29,'29 native PNGs required');
assert(manifest.number_chronological_slots===35&&slots.length===35,'35 chronological phases required');
assert(new Set(sources.map(s=>s.name)).size===29,'source names must be distinct');
assert(new Set(sources.map(s=>s.sha256)).size===29,'source pixel bytes must be distinct');
const sourceMap=new Map(sources.map(s=>[s.name,s]));
for(let i=0;i<all.length;i++){
  const a=all[i],s=slots[i],name=`04_EX${a.exercise}_${a.phase}`,canonical=(returns[name]||name)+'.png';
  assert(s.exercise===a.exercise&&s.phase===a.phase,`slot ${i+1} position mismatch`);
  assert(s.source===canonical,`${name} expected ${canonical}, got ${s.source}`);
  assert(s.return_reuse===Boolean(returns[name]),`${name} return flag mismatch`);
  const source=sourceMap.get(s.source);
  assert(Boolean(source),`missing native PNG ${s.source}`);
  assert(s.source_sha256===source.sha256 && s.source_drive_id===source.drive_id,`source hash or Drive ID drift at ${name}`);
  assert(/^[a-f0-9]{64}$/.test(s.source_sha256),`invalid SHA for ${name}`);
}
const local=option('--source-map');
if(local){
  const pairs=JSON.parse(fs.readFileSync(path.resolve(local),'utf8'));
  assert(pairs.length===29,'local source map must have 29 rows');
  for(const {name,path:src,id} of pairs){
    const expectedSource=sourceMap.get(name+'.png');
    assert(expectedSource,`unknown local source ${name}`);
    assert(id===expectedSource.drive_id,`Drive ID mismatch for ${name}`);
    const hash=crypto.createHash('sha256').update(fs.readFileSync(src)).digest('hex');
    assert(hash===expectedSource.sha256,`native PNG byte mismatch for ${name}`);
  }
}
const preview=option('--review-dir');
if(preview){
  const dir=path.resolve(preview);
  for(let i=1;i<=6;i++){
    const p=path.join(dir,`04_EX0${i}_native_flipbook_480p_TEST.mp4`);
    assert(fs.existsSync(p),`missing current EX0${i} native MP4`);
  }
  const combined=path.join(dir,'04_ALL_native_review_480p_TEST.mp4');
  assert(fs.existsSync(combined),'missing current combined native MP4');
  const probe=JSON.parse(cp.execFileSync('ffprobe',['-v','error','-show_entries','stream=width,height,r_frame_rate:format=duration','-of','json',combined],{encoding:'utf8'}));
  assert(probe.streams[0].width===854&&probe.streams[0].height===480&&probe.streams[0].r_frame_rate==='24/1','expected 854x480 24fps');
  assert(Number(probe.format.duration)>17.9&&Number(probe.format.duration)<18.2,'combined duration must be 18s');
}
assert(manifest.review_files.filter(x=>x.name.endsWith('.mp4')).length===7,'six + combined current review MP4s required');
console.log(`PASS Chart 4: ${sources.length} native bytes, ${slots.length} chronological phases, six exact returns${local?', verified local PNG bytes':''}${preview?', verified seven MP4s':''}; video remains on HOLD.`);
