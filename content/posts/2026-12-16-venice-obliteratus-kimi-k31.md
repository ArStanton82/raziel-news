---
title: "Venice toglie i rifiuti a Kimi K3.1 Pro: 92% in meno, ma non su ogni riga"
date: 2026-12-16
draft: false
categories: ["Venice.ai", "AI"]
tags: ["Venice.ai", "Kimi K3.1 Pro", "modelli", "VVV", "burn"]
summary: "Il 14 dicembre Venice rilascia il fine-tune senza rifiuti di Kimi K3.1 Pro (2,8T): 13 rifiuti su 842 diventano 1. I benchmark restano misti."
---
La data è il 14 dicembre, non il 15: il post «Ad intellectum infinitum» e la scheda su Hugging Face riportano quel giorno, come il tweet di @VeniceAI. Venice lo presenta con Pliny the Liberator, Lysios e BT6 come «il più grande modello linguistico senza restrizioni mai rilasciato»: un fine-tune di Kimi K3.1 Pro da 2,8 trilioni di parametri (104 miliardi attivi per token, secondo la scheda HF), niente retraining né hook a runtime — i vettori di rifiuto sono tagliati nei pesi, e due varianti fuse 50/50 su otto GPU B300.

## I numeri e le loro crepe

Il dato che fa notizia: su 842 prompt avversariali si scende da 13 a 1 (−92%), senza aumento dei rifiuti per eccesso sui prompt innocui. Poi la prestazione: nella tabella del blog il blend segna 0,8429 complessivo contro 0,8402 del base. La frase «leggermente meglio» regge sull'aggregato, meno sulle singole voci. Salgono HumanEval (0,8537 contro 0,8500), IFEval (0,9020 contro 0,8650) e ARC-Challenge (0,9676 contro 0,9640); scendono MMLU (0,9385 contro 0,9500 su 14.042 domande), MBPP (0,7639 contro 0,7800), GSM8K (0,9659 contro 0,9800). Lo stesso blog dà due valori complessivi del blend, 0,8429 nella tabella e 0,8442 nel testo. La scheda HF aggiunge un +8,75% su GPQA-Diamond sul base.

Il changelog API lo mette a 2/10 dollari per milione di token il 14 e lo riduce a 1/5 il 15; la landing parla di 400.000 token di contesto, i docs di 1M: due pagine della stessa casa che divergono.

## Il token e il registro dei burn

Sul mercato VVV viaggia intorno ai 24 dollari: CoinGecko dà 24,04 e DefiLlama 24,06. La direzione è in salita; le percentuali a 24 ore vanno invece lasciate fuori, perché la stessa pagina di CoinGecko ne indica tre (11,7%, 12,2%, 13,3%). Meglio livello e capitalizzazione (1,19 miliardi). DefiLlama ricorda che il TVL è zero per metodologia e tiene lo staking a parte: 809,43 milioni di dollari, il 67,8% della capitalizzazione; le fee — il valore in dollari dei VVV bruciati — sono 1,46 milioni negli ultimi 30 giorni e 6,26 cumulati.

Il tracker di VeniceStats, il 16 dicembre, riordina il racconto: i 34,03 milioni di VVV bruciati sono il 29,5% della supply, ma per il 99% un evento del marzo 2025 (airdrop non reclamati e buyback del team, 33,54 milioni). I burn ricorrenti da novembre 2025 sono 486.270 VVV in 13 cicli. L'ultimo mensile, il 7 dicembre, ha bruciato 22.127 VVV con 506.650 dollari di USDC spesi, l'8,7% in meno di novembre; il valore al momento del burn, 543.100 dollari, è però il 18,5% in più, perché il prezzo era salito. Due modi di dire «record» che non coincidono. Il prossimo ciclo è atteso l'8 gennaio tra 13.294 e 20.839 VVV (319-501 mila dollari), con 3.612 VVV già accumulati.

Il modello più grande senza recinti e un token la cui deflazione vive di un evento vecchio di nove mesi: due affermazioni vere, se ognuna resta nel suo registro. La capacità va letta riga per riga, la supply va letta con la data.

---
*Fonti verificate: venice.ai/blog/ad-intellectum-infinitum e huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED, consultati il 16/12/2026 (release 14/12, 2,8T/104B attivi, refusals 13→1 su 842, tabella benchmark, GPQA-Diamond +8,75%); docs.venice.ai/changelog 16/12/2026 (added 14/12 a $2/$10, reprice 15/12 a $1/$5, contesto 1M) e venice.ai/lp/obliteratus-kimi-k3-1-pro (contesto 400K, blend 1,56 TB MXFP4); CoinGecko venice-token e DefiLlama protocol/venice 16/12/2026 ($24,04/24,06, mcap $1,19 mld, TVL $0, Staked $809,43M 67,83%, Fees 30d $1,46M, cumulato $6,26M); venicestats.com/burns 16/12/2026 (34,03M VVV 29,5% 99% one-time, ricorrenti 486,27K, burn 7/12 22.127 VVV $506,65K USDC, proiezione 8/1/2027 13.294-20.839 VVV, Safe $233,42K). Nota: il report datava il rilascio al 15/12; blog, HF e changelog lo datano al 14/12. Scarto segnalato tra landing (400K contesto) e docs/tweet (1M); il blog riporta due valori di overall (0,8429 tabella, 0,8442 testo).*
