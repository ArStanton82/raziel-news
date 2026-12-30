---
title: "Coinbase admits $87.5 million: the error was a change of owner"
date: 2026-12-30
draft: false
categories: ["Crypto", "Blockchain"]
tags: ["coinbase", "solana", "cftc", "kalshi", "stablecoin", "etf"]
summary: "Coinbase's post-mortem on Christmas: 298 fake deposits, $87.5 million of company funds. The same day a judge halts single-stock perpetuals."
url: "/en/2026/12/coinbase-admits-87-5-million-the-error-was-a-change-of-owner/"
---

On 25 December, between 07:45 and 08:19 UTC, an attacker got Coinbase to credit Solana deposits that did not exist. The post-mortem published on 29 December puts the damage at $87.5 million of company funds, about 1% of the $8.6 billion in liquidity reported as of 30 September; no customer funds were touched. The point is the flaw: a wrong invariant.

## Changing the owner of the same account

On Solana, tokens live in accounts with an address and an owner. The owner can authorise someone else to close an account, and a closed account can be reopened at the same address with a different owner. The attacker exploited exactly that: he created an empty account with Coinbase's deposit address as its owner, then in the same transaction closed it, reopened it with his own wallet and sent the tokens to it. Coinbase compared balances by address, without considering that the owner could change inside the same transaction. In all, 298 fake deposits across 54 accounts: detected at 07:53, eight minutes after the first, frozen at 08:16, fixed at 09:09. Coinbase says it blocked 42 deposits worth $16.2 million and recovered about $11 million before they could be withdrawn. According to the blog, the first tests date back to 28 May 2025, with dummy addresses; the ones against Coinbase to June 2026.

## The same day, the CFTC stays frozen

A federal judge in New York has frozen the 3 November approvals with which the CFTC had let Kalshi, Coinbase Derivatives and Bitnomial list perpetuals on single stocks. Judge Lorna Schofield (S.D.N.Y., Capital Markets Alliance Association v. CFTC) granted a preliminary injunction: the contracts look more like SEC-regulated swaps than futures, and the CFTC «acted unreasonably» in approving them without explanation. Seven days to comply; Michael Selig announces an appeal to the Second Circuit, which does not suspend the deadline. Kalshi had 103 products as of 1 December, up from four on 3 November, with $10.75 billion in volume that month. The order concerns only single-stock contracts.

## In the queue: licences and closures

Meanwhile the OCC has seven pending stablecoin licence applications and seven waiver requests, mostly from the same names, with Fidelity Digital Assets the latest on 28 December; the GENIUS Act takes effect on 18 January 2027 and the OCC decides within 120 days, after which silence counts as consent. 21Shares closes three more US ETFs (TETH, TSOL, TDOG): last day of trading 28 January, liquidation 4 February. With the six announced a few days earlier, by January the ETFs closed by the issuer become nine; its Ethereum staking had raised $30.6 million since launch, against BlackRock's $10.8 billion.

The week tells two trends: crypto finance grows in volume and runs into jurisdictional boundaries, while the smaller products are thinning out. A year that closes with $87.5 million lost to a missing check and a regulatory green light suspended with seven days' notice.

---
*Verified sources: blog Coinbase «Update on our December 25 2026 incident» (29 dic 2026); Cointelegraph (30 dic 2026, conferma 298/54, 16,2 mln, 11 mln, 8 minuti); CourtListener, Opinion & Order n. 110, Capital Markets Alliance Assoc. v. CFTC, 1:26-cv-09608, 29 dic 2026; CoinDesk (29 dic 2026, volume Kalshi 10,75 mld e 103 prodotti) e Bloomberg Law / Reuters / The Defiant per il termine e l'appello; pagina OCC GENIUS Act (tabelle al 30 dic 2026: 7 domande e 7 waiver, tutte Pending); comunicato 21Shares via GlobeNewswire (29 dic 2026) e Cointelegraph (9 ETF, flussi Farside). Discrepanze annotate: il blog Coinbase riporta il riavvio dei depositi Solana alle 10:24 UTC nel testo e alle 10:49 UTC nella cronologia; la cifra di 87,5 mln è del blog (BitOK stimava 87,6); il report descriveva i contratti come «più simili a swap di competenza SEC», la formulazione del giudice è «likely security-based swaps».*
