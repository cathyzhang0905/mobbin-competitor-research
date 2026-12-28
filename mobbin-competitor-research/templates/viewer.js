'use strict';
const en=document.documentElement.lang==='en';
const $=s=>document.querySelector(s), all=s=>Array.from(document.querySelectorAll(s));
const figure=id=>document.getElementById(id);
all('[data-img]').forEach(img=>{
  const source=figure(img.dataset.img).querySelector('img');
  const crop=img.closest('.crop');
  function fit(){
    if(!img.naturalWidth || !crop)return;
    const part=parseFloat(crop.style.getPropertyValue('--part'))/100;
    crop.style.aspectRatio=String(img.naturalWidth/(img.naturalHeight*part));
    if(part===1)crop.style.maxWidth=(img.naturalWidth*265/img.naturalHeight)+'px';
    crop.classList.add('ready');
  }
  img.onload=fit;
  img.src=source.src;
  if(img.complete)fit();
});
$('#print').onclick=()=>window.print();
all('.mobile a').forEach(a=>a.onclick=()=>{$('.mobile').open=false});
const dialog=$('dialog'), panel=$('.photo');
let group=[],at=0;
function show(i){
  if(!group[i])return;
  at=i;
  const f=group[i],img=f.querySelector('img').cloneNode();
  $('#caption').textContent=img.alt+(f.dataset.group?' · '+f.dataset.group:'');
  $('#next').hidden=$('#prev').hidden=group.length===1;
  $('#prev').disabled=i===0;
  $('#next').disabled=i+1===group.length;
  panel.replaceChildren(img,f.querySelector('figcaption').cloneNode(true));panel.scrollLeft=0;
  const origin=f.closest('.flow').querySelector('.origin');
  if(origin)panel.append(origin.cloneNode(true));
  $('#zoom').textContent=en?'Zoom':'放大';
  img.onclick=$('#zoom').onclick=()=>{
    $('#zoom').textContent=img.classList.toggle('full')?(en?'Reset':'还原'):(en?'Zoom':'放大');panel.scrollLeft=0;
  };
  if(!dialog.open)dialog.showModal();
  dialog.scrollTop=0;
}
all('a.ref').forEach(a=>a.addEventListener('click',e=>{
  if(e.ctrlKey||e.metaKey||e.altKey||e.shiftKey)return;
  const f=figure(a.hash.slice(1));if(!f)return;
  if(!dialog.showModal)return;
  e.preventDefault();group=Array.from(f.parentElement.children).filter(x=>x.dataset.group===f.dataset.group);show(group.indexOf(f));
}));
$('#prev').onclick=()=>show(at-1);$('#next').onclick=()=>show(at+1);
$('#close').onclick=()=>dialog.close();
dialog.onclick=e=>{if(e.target===dialog)dialog.close()};
dialog.onclose=()=>panel.replaceChildren();
dialog.onkeydown=e=>{if(e.key==='ArrowLeft')show(at-1);if(e.key==='ArrowRight')show(at+1)};

for (const pic of all('[data-shot]')) {
 const src=figure(pic.dataset.shot).querySelector('img'), win=pic.parentElement;
 function fitShot(){
   const v=k=>Number(win.style.getPropertyValue('--'+k));
   if(!pic.naturalWidth)return;
   win.style.setProperty('--max', (470*pic.naturalWidth*v('w')/(pic.naturalHeight*v('h')))+'px');
   win.style.aspectRatio=(pic.naturalWidth*v('w'))+'/'+(pic.naturalHeight*v('h'));
 }
 pic.onload=fitShot;pic.src=src.src;if(pic.naturalWidth)fitShot();
}

function showTable(link){
 const section=document.getElementById(link.hash.slice(1));
 const table=section?.querySelector('.moretable');
 if(table)table.open=true;
}
for(const jump of all('a.sub[href^="#"]'))jump.addEventListener('click',()=>showTable(jump));
if(location.hash)showTable(location);
window.addEventListener('hashchange',()=>showTable(location));
const nav=all('nav a');
function mark(){
  const range=document.documentElement.scrollHeight-innerHeight;
  $('header i').style.transform='scaleX('+(range?Math.max(0,Math.min(1,scrollY/range)):0)+')';
  $('header').classList.toggle('reading',scrollY>190);
  let idx=0;nav.forEach((a,i)=>{if($(a.hash).getBoundingClientRect().top<125)idx=i});
  if(scrollY+innerHeight>=document.documentElement.scrollHeight-2)idx=nav.length-1;
  nav.forEach((a,i)=>a.classList.toggle('current',i===idx));
}
addEventListener('resize',mark);addEventListener('scroll',mark,{passive:true});mark();
let opened=[];
addEventListener('beforeprint',()=>{opened=all('.checks:not([open]),.why:not([open]),.moretable:not([open]),.scope:not([open]),.evidence:not([open]),.record:not([open]),.citations:not([open])');opened.forEach(d=>d.open=true)});
addEventListener('afterprint',()=>opened.forEach(d=>d.open=false));

// 选择只影响对比表，导出始终保留完整报告。
const chooser=$('#choose');
if(chooser){
  const options=all('#choose [aria-pressed]'), reset=chooser.querySelector('button');
  const selected=new Set();
  let previous=null;
  function applyFilter(){
    if(selected.size===options.length)selected.clear();
    const active=selected.size>0;
    if(active&&!previous){
      previous=all('.facts .moretable').map(el=>[el,el.open]);
      for(const [el] of previous)el.open=true;
    }else if(!active&&previous){
      for(const [el,open] of previous)el.open=open;
      previous=null;
    }
    for(const option of options)option.setAttribute('aria-pressed',String(selected.has(option.textContent)));
    for(const row of all('tr[data-product]'))row.hidden=active&&!selected.has(row.dataset.product);
    for(const label of all('a.picked')){
      label.hidden=!active;
      label.textContent=active?(en?selected.size+' selected · Edit ↑':'已筛选 '+selected.size+' 家 · 修改选择 ↑'):'';
    }
    chooser.querySelector('[role=status]').textContent=en?(active?selected.size+' / '+options.length+' selected':'All '+options.length+' · Select multiple'):active?'已选 '+selected.size+' / '+options.length+' 家':'全部 '+options.length+' 家 · 可多选';
    reset.disabled=!active;
    $('#matrix').classList.toggle('filtered',active);
    mark();
  }
  for(const option of options)option.onclick=()=>{
    const key=option.textContent;
    if(selected.has(key))selected.delete(key);else selected.add(key);
    applyFilter();
  };
  reset.onclick=()=>{selected.clear();applyFilter();options[0].focus({preventScroll:true})};
  chooser.hidden=false;
  applyFilter();
}
