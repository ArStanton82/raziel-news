import json, glob, os

BASE = '/root/.hermes/profiles/raziel-news/workspace/raziel-news/'
XDIR = BASE + 'reports/x-2026-12-25/'
TODAY = '2026-12-25'

# ---- load all xurl JSON files
posts = {}
for f in glob.glob(XDIR + '*.json'):
    try:
        d = json.load(open(f))
    except Exception:
        continue
    if not isinstance(d, dict):
        continue
    users = {u['id']: u.get('username', '?') for u in (d.get('includes', {}) or {}).get('users', [])}
    for p in (d.get('data') or []):
        pid = p.get('id')
        if not pid:
            continue
        posts[pid] = {
            'user': users.get(p.get('author_id'), '?'),
            'created': p.get('created_at', ''),
            'text': p.get('text', ''),
            'pm': p.get('public_metrics', {}) or {},
            'file': os.path.basename(f),
        }


def fmt(n):
    return f'{n:,}'.replace(',', '.')


def xmeta(pid):
    p = posts[pid]
    return p


def xlink(pid):
    p = posts[pid]
    return f'https://x.com/{p["user"]}/status/{pid}'


def xmetr(pid):
    pm = posts[pid]['pm']
    parts = []
    for key, lab in (('like_count', 'like'), ('retweet_count', 'retweet'), ('reply_count', 'reply'), ('bookmark_count', 'bookmark'), ('impression_count', 'views')):
        v = pm.get(key) or 0
        if v:
            parts.append(f'{lab} {fmt(v)}')
    return ' · '.join(parts) if parts else 'non disponibili'


def xdate(pid):
    return posts[pid]['created'][:10]


items = []  # each: pillar, title, fonte_or_account, date, estratto, links (list of ('x', id) or ('u', url)), metr, nota

def add(pillar, title, account=None, fonte=None, date=None, estratto='', links=None, metr=None, nota=None):
    items.append({
        'pillar': pillar, 'title': title, 'account': account, 'fonte': fonte,
        'date': date, 'estratto': estratto, 'links': links or [],
        'metr': metr, 'nota': nota,
    })

H = 'hermes'
V = 'venice'
C = 'crypto'

# ============ HERMES ============
add(H,
    'Hermes Agent v1.1.1: patch del 24/12, ripristina il sign-in delle app Mobile su gateway v1.1.0 e include 45 PR',
    fonte='GitHub · NousResearch/hermes-agent',
    date='2026-12-24',
    estratto="Release v1.1.1 pubblicata il 24/12 alle 20:49 UTC (commit 4f19896): \"Patch release. It fixes sign-in for the Hermes Mobile apps against a v1.1.0 gateway, and rolls up the 45 PRs merged since v1.1.0 for every channel: the desktop apps (macOS .dmg/.zip, Windows installers, Linux AppImages), the Microsoft Store app, the CLI, Docker and Hermes Cloud. Full curated notes for this window ship with v1.2.0.\" Le note precisano: \"Android failed at sign-in, and iOS got stuck once its first access token expired\"; la correzione (#175946) restituisce il login id in un header di risposta al posto del body. Il changelog di terze parti riporta 275 commit non-merge, 604 file modificati (+46.447 / −4.354), 45 PR unite e 30 issue chiuse tra v1.1.0 e v1.1.1.",
    links=[('u', 'https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.1'),
           ('u', 'https://hermes-agent-lab.com/releases/v1-1-1/'),
           ('x', '2136341197992137123')],
    metr='non disponibili; post @HermesWatcher: ' + xmetr('2136341197992137123'),
    nota="@HermesWatcher (25/12 06:00 UTC) aggiunge un dettaglio non presente nelle note GitHub: prima un video inviato poteva essere diviso in fino a 32 fotogrammi, ora i modelli che accettano video ricevono il file reale con l'audio. La canary v1.1.1 era uscita il 24/12 alle 21:26 UTC. La kw Hermes riprende la release solo tramite account terzi (@xlocolegend 25/12 07:00, 0 like: \"Nous Research released Hermes Agent v1.1.1\"; @WorkflowBrief, @jflorence0101, @ferdiunch: riassunti della 1.1.0/1.1.1).")

