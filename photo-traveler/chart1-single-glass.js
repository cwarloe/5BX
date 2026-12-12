(function () {
"use strict";
var root=document.getElementById("exercise-root"),model=null,items={},timers={},loaded={};
var older={EX01:"ex01-toe-touch-loop-480p.mp4",EX02:"ex02-partial-situp-v2-loop-480p.mp4",EX04:"ex04-knee-pushup-loop-480p.mp4",EX05A:"ex05a-run-grok-extend-loop-480p.mp4",EX05B:"ex05b-scissor-hops-grok-win-480p.mp4"};
function esc(v){return String(v==null?"":v).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
function frameURL(ex,s){return s.src||((items[ex.code]&&items[ex.code].captures)?items[ex.code].captures.get(s.frameTime):"")||"";}
function figure(ex,s,i){
 var repeated=ex.slots.findIndex(function(t){return t.src?t.src===s.src:t.frameTime===s.frameTime;})<i;
 return '<figure class="pose '+(!s.src?"placeholder ":"")+(repeated?"same":"")+'" data-step="'+i+'"><div class="pose-image"><img '+(s.src?'src="'+esc(s.src)+'" ':'hidden ')+'loading="lazy" alt="'+esc(s.label)+'"></div><figcaption><strong>'+esc(s.phase)+(repeated?" ↺":"")+'</strong>'+esc(s.label)+'</figcaption></figure>';
}
function card(ex){
 var held=!ex.video;
 return '<article class="exercise" data-code="'+esc(ex.code)+'" id="'+esc(ex.code.toLowerCase())+'"><div class="exercise-head"><h2>'+esc(ex.code+" · "+ex.title)+'</h2><span class="'+(held?"hold":"")+'">'+(held?"NO QUALIFYING VIDEO · HOLD":"MOVING VIDEO · TEST")+'</span></div>'
 +'<div class="exercise-content"><div class="poses"><h3>Selected stills · chronological order</h3><div class="pose-strip">'+ex.slots.map(function(s,i){return figure(ex,s,i);}).join("")+'</div>'
 +'<div class="flip-controls"><button type="button" data-action="play">▶ Flipbook</button><button type="button" data-action="pause">Pause</button><button type="button" data-action="prev">◀</button><button type="button" data-action="next">▶</button><span class="frame-name" data-phase></span></div><div class="flip-stage"><img data-big hidden alt=""></div></div>'
 +'<div class="film"><h3>'+(held?"No qualified moving clip":"Best working motion candidate")+'</h3>'
 +(held?'<div class="novideo">No qualifying moving video.<br>The near and far legs still need genuine alternation.</div>':'<video controls muted loop playsinline preload="metadata" aria-label="'+esc(ex.title+' current video')+'"></video><p class="load-status" aria-live="polite">Loading the TEST video directly from this site…</p>')
 +'<div class="verdict"><label>My verdict</label><select data-decision aria-label="Review result for '+esc(ex.title)+'"><option value="">Not reviewed</option><option value="Yes">Yes — looks good</option><option value="Revise">Needs correction</option><option value="Hold">Hold</option></select><input data-note aria-label="Optional note" placeholder="Optional note"></div>'
 +'<details class="provenance"><summary>Source notes, only if needed</summary><p>'+esc(ex.stillSource)+'</p><p>'+esc(ex.review)+'</p>'+(ex.video?'<p>Original moving video source '+esc(ex.video.source)+' · '+esc(ex.video.sha256)+'</p>':'')+'<p>Exact source manifest: <a href="./chart1_single_glass_current_TEST.json">review record</a>.</p></details>'
 +'</div></div></article>';
}
function show(ex,node,index){
 index=(index+ex.slots.length)%ex.slots.length;node.dataset.step=String(index);
 var s=ex.slots[index],url=frameURL(ex,s),img=node.querySelector("[data-big]");
 if(url){img.src=url;img.hidden=false;img.alt=ex.title+" · "+s.label;}else img.hidden=true;
 node.querySelector("[data-phase]").textContent=(index+1)+"/"+ex.slots.length+" · "+s.label;
 node.querySelectorAll(".pose").forEach(function(p,i){p.style.outline=i===index?"2px solid #be7c4b":"none";});
}
function stop(code){if(timers[code])clearInterval(timers[code]);delete timers[code];}
function save(ex,node){try{localStorage.setItem("5bx_review_"+ex.code,JSON.stringify({d:node.querySelector("[data-decision]").value,n:node.querySelector("[data-note]").value}));}catch(_){}}
function restore(ex,node){try{var x=JSON.parse(localStorage.getItem("5bx_review_"+ex.code)||"null");if(x){node.querySelector("[data-decision]").value=x.d||"";node.querySelector("[data-note]").value=x.n||"";}}catch(_){}}
function once(v,name){return new Promise(function(resolve,reject){
 var timer=setTimeout(function(){cleanup();reject(new Error("Timed out loading frame"));},18000);
 function cleanup(){clearTimeout(timer);v.removeEventListener(name,success);v.removeEventListener("error",failure);}
 function success(){cleanup();resolve();}function failure(){cleanup();reject(new Error("Cannot decode video"));}
 v.addEventListener(name,success,{once:true});v.addEventListener("error",failure,{once:true});
});}
async function capture(videoURL,ex){
 var v=document.createElement("video");v.muted=true;v.playsInline=true;v.preload="auto";v.src=videoURL;
 if(v.readyState<1)await once(v,"loadedmetadata");
 var map=new Map(),times=[...new Set(ex.slots.map(function(s){return s.frameTime;}))];
 for(var i=0;i<times.length;i++){
   var t=times[i],wait=once(v,"seeked");v.currentTime=Math.max(.05,Math.min(v.duration-.12,t));await wait;
   var canvas=document.createElement("canvas");canvas.width=960;canvas.height=540;
   var c=canvas.getContext("2d");c.fillStyle="#fff";c.fillRect(0,0,960,540);c.drawImage(v,0,0,960,540);
   map.set(t,canvas.toDataURL("image/jpeg",.88));
 }
 v.removeAttribute("src");v.load();return map;
}
async function localVideo(ex){
 var arr=await Promise.all(Array.from({length:ex.video.parts},async function(_,i){
  var r=await fetch(ex.video.chunkPath+String(i).padStart(2,"0")+".part");
  if(!r.ok)throw new Error("Video part "+i+" HTTP "+r.status);return r.arrayBuffer();
 }));
 var total=arr.reduce(function(n,b){return n+b.byteLength;},0);
 if(total!==ex.video.size)throw new Error("Incomplete video: "+total+" bytes");
 return URL.createObjectURL(new Blob(arr,{type:"video/mp4"}));
}
async function startMedia(ex,node){
 if(!ex.video||loaded[ex.code])return;loaded[ex.code]=true;
 var status=node.querySelector(".load-status"),v=node.querySelector("video"),src;
 try{
   if(ex.video.webPreview){src=ex.video.webPreview;status.textContent="Direct site-hosted TEST video; no sign-in needed.";}
   else {src=await localVideo(ex);status.textContent="Ready to play here. No Google Drive login.";}
 }catch(error){
   src="./assets/mark-v16-latest/"+older[ex.code];
   status.textContent="Showing an older site-hosted fallback clip, not the currently selected TEST footage.";
 }
 v.src=src;v.preload="metadata";v.muted=true;v.poster=ex.slots[0].src||"";v.load();
 var rect=node.getBoundingClientRect();if(rect.top<window.innerHeight&&rect.bottom>0){var p=v.play();if(p&&p.catch)p.catch(function(){});}
 if(ex.code==="EX01" && ex.slots.some(function(s){return !s.src;})){
  try{
   var images=await capture(src,ex);items[ex.code].captures=images;
   node.querySelectorAll(".pose").forEach(function(p,i){
     var frame=frameURL(ex,ex.slots[i]),img=p.querySelector("img");
     if(frame){img.src=frame;img.hidden=false;p.classList.remove("placeholder");}
   });
   show(ex,node,Number(node.dataset.step||"0"));
  }catch(err){status.textContent+=" The still-frame capture is unavailable on this browser; the motion video remains playable.";}
 }
}
function init(d){
 if(!d||!d.exercises||d.exercises.length!==6)throw new Error("Incomplete review index");model=d;
 root.innerHTML=d.exercises.map(card).join("");
 d.exercises.forEach(function(ex){
   var node=root.querySelector('[data-code="'+ex.code+'"]');items[ex.code]={ex:ex,node:node,captures:null};
   node.dataset.step="0";restore(ex,node);show(ex,node,0);
 });
 var observer=new IntersectionObserver(function(entries){
  entries.forEach(function(entry){if(entry.isIntersecting){var value=items[entry.target.dataset.code];startMedia(value.ex,value.node);observer.unobserve(entry.target);}});
 },{rootMargin:"500px 0px"});
 root.querySelectorAll(".exercise").forEach(function(node){observer.observe(node);});
 var vis=new IntersectionObserver(function(entries){entries.forEach(function(entry){var v=entry.target.querySelector("video");if(!v||!v.src)return;if(entry.isIntersecting){var p=v.play();if(p&&p.catch)p.catch(function(){});}else v.pause();});},{threshold:.12});
 root.querySelectorAll(".exercise").forEach(function(node){vis.observe(node);});
}
root.addEventListener("click",function(event){
 var button=event.target.closest("button");if(!button)return;
 var node=button.closest(".exercise");if(!node)return;
 var ex=items[node.dataset.code].ex,action=button.dataset.action,index=Number(node.dataset.step||"0");
 if(action==="play"){stop(ex.code);show(ex,node,0);var k=0;timers[ex.code]=setInterval(function(){k=(k+1)%ex.slots.length;show(ex,node,k);},590);}
 else if(action==="pause")stop(ex.code);
 else if(action==="prev"){stop(ex.code);show(ex,node,index-1);}
 else if(action==="next"){stop(ex.code);show(ex,node,index+1);}
});
["input","change"].forEach(function(kind){root.addEventListener(kind,function(event){
 var node=event.target.closest(".exercise");if(node){var ex=items[node.dataset.code].ex;save(ex,node);}
});});
document.getElementById("show-all-stills").addEventListener("click",function(event){
 var active=document.body.classList.toggle("expanded");
 event.target.textContent=active?"Compact poses":"Enlarge all poses";
});
document.getElementById("copy").addEventListener("click",async function(event){
 if(!model)return;
 var text=["5BX Chart 1 / Mark v1.6 / visible production review","https://cwarloe.github.io/5BX/photo-traveler/chart1-review.html"].concat(model.exercises.map(function(ex){
  var node=items[ex.code].node;
  return ex.code+" "+ex.title+": "+(node.querySelector("[data-decision]").value||"Not reviewed")+(node.querySelector("[data-note]").value.trim()?" — "+node.querySelector("[data-note]").value.trim():"");
 })).join("\n");
 try{await navigator.clipboard.writeText(text);event.target.textContent="Copied — paste into ChatGPT";}
 catch(_){window.prompt("Copy your review",text);}
});
fetch("./chart1_single_glass_current_TEST.json",{cache:"no-cache"}).then(function(r){if(!r.ok)throw new Error("HTTP "+r.status);return r.json();}).then(init).catch(function(err){
 root.innerHTML="<p>Could not load the page assets: "+esc(err.message)+". <a href='./chart1_single_glass_current_TEST.json'>Review source file</a>.</p>";
});
})();
