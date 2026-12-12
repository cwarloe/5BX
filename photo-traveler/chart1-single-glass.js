(() => {
"use strict";
const target = document.getElementById("tracks");
const score = document.getElementById("review-progress");
const key = "5bx-chart1-single-glass-review-v2";
let data = null, saved = {}, animations = new Map();
function h(v){return String(v??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
function media(name){return data.base+name;}
function noteFor(ex){return ex.id==="EX01"?"Video frames chosen over the broad-shouldered stills.":ex.hint;}
function readReview(){try{saved=JSON.parse(localStorage.getItem(key)||"{}")||{};}catch(_){saved={};}}
function persist(){try{localStorage.setItem(key,JSON.stringify(saved));}catch(_){}updateScore();}
function updateScore(){const done=Object.values(saved).filter(x=>x&&(x.poses||x.video)).length;score.textContent=done+"/6 exercises reviewed";}
function poseHTML(ex,p,i){
 const duplicate=ex.slots.findIndex(q=>q.image===p.image)!==i;
 return '<figure class="shot"><img data-zoom loading="lazy" src="'+h(media(p.image))+'" alt="'+h(ex.name+" "+p.phase+" "+p.label)+'" title="Enlarge here without opening Drive">'
   +'<figcaption><b>'+(i+1)+' · '+h(p.phase)+'</b>'+h(p.label)+(duplicate?' (return)':'')+'</figcaption></figure>';
}
function card(ex){
 const pic=media(ex.slots[0].image);
 const held=!ex.video;
 const movie=held?'<div class="no-video"><strong>No qualifying video</strong><p>The available alternating-leg clip is not physically correct. Approve the still sequence independently; motion is on HOLD.</p></div>'
   :'<video controls muted loop playsinline preload="metadata" poster="'+h(pic)+'" data-media="'+h(media(ex.video.path))+'" aria-label="'+h(ex.name+' current TEST video')+'"></video>';
 const buttons=kind=>'<div class="feedback-row" data-kind="'+kind+'"><strong>'+(kind==="poses"?"Stills":"Video")+'</strong>'+
   '<button type="button" class="choice" data-value="yes" aria-pressed="false">✓ Looks right</button>'+
   '<button type="button" class="choice bad" data-value="fix" aria-pressed="false">Needs change</button></div>';
 return '<section class="track" id="'+h(ex.id.toLowerCase())+'" data-ex="'+h(ex.id)+'">'+
  '<div class="track-head"><h2>'+h(ex.id)+' · '+h(ex.name)+'</h2><span class="flag '+(held?'hold':'')+'">'+h(ex.status)+'</span></div>'+
  '<p class="note">'+h(noteFor(ex))+'</p>'+
  '<div class="comparison"><div class="panel"><h3>Selected stills · exact order</h3><div class="sequence">'+ex.slots.map((p,i)=>poseHTML(ex,p,i)).join("")+'</div>'+
  '<p class="mini">Every picture is already visible. Returns reuse the same source. Tap a picture to enlarge it here.</p>'+
  '<div class="flip" data-flip data-index="0"><img class="flip-img" data-flip-img data-zoom src="'+h(pic)+'" alt="'+h(ex.name+' automatic five-frame flipbook')+'">'+
  '<div class="flip-bar"><span data-flip-caption>1 / '+ex.slots.length+' · '+h(ex.slots[0].label)+'</span><button type="button" data-flip-action="toggle">Pause flipbook</button></div></div></div>'+
  '<div class="panel"><h3>'+(held?'Motion video · not yet qualified':'Best current video · watch here')+'</h3>'+
  '<div class="video-box">'+movie+'</div>'+
  '<p class="video-desc">'+h(ex.video?ex.video.review_type+" · "+ex.video.review_note:ex.hold_note)+'</p>'+
  '<div class="feedback">'+buttons("poses")+buttons("video")+
  '<details><summary>Optional note for this exercise</summary><textarea data-notes rows="2" placeholder="What should we fix, or what looked especially good?"></textarea></details>'+
  '</div></div></div></section>';
}
function repaintControls(article){
 const row=saved[article.dataset.ex]||{};
 article.querySelectorAll(".feedback-row").forEach(r=>{
  const active=row[r.dataset.kind]||"";
  r.querySelectorAll(".choice").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.value===active)));
 });
 article.querySelector("[data-notes]").value=row.notes||"";
}
function startFlip(article){
 const group=article.querySelector("[data-flip]");if(!group||group.dataset.paused==="true"||animations.has(article.dataset.ex))return;
 const ex=data.exercises.find(x=>x.id===article.dataset.ex);
 const timer=setInterval(()=>{
  const i=(Number(group.dataset.index)+1)%ex.slots.length,p=ex.slots[i];
  group.dataset.index=String(i);
  group.querySelector("[data-flip-img]").src=media(p.image);
  group.querySelector("[data-flip-img]").alt=ex.name+" "+p.phase+" "+p.label;
  group.querySelector("[data-flip-caption]").textContent=(i+1)+" / "+ex.slots.length+" · "+p.label;
 },750);
 animations.set(article.dataset.ex,timer);
}
function stopFlip(article){
 const t=animations.get(article.dataset.ex);
 if(t){clearInterval(t);animations.delete(article.dataset.ex);}
}
function mount(record){
 data=record;readReview();
 document.getElementById("master-image").src=record.master;
 document.getElementById("detail-image").src=record.identity_sheet;
 target.innerHTML=record.exercises.map(card).join("");
 target.querySelectorAll(".track").forEach(repaintControls);
 updateScore();
 const obs=new IntersectionObserver(entries=>{
  entries.forEach(entry=>{
   const article=entry.target, video=article.querySelector("video");
   if(entry.isIntersecting){
    startFlip(article);
    if(video){
     if(!video.src){video.src=video.dataset.media;}
     const run=video.play();if(run&&run.catch)run.catch(()=>{});
    }
   }else{
    stopFlip(article);
    if(video)video.pause();
   }
  });
 },{rootMargin:"80px 0px 80px 0px",threshold:.08});
 target.querySelectorAll(".track").forEach(x=>obs.observe(x));
}
target.addEventListener("click",event=>{
 const article=event.target.closest(".track");if(!article)return;
 const btn=event.target.closest("button");
 if(btn?.classList.contains("choice")){
  const kind=btn.closest(".feedback-row").dataset.kind;
  saved[article.dataset.ex]??={};
  saved[article.dataset.ex][kind]=btn.dataset.value;
  repaintControls(article);persist();return;
 }
 if(btn?.dataset.flipAction==="toggle"){
  const group=article.querySelector("[data-flip]");
  const paused=group.dataset.paused!=="true";
  group.dataset.paused=String(paused);
  btn.textContent=paused?"Play flipbook":"Pause flipbook";
  if(paused)stopFlip(article);else startFlip(article);
  return;
 }
 const photo=event.target.closest("img[data-zoom]");
 if(photo){
  const modal=document.getElementById("zoom");
  document.getElementById("zoom-title").textContent=photo.alt||"Selected pose";
  const img=document.getElementById("zoom-image");img.src=photo.src;img.alt=photo.alt;
  modal.showModal();
 }
});
target.addEventListener("input",event=>{
 if(!event.target.matches("[data-notes]"))return;
 const article=event.target.closest(".track");
 saved[article.dataset.ex]??={};
 saved[article.dataset.ex].notes=event.target.value;persist();
});
document.getElementById("zoom-close").addEventListener("click",()=>document.getElementById("zoom").close());
document.getElementById("zoom").addEventListener("click",event=>{if(event.target.id==="zoom")event.target.close();});
function compiledReport(){
 const lines=["5BX Chart 1 — One-pane visual approval","Review: "+location.href,""];
 data.exercises.forEach(ex=>{
  const v=saved[ex.id]||{};
  lines.push(ex.id+" "+ex.name,"  STILLS: "+(v.poses==="yes"?"AGREE":v.poses==="fix"?"CHANGE":"NOT REVIEWED"),
    "  VIDEO: "+(v.video==="yes"?"AGREE":v.video==="fix"?"CHANGE":ex.video?"NOT REVIEWED":"NO QUALIFIED VIDEO"),
    v.notes?"  NOTES: "+v.notes:"");
 });
 return lines.join("\n");
}
document.getElementById("copy-decisions").addEventListener("click",async()=>{
 const value=compiledReport(),b=document.getElementById("copy-decisions");
 try{await navigator.clipboard.writeText(value);b.textContent="Copied — paste into ChatGPT";}catch(_){
  const ta=document.createElement("textarea");ta.value=value;document.body.appendChild(ta);ta.select();
  try{document.execCommand("copy");b.textContent="Copied — paste into ChatGPT";}
  catch(_error){b.textContent="Copy unavailable on this browser";}
  ta.remove();
 }
});
fetch("./chart1_single_glass_TEST.json",{cache:"no-store"}).then(r=>{if(!r.ok)throw Error(r.status);return r.json();})
 .then(mount).catch(err=>{target.innerHTML='<p role="alert">The local review media index could not load ('+h(err.message)+'). Try refreshing this page. <a href="./chart1_single_glass_TEST.json">Review manifest</a>.</p>';});
})();