import { pitchScenes } from './pitch-scenes.js';

const pitch = document.querySelector('#pitch');
const openButton = document.querySelector('#mode');
const stage = document.querySelector('#pitch-stage');
const controls = pitch.querySelector('nav');
const autoButton = pitch.querySelector('[data-action="auto"]');
const fullButton = pitch.querySelector('[data-action="fullscreen"]');
const counter = pitch.querySelector('output');
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
const source = 'assets/v3/';
const prepared = new Map();
let current = -1;
let requested = -1;
let activeLayer;
let auto = false;
let timer;
let inputPoint;
let leavingFullscreen = false;

function create(tag, className, content) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (content) node.textContent = content;
  return node;
}

function prepare(index) {
  if (prepared.has(index)) return prepared.get(index);
  const scene = pitchScenes[index];
  const layer = create('section', 'pitch-scene ' + (scene.layout || ''));
  layer.setAttribute('aria-hidden', 'true');
  const background = create('div', 'pitch-media');
  const loads = scene.images.map(([file, description]) => {
    const figure = create('figure');
    const image = create('img');
    image.src = source + file;
    image.alt = description;
    figure.append(image);
    if (scene.layout === 'drawings' || scene.layout === 'technical') {
      figure.append(create('figcaption', '', description));
    }
    background.append(figure);
    return image.decode();
  });
  let video;
  if (scene.video) {
    video = create('video');
    video.muted = true;
    video.defaultMuted = true;
    video.loop = true;
    video.playsInline = true;
    video.preload = 'auto';
    video.poster = source + scene.images[0][0];
    video.src = source + scene.video;
    background.append(video);
    video.addEventListener('playing', () => layer.classList.add('playing'));
    video.addEventListener('error', () => layer.classList.remove('playing'));
  }
  const text = create('div', 'pitch-copy');
  text.append(create('h2', '', scene.title), create('p', '', scene.line));
  layer.append(background, text);
  if (scene.credit) layer.append(create('span', 'pitch-credit', scene.credit));
  const ready = Promise.allSettled(loads).then(() => ({ layer, video }));
  prepared.set(index, ready);
  return ready;
}

function schedule() {
  clearTimeout(timer);
  if (auto && current < pitchScenes.length - 1 && !document.hidden) {
    timer = setTimeout(() => go(current + 1), pitchScenes[current].seconds * 1000);
  }
}

function setAuto(enabled) {
  auto = enabled && current < pitchScenes.length - 1;
  autoButton.setAttribute('aria-pressed', String(auto));
  autoButton.textContent = auto ? 'Pausar' : 'Auto';
  schedule();
}

async function go(index) {
  if (index < 0 || index >= pitchScenes.length || index === requested) return;
  requested = index;
  clearTimeout(timer);
  const { layer, video } = await prepare(index);
  if (!pitch.open || requested !== index) return;
  const old = activeLayer;
  stage.append(layer);
  layer.getBoundingClientRect();
  layer.classList.add('current');
  layer.setAttribute('aria-hidden', 'false');
  activeLayer = layer;
  current = index;
  if (old) {
    old.classList.remove('current');
    old.setAttribute('aria-hidden', 'true');
    old.querySelector('video')?.pause();
    setTimeout(() => {
      if (activeLayer !== old) old.remove();
    }, 550);
  }
  if (video) {
    layer.classList.remove('playing');
    video.play().catch(() => {});
  }
  counter.textContent = String(index + 1).padStart(2, '0') + ' / ' + String(pitchScenes.length).padStart(2, '0');
  controls.querySelector('[data-action="prev"]').disabled = index === 0;
  controls.querySelector('[data-action="next"]').disabled = index === pitchScenes.length - 1;
  if (index === pitchScenes.length - 1) setAuto(false);
  else {
    prepare(index + 1);
    schedule();
  }
}

function openPitch() {
  if (pitch.open) return;
  pitch.showModal();
  document.documentElement.classList.add('pitch-open');
  stage.focus();
  go(0);
}

async function toggleFullscreen() {
  if (document.fullscreenElement === document.documentElement) {
    leavingFullscreen = true;
    try { await document.exitFullscreen(); }
    catch { leavingFullscreen = false; }
    return;
  }
  leavingFullscreen = false;
  try { await document.documentElement.requestFullscreen(); }
  catch { fullButton.title = 'Pantalla completa no disponible'; }
}

document.addEventListener('fullscreenchange', () => {
  const full = document.fullscreenElement === document.documentElement;
  fullButton.setAttribute('aria-label', full ? 'Salir de pantalla completa (F)' : 'Pantalla completa (F)');
  if (!full && pitch.open && !leavingFullscreen) pitch.close();
});

pitch.addEventListener('close', () => {
  if (document.fullscreenElement === document.documentElement) document.exitFullscreen().catch(() => {});
  setAuto(false);
  activeLayer?.querySelector('video')?.pause();
  activeLayer = undefined;
  stage.replaceChildren();
  current = requested = -1;
  document.documentElement.classList.remove('pitch-open');
  openButton.focus();
});

openButton.addEventListener('click', openPitch);
fullButton.hidden = !document.fullscreenEnabled;
controls.addEventListener('click', event => {
  switch (event.target.closest('button')?.dataset.action) {
    case 'prev': go(current - 1); break;
    case 'next': go(current + 1); break;
    case 'auto': setAuto(!auto); break;
    case 'fullscreen': toggleFullscreen(); break;
    case 'close': pitch.close(); break;
  }
});
stage.addEventListener('pointerdown', event => {
  inputPoint = { x: event.clientX, y: event.clientY };
});
stage.addEventListener('pointerup', event => {
  if (!inputPoint) return;
  const dx = event.clientX - inputPoint.x;
  const dy = event.clientY - inputPoint.y;
  inputPoint = undefined;
  if (Math.abs(dy) > 45 && Math.abs(dy) > Math.abs(dx)) return;
  go(current + (dx > 45 ? -1 : 1));
});
stage.addEventListener('pointercancel', () => { inputPoint = undefined; });
document.addEventListener('visibilitychange', schedule);
document.addEventListener('keydown', event => {
  if (!pitch.open || event.altKey || event.ctrlKey || event.metaKey || event.repeat) return;
  if (['ArrowRight', 'ArrowDown', ' '].includes(event.key)) {

    event.preventDefault();
    go(current + 1);
  } else if (['ArrowLeft', 'ArrowUp'].includes(event.key)) {
    event.preventDefault();
    go(current - 1);
  } else if (event.key.toLowerCase() === 'a') setAuto(!auto);
  else if (event.key.toLowerCase() === 'f' && !fullButton.hidden) toggleFullscreen();
  else if (event.key === 'Escape') pitch.close();
});

if (new URLSearchParams(location.search).get('modo') === 'presentacion') openPitch();
else if (!reducedMotion.matches && !navigator.connection?.saveData) {
  if ('requestIdleCallback' in window) requestIdleCallback(() => prepare(0));
}
