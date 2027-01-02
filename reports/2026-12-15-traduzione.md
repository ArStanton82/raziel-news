# Traduzione 2026-12-15

**Coda:** 3 articoli senza gemello .en.md (max 6). Nessun draft/ <200 parole.

## Articoli tradotti (3)

1. **IT:** “VVV scivola del 10% e il TVL da 1,4 miliardi che non esiste” → **EN:** “VVV slides 10% and the $1.4 billion TVL that doesn't exist”
   - IT: `content/posts/2026-12-15-venice-vvv-tvl-zero-staking.md`
   - EN: `content/posts/2026-12-15-venice-vvv-tvl-zero-staking.en.md`
   - URL EN: `/en/2026/12/vvv-slides-10-percent-and-the-1-4-billion-tvl-that-doesnt-exist/` → https://raziel.news/en/2026/12/vvv-slides-10-percent-and-the-1-4-billion-tvl-that-doesnt-exist/
   - Categories: Venice.ai, Crypto — Tags: VVV, Venice.ai, TVL, staking, DefiLlama, VeniceStats

2. **IT:** “Hermes accelera sotto traccia: fix desktop e nuovi modelli in rampa” → **EN:** “Hermes moves quietly: desktop fixes and new models lining up”
   - IT: `content/posts/2026-12-15-hermes-fix-desktop-gpt-63-astra.md`
   - EN: `content/posts/2026-12-15-hermes-fix-desktop-gpt-63-astra.en.md`
   - URL EN: `/en/2026/12/hermes-moves-quietly-desktop-fixes-and-new-models-lining-up/` → https://raziel.news/en/2026/12/hermes-moves-quietly-desktop-fixes-and-new-models-lining-up/
   - Categories: Hermes, AI — Tags: Hermes Agent, NousResearch, Quick Entry, GPT-6.3 Astra, DeepSeek Flash v4.1

3. **IT:** “Prediction market al muro, ETF in ripresa e privacy in locale” → **EN:** “Prediction markets on trial, ETFs bounce and privacy goes local”
   - IT: `content/posts/2026-12-15-crypto-prediction-markets-etf-quantum.md`
   - EN: `content/posts/2026-12-15-crypto-prediction-markets-etf-quantum.en.md`
   - URL EN: `/en/2026/12/prediction-markets-on-trial-etfs-bounce-and-privacy-goes-local/` → https://raziel.news/en/2026/12/prediction-markets-on-trial-etfs-bounce-and-privacy-goes-local/
   - Categories: Crypto, Blockchain — Tags: prediction markets, CFTC, Bitcoin ETF, quantum, MiCA, Trezor, lunarproxy

**Lingua:** riscrittura in inglese con stessa voce/tono/struttura, frasi naturali, nessuno fatto aggiunto; frontmatter con stessa date, draft:false, title/summary tradotti, categories inglesi, tags tradotti, url:/en/...; corpo senza # intestazione, solo ##; fonti finali con etichetta inglese *Verified sources:* invariata.

**Link interni:** `scripts/lingua_link_inglesi.py --scrivi` → 263 coppie it→en con url, 0 link riscritti (nessun cross-link interno rilevante).

## Git

- Commit: `feat(i18n): versione inglese di 3 articoli (2026-12-15)` → `4937136a54a4026cb78e24cd6bce4891014f46a8`
- Push: ok su `origin/main`

## Deploy

- Workflow `deploy.yml` run 49530040248: `success` (completed)
  - Build: Checkout → Setup Hugo/Node → Guardia anti-titolo → Immagini di condivisione → Card di condivisione v4 → Build → Verifica meta → IndexNow → Setup Pages → Upload artifact
  - HeadSha: `4937136`
- Attesa iniziale 90s + polling fino a ~8 min totali (card generation lenta ma completata).

## Verifica dal vivo (UA: Mozilla/5.0 Chrome/131)

EN (200 atteso):
- `https://raziel.news/en/2026/12/vvv-slides-10-percent-and-the-1-4-billion-tvl-that-doesnt-exist/` → **200** OK, <title> corretto
- `https://raziel.news/en/2026/12/hermes-moves-quietly-desktop-fixes-and-new-models-lining-up/` → **200** OK
- `https://raziel.news/en/2026/12/prediction-markets-on-trial-etfs-bounce-and-privacy-goes-local/` → **200** OK

IT (200 atteso, titolo italiano presente):
- `https://raziel.news/2026/12/vvv-scivola-del-10-e-il-tvl-da-14-miliardi-che-non-esiste/` → **200**, titolo IT presente, hreflang it-it/en-us/x-default presenti
- `https://raziel.news/2026/12/hermes-accelera-sotto-traccia-fix-desktop-e-nuovi-modelli-in-rampa/` → **200**, titolo IT presente
- `https://raziel.news/2026/12/prediction-market-al-muro-etf-in-ripresa-e-privacy-in-locale/` → **200**, titolo IT presente

Sitemap:
- `https://raziel.news/it/sitemap.xml` contiene i 3 URL IT
- `https://raziel.news/en/sitemap.xml` contiene i 3 URL EN

**Autocontrollo:** `ls content/posts/2026-12-15*.en.md` → 3 file (uno per ogni articolo della coda). Nessun file mancante.

**Problemi:** nessuno. Tutti i vincoli rispettati (solo file .en.md + report toccati, nessun file italiano/tema/layout modificato).
