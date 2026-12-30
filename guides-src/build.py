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

# How the guides are grouped (a panel review, 19/12/2026): a beginner path in order, the troubleshooting
# guide on its own, then five topics with the advanced ones last and marked optional. Every guide is in
# exactly one place (checked in main()).
PATH = ['pillar', 'start', 'names', 'say', 'routines']
HELP = 'help'
SECTIONS = [
  ('daily', {'es': ('Para todos los días', 'Rutinas listas para copiar, tu casa a un toque y la app con letra grande.'),
             'en': ('Every day', 'Routines to copy, your home one tap away, and the app with large text.')},
   ['recipes', 'widget', 'access']),
  ('devices', {'es': ('Tus aparatos', 'Cómo sumar cada tipo de aparato: marcas, tele, aire, controles remotos, sensores, cámaras y cerraduras.'),
               'en': ('Your devices', 'How to add each kind of device: brands, TV, AC, remotes, sensors, cameras and locks.')},
   ['brands', 'tv', 'ac', 'irremote', 'broadlink', 'sensors', 'camera', 'doors']),
  ('away', {'es': ('Cuando no estás en casa', 'Avisos que te llegan afuera, y un hub para que tu casa siga respondiendo. Es opcional.'),
            'en': ("When you're away", 'Alerts that reach you outside, and a hub so your home keeps responding. Optional.')},
   ['security', 'offline', 'hub']),
  ('family', {'es': ('Familia, casas y teléfonos', 'Compartir tu casa, tener más de una, cambiar de teléfono sin perder nada y cómo se protegen tus datos.'),
              'en': ('Family, homes and phones', 'Share your home, have more than one, switch phones without losing anything, and how your data is protected.')},
   ['family', 'homes', 'phone', 'privacy']),
  ('advanced', {'es': ('Para ir más allá (opcional)', 'Home Assistant, una IA en tu computadora o una Raspberry Pi. Nada de esto hace falta para empezar.'),
                'en': ('Going further (optional)', "Home Assistant, an AI on your computer or a Raspberry Pi. You don't need any of this to start.")},
   ['ollama', 'ha', 'haconnect', 'pi']),
]
BY_KEY = {}   # filled in after GUIDES: key -> guide
SECTION_OF = {k: sid for sid, _, keys in SECTIONS for k in keys}
BY_KEY.update({g['key']: g for g in GUIDES})


def section_name(key, lang):
    if key in PATH:
        return T[lang]['start_sec']
    if key == HELP:
        return T[lang]['help_btn']
    return next(names[lang][0] for sid, names, keys in SECTIONS if key in keys)


def section_id(key):
    return 'start' if key in PATH else 'help' if key == HELP else SECTION_OF[key]


def next_of(key):
    """The guide that follows on the start path, and whether it is still part of the path."""
    i = PATH.index(key)
    return (PATH[i + 1], True) if i + 1 < len(PATH) else ('recipes', False)


def related(key):
    """Up to three guides to read next: the same topic first, then the basics."""
    if key in PATH:
        skip = {key, next_of(key)[0]}
        pool = [HELP, 'brands', 'recipes', 'say', 'names']
    elif key == HELP:
        skip, pool = {key}, ['start', 'names', 'say']
    else:
        keys = next(ks for sid, _, ks in SECTIONS if key in ks)
        i = keys.index(key)
        skip, pool = {key}, keys[i + 1:] + keys[:i] + [HELP, 'start']
    return [k for k in dict.fromkeys(pool) if k not in skip][:3]


