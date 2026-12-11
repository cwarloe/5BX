#!/usr/bin/env node
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const cp = require('node:child_process');
const root = path.resolve(__dirname, '..');
const canonical = JSON.parse(fs.readFileSync(path.join(root, 'photo-traveler/chart1_v1x_native_video_inputs_TEST.json')));
const chart3 = JSON.parse(fs.readFileSync(path.join(root, 'photo-traveler/chart3_v1x_pose_inputs_TEST.json')));
const chart4 = JSON.parse(fs.readFileSync(path.join(root, 'photo-traveler/chart4_v1x_pose_inputs_TEST.json')));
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

  // Chart 3 has its own sealed low-res artwork gate and no paid-video / hi-res clearance.
  assert.equal(chart3.identity_master.sha256,canonical.identity_master.sha256);
  assert.equal(chart3.gate.paid_video_generation_allowed,false);
  assert.equal(chart3.gate.native_high_res_stills_allowed,false);
  const c3Ex=chart3.exercises['03_hands_behind_back_extension'];
  const c3Anchor=Object.values(chart3.identity_current_assets)
    .find(a=>a.drive_id===c3Ex.pose_anchor_drive_id);
  const chart3Card={...cardPlan,
    chart:3,exercise:'03_hands_behind_back_extension',
    reference_drive_ids:[c3Anchor.drive_id],card_slots:c3Ex.card_slots,
    local_source_files:{
      [chart3.identity_master.drive_id]:path.join(root,chart3.identity_master.github_path),
      [c3Anchor.drive_id]:path.join(root,c3Anchor.github_path)
    }
  };
  fs.writeFileSync(planPath,JSON.stringify(chart3Card));
  const c3CardPass=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(c3CardPass.status,0,'Chart 3 card with current actual anchors should pass: '+c3CardPass.stdout);
  const c3NoAnchor={...chart3Card,reference_drive_ids:[chart3.identity_master.drive_id]};
  fs.writeFileSync(planPath,JSON.stringify(c3NoAnchor));
  const c3WrongAnchor=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(c3WrongAnchor.status,1);
  assert.match(c3WrongAnchor.stdout,/exercise-specific Mark v1.6 anchor/);
  fs.writeFileSync(planPath,JSON.stringify({...chart3Card,card_slots:['B01_PRONE','B03_FULL_LIFT']}));
  const c3MissingPhase=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(c3MissingPhase.status,1);
  assert.match(c3MissingPhase.stdout,/every ordered motion slot/);
  const c3HighRes={...chart3Card,generation_mode:'mark_v16_pose_candidate',
    output_type:'single_pose_still_candidate',phase:'full lift'};
  fs.writeFileSync(planPath,JSON.stringify(c3HighRes));
  const c3StillHold=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(c3StillHold.status,1);
  assert.match(c3StillHold.stdout,/selected low-res sequence QA first/);
  fs.writeFileSync(planPath,JSON.stringify({...chart3Card,generation_mode:'video_input'}));
  const c3VideoHold=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(c3VideoHold.status,1);
  assert.match(c3VideoHold.stdout,/video generation is not authorized/);

  const pikeEx = chart3.exercises['04_chin_forehead_pushup'];
  assert.deepEqual(Object.keys(pikeEx.native_still_pose_sources),pikeEx.card_slots.slice(0,-1),
    'Only distinct selected push-up phases can render native stills');
  const wrongPike = {...c3HighRes, exercise:'04_chin_forehead_pushup',
    phase:'P03_TRANSFER', supplemental_candidate:{...support,parent_receipt:cardReceiptPath}};
  fs.writeFileSync(planPath,JSON.stringify(wrongPike));
  const wrongPikeResult=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(wrongPikeResult.status,1);
  assert.match(wrongPikeResult.stdout,/exact selected phase source/);
  fs.writeFileSync(planPath,JSON.stringify({...wrongPike,phase:'P05_PLANK_RETURN'}));
  const redundantPikeReturn=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(redundantPikeReturn.status,1);
  assert.match(redundantPikeReturn.stdout,/exact selected phase source/);

  // Chart 4 uses only selected SHA-locked low-res phases for native stills; paid video stays held.
  assert.equal(chart4.identity_master.sha256,canonical.identity_master.sha256);
  assert.equal(chart4.gate.low_res_cards_allowed,true);
  assert.equal(chart4.gate.native_high_res_stills_allowed,true);
  assert.equal(chart4.gate.paid_video_generation_allowed,false);
  assert.equal(Object.keys(chart4.exercises).length,6);
  const c4Ex=chart4.exercises['05_high_knee_run_in_place'];
  const c4Anchor=Object.values(chart4.identity_current_assets)
    .find(a=>a.drive_id===c4Ex.pose_anchor_drive_id);
  const chart4Card={...chart3Card,chart:4,exercise:'05_high_knee_run_in_place',
    reference_drive_ids:[c4Anchor.drive_id],card_slots:c4Ex.card_slots,
    local_source_files:{
      [chart4.identity_master.drive_id]:path.join(root,chart4.identity_master.github_path),
      [c4Anchor.drive_id]:path.join(root,c4Anchor.github_path)
    }
  };
  fs.writeFileSync(planPath,JSON.stringify(chart4Card));
  const c4CardPass=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(c4CardPass.status,0,'Chart 4 full card with actual Mark anchors should pass: '+c4CardPass.stdout);
  fs.writeFileSync(planPath,JSON.stringify({...chart4Card,card_slots:c4Ex.card_slots.slice(0,-2)}));
  const c4MissingHandoff=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(c4MissingHandoff.status,1);
  assert.match(c4MissingHandoff.stdout,/every ordered motion slot/);
  fs.writeFileSync(planPath,JSON.stringify({...chart4Card,reference_drive_ids:[chart4.identity_master.drive_id]}));
  const c4WrongAnchor=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(c4WrongAnchor.status,1);
  assert.match(c4WrongAnchor.stdout,/exercise-specific Mark v1.6 anchor/);
  fs.writeFileSync(planPath,JSON.stringify({...chart4Card,generation_mode:'mark_v16_pose_candidate',
    output_type:'single_pose_still_candidate',phase:'near knee up'}));
  const c4HighResHold=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(c4HighResHold.status,1);
  assert.match(c4HighResHold.stdout,/same-exercise selected-card provenance/);
  const c4WrongSelected={...chart4Card,generation_mode:'mark_v16_pose_candidate',
    output_type:'single_pose_still_candidate',phase:'R02',
    supplemental_candidate:{...support,parent_receipt:receiptPath}};
  fs.writeFileSync(planPath,JSON.stringify(c4WrongSelected));
  const c4WrongSelectedResult=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(c4WrongSelectedResult.status,1);
  assert.match(c4WrongSelectedResult.stdout,/exact selected low-res phase SHA/);
  fs.writeFileSync(planPath,JSON.stringify({...c4WrongSelected,phase:'R99'}));
  const c4Unselected=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(c4Unselected.status,1);
  assert.match(c4Unselected.stdout,/not a selected low-res frame/);
  fs.writeFileSync(planPath,JSON.stringify({...chart4Card,generation_mode:'video_input'}));
  const c4VideoHold=cp.spawnSync(process.execPath,[script,'--plan',planPath],{encoding:'utf8'});
  assert.equal(c4VideoHold.status,1);
  assert.match(c4VideoHold.stdout,/video generation is not authorized/);
  console.log('PASS: Charts 1/3/4 gates; low-res cards, exact selected SHA, and held video enforced');
} finally {
  fs.rmSync(dir,{recursive:true,force:true});
}
