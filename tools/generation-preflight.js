#!/usr/bin/env node
/**
 * Fail-closed 5BX paid-generation preflight.
 * Pure Node.js (no dependencies). Never uploads files or starts a generation.
 */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const cp = require('node:child_process');

const root = path.resolve(__dirname, '..');
const chart1Manifest = 'photo-traveler/chart1_v1x_native_video_inputs_TEST.json';
const chart3Manifest = 'photo-traveler/chart3_v1x_pose_inputs_TEST.json';
const chart4Manifest = 'photo-traveler/chart4_v1x_pose_inputs_TEST.json';
const chart4SelectionLock = 'photo-traveler/chart4_lowres_selected_TEST.json';
const selectionCardSlots = {
  '01_toe_touch': ['T01','T02','T03','T04','T05'],
  '02_partial_situp': ['S01','S02','S03','S04'],
  '03_alternate_prone_leg_raise': ['L01','L02','L03','L04','L05'],
  '04_kneeling_pushup': ['K01','K02','K03','K04','K05'],
  '05A_run_in_place': ['R01','R02','R03','R04','R05','EXIT_TO_SCISSOR','REENTER_FROM_SCISSOR'],
  '05B_small_scissors': ['ENTER_FROM_RUN','C01','C02','C03','C04','C05','EXIT_TO_RUN']
};
function sha256(file) {
  return crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
}
function git(args) {
  return cp.execFileSync('git', args, { cwd: root, encoding: 'utf8', stdio: ['ignore','pipe','pipe'] }).trim();
}
function assert(ok, reason, errors) { if (!ok) errors.push(reason); }
function main() {
  const args = process.argv.slice(2);
  const idx = args.indexOf('--plan');
  if (idx < 0 || !args[idx + 1]) {
    console.error('Usage: node tools/generation-preflight.js --plan path/to/local-plan.json [--receipt path/to/receipt.json]');
    process.exit(2);
  }
  const planPath = path.resolve(args[idx + 1]);
  const receiptIdx = args.indexOf('--receipt');
  const receiptPath = receiptIdx >= 0 && args[receiptIdx+1] ? path.resolve(args[receiptIdx+1]) : null;
  const errors = [];
  let plan, manifest, actualHead = '';
  try { plan = JSON.parse(fs.readFileSync(planPath, 'utf8')); } catch(e) { console.error('FAIL: cannot read plan: ' + e.message); process.exit(1); }
  const chart = plan.chart ?? 1;
  const manifestRel = chart === 4 ? chart4Manifest : chart === 3 ? chart3Manifest : chart1Manifest;
  const manifestPath = path.join(root, manifestRel);
  assert([1, 3, 4].includes(chart), 'Only Chart 1, Chart 3 or Chart 4 manifests are configured', errors);
  try { manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf8')); } catch(e) { console.error('FAIL: cannot read canonical manifest: ' + e.message); process.exit(1); }
  try { actualHead = git(['rev-parse','HEAD']); } catch(e) { errors.push('Current Git commit cannot be verified'); }
  let committedManifestHash = '';
  try {
    const committedManifest = cp.execFileSync('git', ['show', 'HEAD:' + manifestRel], {cwd:root});
    committedManifestHash = crypto.createHash('sha256').update(committedManifest).digest('hex');
    assert(sha256(manifestPath) === committedManifestHash,
      'Canonical manifest differs from reviewed HEAD; commit it and refresh review', errors);
  } catch(e) { errors.push('Cannot verify canonical manifest against reviewed HEAD: ' + e.message); }
  assert(typeof plan.repo_head === 'string' && /^[a-f0-9]{40}$/.test(plan.repo_head), 'A full 40-character reviewed repo_head is required', errors);
  assert(actualHead && plan.repo_head === actualHead, 'Plan repo_head differs from current HEAD; refresh review', errors);
  assert(plan.exercise && Object.hasOwn(manifest.exercises, plan.exercise), 'Unknown exercise in canonical manifest', errors);
  assert(plan.identity_master_drive_id === manifest.identity_master.drive_id, 'Identity is not the current approved Mark master Drive ID', errors);
  assert(plan.identity_master_sha256 === manifest.identity_master.sha256, 'Identity SHA does not match approved master', errors);
  assert(plan.identity_attached_as_image === true, 'Approved identity must be attached as an actual image', errors);
  assert(typeof plan.prompt === 'string' && plan.prompt.trim().length >= 20, 'Exact generation prompt is missing', errors);
  assert(typeof plan.provider === 'string' && plan.provider.trim().length > 0,
    'Actual image/video provider name is required', errors);
  assert(typeof plan.model === 'string' && plan.model.trim(), 'Model is missing', errors);
  assert(plan.visual_review?.white_background === true, 'White-background visual QA not affirmed', errors);
  assert(plan.visual_review?.correct_mark === true, 'Mark identity visually unverified', errors);
  assert(plan.visual_review?.correct_pose_order === true, 'Pose order visually unverified', errors);
  assert(typeof plan.visual_review?.reviewer === 'string' && plan.visual_review.reviewer.trim(), 'Visual reviewer missing', errors);
  assert(plan.latest_traveler_reviewed === true && plan.open_prs_reviewed === true, 'Traveler and open PRs must be checked', errors);
  // New 1.6 development artwork cannot be in the video-frame manifest yet.
  // Still and low-res selection-card gates NEVER approve a video.
  const stillCandidate = plan.generation_mode === 'mark_v16_pose_candidate';
  const selectionCard = plan.generation_mode === 'mark_v16_pose_selection_card';
  const artworkCandidate = stillCandidate || selectionCard;
  assert(![3, 4].includes(chart) || artworkCandidate, 'Chart 3/4 video generation is not authorized', errors);
  assert(!plan.generation_mode || artworkCandidate || plan.generation_mode === 'video_input',
    'Unknown generation mode', errors);
  const exercise = manifest.exercises[plan.exercise];
  let expected;
  if (artworkCandidate) {
    const approved = Object.fromEntries(Object.values(manifest.identity_current_assets || {})
      .map(asset => [asset.drive_id, asset.sha256]));
    expected = plan.reference_drive_ids;
    assert(manifest.identity_master.version === 'Mark v1.6', 'Candidate needs current Mark v1.6 manifest', errors);
    assert(plan.provider === 'OpenAI built-in imagegen' && plan.model === 'built-in imagegen' &&
      plan.output_type === (selectionCard ? 'low_res_pose_selection_card' : 'single_pose_still_candidate'),
      'Candidate mode requires the exact built-in imagegen artwork type; never video', errors);
    if (selectionCard) {
      const slots = [3, 4].includes(chart) ? exercise?.card_slots : selectionCardSlots[plan.exercise];
      assert(JSON.stringify(plan.card_slots) === JSON.stringify(slots),
        'Selection card must list every ordered motion slot, including returns and run/scissor handoffs', errors);
      assert(plan.motion_inventory_reviewed === true,
        'Selection card needs latest complete motion inventory review', errors);
      if ([3, 4].includes(chart)) assert(manifest.gate?.low_res_cards_allowed === true,
        `Chart ${chart} selection card generation is on HOLD in canonical manifest`, errors);
    } else {
      assert(typeof plan.phase === 'string' && plan.phase.trim().length > 2,
        'Candidate needs a named exercise phase', errors);
      if ([3, 4].includes(chart)) {
        const phaseSources = chart === 3 ? exercise?.native_still_pose_sources : undefined;
        if (phaseSources) {
          const selectedHash = Object.hasOwn(phaseSources, plan.phase) && phaseSources[plan.phase];
          assert(selectedHash && plan.supplemental_candidate?.sha256 === selectedHash,
            'Chart 3 requires the exact selected phase source for native generation', errors);
        } else {
          assert(manifest.gate?.native_high_res_stills_allowed === true,
            `Chart ${chart} native high-res stills need selected low-res sequence QA first`, errors);
        }
        assert(Boolean(plan.supplemental_candidate),
          `Chart ${chart} native high-res still needs same-exercise selected-card provenance`, errors);
      }
      if (chart === 4) {
        // Exact reviewed phase crop is the pose-only reference; a different crop
        // from any other full card is not sufficient, even when its parent PASSes.
        try {
          const selectionPath=path.join(root,chart4SelectionLock);
          const selectionBytes=fs.readFileSync(selectionPath);
          const committed=cp.execFileSync('git',['show','HEAD:'+chart4SelectionLock],{cwd:root});
          assert(crypto.createHash('sha256').update(selectionBytes).digest('hex') ===
            crypto.createHash('sha256').update(committed).digest('hex'),
            'Chart 4 selected low-res lock differs from reviewed HEAD', errors);
          const selection=JSON.parse(selectionBytes.toString('utf8'));
          assert(selection.selection_qa?.startsWith('PASS') && selection.master_drive_id===manifest.identity_master.drive_id,
            'Chart 4 selected low-res QA/source lock missing', errors);
          const exact=selection.selected_frames?.[plan.exercise]?.find(f=>f.phase===plan.phase);
          assert(Boolean(exact),'Chart 4 native phase is not a selected low-res frame',errors);
          assert(Boolean(exact) && plan.supplemental_candidate?.sha256===exact.sha256,
            'Chart 4 native pose-only image must match exact selected low-res phase SHA',errors);
        } catch(e) { errors.push('Cannot verify Chart 4 committed selected-pose lock: '+e.message); }
      }
    }
    assert(Array.isArray(expected) && expected.length >= 1 && expected.length <= 4
      && expected.every(id => typeof id === 'string' && approved[id])
      && new Set(expected).size === expected.length,
      'Candidate reference IDs must be distinct current Mark v1.6 approved assets', errors);
    assert(plan.reference_attached_as_images === true, 'Candidate requires actual approved image attachments', errors);
    if ([3, 4].includes(chart)) {
      assert(Array.isArray(expected) && expected.includes(exercise?.pose_anchor_drive_id),
        `Chart ${chart} requires the real white exercise-specific Mark v1.6 anchor as image attachment`, errors);
    }
    if (Array.isArray(expected)) {
      for (const id of expected) {
        const sourcePath = plan.local_source_files?.[id];
        assert(typeof sourcePath === 'string', 'Missing local v1.6 reference: ' + id, errors);
        if (typeof sourcePath === 'string') {
          try { assert(sha256(path.resolve(sourcePath)) === approved[id], 'SHA mismatch for v1.6 reference: ' + id, errors); }
          catch(e) { errors.push('Unable to hash v1.6 reference ' + id + ': ' + e.message); }
        }
      }
    }
    // Optional pose-only reference from an earlier PASS still or full low-res
    // selection card in this exercise. Never treat its crop as native high-res.
    if (plan.supplemental_candidate) {
      const s = plan.supplemental_candidate;
      assert(s.role === 'pose_only_edit_target', 'Supplemental candidate must be pose-only', errors);
      assert(typeof s.path === 'string' && typeof s.sha256 === 'string'
        && /^[a-f0-9]{64}$/.test(s.sha256), 'Supplemental candidate needs exact path and SHA', errors);
      if (typeof s.path === 'string' && typeof s.sha256 === 'string') {
        try { assert(sha256(path.resolve(s.path)) === s.sha256,
          'Supplemental candidate SHA mismatch', errors); }
        catch(e) { errors.push('Cannot read supplemental candidate: ' + e.message); }
      }
      try {
        const prior = JSON.parse(fs.readFileSync(path.resolve(s.parent_receipt), 'utf8'));
        assert(prior.status === 'PASS' && prior.identity_master_drive_id === manifest.identity_master.drive_id
          && prior.exercise === plan.exercise && (prior.chart ?? 1) === chart
          && ['mark_v16_pose_candidate', 'mark_v16_pose_selection_card'].includes(prior.generation_mode),
        'Supplemental candidate lacks same-exercise v1.6 PASS provenance', errors);
      } catch(e) { errors.push('Cannot verify supplemental candidate receipt: ' + e.message); }
    }
  } else {
    expected = exercise?.frames?.map(f => f.id) || [];
    const actual = plan.pose_drive_ids || [];
    assert(Array.isArray(actual) && JSON.stringify(actual) === JSON.stringify(expected), 'Pose IDs or order do not match current manifest (repeated slots count)', errors);
    assert(Array.isArray(plan.attached_pose_drive_ids) && JSON.stringify(plan.attached_pose_drive_ids) === JSON.stringify([...new Set(expected)]), 'Actual attached pose images must match unique canonical IDs in sequence order', errors);
    assert(plan.pose_attached_as_images === true, 'Pose attachments must be actual images, not text URLs', errors);
    assert(exercise?.requires_v16_frame_refresh !== true,
      'Video frames are pre-Mark-1.6 history; refresh and approve stills first', errors);
    assert(manifest.gate?.paid_video_generation_allowed === true,
      'Paid video generation is on HOLD in canonical manifest', errors);
  }
  // SHA-check locally supplied sources against the committed Mark v1.6 identity
  // and frame manifest. Older EX05B inputs have been retired to the archive.
  const files = plan.local_source_files || {};
  const pinnedFrameHashes = Object.fromEntries((exercise?.frames || [])
    .filter(f => typeof f.sha256 === 'string' && /^[a-f0-9]{64}$/.test(f.sha256)).map(f => [f.id, f.sha256]));
  if (!artworkCandidate) {
    assert(Array.isArray(exercise?.frames) && exercise.frames.length > 0 &&
      exercise.frames.every(frame => pinnedFrameHashes[frame.id]),
    'Every video frame must have an exact current Mark v1.6 SHA pinned in the committed manifest', errors);
  }
  for (const [id, expectedHash] of [[manifest.identity_master.drive_id, manifest.identity_master.sha256],
    ...Object.entries(artworkCandidate ? {} : pinnedFrameHashes)]) {
    const sourcePath = files[id];
    assert(typeof sourcePath === 'string' && sourcePath.length > 0, 'Missing local original for SHA verification: ' + id, errors);
    if (typeof sourcePath === 'string' && sourcePath) {
      try { assert(sha256(path.resolve(sourcePath)) === expectedHash, 'SHA mismatch for source: ' + id, errors); }
      catch(e) { errors.push('Unable to hash source ' + id + ': ' + e.message); }
    }
  }
  const receipt = {
    status: errors.length ? 'FAIL' : 'PASS',
    generated_at: new Date().toISOString(),
    repo_head: actualHead,
    chart,
    manifest: manifestRel,
    manifest_sha256: committedManifestHash,
    generation_mode: artworkCandidate ? plan.generation_mode : 'video_input',
    exercise: plan.exercise,
    identity_master_drive_id: manifest.identity_master.drive_id,
    pose_drive_ids: expected,
    provider: plan.provider,
    model: plan.model,
    prompt_sha256: crypto.createHash('sha256').update(String(plan.prompt || '')).digest('hex'),
    visual_reviewer: plan.visual_review?.reviewer || null,
    errors
  };
  if (receiptPath) {
    fs.mkdirSync(path.dirname(receiptPath), {recursive:true});
    fs.writeFileSync(receiptPath, JSON.stringify(receipt,null,2)+'\n');
  }
  console.log(JSON.stringify(receipt,null,2));
  process.exit(errors.length ? 1 : 0);
}
main();
