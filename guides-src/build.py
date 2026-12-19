#!/usr/bin/env python3
"""Build the dosync.dev guides: /guides/<slug>/ per language, the /guides/ index and the sitemap.

Run from the repository root: python3 guides-src/build.py  (rewrites guides/ and sitemap.xml).
Static pages in the "Tecla" style of /app/. The text lives in content*.py.
"""
import html
import json
import os
import re
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(__file__))
from content import GUIDES as _FIRST  # noqa: E402
from content_more import GUIDES_MORE  # noqa: E402
from content_ir import GUIDES_IR  # noqa: E402
from content_help import GUIDES_HELP  # noqa: E402
from content_start import GUIDES_START  # noqa: E402

# Pillar first, then getting started and names, then the ones people search for most.
GUIDES = (GUIDES_IR[:1] + GUIDES_START[:2] + GUIDES_IR[1:2] + GUIDES_HELP[:2] + GUIDES_MORE[:3] + _FIRST[:1] + GUIDES_IR[2:]
          + _FIRST[1:] + GUIDES_MORE[3:] + GUIDES_START[2:3] + GUIDES_HELP[2:] + GUIDES_START[3:])

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'guides')
SITE = 'https://dosync.dev'
TODAY = date.today().isoformat()
PLAY = ('https://play.google.com/store/apps/details?id=dev.dosync.app&amp;referrer='
        'utm_source%3Ddosync.dev%26utm_medium%3Dweb%26utm_campaign%3Dguia-{key}')

LOGO = ('<svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#1E1E1C"/>'
        '<g transform="translate(.5 1)"><path d="M14 10h14c13 0 21 8 21 21s-8 21-21 21H14z" fill="#F4F3EF"/>'
        '<circle cx="29" cy="31" r="8" fill="#F26B1D"/></g></svg>')
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' "
           "height='64' rx='14' fill='%231E1E1C'/%3E%3Cg transform='translate(.5 1)'%3E%3Cpath d='M14 10h14c13 0 21 8 21 "
           "21s-8 21-21 21H14z' fill='%23F4F3EF'/%3E%3Ccircle cx='29' cy='31' r='8' fill='%23F26B1D'/%3E%3C/g%3E%3C/svg%3E")

T = {
  'en': {'protocol': 'Protocol', 'concepts': 'Concepts', 'guides': 'Guides', 'guide': 'Guide', 'min': 'min read',
         'all': 'All guides', 'more': 'More guides', 'skip': 'Skip to content',
         'cta_h': 'Try DoSync, free', 'cta_p': 'A free Android app for your lights, ACs, TVs and appliances, in your own words. No account of ours, no extra hardware: your phone is the hub.',
         'cta_btn': 'Get it on Google Play', 'cta_more': 'More about the app',
         'idx_title': 'DoSync guides: smart home with your phone as the hub',
         'idx_desc': 'Step-by-step guides: problems and fixes, what to say without AI, scenes and routines, 10 routines to copy, an old phone as a smart home hub, your AC from your phone, Smart Life, WiZ, Shelly and Hue in one app, and more.',
         'privacy': 'Privacy', 'contact': 'Contact', 'note': 'DoSync App is free; its source code is not public.'},
  'es': {'protocol': 'Protocolo', 'concepts': 'Conceptos', 'guides': 'Guías', 'guide': 'Guía', 'min': 'min de lectura',
         'all': 'Todas las guías', 'more': 'Más guías', 'skip': 'Ir al contenido',
         'cta_h': 'Prueba DoSync, gratis', 'cta_p': 'Una app gratis para Android para tus luces, aires, teles y electrodomésticos, diciendo lo que quieres. Sin cuenta nuestra y sin comprar nada: tu teléfono es el hub.',
         'cta_btn': 'Bajarla de Google Play', 'cta_more': 'Más sobre la app',
         'idx_title': 'Guías de DoSync: casa inteligente con tu teléfono como hub',
         'idx_desc': 'Guías paso a paso: problemas y soluciones, qué decir sin IA, escenas y rutinas, 10 rutinas para copiar, un teléfono viejo como hub, el aire desde el celular, Smart Life, WiZ, Shelly y Hue en una app, y más.',
         'privacy': 'Privacidad', 'contact': 'Contacto', 'note': 'DoSync App es gratis; su código no es público.'},
}

