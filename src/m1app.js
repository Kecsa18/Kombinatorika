'use strict';
(function(){
document.documentElement.classList.add('js');
const $=id=>document.getElementById(id), $$=(s,r=document)=>Array.from(r.querySelectorAll(s));
const el=(tag,attrs={},html='')=>{const e=document.createElement(tag);for(const k in attrs)e.setAttribute(k,attrs[k]);e.innerHTML=html;return e};
const msg=(node,text,kind='')=>{node.className='msg '+kind;node.innerHTML=text};
const KEY='matek.komb.m1.v1';
let store={done:[],solved:[],guess:{},coins:[],disc:[]};
try{const s=JSON.parse(localStorage.getItem(KEY));if(s&&typeof s==='object')store=Object.assign(store,s)}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(store))}catch(e){}};

/* lapozás */
const lessons=$$('.lesson'), ids=lessons.map(l=>l.id), links=$$('.side nav a');
lessons.forEach((sec,i)=>{
  const end=el('div',{class:'end'});
  if(i>0)end.appendChild(el('a',{class:'btn',href:'#'+ids[i-1]},'← Előző'));
  const b=el('button',{type:'button',class:'btn done','data-id':sec.id});end.appendChild(b);
  if(i<ids.length-1)end.appendChild(el('a',{class:'btn primary',href:'#'+ids[i+1]},'Következő →'));
  b.onclick=()=>{const k=store.done.indexOf(sec.id);if(k<0)store.done.push(sec.id);else store.done.splice(k,1);save();progress()};
  sec.appendChild(end);
});
function progress(){
  const done=store.done.filter(x=>ids.includes(x));
  $('progText').textContent=done.length+' / '+ids.length;$('progFill').style.width=100*done.length/ids.length+'%';
  links.forEach(a=>{let m=a.querySelector('.ok');if(m)m.remove();if(done.includes(a.hash.slice(1)))a.appendChild(el('span',{class:'ok','aria-label':'kész'},'✓'))});
  $$('.done').forEach(b=>{const ok=done.includes(b.dataset.id);b.textContent=ok?'✓ Megtanultam':'Megjelölöm késznek';b.setAttribute('aria-pressed',ok)});
}
function show(scroll){
  let id=location.hash.slice(1);if(!ids.includes(id))id=ids[0];
  lessons.forEach(l=>l.classList.toggle('on',l.id===id));
  links.forEach(a=>{if(a.hash==='#'+id){a.setAttribute('aria-current','page');const n=a.parentNode;if(n.scrollWidth>n.clientWidth)n.scrollLeft=a.offsetLeft-n.offsetLeft-20}else a.removeAttribute('aria-current')});
  if(scroll){const top=document.querySelector('.layout').getBoundingClientRect().top+window.scrollY-8;window.scrollTo({top,behavior:'instant'})}
}
window.addEventListener('hashchange',()=>show(true));show(false);progress();

/* tippek */
$$('.guess').forEach(i=>{i.value=store.guess[i.id]||'';i.oninput=()=>{store.guess[i.id]=i.value.trim();save();guesses()}});
function guesses(){
  [['g1','guess1',6,'a 7-es összegű dobások számára'],['g2','guess2',15,'hat ember koccintásaira']].forEach(([g,out,v,what])=>{
    const t=store.guess[g];$(out).textContent=t?'Az elején '+what+' ezt tippelted: '+t+'. '+(Number(t)===v?'Eltaláltad!':'Nézd meg a kísérletben, mennyi a valóság.'):'';
  });
}
guesses();

