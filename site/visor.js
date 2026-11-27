// Visor 3D en WebGL puro, sin bibliotecas. Datos: assets/modelo.bin (herramientas/visor_export.py).
(async () => {
  const canvas = document.querySelector('canvas');
  const estado = document.querySelector('#estado');
  const auto = document.querySelector('#auto');
  const dentroDeLanding = window.self !== window.top && new URLSearchParams(location.search).get('integrado') === '1';
  const gl = canvas.getContext('webgl', { antialias: true });
  if (!gl) { estado.textContent = 'Este navegador no puede mostrar el modelo 3D.'; return; }

  function programa(vs, fs) {
    const p = gl.createProgram();
    for (const [tipo, codigo] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) {
      const s = gl.createShader(tipo);
      gl.shaderSource(s, codigo); gl.compileShader(s); gl.attachShader(p, s);
    }
    gl.linkProgram(p);
    return p;
  }
  const caras = programa(
    'attribute vec3 p,n;attribute vec4 c;uniform mat4 m;varying vec3 vn;varying vec4 vc;void main(){vn=n;vc=c;gl_Position=m*vec4(p*.001,1.);}',
    `precision mediump float;varying vec3 vn;varying vec4 vc;uniform float alfa;void main(){
      float luz=abs(dot(normalize(vn),normalize(vec3(.45,-.3,.84))));
      bool emite=vc.a>.99&&vc.a<.999;
      gl_FragColor=vec4(emite?vc.rgb*1.05:vc.rgb*(.58+.42*luz),(vc.a>.5?1.:vc.a)*alfa);}`);
  const lineas = programa(
    'attribute vec3 p;uniform mat4 m;void main(){gl_Position=m*vec4(p*.001,1.);gl_Position.z-=.0004*gl_Position.w;}',
    'precision mediump float;uniform float alfa;void main(){gl_FragColor=vec4(.13,.13,.14,.55*alfa);}');

  let datos;
  try {
    const r = await fetch('assets/modelo.bin');
    if (!r.ok) throw new Error(r.status);
    datos = await r.arrayBuffer();
  } catch (e) { estado.textContent = 'No se pudo cargar el modelo. Recargá la página.'; return; }

  function buffer(array) {
    const b = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, array, gl.STATIC_DRAW);
    return b;
  }
  const largo = new DataView(datos).getUint32(0, true);
  const meta = JSON.parse(new TextDecoder().decode(new Uint8Array(datos, 4, largo)));
  let o = 4 + largo;
  const leer = (Tipo, cantidad) => {
    const a = new Tipo(datos, o, cantidad);
    o += Math.ceil(a.byteLength / 4) * 4;
    return a;
  };
  const grupos = meta.map(({ nombre, tris, opacos, aristas }) => {
    const pos = leer(Int16Array, tris * 9), col = leer(Uint8Array, tris * 4), ari = leer(Int16Array, aristas * 3);
    const nor = new Float32Array(tris * 9), col3 = new Uint8Array(tris * 12);
    for (let t = 0; t < tris; t++) {
      const i = t * 9;
      const a = [pos[i + 3] - pos[i], pos[i + 4] - pos[i + 1], pos[i + 5] - pos[i + 2]];
      const b = [pos[i + 6] - pos[i], pos[i + 7] - pos[i + 1], pos[i + 8] - pos[i + 2]];
      const n = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
      const l = Math.hypot(...n) || 1;
      for (let v = 0; v < 3; v++) {
        nor.set([n[0] / l, n[1] / l, n[2] / l], i + v * 3);
        col3.set(col.subarray(t * 4, t * 4 + 4), t * 12 + v * 4);
      }
    }
    return { nombre, tris, opacos, aristas, pos: buffer(pos), nor: buffer(nor), col: buffer(col3), ari: buffer(ari), alfa: 1, visible: nombre !== 'techo' };
  });
  estado.textContent = dentroDeLanding ? 'Arrastrá para girar · clic y rueda para acercar' : 'Arrastrá para girar · rueda o dos dedos para acercar';

  // camara: gira alrededor del centro del local (eje Z hacia arriba, ingreso en +X)
  const VISTAS = { axo: { giro: .75, alto: .72, zoom: 1 }, planta: { giro: Math.PI / 2, alto: 1.569, zoom: 1 } };
  const centro = [8, 3.6, 1.1];
  const cam = { ...VISTAS.axo };
  let destino = null, reloj = 0, antes = performance.now();
  const reducido = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let animando = !reducido;
  auto.setAttribute('aria-pressed', animando);

  // recorrido continuo: [segundos, vista inicial, capas ocultas, giro por segundo]
  const PI = Math.PI;
  const PASOS = [
    [6, { giro: PI / 2, alto: 1.569 }, ['techo'], 0],                  // planta
    [10, { giro: .55, alto: .62 }, ['techo', 'derecho'], .18],         // axonometrica girando
    [6, { giro: PI / 2, alto: 0 }, ['techo', 'derecho'], 0],           // vista lateral
    [10, { giro: -2.5, alto: .62 }, ['techo', 'izquierdo'], .18],      // axonometrica opuesta
    [6, { giro: -PI / 2, alto: 0 }, ['techo', 'izquierdo'], 0],        // vista del otro muro
    [6, { giro: 0, alto: 0 }, ['techo', 'frente'], 0, .74],            // vista desde el ingreso
    [14, { giro: .75, alto: .78 }, ['techo'], PI * 2 / 14],            // axonometrica, vuelta completa
  ];
  const total = PASOS.reduce((s, p) => s + p[0], 0);
  function capas(ocultas) {
    for (const g of grupos) {
      g.visible = !ocultas.includes(g.nombre);
      document.querySelector(`[data-capa="${g.nombre}"]`)?.setAttribute('aria-pressed', g.visible);
    }
  }
  capas(['techo']);
  if (animando) Object.assign(cam, PASOS[0][1]);
  for (const g of grupos) g.alfa = g.visible ? 1 : 0;

  // al tocar el modelo se detiene; vuelve solo tras 12 s sin uso (salvo que se apague con el boton)
  let espera = 0;
  function parar() {
    animando = false; destino = null; auto.setAttribute('aria-pressed', false);
    clearTimeout(espera);
    if (!reducido) espera = setTimeout(() => { animando = true; reloj = 0; auto.setAttribute('aria-pressed', true); }, 12000);
  }
  auto.onclick = () => { clearTimeout(espera); animando = !animando; destino = null; reloj = 0; auto.setAttribute('aria-pressed', animando); };
  document.querySelectorAll('[data-vista]').forEach(b => b.onclick = () => { parar(); destino = { ...VISTAS[b.dataset.vista] }; });
  document.querySelectorAll('[data-capa]').forEach(b => b.onclick = () => {
    parar();
    const g = grupos.find(x => x.nombre === b.dataset.capa);
    g.visible = !g.visible; b.setAttribute('aria-pressed', g.visible);
  });

  const punteros = new Map();
  canvas.addEventListener('pointerdown', e => { canvas.setPointerCapture(e.pointerId); punteros.set(e.pointerId, [e.clientX, e.clientY]); parar(); });
  for (const t of ['pointerup', 'pointercancel']) canvas.addEventListener(t, e => punteros.delete(e.pointerId));
  const acercar = f => { cam.zoom = Math.min(3.5, Math.max(.5, cam.zoom * f)); };
  canvas.addEventListener('pointermove', e => {
    const a = punteros.get(e.pointerId);
    if (!a) return;
    const otro = [...punteros].find(([id]) => id !== e.pointerId)?.[1];
    if (otro) {
      acercar(Math.hypot(e.clientX - otro[0], e.clientY - otro[1]) / (Math.hypot(a[0] - otro[0], a[1] - otro[1]) || 1));
    } else {
      cam.giro -= (e.clientX - a[0]) * .008;
      cam.alto = Math.min(1.569, Math.max(.08, cam.alto + (e.clientY - a[1]) * .006));
    }
    punteros.set(e.pointerId, [e.clientX, e.clientY]);
  });
  let ultimaRueda = -1000;
  canvas.addEventListener('wheel', e => {
    // dentro de la web la rueda sigue desplazando la pagina hasta que se hace clic en el modelo
    if (dentroDeLanding && !document.body.classList.contains('activo') && !e.ctrlKey) {
      e.preventDefault();
      // una pantalla por gesto: los paneles de la web encajan de a uno
      if (e.timeStamp - ultimaRueda > 250 && e.deltaY) window.parent.scrollBy({ top: Math.sign(e.deltaY) * window.parent.innerHeight, behavior: 'smooth' });
      ultimaRueda = e.timeStamp;
      return;
    }
    e.preventDefault(); parar(); acercar(Math.exp(-e.deltaY * .0012));
  }, { passive: false });

  // dentro de la web: no capturar el desplazamiento de la pagina hasta que lo pidan
  if (window.self !== window.top && !dentroDeLanding) {
    document.body.classList.add('incrustado');
    document.querySelector('#activar').onclick = () => document.body.classList.add('activo');
    document.documentElement.addEventListener('mouseleave', () => document.body.classList.remove('activo'));
  }

  canvas.addEventListener('keydown', event => {
    const { key } = event;
    if (!['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', '+', '=', '-'].includes(key)) return;
    event.preventDefault();
    parar();
    if (key === 'ArrowLeft') cam.giro += .12;
    if (key === 'ArrowRight') cam.giro -= .12;
    if (key === 'ArrowUp') cam.alto = Math.min(1.569, cam.alto + .10);
    if (key === 'ArrowDown') cam.alto = Math.max(.08, cam.alto - .10);
    if (key === '+' || key === '=') acercar(1.1);
    if (key === '-') acercar(1 / 1.1);
  });
  if (dentroDeLanding) {
    canvas.style.touchAction = 'pan-y'; // un dedo en vertical desplaza la pagina
    const activar = si => document.body.classList.toggle('activo', si);
    canvas.addEventListener('pointerdown', () => activar(true));
    document.documentElement.addEventListener('mouseleave', () => activar(false));
    document.addEventListener('keydown', event => { if (event.key === 'Escape') { activar(false); canvas.blur(); } });
    // el recorrido empieza desde el principio cuando el visor aparece en pantalla
    new IntersectionObserver(([e]) => { if (e.isIntersecting) reloj = 0; }, { threshold: .5 }).observe(canvas);
  }

  function matriz() {
    const w = canvas.width, h = canvas.height, asp = w / h;
    const g = cam.giro, a = cam.alto;
    const f = [-Math.cos(a) * Math.cos(g), -Math.cos(a) * Math.sin(g), -Math.sin(a)]; // hacia donde mira
    const r = [-Math.sin(g), Math.cos(g), 0];
    const u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]];
    // encuadre ortografico (axonometria) ajustado a la caja del local
    let mx = 0, my = 0;
    for (let i = 0; i < 8; i++) {
      const d = [(i & 1 ? 8 : -8), (i & 2 ? 2.4 : -2.4), (i & 4 ? 2.4 : -1.5)];
      mx = Math.max(mx, Math.abs(d[0] * r[0] + d[1] * r[1]));
      my = Math.max(my, Math.abs(d[0] * u[0] + d[1] * u[1] + d[2] * u[2]));
    }
    const k = cam.zoom / Math.max(mx / asp * 1.04, my * .98);
    const sx = k / asp, sy = k, sz = 1 / 40;
    const pt = v => -(v[0] * centro[0] + v[1] * centro[1] + v[2] * centro[2]);
    return new Float32Array([
      r[0] * sx, u[0] * sy, f[0] * sz, 0,
      r[1] * sx, u[1] * sy, f[1] * sz, 0,
      r[2] * sx, u[2] * sy, f[2] * sz, 0,
      pt(r) * sx, pt(u) * sy + .04, pt(f) * sz, 1,
    ]);
  }

  function atributo(prog, nombre, buf, n, tipo, normalizar) {
    const i = gl.getAttribLocation(prog, nombre);
    gl.bindBuffer(gl.ARRAY_BUFFER, buf);
    gl.enableVertexAttribArray(i);
    gl.vertexAttribPointer(i, n, tipo, normalizar, 0, 0);
    return i;
  }
  function dibujar(prog, m, fn) {
    gl.useProgram(prog);
    gl.uniformMatrix4fv(gl.getUniformLocation(prog, 'm'), false, m);
    const alfa = gl.getUniformLocation(prog, 'alfa');
    const usados = new Set();
    for (const g of grupos) if (g.alfa > .01) { gl.uniform1f(alfa, g.alfa); fn(g, usados); }
    usados.forEach(i => gl.disableVertexAttribArray(i));
  }
  const solidos = (g, u) => {
    u.add(atributo(caras, 'p', g.pos, 3, gl.SHORT, false));
    u.add(atributo(caras, 'n', g.nor, 3, gl.FLOAT, false));
    u.add(atributo(caras, 'c', g.col, 4, gl.UNSIGNED_BYTE, true));
  };

  function cuadro(ahora) {
    const dt = Math.min(.05, (ahora - antes) / 1000);
    antes = ahora;
    if (animando) {
      reloj = (reloj + dt) % total;
      let t = reloj, paso = PASOS[0];
      for (const p of PASOS) { paso = p; if (t < p[0]) break; t -= p[0]; }
      destino = { giro: paso[1].giro + t * paso[3], alto: paso[1].alto, zoom: paso[4] || 1 };
      capas(paso[2]);
    }
    if (destino) {
      const k = 1 - Math.exp(-dt * 2.2);
      const dg = Math.atan2(Math.sin(destino.giro - cam.giro), Math.cos(destino.giro - cam.giro));
      cam.giro += dg * k; cam.alto += (destino.alto - cam.alto) * k; cam.zoom += (destino.zoom - cam.zoom) * k;
    }
    for (const g of grupos) g.alfa += ((g.visible ? 1 : 0) - g.alfa) * (1 - Math.exp(-dt * 6));

    const dpr = Math.min(devicePixelRatio || 1, 2);
    const w = Math.round(canvas.clientWidth * dpr), h = Math.round(canvas.clientHeight * dpr);
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
    gl.viewport(0, 0, w, h);
    gl.clearColor(.914, .91, .89, 1);
    gl.depthMask(true);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.enable(gl.DEPTH_TEST);
    gl.enable(gl.BLEND);
    gl.blendFuncSeparate(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA, gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    gl.enable(gl.POLYGON_OFFSET_FILL);
    gl.polygonOffset(1, 1);
    const m = matriz();
    dibujar(caras, m, (g, u) => { solidos(g, u); gl.depthMask(g.alfa > .99); gl.drawArrays(gl.TRIANGLES, 0, g.opacos * 3); });
    gl.depthMask(false);
    dibujar(lineas, m, (g, u) => { u.add(atributo(lineas, 'p', g.ari, 3, gl.SHORT, false)); gl.drawArrays(gl.LINES, 0, g.aristas); });
    dibujar(caras, m, (g, u) => { solidos(g, u); gl.drawArrays(gl.TRIANGLES, g.opacos * 3, (g.tris - g.opacos) * 3); });
    requestAnimationFrame(cuadro);
  }
  requestAnimationFrame(cuadro);
})();
