import { scenes } from './scenes.js';

const project = document.querySelector('#project');
const mode = document.querySelector('#mode');
const transport = document.querySelector('#transport');
const prev = document.querySelector('#prev');
const next = document.querySelector('#next');
const progress = document.querySelector('#progress');
const meter = document.querySelector('#meter');
const fullscreen = document.querySelector('#fullscreen');
const viewer = document.querySelector('#viewer');
const viewerImage = document.querySelector('#viewer-image');
const viewerTitle = document.querySelector('#viewer-title');
const qrLink = document.querySelector('#qr-link');
const presenting = new URLSearchParams(location.search).get('modo') === 'presentacion';
const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');
const assets = 'assets/';
const sceneNumber = index => String(index + 1).padStart(2, '0');

function element(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text) node.textContent = text;
  return node;
}

function showImage(src, title, qr = false) {
  viewerImage.src = src;
  viewerImage.alt = qr ? 'Código QR del modo exploración' : title;
  viewerTitle.textContent = title;
  qrLink.hidden = !qr;
  viewer.classList.toggle('qr', qr);
  viewer.showModal();
}

function figure([file, caption], eager) {
  const node = element('figure', file ? '' : 'pending');
  if (!file) {
    node.append(element('span', 'placeholder', 'Visual pendiente'));
  } else if (/\.(mp4|webm)$/i.test(file)) {
    const video = element('video');
    video.src = assets + file;
    video.muted = true;
    video.loop = true;
    video.playsInline = true;
    video.controls = true;
    video.preload = 'metadata';
    video.setAttribute('aria-label', caption);
    node.append(video);
  } else {
    const button = element('button', 'image-button');
    button.type = 'button';
    button.setAttribute('aria-label', 'Ampliar: ' + caption);
    const image = element('img');
    image.src = assets + file;
    image.alt = caption;
    image.loading = eager ? 'eager' : 'lazy';
    image.decoding = 'async';
    if (eager) image.fetchPriority = 'high';
    button.append(image);
    button.addEventListener('click', () => showImage(image.src, caption));
    node.append(button);
  }
  node.append(element('figcaption', '', caption));
  return node;
}

function rhythmGraphic() {
  const graphic = element('div', 'rhythm-graphic');
  graphic.setAttribute('aria-hidden', 'true');
  const heights = [10, 18, 32, 12, 52, 81, 36, 58, 23, 12, 42, 67, 32, 77, 46, 18, 31, 60, 90, 51, 39, 21, 55, 32, 16, 8];
  heights.forEach((height, index) => {
    const bar = element('span');
    bar.style.setProperty('--amplitude', height + '%');
    bar.style.setProperty('--phase', index * -58 + 'ms');
    graphic.append(bar);
  });
  return graphic;
}

function renderScene(scene, index) {
  const section = element('section', 'scene ' + scene.layout);
  section.id = scene.id;
  const frame = element('div', 'frame');
  const heading = element('div', 'heading');
  heading.append(element('span', 'chapter', sceneNumber(index) + ' / ' + scene.label));
  heading.append(element(index === 0 ? 'h1' : 'h2', '', scene.title));
  if (scene.subtitle) heading.append(element('p', 'subtitle', scene.subtitle));
  if (scene.terms) {
    const terms = element('ul', 'terms');
    scene.terms.forEach(term => terms.append(element('li', '', term)));
    heading.append(terms);
  }
  if (scene.layout === 'closing') {
    const qr = element('button', 'qr-button', 'Ver QR de exploración ↗');
    qr.type = 'button';
    qr.addEventListener('click', () => showImage(assets + 'qr-exploracion.png', 'Escaneá para explorar el proyecto', true));
    heading.append(qr);
  }
  frame.append(heading);
  if (scene.media) {
    const visuals = element('div', 'visuals');
    scene.media.forEach(item => visuals.append(figure(item, index === 0)));
    frame.append(visuals);
  }
  if (scene.layout === 'rhythm') frame.append(rhythmGraphic());
  if (scene.layout === 'light') {
    const palette = element('div', 'palette');
    palette.setAttribute('aria-label', 'Paleta de materialidad');
    for (const [color, name] of [['#f5f5f2', 'Blanco cálido'], ['#d8d9d6', 'Gris claro'], ['#252629', 'Gris oscuro'], ['#17191c', 'Negro'], ['#ff7027', 'Naranja LED']]) {
      const swatch = element('span', '', name);
      swatch.style.setProperty('--swatch', color);
      palette.append(swatch);
    }
    frame.append(palette);
  }
  section.append(frame);

  if (!presenting) {
    const details = element('div', 'details');
    details.append(element('p', 'copy', scene.copy));
    if (scene.links) {
      const links = element('div', 'documents');
      scene.links.forEach(([file, title]) => {
        const link = element('a', '', title + ' ↗');
        link.href = assets + file;
        links.append(link);
      });
      details.append(links);
    }
    if (scene.extra) {
      const gallery = element('div', 'gallery');
      scene.extra.forEach(item => gallery.append(figure(item, false)));
      details.append(gallery);
    }
    section.append(details);
  }
  return section;
}

