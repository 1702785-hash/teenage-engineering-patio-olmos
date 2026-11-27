"""Falla si falta alguna parte del visor 3D en la web."""
import pathlib, sys

raiz = pathlib.Path(__file__).resolve().parent.parent / 'site'
faltan = [f for f in ('visor.html', 'visor.js', 'assets/modelo.bin') if not (raiz / f).is_file()]
for archivo, texto in (('scenes.js', "model: 'visor.html'"), ('presentation.js', 'scene.model'),
                       ('presentation.css', '.model {')):
    if texto not in (raiz / archivo).read_text(encoding='utf-8-sig'):
        faltan.append(f'{archivo}: {texto}')
if faltan:
    sys.exit('FALTA EL VISOR 3D -> ' + ', '.join(faltan))
print('OK: visor 3D presente')
