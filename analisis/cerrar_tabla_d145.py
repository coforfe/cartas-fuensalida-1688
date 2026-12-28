"""Cierra la tabla v1 del sistema de tres cifras solo con D.145/D.146.
Uso: python3 -I analisis/cerrar_tabla_d145.py . resultados/anclas_d145_5.tsv resultados/alineado_d145_<n>.txt
Regla (fijada antes de mirar D.142): entran todas las anclas (nulos incluidos) y, de los demás grupos, los que el alineado deja con
un solo valor no vacío. Los que salen con valores distintos o vacíos sin ancla se quedan fuera. Escribe analisis/tabla_tres_cifras_v1.tsv."""
import sys, re, collections
from pathlib import Path
R = Path(sys.argv[1]); A = Path(sys.argv[2]); AL = Path(sys.argv[3])
FIJO = {}
for l in open(A, encoding="utf-8"):
    if l.strip() and l[0] != "#": g, _, v = l.rstrip("\n").partition("\t"); FIJO[g] = v.strip()
V = collections.defaultdict(collections.Counter)
for l in open(AL, encoding="utf-8"):
    if l.startswith("## valores"): break
    if l.startswith("#"): continue
    for par in l.split():
        g, s = re.split(r"[=≠]", par, maxsplit=1); V[g][s] += 1
tabla = dict(FIJO); fuera = []
for g in sorted(V, key=lambda x: int(x)):
    if g in FIJO: continue
    vals = [s for s in V[g] if s != "·"]
    if len(V[g]) == 1 and vals: tabla[g] = vals[0]
    else: fuera.append((g, dict(V[g])))
out = ["# Tabla v1 del sistema de tres cifras (FRIAS,C.61), solo de D.145/D.146. Cerrada el 2026-12-28. No se cambia: correcciones en v2.",
       "# grupo<TAB>valor (vacío = nulo)<TAB>origen"]
out += [f"{g}\t{v}\t{'ancla' if g in FIJO else 'alineado'}" for g, v in sorted(tabla.items(), key=lambda t: int(t[0]))]
(R / "analisis/tabla_tres_cifras_v1.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(tabla), "grupos en la tabla;", sum(1 for v in tabla.values() if not v), "nulos;", len(fuera), "fuera:", fuera)
