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

## Predaja in preizkus

Odpri [testne scenarije](testni-scenariji/) in pripadajoče [ocene KLM](klm/). Vsak test začni na sveže odprti domači strani. Za primerjavo z meritvami uporabi lokalne datoteke.

| ID | Preizkus | KLM | Odgovorni član |
| --- | --- | --- | --- |
| BF-01 | [Preverjanje povpraševanja](testni-scenariji/scenarij-1-obrazec.md) | [Ocena](klm/klm-1-obrazec.md) | Žiga Trbovšek |
| BF-02 | [Cena diagnostike](testni-scenariji/scenarij-2-diagnostika.md) | [Ocena](klm/klm-2-diagnostika.md) | Leo Dragić |
| BF-03 | [Navigacija na ozkem zaslonu](testni-scenariji/scenarij-3-navigacija.md) | [Ocena](klm/klm-3-navigacija.md) | Anže Pečak |

## Znane omejitve

- Za potrditev vnosa mora biti omogočen JavaScript. Obrazec preverja le vnos v brskalniku. Po osvežitvi se na ohranitev podatkov ne moreš zanesti.
- Cenik je informativen. Stran nima izračuna končne ponudbe ali povezave s servisom.
- Preizkus pri širini 390 px preverja ozko postavitev z miško. Delovanja na vseh telefonih in z zasloni na dotik s tem ne preverimo.

## Namestitev in lokalni zagon

Brez orodja Git na GitHubu izberi **Code → Download ZIP**, razširi celoten arhiv in v mapi z README odpri **index.html**. Ohrani mapo assets ob datotekah HTML. Če vidiš naslov »Računalnik nagaja?«, preizkusi povezavo »Preglej storitve«.

Za kloniranje potrebuješ Git.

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

Skript preveri štiri strani, skupni CSS, navigacijo, slike, lokalne povezave in sidra. Opis preverjanja in objave je v dokumentaciji PDF.

[GitHub Action](.github/workflows/pages.yml) se sproži ob spremembah HTML na `main`, pa tudi pri spremembah v `assets`, skriptu za preverjanje in samem poteku. Preveri datoteke, pripravi `_site` in jo objavi na GitHub Pages. Objavijo se samo HTML in `assets`. Potek je izdelan po [uradnih navodilih GitHub](https://docs.github.com/en/get-started/start-your-journey/deploying-your-website-automatically).

## Dokumentacija in oddaja

- [Dokumentacija PDF](dokumentacija/porocilo/main.pdf)
- [Izvorni LaTeX](dokumentacija/porocilo/main.tex)
- [Posnetki zaslona](dokumentacija/slike)
- [TXT za oddajo](oddaja.txt): v e-učilnico ga odda en član.

Ponovno prevajanje z nameščenim Tectonicom:

```bash
tectonic dokumentacija/porocilo/main.tex
```

## Podjetje
ByteFix je izmišljeno slovensko podjetje, ustanovljeno leta 2024 v Mariboru. Posameznikom in manjšim podjetjem pomaga pri diagnostiki in popravilu računalnikov, nadgradnji komponent, namestitvi programske opreme ter vsakodnevnih tehničnih težavah. Njegova vizija je zagotoviti razumljivo, zanesljivo in dostopno IT podporo ter s popravilom in nadgradnjami podaljševati življenjsko dobo naprav.

## Ekipa
- Žiga Trbovšek (vodja in lastnik repozitorija) — [@zigatrbo](https://github.com/zigatrbo), veja `ziga`.
- Leo Dragić — [@leodragic](https://github.com/leodragic), veja `leo`.
- Anže Pečak — [@anzepecak](https://github.com/anzepecak), veja `apecak`.

### Dosedanje delo

- Žiga je pripravil [primerjavo rešitev](PREGLED_RESITEV.pdf), štiri strani, preverjanje obrazca, samodejne preglede in objavo.
- Leo je pripravil [seznam funkcionalnosti](FUNKCIONALNOSTI.md), dopolnil opise storitev, cen in primer uporabe v poročilu.
- Anže je pripravil [žične modele](wireframe_00_navigacija.png), prilagodil mobilno navigacijo in dopolnil dokumentacijo s posnetki.

Spremembe predlagaj iz svoje veje s pull requestom v main. Za pregled je v [CODEOWNERS](.github/CODEOWNERS) določen vodja. Za spremembe, ki jih pripravi vodja, naj zahtevek odpre drug član, saj avtor svojega zahtevka ne more odobriti.

## Povezave projekta
- [Projektna tabla](https://github.com/users/zigatrbo/projects/1)
- [Skupni komunikacijski kanal](https://github.com/zigatrbo/bytefix/discussions/1)
- [Wiki podjetja](https://github.com/zigatrbo/bytefix/wiki)
- [Mejniki z roki](https://github.com/zigatrbo/bytefix/milestones)
