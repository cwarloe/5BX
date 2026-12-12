#!/usr/bin/env node
"use strict";
/** Prevent regression to Drive-clickthrough in the Chart 1 results-first review. */
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const root=path.resolve(__dirname,"..");
const read=p=>fs.readFileSync(path.join(root,p));
const source="photo-traveler/chart1_single_glass_TEST.json";
const j=JSON.parse(read(source));
const base="photo-traveler/assets/owner-review-20261211/";
const expected=["EX01","EX02","EX03","EX04","EX05A","EX05B"];
assert.deepEqual(j.exercises.map(e=>e.id),expected);
assert.equal(j.schema,"5bx-chart1-single-glass/v2");
assert.equal(j.exercises.filter(e=>e.video).length,5);
assert.equal(j.exercises.find(e=>e.id==="EX03").video,null);
let shots=0;const uniques=new Set(),referenced=new Set();
for(const ex of j.exercises){
 assert.equal(ex.slots.length,5,ex.id+" needs all five visible phases");
 for(const p of ex.slots){
  shots++;uniques.add(p.image);referenced.add(p.image);
  assert.match(p.image,/^[a-z0-9_-]+\.jpg$/);
  assert.equal(typeof p.phase,"string");
 }
 assert.equal(ex.slots[0].image,ex.slots[4].image,ex.id+" must return to the same source image");
 if(ex.video){referenced.add(ex.video.path);assert.match(ex.video.path,/\.mp4$/);}
}
assert.equal(shots,30);assert.equal(uniques.size,18);
assert.equal(referenced.size,23);
assert.deepEqual([...referenced].sort(),Object.keys(j.web_asset_git_blobs).sort());
for(const [name,sha] of Object.entries(j.web_asset_git_blobs)){
 const data=read(base+name);
 const blob=crypto.createHash("sha1").update("blob "+data.length+"\0").update(data).digest("hex");
 assert.equal(blob,sha,name+" differs from pinned Git blob");
}
for(const name of ["chart1-review.html","chart1-single-glass.js","chart1-single-glass.css"]){
 assert.ok(fs.existsSync(path.join(root,"photo-traveler",name)),name+" missing");
}
const html=read("photo-traveler/chart1-review.html").toString();
const js=read("photo-traveler/chart1-single-glass.js").toString();
assert.match(html,/id="tracks"/);assert.match(js,/IntersectionObserver/);
assert.doesNotMatch(html+js,/drive\.google\.com/);
for(const old of ["chart1.html","chart1-storyboard.html"]){
 assert.match(read("photo-traveler/"+old).toString(),/chart1-review\.html/);
}
const master=read("photo-traveler/master-storyboard.html").toString();
assert.match(master,/story:'chart1-review\.html'/);
assert.equal(j.exercises[0].slots[0].origin.kind,"video-frame");
console.log("PASS: 18 web still previews, 30 slots, 5 local videos, EX03 HOLD, no Google Drive requests; all 23 Git blobs match");
