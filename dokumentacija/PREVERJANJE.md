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

GitHub Pages je nastavljen na način `workflow`. Oba zagona sta bila sprožena s pushom na `main` in zaključena z `success`:

| Preverjanje | Commit na main | Uspešen zagon |
| --- | --- | --- |
| Prva objava | `9656d4f7af44379f5c995dbb9d4ac37a0e2018b6` | [Actions 47507462206](https://github.com/zigatrbo/bytefix/actions/runs/47507462206) |
| Sprememba HTML in ponovna objava | `367df85c076a99eb20b4a979ef75103a613e02be` | [Actions 47507561950](https://github.com/zigatrbo/bytefix/actions/runs/47507561950) |

Po prvi objavi je domača stran vrnila HTTP 200 in vsebovala »Za posameznike in manjša podjetja.«. Nato smo v novem commitu na veji `ziga` dodali »Diagnostika od 20 €.«, združili spremembo v `main` in izvedli push. Drugi potek se je sprožil samodejno. Ob končnem preverjanju 5. 12. 2026 ob 11.06 po srednjeevropskem času je bila dopolnitev vidna tudi v brskalniku na [objavljeni strani](https://zigatrbo.github.io/bytefix/).

Vse štiri javne strani, CSS, JavaScript in obe sliki SVG so vrnili HTTP 200. Njihove zgoščene vrednosti SHA-256 se ujemajo z datotekami v objavljenem Git commitu. Podrobnosti so v [objava.json](objava.json). Prvotna objavljena stran novega besedila še ni vsebovala, s čimer je potrjena dejanska sprememba po pushu.

Preverili smo tudi 24 zaporednih premikov s tipko Tab na kontaktni strani. Fokus je dosegel navigacijo, vsa polja, gumb in vprašanja; interaktivni elementi so imeli vidno obrobo. Izračunani kontrasti osnovnega besedila, sekundarnega besedila, glavnega gumba in obvestila so bili najmanj 6,17 : 1.

PDF se uspešno prevede s Tectonicom: 11 strani, pet slik s podnapisi in sklici, brez nerazrešenih sklicev. Strani PDF smo dodatno pregledali kot slike.

## Git CLI

Repozitorij je bil kloniran v novo lokalno mapo. Delo je potekalo na veji `ziga`; spremembe so bile dodane, commitane, potisnjene in združene s terminalskimi ukazi. Datotek nismo nalagali prek GitHubovega spletnega vmesnika ali Contents API-ja. Združevanji izvedbe in preizkusne spremembe v `main` sta bili brez konfliktov.

Prvi trije novi vsebinski commiti:

- [`5c3a30a`](https://github.com/zigatrbo/bytefix/commit/5c3a30a): štiri strani, skupni CSS, ilustracija in `.gitignore`.
- [`108f945`](https://github.com/zigatrbo/bytefix/commit/108f945): demo preverjanje obrazca in preverjanje povezav.
- [`c6532de`](https://github.com/zigatrbo/bytefix/commit/c6532de): GitHub Action, LaTeX, PDF, posnetki in navodila.

Dopolnitev domače strani je v [`3fa352b`](https://github.com/zigatrbo/bytefix/commit/3fa352b). Nova zgodovina ne prepisuje prejšnjih commitov. Dodatna končna dopolnitev dokumentacije ne sproži objave, ker ni spremenjen HTML ali druga datoteka iz filtra poteka.

## Prispevki članov

Novo delo je pripravljeno prek Git CLI na veji `ziga`. Za zahtevo lastnih commitov Lea in Anžeta je potreben še njun prispevek; začetna zgodovina in konkretna navodila so v [NAVODILA-ZA-EKIPO.md](../NAVODILA-ZA-EKIPO.md). Te zahteve ne označujemo kot opravljene samo na podlagi Žigovih commitov.
