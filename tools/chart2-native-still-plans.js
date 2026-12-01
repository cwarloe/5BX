#!/usr/bin/env node
// Mechanical TEST plan compiler; outputs exact prompts for independent imagegen calls.
'use strict';
const fs=require('fs');
const path=require('path');
const cp=require('child_process');
const root=path.resolve(__dirname,'..');
const inputs='photo-traveler/experiments/2026-11-30-chart2/selected_card_inputs';
const crops='photo-traveler/experiments/2026-11-30-chart2/pose_only_crops';
const outDir='photo-traveler/experiments/2026-11-30-chart2/native_still_test_plans';
const manifest=JSON.parse(fs.readFileSync(path.join(root,'photo-traveler/chart2_v1x_pose_inputs_TEST.json')));
const chart1=JSON.parse(fs.readFileSync(path.join(root,'photo-traveler/chart1_v1x_native_video_inputs_TEST.json')));
const head=cp.execFileSync('git',['rev-parse','HEAD'],{cwd:root,encoding:'utf8'}).trim();
const master=chart1.identity_master;
const styles={
  EX01:{exercise:'c2_01_toe_press',file:'EX01_B_SOFT_KNEES.png',phases:[
    ['T01_START_OVERHEAD','1','Feet astride, grounded, almost-straight soft knees, arms nearly vertical above head. EXACT pose from B soft-knees first cell; very important no additional shoulder/arm musculature.'],
    ['T02_FOLD_BETWEEN_FEET','2','Hinge at hips toward BETWEEN the feet, both feet firmly grounded and knees barely softened. Hands hang almost to the floor but do not press yet. Arms natural length.'],
    ['T03_PRESS_ONCE','3','Single tiny center micro-bounce/press at deepest forward bend, knees softly unlocked, fingertips reaching slightly farther between feet. Precisely the B soft-knees cell 3. Do not reach to an outside foot.'],
    ['T05_GENTLE_BACK_BEND','5','Small gentle backward upper-body extension with feet astride and arms above head; no dangerous lumbar arch. Soft ordinary deltoid contours.']
  ],camera:'Fixed full-body front-right about 30 degrees; portrait orientation for standing overhead reach.'},
  EX02:{exercise:'c2_02_full_situp',file:'EX02_A.png',phases:[
    ['S01_SUPINE_START','1','Lying supine, arms resting beside body, legs approximately six inches apart, BOTH heels grounded on seamless white floor.'],
    ['S02_RISING_HANDS_FREE','2','Halfway up, torso approximately 45 degrees, elbows free and hands not pushing, pelvis grounded, BOTH heels planted.'],
    ['S03_FULL_VERTICAL','3','Fully upright VERTICAL torso stacked above hip, both legs extended with slight separation, heel contact, no hand support.']
  ],camera:'Fixed 25-degree side/front oblique, full body horizontally from head to both shoes, landscape image.'},
  EX03:{exercise:'c2_03_both_leg_extension',file:'EX03_A.png',phases:[
    ['B01_PRONE_START','1','Lying face down with head low, both legs flat grounded, palms directly under own thighs.'],
    ['B02_BOTH_LEGS_LIFTING','2','Head, shoulders and BOTH real legs beginning moderate coordinated lift, two blue shoe tips each just above floor, hips grounded, palms under thighs.'],
    ['B03_HEAD_SHOULDERS_BOTH_LEGS_RAISED','3','Modest held bilateral extension, head and shoulders raised and BOTH distinct straight legs/shoes simultaneously off floor, pelvis stable contact, palms remain under thighs.']
  ],camera:'Side-rear oblique approximately 20 degrees so BOTH physically separate shoes and knees remain distinguishable; full body horizontal landscape.'},
  EX04:{exercise:'c2_04_standard_pushup',file:'EX04_A.png',phases:[
    ['U01_PRONE_LOW','1','Standard push-up low position, bent elbows, chest just above white floor, ONLY palms and two shoe toes supporting, both knees OFF floor, back straight.'],
    ['U02_RISING_ELBOWS_BENT','2','Mid push-up with visibly bent elbows, palms and shoe toes support straight trunk, knees OFF floor, far elbow visible.'],
    ['U03_STRAIGHT_ARM_TOP','3','Top of true standard push-up, both elbows extended, hips and back straight plank, palms and shoe toes only support, knees clearly off floor.']
  ],camera:'25-30 degree front-side oblique revealing near AND far palms and elbows, complete feet-to-head landscape.'},
  EX05B:{exercise:'c2_05B_astride_jumps',file:'EX05B_B.png',phases:[
    ['J01_FEET_TOGETHER_ARMS_DOWN','1','Grounded standing feet together, arms down, two soles flat on floor, neutral relaxed small-shoulder schoolboy.'],
    ['J02_FIRST_JUMP_AIRBORNE_OUTWARD','2','First genuinely AIRBORNE small jump with both shoe soles separated from floor, legs moving SIDEWAYS OUTWARD to astride, arms rising laterally, no walking.'],
    ['J03_LAND_ASTRIDE_ARMS_ABOVE_SHOULDERS','3','LANDED grounded astride stance, two soles contact floor, both straight arms SLIGHTLY above shoulder level, shoulders must NOT widen or gain bulky deltoids.'],
    ['J04_SECOND_JUMP_AIRBORNE_INWARD','4','SECOND distinct genuinely AIRBORNE return jump, both soles visibly off floor, feet moving SIDEWAYS INWARD toward each other and arms LOWERING. Opposite motion phase from first jump, no front-back scissor.']
  ],camera:'Fixed full-body near-frontal oblique 10 degrees, full shoes, full fingers, floor gap visibly separate when airborne, portrait.'}
};

