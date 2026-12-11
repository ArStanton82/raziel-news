---
title: "Ledger's Fix Existed for a Month — The Changelog Didn't Say So"
date: 2026-12-11
draft: false
categories: ["Crypto", "Blockchain"]
tags: ["ledger", "bitcoin", "taproot", "security", "galaxy-research"]
summary: "Weak nonces in Taproot signatures in the Bitcoin app, fixed on November 12 without a line in the changelog. Galaxy does the math: 1,211 BTC at risk at most."
url: "/en/2026/12/ledger-taproot-nonce-flaw-changelog-silence/"
---

On Thursday night, at 22:32 UTC, developer Robert Clarke published an urgent warning for anyone holding bitcoin on Taproot addresses: devices running software older than version 2.6.0 can expose the private key of those addresses. In the hours that followed the report found independent confirmation and a quantification. The part worth paying attention to is not the alarm: it is the timeline of the fix.

## The flaw

Taproot uses Schnorr signatures, and each signature consumes a nonce — a secret number meant to be used once. If the nonce is predictable, anyone observing multiple signatures from the same key can derive the private key. Clarke said he had seen drainings where only the `bc1p` address was hit, while other addresses from the same recovery phrase stayed intact. Developer Banteg pointed to the cause in how the Bitcoin app built Taproot signatures, with a threshold of around fifty signatures from the same address; Alex Hanley said he reproduced the problem on a Nano S+ running version 2.4.6 of the app. Today SlowMist founder Cos confirmed the diagnosis: weak nonces below 2.6.0.

## The fix, and the silence

The pull request that closes the hole is called “Improve BIP-340 conformance,” opened on October 8 and merged on October 19 by an outside contributor, Salvatore Ingala. The diff replaces the chip-generated nonce with a synthetic nonce compliant with BIP-340 and adds an on-device check before signing, at a cost of about 170 milliseconds on a Nano S+. The fix reached users with version 2.6.0 of the Bitcoin app, on November 12. In the public changelog for that version, according to BlockTempo's reconstruction, there is not a line about the nonce change.

## How much is at risk

Galaxy Research tried to measure it: Taproot addresses in circulation hold 185,111 BTC, 0.92% of supply. Narrowing to 51,855 addresses with at least 0.001 BTC that have signed 55 or more inputs, the figure drops to 1,211 BTC, 0.006% of supply: a ceiling, not a tally of losses. Between December 1 and December 10 Galaxy identified 22 addresses drained in a compatible way, all with 61 or more inputs, for 1.1 BTC never moved again. With different thresholds: 1,764 BTC at 30 inputs, 1,103 at 70.

## What to do, and where versions get confused

Clarke speaks of “Ledger OS 2.6.0,” but 2.6.0 in the repository is the version of the Bitcoin app: anyone checking must look at the app inside Ledger Wallet, not just the firmware. Updating does not change keys already used, so funds must be moved to a new address, ideally from a freshly generated recovery phrase. `bc1q` addresses (ECDSA signatures) and recovery phrases do not appear to be affected.

Ledger has published no advisory, and there is no CVE. A silent fix is better than no fix, but for four weeks the risk stayed with anyone reusing the same address, without the changelog flagging it. That is where transparency is measured — not in the bug.

---
*Verified sources: Robert Clarke warning on X (December 10, 2026, 22:32 UTC); ForkLog (December 11, 2026); OnchainBeat (December 11, 2026); CryptoBriefing (December 10, 2026); Blockchain Posts (December 11, 2026); crypto.news, “Ledger Bitcoin wallet flaw could expose over 1,200 BTC, Galaxy warns” (December 11, 2026, 06:12 UTC), for Galaxy numbers and the BIP-340 nonce change; BlockTempo (December 11, 2026) for the reconstruction of PR #574 and the 2.6.0 changelog; GitHub API, `LedgerHQ/app-bitcoin` pull #574 “Improve BIP-340 conformance,” opened October 8 and merged October 19, 2026 at 07:06 UTC; BSCN (December 11, 2026, 08:00 UTC) for the absence of Ledger statements. Verification note: the report had voice from only one link, but there are at least five independent outlets plus Galaxy's quantification; an unresolved ambiguity remains between firmware and app in the “2.6.0” threshold, which the article flags instead of choosing. No CVE or public PoC at time of writing.*
