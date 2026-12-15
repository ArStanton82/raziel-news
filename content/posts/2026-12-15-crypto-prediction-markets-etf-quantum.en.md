---
title: "Prediction markets on trial, ETFs bounce and privacy goes local"
date: 2026-12-15
draft: false
categories: ["Crypto", "Blockchain"]
tags: ["prediction markets", "CFTC", "Bitcoin ETF", "quantum", "MiCA", "Trezor", "lunarproxy"]
summary: "24 states sue the CFTC over tokenized sports betting, ETFs snap back with $571 million and Vitalik builds a private proxy: crypto is arguing again over where the boundaries lie."
url: "/en/2026/12/prediction-markets-on-trial-etfs-bounce-and-privacy-goes-local/"
---

December 15 ties together three threads that rarely meet: who regulates the game, who custodies the bitcoin and who hides the query. The link is less forced than it sounds: it is all about where the line falls between financial market and bet, between vulnerable address and fresh address, between request and sender.

## States vs. CFTC on prediction markets

The heaviest institutional news is the lawsuit. A bipartisan coalition of 24 attorneys general — led by Ohio, New York and Tennessee — has sued the CFTC in federal court in Columbus to block the new prediction-markets rule finalized on December 4 and effective February 8, 2027. The charge is twofold: violation of the Administrative Procedure Act and unlawful preemption of state gambling laws.

The rule, pushed under Chair Selig, qualifies event contracts from Kalshi and peers as swaps under the 2010 Dodd-Frank Act, claiming exclusive federal jurisdiction and a public-interest framework to assess wagers on sports — and, according to the plaintiffs, also on terrorism, assassinations and wars. The states answer that betting on sports remains gambling, that Congress never intended to allow wagering on CFTC-regulated exchanges, and that the Commission failed to weigh addiction, rigged markets, vulnerability of minors and the impact on state licensing systems for sports betting. The split is already in the appeals courts: the Massachusetts Supreme Judicial Court has just upheld the ban on Kalshi in the state, while a federal circuit had sided with Ohio and Tennessee in their power to regulate such contracts as gambling.

## ETFs: +$571 million after six weeks of outflows, on-chain: 824,000 BTC move house

On the market, U.S. spot bitcoin ETFs break the bleed: $571 million of net inflows in the week ended December 11, after six weeks of outflows totaling $7.8 billion (SoSoValue/Farside). Fidelity FBTC leads with $606 million, BlackRock IBIT adds $42.2 million, but December stays negative by $804 million: a bounce, not a reversal.

At the same time Glassnode measures the quiet migration tied to quantum risk: 824,000 BTC moved in 30 days from addresses with exposed keys (address reuse) to fresh addresses, from 7.27 million to 6.36 million BTC exposed, 610,000 transactions and over $30 billion moved in a week according to Chainalysis, with only 3% landing directly on exchanges. The figure, picked up by Bitcoin Magazine, is not selling but key hygiene: the threat is not imminent, the cleanup is already underway.

## MiCA, stablecoins and a leak that keeps burning

In Europe banks defend MiCA's ban on interest for stablecoins while the industry — Aave front and center with Stani Kulechov — pushes to scrap it. The ECB and EBA would go further and extend the ban to lending, borrowing and staking that today sidestep the rule by generating yield off-perimeter. The Commission, in its MiCA review running to mid-2027, has not yet proposed amendments: the front remains open.

The same day Trezor updates the breach at logistics partner Skladon: on top of the ~27,000 shipments from August–November come 114,133 customers confirmed on December 9 and 13 — 10,169 orders between November 8 and December 4 and 103,964 old orders from 2021 never anonymized. Names, phones, addresses, emails and order details exposed; no seeds involved, but significant physical-phishing risk. Trezor has cut retention from 90 days to 24 hours post-delivery.

## A local proxy to avoid being profiled

Closing the loop is Vitalik Buterin: lunarproxy, a Go daemon built on the standard library, exposes an OpenAI-compatible API in front of three backends — Tor or ShadeNet for network anonymity, zkAPI for paying without revealing identity, local prompt rewriting with a model like qwen4:35b to blur stylistic fingerprints. It is alpha, personal, tokenless, but the idea is clear: if closed providers do not offer trustworthy TEEs, privacy has to be built on your side of the wire.

Three different stories, one question: who controls the infrastructure that value passes through — the rule, the key, the request — when technology lets you move everything elsewhere overnight?

---
*Verified sources: Reuters 14/12/2026 + New York AG and Ohio AG statements 14/12/2026 + CoinDesk 14/12/2026 (24 states vs CFTC, rule 4/12/2026, Columbus Ohio suit, exclusive swap under Dodd-Frank); Cointelegraph 14/12/2026 + TradingView/RTRS (spot ETF +$571M week ended 11/12, end of 6-week $7.8B outflow, SoSoValue/Farside, Fidelity $606M); AlphAI/Glassnode 14/12/2026 + The Coin Republic/Chainalysis 13/12/2026 (824K BTC from 7.27M to 6.36M, 610K tx, $30B, 3% to exchanges); Crypto Briefing 14/12/2026 + BlockBoard + Euronews 22/09/2026 (MiCA interest ban, ECB/EBA extension to lending/staking, Kulechov); Trezor blog 15/11/2026 updated 14/12/2026 + The Block 14/12/2026 (Skladon 114,133 customers, 10,169 + 103,964); GitHub vbuterin/lunarproxy + Crypto Briefing lunarproxy 15/12/2026 (Tor/ShadeNet, zkAPI, prompt rewriting) — consulted on 15/12/2026.*
