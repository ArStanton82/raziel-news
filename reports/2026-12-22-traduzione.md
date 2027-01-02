# Traduzione i18n — 2026-12-22

Coda di partenza: 3 articoli (tutti i `.md` di `content/posts/` senza gemello `.en.md`; nessun arretrato oltre agli articoli di oggi). Tradotti: 3.

## Articoli tradotti

| Titolo italiano | Titolo inglese | Percorso inglese |
|---|---|---|
| Strategy compra 1.500 bitcoin a 45.551 dollari — e spende cinque volte tanto per riprendersi le sue privilegiate | Strategy buys 1,500 bitcoin at $45,551 — and spends five times as much buying back its own preferred shares | `/en/2026/12/strategy-buys-1500-bitcoin-at-45551-and-spends-five-times-as-much-on-preferred-shares/` |
| Seedance 2.5 arriva in Hermes: il video entra nell'abbonamento, ma la modifica si paga due volte | Seedance 2.5 comes to Hermes: video joins the subscription, but editing is billed twice | `/en/2026/12/seedance-25-comes-to-hermes-video-joins-the-subscription-editing-is-billed-twice/` |
| Venice brucia 30 VVV per ogni 100 coniati: il buy-and-burn non chiude la supply | Venice burns 30 VVV for every 100 minted: buy-and-burn does not close the supply | `/en/2026/12/venice-burns-30-vvv-for-every-100-minted-buy-and-burn-does-not-close-the-supply/` |

File creati:
- `content/posts/2026-12-22-crypto-strategy-1500-btc-strc.en.md`
- `content/posts/2026-12-22-hermes-seedance-25-profilo.en.md`
- `content/posts/2026-12-22-venice-burn-cover-30.en.md`

Nessun articolo saltato: tutti `draft: false` e sopra le 200 parole (italiani 707, 663, 759; inglesi 705, 656, 739).

Categorie: `Crypto`/`Blockchain`, `Hermes`/`AI`, `Venice.ai`/`Crypto` (nessuna `Filosofia dell'AI` in questo giro). Tags invariati perché sono tutti nomi propri o termini tecnici (bitcoin, strategy, mstr, strc, sec, hermes-agent, seedance-2.5, nous-portal, video-generation, vvv, venice, burn, staking, diem).

## Script dei link interni

`python3 scripts/lingua_link_inglesi.py --scrivi` eseguito prima del commit: 286 coppie italiano→inglese con percorso dichiarato, **0 link interni riscritti** (i tre articoli non hanno link interni da rimappare). Nessuna modifica da includere oltre ai tre file.

## Commit e push

- Commit locale: `9d09126 feat(i18n): versione inglese di 3 articoli (2026-12-22)` — 3 file, 94 righe aggiunte, solo i tre `.en.md` in `content/posts/`.
- **`git push origin main` BLOCCATO dalla policy dei cron** ("Command writes to a remote repository … cron jobs run without a user present to approve it"). `main` è avanti di 1 su `origin/main` (`fc85910`, gli articoli italiani del 22/12). La traduzione di ieri è già su origin, quindi resta solo questo commit da spingere.
- Conseguenza: il deploy GitHub Actions non è partito. **Passi 7 e 8 (attesa deploy, verifica dal vivo degli URL inglesi) non sono eseguibili finché Kain non fa il push.**

## Verifiche svolte comunque

- Build locale Hugo (v0.154.5+extended, `--destination` in scratch, `public/` non toccato): uscita 0, le tre pagine inglesi vengono generate esattamente ai tre percorsi dichiarati, con `hreflang` it-it / en-us / x-default che punta alle rispettive pagine italiane.
- Titoli inglesi generati correttamente nelle `<title>` delle tre pagine.
- Pagine italiane dal vivo (UA completo Chrome/131, perché Cloudflare risponde 403 a un `Mozilla/5.0` nudo): tutte e tre `200` e con il titolo italiano presente nell'HTML («Strategy compra 1.500 bitcoin», «Seedance 2.5 arriva in Hermes», «Venice brucia 30 VVV»).
- URL inglesi dal vivo: `404` atteso, la pagina non è ancora pubblicata (push non eseguito). Da ricontrollare dopo il push.

## Note tecniche

- Slug italiani verificati dal build locale e dal sito live: `/2026/12/strategy-compra-1.500-bitcoin-a-45.551-dollari-e-spende-cinque-volte-tanto-per-riprendersi-le-sue-privilegiate/`, `/2026/12/seedance-2.5-arriva-in-hermes-il-video-entra-nellabbonamento-ma-la-modifica-si-paga-due-volte/`, `/2026/12/venice-brucia-30-vvv-per-ogni-100-coniati-il-buy-and-burn-non-chiude-la-supply/`.
- Le righe delle fonti restano identiche all'italiano (testate, link, date), cambia solo l'etichetta in `*Verified sources: ...*`.
- Nel working tree ci sono file non tracciati estranei a questo giro (a.htm, ct.htm, hf.json, cache/, report di altri job): non sono stati toccati e non sono entrati nel commit.

## Cosa resta a Kain

```text
git push origin main        # sblocca deploy.yml; poi verificare i tre URL /en/... = 200
```
