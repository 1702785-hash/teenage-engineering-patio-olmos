export const scenes = [
  {
    id: 'inicio', label: 'Marca', title: 'Arquitectura\nque suena', subtitle: 'Un instrumento musical habitable',
    layout: 'cover', media: [['hero.webp', 'Vista conceptual desde el acceso']],
    copy: 'Teenage Engineering reúne música, tecnología y diseño en instrumentos que invitan a experimentar. El proyecto académico lleva esa interacción a un local comercial de Patio Olmos Shopping, Córdoba.',
    extra: [[null, 'Fotografías de instrumentos Teenage Engineering'], [null, 'Video introductorio de marca']],
  },
  {
    id: 'concepto', label: 'Concepto', title: 'Hacer visible\nel sonido', layout: 'rhythm',
    terms: ['Ritmo', 'Repetición', 'Interacción'],
    copy: 'La lógica de un instrumento electrónico se traduce en módulos de exhibición, cambios de nivel y una secuencia de luz. Cada elemento organiza el recorrido y propone una forma de interactuar.',
  },
  {
    id: 'espacio', label: 'Organización espacial', title: 'Espacio en niveles', layout: 'plans',
    terms: ['Acceso a nivel', 'Plataformas', 'Test station'],
    media: [['axonometrica-modelo.webp', 'Axonométrica del modelo'], ['01_planta.png', 'Planta arquitectónica acotada']],
    copy: 'El frente abierto continúa el nivel del shopping. El desnivel existente permite ordenar el local longitudinal en plataformas profundas y habitables, con nichos y columnas a los lados y el área de escucha hacia el fondo.',
    extra: [['local-base.webp', 'Local base · Fachada'], ['02_corte_longitudinal.png', 'Corte longitudinal acotado'], ['03_corte_transversal.png', 'Corte transversal acotado'], ['section.webp', 'Corte longitudinal · Visualización conceptual'], ['layout.webp', 'Planta de la visualización conceptual']],
    links: [['planos_acotados.pdf', 'Planos acotados · PDF']],
  },
  {
    id: 'recorrido', label: 'Experiencia', title: 'Descubrir → Explorar → Crear', layout: 'sequence',
    media: [['detail.webp', 'Descubrir · Nichos de exhibición'], ['plataformas.webp', 'Explorar · Plataformas del modelo'], ['test-station.webp', 'Crear · Modelo de Deep Testing']],
    copy: 'El acceso abierto deja ver los dispositivos. Las plataformas permiten detenerse y explorarlos, mientras la consola y la estación posterior ofrecen instancias de demostración, prueba y creación.',
  },
  {
    id: 'materialidad', label: 'Materialidad y luz', title: 'La luz también\ncompone', layout: 'light',
    terms: ['Policarbonato acanalado', 'Acrílico transparente', 'LED naranja'],
    media: [['visual-frontal.webp', 'Vista frontal conceptual de la consola'], ['consola-modelo.webp', 'Consola central · Vista base']],
    copy: 'La consola central funciona como puesto de DJ, demostración y caja. El policarbonato transparente acanalado rodea la iluminación LED interior y un panel difusor blanco distribuye la luz. Los canales rehundidos del suelo se cubren con acrílico transparente y se retroiluminan en naranja. Grises, blancos y negro forman la base de la paleta industrial.',
    extra: [[null, 'Render frontal con DJ'], [null, 'Detalle constructivo · Canal de piso con LED y acrílico'], [null, 'Detalle constructivo · Policarbonato y panel difusor']],
  },
  {
    id: 'interaccion', label: 'Interacción e identidad', title: 'El usuario\ntoma el control', layout: 'interaction',
    media: [['test-station.webp', 'Deep Testing · Vista del modelo'], [null, 'Vista de la pared de identidad']],
    copy: 'La estación posterior propone una escucha concentrada con tratamiento de aislamiento acústico. La pared de identidad ofrece un punto de interacción y registro fotográfico que prolonga la experiencia después de la visita.',
    extra: [['referencia-escucha.webp', 'Referencia de escucha de la lámina'], [null, 'Render con usuarios interactuando']],
  },
  {
    id: 'galeria', label: 'Cierre', title: 'No diseñamos una tienda para exhibir instrumentos. Diseñamos un espacio que funciona como uno.', layout: 'closing',
    media: [['axo.webp', 'Axonométrica general · Visualización conceptual']],
    copy: 'Proyecto académico de interiorismo comercial en Patio Olmos Shopping, Córdoba, Argentina. Proyecto conceptual sin afiliación con Teenage Engineering.',
    extra: [['sketchup.webp', 'Axonométrica de SketchUp']],
    links: [['lamina_teenage_60x120.pdf', 'Lámina 60 × 120 cm · PDF']],
  },
];
