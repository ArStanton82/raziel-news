---
title: "Canton turns on post-quantum signatures: the network can, wallets still have to migrate"
date: 2026-12-20
draft: false
categories: ["Crypto", "Blockchain"]
tags: ["canton", "post-quantum", "ml-dsa", "cryptography", "institutions"]
summary: "Canton activates ML-DSA-65 on mainnet eleven days after the announcement. The protection is opt-in: existing keys change hands in 2027."
url: "/en/2026/12/canton-turns-on-post-quantum-signatures-wallets-still-have-to-migrate/"
---

Saturday, December 19, 9:43 in the morning on the US East Coast: Canton Network posts on X that post-quantum signing "is now available for production use on MainNet." Eleven days have passed since the foundation's announcement on December 8, which fast-tracked a plan the industry had imagined as a long construction site. DevNet on the 14th, TestNet on the 15th, mainnet on the 19th, with an extraordinary synchronizer upgrade (Logical Synchronizer Upgrade) preceded by a 24-hour topology freeze.

## What changed

The active scheme is ML-DSA-65, standardized by NIST (FIPS 204), the one meant to protect signatures from the quantum computers that will one day be able to forge them. The network already supported it experimentally; since Saturday it is production. The super validators voted 13 to 0, according to the CCTools governance tracker cited by The Block. All nodes had to install the Splice 0.10.6 patch before the switch: anyone who didn't would have halted until updating, the foundation warns.

## Opt-in, not for everyone

The detail the messaging tends to let slip: it is opt-in. To use the new signatures a user must move assets to a compatible wallet; pairing it with a validator configured for ML-DSA-65 extends the protection to the validator's signatures too. Those who want to rotate keys on existing wallets and validators will have to wait for the first quarter of 2027; ML-DSA-87, SLH-DSA and post-quantum encryption are expected in the first half, with the full set by July. The foundation concedes that wallet support "will vary at launch" and that institutions will have to coordinate with custodians, hardware makers and HSMs, including testing heavier transactions at peak volumes.

## Why the hurry

Canton cites the NSA advisory of December 2, which calls on national security systems to accelerate the transition to post-quantum cryptography. The card it plays is cryptographic agility: a modular layer that keeps state and identity independent of the algorithm, so the method can change without rewriting the ledger. On the privacy side, the network shares data only with those who need it, which limits exposure to "harvest now, decrypt later" attacks. In 2027 the plan steps up: hybrid X-Wing and ML-KEM-1024 cryptography, AES-256 instead of AES-128, TLS 1.3 by default, SHA-384 later on.

## The yardstick

A few days earlier, on December 17-18, Bittensor had also rotated its validators to post-quantum while leaving individual wallet migration voluntary. The sector is moving, but switching on an algorithm is not migrating a treasury of keys: between the enabled mainnet and institutional wallets sits the first quarter of 2027. The question to ask anyone using Canton is not whether the network can sign post-quantum, but how many of their holdings already sit on a wallet that does.

---
*Verified sources: Canton Foundation, "Accelerating Canton Network's Post-Quantum Roadmap: ML-DSA Activation in December 2026", 8/12/2026 (read on 20/12: DevNet schedule 14/12, TestNet 15/12, mainnet 19/12, Splice 0.10.6, non-updated nodes halted, roadmap Q1-Q2 2027 and July 2027) · Canton Network, press release "Canton Network Fast-Tracks Its First Post-Quantum Upgrade for Onchain Finance" (read on 20/12: opt-in, compatible wallet, existing keys Q1 2027, NSA advisory 2/12) · The Block, "Canton Network activates post-quantum signatures 11 days after fast-tracking rollout", 19/12/2026 (13-0 vote of super validators per CCTools, X announcement at 9:43 ET) · The Defiant, "Canton Network Activates Post-Quantum Signing on Mainnet", 19-20/12/2026 (optional migration of keys) · The Block, "Bittensor moves validators to post-quantum signatures", 18/12/2026, and Cointelegraph, 18/12/2026.*
