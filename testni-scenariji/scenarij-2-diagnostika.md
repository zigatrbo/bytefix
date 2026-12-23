# Cena diagnostike

**ID testa** BF-02

**Avtor** Leo Dragić

[Ocena KLM](../klm/klm-2-diagnostika.md)

## Namen

Preveri povezavo med opisom diagnostike in pravo vrstico cenika.

## Predpogoji

V Chromu odpri lokalni index.html na vrhu strani. Uporabi 100-odstotno povečavo, omogočen JavaScript in vidno območje 1440 × 1000 px. Začni z roko na miški.

## Koraki

1. Klikni »Preglej storitve«. Preveri, da se odpre stran »Storitve«.
2. Pri diagnostiki klikni »Poglej ceno diagnostike«. Preveri konec naslova v brskalniku in vrstico »Diagnostika«.

## Pričakovani rezultat

Naslov se konča s `cenik.html#diagnostika`. V tabeli »Informativni cenik« je pri diagnostiki navedeno »od 20 €«. Cena zajema osnovni pregled, pojasnilo ugotovitev in oceno stroška popravila.

## Dejanski rezultat

**Uspešno.** Pri lokalnem avtomatiziranem preizkusu v Chromiumu 131 (1440 × 1000 px) se je po prvem kliku odprla stran »Storitve«. Po drugem kliku se je naslov končal s `cenik.html#diagnostika`. Cilj povezave je bila vrstica »Diagnostika« s ceno »od 20 €« in opisom »Osnovni pregled naprave, pojasnilo ugotovitev in ocena stroška popravila.« Obe povezavi sta bili vidni brez pomikanja.
