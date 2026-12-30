#!/usr/bin/env python3
"""Build the DoSync App page in two languages: /app/ (English) and /app/es/ (Spanish).

Run from the repository root: python3 app-src/build.py  (rewrites app/index.html and app/es/index.html).
The text lives in app-src/index.html, with each piece twice (lang="es" and lang="en"). Each page keeps
only its own language, so a search engine sees one language per address (before, /app/ was one page
marked English with the Spanish hidden, and it barely showed up for searches in Spanish). The two
pages point to each other (hreflang), like the guides.
"""
import json
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'app-src', 'index.html')
SITE = 'https://dosync.dev'
PLAY = 'https://play.google.com/store/apps/details?id=dev.dosync.app'
URL = {'en': '/app/', 'es': '/app/es/'}

PAGE = {
  'en': {
    'title': 'DoSync App — your home, in your own words',
    'description': 'DoSync App: a free Android app that runs your home in your own words. Your phone is the hub. Free on Google Play.',
    'og_description': 'Free Android app, no account: lights, ACs, TVs, cameras and appliances from the brands you already have, in your own words. Your phone is the hub.',
    'og_alt': 'DoSync App — your home, in your own words. Free Android app.',
    'app_description': 'A free home automation app for Android, with no account and no ads. It runs lights, plugs, air conditioners, TVs, cameras and appliances from the brands you already have, in your own words, typed or spoken. Your phone is the hub; an old phone or a Raspberry Pi can stay home as an optional hub.',
    'features': ['Control lights, plugs, air conditioners, TVs, cameras and appliances from many brands in one app',
                 'Type or say what you want in your own words; simple commands work offline',
                 'Phone as a remote for the air conditioner and the TV over infrared',
                 'Scenes and routines that run with the app closed',
                 'Optional hub on an old phone or a Raspberry Pi, for alerts and control while away',
                 'No account and no ads; your devices and history stay on your phone'],
    'menu': 'App menu',
  },
  'es': {
    'title': 'DoSync: app de domótica gratis para Android',
    'description': 'App de domótica gratis para Android, sin cuenta y sin publicidad: maneja luces, aires, teles, cámaras y electrodomésticos de las marcas que ya tienes, con tus palabras. Tu celular es el hub.',
    'og_description': 'App de domótica gratis para Android, sin cuenta: luces, aires, teles, cámaras y electrodomésticos de las marcas que ya tienes, con tus palabras. Tu celular es el hub.',
    'og_alt': 'DoSync App: tu casa, en tus palabras. App gratis para Android.',
    'app_description': 'Una app de domótica gratis para Android, sin cuenta y sin publicidad. Maneja luces, enchufes, aires acondicionados, teles, cámaras y electrodomésticos de las marcas que ya tienes, con tus palabras, escritas o dichas. Tu celular es el hub; un celular viejo o una Raspberry Pi pueden quedar en casa como hub opcional.',
    'features': ['Luces, enchufes, aires, teles, cámaras y electrodomésticos de muchas marcas en una sola app',
                 'Le escribes o le hablas con tus palabras; las órdenes simples andan sin internet',
                 'El celular como control remoto del aire y la tele por infrarrojo',
                 'Escenas y rutinas que corren con la app cerrada',
                 'Hub opcional en un celular viejo o una Raspberry Pi, para avisos y control desde afuera',
                 'Sin cuenta y sin publicidad; tus aparatos y tu historial quedan en tu teléfono'],
    'menu': 'Menú de la app',
  },
}
SCREENS = ['01-inicio', '04-dispositivos', '03-controles', '02-rutinas']


class _Tags(HTMLParser):
    """Where each element starts and ends in the source (offsets), to drop the other language's."""
    VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}

    def __init__(self, text):
        super().__init__(convert_charrefs=False)
        self.lines = [0]
        for m in re.finditer('\n', text):
            self.lines.append(m.end())
        self.stack, self.drop = [], []
        self.feed(text)
        if self.stack:
            sys.exit(f'app-src/index.html: sin cerrar: {[t for t, *_ in self.stack]}')

    def _at(self):
        line, col = self.getpos()
        return self.lines[line - 1] + col

    def handle_starttag(self, tag, attrs):
        if tag in self.VOID:
            return
        self.stack.append((tag, self._at(), dict(attrs).get('lang')))

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        if not self.stack or self.stack[-1][0] != tag:
            sys.exit(f'app-src/index.html: </{tag}> no cierra lo que está abierto ({self.stack[-1][0] if self.stack else "nada"})')
        _, start, lang = self.stack.pop()
        line, col = self.getpos()
        end = self.lines[line - 1] + col
        end = self.rawdata.index('>', end) + 1
        if lang and tag != 'html':
            self.drop.append((start, end, lang))


