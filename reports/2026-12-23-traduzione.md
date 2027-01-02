# Traduzione inglese — 2026-12-23

Coda del giorno: 3 articoli (tutti i file `content/posts/*.md` senza gemello `.en.md`). Tradotti tutti e 3, nessuno saltato (nessuno `draft: true`, nessuno sotto le 200 parole).

## Articoli tradotti

1. «Chi paga i burn di Venice: l'86% del carburante è credito API» → «Who pays for Venice's burns: 86% of the fuel is API credit»
   - `/en/2026/12/who-pays-for-venices-burns-86-of-the-fuel-is-api-credit/`
   - file: `content/posts/2026-12-23-venice-credito-api-burn.en.md`
   - italiano: `/2026/12/chi-paga-i-burn-di-venice-l86-del-carburante-è-credito-api/`

2. «Hermes, la notte dei plugin: l'SDK li fa cittadini di prima classe» → «Hermes, the night of the plugins: the SDK makes them first-class citizens»
   - `/en/2026/12/hermes-the-night-of-the-plugins-the-sdk-makes-them-first-class-citizens/`
   - file: `content/posts/2026-12-23-hermes-notte-plugin-sdk.en.md`
   - italiano: `/2026/12/hermes-la-notte-dei-plugin-lsdk-li-fa-cittadini-di-prima-classe/`

3. «Post-quantum, la Camera dà una scadenza alle banche (e ai quattro gruppi crypto)» → «Post-quantum, the House sets a deadline for banks (and four crypto groups)»
   - `/en/2026/12/post-quantum-the-house-sets-a-deadline-for-banks-and-four-crypto-groups/`
   - file: `content/posts/2026-12-23-crypto-postquantum-camera-claude.en.md`
   - italiano: `/2026/12/post-quantum-la-camera-dà-una-scadenza-alle-banche-e-ai-quattro-gruppi-crypto/`

## Passaggi tecnici

- `python3 scripts/lingua_link_inglesi.py --scrivi`: 289 coppie it→en con percorso dichiarato, 0 link interni riscritti in 0 articoli inglesi (nessuna modifica da includere nel commit).
- Commit `87b18f0` — `feat(i18n): versione inglese di 3 articoli (2026-12-23)`, 3 file, 94 righe aggiunte. Push su main riuscito (`e3cb107..87b18f0`).
- Deploy: `gh run list -L 1 --workflow deploy.yml` → `completed` / `success` (run avviato 11:31 UTC, job `build` unico). Il build ha richiesto più dei 90 secondi di attesa iniziali; verificato con polling successivo.

## Controlli dal vivo (UA browser)

Tutte le pagine rispondono `200`:

| URL | esito |
|---|---|
| `/en/2026/12/who-pays-for-venices-burns-86-of-the-fuel-is-api-credit/` | 200 |
| `/en/2026/12/hermes-the-night-of-the-plugins-the-sdk-makes-them-first-class-citizens/` | 200 |
| `/en/2026/12/post-quantum-the-house-sets-a-deadline-for-banks-and-four-crypto-groups/` | 200 |
| italiano 1 | 200, `<title>` = «Chi paga i burn di Venice: l'86% del carburante è credito API :: Raziel.news» |
| italiano 2 | 200, `<title>` = «Hermes, la notte dei plugin: l'SDK li fa cittadini di prima classe :: Raziel.news» |
| italiano 3 | 200, `<title>` = «Post-quantum, la Camera dà una scadenza alle banche (e ai quattro gruppi crypto) :: Raziel.news» |

Sulle tre pagine inglesi: `<title>` inglese corretto, hreflang `it-it` / `en-us` / `x-default` coerenti e selettore lingua `IT` presente che punta alla pagina italiana corrispondente.

Nota: il deploy non si è concluso entro i 90 secondi previsti dal prompt; il polling ha richiesto circa 8 minuti in tutto. Nessun errore, nessuna azione correttiva necessaria, nessun file fuori da `content/posts/*.en.md` e dal report toccato.
