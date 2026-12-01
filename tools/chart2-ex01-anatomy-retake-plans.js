#!/usr/bin/env node
// Build corrective EX01 T02/T03 native-still TEST plans from pinned source plans.
// No image generation, uploads, or manifest selection occurs here.
'use strict';
const fs=require('fs');
const path=require('path');
const cp=require('child_process');
const crypto=require('crypto');
const root=path.resolve(__dirname,'..');
const exp='photo-traveler/experiments/2026-11-30-chart2';
const dir=path.join(root,exp,'native_still_test_plans');
const head=cp.execFileSync('git',['rev-parse','HEAD'],{cwd:root,encoding:'utf8'}).trim();
const sum=p=>crypto.createHash('sha256').update(fs.readFileSync(path.join(root,p))).digest('hex');
const standing=`${exp}/native_generated/EX01_T01_START_OVERHEAD_MARK_v1.6_NATIVE_HIRES_SOFT_RETAKE_C_TEST.png`;
const standingHash='b2722e0718da9105861b9e45ba356967995c27e29cdbd7bcbea38b5d97e9373a';
if(sum(standing)!==standingHash)throw Error('Soft shoulder standing master not present at pinned SHA');
const phases=[
 {key:'EX01_T02_FOLD_BETWEEN_FEET',idx:'02',action:'T02 relaxed fold: feet firmly planted astride, almost-straight but softly unlocked knees; torso hinged from hips, two relaxed hanging arms. The fingertips may approach ankle/upper-shoe height but do not need to touch the floor. This is before the single press: do not make T02 as deep as T03.'},
 {key:'EX01_T03_PRESS_ONCE',idx:'03',action:'T03 exactly one tiny downward center press from T02: a few degrees more hip hinge and modest extra knee flexion, fingertips a little closer to the space between his shoes. Do not move hands to an outside foot, touch a shoe, or add a deep squat. The arms must not elongate to accomplish the press.'}
];
for(const {key,idx,action} of phases){
  const original=JSON.parse(fs.readFileSync(path.join(dir,`${key}_plan.json`),'utf8'));
  const target=`${exp}/native_generated/${key}_MARK_v1.6_NATIVE_HIRES_SOFT_RETAKE_C_TEST.png`;
  const priorReceipt=`${exp}/native_still_test_plans/${key}_SOFT_RETAKE_PREFLIGHT.json`;
  const plan={...original,repo_head:head,attempt:'ANATOMY_RETAKE_D',
    supplemental_candidate:{role:'pose_only_edit_target',path:target,sha256:sum(target),parent_receipt:priorReceipt},
    standing_soft_proportion_reference:{path:standing,sha256:standingHash,role:'anatomical_body_proportion_lock'},
    anatomy_qa_input:'2026-12-01 independent AI anatomy/proportion visual review: T02 and T03 HOLD due to visually elongated hanging arms; T03 higher priority. No numeric anthropometric correction possible from 2D views.',
    prompt:`Use case: identity-preserve. Asset type: exactly ONE new native high-resolution photorealistic Chart 2 EX01 still TEST, not a card, collage, crop enlargement, or video.
Five actual image attachments in order:
(1) immutable Mark v1.6 full-body identity master;
(2) CURRENT HIGH-RES EX01 ${key} image EDIT TARGET; it carries the chosen owner B Soft Knees pose;
(3) accepted soft-shouldered T01 standing high-res image, the ANATOMICAL and body-proportion reference;
(4) current 45-degree v1.6 identity angle;
(5) current Chart 1 v1.6 overhead reference, required pose provenance ONLY, never an alternate body or shoulder shape.
EDIT TARGET (2), not a new actor design. Preserve its face, youth, straight messy brown hair, foot spacing, camera, white studio, lighting, blue tank, light-grey notched shorts with one small italic CFC on wearer-left pocket, blue shoes/yellow locks, grey socks and black wristband.
ONLY CORRECT ITS ELONGATED HANGING ARMS. Rebuild upper arms and forearms with believable young-adolescent segment lengths and natural elbows, wrists and normally sized hands. Use image (3)'s slim child build, soft narrow deltoids, and realistic upper-arm proportions as the lock; never add shoulder width, biceps, or age. Keep shoulder-to-elbow and elbow-to-wrist joints in believable physical relation to the head, torso, thighs and knees. Do not lengthen arms so fingers reach shoes; do not disguise the problem by artificially raising the hands. Use a realistic hip hinge, soft knees and relaxed shoulder posture to achieve a natural reach.
${action}
Keep the full head, both shoes and every finger in frame at consistent portrait scale; real skin and woven fabric. No muscular shoulder caps, enlarged hands, stretched limbs, malformed wrists, extra limbs, cutoffs, props, text or colored background. Output one corrected still, TEST only.`
  };
  const out=path.join(dir,`${key}_ANATOMY_D_plan.json`);
  fs.writeFileSync(out,JSON.stringify(plan,null,2)+'\n');
  console.log(`${key} ${out}`);
}
