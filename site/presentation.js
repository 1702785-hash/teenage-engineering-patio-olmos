import { scenes } from './scenes.js?v=auditoria';

const project = document.querySelector('#project');
const assets = 'assets/';
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
const videoState = new Map();
const visibleThreshold = 0.55;

function syncVideo(video, state) {
  const wantsPlayback = state.manual ?? !reducedMotion.matches;
  if (!state.visible || document.hidden || !wantsPlayback) {
    video.pause();
    return;
  }
  video.play().catch(() => {
    if (state.visible && !document.hidden && video.paused && (state.manual ?? !reducedMotion.matches)) {
      state.toggle.classList.add('play-required');
    }
  });
}

function create(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text) node.textContent = text;
  return node;
}

function renderMedia([file, description, alternate], title, intro) {
  const panel = create('figure', 'panel');
  const isVideo = /\.(mp4|webm)$/i.test(file);
  const technical = /\.png$/i.test(file);
  panel.classList.toggle('technical', technical);

  if (isVideo) {
    const video = create('video', 'visual');
    video.src = assets + file;
    if (alternate) video.poster = assets + alternate;
    video.muted = true;
    video.defaultMuted = true;
    video.loop = true;
    video.playsInline = true;
    video.preload = intro ? 'metadata' : 'none';
    video.setAttribute('aria-label', description);
    const toggle = create('button', 'video-toggle', 'Reproducir video');
    toggle.type = 'button';
    const state = { visible: false, manual: null, toggle };
    videoState.set(video, state);
    toggle.addEventListener('click', () => {
      state.manual = video.paused;
      syncVideo(video, state);
    });
    video.addEventListener('playing', () => {
      toggle.textContent = 'Pausar video';
      toggle.classList.remove('play-required');
    });
    video.addEventListener('pause', () => { toggle.textContent = 'Reproducir video'; });
    panel.append(video, toggle);
  } else {
    const image = create('img', 'visual');
    image.src = assets + file;
    image.alt = description;
    image.loading = 'lazy';
    image.decoding = 'async';
    if (alternate) {
      const picture = create('picture');
      const source = create('source');
      source.media = '(prefers-reduced-motion: no-preference)';
      source.srcset = assets + alternate;
      picture.append(source, image);
      panel.append(picture);
    } else panel.append(image);
  }

  if (title) {
    const caption = create('figcaption', 'caption');
    const heading = create(intro ? 'h1' : 'h2', '', title);
    caption.append(heading);
    if (intro) {
      caption.append(create('p', '', intro));
      caption.append(create('small', '', 'Proyecto académico · No oficial'));
    }
    panel.append(caption);
  }
  return panel;
}

for (const [index, scene] of scenes.entries()) {
  const section = create('section');
  section.id = scene.id;
  const media = [...scene.media, ...(scene.extra || [])];
  media.forEach((item, position) => {
    const title = item[3] ?? (position === 0 ? scene.title : undefined);
    const intro = index === 0 && position === 0 ? scene.subtitle : '';
    section.append(renderMedia(item, title, intro));
  });
  if (scene.model) {
    const panel = create('div', 'panel model-panel');
    const model = create('iframe', 'model');
    model.src = scene.model + '?integrado=1';
    model.title = 'Modelo 3D interactivo del local';
    model.loading = 'lazy';
    model.inert = true;
    const toggle = create('button', 'model-toggle', 'Explorar modelo 3D');
    toggle.type = 'button';
    toggle.setAttribute('aria-pressed', 'false');
    function setModelActive(active) {
      model.inert = !active;
      toggle.textContent = active ? 'Volver al scroll' : 'Explorar modelo 3D';
      toggle.setAttribute('aria-pressed', String(active));
    }
    toggle.addEventListener('click', () => setModelActive(model.inert));
    window.addEventListener('message', event => {
      if (event.origin !== location.origin || event.source !== model.contentWindow || event.data !== 'salir-visor-3d') return;
      setModelActive(false);
      toggle.focus({ preventScroll: true });
    });
    const toolbar = create('div', 'model-toolbar');
    const sheet = create('a', 'sheet-link', 'Lámina PDF ↗');
    sheet.href = assets + 'lamina_teenage_60x120.pdf';
    sheet.target = '_blank';
    sheet.rel = 'noopener';
    toolbar.append(toggle, sheet);
    panel.append(toolbar, model);
    section.append(panel);
  }
  project.append(section);
}

const observer = new IntersectionObserver(entries => {
  for (const { target, intersectionRatio } of entries) {
    const state = videoState.get(target);
    state.visible = intersectionRatio >= visibleThreshold;
    syncVideo(target, state);
  }
}, { threshold: visibleThreshold });
for (const video of videoState.keys()) observer.observe(video);

function syncVideos() {
  for (const [video, state] of videoState) syncVideo(video, state);
}
reducedMotion.addEventListener('change', syncVideos);
document.addEventListener('visibilitychange', syncVideos);

if (location.hash) document.getElementById(location.hash.slice(1))?.scrollIntoView();