add(H,
    '@HermesWatcher: il plugin comunitario Channel3 mostra i prezzi come schede in chat',
    account='@HermesWatcher',
    date='2026-12-25',
    estratto="\"Tell Hermes what you want to buy, and the prices show up in your chat as picture cards. iPhone 18 Pro, AirPods Max 2, Ray-Ban Metas, an Apple Watch and green Sambas, from one message. Open the headphones and four stores list three different prices\". Post di installazione: \"Get it here... Click Install in Hermes, or run: hermes plugins install channel3-ai/channel3-hermes-plugin --enable. Then start a new chat. If you see text instead of cards, open Hermes Market, go to Installed and switch Channel3 on.\"",
    links=[('x', '2136280791206511092'), ('x', '2136280805601370492'),
           ('u', 'https://github.com/channel3-ai/channel3-hermes-plugin')],
    metr=xmetr('2136280791206511092') + ' (primo post); ' + xmetr('2136280805601370492') + ' (post di installazione)',
    nota='Plugin comunitario, non ufficiale: il repository GitHub è di terze parti (org channel3-ai, 5 stelle, creato il 13/10/2026 e ultimo push il 13/10/2026; descrizione \"Channel3 shopping for Hermes Agent: product search MCP, shopping skill, and Desktop product cards\"). Non risulta nel catalogo ufficiale hermes-official-plugins. Account @HermesWatcher non ufficiale.')

add(H,
    '@NousResearch: "Hermes Agent everywhere" — la pagina mobile è online',
    account='@NousResearch',
    date='2026-12-24',
    estratto="\"Hermes Agent everywhere\" (post con due media, 24/12 16:13 UTC). Il giorno dopo @Relox_AI (25/12 04:05 UTC) riprende il tema: \"Hermes Agent is going mobile. Nous Research just teased Hermes Agent everywhere, with a mobile page now live.\" La pagina https://hermesagent.com/mobile risponde 200.",
    links=[('x', '2136133192197591102'), ('u', 'https://hermesagent.com/mobile')],
    metr=xmetr('2136133192197591102'),
    nota="Nello stesso giorno @NousResearch pubblica anche il post di auguri di Natale (1.792 like, 50.765 views) e \"A modern love story\" (1.258 like): non sono notizie. Le altre voci del pull NousResearch sono risposte.")

add(H,
    '@HermesWatcher: il connettore porta sul telefono le richieste di approvazione dell\'agente',
    account='@HermesWatcher',
    date='2026-12-24',
    estratto="\"Before: Hermes needs an answer, and it's sitting on a screen in another room. After: the question lands on your phone, and you approve or reply from the notification. You'll get another when a job you sent from the phone is done. Here's what connects the phone to that computer:\" Post successivo: \"Get the app: ... Full setup guide from Nous Research, including a route with no VPN app on your phone:\"",
    links=[('x', '2136220643859550312'), ('x', '2136220657755332979')],
    metr=xmetr('2136220643859550312') + ' (primo post); ' + xmetr('2136220657755332979') + ' (post con le app)',
    nota='Il post non nomina il plugin né la versione minima richiesta. Account non ufficiale.')