/* érmelabor */
let tray=[], sorted=false;
const coinKey=c=>[50,20,10].map(v=>c.filter(x=>x===v).length).join('-');
const allCoins=[];for(let a=2;a>=0;a--)for(let b=Math.floor((100-50*a)/20);b>=0;b--)allCoins.push([a,b,(100-50*a-20*b)/10].join('-'));
const coinHTML=(v,small)=>'<span class="coin c'+v+'"'+(small?' style="width:26px;height:26px;font-size:11px;border-width:1px"':'')+'>'+v+'</span>';
function keyCoins(k){const n=k.split('-').map(Number);return [50,20,10].map((v,i)=>coinHTML(v,true).repeat(n[i])).join('')}
function drawTray(){const s=tray.reduce((a,b)=>a+b,0);$('tray').innerHTML=tray.map(v=>coinHTML(v)).join('')+'<span class="sum">'+s+' Ft</span>';$$('#coinBtns button').forEach(b=>b.disabled=s+Number(b.dataset.v)>100);$('coinSave').disabled=s!==100}
function drawCoins(){
  $('coinCount').textContent=store.coins.length;
  $('coinList').innerHTML=store.coins.map(k=>'<span class="chip">'+keyCoins(k)+'</span>').join('');
  const t=$('coinTable');t.hidden=!sorted;
  if(sorted){t.innerHTML='<h4 style="margin-top:14px">A rendszer: először az 50-esek, azon belül a 20-asok száma csökken</h4><div class="tablewrap"><table><tr><th>50-es</th><th>20-as</th><th>10-es</th><th>Megtaláltad?</th></tr>'+allCoins.map(k=>'<tr>'+k.split('-').map(n=>'<td>'+n+'</td>').join('')+'<td>'+(store.coins.includes(k)?'✓':'még nem')+'</td></tr>').join('')+'</table></div><p>50-es nélkül 6, egy 50-essel 3, két 50-essel 1 eset: <b>6 + 3 + 1 = 10</b>.</p>'+(store.guess.g0?'<p>A tipped '+Number(store.guess.g0)+' volt.</p>':'')}
}
$$('#coinBtns button').forEach(b=>b.onclick=()=>{tray.push(Number(b.dataset.v));drawTray();const s=tray.reduce((a,c)=>a+c,0);msg($('coinMsg'),s===100?'Pontosan 100 Ft. Mentsd el!':'')});
$('coinClear').onclick=()=>{tray=[];drawTray();msg($('coinMsg'),'')};
$('coinSave').onclick=()=>{const k=coinKey(tray);if(store.coins.includes(k))msg($('coinMsg'),'Ez már megvan. Ugyanazok az érmék más sorrendben nem adnak új esetet.','bad');else{store.coins.push(k);save();msg($('coinMsg'),store.coins.length===10?'Mind a 10 megvan!':'Új eset!','good')}tray=[];drawTray();drawCoins()};
$('coinSystem').onclick=()=>{sorted=!sorted;$('coinSystem').textContent=sorted?'Rendszer elrejtése':'Mutasd a rendszert';drawCoins()};
drawTray();drawCoins();

/* kakukktojás */
const pairList=['AB','CD','AE','BD','AC','DE','BC','CA','AD','CE'];let picked=[];
$('pairs').innerHTML=pairList.map(p=>'<button type="button" class="btn">'+p+'</button>').join('');
$$('#pairs button').forEach(b=>b.onclick=()=>{
  if(picked.includes(b))return;picked.push(b);b.setAttribute('aria-pressed','true');
  if(picked.length<2){msg($('pairMsg'),'És melyik a párja?');return}
  const [x,y]=picked.map(n=>n.textContent.split('').sort().join(''));
  if(x===y){picked.forEach(n=>{n.removeAttribute('aria-pressed');n.classList.add('dup')});$$('#pairs button').forEach(n=>n.disabled=true);msg($('pairMsg'),'Megvan: AC és CA ugyanaz a pár. A hiányzó pár a BE.','good');$('pairFix').hidden=false}
  else{msg($('pairMsg'),'Ez két különböző pár. Olyat keress, amelyben ugyanaz a két betű szerepel.','bad');picked.forEach(n=>n.removeAttribute('aria-pressed'));picked=[]}
});

