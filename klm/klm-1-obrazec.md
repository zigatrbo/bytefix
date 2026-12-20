# KLM · Preverjanje povpraševanja

[BF-01 · Testni scenarij](../testni-scenariji/scenarij-1-obrazec.md) · Žiga Trbovšek

| Korak | Operatorji | Čas (s) |
| --- | --- | ---: |
| 1. Odpri obrazec | M P 2B R (39 ms) | 2,689 |
| 2. Ime | M P 2B H 7K | 5,010 |
| 3. E-pošta | M 15K | 5,550 |
| 4. Opis težave | M 13K | 4,990 |
| 5. Preveri | M H P 2B R (12 ms) | 3,062 |
| **Skupni predvideni čas** | | **21,301** |

## Predpostavke in meritev

Izkušen uporabnik pozna pot in začne z roko na miški. Priprava okolja in zapis rezultatov sta izključena. M pomeni miselno pripravo (1,35 s), P premik na cilj (1,10 s), 2B klik (2 × 0,10 s), H premik roke (0,40 s) in K pritisk tipke (0,28 s).

R je mediana petih lokalnih ponovitev v Chromu pri 1440 × 1000 px. Merili smo od sprožitve klika do drugega klica requestAnimationFrame na ciljni strani oziroma po spremembi obrazca. To je približek časa prikaza, ki vključuje tudi čakanje na izris pri avtomatiziranem preizkusu. Na GitHub Pages se čas lahko razlikuje.

## Komentar

Najdlje traja vnos e-pošte. Štejemo Tab, 13 znakov in dodatno tipko AltGr za @ na slovenski tipkovnici. Predlagamo samodejni premik fokusa v polje za ime po odprtju obrazca, kar prihrani en premik miške in klik.