CSS = r'''
:root{--wall:#E4E2DD;--plate:#F4F3EF;--edge:#CFCDC6;--ink:#1E1E1C;--on-ink:#F4F3EF;--text:#1E1E1C;--muted:#5F5E5A;--faint:#7A7872;--pilot:#F26B1D;--pilot-text:#B5470A;--font:'Archivo',system-ui,sans-serif}
@media (prefers-color-scheme: dark){:root{--wall:#151513;--plate:#22221F;--edge:#0B0B0A;--ink:#ECEAE4;--on-ink:#151513;--text:#ECEAE4;--muted:#A3A19A;--faint:#7A7872;--pilot-text:#F28A4B}}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:var(--font);color:var(--text);background:var(--wall);font-size:17px;line-height:1.7;-webkit-font-smoothing:antialiased}
a{color:var(--pilot-text);text-decoration:underline;text-decoration-thickness:1.5px;text-underline-offset:3px}
a:hover{color:var(--text)}
.skip-link{position:absolute;left:-999px;top:8px;background:var(--ink);color:var(--on-ink);padding:8px 12px;border-radius:6px}
.skip-link:focus{left:8px}
code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.86em;background:var(--plate);padding:1px 6px;border-radius:4px;overflow-wrap:anywhere}
html[data-lang="es"] [lang="en"]:not(html),html[data-lang="en"] [lang="es"]:not(html){display:none !important}
nav{position:sticky;top:0;z-index:100;display:flex;align-items:center;justify-content:space-between;padding:0 40px;height:64px;background:color-mix(in srgb,var(--wall) 92%,transparent);backdrop-filter:blur(8px)}
.nav-logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--text)}
.nav-logo svg{width:30px;height:30px;flex:none}
.wordmark{display:inline-flex;align-items:center;font-weight:800;font-size:24px;letter-spacing:-1.2px;line-height:1}
.wordmark .o{width:16px;height:16px;border:3.5px solid currentColor;border-radius:50%;margin:3px 1px 0;display:inline-flex;align-items:center;justify-content:center}
.wordmark .o::after{content:"";width:5px;height:5px;border-radius:50%;background:var(--pilot)}
.nav-links{display:flex;gap:22px;align-items:center}
.nav-links a{font-size:14px;font-weight:600;color:var(--muted);text-decoration:none}
.nav-links a:hover{color:var(--text)}
.nav-links a.active{color:var(--text);display:inline-flex;align-items:center;gap:7px}
.nav-links a.active::before{content:"";width:7px;height:7px;border-radius:50%;background:var(--pilot)}
.lang-switch{display:inline-flex;background:var(--plate);border-bottom:3px solid var(--edge);border-radius:6px;overflow:hidden}
.lang-switch a,.lang-switch button{background:none;border:none;color:var(--muted);font:600 12px var(--font);padding:6px 11px;cursor:pointer;letter-spacing:1px;text-decoration:none}
.lang-switch [aria-current="true"],.lang-switch [aria-pressed="true"]{background:var(--ink);color:var(--on-ink)}
.wrap{max-width:760px;margin:0 auto;padding:0 24px}
.crumbs{font-size:13px;font-weight:600;color:var(--faint);margin:40px 0 18px}
.crumbs a{color:var(--muted);text-decoration:none}
.eyebrow{font-size:12px;font-weight:600;color:var(--muted);letter-spacing:1.5px;text-transform:uppercase;margin-bottom:14px}
h1{font-size:46px;line-height:1.05;letter-spacing:-1.8px;margin-bottom:22px;font-weight:900}
h2{font-size:26px;line-height:1.15;letter-spacing:-.8px;margin:44px 0 12px;font-weight:800}
h2[id]{scroll-margin-top:84px}
h3{font-size:17px;font-weight:800;margin-bottom:8px}
p{color:var(--muted);margin-bottom:14px}
.lead{font-size:19px;line-height:1.6}
article ul{margin:0 0 16px 22px;color:var(--muted)}
article li{margin-bottom:7px}
article strong{color:var(--text)}
ol.steps{list-style:none;counter-reset:s;margin:14px 0 18px}
ol.steps li{counter-increment:s;position:relative;padding:14px 16px 14px 58px;margin-bottom:10px;background:var(--plate);border-bottom:3px solid var(--edge);border-radius:6px;color:var(--muted)}
ol.steps li::before{content:counter(s);position:absolute;left:16px;top:14px;width:28px;height:28px;border-radius:50%;background:var(--ink);color:var(--on-ink);font-size:14px;font-weight:800;display:flex;align-items:center;justify-content:center}
.note{background:var(--plate);border-left:4px solid var(--pilot);border-radius:6px;padding:12px 16px;font-size:15.5px}
.say{font-size:14px;font-weight:600;color:var(--on-ink);background:var(--ink);border-radius:20px;padding:2px 11px;display:inline-block;margin:2px 4px 4px 0;white-space:nowrap}
.compare{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:16px 0}
.card{background:var(--plate);border-bottom:4px solid var(--edge);border-radius:6px;padding:20px}
.card ul{margin-bottom:0;font-size:15.5px}
.cta{margin:52px 0 20px;background:var(--ink);border-radius:6px;padding:28px}
.cta h2{color:var(--on-ink);margin:0 0 8px}
.cta p{color:color-mix(in srgb,var(--on-ink) 72%,transparent)}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin-top:18px}
.btn{display:inline-flex;align-items:center;font-size:15px;font-weight:600;padding:12px 22px;border-radius:28px;border:2px solid var(--on-ink);color:var(--on-ink);text-decoration:none}
.btn:hover{color:var(--on-ink);opacity:.85}
.btn.primary{background:var(--pilot);border-color:var(--pilot);color:#1E1E1C}
.list{list-style:none;margin:16px 0 0 0 !important}
.list li{margin:0 0 10px}
.list a{display:block;background:var(--plate);border-bottom:4px solid var(--edge);border-radius:6px;padding:18px 20px;text-decoration:none;color:var(--text)}
.list a:hover{transform:translateY(1.5px)}
.list b{display:block;font-size:18px;font-weight:800;letter-spacing:-.3px}
.list span{display:block;font-size:14.5px;color:var(--muted);margin-top:4px;line-height:1.55}
.list small{display:block;font-size:12px;font-weight:600;color:var(--faint);margin-top:8px;letter-spacing:.5px;text-transform:uppercase}
footer{margin-top:72px;padding:40px 0;background:var(--ink)}
.footer-inner{max-width:1100px;margin:0 auto;padding:0 40px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:20px}
.footer-links{display:flex;gap:24px;flex-wrap:wrap}
.footer-links a{font-size:13px;font-weight:600;color:var(--on-ink);text-decoration:none}
.footer-links a:hover{color:var(--pilot)}
.footer-copy{font-size:12px;color:color-mix(in srgb,var(--on-ink) 60%,transparent)}
@media(max-width:900px){nav{padding:0 16px}.nav-links{gap:14px}.nav-links a.hide-sm{display:none}h1{font-size:34px;letter-spacing:-1.2px}h2{font-size:22px}.compare{grid-template-columns:1fr}.footer-inner{padding:0 16px}}
'''


