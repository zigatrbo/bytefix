"""Preveri statične datoteke in lokalne povezave; brez dodatnih knjižnic."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
STRANI = ('index.html', 'storitve.html', 'cenik.html', 'kontakt.html')


class Stran(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.ids = set()
        self.links = []
        self.css = []
        self.active = []
        self.h1 = 0
        self.lang = ''
        self.napake = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'html':
            self.lang = attrs.get('lang')
        if tag == 'h1':
            self.h1 += 1
        if 'id' in attrs:
            if attrs['id'] in self.ids:
                self.napake.append(f'Podvojen id: {attrs["id"]}')
            self.ids.add(attrs['id'])
        if tag == 'a' and attrs.get('aria-current') == 'page':
            self.active.append(attrs.get('href'))
        if tag == 'link' and attrs.get('rel') == 'stylesheet':
            self.css.append(attrs.get('href'))
        if tag == 'img' and not attrs.get('alt'):
            self.napake.append('Sliki manjka opis alt.')
        for attr in ('href', 'src'):
            if attrs.get(attr):
                self.links.append(attrs[attr])


def preveri():
    strani = {}
    for ime in STRANI:
        stran = Stran(ROOT / ime)
        stran.feed(stran.path.read_text(encoding='utf-8'))
        strani[ime] = stran
    napake = []
    for ime, stran in strani.items():
        for napaka in stran.napake:
            napake.append(f'{ime}: {napaka}')
        if stran.lang != 'sl' or stran.h1 != 1:
            napake.append(f'{ime}: pričakujemo lang="sl" in en h1.')
        if stran.css != ['assets/css/style.css']:
            napake.append(f'{ime}: manjka skupna zunanja CSS datoteka.')
        if stran.active != [ime]:
            napake.append(f'{ime}: napačna oznaka trenutne strani.')
        for cilj in STRANI:
            if cilj not in stran.links:
                napake.append(f'{ime}: manjka navigacijska povezava na {cilj}.')
        for povezava in stran.links:
            url = urlsplit(povezava)
            if url.scheme or url.netloc:
                continue
            pot = (stran.path.parent / unquote(url.path)).resolve() if url.path else stran.path
            if not pot.is_relative_to(ROOT) or not pot.is_file():
                napake.append(f'{ime}: neobstoječ lokalni cilj {povezava}.')
            elif url.fragment and pot.name in strani and url.fragment not in strani[pot.name].ids:
                napake.append(f'{ime}: neobstoječe sidro {povezava}.')
    if napake:
        raise SystemExit('\n'.join(napake))
    print('OK: 4 strani, skupni CSS, slike, navigacija, lokalne povezave in sidra.')


if __name__ == '__main__':
    preveri()
