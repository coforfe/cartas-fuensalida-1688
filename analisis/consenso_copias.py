"""Consenso mecánico de dos copias a ciegas (regla fijada antes de leer nada con la tabla).
Uso: python3 -I analisis/consenso_copias.py . <copia_A> <copia_B> <salida>
Por renglón, emparejando grupos con difflib: iguales -> ese; distintos pero uno está entre las opciones del otro (a|b) -> el común;
si no, el de A con «?»; grupo que solo trae un lector -> fuera (se anota). Quita «?» de los grupos en que coinciden los dos."""
import sys, difflib
from pathlib import Path
R = Path(sys.argv[1])
def carga(f):
    d = {}
    for l in open(R / "resultados" / f, encoding="utf-8"):
        if l[0] in "rv": k, *g = l.split(); d[k] = g
    return d
A, B = carga(sys.argv[2]), carga(sys.argv[3])
opc = lambda g: set(g.rstrip("?").split("|"))
out = [f"# Consenso mecánico de {sys.argv[2]} y {sys.argv[3]} (analisis/consenso_copias.py). «?» = los lectores no coinciden."]
n = igual = 0; notas = []
for k in A:
    a, b = A[k], B.get(k, [])
    sa = [g.rstrip("?").split("|")[0] for g in a]; sb = [g.rstrip("?").split("|")[0] for g in b]
    res = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, sa, sb, autojunk=False).get_opcodes():
        if op == "equal":
            for i in range(i1, i2):
                if opc(a[i]) == opc(b[j1 + i - i1]) and "|" not in a[i]: res.append(a[i].rstrip("?") + ("?" if a[i].endswith("?") and b[j1+i-i1].endswith("?") else "")); igual += 1
                else: res.append(sa[i] + "?")
        elif op == "replace" and i2 - i1 == j2 - j1:
            for i in range(i1, i2):
                x, y = a[i], b[j1 + i - i1]; c = sorted(opc(x) & opc(y))
                res.append(c[0] + ("?" if len(c) > 1 else "") if c else sa[i] + "?")
        else:
            notas.append(f"{k}: A {' '.join(a[i1:i2]) or '-'} / B {' '.join(b[j1:j2]) or '-'}")
            res += [g.rstrip("?").split("|")[0] + "?" for g in a[i1:i2]] if i2 - i1 > j2 - j1 and False else []
    n += len(res); out.append(f"{k} " + " ".join(res))
out.insert(1, f"# {n} grupos; {igual} iguales en las dos copias sin duda. Fuera por estar en una sola copia: " + ("; ".join(notas) or "ninguno"))
(R / "resultados" / sys.argv[4]).write_text("\n".join(out) + "\n", encoding="utf-8"); print(out[1])
