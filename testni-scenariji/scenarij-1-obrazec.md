# Preverjanje povpraševanja

**ID testa** BF-01

**Avtorstvo po razdelitvi dela** Žiga Trbovšek

[Ocena KLM](../klm/klm-1-obrazec.md)

## Namen

Preveri, ali veljaven vnos sproži potrditev brez dejanskega pošiljanja.

## Predpogoji

V Chromu odpri lokalni index.html na vrhu strani. Uporabi 100-odstotno povečavo, omogočen JavaScript in vidno območje 1440 × 1000 px. Izklopi samodejno izpolnjevanje obrazcev. Začni z roko na miški.

## Koraki

1. Klikni »Kontaktiraj nas«. Na strani O nas in kontakt poišči obrazec.
2. Klikni prazno polje »Ime in priimek« in vpiši `ana kos`.
3. Pritisni Tab in v polje »E-pošta« vpiši `a@example.org`.
4. Dvakrat pritisni Tab. Polje »Storitev« pusti na »Izberi storitev«. V »Opis težave« vpiši `pc se greje`.
5. Klikni »Preveri vnos (demo)« in preberi obvestilo.

## Pričakovani rezultat

Stran ostane odprta in prikaže »Vnos je veljaven. To je samo preizkus: sporočilo ni bilo poslano in podatki niso bili shranjeni.«
