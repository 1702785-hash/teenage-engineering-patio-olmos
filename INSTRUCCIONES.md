# Teenage Engineering · Edición y publicación

Web del proyecto en [Cloudflare Pages](https://teenageengineering.pages.dev/).

## Vista previa

Desde la raíz del repositorio, ejecutá:

```powershell
python -m http.server 8791 --bind 127.0.0.1 --directory site
```

- [Presentación](http://127.0.0.1:8791/?modo=presentacion). También se abre con el botón **Presentar** desde exploración. Usá las flechas o la barra espaciadora para avanzar, o tocá/deslizá sobre la escena. A activa o pausa el avance automático, F alterna pantalla completa y Esc sale.
- [Exploración](http://127.0.0.1:8791/?modo=exploracion). El índice lleva a cada sección. Tocá o hacé clic en una imagen para ampliarla.
- El QR de exploración lleva a la URL pública. El QR impreso anterior lleva a la raíz, que también abre exploración.

## Editar escenas

- `site/pitch-scenes.js` contiene los títulos, las frases, los medios y la duración de las nueve escenas. Los medios se resuelven desde `site/assets/v3/`. Los planos y la axonométrica se muestran completos.
- `site/scenes.js` contiene la memoria, las galerías y los enlaces de exploración. Cada visual se escribe como `['archivo.webp', 'Epígrafe descriptivo']`. Para completar un recurso pendiente, reemplazá el `null` por su archivo.
- Copiá cada recurso web dentro de `site/assets/` y mantenelo por debajo de 25 MB. Usá MP4 H.264 a 1080p para videos de presentación. El video de evento está identificado como referencia del diseño anterior.
- Si actualizás los planos o la lámina en el repositorio, actualizá también las copias publicables de `site/assets/`.

## Publicar desde main

Revisá ambas vistas por HTTP. Con `main` actualizado y los cambios aprobados, ejecutá:

```powershell
powershell -ExecutionPolicy Bypass -File .\publicar.ps1
```

El script sube `site/` al proyecto Cloudflare Pages `teenageengineering`. Si Cloudflare pide iniciar sesión, usá `npx.cmd wrangler@4 login`.
