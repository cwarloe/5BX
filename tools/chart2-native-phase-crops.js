#!/usr/bin/env node
// Source/reference preparation only. These crops are NOT native high-res stills.
const fs=require('fs');
const path=require('path');
const {spawnSync}=require('child_process');
const root=path.resolve(__dirname,'..');
const inputDir=path.join(root,'photo-traveler/experiments/2026-11-30-chart2/selected_card_inputs');
const cropsDir=path.join(root,'photo-traveler/experiments/2026-11-30-chart2/pose_only_crops');
const specs={
  EX01:{file:'EX01_B_SOFT_KNEES.png',crops:[[0,0,399,654],[400,0,399,654],[800,0,399,654],[0,657,399,654],[400,657,399,654]]},
  EX02:{file:'EX02_A.png',crops:[[0,0,590,441],[592,0,590,441],[1183,0,590,441],[0,444,884,441]]},
  EX03:{file:'EX03_A.png',crops:[[10,95,494,392],[522,95,494,392],[1033,95,494,392],[10,555,750,408]]},
  EX04:{file:'EX04_A.png',crops:[[5,5,554,461],[562,5,550,461],[1116,5,549,461],[5,475,828,460]]},
  EX05B:{file:'EX05B_B.png',crops:[[2,2,306,879],[314,2,363,879],[681,2,412,879],[1099,2,360,879]]}
};
fs.mkdirSync(cropsDir,{recursive:true});
for (const [exercise,spec] of Object.entries(specs)) {
  for(let i=0;i<spec.crops.length;i++) {
    const [x,y,w,h]=spec.crops[i];
    const out=path.join(cropsDir,`${exercise}_phase${String(i+1).padStart(2,'0')}_POSE_GUIDE_NOT_HIGHRES.png`);
    const result=spawnSync('ffmpeg',['-v','error','-y','-i',path.join(inputDir,spec.file),'-vf',`crop=${w}:${h}:${x}:${y}`,'-frames:v','1',out],{encoding:'utf8'});
    if(result.status!==0)throw Error(`${exercise} ${i+1}: ${result.stderr}`);
  }
}
console.log('Prepared 21 original-card pose reference crops; not native standalone artworks.');
