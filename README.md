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
