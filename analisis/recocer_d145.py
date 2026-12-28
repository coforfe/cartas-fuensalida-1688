"""Busca el reparto de la traducción D.146 entre los grupos de D.145 en que cada grupo dé siempre el mismo valor.
Uso: python3 -I analisis/recocer_d145.py . <semilla> [anclas.tsv]
Estado: fronteras b_0=0 <= ... <= b_n = letras, cada grupo toma 0-5 letras. Coste = 6 por cada valor de más de un grupo
+ coste de longitud (2 letras 0; 1 o 3: 1; 4: 2; 5: 3; nulo: 1,5). Recocido simulado con semilla fija. Solo usa este par."""
import re, sys, math, random, collections
from pathlib import Path
R = Path(sys.argv[1]); SEED = int(sys.argv[2]); A = Path(sys.argv[3]) if len(sys.argv) > 3 else None
G = [g.rstrip("?") for l in open(R / "resultados/d145_consenso_v1.txt", encoding="utf-8") if l[0] == "r" for g in l.split()[1:]]
T = open(R / "resultados/d146_traduccion.txt", encoding="utf-8").read()
T = re.sub(r"#.*\n", "", T); T = re.sub(r"\{[^}]*\}", "", T); T = re.sub(r"[\[\]]", "", T)
S = "".join(re.findall(r"[a-zñ]", T.lower())); n, m = len(G), len(S)
FIJO = {}
if A:
    for l in open(A, encoding="utf-8"):
        if l.strip() and l[0] != "#": g, _, v = l.rstrip("\n").partition("\t"); FIJO[g] = v.strip()
LC = {0: 1.5, 1: 1, 2: 0, 3: 1, 4: 2, 5: 3}; W = 6.0; FX = 50.0
rng = random.Random(SEED)
b = [round(i * m / n) for i in range(n + 1)]
def seg(i): return S[b[i]:b[i+1]]
V = collections.defaultdict(collections.Counter)
for i in range(n): V[G[i]][seg(i)] += 1
def cg(g):  # coste de consistencia de un grupo
    c = W * (len(V[g]) - 1)
    if g in FIJO: c += FX * sum(k for s, k in V[g].items() if s != FIJO[g])
    return c
def cl(i): L = b[i+1] - b[i]; return LC.get(L, 99)
cost = sum(cg(g) for g in V) + sum(cl(i) for i in range(n))
best = (cost, b[:]); temp = 4.0; pasos = 400000
for t in range(pasos):
    temp = 4.0 * (1 - t / pasos) + 0.02
    i = rng.randrange(1, n); d = rng.choice((-1, 1, -2, 2))
    nb = b[i] + d
    if nb < b[i-1] or nb > b[i+1] or nb - b[i-1] > 5 or b[i+1] - nb > 5: continue
    gs = {G[i-1], G[i]}
    antes = sum(cg(g) for g in gs) + cl(i-1) + cl(i)
    V[G[i-1]][seg(i-1)] -= 1; V[G[i]][seg(i)] -= 1
    for g, s in ((G[i-1], seg(i-1)), (G[i], seg(i))):
        if V[g][s] == 0: del V[g][s]
    old = b[i]; b[i] = nb
    V[G[i-1]][seg(i-1)] += 1; V[G[i]][seg(i)] += 1
    despues = sum(cg(g) for g in gs) + cl(i-1) + cl(i)
    delta = despues - antes
    if delta <= 0 or rng.random() < math.exp(-delta / temp):
        cost += delta
        if cost < best[0]: best = (cost, b[:])
    else:
        V[G[i-1]][seg(i-1)] -= 1; V[G[i]][seg(i)] -= 1
        for g, s in ((G[i-1], seg(i-1)), (G[i], seg(i))):
            if V[g][s] == 0: del V[g][s]
        b[i] = old; V[G[i-1]][seg(i-1)] += 1; V[G[i]][seg(i)] += 1
b = best[1]
V = collections.defaultdict(collections.Counter)
for i in range(n): V[G[i]][seg(i) or "·"] += 1
incons = sorted(g for g in V if len(V[g]) > 1)
out = [f"# semilla {SEED}; coste {best[0]:.1f}; grupos con más de un valor: {len(incons)} de {len(V)}; anclas {len(FIJO)}"]
out += [" ".join(f"{G[i]}={seg(i) or '·'}" for i in range(k, min(n, k+12))) for k in range(0, n, 12)]
out += ["## repetidos"] + [f"{'!' if len(V[g])>1 else ' '} {g}\t" + ", ".join(f"{s}×{c}" for s, c in V[g].most_common()) for g in sorted(V, key=lambda x: -sum(V[x].values())) if sum(V[g].values()) > 1]
(R / f"resultados/recocido_d145_s{SEED}.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