/* kockalabor */
const pips={1:[[2,2]],2:[[1,1],[3,3]],3:[[1,1],[2,2],[3,3]],4:[[1,1],[3,1],[1,3],[3,3]],5:[[1,1],[3,1],[2,2],[1,3],[3,3]],6:[[1,1],[3,1],[1,2],[3,2],[1,3],[3,3]]};
const die=(n,c)=>'<svg viewBox="0 0 40 40" aria-label="'+n+'"><rect x="1" y="1" width="38" height="38" rx="8" fill="'+c+'"/>'+pips[n].map(p=>'<circle cx="'+p[0]*10+'" cy="'+p[1]*10+'" r="3.6" fill="#fff"/>').join('')+'</svg>';
const conds=[['összeg 7',(a,b)=>a+b===7,'Egy átló: mindegyik piros számhoz pontosan egy kék illik.'],
 ['van benne 6-os',(a,b)=>a===6||b===6,'6 + 6 − 1 = 11. A (6;6) a sorban és az oszlopban is benne van.'],
 ['pontosan egy 6-os',(a,b)=>(a===6)!==(b===6),'5 + 5 = 10. A (6;6) most nem számít.'],
 ['két egyforma',(a,b)=>a===b,'A főátló 6 mezője.'],
 ['piros > kék',(a,b)=>a>b,'A 36-ból 6 egyenlő, a maradék 30 fele-fele: 15.'],
 ['szorzat páros',(a,b)=>a*b%2===0,'Könnyebb a rosszat számolni: mindkettő páratlan 3 · 3 = 9 eset, 36 − 9 = 27.'],
 ['különbség ≥ 4',(a,b)=>Math.abs(a-b)>=4,'Két kis háromszög a rács két sarkában: 3 + 3 = 6.']];
let dh='<div class="h"></div>';for(let j=1;j<=6;j++)dh+='<div class="h">'+die(j,'#3f6f9f')+'</div>';
for(let i=1;i<=6;i++){dh+='<div class="h">'+die(i,'#c8553d')+'</div>';for(let j=1;j<=6;j++)dh+='<div data-a="'+i+'" data-b="'+j+'">'+i+';'+j+'</div>'}
$('dice').innerHTML=dh;
conds.forEach(([name,f,why])=>{const b=el('button',{type:'button',class:'btn','aria-pressed':'false'},name);$('diceBtns').appendChild(b);b.onclick=()=>{let n=0;$$('#dice [data-a]').forEach(c=>{const on=f(+c.dataset.a,+c.dataset.b);c.classList.toggle('lit',on);if(on)n++});$$('#diceBtns button').forEach(x=>x.setAttribute('aria-pressed',x===b));msg($('diceMsg'),'<b>'+n+'</b> eset a 36-ból. '+why)}});

/* koccintó rács */
function handshake(){
  const n=+$('hsN').value;$('hsOut').textContent=n;const L='ABCDEFGHIJ';
  let h='<table style="margin:12px auto;text-align:center"><tr><th></th>'+[...L.slice(0,n)].map(c=>'<th>'+c+'</th>').join('')+'</tr>';
  for(let i=0;i<n;i++){h+='<tr><th>'+L[i]+'</th>';for(let j=0;j<n;j++)h+='<td style="padding:4px 6px;text-align:center;background:'+(i===j?'#c9cec2':j>i?'#2f6d54;color:#fff':'#f6ead9;color:#a58a70')+'">'+(i===j?'–':L[i]+L[j])+'</td>';h+='</tr>'}
  $('hsGrid').innerHTML=h+'</table>';
  $('hsEq').innerHTML=n+' · '+(n-1)+' / 2 = '+n*(n-1)/2;
}
$('hsN').oninput=handshake;handshake();

/* átlók */
let from=0;
function polygon(){
  const n=+$('pgN').value;$('pgOut').textContent=n;if(from>=n)from=0;
  const p=[...Array(n)].map((_,i)=>[150+120*Math.sin(2*Math.PI*i/n),150-120*Math.cos(2*Math.PI*i/n)]);
  let s='';const line=(i,j,c,w)=>'<line x1="'+p[i][0]+'" y1="'+p[i][1]+'" x2="'+p[j][0]+'" y2="'+p[j][1]+'" stroke="'+c+'" stroke-width="'+w+'"/>';
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){const side=j-i===1||(i===0&&j===n-1),mine=i===from||j===from;if(side)s+=line(i,j,'#203b34',2.5);else s+=line(i,j,mine?'#c8553d':'#b9c8b5',mine?2.8:1)}
  p.forEach((q,i)=>{s+='<g tabindex="0" role="button" aria-label="'+(i+1)+'. csúcs" data-v="'+i+'" style="cursor:pointer"><circle cx="'+q[0]+'" cy="'+q[1]+'" r="12" fill="'+(i===from?'#f4b184':'#fffef9')+'" stroke="#203b34" stroke-width="2"/><text x="'+q[0]+'" y="'+(q[1]+4)+'" text-anchor="middle" font-size="11" font-weight="700">'+(i+1)+'</text></g>'});
  $('poly').innerHTML=s;
  $('pgEq').innerHTML='Egy csúcsból '+n+' − 3 = '+(n-3)+' átló. Összesen '+n+' · '+(n-3)+' / 2 = '+n*(n-3)/2;
}
function pickV(e){const g=e.target.closest('[data-v]');if(!g)return;if(e.type==='keydown'&&e.key!=='Enter'&&e.key!==' ')return;e.preventDefault();from=+g.dataset.v;polygon();const f=$('poly').querySelector('[data-v="'+from+'"]');if(e.type==='keydown')f.focus()}
$('poly').addEventListener('click',pickV);$('poly').addEventListener('keydown',pickV);$('pgN').oninput=polygon;polygon();

