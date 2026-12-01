#!/usr/bin/env node
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const cp = require('node:child_process');
const root = path.resolve(__dirname, '..');
const canonical = JSON.parse(fs.readFileSync(path.join(root, 'photo-traveler/chart1_v1x_native_video_inputs_TEST.json')));
const chart2 = JSON.parse(fs.readFileSync(path.join(root, 'photo-traveler/chart2_v1x_pose_inputs_TEST.json')));
const archived = JSON.parse(fs.readFileSync(path.join(root, 'photo-traveler/archive/pre_mark_v16_chart1_sources_TEST.json')));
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
  assert.equal(canonical.identity_master.version,'Mark v1.6');
  assert.equal(canonical.archive,'archive/pre_mark_v16_chart1_sources_TEST.json');
  assert.equal(Object.hasOwn(canonical,'legacy_identity_master'),false,'Old identity must not be live');
  assert.equal(Object.hasOwn(canonical,'legacy_v15g_floor_supplementals'),false,'Old floor refs must not be live');
  assert.deepEqual(Object.keys(archived.exercises).sort(),Object.keys(canonical.exercises).sort(),
    'All six historical exercise source maps must be preserved in the separate archive');
  for (const exercise of Object.values(canonical.exercises)) {
    assert.equal(Object.hasOwn(exercise,'historical_pre_v16'),false,'Historical frames must not be live manifest fields');
    assert(exercise.frames.every(f=>typeof f.sha256==='string' && /^[a-f0-9]{64}$/.test(f.sha256)),
      'Every active frame needs a pinned v1.6 SHA');
  }
  assert.equal(archived.prior_identity.drive_id,'1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu');
  assert.match(run({}),/Missing local original/);
  assert.match(run({identity_master_drive_id:'legacy'}),/Identity is not the current approved/);
  assert.match(run({pose_drive_ids:['old-pose']}),/Pose IDs or order/);
  assert.match(run({attached_pose_drive_ids:[]}),/Actual attached pose images/);
  assert.match(run({repo_head:'0'.repeat(40)}),/differs from current HEAD/);
  assert.match(run({visual_review:{white_background:false}}),/White-background/);
  assert.match(run({latest_traveler_reviewed:false}),/Traveler and open PRs/);
  assert.match(run({provider:''}),/Actual image\/video provider name/);
  const asset = canonical.identity_current_assets;
  const source = asset['07_prone_back_extension_start.png'];
  const validStill = {
    repo_head: head, exercise:'03_alternate_prone_leg_raise',
    generation_mode:'mark_v16_pose_candidate', output_type:'single_pose_still_candidate',
    phase:'one straight leg gently raised',
    identity_master_drive_id:canonical.identity_master.drive_id,
    identity_master_sha256:canonical.identity_master.sha256,
    identity_attached_as_image:true,
    reference_drive_ids:[source.drive_id],reference_attached_as_images:true,
    provider:'OpenAI built-in imagegen',model:'built-in imagegen',
    prompt:'Generate a single still with one straight leg lifted, using Mark v1.6.',
    visual_review:{white_background:true,correct_mark:true,correct_pose_order:true,reviewer:'test'},
    latest_traveler_reviewed:true,open_prs_reviewed:true,
    local_source_files:{
      [canonical.identity_master.drive_id]:path.join(root,canonical.identity_master.github_path),
      [source.drive_id]:path.join(root,source.github_path)
    }
  };
  const planPath=path.join(dir,'valid-still.json');
  fs.writeFileSync(planPath,JSON.stringify(validStill));
  const receiptPath=path.join(dir,'source-receipt.json');
  const approved=cp.spawnSync(process.execPath,[script,'--plan',planPath,'--receipt',receiptPath],{encoding:'utf8'});
  assert.equal(approved.status,0,approved.stdout);
  const support={role:'pose_only_edit_target',path:path.join(root,source.github_path),
    sha256:source.sha256,parent_receipt:receiptPath};
  fs.writeFileSync(planPath,JSON.stringify({...validStill,supplemental_candidate:support}));
  const editPass=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(editPass.status,0,editPass.stdout);
  fs.writeFileSync(planPath,JSON.stringify({...validStill,supplemental_candidate:{...support,sha256:'0'.repeat(64)}}));
  const editBlock=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(editBlock.status,1,'Tampered supplemental candidate must be blocked');
  assert.match(editBlock.stdout,/Supplemental candidate SHA mismatch/);
  const oldAsset={...validStill,reference_drive_ids:['1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu']};
  fs.writeFileSync(planPath,JSON.stringify(oldAsset));
  const blocked=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(blocked.status,1,'Historical image must not pass the still-candidate gate');
  assert.match(blocked.stdout,/distinct current Mark v1.6 approved assets/);
  const cardPlan={...validStill,
    generation_mode:'mark_v16_pose_selection_card',
    output_type:'low_res_pose_selection_card',
    card_slots:['L01','L02','L03','L04','L05'],
    motion_inventory_reviewed:true
  };
  delete cardPlan.phase;
  fs.writeFileSync(planPath,JSON.stringify(cardPlan));
  const cardReceiptPath=path.join(dir,'source-card-receipt.json');
  const cardPass=cp.spawnSync(process.execPath,[script,'--plan',planPath,'--receipt',cardReceiptPath],{encoding:'utf8'});
  assert.equal(cardPass.status,0,cardPass.stdout);
  fs.writeFileSync(planPath,JSON.stringify({...validStill,
    supplemental_candidate:{...support,parent_receipt:cardReceiptPath}}));
  const cardToStill=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(cardToStill.status,0,'Same-exercise low-res card may guide a native still: '+cardToStill.stdout);
  fs.writeFileSync(planPath,JSON.stringify({...validStill,
    exercise:'01_toe_touch',supplemental_candidate:{...support,parent_receipt:cardReceiptPath}}));
  const wrongExerciseCard=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(wrongExerciseCard.status,1,'Another exercise card must not guide a native still');
  assert.match(wrongExerciseCard.stdout,/same-exercise v1.6 PASS provenance/);
  const missingReturn={...cardPlan,card_slots:['L01','L02','L04','L05']};
  fs.writeFileSync(planPath,JSON.stringify(missingReturn));
  const missingReturnBlock=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(missingReturnBlock.status,1);
  assert.match(missingReturnBlock.stdout,/every ordered motion slot/);
  fs.writeFileSync(planPath,JSON.stringify({...cardPlan,motion_inventory_reviewed:false}));
  const missingReview=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(missingReview.status,1);
  assert.match(missingReview.stdout,/complete motion inventory review/);
  fs.writeFileSync(planPath,JSON.stringify({...cardPlan,output_type:'single_pose_still_candidate'}));
  const cardAsStill=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(cardAsStill.status,1);
  assert.match(cardAsStill.stdout,/exact built-in imagegen artwork type/);

  // Chart 2 is a separate, explicitly scoped low-res card gate. Its identity
  // bytes come from the same pinned Mark v1.6 source; no Chart 1 exercise
  // name, still, video mode or missing motion slot may authorize it.
  const c2Key='c2_05B_astride_jumps';
  const c2Exercise=chart2.exercises[c2Key];
  const c2Assets=c2Exercise.required_pose_anchor_files.map(name=>canonical.identity_current_assets[name]);
  const c2Plan={
    ...cardPlan,chart:2,exercise:c2Key,
    card_slots:c2Exercise.card_slots,
    reference_drive_ids:c2Assets.map(a=>a.drive_id),
    prompt:'A five-panel current Mark v1.6 astride-jump card showing two airborne sideways jumps.',
    local_source_files:Object.fromEntries([
      [canonical.identity_master.drive_id,canonical.identity_master.github_path],
      ...c2Assets.map(a=>[a.drive_id,a.github_path])
    ].map(([id,p])=>[id,path.join(root,p)]))
  };
  function checkC2(overrides,pass,error) {
    fs.writeFileSync(planPath,JSON.stringify({...c2Plan,...overrides}));
    const result=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
    assert.equal(result.status,pass?0:1,result.stdout);
    if (error) assert.match(result.stdout,error);
  }
  checkC2({},true);
  checkC2({generation_mode:'video_input'},false,/low-res pose selection cards only/);
  checkC2({generation_mode:'mark_v16_pose_candidate',output_type:'single_pose_still_candidate'},false,/low-res pose selection cards only/);
  checkC2({card_slots:c2Exercise.card_slots.filter(s=>s!=='J04_SECOND_JUMP_AIRBORNE_INWARD')},false,/every ordered motion slot/);
  checkC2({reference_drive_ids:[c2Assets[0].drive_id]},false,/all exercise-specific v1.6 pose anchors/);
  checkC2({reference_drive_ids:['1VVIw1UdzviHz3DDktbqBJmeqBI32T2Xu']},false,/distinct current Mark v1.6 approved assets/);
  checkC2({exercise:'05B_small_scissors'},false,/Unknown exercise in canonical manifest/);
  checkC2({chart:3},false,/Unknown chart/);
  const c2Toe=chart2.exercises.c2_01_toe_press;
  const t01='1zNEJgbo5wm-24kSOxJ47FRsZrD_WRMbH';
  checkC2({exercise:'c2_01_toe_press',card_slots:c2Toe.card_slots},false,/all exercise-specific v1.6 pose anchors/);
  checkC2({exercise:'c2_01_toe_press',card_slots:c2Toe.card_slots,
    reference_drive_ids:[...c2Plan.reference_drive_ids,t01],
    local_source_files:{...c2Plan.local_source_files,[t01]:path.join(root,'figures','c2e1.png')}},
    false,/SHA mismatch for v1.6 reference/);
  checkC2({repo_head:'f'.repeat(40)},false,/differs from current HEAD/);
  checkC2({local_source_files:{...c2Plan.local_source_files,[c2Assets[1].drive_id]:path.join(root,'figures','c2e5.png')}},false,/SHA mismatch for v1.6 reference/);
  console.log('PASS: unsafe video/artwork rejected; v1.6 still/edit/card PASS; missing return, inventory review, and wrong card type REJECT');
} finally {
  fs.rmSync(dir,{recursive:true,force:true});
}