document.body.classList.toggle('presenting', presenting);
mode.textContent = presenting ? 'Exploración ↗' : 'Presentación ↗';
const destination = presenting ? 'exploracion' : 'presentacion';
mode.href = '?modo=' + destination;
const sections = scenes.map(renderScene);
const catalog = element('nav', 'catalog');
catalog.setAttribute('aria-label', 'Índice del proyecto');
scenes.forEach(({ id, label }) => {
  const link = element('a', '', label);
  link.href = '#' + id;
  catalog.append(link);
});
project.append(...sections);
if (!presenting) sections[0].querySelector('.frame').after(catalog);

if (location.hash) {
  const target = sections.find(section => '#' + section.id === location.hash) || sections.find(section => section.id === ({ '#proyecto': 'galeria' })[location.hash]);
  target?.scrollIntoView({ behavior: 'instant' });
}

let active = 0;
function setActive(index) {
  active = index;
  sections.forEach((section, position) => {
    section.classList.toggle('active', position === active);
    section.querySelectorAll('video').forEach(video => {
      if (position !== active && presenting) video.pause();
    });
  });
  mode.href = '?modo=' + destination + '#' + sections[active].id;
  progress.textContent = sceneNumber(active) + ' / ' + sceneNumber(sections.length - 1);
  prev.disabled = active === 0;
  next.disabled = active === sections.length - 1;
  meter.style.setProperty('--progress', (active + 1) / sections.length * 100 + '%');
}

const observer = new IntersectionObserver(entries => {
  const focused = entries.find(entry => entry.isIntersecting);
  if (focused) setActive(sections.indexOf(focused.target));
}, { rootMargin: '-49% 0px -49% 0px' });
sections.forEach(section => observer.observe(section));
setActive(0);

function goTo(index) {
  sections[index]?.scrollIntoView({ behavior: reduceMotion.matches ? 'instant' : 'smooth' });
}

viewer.addEventListener('click', event => {
  if (event.target === viewer) viewer.close();
});

if (presenting) {
  transport.hidden = false;
  prev.addEventListener('click', () => goTo(active - 1));
  next.addEventListener('click', () => goTo(active + 1));
  fullscreen.hidden = !document.fullscreenEnabled;
  fullscreen.addEventListener('click', async () => {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await document.documentElement.requestFullscreen();
    } catch {
      fullscreen.title = 'Pantalla completa no disponible';
    }
  });
  document.addEventListener('fullscreenchange', () => {
    fullscreen.setAttribute('aria-label', document.fullscreenElement ? 'Salir de pantalla completa' : 'Activar pantalla completa');
  });
  document.addEventListener('keydown', event => {
    if (viewer.open || event.altKey || event.ctrlKey || event.metaKey || event.target.closest('video, input, textarea, select')) return;
    let index;
    if (['ArrowRight', 'ArrowDown', 'PageDown'].includes(event.key)) index = active + 1;
    if (['ArrowLeft', 'ArrowUp', 'PageUp'].includes(event.key)) index = active - 1;
    if (event.key === 'Home') index = 0;
    if (event.key === 'End') index = sections.length - 1;
    if (index === undefined) return;
    event.preventDefault();
    goTo(index);
  });
}