add(H,
    'GitHub: commit del 25/12 su gateway video, desktop e connettori',
    fonte='GitHub · NousResearch/hermes-agent',
    date='2026-12-25',
    estratto="Tre commit del 25/12 sul gateway video (05:01 UTC): \"fix(gateway): a re-encoded video no longer replaces or deletes an attachment\" (a52207f553), \"fix(gateway): drop an encode v1.1.1 left in an attachment's folder\" (10fe0dafb5), \"fix(gateway): collecting an encode never takes one a new capture uses\" (5436459f76). Poi \"fix(connectors): report incomplete tool searches\" (2b3c112b2d, 07:01 UTC). Sul desktop: \"fix(desktop): let image placeholders finish fading during a theme change\" (09d19b2c11) e \"perf(desktop): skip color transitions through the latest skin switch\" (bb0cef574d). Il radar segnala anche il merge del PR #176130 (4995029f53) e push su hermes-agent (★276.054, 06:57), hermes-agent-self-evolution (★6.134, 06:53) e hermes-official-plugins (★1.000, 05:11).",
    links=[('u', 'https://github.com/NousResearch/hermes-agent/commit/a52207f55327722bed3d8465ae25164494693035'),
           ('u', 'https://github.com/NousResearch/hermes-agent/commit/5436459f7695e7f2541a11167c3b6dda72d80c4c'),
           ('u', 'https://github.com/NousResearch/hermes-agent/commit/2b3c112b2df8463b91800a2376415b6ee4eb5838')],
    metr='non disponibili')

add(H,
    '@Teknium: il video di fine anno di Hermes Agent',
    account='@Teknium',
    date='2026-12-24',
    estratto="\"Epic video of the year in review for Hermes Agent. Hard to believe we only launched in March and all this has become of it!\" In risposta a una domanda sui costi: \"Those video models can be expensive-don't want people burning their dough without being intentional about it\".",
    links=[('x', '2136219813798457347'), ('x', '2136232523470684571')],
    metr=xmetr('2136219813798457347') + ' (video); ' + xmetr('2136232523470684571') + ' (risposta sui costi)',
    nota='Le altre 8 voci del pull Teknium sono risposte (inclusa quella a @sama del 24/12 su Anthropic/OpenAI, 636 like, e il commento su karpathy/astra).')

# ============ VENICE ============
add(V,
    'Snapshot 25/12: VVV 32,62 $ (−0,93%), DIEM 2.323,90 $ (−4,63%); burn mensile dell\'8/1 proiettato a 14.749–15.811 VVV',
    fonte='VeniceStats · CoinGecko (snapshot del radar)',
    date='2026-12-25',
    estratto="VeniceStats (dashboard live, lettura del 25/12): VVV 32,6247 $, −0,93% in 24h, market cap 1,63 mld $, FDV 2,66 mld $; DIEM 2.323,90 $, −4,63% in 24h, market cap 86,10 mln $, FDV 92,96 mln $. Staking totale 32,00M VVV (64,03% del circolante), sVVV bloccato 8,52M (26,63%), emissioni 2,00M VVV/anno. Burn organici cumulati 325,82K VVV (2,95 mln $; ~10,63 mln $ al prezzo di oggi); pace buy-and-burn 18,7 mln $/anno (6 mln discrezionali + 2,9 mln Pro Sub + 9,8 mln crediti + 9K platform fee); burn Pro Sub + crediti ~3.568/giorno (~83,88K $/giorno, −2,3% vs 24h precedenti); prossimo burn mensile l'8/1 (14 giorni) tra 14.749 e 15.811 VVV (481–516K $). DIEM supply 37.049,97 (−270,84 in 24h), DIEM staked 29.130,27 (78,62%), mint rate 467,67 sVVV, protocol take 3,48 mln $/anno. In cooldown di unstaking 521,34K VVV su 291 wallet (1,6% dello stake, +359% in 7 giorni). Snapshot del radar (07:00 UTC, CoinGecko): VVV 32,58 $ (−0,5% 24h), volume 56.554.976 $, market cap 1.619.841.157 $.",
    links=[('u', 'https://venicestats.com/'), ('u', 'https://www.coingecko.com/en/coins/venice-token')],
    metr='non disponibili',
    nota='Rispetto al 24/12 (32,84 $ secondo VeniceStats, DIEM 2.430,07 $) VVV perde ~0,7% e DIEM ~4,4%. Il dato DefiLlama del radar (\"TVL 2.191.320.346 USD\") non è verificato sulla pagina del protocollo e non va citato come TVL. Blog ufficiale: ultima data rilevata 2026-12-14 (radar); \"New on Venice\" invariato rispetto al 24/12 (Arlen, Jev 1.16, Mistral 5 Flash/Nano, Muse Glimmer 1.5, Claude Opus 5.6).')

