#!/usr/bin/env node
// Owner's EX01 correction: straight slender overhead arms and real down reach.
// Prepares per-still provenance/preflight plans only; never triggers generation.
'use strict';
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const cp = require('child_process');
const root = path.resolve(__dirname, '..');
const exp = 'photo-traveler/experiments/2026-11-30-chart2';
const planDir = `${exp}/native_still_test_plans`;
const imgDir = `${exp}/native_generated`;
const head = cp.execFileSync('git', ['rev-parse', 'HEAD'], {cwd:root,encoding:'utf8'}).trim();
const hash = rel => crypto.createHash('sha256').update(fs.readFileSync(path.join(root, rel))).digest('hex');
const phases = {
  T01: {
    name: 'EX01_T01_START_OVERHEAD',
    original: 'EX01_T01_START_OVERHEAD_plan.json',
    target: 'EX01_T01_START_OVERHEAD_MARK_v1.6_NATIVE_HIRES_SOFT_RETAKE_C_TEST.png',
    parent: 'EX01_T01_START_OVERHEAD_SOFT_RETAKE_PREFLIGHT.json',
    detail: `Standing overhead. Keep his natural average-schoolboy neck, ribcage, waist, shoulder spacing, and same total arm segment lengths as the other phases. Both arms raise almost vertically in straight lines from softly rounded shoulder sockets to elbows to wrists. Arms nearly parallel, very close to the sides of his head. No bent or bowed-out elbows, splayed upper arms, capped deltoids, lateral flare, stronger shoulder definition, exaggerated armpit width, or grown-up athletic V-shaped torso. Visually narrow the deltoid/shoulder silhouette, not the hands or torso. Light relaxed reach; all fingers, head and both blue shoes visible.`,
  },
  T02: {
    name: 'EX01_T02_FOLD_BETWEEN_FEET',
    original: 'EX01_T02_FOLD_BETWEEN_FEET_ANATOMY_D_plan.json',
    target: 'EX01_T02_FOLD_BETWEEN_FEET_MARK_v1.6_NATIVE_HIRES_ANATOMY_RETAKE_D_TEST.png',
    parent: 'EX01_T02_FOLD_BETWEEN_FEET_ANATOMY_D_PREFLIGHT.json',
    detail: `A relaxed forward toe-touch warm-up DOWN position BEFORE the bounce. Keep leg length and shoe spacing. Knees almost straight, visibly soft but only slight bend; hip hinge DEEPER, torso more folded and head lower, slight natural upper-back rounding can show the brief dynamic movement. Both arms hang at their NORMAL SAME lengths as in the overhead frame, relaxed elbows and average-sized hands. Fingertips should be near or below the ankle tops and visibly nearer the gap between the shoes than the old D image, achieved by the deeper hinge and back rounding, NOT by elongating arms or enlarging hands or by increasing knee bend. No artificial straight plank back, squat, or hyperextended locked knees.`,
  },
  T03: {
    name: 'EX01_T03_PRESS_ONCE',
    original: 'EX01_T03_PRESS_ONCE_ANATOMY_D_plan.json',
    target: 'EX01_T03_PRESS_ONCE_MARK_v1.6_NATIVE_HIRES_ANATOMY_RETAKE_D_TEST.png',
    parent: 'EX01_T03_PRESS_ONCE_ANATOMY_D_PREFLIGHT.json',
    detail: `The brief LOWEST part of one small downward dynamic toe-touch pulse. He folds more at his hips and momentarily rounds his upper back modestly so that normal-length arms and natural-size fingers genuinely reach BETWEEN the shoes to near floor height. His knees are almost straight with only a natural tiny unlocking; do NOT bend them more than T02 and do not crouch. His head follows torso downward rather than looking forward. Shoulder-to-elbow and elbow-to-wrist lengths must match T01 and T02; zero stretching or inflated hands. Distinct lower fingertips than T02 because torso is lower, not because he squats. Do not portray a sustained static stretch or touch the shoe itself.`,
  },
  T05: {
    name: 'EX01_T05_GENTLE_BACK_BEND',
    original: 'EX01_T05_GENTLE_BACK_BEND_plan.json',
    target: 'EX01_T05_GENTLE_BACK_BEND_MARK_v1.6_NATIVE_HIRES_SOFT_RETAKE_C_TEST.png',
    parent: 'EX01_T05_GENTLE_BACK_BEND_SOFT_RETAKE_PREFLIGHT.json',
    detail: `Gentle standing upward reach with very small comfortable backward lean, not a dramatic backbend. Use exactly the SAME softly rounded, narrow shoulder silhouette and straight, nearly parallel raised arms as the newly corrected T01. No flared upper arms, bowing elbows, capped or enlarged deltoids, broad chest, or biceps. Keep head, face, clothing, shoe scale and stance consistent with T01. Do not bend arms to create the lean.`,
  },
};
const key = process.argv[2];
if (!phases[key]) throw Error(`Specify exactly one phase: ${Object.keys(phases).join(', ')}`);
const item = phases[key];
const base = JSON.parse(fs.readFileSync(path.join(root,planDir,item.original),'utf8'));
const target = `${imgDir}/${item.target}`;
if (!fs.existsSync(path.join(root,target))) throw Error(`Missing owner-selected parent still: ${target}`);
const standing = `${imgDir}/EX01_T01_START_OVERHEAD_MARK_v1.6_NATIVE_HIRES_OWNER_FORM_E_TEST.png`;
if (key !== 'T01' && !fs.existsSync(path.join(root,standing))) throw Error('Create and inspect owner-form T01 before the dependent phases');
const plan = {...base,
  repo_head:head,
  attempt:'OWNER_FORM_RETAKE_E',
  supplemental_candidate: {role:'pose_only_edit_target',path:target,sha256:hash(target),parent_receipt:`${planDir}/${item.parent}`},
  owner_correction: '2026-12-01: raised arms straight/parallel and truly soft narrow shoulders; down fingertips reach farther by hip hinge and brief natural back rounding, not longer arms or larger knee flexion',
  ...(key === 'T01' ? {} : {standing_owner_form_reference:{path:standing,sha256:hash(standing),role:'phase_matched_soft_shoulder_and_arm_length_lock'}}),
  prompt: `Use case: identity-preserve. Asset: ONE high-resolution portrait photographic Chart 2 EX01 still, private v1.x TEST. Edit the EXISTING exact previous native still, not a new actor or card. Five actual image references: (1) official immutable Mark v1.6 front full-body identity master; (2) current EX01 ${key} high-resolution edit target with correct phase framing; (3) ${key==='T01' ? 'owner-selected six-panel B Soft Knees complete card, including the softer T01 standing arms' : 'NEWLY corrected slim straight-armed EX01 T01 overhead high-resolution frame, the exact body/arm-length lock'}; (4) Mark v1.6 approved 45-degree identity detail; (5) current Chart 1 Mark v1.6 overhead image for the mandatory exercise pose anchor, pose provenance only; never borrow a larger physique.\n\nKeep the same youthful Mark v1.6 face and lightly messy straight brown hair, average soft ordinary middle-schooler body and proportions, white studio, camera 3/4 facing right, full-body scale, plain medium-blue sleeveless tank, grey coaches shorts with single small blue CFC on wearer's LEFT, blue shoes with small yellow lace locks and grey soles, grey socks, black right-wrist band.\n\nCHANGE ONLY: ${item.detail}\n\nNo shoulder mass gain in any phase. No adult athlete or strong deltoids, no lengthening/shortening anatomical limb segments, no oversized hands, no extra digits, warped joints, shoe change, new accessories, cropping, new text, floor props, colored backdrop, inset panel, or watermarks. Keep all head, hands, shoes and finger tips in frame. Output a SINGLE faithful high-res photo. Owner approval remains pending.`
};
const out = path.join(root, planDir, `${item.name}_OWNER_FORM_E_plan.json`);
fs.writeFileSync(out, JSON.stringify(plan,null,2)+'\n');
console.log(out);