/* fadiagram */
const node=(l,c=[])=>({l,c});
function build(prefix,depth,max,choices){return depth===max?[]:choices(prefix,depth).map(x=>node(prefix+x,build(prefix+x,depth+1,max,choices)))}
function game(a,b,s){if(a===2||b===2)return[];return[node(s+'A',game(a+1,b,s+'A')),node(s+'B',game(a,b+1,s+'B'))]}
function odd(fromUnits){
  const D=['1','2','3','4'];
  if(fromUnits)return ['1','3'].map(u=>node(u,D.filter(t=>t!==u).map(t=>node(t+u,D.filter(h=>h!==u&&h!==t).map(h=>node(h+t+u))))));
  return D.map(h=>node(h,D.filter(t=>t!==h).map(t=>node(h+t,['1','3'].filter(u=>u!==h&&u!==t).map(u=>node(h+t+u))))));
}
const trees=[
 ['Sorrendek','Az 1, 2, 3 jegyekből háromjegyű számok, ismétlés nélkül.',build('',0,3,p=>['1','2','3'].filter(x=>!p.includes(x))),'3 · 2 · 1 = 6 levél.'],
 ['Ismétléssel','Az A, B, C betűkből kétbetűs jelsorok, ismétlés megengedett.',build('',0,2,()=>['A','B','C']),'3 · 3 = 9 levél.'],
 ['Pénzfeldobás','Háromszor dobunk egy érmét (F: fej, I: írás).',build('',0,3,()=>['F','I']),'2 · 2 · 2 = 8 levél.'],
 ['Két nyert játék','A és B addig játszik, amíg valaki kétszer nem nyer.',game(0,0,''),'A fa szabálytalan. A leveleket összeszámoljuk: 6.'],
 ['Páratlan, balról','Páratlan háromjegyű számok az 1, 2, 3, 4 jegyekből, a százasoktól indulva.',odd(false),'A második szint után van, ahol 2, van, ahol 1 folytatás, a 13 és a 31 pedig zsákutca (✗): nem maradt páratlan jegy. Szorozni nem lehet, a 12 levelet meg kell számolni.'],
 ['Páratlan, jobbról','Ugyanaz a feladat, az egyesektől indulva.',odd(true),'2 · 3 · 2 = 12. Ugyanaz a 12 szám, most szabályos fában.']];
