"""Alinea la cifra de tres cifras D.145 con su traducción D.146 (solo este par; D.142 no se toca).
Uso: python3 -I analisis/alinear_d145.py . [anclas.tsv]
Programación dinámica: cada grupo toma de 0 a 5 letras de la traducción; un grupo con valor fijado (anclas) debe dar
exactamente ese valor. Coste: 2 letras 0; 1 o 3 letras 1; 4 letras 2; 5 letras 3; 0 letras (nulo) 2.
Las anclas son blandas: romper una cuesta BLANDA = 8 (se marca con ≠ en la salida).
Escribe resultados/alineado_d145_<n>.txt con la pareja grupo -> letras y la tabla de valores por grupo (con conflictos)."""
import re, sys, collections
from pathlib import Path
R = Path(sys.argv[1]); A = Path(sys.argv[2]) if len(sys.argv) > 2 else None
G = [g.rstrip("?") for l in open(R / "resultados/d145_consenso_v1.txt", encoding="utf-8") if l[0] == "r" for g in l.split()[1:]]
T = open(R / "resultados/d146_traduccion.txt", encoding="utf-8").read()
T = re.sub(r"#.*\n", "", T); T = re.sub(r"\{[^}]*\}", "", T); T = re.sub(r"[\[\]]", "", T)
S = "".join(re.findall(r"[a-zñ]", T.lower()))
FIJO = {}
if A:
    for l in open(A, encoding="utf-8"):
        if l.strip() and l[0] != "#":
            g, _, v = l.rstrip("\n").partition("\t"); FIJO[g] = v.strip()
COSTE = {0: 2, 1: 1, 2: 0, 3: 1, 4: 2, 5: 3}
BLANDA = 8  # coste de no cumplir un ancla
INF = 10**9; n, m = len(G), len(S)
D = [[INF] * (m + 1) for _ in range(n + 1)]; P = [[None] * (m + 1) for _ in range(n + 1)]; D[0][0] = 0
for i in range(n):
    g = G[i]
    for j in range(m + 1):
        if D[i][j] == INF: continue
        if g in FIJO:
            v = FIJO[g]
            if S.startswith(v, j) and D[i][j] < D[i+1][j+len(v)]: D[i+1][j+len(v)] = D[i][j]; P[i+1][j+len(v)] = j
            for k, c in COSTE.items():  # ancla blanda: se puede romper pagando BLANDA
                if j + k <= m and S[j:j+k] != v and D[i][j] + c + BLANDA < D[i+1][j+k]: D[i+1][j+k] = D[i][j] + c + BLANDA; P[i+1][j+k] = j
            continue
        for k, c in COSTE.items():
            if j + k <= m and D[i][j] + c < D[i+1][j+k]: D[i+1][j+k] = D[i][j] + c; P[i+1][j+k] = j
if D[n][m] == INF: sys.exit("sin alineado posible con estas anclas")
par = []; j = m
for i in range(n, 0, -1):
    pj = P[i][j]; par.append((G[i-1], S[pj:j])); j = pj
par.reverse()
V = collections.defaultdict(collections.Counter)
for g, s in par: V[g][s or "·"] += 1
out = [f"# coste {D[n][m]}; {n} grupos; {m} letras; anclas {len(FIJO)}", "## grupo a grupo"]
out += [" ".join(f"{g}{'≠' if g in FIJO and s != FIJO[g] else '='}{s or '·'}" for g, s in par[k:k+12]) for k in range(0, n, 12)]
out += ["## valores por grupo (los que salen distintos, marcados !)"]
for g in sorted(V, key=lambda x: (-sum(V[x].values()), x)):
    out.append(f"{'!' if len(V[g]) > 1 else ' '} {g}\t" + ", ".join(f"{s}×{c}" for s, c in V[g].most_common()))
k = 1
while (R / f"resultados/alineado_d145_{k}.txt").exists(): k += 1
(R / f"resultados/alineado_d145_{k}.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out[:24])); print("->", f"alineado_d145_{k}.txt")