add(V,
    'Arthur Hayes "go long $VVV" (23/12): VVV +8,4% a 33,29 $ il 24/12, volume 70,89 mln $; BlockBeats: massimo intraday oltre 34 $',
    fonte='AInvest · BlockBeats',
    date='2026-12-24',
    estratto="AInvest (24/12 13:38 ET): \"Venice Token (VVV) rose 8.4% to $33.29 after Arthur Hayes' December 23 'go long $VVV' post and Anthropic's post-IPO rally\"; snapshot CoinGecko alle 18:30 UTC: VVV 33,29 $, +8,43% 24h, market cap 1,655 mld $, FDV 2,710 mld $, volume 24h 70,89 mln $, circolante 49.719.473 VVV. BlockBeats (24/12): \"VVV surged over 29% in the past 7 days to a new high, with approximately $3.4 million in net spot buying over 24 hours, and Venice's new paid subscriptions hit a 7-day record\", con massimo intraday oltre 34 $, +12% in 24h secondo GMGN.",
    links=[('u', 'https://en.theblockbeats.news/flash/384597'),
           ('u', 'https://www.ainvest.com/news/venice-daily-news-venice-token-vvv-up-8-percent-on-hayes-call-can-1-870-percent-ytd-run-last-2612/')],
    metr='non disponibili',
    nota="Il post di Hayes non è verificato con xurl (account non in rete); il post @Mindy_MEXC del 24/12 lo cita (\"Arthur Hayes is publicly bullish on VVV\"). Discrepanza tra fonti sul massimo: BlockBeats parla di \"new high\" / all-time high oltre 34 $ il 24/12, mentre AInvest indica un record precedente di 34,53 $ il 21/09/2026 e colloca VVV a \"3.6% below\" quel livello. Curl su ainvest.com dà 403 (anti-bot), pagina letta con web_extract.")

add(V,
    '@JonShapeShift: aperte le candidature alla Venice Research Fellowship per la ricerca scientifica',
    account='@JonShapeShift',
    date='2026-12-24',
    estratto="\"If you are doing scientific research we want to help. Apply to the Venice Research Fellowship today.\"",
    links=[('x', '2136123353140433074')],
    metr=xmetr('2136123353140433074'),
    nota="Secondo post dello stesso account sul tema in una settimana (18/12: \"Scientists need private and open AI. We want to support those building on the frontier\", 111 like, 2.561 views); il bando non è pubblicato sul blog ufficiale (ultimo post 14/12).")

add(V,
    'vvv.watch: i burn coprono il 31,1% dell\'emissione a 90 giorni; DIEM emessi 37,32K contro un target di 40.000',
    fonte='vvv.watch · AInvest',
    date='2026-12-24',
    estratto="vvv.watch (dati al 23/12, blocco Base 74.400.121): \"Over 90 days, burns retired 31.1 VVV for every 100 minted\"; \"DIEM issued 37.32K\" contro un \"Policy target 40,000 DIEM\"; VVV 32,46 $ e DIEM 2.413,63 $ al 24/12 03:42 UTC. AInvest (23/12): \"Over the 90 days through Dec. 22, Venice created 503,540 new VVV and burned 155,492, covering 30.9% of new supply\"; burn yield ~0,8% del FDV; staking 6,24% in token, 3,12% se l'emissione scende a 1 mln/anno; i detentori non hanno diritti di voto né claim sui ricavi.",
    links=[('u', 'https://vvv.watch/'),
           ('u', 'https://www.ainvest.com/news/vvvs-1-700-percent-rally-is-a-bet-on-a-burn-rate-not-the-ai-trade-2612/')],
    metr='non disponibili',
    nota="Terze parti indipendenti; i valori correnti di emissione e burn sono quelli dello snapshot VeniceStats nella voce 1. Il tetto di 40.000 DIEM e il mint rate 467,67 sVVV coincidono con la dashboard.")

