(function(){
"use strict";
const root=document.getElementById("exercise-root");
let model=null;const items={},timers={};
const esc=v=>String(v??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function card(ex){
 const held=!ex.video;
 const slot=s=>'<figure class="pose"><div class="pose-image"><img loading="lazy" src="'+esc(s.src)+'" alt="'+esc(s.phase+" "+s.label)+'"></div><figcaption><strong>'+esc(s.phase)+'</strong>'+esc(s.label)+'</figcaption></figure>';
 const message=held?'<div class="novideo">No qualifying motion video yet.<br>Alternating-leg movement is on HOLD.</div>'
 :'<div class="novideo">Moving video available in your private offline review.<br>Public playback is intentionally withheld pending owner approval.</div>';
 return '<article class="exercise" data-code="'+esc(ex.code)+'" id="'+esc(ex.code.toLowerCase())+'"><div class="exercise-head"><h2>'+esc(ex.code+" · "+ex.title)+'</h2><span class="'+(held?'hold':'')+'">'+(held?'MOTION HOLD':'PRIVATE VIDEO REVIEW')+'</span></div>'+
 '<div class="exercise-content"><div class="poses"><h3>Selected stills · chronological order</h3><div class="pose-strip">'+ex.slots.map(slot).join("")+'</div>'+
 '<div class="flip-controls"><button type="button" data-action="play">▶ Flipbook</button><button type="button" data-action="pause">Pause</button><button type="button" data-action="prev">◀</button><button type="button" data-action="next">▶</button><span class="frame-name" data-phase></span></div><div class="flip-stage"><img data-big alt="" loading="lazy"></div></div>'+
 '<div class="film"><h3>Video review</h3>'+message+'<p class="load-status">Your standalone offline HTML review, delivered privately, includes the corresponding playable clips without Google Drive navigation.</p>'+
 '<div class="verdict"><label>My verdict</label><select data-decision aria-label="Review result for '+esc(ex.title)+'"><option value="">Not reviewed</option><option value="Yes">Yes — looks good</option><option value="Revise">Needs correction</option><option value="Hold">Hold</option></select><input data-note aria-label="Optional note" placeholder="Optional note"></div>'+
 '<details class="provenance"><summary>Sources, only if needed</summary><p>'+esc(ex.stillSource)+'</p><p>'+esc(ex.review)+'</p><p>Exact source IDs: <a href="./chart1_single_glass_current_TEST.json">Review manifest</a>.</p></details>'+
 '</div></div></article>';
}
function show(ex,node,i){
 i=(i+ex.slots.length)%ex.slots.length;node.dataset.step=String(i);
 const s=ex.slots[i],img=node.querySelector("[data-big]");
 img.src=s.src;img.alt=ex.title+" · "+s.label;
 node.querySelector("[data-phase]").textContent=(i+1)+"/"+ex.slots.length+" · "+s.label;
 node.querySelectorAll(".pose").forEach((p,j)=>{p.style.outline=j===i?"2px solid #be7c4b":"none";});
}
function stop(code){if(timers[code])clearInterval(timers[code]);delete timers[code];}
function save(ex,node){try{localStorage.setItem("5bx_review_"+ex.code,JSON.stringify({d:node.querySelector("[data-decision]").value,n:node.querySelector("[data-note]").value}));}catch(_){}}
function restore(ex,node){try{const x=JSON.parse(localStorage.getItem("5bx_review_"+ex.code)||"null");if(x){node.querySelector("[data-decision]").value=x.d||"";node.querySelector("[data-note]").value=x.n||"";}}catch(_){}}
function init(d){
 if(!d||!d.exercises||d.exercises.length!==6)throw Error("Incomplete source index");model=d;
 root.innerHTML=d.exercises.map(card).join("");
 d.exercises.forEach(ex=>{const node=root.querySelector('[data-code="'+ex.code+'"]');items[ex.code]={ex,node};restore(ex,node);show(ex,node,0);});
}
root.addEventListener("click",event=>{
 const button=event.target.closest("button");if(!button)return;const node=button.closest(".exercise");if(!node)return;
 const ex=items[node.dataset.code].ex,act=button.dataset.action,i=Number(node.dataset.step||"0");
 if(act==="play"){stop(ex.code);show(ex,node,0);let j=0;timers[ex.code]=setInterval(()=>{j=(j+1)%ex.slots.length;show(ex,node,j);},700);}
 else if(act==="pause")stop(ex.code);
 else if(act==="prev"){stop(ex.code);show(ex,node,i-1);}
 else if(act==="next"){stop(ex.code);show(ex,node,i+1);}
});
["change","input"].forEach(evt=>root.addEventListener(evt,event=>{const node=event.target.closest(".exercise");if(node)save(items[node.dataset.code].ex,node);}));
document.getElementById("show-all-stills").addEventListener("click",event=>{const enabled=document.body.classList.toggle("expanded");event.target.textContent=enabled?"Compact poses":"Enlarge all poses";});
document.getElementById("copy").addEventListener("click",async event=>{
 if(!model)return;
 const lines=["5BX Chart 1 / Mark v1.6 / public stills-only review",
 "For moving clips use the private offline HTML review delivered in ChatGPT."];
 model.exercises.forEach(ex=>{const node=items[ex.code].node;lines.push(ex.code+" "+ex.title+": "+(node.querySelector("[data-decision]").value||"Not reviewed")+(node.querySelector("[data-note]").value.trim()?" — "+node.querySelector("[data-note]").value.trim():""));});
 const value=lines.join("\n");
 try{await navigator.clipboard.writeText(value);event.target.textContent="Copied — paste into ChatGPT";}catch(_){window.prompt("Copy your review",value);}
});
fetch("./chart1_single_glass_current_TEST.json",{cache:"no-cache"}).then(r=>{if(!r.ok)throw Error("HTTP "+r.status);return r.json();}).then(init).catch(err=>{
 root.innerHTML="<p>Could not load the stills: "+esc(err.message)+". <a href='./chart1_single_glass_current_TEST.json'>Source record</a>.</p>";
});
})();