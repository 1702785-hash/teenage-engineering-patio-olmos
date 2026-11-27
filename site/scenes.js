export const scenes = [
  {
    id: 'inicio', title: 'Arquitectura\nque suena', subtitle: 'Teenage Engineering · Patio Olmos',
    media: [['v3/ingreso-rendair.mp4', 'Acercamiento desde el ingreso', 'v3/ingreso-render-v2.jpg']],
  },
  {
    id: 'concepto', title: 'Hacer visible\nel sonido',
    media: [['v3/giro-salon-rendair.mp4', 'Recorrido visual por el salón', 'v3/giro-salon-rendair.jpg']],
  },
  {
    id: 'fachada',
    media: [['v3/fachada-render.jpg', 'Fachada desde el shopping']],
  },
  {
    id: 'recorrido',
    media: [
      ['v3/nichos-render-v2.jpg', 'Nichos de exhibición', null, 'Descubrir'],
      ['v3/vista-inversa-render-v2.jpg', 'Recorrido y plataformas', null, 'Explorar'],
      ['v3/consola-rendair.mp4', 'Consola central de DJ y caja', 'v3/consola-render-v2.jpg', 'Crear'],
    ],
  },
  {
    id: 'materialidad',
    extra: [['v3/consola-detalle-rendair.mp4', 'Acercamiento a la consola y detalles del interior', 'v3/consola-detalle-rendair.jpg']],
    media: [['v3/materialidad-render-v2.jpg', 'Detalle de los equipos y los acabados']],
  },
  {
    id: 'interaccion', title: 'Deep testing',
    media: [
      ['v3/cabinas-render-v2.jpg', 'Cabinas acústicas en fila'],
      ['v3/deep-testing-rendair.mp4', 'Prueba de un instrumento dentro de una cabina', 'v3/cabinas-render-v2.jpg'],
      ['v3/panel-ondas-render-v2.jpg', 'Panel de franjas naranjas'],
    ],
  },
  {
    id: 'servicio',
    media: [['v3/puerta-render.jpg', 'Puerta enrasada del personal'], ['v3/deposito-render.jpg', 'Depósito del personal']],
    extra: [['v3/vista_planta_sector_tecnico.png', 'Planta del depósito y baño']],
  },
  {
    id: 'espacio', model: 'visor.html',
    media: [['01_planta.png', 'Planta arquitectónica acotada']],
    extra: [['02_corte_longitudinal.png', 'Corte longitudinal acotado'], ['03_corte_transversal.png', 'Corte transversal acotado']],
  },
  {
    id: 'galeria', title: 'No diseñamos una tienda para exhibir instrumentos.\nDiseñamos un espacio que funciona como uno.',
    media: [['v3/evento-dj-rendair.mp4', 'Ambientación de evento con DJ y público tocando', 'v3/evento-dj-rendair.jpg']],
  },
];
