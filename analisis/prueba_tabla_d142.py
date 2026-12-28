"""Prueba 1: la tabla v1 del sistema de tres cifras (sacada solo de D.145/D.146), sin cambios, en la carta apartada D.142.
Uso: python3 -I analisis/prueba_tabla_d142.py . calibrar|comprobar
calibrar: solo D.145 (con su traducción D.146 = control positivo optimista, y con D.143 = traducción equivocada, control negativo).
comprobar: D.142 (resultados/d142_consenso_v1.txt) frente a su traducción D.143 (resultados/d143_traduccion.txt).
Medidas: precisión = LCS(lectura, traducción) / letras leídas; recuerdo = LCS / letras de la traducción. Control: 1.000 tablas con
los valores no nulos barajados entre los mismos grupos (semilla fija)."""
import re, sys, json, random
from pathlib import Path
R = Path(sys.argv[1]); FASE = sys.argv[2]; SEED = 20288201
TAB = {}
for l in open(R / "analisis/tabla_tres_cifras_v1.tsv", encoding="utf-8"):
    if l[0] != "#": g, v, _ = l.rstrip("\n").split("\t"); TAB[g] = v
def grupos(f): return [g.rstrip("?").split("|")[0] for l in open(R / "resultados" / f, encoding="utf-8") if l[0] in "rv" for g in l.split()[1:]]  # «v»: añadido al comprobar (D.142 tiene renglones v; D.145 no)
def letras(f):
    T = open(R / "resultados" / f, encoding="utf-8").read()
    T = re.sub(r"#.*\n", "", T); T = re.sub(r"\{[^}]*\}", "", T); T = re.sub(r"[\[\]]", "", T)
    return "".join(re.findall(r"[a-zñ]", T.lower()))
def leer(G, V): return "".join(V.get(g, "") for g in G)
def lcs(a, b):
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0]
        for j, y in enumerate(b): cur.append(prev[j] + 1 if x == y else max(prev[j + 1], cur[j]))
        prev = cur
    return prev[-1]
def medir(G, T, V):
    s = leer(G, V); k = lcs(s, T); return dict(leidas=len(s), precision=round(k / max(1, len(s)), 3), recuerdo=round(k / len(T), 3))
def controles(G, T, n=1000):
    rng = random.Random(SEED); ks = sorted(g for g in TAB if TAB[g]); vs = [TAB[g] for g in ks]; P = []
    for _ in range(n):
        rng.shuffle(vs); V = dict(TAB); V.update(zip(ks, vs)); P.append(medir(G, T, V))
    pr = sorted(p["precision"] for p in P); rc = sorted(p["recuerdo"] for p in P)
    return dict(precision_p99=pr[int(0.99 * n) - 1], precision_max=pr[-1], recuerdo_p99=rc[int(0.99 * n) - 1], recuerdo_max=rc[-1])
if FASE == "calibrar":
    G = grupos("d145_consenso_v1.txt")
    res = dict(fase=FASE, cubiertos=round(sum(g in TAB for g in G) / len(G), 3),
               positivo_D146=medir(G, letras("d146_traduccion.txt"), TAB), barajadas_D146=controles(G, letras("d146_traduccion.txt"), 200),
               negativo_D143=medir(G, letras("d143_traduccion.txt"), TAB))
else:
    G = grupos("d142_consenso_v1.txt"); T = letras("d143_traduccion.txt")
    res = dict(fase=FASE, grupos=len(G), cubiertos=round(sum(g in TAB for g in G) / len(G), 3), lectura=leer(G, TAB),
               medida=medir(G, T, TAB), barajadas=controles(G, T))
(R / f"resultados/prueba1_{FASE}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(json.dumps({k: v for k, v in res.items() if k != "lectura"}, ensure_ascii=False))
