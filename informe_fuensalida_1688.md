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
