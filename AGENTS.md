# Instrucciones para agentes

Proyecto académico conceptual (no oficial) de un local Teenage Engineering. Repositorio PÚBLICO: no agregar claves ni datos personales.

- Capturas y prompts de render: `capturas/PROMPTS.md`.
- No sobrescribir las capturas originales; guardar en `capturas/editadas/`.
- Diseño vigente: `modelo/detalles/`. Resumen de carpetas: `README.md`.
- No publicar la web (`publicar.ps1`) sin pedido explícito.

## Visor 3D (conservar siempre)

- Archivos: `site/visor.html`, `site/visor.js`, `site/assets/modelo.bin` y `herramientas/visor_export.py`.
- Está integrado en la sección `espacio`: `model: 'visor.html'` en `site/scenes.js`, el bloque `scene.model` en `site/presentation.js` y la regla `.model` en `site/presentation.css`.
- No borrarlo ni reemplazarlo al rediseñar la web; si cambia la estructura, volver a integrarlo.
- Antes de trabajar: `git fetch` y partir de `origin/main`. No usar `push --force`.
- Antes de cada commit o publicación de la web: `python herramientas/verificar_visor.py` debe terminar en OK.
- Si cambia el modelo, regenerar con `python visor_export.py` desde `herramientas/`.