let ti=0,lvl=0,sel='';
const depthOf=ns=>ns.length?1+Math.max(...ns.map(n=>depthOf(n.c))):0;
function drawTree(){
  const roots=trees[ti][2],D=depthOf(roots);let y=0;const pos=new Map();
  (function lay(ns,d){ns.forEach(n=>{if(d<lvl&&n.c.length){lay(n.c,d+1);n.y=(n.c[0].y+n.c[n.c.length-1].y)/2}else{n.y=22+y*29;y++}n.d=d})})(roots,1);
  const ry=lvl?(roots[0].y+roots[roots.length-1].y)/2:100;
  const W=480,H=Math.max(200,y*29+18),step=(W-80)/D,X=d=>28+d*step;
  let edges='',nodes='';
  const box=(x,yy,t,on,leaf,full)=>{const w=Math.max(30,12+8.6*t.length);return '<g class="node'+(on?' on':'')+(leaf?' leaf':'')+'"'+(leaf?' tabindex="0" role="button" data-p="'+full+'" aria-label="Útvonal: '+full+'"':'')+'><rect x="'+(x-w/2)+'" y="'+(yy-11)+'" width="'+w+'" height="22" rx="7"/><text x="'+x+'" y="'+(yy+1)+'">'+t+'</text></g>'};
  (function walk(ns,px,py,d){ns.forEach(n=>{if(d>lvl)return;const x=X(d),on=sel&&sel.startsWith(n.l)&&n.l.length>0&&isAncestor(n.l);
    edges+='<path pathLength="600" class="'+(on?'on':'')+'" style="stroke-dasharray:none" d="M'+px+' '+py+' C'+(px+step/2)+' '+py+' '+(x-step/2)+' '+n.y+' '+x+' '+n.y+'"/>';
    const dead=ti===4&&!n.c.length&&n.l.length<3;nodes+=box(x,n.y,dead&&lvl>=D?n.l+' ✗':n.l,on,!n.c.length&&!dead,n.l);walk(n.c,x,n.y,d+1)})})(roots,X(0),ry,1);
  const svg=$('tree');svg.setAttribute('viewBox','0 0 '+W+' '+H);svg.style.width=W+'px';svg.style.minWidth='340px';svg.style.maxWidth='100%';
  svg.innerHTML=edges+nodes+box(X(0),ry,'•',false,false,'');
  $('treeNext').disabled=lvl>=D;$('treeAll').disabled=lvl>=D;
  msg($('treeMsg'),lvl>=D?trees[ti][3]+' Kattints egy levélre az útvonal kiemeléséhez.':lvl===0?'Tippeld meg a levelek számát, aztán növeszd a fát!':lvl+'. szint kész. Hány ág indul a következő szinten egy-egy pontból?');
}
// a kiemelés a sorozat előtagjai alapján történik; a jobbról épülő fánál a végződés az előtag
function isAncestor(l){return ti===5?sel.endsWith(l):sel.startsWith(l)}
function leafClick(e){const g=e.target.closest('[data-p]');if(!g)return;if(e.type==='keydown'&&e.key!=='Enter'&&e.key!==' ')return;e.preventDefault();sel=g.dataset.p;drawTree();if(e.type==='keydown')$('tree').querySelector('[data-p="'+sel+'"]').focus()}
$('tree').addEventListener('click',leafClick);$('tree').addEventListener('keydown',leafClick);
trees.forEach((t,i)=>{const b=el('button',{type:'button',class:'btn'},t[0]);$('treeBtns').appendChild(b);b.onclick=()=>{ti=i;lvl=0;sel='';$$('#treeBtns button').forEach((x,k)=>x.setAttribute('aria-pressed',k===i));$('treeTask').textContent=t[1];drawTree()}});
$('treeNext').onclick=()=>{lvl++;drawTree()};$('treeAll').onclick=()=>{lvl=depthOf(trees[ti][2]);drawTree()};$('treeReset').onclick=()=>{lvl=0;sel='';drawTree()};
$('treeBtns').firstElementChild.click();

