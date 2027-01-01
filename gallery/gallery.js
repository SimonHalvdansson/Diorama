import {loadArt, viewer} from './painting.js';

const $ = selector => document.querySelector(selector);
const main = $('main'), stage = $('#stage'), strip = $('#strip'), dialog = $('dialog');
const query = $('input'), results = $('#results');
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const wide = matchMedia('(orientation: landscape)');
const picture = viewer(stage, reduced);
const phases = ['dawn','day','evening','dusk','night'];
let scenes = [], current, phase, group = 'All', request, displayed;

function normalized(text) {
  return text.toLowerCase().normalize('NFD').replace(/\p{M}|[’']/gu,'').replaceAll('ł','l').replaceAll('ø','o');
}

function tile(scene, caption) {
  const button = document.createElement('button');
  button.dataset.scene = scene.id;
  const img = new Image();
  img.alt = '';
  img.decoding = 'async';
  if (caption) img.loading = 'lazy';
  img.src = './thumbs/'+scene.id+'.webp';
  button.append(img);
  button.title = scene.name;
  button.setAttribute('aria-label', scene.name);
  if (current===scene) button.setAttribute('aria-current','true');
  if (caption) {
    const text = document.createElement('span');
    text.textContent = scene.name;
    button.append(text);
  }
  return button;
}

function visit(scene, light=phase) {
  if (current !== scene || phase !== light) {
    location.hash = scene.id + '/' + light;
  }
}

function adjacent(step) {
  const i = scenes.indexOf(current);
  return scenes[(i + step + scenes.length) % scenes.length];
}

function shift(step) {
  if (current) visit(adjacent(step));
}

function renderStrip() {
  const focused = strip.contains(document.activeElement);
  strip.replaceChildren(...Array.from({length:9},(_,i)=>tile(adjacent(i-4),false)));
  if (focused) strip.querySelector('[aria-current]').focus({preventScroll:true});
  if (!reduced.matches) strip.animate([{opacity:.72},{opacity:1}], {duration:230});
}

async function show() {
  if (!scenes.length) return;
  const [key,time] = location.hash.slice(1).split('/');
  const scene = scenes.find(s=>s.id===key) || scenes.find(s=>s.id==='amsterdam') || scenes[0];
  const changed = current!==scene;
  current = scene;
  phase = phases.includes(time) ? time : 'evening';
  document.title = scene.name+' · Diorama';
  if (changed) {
    $('h1').textContent=scene.name;
    $('#title p').textContent=scene.description;
    if (!reduced.matches) $('#title').animate(
      [{opacity:0,transform:'translateY(7px)'},{opacity:1,transform:'translateY(0)'}],{duration:300});
    renderStrip();
  }
  for (const b of $('#lights').children) b.setAttribute('aria-pressed',String(b.dataset.phase===phase));
  if (!displayed) stage.style.backgroundImage='url("./thumbs/'+scene.id+'.webp")';
  request?.abort();
  const job = request = new AbortController();
  main.setAttribute('aria-busy','true');
  $('#error').hidden=true;
  try {
    const art = await loadArt(scene,phase,wide.matches,job.signal);
    if (job!==request) return;
    picture.show(art,scene!==displayed);
    stage.classList.remove('failed');
    displayed=scene;
    stage.setAttribute('aria-label',scene.name+', '+scene.description+', '+phase);
  } catch (error) {
    if (job!==request) return;
    if (displayed!==scene) {
      stage.classList.add('failed');
      stage.style.backgroundImage='url("./thumbs/'+scene.id+'.webp")';
      stage.setAttribute('aria-label',scene.name+' preview');
    }
    $('#error').hidden=false;
  } finally {
    if (job===request) main.setAttribute('aria-busy','false');
  }
}

for (const key of phases) {
  const b = document.createElement('button');
  const label=key[0].toUpperCase()+key.slice(1);
  b.dataset.phase=key;
  b.title=label;
  b.setAttribute('aria-label',label);
  b.innerHTML='<svg aria-hidden="true"><use href="#'+key+'"/></svg><span>'+label+'</span>';
  b.onclick=()=>{if(current) visit(current,key)};
  $('#lights').append(b);
}
$('#prev').onclick=()=>shift(-1);
$('#next').onclick=()=>shift(1);

function filter() {
  const term=normalized(query.value.trim());
  const matches=scenes.filter(s=>(group==='All'||s.group===group)&&s.search.includes(term));
  matches.sort((a,b)=>a.name.localeCompare(b.name));
  results.replaceChildren(...matches.map(item=>tile(item,true)));
  results.scrollTop=0;
  $('#empty').hidden=matches.length!==0;
  for (const b of $('#groups').children) b.setAttribute('aria-pressed',String(b.textContent===group));
}
query.oninput=filter;
query.onkeydown=e=>{
  if (e.key==='Enter' && !e.isComposing) results.firstElementChild?.click();
};
$('#empty button').onclick=()=>{query.value='';group='All';filter();query.focus()};
$('#browse').onclick=()=>{
  if (!current) return;
  query.value='';
  filter();
  dialog.showModal();
  if (matchMedia('(pointer:fine)').matches) query.focus();
};
function close() {
  if (!dialog.open||dialog.classList.contains('closing')) return;
  dialog.classList.add('closing');
  setTimeout(()=>{dialog.close();dialog.classList.remove('closing')},reduced.matches?0:150);
}
dialog.oncancel=e=>{e.preventDefault();close()};
dialog.onclick=e=>{if (e.target===dialog) close()};
$('#close').onclick=close;
for (const container of [results,strip]) container.addEventListener('click', event=>{
  const id=event.target.closest('button')?.dataset.scene;
  if (!id) return;
  visit(scenes.find(s=>s.id===id));
  close();
});

function quiet(value) {
  main.classList.toggle('quiet',value);
  if (value) stage.focus({preventScroll:true});
}
function fullScreen() {
  if (document.fullscreenElement) document.exitFullscreen();
  else if (document.fullscreenEnabled) document.documentElement.requestFullscreen().catch(()=>quiet(true));
  else quiet(true);
}
$('#expand').onclick=fullScreen;
document.addEventListener('fullscreenchange',()=>{
  const full=Boolean(document.fullscreenElement);
  $('#expand use').setAttribute('href',full?'#exit':'#enter');
  $('#expand').setAttribute('aria-label',full?'Exit full screen':'Full screen');
  $('#expand').title=full?'Exit full screen (F)':'Full screen (F)';
  quiet(full);
});
document.addEventListener('keydown',e=>{
  if (e.metaKey||e.ctrlKey||e.altKey||dialog.open||!current) return;
  switch (e.key) {
    case 'ArrowRight': shift(1);break;
    case 'ArrowLeft': shift(-1);break;
    case 'ArrowUp': visit(current,phases[(phases.indexOf(phase)+1)%5]);break;
    case 'ArrowDown': visit(current,phases[(phases.indexOf(phase)+4)%5]);break;
    case 'f': fullScreen();break;
    case '/': $('#browse').click();break;
    case 'Escape': picture.magnify(1);quiet(false);break;
    case ' ': if (e.target.closest('button')) return;quiet(!main.classList.contains('quiet'));break;
    case '+': case '=': picture.magnify(picture.zoom*1.3);break;
    case '-': picture.magnify(picture.zoom/1.3);break;
    case '0': picture.magnify(1);break;
    default:return;
  }
  e.preventDefault();
});

// One finger moves between views. Once magnified, one finger pans instead.
let gesture, lastTap=0, tapTimer;
const fingers=new Map();
function distance() {
  const [a,b]=[...fingers.values()];
  return Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY);
}
stage.onpointerdown=e=>{
  stage.setPointerCapture(e.pointerId);
  fingers.set(e.pointerId,e);
  gesture={start:e,prev:e,pinch:fingers.size>1?distance():0,zoom:picture.zoom};
};
stage.onpointermove=e=>{
  if (!gesture) {
    if (e.pointerType==='mouse') picture.move(2*e.clientX/innerWidth-1,1-2*e.clientY/innerHeight);
    return;
  }
  fingers.set(e.pointerId,e);
  if (gesture.pinch && fingers.size===2) {
    const [a,b]=[...fingers.values()];
    picture.magnify(gesture.zoom*distance()/gesture.pinch,(a.clientX+b.clientX)/2,(a.clientY+b.clientY)/2);
  } else if (picture.zoom>1 && !gesture.pinch) {
    picture.pan(e.clientX-gesture.prev.clientX,e.clientY-gesture.prev.clientY);
  }
  gesture.prev=e;
};
stage.onpointerleave=()=>picture.move(0,0);
stage.onpointercancel=e=>{fingers.delete(e.pointerId);gesture=null};
stage.onpointerup=e=>{
  fingers.delete(e.pointerId);
  if (!gesture||fingers.size) return;
  const {pinch,start}=gesture;
  gesture=null;
  if (pinch) return;
  const dx=e.clientX-start.clientX,dy=e.clientY-start.clientY;
  if (Math.abs(dx)>45 && Math.abs(dx)>Math.abs(dy) && picture.zoom===1) shift(dx<0?1:-1);
  if (Math.hypot(dx,dy)>7) return;
  if (performance.now()-lastTap<290 && lastTap) {
    clearTimeout(tapTimer);
    picture.magnify(picture.zoom>1?1:2,e.clientX,e.clientY);
    lastTap=0;
  } else {
    tapTimer=setTimeout(()=>quiet(!main.classList.contains('quiet')),290);
    lastTap=performance.now();
  }
};
stage.addEventListener('wheel',e=>{
  if (e.ctrlKey||e.metaKey) return;
  e.preventDefault();
  picture.magnify(picture.zoom*Math.exp(-e.deltaY*.0016),e.clientX,e.clientY);
},{passive:false});
let swipe, swiped=false;
strip.onpointerdown=e=>{swipe=e.clientX;swiped=false};
strip.addEventListener('click',event=>{
  if (swiped && event.detail) event.stopImmediatePropagation();
},true);
strip.onpointerup=e=>{
  if (Math.abs(e.clientX-swipe)>35) {
    swiped=true;
    shift(e.clientX<swipe?1:-1);
  }
};

window.addEventListener('hashchange',show);
wide.addEventListener('change',show);
window.addEventListener('resize',picture.draw);
$('#retry').onclick=()=>scenes.length?show():location.reload();

async function start() {
  const response=await fetch('./scenes.json');
  if (!response.ok) throw Error('Catalog unavailable');
  scenes=await response.json();
  for (const s of scenes) s.search=normalized([s.id,s.name,s.description].join(' '));
  query.placeholder='Search '+scenes.length+' scenes';
  const collections=[...new Set(scenes.map(s=>s.group))].sort();
  for (const label of ['All',...collections]) {
    const b=document.createElement('button');
    b.textContent=label;
    b.onclick=()=>{group=label;filter()};
    $('#groups').append(b);
  }
  await show();
}
start().catch(()=>{main.setAttribute('aria-busy','false');$('#error').hidden=false});
