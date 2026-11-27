export const scenes = [
  {
    id: 'inicio', label: 'Marca', title: 'Arquitectura\nque suena', subtitle: 'Un instrumento musical habitable',
    layout: 'cover', media: [['v3/ingreso-rendair.mp4', 'Acercamiento desde el ingreso', 'v3/ingreso-render-v2.jpg']],
    copy: 'Teenage Engineering reúne música, tecnología y diseño en instrumentos que invitan a experimentar. El proyecto académico lleva esa interacción a un local comercial de Patio Olmos Shopping, Córdoba.',
  },
  {
    id: 'concepto', label: 'Concepto', title: 'Hacer visible\nel sonido', layout: 'rhythm',
    media: [['v3/giro-salon-rendair.mp4', 'Recorrido visual por el salón', 'v3/giro-salon-rendair.jpg']],
    terms: ['Ritmo', 'Repetición', 'Interacción'],
    copy: 'La lógica de un instrumento electrónico se traduce en módulos de exhibición, cambios de nivel y una secuencia de luz. Cada elemento organiza el recorrido y propone una forma de interactuar.',
  },
  {
    id: 'fachada', label: 'Fachada e ingreso', title: 'Del shopping al local', layout: 'sequence',
    media: [['v3/fachada-render.jpg', 'Fachada desde el shopping'], ['v3/ingreso-render-v2.jpg', 'Ingreso y secuencia de niveles']],
    copy: 'La fachada abierta prolonga la circulación del shopping. La luz rasante de los escalones guía el recorrido hacia el interior.',
  },
  {
    id: 'recorrido', label: 'Experiencia', title: 'Descubrir → Explorar → Crear', layout: 'sequence',
    media: [['v3/nichos-render-v2.jpg', 'Descubrir · Nichos de exhibición'], ['v3/vista-inversa-render-v2.jpg', 'Explorar · Recorrido y plataformas'], ['v3/cabinas-render-v2.jpg', 'Crear · Cabinas de Deep Testing']],
    copy: 'El acceso abierto deja ver los dispositivos. Las plataformas permiten detenerse y explorarlos, mientras la consola y la estación posterior ofrecen instancias de demostración, prueba y creación.',
  },
  {
    id: 'materialidad', label: 'Materialidad y luz', title: 'La luz también\ncompone', layout: 'light',
    terms: ['Acrílico naranja', 'Acrílico transparente', 'LED naranja'],
    extra: [['v3/consola-detalle-rendair.mp4', 'Acercamiento a la consola y detalles del interior', 'v3/consola-detalle-rendair.jpg']],
    media: [['v3/consola-rendair.mp4', 'Consola central de DJ y caja', 'v3/consola-render-v2.jpg'], ['v3/materialidad-render-v2.jpg', 'Detalle de los equipos y los acabados']],
    copy: 'La consola central funciona como puesto de DJ, demostración y caja. El frente liso de acrílico naranja se retroilumina con LED. Los canales rehundidos del suelo se cubren con acrílico transparente y se retroiluminan en naranja. Grises, blancos y negro forman la base de la paleta industrial.',
  },
  {
    id: 'interaccion', label: 'Interacción e identidad', title: 'El usuario\ntoma el control', layout: 'interaction',
    media: [['v3/deep-testing-rendair.mp4', 'Prueba de un instrumento dentro de una cabina', 'v3/cabinas-render-v2.jpg'], ['v3/panel-ondas-render-v2.jpg', 'Panel de franjas naranjas']],
    copy: 'Las dos cabinas en fila proponen una escucha concentrada con tratamiento de aislamiento acústico. La pared de identidad ofrece un punto de interacción y registro fotográfico que prolonga la experiencia después de la visita.',
  },
  {
    id: 'servicio', label: 'Sector del personal', title: 'Detrás del revestimiento', layout: 'sequence',
    media: [['v3/puerta-render.jpg', 'Puerta enrasada del personal'], ['v3/deposito-render.jpg', 'Depósito del personal']],
    copy: 'Una puerta al ras del muro conecta el salón con el depósito y el baño del personal.',
    extra: [['v3/vista_planta_sector_tecnico.png', 'Planta del depósito y baño']],
  },
  {
    id: 'espacio', label: 'Organización espacial', title: 'Espacio en niveles', layout: 'plans', model: 'visor.html',
    terms: ['Acceso a nivel', 'Plataformas', 'Test station'],
    media: [['v3/axonometrica-completa.png', 'Axonométrica general del proyecto', 'v3/axonometrica-animada.gif'], ['01_planta.png', 'Planta arquitectónica acotada']],
    copy: 'El frente abierto continúa el nivel del shopping. El desnivel existente permite ordenar el local longitudinal en plataformas profundas y habitables, con nichos y columnas a los lados y el área de escucha hacia el fondo.',
    extra: [['02_corte_longitudinal.png', 'Corte longitudinal acotado'], ['03_corte_transversal.png', 'Corte transversal acotado']],
    links: [['planos_acotados.pdf', 'Planos acotados · PDF'], ['../visor.html', 'Modelo 3D a pantalla completa']],
  },
  {
    id: 'galeria', label: 'Cierre', title: 'No diseñamos una tienda para exhibir instrumentos. Diseñamos un espacio que funciona como uno.', layout: 'closing',
    media: [['v3/evento-dj-rendair.mp4', 'Ambientación de evento con DJ y público tocando', 'v3/evento-dj-rendair.jpg']],
    copy: 'Proyecto académico de interiorismo comercial en Patio Olmos Shopping, Córdoba, Argentina. Proyecto conceptual sin afiliación con Teenage Engineering.',
    links: [['lamina_teenage_60x120.pdf', 'Lámina 60 × 120 cm · PDF']],
  },
];
