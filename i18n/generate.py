#!/usr/bin/env python3
"""Build static regional pages; fail when any visible source copy is untranslated."""
from pathlib import Path
import html,json,re
ROOT=Path(__file__).resolve().parents[1]
SOURCE=Path(__file__).resolve().parent
LOCALES=('en','pt-PT','pt-BR')
PAGES=('index.html','support/index.html','privacy/index.html','terms/index.html')
BASE='https://truizlop.github.io/morphio-landing/'
LABELS={'en':'English','pt-PT':'Português (Portugal)','pt-BR':'Português (Brasil)'}

def translate(source, strings):
    blocks=re.split(r'(<(?:style|script)\b[^>]*>.*?</(?:style|script)>)',source,flags=re.S)
    def text(value):
        stripped=value.strip()
        if not stripped:return value
        if stripped not in strings:raise ValueError(f'Missing translation: {stripped!r}')
        return value[:len(value)-len(value.lstrip())]+html.escape(html.unescape(strings[stripped]),quote=False)+value[len(value.rstrip()):]
    def tag(value):
        def attribute(m):
            key,val=m.groups()
            if val.startswith(('https://','width=')):return m.group(0)
            if val not in strings:raise ValueError(f'Missing {key} translation: {val!r}')
            return f'{key}="{html.escape(strings[val],quote=True)}"'
        return re.sub(r'(alt|aria-label|content)="([^"]*)"',attribute,value)
    for n in range(0,len(blocks),2):
        pieces=re.split(r'(<[^>]*>)',blocks[n])
        blocks[n]=''.join(tag(piece) if piece.startswith('<') else text(piece) for piece in pieces)
    return ''.join(blocks)

def build():
  for locale in LOCALES:
    strings={} if locale=='en' else json.loads((SOURCE/'locales'/f'{locale}.json').read_text())
    for page in PAGES:
      route=page.removesuffix('index.html')
      source=(SOURCE/'templates'/page).read_text()
      if locale!='en':source=translate(source,strings)
      prefix=('' if locale=='en' else locale+'/')
      rel='../'*(len(Path(prefix+page).parts)-1)
      source=source.replace('<html lang="en">',f'<html lang="{locale}">')
      if locale!='en':
        if not route: source=source.replace('="assets/','="../assets/')
        else: source=source.replace('href="../legal.css"','href="../../legal.css"')
        # Regional pages only show authentic captures from that app locale.
        source=source.replace('assets/screenshots/app/iphone/',f'assets/screenshots/app/{locale}/iphone/')
        source=source.replace('assets/screenshots/app/ipad/sample-morph.png',f'assets/screenshots/app/{locale}/ipad/player.png')
        source=source.replace('<div class="phone"><video src="../assets/create.mp4" autoplay muted loop playsinline preload="metadata"></video></div>',f'<div class="phone"><img src="../assets/screenshots/app/{locale}/iphone/editor.png" alt="{strings["Morphio editor showing the Faces in Motion project with three portraits, tempo choices, and motion styles"]}" loading="lazy"></div>')
        source=source.replace('<div class="phone"><video src="../assets/scrub.mp4" autoplay muted loop playsinline preload="metadata"></video></div>',f'<div class="phone"><img src="../assets/screenshots/app/{locale}/iphone/player.png" alt="{strings["Morphio player showing a face morph preview, scrubber, playback controls, and share button"]}" loading="lazy"></div>')
        source=source.replace('<div class="phone"><video src="../assets/covers.mp4" autoplay muted loop playsinline preload="metadata"></video></div>',f'<div class="phone"><img src="../assets/screenshots/app/{locale}/iphone/home.png" alt="{strings["Morphio home gallery showing the saved Faces in Motion project with three faces"]}" loading="lazy"></div>')
        source=re.sub(r'<img src="../assets/app-store-badge.svg" alt="[^"]+">',f'<span class="store-text">{strings["Download on the App Store"]}</span>',source)
      if '<link rel="icon"' not in source:
        source=source.replace('</head>',f'<link rel="icon" type="image/png" href="{rel}assets/mark.png">\n</head>')
      alternates='\n'.join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{"" if l=="en" else l+"/"}{route}">' for l in LOCALES)
      source=source.replace('</head>',f'<noscript><style>.reveal {{ opacity: 1; transform: none; }}</style></noscript>\n<link rel="canonical" href="{BASE}{prefix}{route}">\n{alternates}\n<link rel="alternate" hreflang="x-default" href="{BASE}{route}">\n<link rel="stylesheet" href="{rel}languages.css">\n<script defer src="{rel}languages.js" data-locale="{locale}" data-route="{route}"></script>\n</head>')
      label='Language' if locale=='en' else 'Idioma'
      nav=f'<nav class="language-switcher" aria-label="{label}">'
      for language in LOCALES:
        path=rel+('' if language=='en' else language+'/')+route
        if language=='en':path+='?lang=en'
        current=' aria-current="page"' if language==locale else ''
        nav+=f'<a href="{path}" lang="{language}" hreflang="{language}" data-language="{language}"{current}>{LABELS[language]}</a>'
      nav+='</nav>'
      source=source.replace('</nav>','</nav>\n'+nav,1)
      if page!='support/index.html':
        support_href=('' if page=='index.html' else '../')+'support/'
        support_label='Support' if locale=='en' else 'Suporte'
        source=source.replace('<span>© 2026 Morphio</span>',f'<span>© 2026 Morphio</span>\n    <a href="{support_href}">{support_label}</a>')
      dest=ROOT/prefix/page;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(source)
  print('Built 12 static pages (English, Portuguese for Portugal, Portuguese for Brazil).')
if __name__=='__main__':build()
