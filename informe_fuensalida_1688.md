# Cartas cifradas de Carlos II al conde de Fuensalida (1690): informe de trabajo

## Qué hay (comprobado en las fotos, 2026-12-28)

PARES 3962173 (AHNOB FRIAS,C.61,D.137-162) guarda cartas reales de octubre a diciembre de **1690** (no 1688, como dice el catálogo),
cada una en cifra, con cubierta y, casi siempre, traducción. Cyphersolver trabaja el sistema principal (ficha `fuensalida1688`,
clave K5, no validada). Aquí se estudia el **segundo sistema: solo grupos de tres cifras** (algunos de una o dos), que Cyphersolver
deja sin tratar porque cree que no tiene traducción.

| Carta | Imágenes | Fecha | Traducción | Asunto (cubierta) |
|:---:|:---:|:---:|:---:|:---|
| D.139 | 005-006 | 9-XI-1690 | no encontrada | «Tocante a Barberas y religionarios» |
| D.140 | 008 | 9-XI-1690 | no encontrada | «Avisando el recibo de dos cartas de 25 de sept. tocante al viaje que V.E. hizo al Piemonte…» |
| D.142 | 014-015 | 9-XI-1690 | D.143 (017-018), inferido por la cubierta | «Tocante al pan de munición y alojamiento de las tropas imperiales que están en el Piemonte» |
| D.145 | 021 | 9-XI-1690 | D.146 (024), comprobado: empiezan igual en claro | la derecha cedida a los imperiales |

## Plan (escrito antes de alinear nada)

1. Dos copias a ciegas de D.145 (lectores A y B, subagentes) y versión de consenso.
2. Tabla del sistema de tres cifras **solo con D.145/D.146**.
3. Prueba 1, con predicción sellada: la tabla cerrada, sin tocar, en **D.142**, comparada con D.143. D.142 queda apartada.
   - Nota honesta: el 2026-12-28 se vieron en la foto los cuatro primeros renglones de D.142 (al buscar su sello), sin alinearlos
     con nada. La traducción D.143 se leyó entera para identificarla.
4. Si pasa: lectura de D.139 y D.140, que no tienen traducción.

## Tabla de D.145 con su traducción: estado (2026-12-28, noche; edición, sin prueba todavía)

- **Copias:** dos lectores a ciegas (`resultados/d145_copia_A.txt`, `_B.txt`), 232-233 grupos, casi idénticas. Consenso en
  `resultados/d145_consenso_v1.txt`: 233 grupos, 133 distintos; la traducción tiene 96 palabras y 483 letras (unas 2 letras por grupo).
- **Herramientas:** `analisis/alinear_d145.py` (alineado directo con anclas blandas) y `analisis/recocer_d145.py` (recocido; no sirve
  solo: vuelve nulos los grupos frecuentes para ahorrar coste). Anclas en `resultados/anclas_d145_<n>.tsv`.
