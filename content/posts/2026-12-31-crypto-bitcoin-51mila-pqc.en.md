---
title: "Bitcoin climbs back to $51,000 as five agencies put 256-bit curves out of standard"
date: 2026-12-31
draft: false
categories: ["Crypto", "Blockchain"]
tags: ["bitcoin", "post-quantum", "waystone", "secp256k1", "nist"]
summary: "Thursday's 7% gain with $350 million in shorts liquidated lands the same day NSA, NIST and CISA give elliptic curves a deadline."
url: "/en/2026/12/bitcoin-climbs-back-to-51-000-as-five-agencies-put-256-bit-curves-out-of-standard/"
---

Bitcoin gained more than 7% on Thursday, touching $51,629 before pulling back: mid-morning it trades at $50,971 on CoinGecko (+4.5% in 24 hours), $50,943 on DefiLlama. In 24 hours $424.8 million of bitcoin positions were liquidated, 82.4% of them shorts (CoinGlass, via Cointelegraph). The rally arrived with hawkish Fed minutes and two technical news items out between the 30th and the 31st.

The first is a document from five agencies. The second is a compromise between developers.

## What the five agencies say

The joint statement from ODNI, ONCD, NSA, CISA and NIST, dated 30 December, follows the one of 2 December: mathematical discoveries at American frontline AI labs would pose a risk to traditional public-key cryptography. The list to migrate «on an accelerated timeline» includes DSA, the deprecated Diffie-Hellman groups (IKE 22, 23, 24), pairing-based cryptography and prime-field elliptic curves other than P-384 and P-521, «for example P-256 and Ed25519». Bitcoin's secp256k1 curve is not named, but falls into the category (both Cointelegraph and CoinDesk note it). DSA, Diffie-Hellman and pairing are judged the most exposed: immediate mitigation. The same day NIST published the revised timeline: curves under 384 bits are deprecated now, no longer allowed after 31 December 2027 (except to verify existing signatures), RSA and P-384 or larger deprecated after 31 December 2028, everything generally retired after 2032. The statement cites executive order 14412 of June 2026.

## The Waystone compromise

A few hours before the document, Antoine Poinsot announced on Delving Bitcoin the revision of the Waystone proposal: the new P2MR output format can protect funds with secp256k1 alone, a choice the previous version forbade and the rival Hashstone allowed. «A consensus change requires broad agreement, and an output type that forces stronger cryptography in every leaf would not get it,» Poinsot writes, adding that «the known algorithms do not exceed the 128-bit security level of secp256k1» and that «there is no reason to panic». Matt Corallo told Delving Bitcoin that new wallets built only on 256-bit curves would remain «a significant mistake», but that this is a different question from having a 256k1-only option in P2MR today. CoinDesk recalls that Waystone does not freeze coins, does not block transactions and has no activation date.

## Why the price rises on news like this

They are two readings of the same paragraph: for a national system it is an urgency, for Bitcoin it is one more option. The agencies did not write «secp256k1»; the developers replied by keeping the alternative and «strongly recommending» the new one. No known attack exceeds 128 bits. But the timeline, once written, also dates the argument: a wallet created today with secp256k1 alone is a wallet built to be migrated. It is the uncomfortable reading of Corallo's compromise, and it is worth more than a 7% day.

---
*Verified sources: NIST, USG Follow-Up Joint Statement on Post Quantum Cryptography (30 Dec 2026, full text); NIST CSRC, «Accelerating Cryptographic Algorithm Transition Timelines» (30 Dec 2026, with the 31/12/2027, 31/12/2028 and 2032 thresholds); Cointelegraph 31 Dec 2026 (the rally, $51,629, $424.8 mln in liquidations with 82.4% shorts via CoinGlass, Fed minutes); Cointelegraph 31 Dec 2026 «Bitcoin dev stands by Waystone compromise despite NSA warning» (quoting Corallo on Delving Bitcoin); CoinDesk 30 Dec 2026 «'Rough consensus' in sight…» (Poinsot, direct quotes, no activation date, the announced BIPs); CoinGecko simple price and DefiLlama coins API for the price level on 31 Dec ($50,971 and $50,943). Discrepancies noted: the report attributes to Poinsot the line about «more conservative cryptography», which does not appear in the primary sources consulted (the caution about new 256-bit wallets is Corallo's); the number of three BIPs comes from @BitcoinMagazine, not from the primary source; the report gave $350 mln in shorts liquidated, confirmed as 82.4% of $424.8 mln; the intraday high of $51,629 was not found in a second independent source at the exact moment, but the $51,244 level appears in the Cointelegraph ticker.*
