#!/usr/bin/env node
/**
 * Render PRIVATE 480p hard-cut still diagnostics from exact Chart 2 native PNGs.
 * No optical flow, interpolation, generative motion or audio is added.
 * The approved source hashes, including return-frame byte reuse, are checked first.
 */
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const cp = require('child_process');

const root = path.resolve(__dirname, '..');
const manifest = require(path.join(root, 'photo-traveler/chart2_v1x_native_highres_stills_TEST.json'));
const outDir = path.join(root, 'photo-traveler/experiments/2026-11-30-chart2/native_generated_flipbooks');
fs.mkdirSync(outDir, {recursive: true});
const duration = 0.8;
const fps = 24;

// Native imagegen outputs have different physical canvas margins. These are
// fixed per-phase camera framing adjustments for a TEST hard-cut diagnostic;
// the original high-resolution PNG bytes are not edited or replaced.
const cameras = {
  c2_01_toe_press: [{s:.23,b:446},{s:.23,b:446},{s:.23,b:446},{s:.23,b:446},{s:.23,b:446},{s:.23,b:446}],
  c2_02_full_situp: [{s:.43,b:422},{s:.43,b:422},{s:.43,b:422},{s:.43,b:422},{s:.43,b:422}],
  c2_03_both_leg_extension: [{s:.36,b:427},{s:.36,b:427},{s:.50,b:427},{s:.36,b:427},{s:.36,b:427}],
  c2_04_standard_pushup: [{s:.50,b:437},{s:.50,b:437},{s:.50,b:437},{s:.50,b:437},{s:.50,b:437}],
  c2_05B_astride_jumps: [{s:.23,b:444},{s:.31,b:416},{s:.35,b:444},{s:.245,b:420},{s:.23,b:444}]
};

function run(cmd, args){return cp.execFileSync(cmd,args,{cwd:root,encoding:'utf8',stdio:['ignore','pipe','pipe']}).trim();}
function sha256(p){return crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');}
function bbox(p){
  const [iw,ih] = run('identify',['-format','%w %h',p]).split(' ').map(Number);
  const s = run('convert',[p,'-colorspace','Gray','-threshold','85%','-trim','-format','%wx%h%O','info:']);
  const match = s.match(/^(\d+)x(\d+)\+(\d+)\+(\d+)$/);
  if(!match) throw new Error('Could not bound white-studio subject: '+p+' '+s);
  const [w,h,x,y] = match.slice(1).map(Number);
  return {iw,ih,w,h,x,y};
}
function fit(p,cam){
  const b=bbox(p), margin=24;
  const x=Math.max(0,b.x-margin), y=Math.max(0,b.y-margin);
  const w=Math.min(b.iw,x+b.w+2*margin)-x;
  const h=Math.min(b.ih,y+b.h+2*margin)-y;
  const sw=Math.round(w*cam.s),sh=Math.round(h*cam.s);
  const px=Math.round((854-sw)/2),py=Math.round(cam.b-(b.y+b.h-y)*cam.s);
  if(sw>854||sh>480||px<0||py<0||px+sw>854||py+sh>480) throw new Error(`Invalid framing ${p}: ${JSON.stringify({b,cam,sw,sh,px,py})}`);
  return {filter:`crop=${w}:${h}:${x}:${y},scale=${sw}:${sh}:flags=lanczos,pad=854:480:${px}:${py}:color=white`,bbox:b,cam,display:{sw,sh,px,py}};
}

const wants=process.argv.slice(2).filter(x=>!x.startsWith('--'));
for(const [key,exercise] of Object.entries(manifest.exercises)){
  if(wants.length && !wants.includes(key)) continue;
  const slots=exercise.chronological_slots;
  const inputs=[],filters=[],csv=['slot_index,pose,sha256,drive_id,repeat_of,scale,bbox_bottom,local_source'];
  for(let i=0;i<slots.length;i++){
    const slot=slots[i],source=manifest.selected_native_stills[slot.source_name];
    const p=path.join(root,source.repo_relative_original);
    if(!fs.existsSync(p)) throw new Error('Missing private source: '+p);
    if(sha256(p)!==slot.source_sha256 || slot.source_sha256!==source.sha256) throw new Error('SHA mismatch '+p);
    const cam=cameras[key][i],f=fit(p,cam);
    inputs.push('-loop','1','-framerate',String(fps),'-t',String(duration),'-i',p);
    const label=`Chart 2 ${key} / slot ${i+1} / native still CUT TEST`;
    const text=label.replace(/[\\:']/g,'');
    filters.push(`[${i}:v]${f.filter},fps=${fps},setsar=1,drawtext=text='${text}':x=16:y=14:fontsize=16:fontcolor=black,drawtext=text='NOT ACTUAL MOTION - NO OWNER APPROVAL':x=16:y=458:fontsize=14:fontcolor=black,trim=duration=${duration},setpts=PTS-STARTPTS[v${i}]`);
    csv.push([i+1,slot.source_name,slot.source_sha256,slot.drive_id,slot.exact_repeat_of??'',cam.s,cam.b,source.repo_relative_original].join(','));
  }
  const stem=`chart2_${key}_NATIVE_HIGHRES_480p_HARD_CUT_TEST_2026-12-01`;
  const out=path.join(outDir,stem+'.mp4');
  const labels=slots.map((_,i)=>`[v${i}]`).join('');
  const filter=[...filters,`${labels}concat=n=${slots.length}:v=1:a=0[out]`].join(';');
  run('ffmpeg',['-hide_banner','-loglevel','error','-y',...inputs,'-filter_complex',filter,'-map','[out]','-c:v','libx264','-crf','21','-preset','medium','-pix_fmt','yuv420p','-r',String(fps),'-an','-movflags','+faststart',out]);
  fs.writeFileSync(path.join(outDir,stem+'_source_manifest.csv'),csv.join('\n')+'\n');
  const probe=JSON.parse(run('ffprobe',['-v','error','-show_entries','stream=codec_name,codec_type,width,height:format=duration','-of','json',out]));
  const v=probe.streams.filter(s=>s.codec_type==='video');
  if(v.length!==1||v[0].codec_name!=='h264'||v[0].width!==854||v[0].height!==480||probe.streams.some(s=>s.codec_type==='audio')) throw new Error('Wrong technical profile: '+out);
  run('ffmpeg',['-v','error','-i',out,'-f','null','-']); // Full H.264 decode.
  console.log(JSON.stringify({exercise:key,path:out,sha256:sha256(out),duration:probe.format.duration,slots:slots.length,codec:'h264',audio:'none',decode:'PASS'}));
}