# ============ CRYPTO ============
add(C,
    'Sberbank lancia il trading di Bitcoin ed Ether nell\'app bancaria: oltre 40.000 richieste di wallet, USDT e trasferimenti esterni nel 2027',
    fonte='Cointelegraph · Banca di Russia',
    date='2026-12-24',
    estratto="Sberbank ha introdotto il trading crypto nell'app Sberbank Online (Android e web): BTC ed ETH in rubli, apertura wallet e test obbligatorio per gli investitori, senza app separata. Oltre 40.000 richieste di apertura wallet dall'1/12; acquisto minimo 500 rubli (~6 $), limite annuo di 300.000 rubli (~3.600 $) per gli investitori non qualificati e 500.000 rubli (~6.100 $) per operazione per i qualificati. iOS dopo l'aggiornamento dell'app; USDT e depositi/prelievi da wallet esterni attesi nel primo trimestre 2027, dopo il voto della Duma del 17/12 che esenta le transazioni USDT dal VAT del 22%. La Banca di Russia ha approvato il 26/11 gli standard per i test; Sberbank dichiara di essere la prima banca russa a integrare il trading crypto nell'app.",
    links=[('u', 'https://cointelegraph.com/news/russia-sberbank-bitcoin-trading-live'),
           ('u', 'https://www.cbr.ru/press/event/?id=33017'),
           ('x', '2136077204262211844')],
    metr='non disponibili per la testata; post @BitcoinMagazine: ' + xmetr('2136077204262211844'),
    nota="Il comunicato di Sberbank è stato condiviso con Cointelegraph e non è linkato direttamente; il link alla Banca di Russia (HTTP 200) è quello citato nell'articolo per gli standard dei test del 26/11. Prezzo BTC mostrato dalla testata: 49.756,53 $.")

add(C,
    '@BitcoinMagazine: Binance ha spostato 506.428 BTC su indirizzi con chiavi pubbliche non esposte (CryptoQuant)',
    account='@BitcoinMagazine',
    date='2026-12-24',
    estratto="\"JUST IN: World's largest crypto exchange Binance moved 506,428 Bitcoin to new addresses with hidden public keys, per CryptoQuant\"",
    links=[('x', '2136143123189264814')],
    metr=xmetr('2136143123189264814'),
    nota="Seguito della voce del 24/12 (Gemini: 99,87% dei BTC e asset UTXO su indirizzi con chiavi non esposte; CryptoQuant: 1,8 mln di BTC spostati in un mese). La cifra è una stima di CryptoQuant riportata dalla testata; nessun comunicato di Binance verificato in questa esecuzione.")

add(C,
    'Butter Network: exploit da ~3,2 mln $ tramite approvazioni esistenti; invito a revocare i permessi al Router V3',
    fonte='Cointelegraph · Blockaid',
    date='2026-12-24',
    estratto="Blockaid ha segnalato l'exploit il 24/12 stimando ~2,8 mln $ da circa 179 wallet su Ethereum, BNB Smart Chain, Arbitrum e Base, poi altri 372.000 $ su Tron (in gran parte USDT). Butter Network ha invitato a revocare le approvazioni concesse al contratto Router V3 su tutte le chain; secondo Blockaid l'exploit ha usato approvazioni preesistenti. Binance Wallet ha bloccato il contratto e dichiara nessuna perdita tra i propri utenti keyless, ricordando che il blocco non annulla i permessi già concessi. CertiK: 850 incidenti tra 1/1 e 14/12, 9,62 mld $ di perdite lorde (+~150% sul 2025).",
    links=[('u', 'https://cointelegraph.com/news/butter-network-urges-users-to-revoke-token-approvals-as-exploit-losses-top-3-million')],
    metr='non disponibili',
    nota="Secondo link non verificabile: l'allerta di Blockaid e l'avviso di Butter Network esistono solo come post X citati dall'articolo (l'URL x.com trovato nell'articolo non è nei JSON xurl); la pagina butter.network è un dominio in vendita e blockaid.io/blog non ha un post dedicato. Voce tenuta con un solo link.")