/* öltöztető */
const shirts=[['piros','#c8553d'],['kék','#3f6f9f'],['sárga','#e8b84b']],pants=[['farmer','#46628c'],['zöld','#4f7f52'],['barna','#8a6248']],shoes=[['fehér','#e9e6da'],['fekete','#33383a']];
const cur=[0,0,0];let ban=false;
const man=(s,p,h)=>'<circle cx="40" cy="20" r="13" fill="#e8b48c"/><path d="M27 17Q29 3 42 5Q55 6 53 19Q46 10 27 17" fill="#4f4038"/><path d="M22 36Q40 30 58 36L68 58L58 62L55 52V72H25V52L22 62L12 58Z" fill="'+shirts[s][1]+'"/><path d="M26 72H54L57 108H45L40 82L35 108H23Z" fill="'+pants[p][1]+'"/><path d="M20 108H35V116H18ZM45 108H60L62 116H45Z" fill="'+shoes[h][1]+'" stroke="#33383a" stroke-width="1"/>';
function outfits(){
  $('man').innerHTML=man(...cur);const banned=ban&&cur[0]===0&&cur[1]===1;
  let g='';for(let s=0;s<3;s++)for(let p=0;p<3;p++)for(let h=0;h<2;h++)g+='<div class="'+(ban&&s===0&&p===1?'x':'')+'" title="'+shirts[s][0]+' póló, '+pants[p][0]+' nadrág, '+shoes[h][0]+' cipő"><svg viewBox="0 0 80 120">'+man(s,p,h)+'</svg></div>';
  $('gallery').innerHTML=g;
  $('outEq').innerHTML=ban?'3 · 3 · 2 − 2 = 16':'3 póló · 3 nadrág · 2 cipő = 18';
  msg($('banMsg'),banned?'A most kiválasztott öltözék éppen tiltott!':ban?'A tiltott pár (piros póló, zöld nadrág) 2 cipővel fordul elő, ezért 2 öltözéket vonunk le.':'',banned?'bad':'');
}
[['swShirt',shirts,0,'póló'],['swPants',pants,1,'nadrág'],['swShoe',shoes,2,'cipő']].forEach(([id,list,k,noun])=>list.forEach(([name,col],i)=>{const b=el('button',{type:'button',class:'sw',style:'background:'+col,'aria-label':name+' '+noun,title:name+' '+noun,'aria-pressed':i===0});$(id).appendChild(b);b.onclick=()=>{cur[k]=i;$$('#'+id+' .sw').forEach((x,n)=>x.setAttribute('aria-pressed',n===i));outfits()}}));
$('ban').onclick=()=>{ban=!ban;$('ban').setAttribute('aria-pressed',ban);outfits()};outfits();

/* számrács */
const sets=[['2-vel osztható',v=>v%2===0,'24'],['3-mal osztható',v=>v%3===0,'16'],['2-vel ÉS 3-mal',v=>v%6===0,'8'],['2-vel VAGY 3-mal',v=>v%2===0||v%3===0,'24 + 16 − 8 = 32'],['2-vel igen, 3-mal nem',v=>v%2===0&&v%3!==0,'24 − 8 = 16'],['egyikkel sem',v=>v%2!==0&&v%3!==0,'49 − 32 = 17']];
$('grid49').innerHTML=[...Array(49)].map((_,i)=>{const v=i+1;return '<span class="'+(v%6===0?'ab':v%2===0?'a':v%3===0?'b':'')+'">'+v+'</span>'}).join('');
sets.forEach(([name,f,eq],i)=>{const b=el('button',{type:'button',class:'btn','aria-pressed':'false'},name);$('setBtns').appendChild(b);b.onclick=()=>{let n=0;$$('#grid49 span').forEach((c,k)=>{const on=f(k+1);c.classList.toggle('off',!on);c.classList.toggle('sel',on);if(on)n++});$$('#setBtns button').forEach(x=>x.setAttribute('aria-pressed',x===b));$('setEq').innerHTML=eq;msg($('setMsg'),n+' szám felel meg.'+(i===4?' Ha véletlenszerűen választunk egyet, a valószínűség 16/49. (Ez a feladattípus szerepelt 2026 májusában.)':''))}});
$('setEq').textContent='Válassz egy halmazt!';

