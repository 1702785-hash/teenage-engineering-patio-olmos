# Capturas y prompts

Vistas del modelo vigente (`../modelo/detalles/SKP_SITIO_detalles.skp`), 2560 x 1440.
Referencias de estilo en `referencias/`. Guardar los resultados en `editadas/`, sin pisar las originales.

## Cómo pedirlo
> Tomá `capturas/NOMBRE.png` como base y `capturas/referencias/render_frente_1.webp` como referencia de materiales y luz. [prompt base] [detalle de la vista]. Guardá el resultado en `capturas/editadas/NOMBRE_v1.png`.

## Prompt base
Render fotorrealista de un local de Teenage Engineering (proyecto académico) en un shopping. Mantener exactamente la geometría, la cámara, las proporciones y la cantidad de elementos de la imagen base; no agregar ni quitar muros, nichos, escalones ni muebles. Muros de microcemento texturado gris cálido, piso cementicio alisado, nichos metálicos con luz cálida y estantes de vidrio, consola de DJ de acrílico naranja retroiluminado con frente liso de borde a borde (sin líneas, divisiones ni logo), dos cabinas de vidrio con marco negro en fila detrás de la consola, cielorraso liso con gargantas de luz y rieles negros con spots. Conservar los textos de marca tal como están escritos.

## Detalle por vista
| Archivo | Agregar al prompt base |
|---|---|
| `01_fachada_exterior` | Vista desde la circulación del shopping, con piso y locales vecinos desenfocados. Cartel iluminado. |
| `02_ingreso_general` | Vista desde el ingreso. Profundidad marcada por la luz de los escalones. |
| `03_vista_inversa` | Desde el fondo hacia el ingreso, con el shopping visible al final. |
| `04_consola_dj` | Primer plano de la consola: frente naranja liso y uniforme, bandejas y mezclador arriba. |
| `05_cabinas_deep_testing` | Dos cabinas acústicas en fila con vidrio, panel acústico, banqueta y luz naranja interior. |
| `06_materialidad` | Detalle de materiales: microcemento, metal, vidrio y franjas naranjas retroiluminadas. |
| `07_axonometrica` | Mantener la proyección axonométrica y el fondo neutro; materiales realistas, sin entorno. |
| `08_lateral_nichos` | Destacar el ritmo de onda de los nichos y los productos exhibidos. |
| `09_panel_de_ondas` | Panel metálico con franjas naranjas retroiluminadas como foco. |
| `10_puerta_escondida` | Puerta al ras del revestimiento, casi invisible: solo una junta fina y una manija pequeña. Sin cartel. |
| `11_deposito` | Depósito del personal, luz neutra y funcional: estantería con cajas, lockers y mesa de trabajo. |

Opcional para ambientar: "con pocas personas probando los equipos".

## Referencias
- `render_frente_1.webp`, `render_frente_2.webp`: renders de Rendair. Sirven para materiales y atmósfera. La geometría que manda es la de las capturas (los renders muestran un diseño anterior: abertura al fondo y consola con divisiones y logo; no copiar esos elementos).
- `video_evento.mp4`: ambiente de evento.

## Planos
En `../planos/` (acotados) y `../herramientas/esc/` (1:50). No editarlos con generación de imágenes: se deforman medidas y textos.