def only(text, lang):
    """The page with only `lang`: every element marked with the other language goes away."""
    cuts = sorted((s, e) for s, e, l in _Tags(text).drop if l != lang)
    out, at = [], 0
    for s, e in cuts:
        if s < at:          # inside one already cut
            continue
        out.append(text[at:s])
        at = e
    out.append(text[at:])
    return ''.join(out)


def head(lang):
    p, url = PAGE[lang], SITE + URL[lang]
    ld = {
        '@context': 'https://schema.org', '@type': 'MobileApplication',
        'name': 'DoSync', 'alternateName': 'DoSync App',
        'description': p['app_description'], 'url': url,
        'operatingSystem': 'Android', 'applicationCategory': 'HomeApplication',
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'},
        'isAccessibleForFree': True,
        'installUrl': PLAY, 'sameAs': [PLAY],
        'inLanguage': ['es', 'en', 'pt', 'fr', 'de', 'it'],
        'featureList': p['features'],
        'screenshot': [f'{SITE}/app/img/{s}.jpg' for s in SCREENS],
        'image': f'{SITE}/app/img/og.png',
        'softwareHelp': {'@type': 'CreativeWork', 'url': SITE + ('/guides/?lang=es' if lang == 'es' else '/guides/')},
        'author': {'@type': 'Person', 'name': 'Rodrigo Giuliani', 'email': 'rgiuliani@dosync.dev', 'url': SITE + '/'},
    }
    alt = ''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{URL[l]}">' for l in ('en', 'es'))
    alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}{URL["en"]}">'
    # Links that still say /app/?lang=es (shared before, or from the demo) go to the Spanish page.
    redirect = ("<script>if(new URLSearchParams(location.search).get('lang')==='es')location.replace('/app/es/'+location.hash)</script>\n"
                if lang == 'en' else '')
    return f'''<title>{p["title"]}</title>
<meta name="description" content="{p["description"]}">
<link rel="canonical" href="{url}">
{alt}
<meta property="og:type" content="website">
<meta property="og:site_name" content="DoSync">
<meta property="og:locale" content="{"es_419" if lang == "es" else "en_US"}">
<meta property="og:title" content="{p["title"]}">
<meta property="og:description" content="{p["og_description"]}">
<meta property="og:image" content="{SITE}/app/img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{p["og_alt"]}">
<meta property="og:url" content="{url}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{redirect}'''


def page(src, lang):
    s = only(src, lang)
    s = s.replace('{{LANG}}', lang).replace('<!--HEAD-->\n', head(lang), 1)
    s = s.replace('src="img/', 'src="/app/img/')
    if lang == 'es':
        s = s.replace('href="/app/"', 'href="/app/es/"')
        s = s.replace('href="/guides/"', 'href="/guides/?lang=es"')
        s = s.replace('href="/app/demo/?lang=en"', 'href="/app/demo/?lang=es"')
        s = s.replace('aria-label="App menu"', f'aria-label="{PAGE["es"]["menu"]}"')
    # After the links above, so that EN keeps going to /app/.
    switch = ''.join(f'<a href="{URL[l]}" hreflang="{l}" aria-current="{str(l == lang).lower()}">{l.upper()}</a>' for l in ('es', 'en'))
    s = s.replace('<!--LANG-SWITCH-->', switch, 1)
    note = '<!-- Generated by app-src/build.py from app-src/index.html: edit there, then run python3 app-src/build.py -->\n'
    return s.replace('<!DOCTYPE html>\n', '<!DOCTYPE html>\n' + note, 1)


def main():
    src = open(SRC, encoding='utf-8').read()
    for lang in ('en', 'es'):
        out = os.path.join(ROOT, URL[lang].strip('/'), 'index.html')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        html = page(src, lang)
        other = 'es' if lang == 'en' else 'en'
        if re.search(rf'<(?!html)[a-z0-9]+[^>]*\slang="{other}"', html):
            sys.exit(f'{out}: quedó texto en {other}')
        open(out, 'w', encoding='utf-8').write(html)
    print('app/index.html y app/es/index.html listos')


if __name__ == '__main__':
    main()
