# Preverjanje ByteFix

Datum: 5. 12. 2026.

## Lokalno preverjanje

- `python scripts/preveri-stran.py`: uspešno; štiri strani, isti CSS, navigacija, slike, lokalne povezave in sidra.
- `node --check assets/js/kontakt.js`: uspešno.
- Chromium: vse štiri strani pri 1440 × 900, 390 × 844 in 320 × 800; brez vodoravnega prelivanja in napak JavaScript.
- Pot s kliki: Domov → Storitve → cena diagnostike → kontaktni obrazec.
- Tipka Tab doseže povezavo »Preskoči na vsebino«; Enter odpre glavno vsebino. Vidni fokus za povezave, polja, gumb in vprašanja je določen v skupnem CSS.
- Obrazec: prazno obvezno polje je zavrnjeno, napačna e-pošta je zavrnjena, veljaven demo vnos pokaže potrditev. Sprememba vnosa potrditev skrije.
- Potrditev obrazca ni povzročila nobene omrežne zahteve. `localStorage` in `sessionStorage` sta prazna.
- Brez JavaScripta je prikazano pojasnilo in gumb ostane onemogočen. Vsebina strani in navigacija ostaneta dostopni.
- Pogosta vprašanja se odprejo in pokažejo odgovor.
- Posnetki vseh štirih strani na računalniku in telefonu so v [slike](slike/). Poročilo vsebuje slike s podnapisi in sklici.

## Povezava s funkcionalnostmi iz prejšnje naloge

| ID | Izvedba |
| --- | --- |
| F01 | Navigacija na vseh straneh, podčrtana trenutna stran in `aria-current`. |
| F02 | Uvod, tri storitve, gumba do storitev in kontakta na `index.html`. |
| F03 | Štiri skupine storitev na `storitve.html`. |
| F04 | Povezave od storitev do ustreznih sider cenika. |
| F05 | Tabela cen z opisom obsega in opozorilom o izmišljenih cenah. |
| F06 | Gumb iz cenika do `kontakt.html#obrazec`. |
| F07 | Zgodba, vizija in predstavitev izmišljenega podjetja. |
| F08 | Demo telefon, e-pošta, lokacija in delovni čas. |
| F09 | Predstavitveni obrazec z imenom, e-pošto, storitvijo in opisom. |
| F10 | `required`, `type="email"` in potrditev demo vnosa. |
| F11 | Prilagoditev telefonom, preverjeno pri širinah 390 in 320 px. |
| F12 | Semantični elementi, oznake polj, vidni fokus in preskok vsebine. |
| F13 | Trije koraki servisa na začetni strani. |
| F14 | Štiri razširljiva pogosta vprašanja na kontaktni strani. |

## Objava in preverjanje po pushu

GitHub Pages je nastavljen na način `workflow`. Rezultati dejanske objave in ponovne objave po spremembi HTML bodo dopolnjeni po končanih zagonih Actions.

## Prispevki članov

Novo delo je pripravljeno prek Git CLI na veji `ziga`. Za zahtevo lastnih commitov Lea in Anžeta je potreben še njun prispevek; začetna zgodovina in konkretna navodila so v [NAVODILA-ZA-EKIPO.md](../NAVODILA-ZA-EKIPO.md). Te zahteve ne označujemo kot opravljene samo na podlagi Žigovih commitov.
