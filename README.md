# Charles II's three-digit letters to the Count of Fuensalida, 1690

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1523-1690](https://github.com/coforfe/cartas-cifradas#carta-1690).**

> **Status: negative result. The three-digit system could not be read.** There are two letters with their contemporary translation, but
> the table drawn from one does not read the other. We have not found a third one in PARES. What remains: the two letters with their
> translation, copied blind by two readers, for anyone who wants to carry on.

**Go to:** [Context and people](#historical-context-and-people) · [What we know](#what-we-know) · [The key](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-tests-in-order) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it) · [Credits](#credits-and-licences)

## Executive summary

*Last updated: 29 December 2026.*

In November 1690 Charles II wrote to the Count of Fuensalida, governor of Milan, about the war in Piedmont: the imperial troops, the Duke
of Savoy, the soldiers' bread. The letters are kept in the Archivo Histórico de la Nobleza (FRIAS,C.61,D.137-162), and PARES publishes them
openly. The catalogue dates them to 1688; the photographs say 1690.

Most are in the secretariat's main cipher system, which [Cyphersolver](https://github.com/dbourdeau/cyphersolver) studies in its
`fuensalida1688` target. Four use **another system, with three-digit groups only** (D.139, D.140, D.142 and D.145). Cyphersolver leaves it
aside because it knows no translation for it. **We have found two:** D.146 translates D.145 (both open with the same words in clear) and
D.143 translates D.142 (from the subject written on the cover).

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to these texts, more than three centuries old.

### What we know

- **How the system works (inferred from D.145 and its translation).** One three-digit number per syllable, with several numbers for
  frequent syllables; numbers for whole words (393 = *imperial*); a number used as a plural ending (190: *imperial-es*, *vu-es-tra*); and
  filler numbers that stand for nothing (382, 305, 4).
- **Examples that recur in the right place:** *confianza* (confidence) = 477 371 415 750, twice; *alternativa* twice, with different
  beginnings and the same ending (512 768 25).
- **Why it cannot be read:** the two letters use 277 different numbers between them and only 55 appear in both. The table from one
  (101 numbers) covers 23 % of the other.

### What we do not know

- **What D.139** ("Concerning the Barbets and the religionists") **and D.140** (acknowledging two letters about the journey to Piedmont)
  say. They have no translation.
- **Whether there are more letters in this system** in other archives, such as Simancas (NOT VERIFIED).

<!-- cambios -->
<!-- clave -->
<!-- contexto -->
## Historical context and people

**Why it was written.** In 1690 the Nine Years' War pitted Louis XIV against a grand alliance. That year the Duke of Savoy went over to the side of Spain and the Emperor, and the French beat him at Staffarda in August. The Spanish troops of Milan and the imperial troops of Prince Eugene came to Piedmont, and the king writes to his governor on how to march with them.

**What was worrying them.** Commanding together without breaking the alliance. Fuensalida had yielded the right to the imperial troops, and the king tells him it would have been better to keep to the alternation proposed by Prince Eugene, without endangering “the Duke's confidence” or stirring distrust among the imperial troops. The other translated letter deals with the soldiers' bread and the quartering of those troops.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Rey_Carlos_II.jpg"><img src="docs/img/retratos/1675_carlos_ii.jpg" width="110" alt="Portrait of Charles II"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Charles_II_of_Spain">Charles II</a></b><br>writer</sub></td>
</tr>
</table>

- *Writer:* **[Charles II](https://en.wikipedia.org/wiki/Charles_II_of_Spain)**, from Madrid; countersigned by his secretary, don Alonso Carnero.
- *Recipient:* the **[Count of Fuensalida](https://en.wikipedia.org/wiki/Antonio_L%C3%B3pez_de_Ayala_y_Velasco,_Count_of_Fuensalida)**, Governor and Captain General of the State of Milan (heading of the letter).
- *Mentioned:* **[Prince Eugene](https://en.wikipedia.org/wiki/Prince_Eugene_of_Savoy)** of Savoy, in command of the imperial troops (inferred); the **[Duke of Savoy](https://en.wikipedia.org/wiki/Victor_Amadeus_II_of_Sardinia)**, Victor Amadeus II (inferred from the date).

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Charles II:** Juan Carreño de Miranda, 17th century. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Rey_Carlos_II.jpg)

</details>

<!-- /contexto -->

## The key and the cipher system

There is no key: with these data the three-digit system cannot be read. What is known comes from a single letter with its translation
(D.145 and D.146), and it is inferred:

- One three-digit number per syllable, with several numbers for the frequent syllables.
- Numbers for whole words: 393 = *imperial*.
- A number that works as a plural: 190 = *es* (*imperial-es*; *vu-es-tra* = 148 190 12).
- Numbers that mean nothing: 382, 305 and 4.

The table of 101 numbers taken from D.145 is in `analisis/tabla_tres_cifras_v1.tsv`. Applied unchanged to D.142, it covers 23 % of its
numbers and does no better than 1,000 shuffled tables (test 1).

<!-- /clave -->

## Recent changes and conclusions

### Two letters with translation, and a table that fails the test · 29 December 2026

![A page of three-digit numbers with two stretches boxed in red](docs/img/d145_confianza.jpg)

*D.145, 9 November 1690. The two boxes mark* confianza *(477 371 415 750), the first time with a filler number (382) in the middle. The
translation reads "la confianza de el Duque, ni mover desconfianza…". Photo: Ministerio de Cultura, Archivo Histórico de la Nobleza,
FRIAS,C.61,D.145 (PARES); cropped, with the boxes added.*

- Two readers copied D.145 (233 groups) and D.142 (395 groups) blind. They agree almost everywhere; the consensus versions follow a rule
  fixed before anything was read.
- From D.145 and its translation a table of 101 numbers was closed. The prediction was sealed, and then the table was applied, unchanged,
  to D.142.
- **It failed.** The table reads 23 % of D.142, and the result cannot be told apart from 1,000 shuffled tables.
- We looked for more pairs in PARES. The other ciphered unit in the same archive (D.106-136, from 1688) is entirely in the main system.
  The King's five letters of July to December 1690 on the help for the Duke of Savoy (FRIAS,C.60,D.236-243, 28 images, the same
  months as the three-figure cipher) are all in clear: they give no new pairs.
- **Conclusion:** two letters are not enough. At least a third three-digit letter with its translation is needed.

## All tests in order

| Test | Question | Result |
|:---:|:---|:---|
| 1 | Does the table drawn only from D.145 read D.142, set aside beforehand? | **No.** Precision 0.804; shuffled tables reach 0.886 (it had to beat them by 0.10) |

Details, the sealed prediction and limits are in [the report](informe_fuensalida_1688.md) (in Spanish).

## Limits

- The measure chosen was weak: a short reading against a long translation matches a lot by chance. But the underlying problem is the
  lack of shared numbers, and it shows without any measure: the reading of D.142 makes no sense.
- The prediction went into the same commit as the script, not one of its own; at that time no copy of D.142 existed.
- When checking, one line of the script had to change so that it also read the "v" lines of D.142. It is recorded.
- The blind readers are Claude subagents, not palaeographers. Doubts are marked with "?".
- D.143 as the translation of D.142 is an inference from the subject on the cover.
- We have looked for earlier readings of this system and found none, without exhausting the search.

## How to reproduce it

You need Python 3 with Pillow. The photographs are not in the repository: download them from PARES (record 3962173) and save them as
`datos/raw/pares_3962173/NNN.jpg`; their hashes are in `resultados/huellas_imagenes_pares_v1.csv`.

```bash
python3 -I analisis/alinear_d145.py . resultados/anclas_d145_5.tsv
python3 -I analisis/cerrar_tabla_d145.py . resultados/anclas_d145_5.tsv resultados/alineado_d145_5.txt
python3 -I analisis/consenso_copias.py . d142_copia_A.txt d142_copia_B.txt d142_consenso_repetido.txt
python3 -I analisis/prueba_tabla_d142.py . calibrar
python3 -I analisis/prueba_tabla_d142.py . comprobar
```

`alinear_d145.py` writes a new file each time (`alineado_d145_<n>.txt`); the repeated consensus should come out the same as `d142_consenso_v1.txt`. `cerrar_tabla_d145.py` and the test rewrite the table and the `prueba1_*.json` files with the same content; the sealed table is also in `resultados/tabla_tres_cifras_v1_al_registrar.tsv`. `resultados/SHA256SUMS` gives the hashes of the results.

## Credits and licences

- **Photographs:** Ministerio de Cultura, Archivos Estatales, Archivo Histórico de la Nobleza, FRIAS,C.61,D.106-136 and D.137-162 (PARES).
  Reused with attribution.
- **Cyphersolver** (Dan Bourdeau and contributors) identified the main system and its K5 key in these same units, and pointed out that the
  three-digit one had been left untouched. This work starts from there.
- Code: [MIT](LICENSE). Texts, tables and results: [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
