# Traduzione 2026-12-14 — 5 articoli (coda completa)

**Data:** 2026-12-14 (TODAY via `date -u +%F`)
**Coda:** 5 file in `content/posts/` senza gemello `.en.md` — tutti del 14/12, tutti sotto il limite di 6.

## Articoli tradotti

| # | File italiano | Titolo italiano → Titolo inglese | Percorso inglese | Esito |
|---|---------------|----------------------------------|------------------|-------|
| 1 | `2026-12-14-bitcoin-settimana-positiva-prediction-markets.md` | Bitcoin ritrova il verde settimanale e Capitol Hill interroga i prediction market → **Bitcoin snaps its red streak as New York puts prediction markets on the stand** | `/en/2026/12/bitcoin-weekly-green-prediction-markets-hearing/` | ✅ |
| 2 | `2026-12-14-hermes-canary-fix-desktop-gateway.md` | Hermes in canary: i fix del 14 dicembre e il desktop che non perde colpi → **Hermes canary on December 14: desktop polish and a gateway that stops overselling** | `/en/2026/12/hermes-canary-fixes-desktop-gateway/` | ✅ |
| 3 | `2026-12-14-nessuno-da-incolpare-quando-lagente-eccede-e-la-responsabilita-scompare.md` | Nessuno da incolpare: quando l'agente eccede e la responsabilita scompare → **No one to blame: when the agent overreaches and accountability disappears** | `/en/2026/12/no-one-to-blame-when-the-agent-overreaches-and-accountability-vanishes/` | ✅ |
| 4 | `2026-12-14-omarchy-4-6-1-iso-riproducibili-chi-firma-la-macchina.md` | Omarchy 4.6.1 rende le ISO riproducibili e sposta la firma un passo più in là → **Omarchy 4.6.1 makes ISOs reproducible and moves the signature one step forward** | `/en/2026/12/omarchy-4-6-1-reproducible-isos-who-signs-the-machine/` | ✅ |
| 5 | `2026-12-14-venice-w50-record-crediti-vvv-flat.md` | Venice W50: VVV tiene quota, i crediti fanno il record → **Venice W50: VVV flat, credits at a record** | `/en/2026/12/venice-w50-vvv-flat-credit-sales-hit-record/` | ✅ |

**Dettagli frontmatter:**
- `date` identica all'italiano, `draft: false`, `categories` tradotte (Filosofia dell'AI → Philosophy of AI, Crypto/Blockchain/Hermes/Venice.ai/Omarchy invariati o mappati), `tags` tradotti preservando nomi propri.
- `url` esplicito `/en/...` aggiunto a tutti i file (slug ASCII, minuscolo, trattini).
- Corpo senza `#`, solo `##`; etichetta fonti finale `*Verified sources: ...*` in inglese, link e date identici.

**Autocontrollo:** `ls content/posts/2026-12-14-*.en.md` → 5 file (uno per ogni articolo della coda). Nessun articolo saltato; nessun `draft: true` né <200 parole.

## Passi tecnici

- `python3 scripts/lingua_link_inglesi.py --scrivi`: 260 coppie, 0 link riscritti (nessun cross-link interno tra gli articoli del giorno).
- `git add content/posts` + `git commit "feat(i18n): versione inglese di 5 articoli (2026-12-14)"` + `git push` → sha `95cfed7` su `main`.

## Deploy

- `gh run list --workflow deploy.yml` — run `49276372931` (head 95cfed7) inizialmente `in_progress` (step "Immagini di condivisione" + "Card v4" + "Build" in coda), poi `success` dopo ~8 minuti (build + upload artifact completati alle 11:39 UTC).
- Conclusione: **success**.

## Verifica dal vivo (con UA browser `Mozilla/5.0 ... Chrome/131`)

Nota Cloudflare: con UA semplice e senza header completi il sito risponde 403 (Bot Fight Mode per IP datacenter). Con UA browser completo il check è corretto — come da skill.

**Pagine inglesi (200 OK):**
- `https://raziel.news/en/2026/12/bitcoin-weekly-green-prediction-markets-hearing/` → 200
- `https://raziel.news/en/2026/12/hermes-canary-fixes-desktop-gateway/` → 200
- `https://raziel.news/en/2026/12/no-one-to-blame-when-the-agent-overreaches-and-accountability-vanishes/` → 200
- `https://raziel.news/en/2026/12/omarchy-4-6-1-reproducible-isos-who-signs-the-machine/` → 200
- `https://raziel.news/en/2026/12/venice-w50-vvv-flat-credit-sales-hit-record/` → 200

**Pagine italiane corrispondenti (via hreflang `it-it`, 200 OK, titolo italiano presente):**
- `/en/.../bitcoin-weekly-green...` → hreflang `https://raziel.news/2026/12/bitcoin-ritrova-il-verde-settimanale-e-capitol-hill-interroga-i-prediction-market/` → 200, titolo IT presente
- `/en/.../hermes-canary-fixes...` → hreflang `https://raziel.news/2026/12/hermes-in-canary-i-fix-del-14-dicembre-e-il-desktop-che-non-perde-colpi/` → 200, titolo IT presente
- `/en/.../no-one-to-blame...` → hreflang `https://raziel.news/2026/12/nessuno-da-incolpare-quando-lagente-eccede-e-la-responsabilita-scompare/` → 200, titolo IT presente
- `/en/.../omarchy-4-6-1-reproducible...` → hreflang `https://raziel.news/2026/12/omarchy-4-6-1-iso-riproducibili-chi-firma-la-macchina/` → 200, titolo IT presente
- `/en/.../venice-w50-vvv-flat...` → hreflang `https://raziel.news/2026/12/venice-w50-vvv-tiene-quota-i-crediti-fanno-il-record/` → 200, titolo IT presente

hreflang verificati: `it-it`, `en-us`, `x-default` presenti su tutte le EN.

## File non toccati

Solo `content/posts/*.en.md` creati + questo report. Nessuna modifica a `scripts/`, `layouts/`, `hugo.yaml`, `i18n/`, `static/`, immagini.

## Anomalie

Nessuna. Coda del giorno completamente tradotta e verificata online.
