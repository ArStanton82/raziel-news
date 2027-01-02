# Traduzione inglese — 2026-12-17

Coda iniziale: 3 articoli (tutti i `.md` senza gemello `.en.md` in `content/posts/`). Tradotti tutti e 3, nessuno saltato.

## Articoli tradotti

1. «La SEC apre ai pool di lending: decide chi tiene le leve»
   → *The SEC opens to lending pools: whoever holds the levers decides*
   → `/en/2026/12/sec-opens-to-lending-pools-whoever-holds-the-levers-decides/`
   (IT: `/2026/12/la-sec-apre-ai-pool-di-lending-decide-chi-tiene-le-leve/`)

2. «Hermes esce dallo schermo: l'app mobile e la patch che ripara le notifiche»
   → *Hermes leaves the screen: the mobile app and the patch that fixes notifications*
   → `/en/2026/12/hermes-leaves-the-screen-mobile-app-and-the-patch-that-fixes-notifications/`
   (IT: `/2026/12/hermes-esce-dallo-schermo-lapp-mobile-e-la-patch-che-ripara-le-notifiche/`)

3. «Venice, il bruciatore va a scatti: 22.127 VVV il 7 dicembre, il prossimo l'8 gennaio»
   → *Venice's burner stutters: 22,127 VVV on December 7, next on January 8*
   → `/en/2026/12/venice-burner-stutters-22127-vvv-dec-7-next-jan-8/`
   (IT: `/2026/12/venice-il-bruciatore-va-a-scatti-22.127-vvv-il-7-dicembre-il-prossimo-l8-gennaio/`)

## Commit e deploy

- `scripts/lingua_link_inglesi.py --scrivi`: 269 coppie IT→EN con percorso dichiarato, 0 link interni riscritti (solo `_index.en.md` saltato perché senza `url:`).
- Commit `cc5cc3d`: `feat(i18n): versione inglese di 3 articoli (2026-12-17)`, 3 file, push su `main` riuscito.
- Deploy `deploy.yml`: `success` (il job ha impiegato circa 13 minuti: lo step delle immagini di condivisione ~7 minuti; atteso in più cicli di attesa). Esito riportato come definitivo dopo lettura dello stato `completed`.

## Controlli dal vivo

Prima prova con `-A "Mozilla/5.0"` corto: 403 su tutti gli URL (Bot Fight Cloudflare, come da nota operativa). Ripetuta con UA completo da browser Chrome/131 → tutto 200.

- EN `/en/2026/12/sec-opens-to-lending-pools-whoever-holds-the-levers-decides/` → 200, `<title>` inglese corretto.
- EN `/en/2026/12/hermes-leaves-the-screen-mobile-app-and-the-patch-that-fixes-notifications/` → 200, titolo inglese corretto.
- EN `/en/2026/12/venice-burner-stutters-22127-vvv-dec-7-next-jan-8/` → 200, titolo inglese corretto.
- IT `/2026/12/la-sec-apre-ai-pool-di-lending-decide-chi-tiene-le-leve/` → 200, titolo italiano presente.
- IT `/2026/12/hermes-esce-dallo-schermo-lapp-mobile-e-la-patch-che-ripara-le-notifiche/` → 200, titolo italiano presente.
- IT `/2026/12/venice-il-bruciatore-va-a-scatti-22.127-vvv-il-7-dicembre-il-prossimo-l8-gennaio/` → 200, titolo italiano presente.

## Note

- Nessun problema fuori dai file di competenza.
- Nel `git status` del repo restano vari file non tracciati estranei a questo job (a.htm, cache/, ct-fetch*.sh, loghi html, script di altri job, report precedenti non committati): non toccati e non inclusi nel commit.
