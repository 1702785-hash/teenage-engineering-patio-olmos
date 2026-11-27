import { scenes } from './scenes.js';

const project = document.querySelector('#project');
const viewer = document.querySelector('#viewer');
const viewerImage = document.querySelector('#viewer-image');
const viewerTitle = document.querySelector('#viewer-title');
const qrLink = document.querySelector('#qr-link');
const assets = 'assets/';
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');

function element(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text) node.textContent = text;
  return node;
}

function showImage(src, title, qr = false) {
  viewerImage.src = src;
  viewerImage.alt = qr ? 'Código QR del proyecto' : title;
  viewerTitle.textContent = title;
  qrLink.hidden = !qr;
  viewer.classList.toggle('qr', qr);
  viewer.showModal();
}

function figure([file, caption, alternate], eager) {
  const node = element('figure', file ? '' : 'pending');
  if (!file) {
    node.append(element('span', 'placeholder', 'Visual pendiente'));
  } else if (/\.(mp4|webm)$/i.test(file)) {
    const video = element('video', 'inline-video');
    video.src = assets + file;
    video.muted = true;
    video.defaultMuted = true;
    if (alternate) video.poster = assets + alternate;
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
    if (alternate) {
      const picture = element('picture');
      const source = element('source');
      source.media = '(prefers-reduced-motion: no-preference)';
      source.srcset = assets + alternate;
      picture.append(source, image);
      button.append(picture);
    } else button.append(image);
    button.addEventListener('click', () => showImage(image.src, caption));
    node.append(button);
  }
  node.append(element('figcaption', '', caption));
  return node;
}

function renderScene(scene, index) {
  const section = element('section', 'scene ' + scene.layout);
  section.id = scene.id;
  const frame = element('div', 'frame');
  const heading = element('div', 'heading');
  if (index === 0) heading.append(element('span', 'chapter', 'Teenage Engineering · Patio Olmos'));
  heading.append(element(index === 0 ? 'h1' : 'h2', '', scene.title));
  if (scene.subtitle) heading.append(element('p', 'subtitle', scene.subtitle));
  if (scene.terms) {
    const terms = element('ul', 'terms');
    scene.terms.forEach(term => terms.append(element('li', '', term)));
    heading.append(terms);
  }
  if (scene.layout === 'closing') {
    const qr = element('button', 'qr-button', 'QR del proyecto ↗');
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
  if (scene.model) {
    const model = element('iframe', 'model');
    model.src = scene.model;
    model.title = 'Modelo 3D interactivo del local';
    model.loading = 'lazy';
    section.append(model);
  }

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
  return section;
}

const sections = scenes.map(renderScene);
const catalog = element('nav', 'catalog');
catalog.setAttribute('aria-label', 'Índice del proyecto');
scenes.forEach(({ id, label }) => {
  const link = element('a', '', label);
  link.href = '#' + id;
  catalog.append(link);
});
project.append(...sections);
sections[0].querySelector('.frame').after(catalog);

if (location.hash) {
  const target = sections.find(section => '#' + section.id === location.hash) || sections.find(section => section.id === ({ '#proyecto': 'galeria' })[location.hash]);
  target?.scrollIntoView({ behavior: 'instant' });
}

const visibleVideos = new Map();
const observer = new IntersectionObserver(entries => {
  for (const { target, isIntersecting } of entries) {
    if (isIntersecting && !reducedMotion.matches && visibleVideos.get(target) !== false) {
      target.play().catch(() => {});
    } else if (!isIntersecting && visibleVideos.has(target)) {
      visibleVideos.set(target, !target.paused);
      target.pause();
    }
    if (!visibleVideos.has(target) && isIntersecting) visibleVideos.set(target, true);
  }
}, { threshold: 0.35 });
project.querySelectorAll('video').forEach(video => observer.observe(video));
reducedMotion.addEventListener('change', event => {
  if (event.matches) project.querySelectorAll('video').forEach(video => video.pause());
});

viewer.addEventListener('click', event => {
  if (event.target === viewer) viewer.close();
});
