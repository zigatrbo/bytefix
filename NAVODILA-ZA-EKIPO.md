# ByteFix – delo z Git CLI

Ta naloga zahteva terminal: datotek ne nalagamo ali urejamo prek spletnega vmesnika GitHub.

## Trenutno stanje in osebni prispevki

Nova izvedba štirih strani, obrazec, preverjanje, objava in dokumentacija so pripravljeni na Žigovi veji `ziga`. Avtorstvo novih commitov je Žigovo; drugi člani niso navedeni kot avtorji teh sprememb.

Ob začetnem pregledu 5. 12. 2026 ima zgodovina na `main`:

| Član | Vsi dosedanji commiti | Od tega brez merge commitov |
| --- | ---: | ---: |
| Žiga / zigatrbo | 8 | 6 |
| Leo / leodragic | 2 | 1 |
| Anže / anzepecak | 2 | 1 |

To je zgodovina prejšnjih nalog. **Leo in Anže morata še narediti lastne vsebinske commite za sedanjo nalogo.** Za nedvoumno izpolnitev naj vsak naredi vsaj tri smiselne nove commite na svoji veji. Uporabita svoje ime in svoj račun. Nastavljanje avtorstva drugega člana in prazni commiti ne izpolnijo namena naloge.

## Vsak član klonira repozitorij na svoj računalnik

```bash
git clone https://github.com/zigatrbo/bytefix.git
cd bytefix
git config user.name "Tvoje ime in priimek"
git config user.email "Tvoj preverjeni GitHub e-naslov"
git fetch origin
```

Leo nato izvede:

```bash
git switch -c leo --track origin/leo
git merge origin/main
```

Anže uporabi `apecak`, Žiga pa `ziga`. Če lokalna veja že obstaja, zadostuje `git switch leo` oziroma ustrezno ime.

## Tri vsebinska opravila za pregled in dopolnitev

Leo lahko v treh ločenih spremembah:

1. Preveri vse opise storitev in cen glede na F03–F06 ter popravi ali konkretno dopolni vsebino.
2. Preveri obrazec s praznim vnosom, napačno e-pošto in veljavnim primerom ter izboljša navodila ali vprašanja na kontaktni strani.
3. V `dokumentacija/PREGLED-LEO.md` zapiše svoje dejanske rezultate za F01–F14, uporabljeni brskalnik in opažanja ter po potrebi dopolni navodila za uporabo.

Anže lahko v treh ločenih spremembah:

1. Primerja WF01 in WF02 s končno stranjo ter izboljša konkretno postavitev ali opise razlik v dokumentaciji.
2. Preveri WF03 in WF04 na telefonu ter po potrebi dopolni CSS, besedilo ali navodila za manjše zaslone.
3. Zajame svoje posnetke po spremembah in jih doda z opisom preverjenih strani v `dokumentacija/PREGLED-ANZE.md`.

Predlagana opravila niso dokaz opravljenega dela. Vsak dejansko izvede in opiše svoje spremembe. Ne prepisuje že obstoječih datotek samo zato, da bi nastali trije commiti.

Po vsakem zaokroženem opravilu, na primer:

```bash
git status
git diff
git add storitve.html cenik.html
git commit -m "vsebina: pojasni obseg diagnostike in nadgradenj"
```

Pri drugih opravilih izbereš dejansko spremenjene datoteke in ustrezen opis. Nato:

```bash
python scripts/preveri-stran.py
git push -u origin leo
```

Za Anžeta je cilj push `apecak`.

## Združitev v main prek terminala

Po pregledu sprememb (primer za Lea):

```bash
git switch main
git pull --ff-only origin main
git merge --no-ff leo -m "merge: zdruzi Leove dopolnitve spletne strani"
python scripts/preveri-stran.py
git push origin main
```

Če nastane konflikt, ga pregledaš z `git status`, ročno urediš označene dele, odstraniš oznake `<<<<<<<`, `=======` in `>>>>>>>`, nato izvedeš `git add` za urejene datoteke ter `git commit`. Če rešitve ne poznaš, lahko združevanje prekineš z `git merge --abort`. Ne uporabljaj `push --force`.

GitHub Pages se po spremembi HTML na `main` samodejno posodobi. Po uspešnem poteku odpri objavljeno stran in preveri svojo spremembo. Pregled poteka v GitHub Actions je dovoljen; vse spremembe datotek in združevanje opravimo prek terminala.

## Končno preverjanje

```bash
git log --graph --oneline --all
git shortlog -sne main
git shortlog -sne --no-merges main
git status
```

Pred oddajo preverimo vsaj tri lastne vsebinske commite vsakega člana, združitev v `main`, delujočo stran in PDF. Eden od članov v e-učilnico odda `oddaja.txt`.