add(C,
    'Zelenskyy firma la legge su tassazione e regolamentazione crypto in Ucraina; disposizioni principali dal 1° luglio 2027',
    fonte='Cointelegraph · IMF eLibrary',
    date='2026-12-23',
    estratto="La Rada ha confermato mercoledì di aver ricevuto la legge firmata (approvata il 25/11 con 271 voti). Le disposizioni principali entrano in vigore il 1° luglio 2027: autorizzazione per i fornitori di servizi crypto e allineamento con il regolamento MiCA dell'UE. Persone fisiche: 18% di imposta sul reddito e 5% di prelievo militare sui profitti netti annui; swap crypto-to-crypto esenti; regime transitorio al 10% sulle vendite in fiat entro il 2028 per chi deteneva crypto prima della legge. Vigilanza divisa tra Banca Nazionale e Commissione Nazionale dei Valori Mobiliari (la banca centrale cura gli emittenti di stablecoin ancorate a una valuta ufficiale e i servizi di scambio crypto-fiat). Secondo Korrespondent, l'Ucraina si è impegnata a modificare la legge entro marzo 2027 nell'ambito del programma IMF.",
    links=[('u', 'https://cointelegraph.com/news/zelenskyy-signs-ukraines-crypto-regulation-taxation-bill-law'),
           ('u', 'https://www.elibrary.imf.org/view/journals/002/2026/188/article-A001-en.xml')],
    metr='non disponibili',
    nota="Storia del 23/12 non coperta nel report del 24/12 (non era nei feed di quel giro). Il link IMF è la country report 2026/188 citata nell'articolo (curl 405, letto con web_extract); la conferma della Rada è linkata dall'articolo a t.me/verkhovnaradaukrainy/90051.")

add(C,
    'Danny Ryan (Etherealize): le banche anticipano al 2027 gli upgrade quantum-resistenti; EBA: il 73% delle banche UE non conosce i piani dei fornitori',
    fonte='Cointelegraph Magazine · EBA',
    date='2026-12-24',
    estratto="\"AI advances are pushing banks to upgrade their security systems years earlier than expected, according to Etherealize co-founder Danny Ryan\": le conversazioni con le banche indicano risorse spostate sugli upgrade nel 2027. Il riferimento è la roadmap G7 del gennaio scorso (priorità 2030–2032), superata dall'advisory NSA del 2/12 e dalle scoperte di AI su punti deboli della crittografia; JPMorgan mira alla crittografia quantum-resistant entro luglio 2027 (Reuters). Il report EBA di novembre: il 73% delle banche UE/SEE non aveva conoscenza documentata dei piani dei fornitori di crittografia post-quantum. OpenAI e Anthropic hanno anticipato i propri upgrade al primo semestre 2027; Ethereum Foundation punta all'upgrade Hegotá nel Q1 2027, con PQ-Orbit in discussione.",
    links=[('u', 'https://cointelegraph.com/magazine/ai-advances-banks-quantum-security-plans-2027-fast-track-danny-ryan'),
           ('u', 'https://eba.europa.eu/publications-and-media/publications/risk-assessment-report-autumn-2026'),
           ('u', 'https://www.gov.uk/government/publications/advancing-a-coordinated-roadmap-for-the-transition-to-post-quantum-cryptography-in-the-financial-sector')],
    metr='non disponibili',
    nota="I due link istituzionali sono quelli citati nel corpo dell'articolo (entrambi HTTP 200 via curl). Le dichiarazioni sono dell'intervistato; la scelta PQ-Orbit per Ethereum era già nel report del 24/12.")

add(C,
    '@CoinDesk: gli exchange detenevano 92,5 mld $ di stablecoin a ottobre 2026; Binance 55,4 mld $, oltre i 32,3 mld $ di Robinhood',
    account='@CoinDesk',
    date='2026-12-24',
    estratto="\"Stablecoins offer opportunities beyond trading. In July 2026, Binance reported ~33% of its stablecoin holdings were in Earn. Exchanges held $92.5B in stablecoins in Oct 2026. Binance's $55.4B exceeded Robinhood's $32.3B in Cash Sweep balances at end-Q3.\"",
    links=[('x', '2136219867812712639')],
    metr=xmetr('2136219867812712639'),
    nota='Dati di un report/grafico CoinDesk, non confermati da una fonte primaria in questa esecuzione.')

