#!/usr/bin/env node
/**
 * Update Chart 2's existing owner-private single-pane storyboard with the exact
 * selected native-image TEST sequences. Never publish this generated HTML to
 * GitHub; it embeds private source-derived thumbnails and silent MP4 bytes.
 */
const fs=require('fs');
const path=require('path');
const cp=require('child_process');
const crypto=require('crypto');

const root=path.resolve(__dirname,'..');
const exp=path.join(root,'photo-traveler/experiments/2026-11-30-chart2');
const originalFile=path.join(exp,'current_single_pane_original_untracked.html');
const priorNativeFile=['current_onepane_native_before_anatomy_untracked.html','current_onepane_native_before_soft_retake_untracked.html']
  .map(name=>path.join(exp,name)).find(file=>fs.existsSync(file));
const oldFile=fs.existsSync(originalFile)?originalFile:priorNativeFile;
const output=path.join(exp,'00_CHART2_CURRENT_SINGLE_PANE_NATIVE_HIGHRES_TEST_PRIVATE.html');
const flipDir=path.join(exp,'native_generated_flipbooks');
const manifest=require(path.join(root,'photo-traveler/chart2_v1x_native_highres_stills_TEST.json'));
if(!fs.existsSync(oldFile))throw Error('Download the current private Chart 2 one-pane HTML before rebuilding.');
const raw=fs.readFileSync(oldFile,'utf8');
if(!raw.includes('MARK <span style="color:#e9bc85">1.6</span> / CHART 2'))throw Error('Wrong existing one-pane source');
const priorNative=raw.includes('id="nativeCombined"');
const defs=[
  {key:'c2_01_toe_press',label:'01 · Toe press',name:'Toe reach and gentle center press',id:'ex01',short:'EX01',summary:'Owner B Soft Knees selection, latest high-res set: T01 straight, nearly parallel arms with soft narrow shoulders → NEW G T02 visibly shallower first hip hinge, knees softly bent, fingertips mid-shin → retained F T03 deeper pulse, knees nearly straight, fingers near shoes → exact T01 overhead reuse → T05 same soft-shouldered gentle back reach → exact T01 return.',qa:'Owner correction G: T02 and T03 now show an obvious progression at 480p without lengthening arm segments; the accepted standing T01/T04/T06 and backbend T05 are unchanged. At the low T03, the right hand is nearer the angled forward shoe as Charles explicitly accepts. Independent post-retake anatomy/form QA and owner acceptance are still open. Still cuts are not exercise motion.'},
  {key:'c2_02_full_situp',label:'02 · Sit-up',name:'Full straight-leg sit-up',id:'ex02',short:'EX02',summary:'Fully supine → rising without hand push → torso vertical while seated → lower → exact supine return.',qa:'Supine head-lift and mistaken standing peak were rejected and replaced. Confirm heel grounding and leg spacing independently.'},
  {key:'c2_03_both_leg_extension',label:'03 · Extension',name:'Prone both-leg back extension',id:'ex03',short:'EX03',summary:'Prone start → both legs begin rising → higher head/shoulder and two-leg peak → lower → exact prone return.',qa:'Weak initial peak was held. The higher retake now shows two airborne shoes; continuous motion still requires proof.'},
  {key:'c2_04_standard_pushup',label:'04 · Push-up',name:'Standard palms-and-toes push-up',id:'ex04',short:'EX04',summary:'Owner-directed deeper low U01 with chest close to floor on palms and toes → elbows extending U02 → straight-arm top U03 → exact U02 lowering → exact deep-low U01 return U05.',qa:'Current deeper U01/U05 keeps young unmuscular Mark, his black wristband, both hands and grounded shoe toes, with knees off floor. Check far elbow, chest clearance, face/body continuity and sequence scale. Independent anatomy/pediatric form and owner acceptance remain open.'},
  {key:'c2_05B_astride_jumps',label:'05B · Astride',name:'Two-hop astride jump',id:'ex05b',short:'EX05B',summary:'Feet together → outward airborne hop → astride landing arms slightly above shoulders → inward airborne hop → exact feet-together return.',qa:'J02 and J03 were retaken for excessively rounded deltoids. Watch proportion consistency; two jump stills are not verified motion.'}
];
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
const digest=buf=>crypto.createHash('sha256').update(buf).digest('hex');
const ffmpeg=args=>cp.execFileSync('ffmpeg',['-hide_banner','-loglevel','error',...args],{encoding:'buffer',maxBuffer:16*1024*1024});
let seconds=0;
const starts=[];
const extraInputs=[];
const sections=[];
const chapter=[];
let poster=null;
for(const def of defs){
  const entry=manifest.exercises[def.key];
  const media=manifest.native_480p_still_flipbooks[def.key];
  const mp4=path.join(flipDir,`chart2_${def.key}_NATIVE_HIGHRES_480p_HARD_CUT_TEST_2026-12-01.mp4`);
  const bytes=fs.readFileSync(mp4);
  if(digest(bytes)!==media.sha256)throw Error('Stale native flipbook: '+def.key);
  extraInputs.push(mp4);
  starts.push(seconds);
  chapter.push(`<button class="native-chapter" type="button" data-native-time="${seconds.toFixed(3)}">${esc(def.label)}<span>${seconds.toFixed(1)} s</span></button>`);
  const cards=[];
  for(let i=0;i<entry.chronological_slots.length;i++){
    const slot=entry.chronological_slots[i];
    const src=manifest.selected_native_stills[slot.source_name];
    if(slot.source_sha256!==src.sha256||slot.drive_id!==src.drive_id)throw Error('Slot mismatch: '+slot.source_name);
    const p=path.join(root,src.repo_relative_original);
    if(digest(fs.readFileSync(p))!==src.sha256)throw Error('Native PNG checksum mismatch: '+p);
    // Still-image preview is extracted from the exact selected native-source
    // silent 480p flipbook. It is not a contact-card crop or a new pose.
    const jpg=ffmpeg(['-ss',((i+.5)*.8).toFixed(2),'-i',mp4,'-frames:v','1','-f','image2pipe','-vcodec','mjpeg','-q:v','5','pipe:1']);
    if(!poster)poster='data:image/jpeg;base64,'+jpg.toString('base64');
    const suffix=slot.exact_repeat_of?`<span class="native-reuse">Exact repeat of slot ${slot.exact_repeat_of}</span>`:'<span class="native-unique">Distinct native PNG</span>';
    cards.push(`<article class="native-pose"><a href="${esc(src.private_url)}" target="_blank" rel="noopener" aria-label="Open ${esc(slot.source_name)} high resolution"><img loading="lazy" src="data:image/jpeg;base64,${jpg.toString('base64')}" alt="Native 480p preview for ${esc(slot.source_name)}"></a><div class="native-pose-body"><strong>${i+1}. ${esc(slot.source_name.replace(/^EX\d{2}B?_/,'' ).replaceAll('_',' ').toLowerCase())}</strong>${suffix}<small>Mark 1.6 · TEST · not owner approved</small></div></article>`);
  }
  const d=Number((entry.chronological_slots.length*.8).toFixed(3));
  sections.push(`<section class="panel native-exercise" id="native-${def.id}"><div class="native-heading"><div><div class="kicker">${esc(def.short)} · high-resolution original sequence</div><h3>${esc(def.name)}</h3></div><span class="pill test">NATIVE STILL TEST</span></div><p>${esc(def.summary)}</p><div class="native-links"><button type="button" data-native-time="${seconds.toFixed(3)}">Play this exercise in the top reel</button><a href="${esc(media.private_url)}" target="_blank" rel="noopener">Open its private 480p flipbook</a></div><div class="native-poses">${cards.join('')}</div><p class="caution"><b>Form watch:</b> ${esc(def.qa)}</p></section>`);
  seconds+=d;
}
const args=extraInputs.flatMap(p=>['-i',p]);
const labels=defs.map((_,i)=>`[${i}:v]`).join('');
const combinedPath=path.join(exp,'native_generated_flipbooks/chart2_all_five_NATIVE_HIGHRES_480p_COMBINED_HARD_CUT_TEST_2026-12-01.mp4');
cp.execFileSync('ffmpeg',['-hide_banner','-loglevel','error','-y',...args,'-filter_complex',`${labels}concat=n=${defs.length}:v=1:a=0[out]`,'-map','[out]','-c:v','libx264','-crf','22','-preset','fast','-pix_fmt','yuv420p','-r','24','-an','-movflags','+faststart',combinedPath]);
const combined=fs.readFileSync(combinedPath);
cp.execFileSync('ffmpeg',['-v','error','-i',combinedPath,'-f','null','-']);
const video='data:video/mp4;base64,'+combined.toString('base64');
const combinedUrl=manifest.combined_native_480p_still_flipbook.private_url;
const lead=`<section class="panel" id="native"><div class="kicker">Start here · current native source sequence</div><h2>All five high-resolution still flipbooks, in order</h2><div class="review-hero"><div><video id="nativeCombined" controls playsinline preload="metadata" poster="${poster}" src="${video}"></video><div class="timeline native-timeline">${chapter.join('')}</div><p class="subnote">26 exact source slots drawn from 17 independently generated native high-resolution PNGs. Silent 854×480 H.264 hard cuts. This is NOT continuous generated exercise motion or release approval. Click a chapter to start that exercise; scroll below for every selected phase.</p><p class="subnote"><a href="${esc(combinedUrl)}" target="_blank" rel="noopener">Open the combined flipbook directly in private Google Drive</a> if your phone does not play the embedded version.</p></div><aside><div class="small-rail"><span class="pill test">v1.x TEST · NOT APPROVED</span><span class="pill selected">17 native originals</span></div><h3>Fast review</h3><ul class="checklist"><li><strong>Identity and body</strong> Ordinary young Mark, no muscular deltoids or older face when his arms rise.</li><li><strong>Physics in stills</strong> Clear airborne outward/inward astride jump phases; seated sit-up peak; both blue shoes in extension.</li><li><strong>Scale and frame</strong> Watch for unnatural grow/shrink between successive phases, shoes and full head staying in view.</li><li><strong>Next gate</strong> Independent form, anatomy and child-safe exercise review precede any motion-video work.</li></ul><a href="https://github.com/cwarloe/5BX/pull/148" target="_blank" rel="noopener">Current draft production record</a></aside></div></section><div class="chapter-row" id="native-poses"><div><div class="kicker">Source-of-truth frame order · all selected high-res singles</div><h2>Every pose in its exercise sequence</h2></div><p>Tap any preview only if you want its full-resolution original. No image-by-image review is required.</p></div>${sections.join('')}<details class="panel native-history" id="history"><summary><strong>Earlier low-resolution cards and scale check</strong> · preserved for comparison</summary>`;
const styles=`\n/* Current Chart 2 native high-resolution one-pane review */\n.native-exercise{scroll-margin-top:14px}.native-heading{display:flex;align-items:start;justify-content:space-between;gap:12px;flex-wrap:wrap}.native-heading h3{font-size:1.45rem;margin:6px 0 10px;color:#2d4a36}.native-poses{display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:10px;margin-top:13px}.native-pose{min-width:0;border:1px solid #d5dcd0;border-radius:9px;background:white;overflow:hidden}.native-pose a{display:block;aspect-ratio:854/480;background:white}.native-pose img{width:100%;height:100%;object-fit:contain;display:block}.native-pose-body{padding:9px 11px}.native-pose-body strong{display:block;font-size:.78rem;color:#354b3b}.native-pose-body small{display:block;color:#6d786d;font-size:.65rem;margin-top:3px}.native-unique,.native-reuse{display:inline-block;margin-top:5px;font-size:.68rem;border-radius:4px;padding:2px 5px}.native-unique{background:#e4f4e9;color:#2f6747}.native-reuse{background:#fff2db;color:#815721}.native-links{display:flex;flex-wrap:wrap;gap:9px}.native-links a,.native-links button{color:#29543f;background:#e7f0e6;border:1px solid #b7cbbb;border-radius:6px;font:inherit;font-size:.82rem;padding:8px 11px;text-decoration:none;cursor:pointer}.native-chapter{flex:1;min-width:0;border:0;border-radius:7px;background:#dae7da;color:#294936;padding:9px 4px;font-size:.77rem;font-weight:850;cursor:pointer}.native-chapter span{display:block;font-size:.67rem;font-weight:500}.native-chapter:hover,.native-chapter.active{background:#2e604c;color:#fff}.native-history>summary{cursor:pointer;font-size:1.1rem;padding:5px 0 10px}.native-history .panel{box-shadow:none}.native-timeline{flex-wrap:wrap}.native-timeline button{min-width:110px}@media(max-width:630px){.native-poses{grid-template-columns:repeat(2,minmax(0,1fr));gap:7px}.native-pose-body{padding:7px}.native-chapter{flex:1 0 31%;font-size:.72rem}}\n`;
let html=raw;
if(priorNative){
  const start=html.indexOf('<section class="panel" id="native">');
  const end=html.indexOf('  <section class="panel" id="watch">',start);
  if(start<0||end<0)throw Error('Existing native one-pane markers missing: refusing to duplicate the current review.');
  html=html.slice(0,start)+lead+'\n'+html.slice(end);
}else{
html=html.replace('</style>',styles+'</style>');
html=html.replace('<title>Mark v1.6 · Chart 2 · Single-Pane Review</title>','<title>Mark v1.6 · Chart 2 · Current Native High-Res Single Pane</title>');
html=html.replace(/<p>One pane of glass: five low-resolution exercise studies,[^<]+<\/p>/,'<p>One pane of glass: 17 native high-resolution photographs across 26 ordered phases, a combined silent flipbook, exercise-by-exercise pose previews and concise form QA. Older low-resolution cards remain below as history.</p>');
html=html.replace('<a href="#watch">Play combined flipbook</a>','<a href="#native">Play native flipbook</a><a href="#native-poses">All high-res poses</a><a href="#history">Previous low-res cards</a>');
html=html.replace('<a href="#scale">Check scale</a><a href="#cards">See all raw cards</a>','');
html=html.replace('<div class="stat"><b>5</b><span>New exercise cards</span></div>','<div class="stat"><b>5</b><span>Native exercise sequences</span></div>');
html=html.replace('<div class="stat"><b>26</b><span>Illustrated source positions</span></div>','<div class="stat"><b>26</b><span>Ordered source positions</span></div>');
html=html.replace('<div class="stat"><b>20.25 s</b><span>Combined still-frame reel</span></div>','<div class="stat"><b>17</b><span>Unique native high-res images</span></div>');
html=html.replace('<div class="stat"><b>480p</b><span>TEST preview, not final video</span></div>','<div class="stat"><b>480p</b><span>Silent still-cut TEST only</span></div>');
html=html.replace('  <section class="panel" id="watch">',lead+'\n  <section class="panel" id="watch">');
html=html.replace('  <section class="panel" id="shared">','</details>\n  <section class="panel" id="shared">');
html=html.replace('<div class="kicker">Next production gate</div>','<div class="kicker">Current production gate</div>');
html=html.replace('<h2>Pick poses first; promote to native high-res second</h2>','<h2>Native high-resolution stills generated · video remains blocked</h2>');
html=html.replace('<p><b>Ready for human low-res sequence review:</b> all five complete cards and their sequential preview are preserved, and the source files were checked against stored SHA-256 digests.</p>','<p><b>Current native still TEST:</b> 17 independent high-resolution originals selected across 26 ordered slots. Five per-exercise native-source flipbooks and the combined cut are visible above. Retakes replaced five first-attempt defects.</p>');
html=html.replace(/<p><b>Not yet ready for final video:<\/b>[^<]*<\/p>/,'<p><b>Still not a finished video:</b> independent anatomy, character consistency and child-safe exercise-form QA and owner still acceptance remain open. No continuous generated-motion QA, final loop, publication permission or DONE.</p>');
html=html.replace(/<footer class="bottom">[^<]*<\/footer>/,'<footer class="bottom">Charles Fit Club · Mark v1.6 · Chart 2 · Current native still TEST · private owner review only; not published or approved exercise motion.</footer>');
}
const nativeScript=`\n<script>\n(()=>{const v=document.getElementById('nativeCombined');const buttons=Array.from(document.querySelectorAll('[data-native-time]'));if(!v)return;buttons.forEach(b=>b.addEventListener('click',()=>{v.currentTime=Number(b.dataset.nativeTime);v.play().catch(()=>{});document.getElementById('native').scrollIntoView({behavior:'smooth'});}));v.addEventListener('timeupdate',()=>{const t=v.currentTime;const starts=${JSON.stringify(starts)};const i=starts.reduce((idx,s,j)=>t>=s?j:idx,0);document.querySelectorAll('.native-chapter').forEach((b,j)=>b.classList.toggle('active',j===i));});})();\n</script>\n`;
if(priorNative){
  const scriptStart=html.lastIndexOf('<script>\n(()=>{const v=document.getElementById(\'nativeCombined\')');
  const scriptEnd=html.indexOf('</script>',scriptStart);
  if(scriptStart<0||scriptEnd<0)throw Error('Cannot safely replace old native playback script');
  html=html.slice(0,scriptStart)+nativeScript+html.slice(scriptEnd+'</script>'.length);
}else html=html.replace('</body>',nativeScript+'</body>');
if(!html.includes('id="native-poses"')||!html.includes('id="history"')||!html.includes('id="nativeCombined"'))throw Error('One-pane insertion failed');
if((html.match(/id="nativeCombined"/g)||[]).length!==1||(html.match(/id="native-ex01"/g)||[]).length!==1)throw Error('Duplicate native review sections');
fs.writeFileSync(output,html);
console.log(JSON.stringify({output,bytes:Buffer.byteLength(html),combined_mp4:combinedPath,combined_sha256:digest(combined),exercises:defs.length,slots:defs.reduce((s,d)=>s+manifest.exercises[d.key].chronological_slots.length,0),has_private_media:true}));
