#!/usr/bin/env node
// Diagnostic ONLY: a silent 480p hard-cut tour of independent still-card cells.
// Never describe its hard cuts as generated physical motion or owner-ready footage.
const {spawnSync} = require('child_process');
const path = require('path');
const fs = require('fs');

const presets = {
  EX01: {
    // 1200x1312, 3x2. Reuse phase 1 instead of trusting independently drawn 6.
    crops: [[0,0,400,655], [400,0,400,655], [800,0,400,655],
      [0,657,400,655], [400,657,400,655], [0,0,400,655]],
    labels: ['T01 start','T02 fold','T03 center press','T04 rise','T05 soft backbend','T06 exact T01 reuse']
  },
  EX02: {
    // 1774x887, three wide cells over two wider cells; phase 5=phase 1.
    crops: [[0,0,591,441], [591,0,591,441], [1182,0,592,441],
      [0,443,887,444], [0,0,591,441]],
    labels: ['S01 supine','S02 rising','S03 vertical','S04 lowering','S05 exact S01 reuse']
  },
  EX03: {
    // 1536x1024, three bordered cells over two bordered cells.
    crops: [[10,95,494,394], [522,95,494,394], [1033,95,494,394],
      [10,555,750,409], [10,95,494,394]],
    labels: ['B01 prone','B02 both lift','B03 both high','B04 lowering','B05 exact B01 reuse']
  },
  EX04: {
    // 1672x939, three cells over two. Phase 5=phase 1.
    crops: [[5,5,554,460], [561,5,550,460], [1115,5,550,460],
      [5,474,828,460], [5,5,554,460]],
    labels: ['U01 low','U02 rising','U03 straight-arm','U04 lowering','U05 exact U01 reuse']
  }
};

const [presetName, source, output] = process.argv.slice(2);
if (!presets[presetName] || !source || !output || !fs.existsSync(source)) {
  console.error('Usage: node tools/chart2-still-flipbook.js EX01|EX02|EX03|EX04 source.png output.mp4');
  process.exit(2);
}
const preset = presets[presetName];
const splitPads = preset.crops.map((_,i)=>`[p${i}]`).join('');
const filters = [`[0:v]split=${preset.crops.length}${splitPads}`];
for (let i=0;i<preset.crops.length;i++) {
  const [x,y,w,h] = preset.crops[i];
  const label = preset.labels[i].replace(/:/g,'\\:').replace(/'/g, "\\'");
  filters.push(`[p${i}]crop=${w}:${h}:${x}:${y},scale=854:440:force_original_aspect_ratio=decrease:flags=lanczos,pad=854:480:(ow-iw)/2:0:white,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='${label}':fontcolor=black:fontsize=21:x=(w-text_w)/2:y=450,fps=12,trim=duration=0.75,setpts=PTS-STARTPTS,format=yuv420p[v${i}]`);
}
filters.push(preset.crops.map((_,i)=>`[v${i}]`).join('')+`concat=n=${preset.crops.length}:v=1:a=0[out]`);
const args=['-hide_banner','-loglevel','error','-y','-loop','1','-framerate','12','-i',source,
  '-filter_complex',filters.join(';'),'-map','[out]','-r','12','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-an','-movflags','+faststart',output];
const result=spawnSync('ffmpeg',args,{encoding:'utf8',maxBuffer:2*1024*1024});
if (result.status!==0) {console.error(result.stderr || result.stdout);process.exit(result.status||1);}
console.log(path.basename(output)+' created: '+preset.crops.length+' hard-cut STILL cells at 480p, no audio.');
