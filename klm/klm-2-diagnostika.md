# KLM · Cena diagnostike

[BF-02 · Testni scenarij](../testni-scenariji/scenarij-2-diagnostika.md) · Leo Dragić

| Korak | Operatorji | Čas (s) |
| --- | --- | ---: |
| 1. Odpri storitve | M P 2B R (37 ms) | 2,687 |
| 2. Odpri ceno | M P 2B R (35 ms) | 2,685 |
| **Skupni predvideni čas** | | **5,372** |

## Predpostavke in meritev

Izkušen uporabnik pozna pot in začne z roko na miški. Priprava okolja in zapis rezultatov sta izključena. M pomeni miselno pripravo (1,35 s), P premik na cilj (1,10 s), 2B klik (2 × 0,10 s), H premik roke (0,40 s) in K pritisk tipke (0,28 s).

R je mediana petih lokalnih ponovitev v Chromu pri 1440 × 1000 px. Merili smo od sprožitve klika do drugega klica requestAnimationFrame na ciljni strani oziroma po spremembi obrazca. To je približek časa prikaza, ki vključuje tudi čakanje na izris pri avtomatiziranem preizkusu. Na GitHub Pages se čas lahko razlikuje.

## Komentar

Koraka sta skoraj enako dolga. Prvi je daljši za 2 ms. Največ časa pri vsakem vzame miselna priprava. Če bi bila cena diagnostike na domači strani neposredna povezava do vrstice, bi uporabnik izpustil en korak.