def nav_menu(lang, current):
    """The "DoSync App" item with its App / Guides menu. current: 'app' or 'guides'."""
    t = T[lang]
    app_cls = ' class="active"' if current == 'app' else ''
    gd_cls = ' class="active"' if current == 'guides' else ''
    main_cls = ' class="active"' if current else ''
    return (f'<div class="nav-menu">'
            f'<a href="/app/"{main_cls}>DoSync App</a>'
            f'<button type="button" class="nav-caret" aria-expanded="false" aria-label="{"Menú de la app" if lang == "es" else "App menu"}">▾</button>'
            f'<div class="nav-drop"><a href="/app/{"?lang=es" if lang == "es" else ""}"{app_cls}>App</a>'
            f'<a href="/guides/{"?lang=es" if lang == "es" else ""}"{gd_cls}>{t["guides"]}</a></div></div>')


NAV_JS = ('<script>document.querySelectorAll(".nav-caret").forEach(function(b){b.addEventListener("click",function(){'
          'var m=b.parentNode,o=m.classList.toggle("open");b.setAttribute("aria-expanded",String(o));});});'
          'document.addEventListener("click",function(e){document.querySelectorAll(".nav-menu.open").forEach(function(m){'
          'if(!m.contains(e.target)){m.classList.remove("open");m.querySelector(".nav-caret").setAttribute("aria-expanded","false");}});});</script>')


def head(lang, title, desc, url, alternates, extra=''):
    alt = ''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{u}">' for l, u in alternates)
    if alternates:
        alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}{alternates[0][1]}">'
    e = html.escape
    return f'''<!DOCTYPE html>
<html lang="{lang}" data-lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{url}">
{alt}
<meta property="og:type" content="article">
<meta property="og:site_name" content="DoSync">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/app/img/og.png">
<meta property="og:url" content="{SITE}{url}">
<meta property="og:locale" content="{'es_ES' if lang == 'es' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/app/img/og.png">
<meta name="theme-color" content="#E4E2DD" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#151513" media="(prefers-color-scheme: dark)">
<link rel="icon" type="image/svg+xml" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/guides/guides.css">
<link rel="stylesheet" href="/nav-menu.css">
{extra}</head>
<body>
<a href="#main" class="skip-link">{T[lang]["skip"]}</a>
'''


