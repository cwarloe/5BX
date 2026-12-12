(function(){
"use strict";
const root=document.getElementById("exercise-root");let model=null;
const cards=new Map(),timers=new Map();
const esc=x=>String(x??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function card(ex){
 const hold=!ex.video;
 const poses=ex.slots.map((s,i)=>'<figure class="pose"><div class="pose-image"><img loading="lazy" src="'+esc(s.src)+'" alt="'+esc(s.phase+' '+s.label)+'"></div><figcaption><strong>'+esc(s.phase)+'</strong>'+esc(s.label)+'</figcaption></figure>').join("");
 const poster=hold?'<div class="novideo">No qualifying moving video yet.<p>The current motion repeatedly raises the far leg.</p></div>'
  :'<img class="preview-still" src="'+esc(ex.video.poster)+'" loading="lazy" alt="'+esc(ex.code+' frame from current TEST video')+'"><p class="load-status">Frame from the current motion TEST. The full moving clip is in the private single-page review kit, not published on this website.</p>';
 return '<article class="exercise" data-code="'+esc(ex.code)+'" id="'+esc(ex.code.toLowerCase())+'"><div class="exercise-head"><h2>'+esc(ex.code+' · '+ex.title)+'</h2><span class="'+(hold?'hold':'')+'">'+(hold?'MOTION HOLD':'STILLS + VIDEO FRAME · TEST')+'</span></div>'
 +'<div class="exercise-content"><div class="poses"><h3>Selected stills · five positions in order</h3><div class="pose-strip">'+poses+'</div>'
 +'<div class="flip-controls"><button type="button" data-action="play">▶ Flipbook</button><button type="button" data-action="pause">Pause</button><button type="button" data-action="prev">◀</button><button type="button" data-action="next">▶</button><span class="frame-name"></span></div>'
 +'<div class="flip-stage"><img data-big src="'+esc(ex.slots[0].src)+'" alt="'+esc(ex.slots[0].label)+'"></div></div>'
 +'<div class="film"><h3>'+(hold?'Moving clip · not accepted':'From the selected moving video')+'</h3>'+poster
 +'<div class="verdict"><label>My verdict</label><select data-decision aria-label="Review '+esc(ex.code)+'"><option value="">Not reviewed</option><option value="Yes">Yes — looks good</option><option value="Revise">Needs correction</option><option value="Hold">Hold</option></select><input data-note aria-label="Optional note" placeholder="Optional note"></div>'
 +'<details class="provenance"><summary>Source details (optional)</summary><p>'+esc(ex.stillSource)+'</p><p>'+esc(ex.review)+'</p><p>Source data: <a href="./chart1_single_glass_current_TEST.json">exact pose/video provenance</a>. Full moving footage remains available in the private review ZIP.</p></details>'
 +'</div></div></article>';
}
function key(ex){return '5bx_review_'+ex.code;}
function restore(ex,node){try{const x=JSON.parse(localStorage.getItem(key(ex))||'null');if(x){node.querySelector('[data-decision]').value=x.d||'';node.querySelector('[data-note]').value=x.n||'';}}catch(_){}}
function save(ex,node){try{localStorage.setItem(key(ex),JSON.stringify({d:node.querySelector('[data-decision]').value,n:node.querySelector('[data-note]').value}));}catch(_){}}
function show(ex,node,index){index=(index+5)%5;node.dataset.step=String(index);const s=ex.slots[index],big=node.querySelector('[data-big]');big.src=s.src;big.alt=s.label;node.querySelector('.frame-name').textContent=(index+1)+'/5 · '+s.label;node.querySelectorAll('.pose').forEach((p,i)=>{p.style.outline=i===index?'2px solid #c47b4c':'none';});}
function stop(code){const id=timers.get(code);if(id)clearInterval(id);timers.delete(code);}
function initialize(data){if(!data?.exercises||data.exercises.length!==6)throw Error('Six exercise tracks required');model=data;root.innerHTML=data.exercises.map(card).join('');for(const ex of data.exercises){const node=root.querySelector('[data-code="'+ex.code+'"]');cards.set(ex.code,{ex,node});restore(ex,node);show(ex,node,0);}}
root.addEventListener('click',event=>{const b=event.target.closest('button');if(!b)return;const n=b.closest('.exercise');if(!n)return;const ex=cards.get(n.dataset.code).ex;const i=Number(n.dataset.step||'0'),a=b.dataset.action;if(a==='play'){stop(ex.code);show(ex,n,0);let k=0;timers.set(ex.code,setInterval(()=>{k=(k+1)%5;show(ex,n,k);},590));}else if(a==='pause')stop(ex.code);else if(a==='prev'){stop(ex.code);show(ex,n,i-1);}else if(a==='next'){stop(ex.code);show(ex,n,i+1);}});
for(const event of ['input','change'])root.addEventListener(event,ev=>{const n=ev.target.closest('.exercise');if(n){const e=cards.get(n.dataset.code).ex;save(e,n);}});
document.getElementById('show-all-stills').onclick=function(){const b=document.body.classList.toggle('expanded');this.textContent=b?'Compact poses':'Enlarge all poses';};
document.getElementById('copy').onclick=async function(){if(!model)return;const report='5BX Chart 1 visual review\n'+model.exercises.map(e=>{const n=cards.get(e.code).node;return e.code+': '+(n.querySelector('[data-decision]').value||'Not reviewed')+' / '+n.querySelector('[data-note]').value;}).join('\n');try{await navigator.clipboard.writeText(report);this.textContent='Copied — paste into ChatGPT';}catch(_){prompt('Copy your review',report);}};
fetch('./chart1_single_glass_current_TEST.json',{cache:'no-cache'}).then(r=>{if(!r.ok)throw Error('HTTP '+r.status);return r.json();}).then(initialize).catch(e=>{root.textContent='Unable to load selected stills: '+e.message;});
})();