add(C,
    '@CoinDesk: Zcash ha triplicato la velocità dei blocchi a novembre con il nodo Zakura',
    account='@CoinDesk',
    date='2026-12-24',
    estratto="\"Zcash tripled its block speed in November, following months of engineering work by @ZakuraZcash, the node software developed by @ValarGroup and @TachyonZcash. In August, close to 30% of blocks were being discarded on an internal test network at 25-second intervals.\"",
    links=[('x', '2136099596275462311')],
    metr=xmetr('2136099596275462311'),
    nota="Fatto distinto dall'attivazione delle firme post-quantum Bonsai (upgrade NU8) e dal primo spend su mainnet coperti nel report del 24/12.")

# ---- build markdown
pill_titles = {H: 'Hermes AI', V: 'Venice.ai / VVV / DIEM', C: 'Bitcoin & Crypto'}
out = []
out.append('# Report — ' + TODAY)
out.append('Data: ' + TODAY)
out.append('Fonte: feed primari gratuiti (radar) + X/Twitter via xurl + ricerca web')
out.append('Finestra di scansione: ultime 24-48 ore')
out.append('Esecuzione: 13 chiamate xurl su 13 (3 keyword + 9 nucleo fisso + 1 rotazione circle), tutte rc=0; 6 chiamate web_search su 6; web_extract 4 chiamate (13 pagine); radar: ok (18/20 fonti lette, 0 cluster Venice; non raggiungibili Reddit r/LocalLLaMA 404 e CoinDesk 403)')
out.append('')

counts = {}
for pillar in (H, V, C):
    out.append('## ' + pill_titles[pillar])
    out.append('')
    n = 0
    for it in [i for i in items if i['pillar'] == pillar]:
        n += 1
        out.append('### %d. %s' % (n, it['title']))
        if it['account']:
            out.append('- **Account**: ' + it['account'])
        else:
            out.append('- **Fonte**: ' + it['fonte'])
        # date: for X-only item verify vs post created_at
        xlinks = [l[1] for l in it['links'] if l[0] == 'x']
        date = it['date']
        if xlinks and not it['fonte']:
            dates = sorted({xdate(i) for i in xlinks})
            assert dates == [date], (it['title'], dates, date)
        out.append('- **Data**: ' + date)
        out.append('- **Estratto**: ' + it['estratto'])
        link_strs = []
        for kind, val in it['links']:
            if kind == 'x':
                p = posts[val]
                exp = (it['account'].lstrip('@').lower() if it['account'] else {'2136341197992137123': 'hermeswatcher', '2136077204262211844': 'bitcoinmagazine'}.get(val, ''))
                assert p['user'].lower() == exp, (val, p['user'], it['account'])
                link_strs.append(xlink(val))
            else:
                link_strs.append(val)
        out.append('- **Link**: ' + ' · '.join(link_strs))
        out.append('- **Metriche**: ' + (it['metr'] or 'non disponibili'))
        if it['nota']:
            out.append('- **Nota**: ' + it['nota'])
        out.append('')
    counts[pillar] = n

