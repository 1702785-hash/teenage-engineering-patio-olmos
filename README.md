# Teenage Engineering · Arquitectura que suena

Proyecto **académico y conceptual** de interiorismo comercial (Patio Olmos, Córdoba). No es una tienda oficial ni está afiliado a Teenage Engineering. Marcas y fotografías pertenecen a sus titulares.

Web: https://teenageengineering.pages.dev/

| Carpeta | Contenido |
|---|---|
| `site/` | Sitio web publicado en Cloudflare Pages |
| `modelo/` | Modelos Collada exportados de SketchUp |
| `planos/` | Planta y cortes acotados |
| `vistas/` | Vistas base para renderizar |
| `lamina/` | Lámina 60 x 120 cm |
| `fuentes-lamina/` | PDF de la cátedra y del grupo que usa la lámina |
| `modelo/detalles/` | Modelo SketchUp 2023 con los detalles del diseño, su export Collada, el script Ruby y vistas |
| `herramientas/` | Scripts de Python que generan planos, vistas y lámina (se ejecutan desde esa carpeta; requieren numpy, pillow, pymupdf y fuentes de Windows) |

Los PDF de la cátedra y del grupo están en `fuentes-lamina/`; los recortes que usa la lámina, en `herramientas/lam_img/`. Los scripts no se probaron desde un clon.

Instrucciones para editar y publicar la web: `INSTRUCCIONES.md`.

Diseño vigente: `modelo/detalles/`. Sus planos se generan con `herramientas/esc3.py` y `cotas3.py`; Las vistas base vigentes están en `capturas/`; la carpeta `vistas/` es de una versión anterior.

Versión 3 del diseño: consola de frente liso, cabinas en fila, puerta escondida, depósito y baño del personal.