/* színező */
const C=[['P','#e5816b'],['S','#f2d06b'],['Z','#8cc095']];let paint=['0','0','0','0'].map(Number);
const sector=i=>{const a=[[100,100,100,8,192,100],[100,100,192,100,100,192],[100,100,100,192,8,100],[100,100,8,100,100,8]][i];return 'M'+a[0]+' '+a[1]+'L'+a[2]+' '+a[3]+'A92 92 0 0 1 '+a[4]+' '+a[5]+'Z'};
const lp=[[138,66],[138,138],[62,138],[62,66]];
function drawDisc(clash=[]){
  $('disc').innerHTML=paint.map((c,i)=>'<path tabindex="0" role="button" aria-label="'+(i+1)+'. cikk: '+['piros','sárga','zöld'][c]+'" data-i="'+i+'" class="'+(clash.includes(i)?'clash':'')+'" fill="'+C[c][1]+'" d="'+sector(i)+'"/>').join('')+paint.map((c,i)=>'<text x="'+lp[i][0]+'" y="'+(lp[i][1]+7)+'" text-anchor="middle">'+(i+1)+'·'+C[c][0]+'</text>').join('');
}
function turn(e){const p=e.target.closest('[data-i]');if(!p)return;if(e.type==='keydown'&&e.key!=='Enter'&&e.key!==' ')return;e.preventDefault();const i=+p.dataset.i;paint[i]=(paint[i]+1)%3;drawDisc();if(e.type==='keydown')$('disc').querySelector('[data-i="'+i+'"]').focus();msg($('discMsg'),'')}
$('disc').addEventListener('click',turn);$('disc').addEventListener('keydown',turn);
const mini=k=>'<svg viewBox="0 0 200 200" aria-label="'+[...k].map(c=>C[+c][0]).join(' ')+'">'+[...k].map((c,i)=>'<path fill="'+C[+c][1]+'" stroke="#203b34" stroke-width="6" d="'+sector(i)+'"/>').join('')+'</svg>';
const all=[];for(let n=0;n<81;n++){const k=n.toString(3).padStart(4,'0');if([0,1,2,3].every(i=>k[i]!==k[(i+1)%4]))all.push(k)}
function drawFound(){$('discCount').textContent=store.disc.length;$('discList').innerHTML=store.disc.map(mini).join('')}
$('discSave').onclick=()=>{const bad=[];for(let i=0;i<4;i++)if(paint[i]===paint[(i+1)%4])bad.push(i,(i+1)%4);if(bad.length){drawDisc(bad);msg($('discMsg'),'Szabálytalan: a pirossal keretezett szomszédok egyforma színűek.','bad');return}const k=paint.join('');drawDisc();if(store.disc.includes(k))msg($('discMsg'),'Ezt a festést már megtaláltad.','bad');else{store.disc.push(k);save();drawFound();msg($('discMsg'),store.disc.length===18?'Mind a 18 megvan!':'Új festés!','good')}};
$('discAll').onclick=()=>{const t=$('discCases');t.hidden=!t.hidden;$('discAll').textContent=t.hidden?'Mutasd mindet esetekre bontva':'Elrejtés';
  const same=all.filter(k=>k[0]===k[2]),diff=all.filter(k=>k[0]!==k[2]);
  t.innerHTML='<div class="note"><h4>1. eset: az 1. és a 3. cikk azonos színű</h4><p>A közös szín 3-féle, a 2. és a 4. cikk egymástól függetlenül 2-2-féle: 3 · 2 · 2 = '+same.length+'.</p><div class="minidiscs">'+same.map(mini).join('')+'</div></div><div class="note warm"><h4>2. eset: az 1. és a 3. cikk különböző színű</h4><p>Az 1. cikk 3, a 3. cikk 2-féle. A 2. és a 4. cikknek csak a harmadik szín marad: 3 · 2 · 1 · 1 = '+diff.length+'.</p><div class="minidiscs">'+diff.map(mini).join('')+'</div></div><p class="eq">12 + 6 = 18</p>'};
drawDisc();drawFound();

/* hibakereső */
$$('.bug').forEach(box=>{const bad=+box.dataset.bad,m=box.querySelector('.msg'),note=box.querySelector('.note');
  $$('button',box).forEach(b=>b.onclick=()=>{const k=+b.dataset.k;if(k===bad){b.classList.add('hit');$$('button',box).forEach(x=>x.disabled=true);msg(m,'Megtaláltad a hibát.','good');note.hidden=false}else{b.classList.add('miss');b.disabled=true;msg(m,k<bad?'Ez a sor még rendben van. Olvass tovább!':'Itt már a korábbi hiba következménye látszik. Keresd feljebb!','bad')}})});