- **Lo que parece firme (inferido de repeticiones en su sitio):**
  - *confianza* = 477 371 415 750 dos veces, y en la primera con 382 en medio → 382 es nulo;
  - *alternativa* = 453 708 512 768 25 y 405 498 512 768 25 (homófonos de *al* y *ter*); 4 y 305 parecen nulos;
  - 563 = *la* (cinco veces, en el sitio de *la*); 519 = *de*; 834 = *que* (en *duque* y *que hicieren*);
  - **393 = *imperial***, código de palabra, y 190 = *es* (plural en *imperiales* dos veces, y *vu-es-tra* = 148 190 12);
  - 10 = *ci*/*cia* (*de-ci-ros*, *prin-ci-pe*, *contingen-cia*, *pruden-cia*);
  - *de el duque ni mo-ver* = 947 649 549 834 [570] 652 273 815; *como lo fio de* = 697 763 371 812 519.
- **Dudoso:** el principio («a haver cedido la derecha a los»: 911 sale en dos sitios incompatibles), «las mias en las marchas que
  hicieren los accidentes», y «sin manifestar esta orden». La traducción puede no ser palabra por palabra.
- **Sistema (inferido):** sílabas con homófonos, códigos de palabra (como *imperial*), un signo de plural y nulos frecuentes.
  No es la clave K5 de Cyphersolver (306, que en K5 es *Saboya*, sale aquí donde no va *Saboya*).
- Siguiente: cerrar la tabla con lo firme, sellar la predicción y probarla en D.142 frente a D.143.

## Prueba 1 · La tabla v1 en la carta apartada D.142 (preparada el 2026-12-28)

- **Scripts:** `analisis/cerrar_tabla_d145.py` (cierra la tabla v1 con `resultados/anclas_d145_5.tsv` y `resultados/alineado_d145_5.txt`),
  `analisis/prueba_tabla_d142.py`
- **Semilla:** 20288201
- **Orden:** `python3 -I analisis/prueba_tabla_d142.py . calibrar`, y después `... comprobar`
- **Resultados:** `resultados/prueba1_calibrar.json`, `resultados/prueba1_comprobar.json`
- **Predicción sellada:** `resultados/prueba1_prediccion.json` (commit 5572c33; registrada en `resultados/PREDICCIONES_SELLADAS.tsv`, 0354578).
  Entró en el mismo commit que el script y la tabla, no en uno propio; en ese momento no existía ninguna copia de D.142.

**Antes de mirar.** Tabla v1: 101 grupos (3 nulos), sacada solo de D.145/D.146; cubre el 69,5 % de los grupos de D.145. Calibración:
sobre su propio par, precisión 0,976 (optimista); tablas barajadas, 0,532 como mucho; leída contra una traducción equivocada (D.143),
0,646 (contra un texto largo, cualquier castellano coincide bastante). P1: precisión en D.142 ≥ máximo de 1.000 barajadas + 0,10.
P2: precisión ≥ 0,80. Pasa si se cumplen las dos.

**Copia de D.142.** Dos lectores a ciegas (`resultados/d142_copia_A.txt`, `_B.txt`): 38 renglones y 395-396 grupos; los dos vieron que la
página derecha de la imagen 15 lleva seis renglones (el encargo decía, por error, que estaba en blanco). Consenso mecánico
(`analisis/consenso_copias.py`, regla fijada antes de leer nada): 395 grupos, 374 iguales sin duda, 19 con «?».
La fecha de la cifra se lee «a 2 de Nov.re 1690» (lector B; NO VERIFICADO); la traducción D.143 dice 9 de noviembre.

**Cambio en el script al comprobar.** `grupos()` solo leía renglones «r»; D.142 tiene también renglones «v». Se cambió `l[0] == "r"` por
`l[0] in "rv"`, nada más (diferencia frente a `resultados/prueba1_al_registrar.py.txt`). La medida y los controles no cambian.

**Resultado.** La tabla cubre el 22,8 % de los grupos de D.142 (40 de sus 199 números distintos); lee 194 letras. Precisión 0,804;
barajadas: p99 0,818, máximo 0,886. **P1 no se cumple** (hacía falta 0,986); P2 sí, por poco (0,804 ≥ 0,80). **La prueba no pasa.**
La lectura es una ristra sin sentido.

**Límite.** La medida era floja: con una lectura corta frente a una traducción larga, cualquier tabla barajada coincide mucho (la
calibración se hizo contra D.146, más corta, y no lo previó). Pero la causa de fondo es otra: este sistema tiene cientos de números
y una carta de 233 grupos no repite bastantes. **Con una sola carta no se saca una tabla que lea otra.**

## Búsqueda de más pares del sistema de tres cifras (2026-12-29)

- **Catálogo de PARES, Archivo de Frías (unidades 3962130-3962195):** solo dos unidades se describen como cifradas: D.106-136
  (3962172, 1688) y D.137-162 (3962173, 1690, la nuestra). El buscador general de PARES («cifradas Saboya», «cifradas Milán»,
  «Fuensalida cifrada»…) no da otras de estos años con este destinatario.
- **D.106-136, descargada (69 imágenes, `datos/raw/pares_3962172/`):** comprobado en las fotos que sus cartas cifradas usan el **sistema
  principal** (números de una y dos cifras, pares de letras y signos con raya), no el de tres cifras. Cyphersolver ya la tiene en su ficha.
- **Otras unidades de 1688-1690 miradas en el visor, sin descargar** (FRIAS,C.60, cartas al gobernador): en claro.
- **Resultado:** no hemos encontrado ninguna otra carta de tres cifras con traducción en PARES. Con D.145 y D.142 (dos pares, 628 grupos,
  más de 300 números distintos) y sin una tercera para probar, **el sistema de tres cifras no se puede leer con estos datos.**
  D.139 y D.140 quedan sin leer. Podría haber más en el Archivo General de Simancas (Estado, Milán y Saboya, 1690), que no está
  digitalizado en PARES (NO VERIFICADO).