fs.mkdirSync(path.join(root,outDir),{recursive:true});
let count=0;
for(const [label,entry] of Object.entries(styles)) {
  const exercise=manifest.exercises[entry.exercise];
  const source=exercise.owner_preferred_high_res_source_card || exercise.selected_low_res_card;
  const approvedAssets=chart1.identity_current_assets;
  const refs=[master.drive_id,...(exercise.required_pose_anchor_files||[]).map(name=>approvedAssets[name].drive_id),...(exercise.required_pose_anchor_drive_ids||[])];
  const localSourceFiles={[master.drive_id]:master.github_path};
  for(const name of exercise.required_pose_anchor_files||[])localSourceFiles[approvedAssets[name].drive_id]=approvedAssets[name].github_path;
  if(label==='EX01')localSourceFiles['1zNEJgbo5wm-24kSOxJ47FRsZrD_WRMbH']=`${inputs}/EX01_current_T01_overhead.png`;
  const distinct=[...new Set(refs)];
  for (const [phase,idx,action] of entry.phases) {
    const corrective=`${label==='EX01' ? 'CORRECTIVE EX01 SOFT-KNEES RETAKE: The earlier high-resolution EX01 attempt drifted away from the owner-selected B Soft Knees card. Match the youthfully slim, narrow-shouldered, relatively short-bodied boy IN THE EXACT CHOSEN CARD CELL, not the slightly taller or stronger earlier high-resolution attempts. Match the chosen cell\'s precise camera viewpoint, hip hinge, knee bend, arm positions, wristband, head tilt, foot spacing, proportions, and amount of white space. The B card\'s soft deltoids, smooth nonmuscular upper arms and non-athlete waist are mandatory. Existing Chart 1 overhead anchor is pose provenance only: do not import its different silhouette or override this B cell. Neither broaden the shoulders nor raise the muscular definition. Correct a specific pose discrepancy: T02 must hinge deeper with lower dangling fingertips, T03 must show a genuine further small press with modest knee flexion and fingertips noticeably closer to the floor, and T05 must show only the B cell\'s modest lean, not a large arch. Preserve visually recognizable near-identical Mark across all four unique EX01 phases. ' : ''}`;
    const referenceInstructions=label==='EX01' ? `Supplied reference images in order: first the immutable real Mark v1.6 front full-body face/physical identity; second the full current selected Chart 2 ${label} low-res source card for the complete sequence and exact body silhouette; third exactly this phase's small crop for precise POSE GEOMETRY and camera (NOT final pixel resolution); fourth the 45-degree Mark v1.6 identity angle; fifth the current Chart 1 overhead T01 as a lower-priority historical pose anchor for EX01 only.` : `Reference image 1 is the immutable real Mark v1.6 front full-body face/physical identity. Reference image 2 is the current Chart 2 ${label} low-res source card for POSE SEQUENCE only; reference image 3 is exactly the chosen phase crop for POSE GEOMETRY and camera ONLY, not final resolution. Additional required approved v1.6 exercise-specific anchors support identity and form.`;
    const prompt=`Use case: photorealistic-natural. Asset type: one NATIVE HIGH-RES SINGLE-POSE photographic workout keyframe, NOT a card, NOT a crop enlargement. ${referenceInstructions} ${corrective}${entry.camera} Pure WHITE seamless studio with a realistic short floor contact shadow; soft natural photographic lighting, real youthful skin and woven clothes. Reconstruct ONE NEW standalone high-definition photograph from the source identity, do not paste/resize the tiny source-card image and do not make an image grid. Subject is SAME ordinary 12-13-year-old Mark with short messy mostly straight brown hair, youthful soft face, slim-to-average belly and ordinary narrow shoulders, soft rounded nonmuscular deltoids and modest upper-arm circumference. At arms-up phases especially: shoulders NEVER broader, older, stronger or more defined than reference master. Medium blue sleeveless tank, loose light-grey notched shorts with only one small italic CFC at his own left front pocket, blue matched youth running shoes with small yellow lace locks, grey socks and single black wristband. For ${label} ${phase}: ${action} Keep complete head, all fingers, and both shoes in the frame, plenty of white internal margins; same scale and lens as the other phases of this same exercise. No distorted anatomy, impossible limb lengths, floating grounded feet, athletic adult body, cutoffs, duplicated limbs, lettering, borders, extra people, props or mats. Output only ONE full-resolution photo candidate for native 5BX TEST still selection, no video.`;
    const plan={chart:2,repo_head:head,exercise:entry.exercise,phase,generation_mode:'mark_v16_pose_candidate',output_type:'single_pose_still_candidate',identity_master_drive_id:master.drive_id,identity_master_sha256:master.sha256,identity_attached_as_image:true,reference_drive_ids:distinct,reference_attached_as_images:true,provider:'OpenAI built-in imagegen',model:'built-in imagegen',source_card:{drive_id:source.drive_id,sha256:source.sha256,path:`${inputs}/${entry.file}`},pose_guide:`${crops}/${label}_phase${idx.padStart(2,'0')}_POSE_GUIDE_NOT_HIGHRES.png`,prompt,visual_review:{white_background:true,correct_mark:true,correct_pose_order:true,reviewer:'5BX workflow owner-approved 2026-12-01 selected current v1.6 source cards; high-res pose candidates require post-generation QA'},latest_traveler_reviewed:true,open_prs_reviewed:true,local_source_files:localSourceFiles};
    const file=path.join(root,outDir,`${label}_${phase}_plan.json`);
    fs.writeFileSync(file,JSON.stringify(plan,null,2)+'\n');
    count++;
  }
}
console.log(`Compiled ${count} distinct native still plans with exact prompts; reuse symmetric and return phases.`);
