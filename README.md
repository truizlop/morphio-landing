# Morphio Landing Page

Product landing page for [Morphio](https://github.com/truizlop/Morphio), the
face-morphing iOS app. Static site deployed with GitHub Pages.

Feature videos in `assets/` are recorded from the app running in the iOS
simulator. The screenshots shown on the page live under
`assets/screenshots/app/` and are raw captures from real Morphio usage. The
earlier App Store composites are preserved under `assets/screenshots/store/`
for reference and are not used by the page.

The public legal pages are `privacy/index.html` and `terms/index.html`, with
their shared presentation in `legal.css`. The policy copy is app-specific but
should receive legal review before being treated as final legal advice.

To refresh the preserved App Store composites from the app repository, run
from the Morphio app checkout:

    cp marketing-screenshots/iphone/01-home-and-morph.png marketing-screenshots/iphone/02-sequence-editor.png marketing-screenshots/iphone/03-morph-player.png ../morphio-landing/assets/screenshots/store/iphone/
    cp marketing-screenshots/ipad/01-home-and-morph.png marketing-screenshots/ipad/02-sequence-editor.png marketing-screenshots/ipad/03-morph-player.png ../morphio-landing/assets/screenshots/store/ipad/

To refresh the live app screenshots, capture the running app in the iOS
Simulator and place the normalized images in `assets/screenshots/app/iphone/`
and `assets/screenshots/app/ipad/`.

## Website languages

The existing English pages remain at the root. Separate European Portuguese
(`pt-PT/`) and Brazilian Portuguese (`pt-BR/`) pages include landing, support,
privacy and terms. English, Portugal and Brazil links preserve the current
page. A first visit to an English route matches the browser's preferred
languages: `pt-BR` selects Brazil, other Portuguese tags select Portugal, and
unmatched languages fall back to English. An explicit language selection is
remembered on this browser; direct regional links always keep their locale.
`?lang=en` selects English explicitly. The content works without JavaScript.

Edit English source pages in `i18n/templates/` and the corresponding Portuguese
source strings in `i18n/locales/pt-PT.json` and `pt-BR.json`, then run:

    python3 i18n/generate.py

Generation fails if visible text, accessibility text, or descriptive metadata
lacks a regional translation. Commit the generated pages as well as their
sources. GitHub Pages publishes the root of the `main` branch; no other hosting
or publication controls are used.

Portuguese pages use native captures from the localized shipping app in
`assets/screenshots/app/{pt-PT,pt-BR}/{iphone,ipad}/`. They show localized
screenshots in place of the English interface recordings. Existing English
recordings and screenshots remain on the English page. No screenshot text is
painted over or simulated.
