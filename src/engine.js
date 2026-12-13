(function(){
const {$,$$,el,msg,parse,fmt,store,save}=K;
const mods=$$('.module'), lessons=$$('.lesson'), start=$('start');

/* ---------- haladás és lapozás ---------- */
const modOf=l=>l.closest('.module');
mods.forEach(m=>{
  const ls=$$('.lesson',m), mi=mods.indexOf(m);
  ls.forEach((sec,i)=>{
    const end=el('div',{class:'end'});
    end.appendChild(i>0?el('a',{class:'btn',href:'#'+ls[i-1].id},'← Előző'):el('a',{class:'btn',href:'#start'},'⌂ Kezdőlap'));
    const b=el('button',{type:'button',class:'btn done','data-id':sec.id});end.appendChild(b);
    if(i<ls.length-1)end.appendChild(el('a',{class:'btn primary',href:'#'+ls[i+1].id},'Következő →'));
    else if(mi<mods.length-1)end.appendChild(el('a',{class:'btn primary',href:'#'+mods[mi+1].dataset.key},'Következő modul →'));
    else end.appendChild(el('a',{class:'btn primary',href:'#start'},'Kezdőlap →'));
    b.onclick=()=>{const k=store.done.indexOf(sec.id);if(k<0)store.done.push(sec.id);else store.done.splice(k,1);save();progress()};
    sec.appendChild(end);
  });
});
function progress(){
  mods.forEach(m=>{
    const key=m.dataset.key, ls=$$('.lesson',m), done=ls.filter(l=>store.done.includes(l.id));
    m.querySelector('.progText').textContent=done.length+' / '+ls.length;
    m.querySelector('.track i').style.width=100*done.length/ls.length+'%';
    $$('.side nav a',m).forEach(a=>{const o=a.querySelector('.ok');if(o)o.remove();if(store.done.includes(a.hash.slice(1)))a.appendChild(el('span',{class:'ok','aria-label':'kész'},'✓'))});
    const card=document.querySelector('.modcard[data-key="'+key+'"]');
    if(card){card.querySelector('.track i').style.width=100*done.length/ls.length+'%';
      const q=store.quiz[key];card.querySelector('small').textContent=done.length+' / '+ls.length+' fejezet kész'+(q?' · '+(key==='m9'?'témazáró: ':key==='m0'?'belépő: ':'tudáspróba: ')+q:'')}
  });
  $$('.done').forEach(b=>{const ok=store.done.includes(b.dataset.id);b.textContent=ok?'✓ Megtanultam':'Megjelölöm késznek';b.setAttribute('aria-pressed',ok)});
}
function show(scroll){
  const h=location.hash.slice(1);
  let lesson=h&&$(h);if(lesson&&!lesson.classList.contains('lesson'))lesson=null;
  let mod=lesson?modOf(lesson):$('mod-'+h);
  if(mod&&!lesson)lesson=(store.last[mod.dataset.key]&&$(store.last[mod.dataset.key]))||mod.querySelector('.lesson');
  start.classList.toggle('on',!mod);
  mods.forEach(m=>m.classList.toggle('on',m===mod));
  $$('.modmenu').forEach(d=>d.open=false);
  if(lesson&&mod)requestAnimationFrame(()=>$$('.tablewrap',lesson).forEach(w=>{if(w.scrollWidth>w.clientWidth+2&&!(w.nextElementSibling&&w.nextElementSibling.classList.contains('swipe')))w.insertAdjacentElement('afterend',el('div',{class:'swipe'},'← a táblázat oldalra húzható →'))}));
  if(mod){
    lessons.forEach(l=>l.classList.toggle('on',l===lesson));
    store.last[mod.dataset.key]=lesson.id;store.lastAll=lesson.id;save();
    $$('.side nav a',mod).forEach(a=>{if(a.hash==='#'+lesson.id){a.setAttribute('aria-current','page');const n=a.parentNode;if(n.scrollWidth>n.clientWidth)n.scrollLeft+=a.getBoundingClientRect().left-n.getBoundingClientRect().left-40}else a.removeAttribute('aria-current')});
    if(scroll){const top=mod.querySelector('.layout').getBoundingClientRect().top+window.scrollY-6;window.scrollTo({top,behavior:'instant'})}
    else if(h.includes('-'))window.scrollTo({top:0,behavior:'instant'});
  }else{
    const c=$('continue');
    if(store.lastAll&&$(store.lastAll)){const l=$(store.lastAll),m=modOf(l);c.hidden=false;c.href='#'+l.id;c.textContent='Folytasd itt: '+m.dataset.title+' – '+l.querySelector('h2').textContent+' →'}
    if(scroll)window.scrollTo({top:0,behavior:'instant'});
  }
}
window.addEventListener('hashchange',()=>show(true));
$$('.modmenu a').forEach(a=>a.addEventListener('click',()=>a.closest('details').open=false));

/* ---------- tippek ---------- */
$$('.guess').forEach(i=>{i.value=store.guess[i.dataset.key]||'';i.addEventListener('input',()=>{store.guess[i.dataset.key]=i.value.trim();save();guesses()})});
function guesses(){$$('.guesscheck').forEach(p=>{const t=store.guess[p.dataset.key];p.textContent=t?'Az elején ezt tippelted: '+t+'. '+(parse(t)===+p.dataset.answer?'Eltaláltad!':'Nézd meg, mennyi a valóság.'):''})}
guesses();

/* ---------- apró feladatok ---------- */
$$('.ask').forEach(box=>{const f=box.querySelector('form'),m=box.querySelector('.msg'),why=box.querySelector('template').innerHTML;let tries=0;
  f.onsubmit=e=>{e.preventDefault();const v=parse(f.querySelector('input').value);if(v===null){msg(m,'Írj be egy egész számot!','bad');return}
    if(v===+box.dataset.answer)msg(m,'✓ Helyes! '+why,'good');else{tries++;msg(m,tries<2?'Még nem jó. Gondold végig még egyszer!':'A helyes válasz '+box.dataset.answer+'. '+why,'bad')}}});
$$('.choose').forEach(box=>{const m=box.querySelector('.msg');$$('button',box).forEach(b=>b.onclick=()=>{$$('button',box).forEach(x=>x.classList.remove('right','wrong'));const ok=b.dataset.ok==='1';b.classList.add(ok?'right':'wrong');msg(m,(ok?'✓ ':'✗ ')+b.dataset.fb,ok?'good':'bad')})});
$$('.reveal').forEach(box=>{const li=$$('li',box),b=box.querySelector('.next');let n=1;const draw=()=>{li.forEach((x,i)=>x.classList.toggle('on',i<n));b.textContent=n>=li.length?'Elölről':'Következő lépés'};b.onclick=()=>{n=n>=li.length?1:n+1;draw()};draw()});

/* ---------- gyűjtőlabor ---------- */
const COL=['#f4b184','#a9d0bd','#c9bbe4','#f2d58a','#b9cfe6','#e8a0a8','#c6d99a','#d9c0a8'];
$$('.coll').forEach(box=>{
  const items=JSON.parse(box.dataset.items),len=+box.dataset.len,rep=box.dataset.rep==='1',order=box.dataset.order==='1',key=box.dataset.key;
  const labels=[...new Set(items)],color=l=>COL[labels.indexOf(l)%COL.length];
  const keyOf=ix=>{const w=ix.map(i=>items[i]);if(!order)w.sort((a,b)=>labels.indexOf(a)-labels.indexOf(b));return w.join('|')};
  const all=[],seen=new Set();
  (function go(p){if(p.length===len){const k=keyOf(p);if(!seen.has(k)){seen.add(k);all.push(k)}return}items.forEach((_,i)=>{if(rep||!p.includes(i))go([...p,i])})})([]);
  all.sort((a,b)=>{const x=a.split('|'),y=b.split('|');for(let i=0;i<len;i++){const d=labels.indexOf(x[i])-labels.indexOf(y[i]);if(d)return d}return 0});
  let found=(store.coll[key]||[]).filter(k=>seen.has(k)),cur=[];
  box.innerHTML='<div class="picks"></div><div class="cur"></div><div class="row"><button type="button" class="btn back">← Visszavonás</button><button type="button" class="btn warm showall">Mutasd mindet</button><button type="button" class="btn wipe">Elölről</button></div><p class="msg" aria-live="polite"></p><p><b class="cnt"></b></p><div class="outs"></div><div class="full" hidden></div>';
  const q=s=>box.querySelector(s),m=q('.msg');
  const tok=l=>'<span class="tok" style="background:'+color(l)+'">'+l+'</span>';
  const chip=(k,cls)=>'<span class="'+(cls||'')+'">'+k.split('|').map(tok).join('')+'</span>';
  items.forEach((l,i)=>{const b=el('button',{type:'button',style:'background:'+color(l)},l);q('.picks').appendChild(b);b.onclick=()=>pick(i)});
  function draw(newk){
    q('.cur').innerHTML=Array.from({length:len},(_,i)=>i<cur.length?'<span class="f" style="background:'+color(items[cur[i]])+'">'+items[cur[i]]+'</span>':'<span>'+(i+1)+'.</span>').join('');
    $$('.picks button',box).forEach((b,i)=>b.disabled=!rep&&cur.includes(i));
    q('.cnt').textContent='Megtaláltad: '+found.length+' / '+all.length;
    q('.outs').innerHTML=found.map(k=>chip(k,k===newk?'new':'')).join('');
  }
  function pick(i){
    if(cur.length>=len)cur=[];
    cur.push(i);
    if(cur.length===len){const k=keyOf(cur);
      if(found.includes(k)){draw(k);msg(m,order?'Ez már megvolt.':'Ez már megvolt: itt a sorrend nem számít, csak az, hogy kik vannak benne.','bad')}
      else{found.push(k);store.coll[key]=found;save();draw(k);msg(m,found.length===all.length?'Megvan mind a '+all.length+'!':'Új eset!','good')}
    }else{draw();msg(m,'')}
  }
  q('.back').onclick=()=>{cur.pop();draw();msg(m,'')};
  q('.wipe').onclick=()=>{found=[];cur=[];store.coll[key]=[];save();draw();msg(m,'')};
  q('.showall').onclick=()=>{const f=q('.full');f.hidden=!f.hidden;q('.showall').textContent=f.hidden?'Mutasd mindet':'Elrejtés';
    const g={};all.forEach(k=>{const a=k.split('|')[0];(g[a]=g[a]||[]).push(k)});
    f.innerHTML=Object.entries(g).map(([a,ks])=>'<div class="outgroup">Ami így kezdődik: '+tok(a)+' – '+ks.length+' db</div><div class="outs">'+ks.map(k=>chip(k)).join('')+'</div>').join('')+'<p class="eq">Összesen: '+all.length+'</p>'};
  draw();
});

/* ---------- hibakereső ---------- */
$$('.bug').forEach(box=>{const bad=+box.dataset.bad,m=box.querySelector('.msg'),note=box.querySelector('.note');
  $$('button',box).forEach(b=>b.onclick=()=>{const k=+b.dataset.k;if(k===bad){b.classList.add('hit');$$('button',box).forEach(x=>x.disabled=true);msg(m,'Megtaláltad a hibát.','good');note.hidden=false}else{b.classList.add('miss');b.disabled=true;msg(m,k<bad?'Ez a sor még rendben van. Olvass tovább!':'Itt már a korábbi hiba következménye látszik. Keresd feljebb!','bad')}})});

/* ---------- feladatgyűjtemény ---------- */
lessons.forEach(sec=>{
  const cards=$$('.prac',sec);if(!cards.length)return;
  const filters=sec.querySelector('.filters'),scoreP=sec.querySelector('.pracScore'),levels=JSON.parse(filters.dataset.levels);
  const score=()=>scoreP.textContent='Megoldott feladatok: '+cards.filter(c=>store.solved.includes(c.dataset.id)).length+' / '+cards.length;
  cards.forEach(c=>{
    const id=c.dataset.id,ans=+c.dataset.answer,wrong=JSON.parse(c.dataset.wrong),form=c.querySelector('form'),input=form.querySelector('input'),m=c.querySelector('.msg'),hb=c.querySelector('.hintbtn'),list=c.querySelector('.hints'),items=c.querySelector('template').content.children;
    if(store.solved.includes(id))c.classList.add('solved');
    form.onsubmit=e=>{e.preventDefault();const v=parse(input.value);if(v===null){msg(m,'Írj be egy egész számot!','bad');return}if(v===ans){msg(m,'✓ Helyes! Vesd össze a gondolatmenetedet a részletes megoldással.','good');c.classList.add('solved');if(!store.solved.includes(id)){store.solved.push(id);save()}score()}else msg(m,wrong[v]||'Még nem jó. Kérj egy segítséget, vagy nézd meg kisebb számokkal.','bad')};
    hb.onclick=()=>{const n=list.children.length;if(n<items.length)list.appendChild(items[n].cloneNode(true));const k=list.children.length;hb.textContent=k===items.length?'Mindhárom segítség látható':'Segítséget kérek ('+k+'/3)';hb.disabled=k===items.length};
  });
  const names=['Mind',...levels,'Még nem oldottam meg'];
  names.forEach((n,i)=>{const b=el('button',{type:'button',class:'btn','aria-pressed':i===0},n);filters.appendChild(b);b.onclick=()=>{$$('button',filters).forEach(x=>x.setAttribute('aria-pressed',x===b));cards.forEach(c=>c.hidden=!(i===0||(i===names.length-1?!store.solved.includes(c.dataset.id):+c.dataset.level===i-1)))}});
  score();
});

/* ---------- tudáspróba ---------- */
$$('form.quiz').forEach(form=>{
  const sets=$$('fieldset',form),skills=JSON.parse(form.dataset.skills),where=JSON.parse(form.dataset.where),out=form.nextElementSibling,mod=form.dataset.mod;
  form.querySelector('.quizReset').onclick=()=>{form.reset();sets.forEach(f=>f.querySelector('.fb').hidden=true);out.innerHTML='';sets[0].scrollIntoView({block:'center'})};
  form.addEventListener('input',e=>{const f=e.target.closest('fieldset');f.querySelector('.fb').hidden=true;out.innerHTML=''});
  form.onsubmit=e=>{e.preventDefault();let pts=0;const got=skills.map(()=>[0,0]);
    sets.forEach(f=>{const ans=+f.dataset.answer,fb=f.querySelector('.fb'),tpl=f.querySelector('template');let ok=false,text='';
      if(tpl){const v=parse(f.querySelector('input').value);ok=v===ans;text=(ok?'✓ Helyes. ':(v===null?'Nem válaszoltál. ':'✗ Nem jó. ')+'A helyes válasz: '+ans+'. ')+tpl.innerHTML}
      else{const r=f.querySelector('input:checked');ok=!!r&&+r.value===ans;const good=f.querySelector('input[value="'+ans+'"]');text=ok?'✓ Helyes. '+r.dataset.fb:(r?'✗ '+r.dataset.fb:'Nem válaszoltál.')+' <br>A helyes válasz: <b>'+good.nextElementSibling.innerHTML+'</b> – '+good.dataset.fb}
      fb.innerHTML=text;fb.hidden=false;fb.classList.toggle('bad',!ok);const s=+f.dataset.skill;got[s][1]++;if(ok){got[s][0]++;pts++}});
    const weak=got.map((g,i)=>g[0]<g[1]?i:-1).filter(i=>i>=0),n=sets.length,p=pts/n;
    store.quiz[mod]=pts+'/'+n;save();progress();
    out.innerHTML='<div class="note"><p class="big">'+pts+' / '+n+' pont</p><p>'+(pts===n?form.dataset.praise:p>=.75?'Jó alapok. Nézd át a hibás kérdések magyarázatát.':p>=.5?'Jó úton jársz. Ismételd át az alábbi részeket.':'Kezdd újra a kísérletektől, és haladj lassabban.')+'</p><div class="bars">'+got.map((g,i)=>g[1]?'<div><span>'+skills[i]+'</span><i><b style="width:'+100*g[0]/g[1]+'%"></b></i><span>'+g[0]+'/'+g[1]+'</span></div>':'').join('')+'</div>'+(weak.length?'<p>Ismétléshez: '+weak.map(i=>'<a href="#'+where[i]+'">'+skills[i]+'</a>').join(' · ')+'</p>':'')+'</div>';
    out.scrollIntoView({block:'nearest'})};
});

/* ---------- véletlen feladat ---------- */
$$('.randomTask').forEach(b=>b.onclick=()=>{
  const open=$$('.prac').filter(c=>!store.solved.includes(c.dataset.id)&&(!b.dataset.from||b.dataset.from.split(',').includes(c.dataset.id.split(':')[0])));
  if(!open.length){b.textContent='Minden feladatot megoldottál!';return}
  const c=open[Math.floor(Math.random()*open.length)];location.hash=c.closest('.lesson').id;
  setTimeout(()=>{$$('button',c.closest('.lesson').querySelector('.filters'))[0].click();c.scrollIntoView({block:'start'});window.scrollBy(0,-110)},60);
});
K.progress=progress;progress();show(false);
})();
