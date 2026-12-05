# ByteFix

Študentski projekt pri predmetu KIDS: predstavitvena spletna stran izmišljenega podjetja za servis računalnikov in IT podporo.

## Spletna stran

**Objavljena stran: [https://zigatrbo.github.io/bytefix/](https://zigatrbo.github.io/bytefix/)**

Štiri povezane strani sledijo žičnim modelom in seznamu funkcionalnosti iz prejšnje naloge:

- [Domov](index.html): predstavitev servisa, glavne storitve in postopek.
- [Storitve](storitve.html): diagnostika, popravila, nadgradnje in IT podpora.
- [Cenik](cenik.html): tabela informativnih cen in povezava do kontakta.
- [O nas in kontakt](kontakt.html): podjetje, demo kontakti, obrazec in pogosta vprašanja.

Vse uporabljajo isti [CSS](assets/css/style.css). Kratek [JavaScript](assets/js/kontakt.js) po vgrajeni HTML validaciji izpiše potrditev demo vnosa. **Obrazec ne pošilja sporočil, ne rezervira terminov in ne shranjuje podatkov.** Cene in kontaktni podatki so izmišljeni.

## Lokalni ogled

V terminalu:

```bash
git clone https://github.com/zigatrbo/bytefix.git
cd bytefix
```

Odpri `index.html` v brskalniku. Za sam ogled ni treba ničesar nameščati.

Če imaš Python, lahko uporabiš tudi lokalni strežnik:

```bash
python -m http.server 8000
```

Odpri [localhost:8000](http://localhost:8000); strežnik ustavi s `Ctrl+C`.

## Preverjanje in objava

```bash
python scripts/preveri-stran.py
```

Skript preveri štiri strani, skupni CSS, navigacijo, slike, lokalne povezave in sidra. Rezultati preizkusa v brskalniku ter dokaz objave so v [PREVERJANJE.md](dokumentacija/PREVERJANJE.md).

[GitHub Action](.github/workflows/pages.yml) se sproži ob spremembah HTML na `main`, pa tudi pri spremembah v `assets`, skriptu za preverjanje in samem poteku. Preveri datoteke, pripravi `_site` in jo objavi na GitHub Pages. Objavijo se samo HTML in `assets`. Potek je izdelan po [uradnih navodilih GitHub](https://docs.github.com/en/get-started/start-your-journey/deploying-your-website-automatically).

## Dokumentacija in oddaja

- [Dokumentacija PDF](dokumentacija/porocilo/main.pdf)
- [Izvorni LaTeX](dokumentacija/porocilo/main.tex)
- [Posnetki zaslona](dokumentacija/slike)
- [Navodila za veje in prispevke članov](NAVODILA-ZA-EKIPO.md)
- [TXT za oddajo](oddaja.txt): v e-učilnico ga odda en član.

Ponovno prevajanje z nameščenim Tectonicom:

```bash
tectonic dokumentacija/porocilo/main.tex
```

Podatki o podjetju, ekipi in izhodiščih so iz prejšnje naloge. Pri pripravi izvedbe, dokumentacije in preverjanju je bil uporabljen pomočnik Codex. Vsak član mora svoj prispevek pregledati in objaviti pod svojim računom.

## Podjetje
ByteFix je izmišljeno slovensko podjetje, ustanovljeno leta 2024 v Mariboru. Posameznikom in manjšim podjetjem pomaga pri diagnostiki in popravilu računalnikov, nadgradnji komponent, namestitvi programske opreme ter vsakodnevnih tehničnih težavah. Njegova vizija je zagotoviti razumljivo, zanesljivo in dostopno IT podporo ter s popravilom in nadgradnjami podaljševati življenjsko dobo naprav.

## Ekipa
- Žiga Trbovšek — [@zigatrbo](https://github.com/zigatrbo), veja `ziga`.
- Leo Dragić — [@leodragic](https://github.com/leodragic), veja `leo`.
- Anže Pečak — [@anzepecak](https://github.com/anzepecak), veja `apecak`.

## Izhodiščni načrt spletne strani
- **Domov:** predstavitev podjetja in glavnih storitev.
- **Storitve:** diagnostika, servis, nadgradnje in IT podpora.
- **Cenik:** informativne cene izmišljenih storitev.
- **O nas in kontakt:** zgodba, ekipa in kontaktni obrazec.

Obseg projekta je predstavitvena stran v HTML in CSS. Kontaktni obrazec je lahko prikaz vmesnika; pošiljanje sporočil ali sistem rezervacij nista del začetnega obsega.

## Organizacija dela
Faze: **Načrtovano → V delu → V pregledu → Končano**.
Oznake: `html`, `css`, `vsebina`. Vsak član dela na svoji veji; spremembe pregledamo prek pull requestov.

- [Projektna tabla](https://github.com/users/zigatrbo/projects/1)
- [Skupni komunikacijski kanal](https://github.com/zigatrbo/bytefix/discussions/1)
- [Wiki podjetja](https://github.com/zigatrbo/bytefix/wiki)
- [Mejniki z roki](https://github.com/zigatrbo/bytefix/milestones)

Roki mejnikov so predlog za dogovor skupine in niso uradni roki predmeta.