def nav(lang, switch):
    t = T[lang]
    return f'''<nav>
  <a class="nav-logo" href="/" aria-label="DoSync">{LOGO}<span class="wordmark" aria-hidden="true">d<span class="o"></span>sync</span></a>
  <div class="nav-links">
    <a href="/" class="hide-sm">{t["protocol"]}</a>
    <a href="/concepts" class="hide-sm">{t["concepts"]}</a>
    {nav_menu(lang, 'guides')}
    <span class="lang-switch" role="group" aria-label="Idioma / Language">{switch}</span>
  </div>
</nav>
'''


def footer(lang):
    t = T[lang]
    return f'''<footer>
  <div class="footer-inner">
    <div class="footer-links">
      <a href="/app/{"?lang=es" if lang == "es" else ""}">DoSync App</a>
      <a href="/guides/{"?lang=es" if lang == "es" else ""}">{t["guides"]}</a>
      <a href="https://giulianireg-spec.github.io/dosync-adapters/privacidad/">{t["privacy"]}</a>
      <a href="mailto:rgiuliani@dosync.dev">{t["contact"]}</a>
    </div>
    <div class="footer-copy">© 2026 Rodrigo Giuliani · {t["note"]}</div>
  </div>
</footer>
{NAV_JS}
</body>
</html>
'''


def guide_page(g, lang):
    other = 'es' if lang == 'en' else 'en'
    d, o, t = g[lang], g[other], T[lang]
    url, ourl = f'/guides/{d["slug"]}/', f'/guides/{o["slug"]}/'
    ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': d['title'], 'description': d['desc'],
          'inLanguage': lang, 'author': {'@type': 'Person', 'name': 'Rodrigo Giuliani'},
          'publisher': {'@type': 'Organization', 'name': 'DoSync', 'url': SITE},
          'dateModified': TODAY, 'mainEntityOfPage': SITE + url, 'image': SITE + '/app/img/og.png'}
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    en_url, es_url = (url, ourl) if lang == 'en' else (ourl, url)
    switch = (f'<a href="{es_url}" hreflang="es" aria-current="{str(lang == "es").lower()}">ES</a>'
              f'<a href="{en_url}" hreflang="en" aria-current="{str(lang == "en").lower()}">EN</a>')
    q = '?lang=es' if lang == 'es' else ''
    more = ''.join(f'<li><a href="/guides/{x[lang]["slug"]}/"><b>{x[lang]["short"]}</b><span>{html.escape(x[lang]["desc"])}</span></a></li>'
                   for x in GUIDES if x['key'] != g['key'])
    body = d['body'].strip()
    return (head(lang, f'{d["title"]} · DoSync', d['desc'], url, [('en', en_url), ('es', es_url)], extra)
            + nav(lang, switch) + f'''<main id="main" class="wrap">
<p class="crumbs"><a href="/guides/{q}">{t["guides"]}</a> ›</p>
<article>
<p class="eyebrow">{t["guide"]} · {d["minutes"]} {t["min"]}</p>
<h1>{d["title"]}</h1>
{body}
</article>
<aside class="cta">
  <h2>{t["cta_h"]}</h2>
  <p>{t["cta_p"]}</p>
  <div class="btns"><a class="btn primary" href="{PLAY.format(key=g["key"])}">{t["cta_btn"]}</a><a class="btn" href="/app/{q}">{t["cta_more"]}</a></div>
</aside>
<h2>{t["more"]}</h2>
<ul class="list">{more}</ul>
</main>
''' + footer(lang))