/* gyakorlás */
const parse=s=>{const t=String(s).replace(/[\s ]/g,'').replace('−','-');return /^-?\d+$/.test(t)?Number(t):null};
const cards=$$('.prac');
function score(){$('pracScore').textContent='Megoldott feladatok: '+store.solved.length+' / '+cards.length}
cards.forEach(c=>{
  const id=+c.dataset.id,ans=+c.dataset.answer,wrong=JSON.parse(c.dataset.wrong),form=c.querySelector('form'),input=form.querySelector('input'),m=c.querySelector('.msg'),hb=c.querySelector('.hintbtn'),list=c.querySelector('.hints'),items=c.querySelector('template').content.children;
  if(store.solved.includes(id))c.classList.add('solved');
  form.onsubmit=e=>{e.preventDefault();const v=parse(input.value);if(v===null){msg(m,'Írj be egy egész számot!','bad');return}if(v===ans){msg(m,'✓ Helyes! Vesd össze a gondolatmenetedet a részletes megoldással.','good');c.classList.add('solved');if(!store.solved.includes(id)){store.solved.push(id);save()}score()}else msg(m,wrong[v]||'Még nem jó. Kérj egy segítséget, vagy sorold fel az első néhány esetet.','bad')};
  hb.onclick=()=>{const n=list.children.length;if(n<items.length)list.appendChild(items[n].cloneNode(true));const k=list.children.length;hb.textContent=k===items.length?'Mindhárom segítség látható':'Segítséget kérek ('+k+'/3)';hb.disabled=k===items.length};
});
const names=['Mind','Alapozás','Alkalmazás','Visszafelé','Kihívás','Még nem oldottam meg'];
names.forEach((n,i)=>{const b=el('button',{type:'button',class:'btn','aria-pressed':i===0},n);$('filters').appendChild(b);b.onclick=()=>{$$('#filters button').forEach(x=>x.setAttribute('aria-pressed',x===b));cards.forEach(c=>c.hidden=!(i===0||(i===5?!store.solved.includes(+c.dataset.id):+c.dataset.level===i-1)))}});
score();

/* tudáspróba */
const SKILLS=['Felsorolás','Táblázat, felezés','Fadiagram','Szorzási elv','Összeadási elv'],sets2=$$('#quiz fieldset');
function reset(){$('quiz').reset();sets2.forEach(f=>f.querySelector('.fb').hidden=true);$('quizResult').innerHTML=''}
$('quizReset').onclick=()=>{reset();sets2[0].scrollIntoView({block:'center'})};
$('quiz').addEventListener('input',e=>{const f=e.target.closest('fieldset');f.querySelector('.fb').hidden=true;$('quizResult').innerHTML=''});
$('quiz').onsubmit=e=>{e.preventDefault();let pts=0;const got=SKILLS.map(()=>[0,0]);
  sets2.forEach(f=>{const ans=+f.dataset.answer,fb=f.querySelector('.fb'),tpl=f.querySelector('template');let ok=false,text='';
    if(tpl){const v=parse(f.querySelector('input').value);ok=v===ans;text=(ok?'✓ Helyes. ':(v===null?'Nem válaszoltál. ':'✗ Nem jó. ')+'A helyes válasz: '+ans+'. ')+tpl.innerHTML}
    else{const r=f.querySelector('input:checked');ok=!!r&&+r.value===ans;const good=f.querySelector('input[value="'+ans+'"]');text=ok?'✓ Helyes. '+r.dataset.fb:(r?'✗ '+r.dataset.fb:'Nem válaszoltál.')+' <br>A helyes válasz: <b>'+good.nextElementSibling.innerHTML+'</b> – '+good.dataset.fb}
    fb.innerHTML=text;fb.hidden=false;fb.classList.toggle('bad',!ok);const s=+f.dataset.skill;got[s][1]++;if(ok){got[s][0]++;pts++}});
  const weak=got.map((g,i)=>g[0]<g[1]?i:-1).filter(i=>i>=0),where=['lista','tablazat','fa','szorzas','osszeadas'];
  $('quizResult').innerHTML='<div class="note"><p class="big">'+pts+' / '+sets2.length+' pont</p><p>'+(pts===12?'Hibátlan! Mehet a következő modul.':pts>=9?'Jó alapok. Nézd át a hibás kérdések magyarázatát.':pts>=6?'Jó úton jársz. Ismételd át az alábbi fejezeteket.':'Kezdd újra a kísérletektől, és haladj lassabban.')+'</p><div class="bars">'+got.map((g,i)=>'<div><span>'+SKILLS[i]+'</span><i><b style="width:'+100*g[0]/g[1]+'%"></b></i><span>'+g[0]+'/'+g[1]+'</span></div>').join('')+'</div>'+(weak.length?'<p>Ismétléshez: '+weak.map(i=>'<a href="#'+where[i]+'">'+SKILLS[i]+'</a>').join(' · ')+'</p>':'')+'</div>';
  $('quizResult').scrollIntoView({block:'nearest'})};
})();
