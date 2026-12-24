# KLM · Navigacija na ozkem zaslonu

[BF-03 · Testni scenarij](../testni-scenariji/scenarij-3-navigacija.md) · Anže Pečak

| Korak | Operatorji | Čas (s) |
| --- | --- | ---: |
| 1. Cenik | M P 2B R (38 ms) | 2,688 |
| 2. Kontakt | M P 2B R (40 ms) | 2,690 |
| 3. Domov | M P 2B R (38 ms) | 2,688 |
| **Skupni predvideni čas** | | **8,066** |

## Predpostavke in meritev

Izkušen uporabnik pozna pot in začne z roko na miški. Priprava okolja in zapis rezultatov sta izključena. M pomeni miselno pripravo (1,35 s), P premik na cilj (1,10 s), 2B klik (2 × 0,10 s), H premik roke (0,40 s) in K pritisk tipke (0,28 s).

R je mediana petih lokalnih ponovitev v Chromu pri 390 × 844 px. Merili smo od sprožitve klika do drugega klica requestAnimationFrame na ciljni strani oziroma po spremembi obrazca. To je približek časa prikaza, ki vključuje tudi čakanje na izris pri avtomatiziranem preizkusu. Na GitHub Pages se čas lahko razlikuje.

## Komentar

Najdaljši je prehod na kontakt, vendar je razlika le 2 ms. Največ časa skupaj vzamejo tri miselne priprave (4,05 s). Krajša oznaka »Kontakt« bi olajšala iskanje povezave na ozkem zaslonu.