def index_page():
    def items(lang):
        t = T[lang]
        return ''.join(f'<li><a href="/guides/{g[lang]["slug"]}/"><b>{g[lang]["title"]}</b>'
                       f'<span>{html.escape(g[lang]["desc"])}</span><small>{g[lang]["minutes"]} {t["min"]}</small></a></li>'
                       for g in GUIDES)
    switch = ('<button type="button" data-set-lang="es" aria-pressed="false">ES</button>'
              '<button type="button" data-set-lang="en" aria-pressed="true">EN</button>')
    page = head('en', T['en']['idx_title'], T['en']['idx_desc'], '/guides/', []) + nav('en', switch)
    # One index for both languages, like /app/: the English nav labels become bilingual pairs.
    page = page.replace(f'>{T["en"]["protocol"]}<', '><span lang="es">Protocolo</span><span lang="en">Protocol</span><')
    page = page.replace(f'>{T["en"]["concepts"]}<', '><span lang="es">Conceptos</span><span lang="en">Concepts</span><')
    page = page.replace('>Guides</a></div>', '><span lang="es">Guías</span><span lang="en">Guides</span></a></div>')
    page = page.replace('href="/app/">App', 'href="/app/">App')
    page += f'''<main id="main" class="wrap">
<p class="crumbs"><a href="/app/">DoSync App</a> ›</p>
<h1 lang="en">Guides</h1><h1 lang="es">Guías</h1>
<p class="lead" lang="en">How to run your home with DoSync, step by step: your phone as the hub, no extra hardware, in your own words.</p>
<p class="lead" lang="es">Cómo manejar tu casa con DoSync, paso a paso: tu teléfono como hub, sin comprar nada, diciendo lo que quieres.</p>
<ul class="list" lang="en">{items("en")}</ul>
<ul class="list" lang="es">{items("es")}</ul>
<aside class="cta">
  <h2 lang="en">{T["en"]["cta_h"]}</h2><h2 lang="es">{T["es"]["cta_h"]}</h2>
  <p lang="en">{T["en"]["cta_p"]}</p><p lang="es">{T["es"]["cta_p"]}</p>
  <div class="btns"><a class="btn primary" href="{PLAY.format(key="indice")}"><span lang="en">{T["en"]["cta_btn"]}</span><span lang="es">{T["es"]["cta_btn"]}</span></a><a class="btn" href="/app/"><span lang="en">{T["en"]["cta_more"]}</span><span lang="es">{T["es"]["cta_more"]}</span></a></div>
</aside>
</main>
'''
    foot = footer('en')
    foot = foot.replace('>Guides</a>', '><span lang="es">Guías</span><span lang="en">Guides</span></a>')
    foot = foot.replace('>Privacy</a>', '><span lang="es">Privacidad</span><span lang="en">Privacy</span></a>')
    foot = foot.replace('>Contact</a>', '><span lang="es">Contacto</span><span lang="en">Contact</span></a>')
    foot = foot.replace(T['en']['note'], f'<span lang="es">{T["es"]["note"]}</span><span lang="en">{T["en"]["note"]}</span>')
    lang_js = '''<script>
(function () {
  var root = document.documentElement;
  var pick = function (l, keep) {
    root.setAttribute('data-lang', l); root.lang = l;
    document.title = l === 'es' ? %s : %s;
    document.querySelectorAll('[data-set-lang]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-set-lang') === l)); });
    document.querySelectorAll('.nav-drop a, .footer-links a[href^="/app/"], .footer-links a[href^="/guides/"], .btn[href="/app/"]').forEach(function (a) {
      var u = new URL(a.href); if (l === 'es') u.searchParams.set('lang', 'es'); else u.searchParams.delete('lang'); a.href = u.pathname + u.search; });
    if (keep) { var u = new URL(location.href); if (l === 'es') u.searchParams.set('lang', 'es'); else u.searchParams.delete('lang'); history.replaceState(null, '', u); }
  };
  pick(new URLSearchParams(location.search).get('lang') === 'es' ? 'es' : 'en');
  document.querySelectorAll('[data-set-lang]').forEach(function (b) { b.addEventListener('click', function () { pick(b.getAttribute('data-set-lang'), true); }); });
})();
</script>
''' % (json.dumps(T['es']['idx_title']), json.dumps(T['en']['idx_title']))
    return page + foot.replace('</body>', lang_js + '</body>')


def sitemap():
    path = os.path.join(ROOT, 'sitemap.xml')
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'\s*<url>\s*<loc>https://dosync\.dev/guides/.*?</url>', '', s, flags=re.S)
    add = [('/guides/', '0.8')] + [(f'/guides/{g[l]["slug"]}/', '0.7') for g in GUIDES for l in ('en', 'es')]
    urls = ''.join(f'\n  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>{p}</priority>\n  </url>'
                   for u, p in add)
    s = s.replace('\n</urlset>', urls + '\n</urlset>')
    open(path, 'w', encoding='utf-8').write(s)


def main():
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, 'guides.css'), 'w', encoding='utf-8').write(CSS.strip() + '\n')
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(index_page())
    for g in GUIDES:
        for lang in ('en', 'es'):
            d = os.path.join(OUT, g[lang]['slug'])
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(guide_page(g, lang))
    sitemap()
    print(f'{len(GUIDES) * 2} guías + índice en {OUT}')


if __name__ == '__main__':
    main()
