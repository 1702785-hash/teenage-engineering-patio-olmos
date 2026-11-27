"""Exporta modelo/detalles/detalles.dae a site/assets/modelo.bin para el visor 3D.
Uso (desde herramientas/):  python visor_export.py
Formato: uint32 largo del JSON, JSON, y por grupo: posiciones int16 (mm),
colores RGBA uint8 (uno por triangulo) y aristas int16 (mm)."""
import json, struct
import numpy as np

src = open('rendm.py', encoding='utf-8').read().split('def render')[0]
src = src.replace("if 'glass' in (m.get('name') or ''): a=.3",
                  "nombre=m.get('name') or ''\n        if 'vidrio' in nombre or 'glass' in nombre: a=.22\n"
                  "        if nombre in ('TE_luz_calida','TE_acrilico_retroiluminado'): a=254/255")
exec(src)

T, C = load('../modelo/detalles/detalles.dae')
x, y, z = T[..., 0], T[..., 1], T[..., 2]
grupo = np.full(len(T), 'base', dtype=object)
largo = (x.min(1) > .0) & (x.max(1) < 16)
grupo[(y.max(1) <= 1.90) & (z.max(1) > .65) & largo] = 'izquierdo'
grupo[(y.min(1) >= 5.27) & (z.max(1) > .65) & largo] = 'derecho'
grupo[(x.min(1) >= 14.0) & (z.max(1) > .65)] = 'frente'
grupo[z.min(1) >= 3.30] = 'techo'


def aristas(P):
    n = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0])
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    Q = np.round(P * 1000).astype(int)
    lados = {}
    for i, tri in enumerate(Q):
        v = [tuple(p) for p in tri]
        for a, b in ((0, 1), (1, 2), (2, 0)):
            if v[a] != v[b]:
                lados.setdefault(tuple(sorted((v[a], v[b]))), []).append(n[i])
    out = [k for k, ns in lados.items()
           if len(ns) == 1 or min(abs(ns[0] @ m) for m in ns[1:]) < .9]
    return np.array(out, '<i2').reshape(-1, 3)


meta, blobs = [], []
for g in ('base', 'izquierdo', 'derecho', 'frente', 'techo'):
    m = grupo == g
    orden = np.argsort(-C[m][:, 3], kind='stable')  # opacos primero, vidrios al final
    P, K = T[m][orden], C[m][orden]
    pos = np.round(P * 1000).astype('<i2').tobytes()
    colores = np.round(K * 255).astype(np.uint8).tobytes()
    E = aristas(P[K[:, 3] > .5])
    meta.append({'nombre': g, 'tris': int(m.sum()), 'opacos': int((K[:, 3] > .5).sum()), 'aristas': len(E)})
    blobs += [pos, colores, E.tobytes()]

j = json.dumps(meta).encode()
j += b' ' * (-len(j) % 4)
with open('../site/assets/modelo.bin', 'wb') as f:
    f.write(struct.pack('<I', len(j)) + j)
    for b in blobs:
        f.write(b + b'\0' * (-len(b) % 4))
print(meta)
