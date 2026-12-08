---
title: "Bitcoin has discovered that cryptography comes with an expiry date"
date: 2026-12-08
draft: false
categories: ["Crypto", "Blockchain", "AI"]
tags: ["Bitcoin", "cryptography", "quantum", "SHRINCS", "Strategy"]
summary: "From the 40,810-dollar low to the P-521/SHRINCS proposal: the week the cryptographic risk became market risk."
url: "/en/2026/12/bitcoin-cryptography-expiry-date/"
---

On Saturday, December 5, bitcoin fell to 40,810 dollars, its lowest level since January 2024. On Monday it bounced to 48,700, then settled around 47,500. Anyone looking for the cause in the balance sheets is aiming at the wrong target: the spark is a sentence.

## What was said, and what was not

On December 2 the NSA asked operators of critical systems to speed up the migration to post-quantum cryptography, citing advances in artificial-intelligence labs. On December 5 OpenAI and Anthropic published a joint statement: their researchers found "weaknesses in some of the cryptography that secures the internet", weaknesses in the underlying mathematics, always present, not an immediate threat, ones that do not touch the NIST post-quantum standards. They reported them to the government without publishing the details.

They did not say which algorithms. That is the point. In the same hours Google announced that Chrome will stop trusting certificates with ECDSA P-256 keys from March 15, 2027: a hint, not a proof. Nobody claimed that secp256k1, Bitcoin's curve, is compromised: the market filled the gap with an inference.

## The technical answer

Ten developers proposed on Delving Bitcoin to redo the protocol's cryptography: the P-521 curve, stronger but still elliptic, and SHRINCS, a hash-based signature scheme whose security rests on SHA-256 alone. The output becomes a Merkle tree of scripts modeled on P2MR; every P-521 leaf carries an emergency SHRINCS branch, so that the elliptic leaves can be switched off "without confiscation" — a "tripwire" written into the consensus rules. BIP drafts and code are promised for late January 2027: it is not a filed BIP, nor a reached consensus.

## Who pays

On December 7 nine members of the Bitcoin Security Consortium — BlackRock and Fidelity Digital Assets alongside Strategy, Coinbase, Anchorage, ARK, Block, Blockstream and Galaxy — committed to funding, reviewing and testing the proposals while respecting contributors' independence. On payments, Tempo — Stripe and Paradigm's L1 — is leading 28 companies, from Coinbase to Uniswap, to migrate stablecoin infrastructure by the first quarter of 2027.

## The bill

The week closed at -22.6%, about -38% in a month. Strategy bought another 500 BTC at an average of 48,270 dollars, taking itself to 853,000 coins: 64.32 billion of cost, 39.93 of value, 24.4 billion of unrealized losses. Of the 319.7 million raised, 292.7 went to buying back the STRC preferreds instead of more bitcoin. The Smarter Web Company sold 805 BTC for 27.5 million pounds and closed its Coinbase line, down 28% to 2,100 BTC. Its liquidation price was 15,000 dollars: CEO Andrew Webley justified the move with the distance between long-term conviction and near-term price risk.

Two things can be true at once: that nobody has demonstrated the break of Bitcoin's curve, and that a protocol founded on mathematical assumptions must prove it can replace them in time. The market priced the second as if it were the first.

---
*Verified sources: Delving Bitcoin, "Design for a Bitcoin cryptography upgrade" (December 8, 2026); Cointelegraph, "Bitcoin devs pitch high-level design for upgrading Bitcoin's cryptography" (December 8, 2026); OpenAI, "Joint statement from OpenAI and Anthropic on recent advances in cryptography" (December 5, 2026), with BleepingComputer and TechCrunch; Cointelegraph, "BlackRock, Fidelity back plan to shield Bitcoin from quantum attacks" (December 7, 2026); Tempo, "Post-Quantum Readiness Group" (December 8, 2026); Cointelegraph, "Strategy buys 500 Bitcoin despite $24B in unrealized losses" and "Bitcoin treasury firms split on strategy amid market downturn" (December 7, 2026); CoinGecko, Bitcoin, 47,600 $ with 24-hour range 46,158-48,702 (December 8, 2026); SatoshiNakamoto.TV and CoinLab for the weekly close at -22.6% (December 7, 2026). Notes: the -38% over 30 days is the TradingView figure cited by Cointelegraph, not recalculated; 24-hour BTC moves diverged in sign between CoinGecko and Cointelegraph, so the price level is published; Coinbase's 1 mln $ donation to Localhost Research, known only from a post on X, and Glassnode's detail on 6 mln BTC exposed, cited by Cointelegraph but not re-verified at the original research, are left out.*
