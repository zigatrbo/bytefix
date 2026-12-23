# BF-02 – Ocena KLM za iskanje cene diagnostike

**Avtor** Leo Dragić · [Testni scenarij BF-02](../testni-scenariji/scenarij-2-diagnostika.md)

Izkušen uporabnik začne na vrhu domače strani z roko na miški. Obe povezavi sta vidni brez pomikanja. Ocena zajema pot do prikaza vrstice v ceniku. Branje opisa, priprava okolja in zapis rezultata so izključeni.

| Korak | Operatorji | R (s) | Čas koraka (s) |
| --- | --- | ---: | ---: |
| 1. Klik na »Preglej storitve« | M P 2B R | 0,037 | 2,687 |
| 2. Klik na »Poglej ceno diagnostike« | M P 2B R | 0,035 | 2,685 |
| **Skupaj** | | **0,072** | **5,372** |

## Izračun

Pri vsakem koraku uporabnik najprej premisli (M = 1,35 s), premakne kazalec na povezavo (P = 1,10 s) ter pritisne in spusti gumb miške (2B = 2 × 0,10 s). Roka ostane na miški, zato premika roke na tipkovnico (H) in tipkanja (K) ni.

En klik s pripravo in premikom kazalca traja 1,35 + 1,10 + 0,20 = 2,65 s. Obema klikoma prištejemo še odzivna časa strani (R).

**2 × 2,65 s + 0,037 s + 0,035 s = 5,372 s**

## Vir odzivnih časov

Odzivna časa sta iz skupinskega preizkusa. Za vsak korak je bila uporabljena mediana petih lokalnih ponovitev v Chromu pri 1440 × 1000 px. Čas so merili od klika do drugega klica `requestAnimationFrame` na ciljni strani. To je približek časa prikaza. Na GitHub Pages se lahko odzivna časa razlikujeta.

## Predlog izboljšave

Na domači strani že piše »Diagnostika od 20 €«. To besedilo bi spremenil v povezavo do `cenik.html#diagnostika`. Uporabnik bi tako z enim klikom videl tudi, kaj cena vključuje. Ob enakem odzivnem času cenika bi pot trajala 2,685 s, kar je 2,687 s manj.
