#!/usr/bin/env node
/** Robbie 1961 paid-clip check. Fails closed. Never generates or uploads.
 *  node tools/robbie-preflight.js --plan plan.json [--receipt out.json] */
'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto'),cp=require('child_process');
const root=path.resolve(__dirname,'..'),rel='photo-traveler/robbie/chart2_flow_inputs_TEST.json';
const arg=n=>{const i=process.argv.indexOf(n);return i<0?null:process.argv[i+1]};
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
function check(plan,man,head,committed,working){
  const e=[],a=(ok,m)=>{if(!ok)e.push(m)};
  a(committed===working,'Manifest differs from the committed version');
  a(plan.repo_head===head,'repo_head is not the current commit');
  a(man.character==='Robbie 1961'&&man.status==='TEST','Wrong character or status');
  const c=man.clips&&Object.hasOwn(man.clips,plan.clip)?man.clips[plan.clip]:null;a(c,'Clip is not in the manifest');
  if(c){
    a(plan.start===c.start&&plan.end===c.end,'Start or end picture does not match the manifest');
    for(const k of [c.start,c.end]){const s=man.stills[k];a(s,'Unknown still '+k);if(!s)continue;
      try{a(sha(fs.readFileSync(plan.local_files[k]))===s.sha256,'Picture bytes do not match: '+k)}catch(_){a(false,'Missing local picture: '+k)}}
    a(Number(plan.credits)>0&&Number(plan.credits)<=c.max_credits,'Credit cost missing or above the clip limit');
    a(Number(plan.credits)+Number(plan.spent)<=man.budget_credits,'Total would exceed the approved budget');
  }
  a(typeof plan.prompt==='string'&&plan.prompt.length>80,'Prompt missing');
  a(!/\b(bounc\w*|spring\w*|snap\w*|explosive\w*)\b/i.test(plan.prompt||''),'Prompt uses a word that exaggerates the movement');
  for(const k of ['face_matches','collar_and_sleeve_rings','high_tops_both_feet','safe_form','same_camera'])a(plan.review&&plan.review[k]===true,'Not reviewed: '+k);
  return e;}
module.exports={check,sha};
if(require.main===module){
  const plan=JSON.parse(fs.readFileSync(arg('--plan'),'utf8')),w=fs.readFileSync(path.join(root,rel));let c='',h='';
  try{c=sha(cp.execFileSync('git',['show','HEAD:'+rel],{cwd:root}));h=cp.execFileSync('git',['rev-parse','HEAD'],{cwd:root,encoding:'utf8'}).trim()}catch(_){}
  const e=check(plan,JSON.parse(w),h,c,sha(w)),r={status:e.length?'FAIL':'PASS',clip:plan.clip,credits:plan.credits,errors:e,repo_head:h,prompt:plan.prompt,checked_at:new Date().toISOString()};
  if(arg('--receipt'))fs.writeFileSync(arg('--receipt'),JSON.stringify(r,null,1));console.log(r.status,e.join('; '));process.exit(e.length?1:0);}
