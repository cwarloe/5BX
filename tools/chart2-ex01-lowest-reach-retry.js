#!/usr/bin/env node
// Narrow retry only for owner-reported EX01 T03 final down/floor reach.
'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto'),cp=require('child_process');
const root=path.resolve(__dirname,'..');
const exp='photo-traveler/experiments/2026-11-30-chart2';
const dir=`${exp}/native_still_test_plans`;
const src=`${exp}/native_generated/EX01_T03_PRESS_ONCE_MARK_v1.6_NATIVE_HIRES_OWNER_FORM_E_TEST.png`;
const hash=crypto.createHash('sha256').update(fs.readFileSync(path.join(root,src))).digest('hex');
const base=JSON.parse(fs.readFileSync(path.join(root,dir,'EX01_T03_PRESS_ONCE_OWNER_FORM_E_plan.json')));
const plan={...base,
  repo_head:cp.execFileSync('git',['rev-parse','HEAD'],{cwd:root,encoding:'utf8'}).trim(),
  attempt:'OWNER_FLOOR_REACH_RETAKE_F',
  supplemental_candidate:{role:'pose_only_edit_target',path:src,sha256:hash,parent_receipt:`${dir}/EX01_T03_PRESS_ONCE_OWNER_FORM_E_PREFLIGHT.json`},
  owner_correction:'Deepest toe-touch micro-bounce: show real near-floor center-space reach by deep hip fold and slight temporary back rounding; almost straight knees; no limb lengthening or muscular shoulder change',
  prompt:`Use case: identity-preserve. Output exactly ONE full-body native high-resolution private Chart 2 EX01 TEST photograph, no card. Edit input photo 2 with a SINGLE specific form correction. Exact attached references: 1 immutable approved current Mark v1.6 white full-body master for identity; 2 current T03 E low-point still EDIT TARGET; 3 corrected straight-arm, soft-narrow-shoulder T01 E standing image for age, body width and natural FIXED arm segment length; 4 current approved v1.6 45-degree white identity; 5 approved Chart 1 v1.6 white overhead pose anchor (only pose provenance). Preserve the same 3/4 right-looking Mark, youthful neutral face, messy straight brown hair, plain medium blue tank, grey shorts with only left-front CFC, black right-wristband, grey socks, blue/yellow-lock shoes, white studio, light, camera scale and body proportions.\n\nIMPORTANT EDIT: the momentary LOWEST POINT of the tiny downward bounce. Fold the WHOLE UPPER BODY considerably deeper at the HIPS, allow a LITTLE natural rounding of the upper back and drop the head lower with the torso. Move his shoulder joints downward by that deeper fold. Keep both legs long and nearly straight with only soft, unlocked knees; DO NOT increase knee bend or squat, and never hyperextend. The shoulders should lie lower, not bulkier. Two normal-length naturally relaxed arms drop from their shoulders toward the GAP BETWEEN HIS SHOES, fingertips pointed toward and hovering just above the white floor at center (a clear visibly LOWER reach than prior still). The two hands should hang in the open white space between the feet, NOT over the tops of the shoes or beside one shoe. The anatomical shoulder-to-elbow, elbow-to-wrist, hand-size and torso proportions must remain visibly identical to the upright T01; no elongation or cut/paste stretching. If fingers cannot approach the floor, make the HIP HINGE DEEPER and chin lower, not arms longer and not knees more bent.\n\nAll head, fingers, wrists, shoes and feet fully in view. No changed actor, strong deltoids, thick shoulders, biceps, adult physique, straight-plank stiff back, sports props, extra joints or digits, text, collage or cropped feet. One clear low bounce moment still only, not a hold; private v1.x TEST and owner acceptance pending.`
};
const target=path.join(root,dir,'EX01_T03_PRESS_ONCE_OWNER_FLOOR_F_plan.json');
fs.writeFileSync(target,JSON.stringify(plan,null,2)+'\n');
console.log(target);
