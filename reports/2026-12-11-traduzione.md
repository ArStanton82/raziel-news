# Traduzione — 2026-12-11

**Data:** 2026-12-11 (UTC)  
**Coda:** 3 articoli (max 6 per esecuzione) — ordinati dal più recente

Tutti i file `*.md` in `content/posts/` senza gemello `.en.md` al momento dell'esecuzione:
- `content/posts/2026-12-11-venice-rialzo-riassorbito.md`
- `content/posts/2026-12-11-ledger-taproot-nonce.md`
- `content/posts/2026-12-11-hermes-due-release.md`

Nessun articolo con `draft: true` o <200 parole — tutti tradotti.

---

## Articoli tradotti (3)

1. **IT:** `Il rialzo di VVV dura due giorni, la copertura dei burn no`  
   **EN:** `VVV's Rally Lasted Two Days, Burn Coverage Did Not Follow`  
   **File:** `content/posts/2026-12-11-venice-rialzo-riassorbito.en.md`  
   **URL:** `/en/2026/12/vvv-rally-lasted-two-days-burn-coverage-did-not/`  
   **Frontmatter:** date `2026-12-11`, categories `["Venice.ai","Crypto"]`, tags `["vvv","venice-ai","burn","staking","diem"]` invariati

2. **IT:** `Ledger, la correzione esisteva da un mese: nessuno l'aveva scritta nel changelog`  
   **EN:** `Ledger's Fix Existed for a Month — The Changelog Didn't Say So`  
   **File:** `content/posts/2026-12-11-ledger-taproot-nonce.en.md`  
   **URL:** `/en/2026/12/ledger-taproot-nonce-flaw-changelog-silence/`  
   **Frontmatter:** date `2026-12-11`, categories `["Crypto","Blockchain"]`, tags `["ledger","bitcoin","taproot","security","galaxy-research"]` (`sicurezza` → `security`)

3. **IT:** `Due release in una mattina: il cantiere di Hermes 1.0 visto da dentro`  
   **EN:** `Two Releases in One Morning: Inside the Hermes 1.0 Construction Site`  
   **File:** `content/posts/2026-12-11-hermes-due-release.en.md`  
   **URL:** `/en/2026/12/hermes-two-releases-in-one-morning/`  
   **Frontmatter:** date `2026-12-11`, categories `["Hermes","AI"]`, tags `["hermes-agent","release","desktop","maintenance"]` (`manutenzione` → `maintenance`)

Tutti i corpi riscritti in inglese mantenendo voce/tono/struttura; nessun `h1`, solo `##`; fonti identiche con etichetta `*Verified sources: ...*`.

---

## Pre-commit: lingua_link_inglesi.py

Eseguito `python3 scripts/lingua_link_inglesi.py --scrivi`:
- coppie italiano → inglese con percorso dichiarato: 248
- versioni inglesi senza `url:` saltate: `_index.en.md`
- link interni riscritti: **0 in 0 articoli inglesi** — nessun link interno da aggiornare (nessun articolo tradotto citava un altro del 11 dicembre).

---

## Commit e push

- `git add content/posts` → 3 file aggiunti
- `git commit -m "feat(i18n): versione inglese di 3 articoli (2026-12-11)"` → `e08461139e0d75850cb061d0bfa1fc41d682cb1f`
- `git push` → `1edd0aa..e084611 main -> main` — **successo**

---

## Deploy

- Workflow `deploy.yml` — run **48773855460** (`headSha` e084611)
- `startedAt: 2026-12-11T11:31:24Z`
- Attesa: 90s → `in_progress`, +60s → `in_progress`, +60s → `completed`
- Conclusione: **`success`** (verificata via `gh run list -L 3 --json status,conclusion,createdAt,headSha`)
- Step build include `Guardia anti-titolo duplicato` e `Immagini di condivisione per articolo` — nessun errore

---

## Verifica dal vivo (con UA browser)

User-Agent: `Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36`  
(verifica precedente con `curl -A "Mozilla/5.0"` semplice dava 403 per via di Cloudflare Bot Fight — con UA Chrome/131 si ottiene 200)

**Pagine inglesi — `curl -w %{http_code}`:**
- `https://raziel.news/en/2026/12/vvv-rally-lasted-two-days-burn-coverage-did-not/` → **200**
- `https://raziel.news/en/2026/12/ledger-taproot-nonce-flaw-changelog-silence/` → **200**
- `https://raziel.news/en/2026/12/hermes-two-releases-in-one-morning/` → **200**
- Titoli `<title>` verificati: corrispondono ai titoli EN sopra; sitemap `/en/sitemap.xml` contiene le tre URL con `lastmod 2026-12-11`.

**Pagine italiane corrispondenti — `curl -w %{http_code}`:**
- `https://raziel.news/2026/12/il-rialzo-di-vvv-dura-due-giorni-la-copertura-dei-burn-no/` → **200** — titolo IT ancora `Il rialzo di VVV dura due giorni, la copertura dei burn no`
- `https://raziel.news/2026/12/ledger-la-correzione-esisteva-da-un-mese-nessuno-laveva-scritta-nel-changelog/` → **200** — titolo IT ancora `Ledger, la correzione esisteva da un mese: nessuno l'aveva scritta nel changelog`
- `https://raziel.news/2026/12/due-release-in-una-mattina-il-cantiere-di-hermes-1.0-visto-da-dentro/` → **200** — titolo IT ancora `Due release in una mattina: il cantiere di Hermes 1.0 visto da dentro`

Tutte le pagine italiane contengono ancora il titolo italiano e la descrizione originale — nessun sovrascritto.

---

## Autocontrollo

`ls content/posts/2026-12-11-*.en.md` → **3 file**, uno per ogni articolo della coda (3). Giro coperto al 100%.

```
content/posts/2026-12-11-hermes-due-release.en.md
content/posts/2026-12-11-ledger-taproot-nonce.en.md
content/posts/2026-12-11-venice-rialzo-riassorbito.en.md
```

---

## Anomalie / cose non corrette

Nessun problema fuori perimetro da correggere. Nota: il primo controllo live con `curl -A "Mozilla/5.0"` (UA generico) ha dato 403 Cloudflare “Just a moment” su tutte le pagine EN — atteso per la modalità Bot Fight attiva. Ripetuto con UA completo Chrome/131 ha dato 200 come da skill hugo-editorial e MEMORY.md. Da usare il secondo nelle verifiche future.

Nessun articolo saltato per `draft:true` o <200 parole. Nessuna sovrascrittura di `.en.md` esistenti. Nessun file fuori da `content/posts/*.en.md` modificato.
