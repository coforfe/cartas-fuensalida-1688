# Las cartas de tres cifras de Carlos II al conde de Fuensalida, 1690

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1690).**

> **Estado: resultado negativo. No se ha podido leer el sistema de tres cifras.** Hay dos cartas con su traducción de la época, pero
> la tabla sacada de una no lee la otra. No hemos encontrado una tercera en PARES. Lo que sí queda: las dos cartas con su traducción,
> copiadas a ciegas por dos lectores, para quien quiera seguir.

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Lo que sabemos](#lo-que-sabemos) · [La clave](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo) · [Créditos](#créditos-y-licencias)

## Resumen ejecutivo

*Última actualización: 29 de diciembre de 2026.*

En noviembre de 1690 Carlos II escribió al conde de Fuensalida, gobernador de Milán, sobre la guerra en el Piamonte: las tropas
imperiales, el duque de Saboya, el pan de munición. Las cartas se conservan en el Archivo Histórico de la Nobleza (FRIAS,C.61,D.137-162)
y PARES las publica en abierto. El catálogo las fecha en 1688; las fotos dicen 1690.

La mayoría van en el sistema de cifra principal de la secretaría, que estudia [Cyphersolver](https://github.com/dbourdeau/cyphersolver)
en su ficha `fuensalida1688`. Cuatro usan **otro sistema, solo con grupos de tres cifras** (D.139, D.140, D.142 y D.145). Cyphersolver
lo deja aparte porque no le conoce traducción. **Hemos encontrado dos:** D.146 traduce D.145 (las dos empiezan igual en claro) y
D.143 traduce D.142 (por el asunto de la cubierta).

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos de hace más de tres siglos.

### Lo que sabemos

- **Cómo funciona el sistema (inferido de D.145 con su traducción).** Un número de tres cifras por sílaba, con varios números para las
  sílabas frecuentes; números para palabras enteras (393 = *imperial*); un número que hace de plural (190: *imperial-es*, *vu-es-tra*), y
  números de relleno que no valen nada (382, 305, 4).
- **Ejemplos que se repiten en su sitio:** *confianza* = 477 371 415 750, dos veces; *alternativa* dos veces, con distinto principio y el
  mismo final (512 768 25).
- **Por qué no se puede leer:** entre las dos cartas usan 277 números distintos y solo 55 salen en las dos. La tabla de una (101 números)
  cubre el 23 % de la otra.

### Lo que no sabemos

- **Qué dicen D.139** («Tocante a Barberas y religionarios») **y D.140** (acuse de dos cartas sobre el viaje al Piamonte). No tienen
  traducción.
- **Si hay más cartas de este sistema** en otros archivos, como Simancas (NO VERIFICADO).

<!-- cambios -->
<!-- clave -->
<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribió.** En 1690 la guerra de los Nueve Años enfrentaba a Luis XIV con una gran alianza. Ese año el duque de Saboya se pasó al lado de España y del Emperador, y los franceses le derrotaron en Staffarda en agosto. Las tropas españolas de Milán y las imperiales del príncipe Eugenio acudieron al Piamonte, y el rey escribe a su gobernador sobre cómo marchar con ellas.

**Qué preocupaba.** Mandar juntos sin romper la alianza. Fuensalida había cedido la derecha a los imperiales, y el rey le dice que habría sido mejor quedarse en la alternativa que propuso el príncipe Eugenio, sin poner en riesgo «la confianza de el Duque» ni mover desconfianza en las tropas imperiales. La otra carta traducida trata del pan de munición y del alojamiento de esas tropas.

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Rey_Carlos_II.jpg"><img src="docs/img/retratos/1675_carlos_ii.jpg" width="110" alt="Retrato de Carlos II"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Carlos_II_de_Espa%C3%B1a">Carlos II</a></b><br>escribe</sub></td>
</tr>
</table>

- *Escribe:* **[Carlos II](https://es.wikipedia.org/wiki/Carlos_II_de_Espa%C3%B1a)**, desde Madrid; refrenda su secretario, don Alonso Carnero.
- *Recibe:* el **[conde de Fuensalida](https://es.wikipedia.org/wiki/Antonio_de_Velasco_y_Ayala)**, gobernador y capitán general del Estado de Milán (encabezamiento de la carta).
- *Se menciona a:* el **[príncipe Eugenio](https://es.wikipedia.org/wiki/Eugenio_de_Saboya)** de Saboya, al mando de las tropas imperiales (inferido); el **[duque de Saboya](https://es.wikipedia.org/wiki/V%C3%ADctor_Amadeo_II_de_Saboya)**, Víctor Amadeo II (inferido por la fecha).

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **Carlos II:** Juan Carreño de Miranda, siglo XVII. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Rey_Carlos_II.jpg)

</details>

<!-- /contexto -->

## La clave y el sistema de cifrado

No hay clave: con estos datos el sistema de tres cifras no se puede leer. Lo que se sabe sale de una sola carta con su traducción
(D.145 y D.146), y es inferido:

- Un número de tres cifras por sílaba, con varios números para las sílabas frecuentes.
- Números para palabras enteras: 393 = *imperial*.
- Un número que hace de plural: 190 = *es* (*imperial-es*; *vu-es-tra* = 148 190 12).
- Números que no valen nada: 382, 305 y 4.

La tabla de 101 números sacada de D.145 está en `analisis/tabla_tres_cifras_v1.tsv`. Aplicada sin cambios a D.142, cubre el 23 % de sus
números y no lo hace mejor que 1.000 tablas barajadas (prueba 1).

<!-- /clave -->

## Cambios recientes y conclusiones

### Dos cartas con traducción y una tabla que no pasa la prueba · 29 de diciembre de 2026

![Página de números de tres cifras con dos tramos marcados en rojo](docs/img/d145_confianza.jpg)

*D.145, 9 de noviembre de 1690. Los dos recuadros marcan* confianza *(477 371 415 750), con un número de relleno (382) en medio la
primera vez. La traducción dice «la confianza de el Duque, ni mover desconfianza…». Foto: Ministerio de Cultura, Archivo Histórico de la
Nobleza, FRIAS,C.61,D.145 (PARES); recortada y con las marcas añadidas.*

- Dos lectores copiaron a ciegas D.145 (233 grupos) y D.142 (395 grupos). Coinciden casi en todo; las versiones de consenso siguen una
  regla fijada antes de leer nada.
- Con D.145 y su traducción se cerró una tabla de 101 números. Se selló la predicción y después se aplicó, sin tocarla, a D.142.
- **No pasó.** La tabla lee el 23 % de D.142 y el resultado no se distingue de 1.000 tablas barajadas.
- Se buscaron más pares en PARES. La otra unidad cifrada del mismo archivo (D.106-136, de 1688) está toda en el sistema principal.
  Las cinco cartas del rey de julio a diciembre de 1690 sobre la ayuda al duque de Saboya (FRIAS,C.60,D.236-243, 28 imágenes, mismos
  meses que la cifra de tres números) están todas en claro: no dan pares nuevos.
- **Conclusión:** con dos cartas no basta. Hace falta al menos una tercera carta de tres cifras con su traducción.

## Todas las pruebas en orden

| Prueba | Pregunta | Resultado |
|:---:|:---|:---|
| 1 | ¿La tabla sacada solo de D.145 lee D.142, que se apartó antes? | **No.** Precisión 0,804; las barajadas llegan a 0,886 (hacía falta superarlas en 0,10) |

Detalle, predicción sellada y límites en [el informe](informe_fuensalida_1688.md).

## Límites

- La medida elegida era floja: una lectura corta frente a una traducción larga coincide mucho por azar. Pero el problema de fondo es la
  falta de números comunes, y se ve sin medida ninguna: la lectura de D.142 no tiene sentido.
- La predicción entró en el mismo commit que el script, no en uno propio; entonces no existía ninguna copia de D.142.
- Al comprobar hubo que cambiar una línea del script para que leyera también los renglones «v» de D.142. Está anotado.
- Los lectores a ciegas son subagentes de Claude, no paleógrafos. Las dudas van marcadas con «?».
- D.143 como traducción de D.142 es una inferencia por el asunto de la cubierta.
- Hemos buscado lecturas anteriores de este sistema y no hemos encontrado ninguna, sin agotar la búsqueda.

## Cómo reproducirlo

Hace falta Python 3 con Pillow. Las fotos no van en el repositorio: se bajan de PARES (ficha 3962173) y se guardan en
`datos/raw/pares_3962173/NNN.jpg`; las huellas están en `resultados/huellas_imagenes_pares_v1.csv`.

```bash
python3 -I analisis/alinear_d145.py . resultados/anclas_d145_5.tsv
python3 -I analisis/cerrar_tabla_d145.py . resultados/anclas_d145_5.tsv resultados/alineado_d145_5.txt
python3 -I analisis/consenso_copias.py . d142_copia_A.txt d142_copia_B.txt d142_consenso_repetido.txt
python3 -I analisis/prueba_tabla_d142.py . calibrar
python3 -I analisis/prueba_tabla_d142.py . comprobar
```

`alinear_d145.py` escribe un archivo nuevo cada vez (`alineado_d145_<n>.txt`); el consenso repetido debe salir igual que `d142_consenso_v1.txt`. `cerrar_tabla_d145.py` y la prueba vuelven a escribir la tabla y los `prueba1_*.json` con el mismo contenido; la tabla sellada está también en `resultados/tabla_tres_cifras_v1_al_registrar.tsv`. `resultados/SHA256SUMS` da las huellas de los resultados.

## Créditos y licencias

- **Fotos:** Ministerio de Cultura, Archivos Estatales, Archivo Histórico de la Nobleza, FRIAS,C.61,D.106-136 y D.137-162 (PARES). Se
  reutilizan citando la fuente.
- **Cyphersolver** (Dan Bourdeau y colaboradores) identificó el sistema principal y su clave K5 en estas mismas unidades, y señaló que el
  de tres cifras quedaba sin tratar. Este trabajo parte de ahí.
- Código: [MIT](LICENSE). Textos, tablas y resultados: [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
