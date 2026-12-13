'use strict';
const K=(function(){
document.documentElement.classList.add('js');
const $=id=>document.getElementById(id), $$=(s,r=document)=>Array.from(r.querySelectorAll(s));
const el=(tag,attrs={},html='')=>{const e=document.createElement(tag);for(const k in attrs)e.setAttribute(k,attrs[k]);e.innerHTML=html;return e};
const msg=(node,text,kind='')=>{node.className=(node.className.replace(/\s*(msg|good|bad)\b/g,'')+' msg '+kind).trim();node.innerHTML=text};
const parse=s=>{const t=String(s).replace(/[\s .]/g,'').replace('−','-');return /^-?\d+$/.test(t)?Number(t):null};
const fmt=n=>String(n).replace(/\B(?=(\d{3})+(?!\d))/g,n>=10000?' ':'');
const KEY='matek.komb.v2';
let store={done:[],solved:[],guess:{},coins:[],disc:[],coll:{},quiz:{},last:{},lastAll:'',test:{}};
try{const s=JSON.parse(localStorage.getItem(KEY));if(s&&typeof s==='object')store=Object.assign(store,s)}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(store))}catch(e){}};
return {$,$$,el,msg,parse,fmt,store,save};
})();
