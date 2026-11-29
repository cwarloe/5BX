#!/usr/bin/env node
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const cp = require('node:child_process');
const root = path.resolve(__dirname, '..');
const canonical = JSON.parse(fs.readFileSync(path.join(root, 'photo-traveler/chart1_v1x_native_video_inputs_TEST.json')));
const head = cp.execFileSync('git',['rev-parse','HEAD'],{cwd:root,encoding:'utf8'}).trim();
const dir = fs.mkdtempSync(path.join(os.tmpdir(),'5bx-preflight-test-'));
const script = path.join(root,'tools/generation-preflight.js');
function run(overrides) {
  const pose = canonical.exercises['05B_small_scissors'].frames.map(f=>f.id);
  const base = {
    repo_head:head,exercise:'05B_small_scissors',
    identity_master_drive_id:canonical.identity_master.drive_id,
    identity_master_sha256:canonical.identity_master.sha256,
    identity_attached_as_image:true,
    pose_drive_ids:pose,attached_pose_drive_ids:[...new Set(pose)],
    pose_attached_as_images:true,
    provider:'Flow',model:'Omni 1.2 Flash',
    prompt:'Animate the same approved Mark with modest switching scissor hops.',
    visual_review:{white_background:true,correct_mark:true,correct_pose_order:true,reviewer:'test'},
    latest_traveler_reviewed:true,open_prs_reviewed:true,
    local_source_files:{}
  };
  const plan = {...base,...overrides};
  const p = path.join(dir,'plan.json');
  fs.writeFileSync(p,JSON.stringify(plan));
  const result=cp.spawnSync(process.execPath,[script,'--plan',p],{encoding:'utf8'});
  assert.equal(result.status,1,'Unsafe plan must fail closed');
  return JSON.parse(result.stdout).errors.join('; ');
}
try {
  assert.match(run({}),/Missing local original/);
  assert.match(run({identity_master_drive_id:'legacy'}),/Identity is not approved/);
  assert.match(run({pose_drive_ids:['old-pose']}),/Pose IDs or order/);
  assert.match(run({attached_pose_drive_ids:[]}),/Actual attached pose images/);
  assert.match(run({repo_head:'0'.repeat(40)}),/differs from current HEAD/);
  assert.match(run({visual_review:{white_background:false}}),/White-background/);
  assert.match(run({latest_traveler_reviewed:false}),/Traveler and open PRs/);
  assert.match(run({provider:''}),/Actual image\/video provider name/);
  console.log('PASS: eight unsafe preflight cases rejected');
} finally {
  fs.rmSync(dir,{recursive:true,force:true});
}