errors = ("radar 18/20 fonti lette con 0 cluster Venice (non raggiungibili Reddit r/LocalLLaMA 404, CoinDesk 403); "
          "DefiLlama nel radar riporta \"TVL 2.191.320.346 USD\" per Venice, non verificato sulla pagina del protocollo (dato non usato); "
          "feed RSS Bitcoin Magazine in blocco Cloudflare (4.553 byte, 0 pubDate) → nessuna voce da lì (usati i post X della testata); "
          "13/13 chiamate xurl rc=0: kw-hermes 10 risultati (tutti riassunti/annunci di terzi della v1.1.0/v1.1.1 e rumore, esclusi); "
          "kw-venice 9 risultati (usato solo @Mindy_MEXC come nota della voce 2; esclusi @CandyScout_Fi 0 like, @DrValidator, @MindOnC, @Dinarian888, @AerodromeMaxi, @thesignal101 22/12, @Cryptor_dot 21/12; @pranaycrypto 24/12 già pubblicato ieri, non ripetuto); "
          "kw-crypto 10 risultati tutti bot/spam delle 07:00 (@Doubra_Ojokojo, @CryptoCaillee, @QuantMIntel, @TheCryptoCrank, @Marusa_MetaX, @Crypto_scarlet, @XU10247275, @CutThruTheBias: esclusi); "
          "HermesWatcher 10 post (usati v1.1.1, i due post Channel3 e i due del connettore; escluse le reply e il post di auguri); "
          "NousResearch 10 post (usato \"Hermes Agent everywhere\"; escluse le 8 reply, gli auguri 1.792 like e \"A modern love story\" 1.258 like); "
          "Teknium 10 post (usati il video di fine anno e la risposta sui costi dei modelli video; escluse le altre reply, inclusa quella a @sama con 636 like); "
          "venicestats 2 post (nessuno in finestra: 23/12 02:30 e il report W51 del 21/12 già coperto); AskVenice 0 risultati (result_count 0, file 40 byte, rc=0); "
          "JonShapeShift 4 post (usato il bando Research Fellowship 24/12; gli altri 3 fuori finestra); "
          "CoinDesk 10 post (usati i due dati stablecoin e Zcash/Zakura; esclusi i post sponsorizzati Grayscale/Nexo, Ethan vs Hyperliquid, Sharplink, Bitcoin $50K, Consensus Hong Kong, Zcash NU8 già coperto ieri); "
          "BitcoinMagazine 10 post (usati Binance 506.428 BTC e Sberbank; esclusi Gemini/CryptoQuant e Utexo già nel report del 24/12, T. Rowe Price, Hyperscale Data, il post SALT e il buyback Treasury); "
          "VitalikButerin 10 post (nessun fatto di notizia: SVG sulla proposal di obfuscation \"Obfuscation Using Tensor Products\", critica letteraria AI multilingue, \"Remember 2013 when we considered ZKPs moon math?\" 2.900 like, \"Don't get too excited about the obfuscation protocol\" 1.575 like: commenti, esclusi); "
          "rotazione circle (posizione 2 di 8): 10 post, 2 in finestra (24/12 22:00 su regolamentazione/tecnologia/demand stablecoin e 24/12 19:37 su USDC 24/7) sono comunicazione aziendale senza notizia → nessuna voce; "
          "storie The Block del radar (\"Asia's crypto regulation enters new phase of maturity in 2026\", \"Asia's tokenization push gains momentum in 2026\") senza URL verificabile → escluse; "
          "Butter Network: secondo link indipendente non disponibile (vedi Nota della voce); "
          "web_search: ainvest.com 403 e elibrary.imf.org 405 a curl (pagine lette con web_extract, link validi); "
          "non ripetute perché già nel report del 24/12: Hermes Agent v1.1.0, thread 20 plugin, AgentMail, app mobile più veloci, commit 23-24/12, snapshot 24/12, @pranaycrypto, regola Treasury GENIUS, Zcash Bonsai/NU8, Gemini/CryptoQuant, China NDRC, Ethereum PQ Orbit, Paribu, Utexo, Bank of Korea")

out.append('Item: hermes=%d venice=%d crypto=%d' % (counts[H], counts[V], counts[C]))
out.append('Errori: ' + errors)
out.append('<!-- report-status: %s complete hermes=%d venice=%d crypto=%d -->' % (TODAY, counts[H], counts[V], counts[C]))

path = BASE + 'reports/' + TODAY + '-report.md'
with open(path, 'w') as fh:
    fh.write('\n'.join(out) + '\n')
print('WROTE', path, 'items', counts)
print('ids used:', sorted({l[1] for it in items for l in it['links'] if l[0] == 'x'}))