def card(g, lang, minutes=True):
    d = g[lang]
    m = f'<small>{d["minutes"]} {T[lang]["min"]}</small>' if minutes else ''
    return f'<li><a href="/guides/{d["slug"]}/"><b>{d["short"]}</b><span>{html.escape(d["desc"])}</span>{m}</a></li>'

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'guides')
SITE = 'https://dosync.dev'
# The app's page in each language (app-src/build.py).
APP = {'en': '/app/', 'es': '/app/es/'}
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
         'privacy': 'Privacy', 'contact': 'Contact', 'note': 'DoSync App is free; its source code is not public.',
         'path_h': 'New here? Start here', 'path_p': "Five short guides, in order. That's all you need to run your home.",
         'path_total': 'min in all', 'step': 'Step {n} of {total}', 'next': 'Next step', 'then': 'What next',
         'help_h': 'Something not working?', 'help_p': 'What to check first when a device does not show up, a routine did not run or the app did not understand you.',
         'help_btn': 'Problems and fixes', 'topics': 'Topics', 'start_sec': 'Start here', 'related': 'You may also need',
         'see_all': 'See all the guides', 'video': 'How it looks in the app (no sound)', 'voice_video': 'How it works (with voice)',
         'video_alt': 'Video: {title}. Your browser can\'t play it here: <a href="{src}">download it</a>.', 'lead': 'How to run your home with DoSync, step by step. Start with the first five; the rest you read when you need them.',
         'search_label': 'Search the guides', 'search_ph': 'For example: Xiaomi, the AC, a routine that did not run',
         'no_hits': 'I found nothing with that. <a href="mailto:rgiuliani@dosync.dev?subject=DoSync">Write to me</a> and I\'ll help you.',
         'contact_h': "Didn't find what you were looking for?",
         'contact_p': "Write to me and I'll answer myself; I make DoSync. Tell me which phone you have and which device you want to use.",
         'contact_btn': 'Email rgiuliani@dosync.dev'},
  'es': {'protocol': 'Protocolo', 'concepts': 'Conceptos', 'guides': 'Guías', 'guide': 'Guía', 'min': 'min de lectura',
         'all': 'Todas las guías', 'more': 'Más guías', 'skip': 'Ir al contenido',
         'cta_h': 'Prueba DoSync, gratis', 'cta_p': 'Una app gratis para Android para tus luces, aires, teles y electrodomésticos, diciendo lo que quieres. Sin cuenta nuestra y sin comprar nada: tu teléfono es el hub.',
         'cta_btn': 'Bajarla de Google Play', 'cta_more': 'Más sobre la app',
         'idx_title': 'Guías de DoSync: casa inteligente con tu teléfono como hub',
         'idx_desc': 'Guías paso a paso: problemas y soluciones, qué decir sin IA, escenas y rutinas, 10 rutinas para copiar, un teléfono viejo como hub, el aire desde el celular, Smart Life, WiZ, Shelly y Hue en una app, y más.',
         'privacy': 'Privacidad', 'contact': 'Contacto', 'note': 'DoSync App es gratis; su código no es público.',
         'path_h': '¿Primera vez? Empieza aquí', 'path_p': 'Cinco guías cortas, en orden. Con eso ya manejas tu casa.',
         'path_total': 'min en total', 'step': 'Paso {n} de {total}', 'next': 'Siguiente paso', 'then': 'Y después',
         'help_h': '¿Algo no funciona?', 'help_p': 'Qué revisar primero cuando un aparato no aparece, una rutina no corrió o la app no te entendió.',
         'help_btn': 'Problemas y soluciones', 'topics': 'Temas', 'start_sec': 'Empieza aquí', 'related': 'Te puede servir',
         'see_all': 'Ver todas las guías', 'video': 'Así se ve en la app (sin sonido)', 'voice_video': 'Cómo funciona (con voz)',
         'video_alt': 'Video: {title}. Tu navegador no puede mostrarlo aquí: <a href="{src}">descárgalo</a>.', 'lead': 'Cómo manejar tu casa con DoSync, paso a paso. Empieza por las cinco primeras; las demás, cuando las necesites.',
         'search_label': 'Buscar en las guías', 'search_ph': 'Por ejemplo: Xiaomi, el aire, una rutina que no corrió',
         'no_hits': 'No encontré nada con eso. <a href="mailto:rgiuliani@dosync.dev?subject=DoSync">Escríbeme</a> y te ayudo.',
         'contact_h': '¿No encontraste lo que buscabas?',
         'contact_p': 'Escríbeme y te respondo yo, que hago DoSync. Cuéntame qué teléfono tienes y qué aparato quieres usar.',
         'contact_btn': 'Escribir a rgiuliani@dosync.dev'},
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
.wrap.wide{max-width:980px}
section[id],aside[id]{scroll-margin-top:84px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 0}
.chips a{font-size:14px;font-weight:600;color:var(--text);background:var(--plate);border-bottom:3px solid var(--edge);border-radius:20px;padding:6px 14px;text-decoration:none;line-height:1.4}
@media(max-width:600px){.chips{gap:6px}.chips a{font-size:13px;padding:4px 11px}}
.chips a:hover{color:var(--pilot-text)}
.path-box{margin:32px 0 0;background:var(--ink);border-radius:8px;padding:26px 24px}
.path-box h2{color:var(--on-ink);margin:0 0 6px}
.path-box p{color:color-mix(in srgb,var(--on-ink) 72%,transparent);margin-bottom:0}
ol.path{list-style:none;counter-reset:p;margin:16px 0 0}
ol.path li{counter-increment:p;margin-bottom:8px}
ol.path a{display:grid;grid-template-columns:28px 1fr;column-gap:14px;align-items:start;background:var(--plate);border-radius:6px;padding:14px 16px;text-decoration:none;color:var(--text)}
ol.path a:hover{transform:translateY(1.5px)}
ol.path a::before{content:counter(p);grid-row:1 / span 3;width:28px;height:28px;border-radius:50%;background:var(--pilot);color:#1E1E1C;font-weight:800;font-size:14px;display:flex;align-items:center;justify-content:center;margin-top:1px}
ol.path b,ol.path span,ol.path small{grid-column:2}
ol.path b{display:block;font-size:17px;font-weight:800;letter-spacing:-.2px;line-height:1.35}
ol.path span{display:block;font-size:14.5px;color:var(--muted);line-height:1.5;margin-top:2px}
ol.path small{display:block;font-size:12px;font-weight:600;color:var(--faint);margin-top:4px;letter-spacing:.5px;text-transform:uppercase}
.path-box .path-total{font-size:12px;font-weight:600;letter-spacing:.5px;text-transform:uppercase;margin-top:12px}
.callout{margin:18px 0 0;background:var(--plate);border-left:5px solid var(--pilot);border-radius:6px;padding:18px 20px}
.callout-in{display:flex;gap:14px 20px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.callout h2{font-size:20px;margin:0 0 2px}
.callout p{margin:0;font-size:15px;max-width:560px}
.btn.solid{background:var(--ink);border-color:var(--ink);color:var(--on-ink);white-space:nowrap}
.sec-p{margin-bottom:0}
.list.grid{display:grid;grid-template-columns:1fr;gap:10px}
.list.grid li{margin:0}
.list.grid a{height:100%}
@media(min-width:760px){.list.grid{grid-template-columns:1fr 1fr}}
.list.compact a{padding:14px 18px}
.list.compact b{font-size:16.5px;line-height:1.35}
.list.compact span,ol.path span{font-size:14px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.list.compact small{margin-top:6px}
.demo{margin:26px 0 10px;display:flex;flex-direction:column;align-items:center}
.demo video{display:block;width:100%;max-width:300px;height:auto;aspect-ratio:9/16;border-radius:10px;background:#1E1E1C}
.demo figcaption{font-size:13px;font-weight:600;color:var(--faint);margin-top:10px;text-align:center}
.next{display:block;margin:44px 0 0;background:var(--plate);border:2px solid var(--pilot);border-radius:8px;padding:18px 20px;text-decoration:none;color:var(--text)}
.next:hover{color:var(--text);transform:translateY(1.5px)}
.next small{display:block;font-size:12px;font-weight:700;color:var(--pilot-text);letter-spacing:1px;text-transform:uppercase}
.next b{display:block;font-size:20px;font-weight:800;letter-spacing:-.4px;margin:4px 0 2px}
.next b::after{content:" →"}
.next span{display:block;font-size:15px;color:var(--muted);line-height:1.55}
.all-link{display:inline-block;margin-top:16px;font-weight:600}
.search{margin:26px 0 0}
.search label{display:block;font-size:13px;font-weight:700;color:var(--muted);letter-spacing:1px;text-transform:uppercase;margin-bottom:8px}
.search input{width:100%;font:500 17px var(--font);color:var(--text);background:var(--plate);border:none;border-bottom:3px solid var(--edge);border-radius:6px;padding:14px 16px;-webkit-appearance:none;appearance:none}
.search input:focus{outline:3px solid var(--pilot);outline-offset:2px}
.search .list span{-webkit-line-clamp:3}
.search mark{background:color-mix(in srgb,var(--pilot) 30%,transparent);color:inherit;border-radius:2px}
.search .none{margin:14px 0 0;font-size:15px}
.contact{margin:44px 0 0;background:var(--plate);border-left:5px solid var(--pilot);border-radius:6px;padding:20px 22px}
.contact h2{font-size:20px;margin:0 0 4px}
.contact p{font-size:15px;margin:0 0 14px}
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
            f'<a href="{APP[lang]}"{main_cls}>DoSync App</a>'
            f'<button type="button" class="nav-caret" aria-expanded="false" aria-label="{"Menú de la app" if lang == "es" else "App menu"}">▾</button>'
            f'<div class="nav-drop"><a href="{APP[lang]}"{app_cls}>App</a>'
            f'<a href="/guides/{"?lang=es" if lang == "es" else ""}"{gd_cls}>{t["guides"]}</a>'
            f'<a href="/app/demo/?lang={"es" if lang == "es" else "en"}">{"Pruébala" if lang == "es" else "Try it"}</a></div></div>')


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
      <a href="{APP[lang]}">DoSync App</a>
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


VIDEO = os.path.join(OUT, 'video')


def video(g, lang):
    """A short demo recorded in the app, if there is one for this guide and language: guides/video/<key>-<lang>.mp4
    plus its poster .jpg. Nothing loads until it's played (preload none), so the page stays light."""
    name = f'{g["key"]}-{lang}'
    if not os.path.exists(os.path.join(VIDEO, name + '.mp4')):
        return '', None
    t, d = T[lang], g[lang]
    src, poster = f'/guides/video/{name}.mp4', f'/guides/video/{name}.jpg'
    tag = (f'<figure class="demo"><video controls muted playsinline preload="none" width="720" height="1280" poster="{poster}">'
           f'<source src="{src}" type="video/mp4">{t["video_alt"].format(title=html.escape(d["short"]), src=src)}</video>'
           f'<figcaption>{t["video"]}</figcaption></figure>\n')
    ld = {'@type': 'VideoObject', 'name': d['short'], 'description': d['desc'], 'inLanguage': lang,
          'thumbnailUrl': SITE + poster, 'contentUrl': SITE + src, 'uploadDate': TODAY}
    return tag, ld


def slugify(text):
    import unicodedata
    t = unicodedata.normalize('NFD', html.unescape(re.sub(r'<[^>]+>', '', text))).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:60] or 'seccion'


def with_ids(body):
    """Each <h2> without an id gets one from its text, so the search can send you to that part."""
    taken = set(re.findall(r'id="([^"]+)"', body))

    def one(m):
        base = slugify(m.group(1))
        i, sid = 2, base
        while sid in taken:
            sid, i = f'{base}-{i}', i + 1
        taken.add(sid)
        return f'<h2 id="{sid}">{m.group(1)}</h2>'
    return re.sub(r'<h2>(.*?)</h2>', one, body, flags=re.S)


def contact(lang, attrs=''):
    t = T[lang]
    return (f'<aside class="contact"{attrs}><h2>{t["contact_h"]}</h2><p>{t["contact_p"]}</p>'
            f'<a class="btn solid" href="mailto:rgiuliani@dosync.dev?subject=DoSync">{t["contact_btn"]}</a></aside>\n')


def plain(fragment):
    text = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<!--.*?-->', '', fragment, flags=re.S)))
    return re.sub(r'\s+', ' ', text).strip()


def search_index():
    """guides/search.json: one entry per part of each guide (the opening, then each <h2>), in both languages."""
    out = []
    for g in GUIDES:
        for lang in ('en', 'es'):
            d = g[lang]
            url = f'/guides/{d["slug"]}/'
            parts = re.split(r'(<h2 id="[^"]+">.*?</h2>)', with_ids(d['body'].strip()), flags=re.S)
            out.append({'l': lang, 'u': url, 'g': d['short'], 'h': '', 'x': plain(d['desc'] + ' ' + parts[0])})
            for i in range(1, len(parts) - 1, 2):
                m = re.match(r'<h2 id="([^"]+)">(.*?)</h2>', parts[i], flags=re.S)
                out.append({'l': lang, 'u': f'{url}#{m.group(1)}', 'g': d['short'], 'h': plain(m.group(2)), 'x': plain(parts[i + 1])})
    return json.dumps(out, ensure_ascii=False, separators=(',', ':'))


# The search on the index: it loads guides/search.json the first time you type, and looks only in the
# language you are reading. Every word has to be there (accents don't matter).
SEARCH_JS = r'''<script>
(function () {
  var box = document.getElementById('q'), hits = document.getElementById('hits'), none = document.getElementById('nohits');
  if (!box) return;
  var root = document.documentElement, data = null, loading = null;
  var ph = { es: box.getAttribute('data-ph-es'), en: box.getAttribute('data-ph-en') };
  var lang = function () { return root.getAttribute('data-lang') === 'es' ? 'es' : 'en'; };
  var setPh = function () { box.placeholder = ph[lang()]; };
  setPh();
  new MutationObserver(function () { setPh(); run(); }).observe(root, { attributes: true, attributeFilter: ['data-lang'] });
  var fold = function (s) { var o = ''; for (var i = 0; i < s.length; i++) o += s[i].normalize('NFD').charAt(0).toLowerCase(); return o; };
  var load = function () {
    if (!loading) loading = fetch('/guides/search.json').then(function (r) { return r.json(); }).then(function (list) {
      data = list.map(function (e) { e.ng = fold(e.g); e.nh = fold(e.h); e.nx = fold(e.x); return e; }); run();
    }).catch(function () { loading = null; });
    return loading;
  };
  var mark = function (el, text, words) {
    var n = fold(text), i = 0;
    while (i < text.length) {
      var at = -1, len = 0;
      words.forEach(function (w) { var j = n.indexOf(w, i); if (j >= 0 && (at < 0 || j < at)) { at = j; len = w.length; } });
      if (at < 0) { el.appendChild(document.createTextNode(text.slice(i))); break; }
      el.appendChild(document.createTextNode(text.slice(i, at)));
      var m = document.createElement('mark'); m.textContent = text.slice(at, at + len); el.appendChild(m);
      i = at + len;
    }
  };
  var run = function () {
    var q = fold(box.value).split(/[^a-z0-9]+/).filter(function (w) { return w.length > 1; });
    hits.textContent = ''; none.hidden = true;
    if (!q.length) return;
    if (!data) { load(); return; }
    var l = lang(), found = [];
    data.forEach(function (e) {
      if (e.l !== l) return;
      var all = e.ng + ' ' + e.nh + ' ' + e.nx, score = 0;
      for (var k = 0; k < q.length; k++) {
        var w = q[k];
        if (all.indexOf(w) < 0) return;
        score += (e.ng.indexOf(w) >= 0 ? 6 : 0) + (e.nh.indexOf(w) >= 0 ? 4 : 0) + Math.min(3, e.nx.split(w).length - 1);
      }
      found.push({ e: e, s: score });
    });
    found.sort(function (a, b) { return b.s - a.s; });
    found.slice(0, 8).forEach(function (f) {
      var e = f.e, li = document.createElement('li'), a = document.createElement('a'), b = document.createElement('b'), sp = document.createElement('span');
      a.href = e.u;
      mark(b, e.h ? e.g + ' · ' + e.h : e.g, q);
      // El fragmento, alrededor de la palabra buscada más rara en esa parte ("xiaomi", no "rutina").
      var at = -1, few = 1e9; q.forEach(function (w) { var c = e.nx.split(w).length - 1; if (c > 0 && c < few) { few = c; at = e.nx.indexOf(w); } });
      var from = Math.max(0, at - 60), snip = (from ? '… ' : '') + e.x.slice(from, from + 200) + (from + 200 < e.x.length ? ' …' : '');
      mark(sp, snip, q);
      a.appendChild(b); a.appendChild(sp); li.appendChild(a); hits.appendChild(li);
    });
    none.hidden = found.length > 0;
  };
  box.addEventListener('focus', load);
  box.addEventListener('input', run);
})();
</script>
'''


def guide_page(g, lang):
    other = 'es' if lang == 'en' else 'en'
    d, o, t = g[lang], g[other], T[lang]
    url, ourl = f'/guides/{d["slug"]}/', f'/guides/{o["slug"]}/'
    ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': d['title'], 'description': d['desc'],
          'inLanguage': lang, 'author': {'@type': 'Person', 'name': 'Rodrigo Giuliani'},
          'publisher': {'@type': 'Organization', 'name': 'DoSync', 'url': SITE},
          'dateModified': TODAY, 'mainEntityOfPage': SITE + url, 'image': SITE + '/app/img/og.png'}
    demo, vld = video(g, lang)
    if vld:
        ld['video'] = vld
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    en_url, es_url = (url, ourl) if lang == 'en' else (ourl, url)
    switch = (f'<a href="{es_url}" hreflang="es" aria-current="{str(lang == "es").lower()}">ES</a>'
              f'<a href="{en_url}" hreflang="en" aria-current="{str(lang == "en").lower()}">EN</a>')
    q = '?lang=es' if lang == 'es' else ''
    key = g['key']
    # At the end: the next step (on the start path), then three related guides, not the whole list.
    nxt = ''
    if key in PATH:
        nk, on_path = next_of(key)
        nd = BY_KEY[nk][lang]
        label = t['next'] if on_path else t['then']
        nxt = (f'<a class="next" href="/guides/{nd["slug"]}/"><small>{label}</small><b>{nd["short"]}</b>'
               f'<span>{html.escape(nd["desc"])}</span></a>\n')
    more = ''.join(card(BY_KEY[k], lang, minutes=False) for k in related(key))
    eyebrow = (t['step'].format(n=PATH.index(key) + 1, total=len(PATH)) if key in PATH else t['guide'])
    crumb = f'<a href="/guides/{q}">{t["guides"]}</a> › <a href="/guides/{q}#{section_id(key)}">{section_name(key, lang)}</a>'
    body = with_ids(d['body'].strip())
    if demo:
        # Right after the lead paragraph: what the guide is about, then what it looks like.
        cut = body.index('</p>') + len('</p>') if body.startswith('<p class="lead">') else 0
        body = body[:cut] + '\n' + demo + body[cut:].lstrip('\n')
    # A video with voice where the text asks for one, <!--voice-video:name-->: guides/video/<key>-<name>-<lang>.mp4
    # (the backups one, 27/12/2026). Not muted, unlike the demos. Without the file, nothing.
    def voice(m):
        name = f'{key}-{m.group(1)}-{lang}'
        if not os.path.exists(os.path.join(VIDEO, name + '.mp4')):
            return ''
        src, poster = f'/guides/video/{name}.mp4', f'/guides/video/{name}.jpg'
        return (f'<figure class="demo"><video controls playsinline preload="none" width="720" height="1280" poster="{poster}">'
                f'<source src="{src}" type="video/mp4">{t["video_alt"].format(title=html.escape(d["short"]), src=src)}</video>'
                f'<figcaption>{t["voice_video"]}</figcaption></figure>')
    body = re.sub(r'<!--voice-video:([a-z0-9-]+)-->', voice, body)
    return (head(lang, f'{d["title"]} · DoSync', d['desc'], url, [('en', en_url), ('es', es_url)], extra)
            + nav(lang, switch) + f'''<main id="main" class="wrap">
<p class="crumbs">{crumb}</p>
<article>
<p class="eyebrow">{eyebrow} · {d["minutes"]} {t["min"]}</p>
<h1>{d["title"]}</h1>
{body}
</article>
{nxt}<aside class="cta">
  <h2>{t["cta_h"]}</h2>
  <p>{t["cta_p"]}</p>
  <div class="btns"><a class="btn primary" href="{PLAY.format(key=g["key"])}">{t["cta_btn"]}</a><a class="btn" href="{APP[lang]}">{t["cta_more"]}</a></div>
</aside>
<h2>{t["related"]}</h2>
<ul class="list compact">{more}</ul>
<a class="all-link" href="/guides/{q}">{t["see_all"]} →</a>
{contact(lang)}</main>
''' + footer(lang))


def index_page():
    def both(make):
        """The index serves both languages (like /app/): each block twice, one shown per language."""
        return make('en') + make('es')

    def chips(lang):
        t = T[lang]
        links = [('start', t['start_sec'])] + [(sid, names[lang][0]) for sid, names, _ in SECTIONS] + [('help', t['help_h'])]
        return (f'<div class="chips" role="navigation" lang="{lang}" aria-label="{t["topics"]}">'
                + ''.join(f'<a href="#{sid}">{html.escape(name)}</a>' for sid, name in links) + '</div>')

    def path(lang):
        t = T[lang]
        total = sum(int(BY_KEY[k][lang]['minutes']) for k in PATH)
        steps = ''.join(card(BY_KEY[k], lang) for k in PATH)
        return (f'<div lang="{lang}"><h2>{t["path_h"]}</h2><p>{t["path_p"]}</p><ol class="path">{steps}</ol>'
                f'<p class="path-total">{total} {t["path_total"]}</p></div>')

    def help_box(lang):
        t, h = T[lang], BY_KEY[HELP][lang]
        return (f'<div lang="{lang}" class="callout-in"><div><h2>{t["help_h"]}</h2><p>{t["help_p"]}</p></div>'
                f'<a class="btn solid" href="/guides/{h["slug"]}/">{t["help_btn"]} →</a></div>')

    def section(sid, names, keys):
        def one(lang):
            return (f'<div lang="{lang}"><h2>{html.escape(names[lang][0])}</h2><p class="sec-p">{names[lang][1]}</p>'
                    f'<ul class="list grid compact">{"".join(card(BY_KEY[k], lang) for k in keys)}</ul></div>')
        return f'<section id="{sid}">{both(one)}</section>\n'

    switch = ('<button type="button" data-set-lang="es" aria-pressed="false">ES</button>'
              '<button type="button" data-set-lang="en" aria-pressed="true">EN</button>')
    page = head('en', T['en']['idx_title'], T['en']['idx_desc'], '/guides/', []) + nav('en', switch)
    # One index for both languages, like /app/: the English nav labels become bilingual pairs.
    page = page.replace(f'>{T["en"]["protocol"]}<', '><span lang="es">Protocolo</span><span lang="en">Protocol</span><')
    page = page.replace(f'>{T["en"]["concepts"]}<', '><span lang="es">Conceptos</span><span lang="en">Concepts</span><')
    page = page.replace('>Guides</a></div>', '><span lang="es">Guías</span><span lang="en">Guides</span></a></div>')
    page = page.replace('href="/app/">App', 'href="/app/">App')
    page += f'''<main id="main" class="wrap wide">
<p class="crumbs"><a href="/app/">DoSync App</a> ›</p>
<h1 lang="en">Guides</h1><h1 lang="es">Guías</h1>
<p class="lead" lang="en">{T["en"]["lead"]}</p>
<p class="lead" lang="es">{T["es"]["lead"]}</p>
<div class="search" role="search">
<label for="q"><span lang="en">{T["en"]["search_label"]}</span><span lang="es">{T["es"]["search_label"]}</span></label>
<input id="q" type="search" autocomplete="off" spellcheck="false" enterkeyhint="search" data-ph-en="{html.escape(T["en"]["search_ph"])}" data-ph-es="{html.escape(T["es"]["search_ph"])}" placeholder="{html.escape(T["en"]["search_ph"])}">
<ul id="hits" class="list compact" aria-live="polite"></ul>
<p id="nohits" class="none" hidden><span lang="en">{T["en"]["no_hits"]}</span><span lang="es">{T["es"]["no_hits"]}</span></p>
</div>
{both(chips)}
<section id="start" class="path-box">{both(path)}</section>
<aside id="help" class="callout">{both(help_box)}</aside>
{"".join(section(sid, names, keys) for sid, names, keys in SECTIONS)}<aside class="cta">
  <h2 lang="en">{T["en"]["cta_h"]}</h2><h2 lang="es">{T["es"]["cta_h"]}</h2>
  <p lang="en">{T["en"]["cta_p"]}</p><p lang="es">{T["es"]["cta_p"]}</p>
  <div class="btns"><a class="btn primary" href="{PLAY.format(key="indice")}"><span lang="en">{T["en"]["cta_btn"]}</span><span lang="es">{T["es"]["cta_btn"]}</span></a><a class="btn" href="/app/"><span lang="en">{T["en"]["cta_more"]}</span><span lang="es">{T["es"]["cta_more"]}</span></a></div>
</aside>
{contact('en', ' lang="en"')}{contact('es', ' lang="es"')}</main>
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
    document.querySelectorAll('.nav-menu > a, .nav-drop a, .crumbs a, .footer-links a[href^="/app/"], .footer-links a[href^="/guides/"], .btn[href^="/app/"]').forEach(function (a) {
      var u = new URL(a.href); if (u.pathname === '/app/' || u.pathname === '/app/es/') { a.href = l === 'es' ? '/app/es/' : '/app/'; return; }
      if (l === 'es' || u.pathname === '/app/demo/') u.searchParams.set('lang', l); else u.searchParams.delete('lang'); a.href = u.pathname + u.search; });
    if (keep) { var u = new URL(location.href); if (l === 'es') u.searchParams.set('lang', 'es'); else u.searchParams.delete('lang'); history.replaceState(null, '', u); }
  };
  pick(new URLSearchParams(location.search).get('lang') === 'es' ? 'es' : 'en');
  document.querySelectorAll('[data-set-lang]').forEach(function (b) { b.addEventListener('click', function () { pick(b.getAttribute('data-set-lang'), true); }); });
})();
</script>
''' % (json.dumps(T['es']['idx_title']), json.dumps(T['en']['idx_title']))
    return page + foot.replace('</body>', lang_js + SEARCH_JS + '</body>')


def sitemap():
    path = os.path.join(ROOT, 'sitemap.xml')
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'\s*<url>\s*<loc>https://dosync\.dev/(guides/|app/es/).*?</url>', '', s, flags=re.S)
    add = [('/app/es/', '0.9'), ('/guides/', '0.8')] + [(f'/guides/{g[l]["slug"]}/', '0.7') for g in GUIDES for l in ('en', 'es')]
    urls = ''.join(f'\n  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>{p}</priority>\n  </url>'
                   for u, p in add)
    s = s.replace('\n</urlset>', urls + '\n</urlset>')
    open(path, 'w', encoding='utf-8').write(s)


def main():
    placed = PATH + [HELP] + [k for _, _, keys in SECTIONS for k in keys]
    missing, twice = set(BY_KEY) - set(placed), {k for k in placed if placed.count(k) > 1}
    if missing or twice or set(placed) - set(BY_KEY):
        sys.exit(f'Guías sin tema: {sorted(missing)}; repetidas: {sorted(twice)}; desconocidas: {sorted(set(placed) - set(BY_KEY))}')
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, 'guides.css'), 'w', encoding='utf-8').write(CSS.strip() + '\n')
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(index_page())
    open(os.path.join(OUT, 'search.json'), 'w', encoding='utf-8').write(search_index())
    for g in GUIDES:
        for lang in ('en', 'es'):
            d = os.path.join(OUT, g[lang]['slug'])
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(guide_page(g, lang))
    sitemap()
    print(f'{len(GUIDES) * 2} guías + índice en {OUT}')


if __name__ == '__main__':
    main()
