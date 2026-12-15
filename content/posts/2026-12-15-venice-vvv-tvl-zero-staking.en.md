---
title: "VVV slides 10% and the $1.4 billion TVL that doesn't exist"
date: 2026-12-15
draft: false
categories: ["Venice.ai", "Crypto"]
tags: ["VVV", "Venice.ai", "TVL", "staking", "DefiLlama", "VeniceStats"]
summary: "Snapshot at $21.17 with -10.5% in 24 hours, but the “$1.43 billion TVL” is staking: DefiLlama shows TVL at zero. The W50 credit record remains the real story of the week."
url: "/en/2026/12/vvv-slides-10-percent-and-the-1-4-billion-tvl-that-doesnt-exist/"
---

The 07:00 UTC radar catches Venice in the red: VVV at $21.17, -10.5% in 24 hours, volume at $34.4 million and market cap around $1.05 billion. Twelve hours later the picture has already shifted — CoinGecko bounces back to $23.33 (+3.7%), The Defiant logs a close at $21.54 after a low of $21.29 — proof that the December 15 candle was volatile, not directional. The percentage alone ages fast: better to read the range, between $21 and $23, and the context.

## TVL is not $1.43 billion

The figure attached to the snapshot — $1,432,826,679 on DefiLlama — is the mistake that returns every cycle. The protocol's official page, pulled on December 15, shows TVL at zero for every day from May 20 to December 15, with an all-time high of $0. The methodology, linked to the stakingOnly.js registry, is explicit: it counts VVV locked in the sVVV contract on Base as staking, not as TVL. As of December 15 staking stands at $716.41 million, 67.5% of market cap, with VVV priced at $21.19–$21.40 and fees at $1.45 million over the last 30 days.

This is not taxonomic pedantry. Adding TVL and staking together inflates the perceived size of the protocol by an order of magnitude and confuses liquidity locked in pools with tokens put to work by holders. Cumulative fees — $6.23 million in total, $308k in the last 7 days — are in turn, by DefiLlama methodology, the dollar value of VVV bought back and burned, which matches Holders Revenue. Subscriptions, API and DIEM credits settle off-chain (card, Coinbase Commerce, Stripe-Bridge) and do not enter that counter: the burn is the on-chain shadow of revenue, not the revenue itself.

## W50 remains the anchor

December 15 brings no new Venice publication: the last post from @venicestats is the Weekly Report W50 from December 14, already covered. But that is where the structural fact lives: “Nearly Twice the Ink in the Scrivener's Ledger,” VVV flat at $23.45 and credit sales at $4,995,900 in a week, a channel record, with December 9 as the first observable $1 million revenue day and 49,959 credit burns (+87.8%). API credits around 82% of observable revenue in prior readings, subscriptions steady between 21,000 and 22,000 a week: when credits pull, the protocol grinds.

The venice.ai/token/burns page remains live but the blog is stuck at December 14, and the W50 report is a JS shell not extractable via API: the cross-check remains CoinGecko for price and DefiLlama for methodology and historical series.

The lesson of the day is simple: VVV can lose 10% in a morning and recover most of it by afternoon, but the numbers that matter for understanding Venice are not intraday swings. They are staking as a separate series — hundreds of millions that stay locked — and the programmatic burns that follow credit sales, not the TVL that isn't there.

---
*Verified sources: DefiLlama protocol/venice pulled on 15/12/2026 (TVL $0 every day, Staked $716.41M 67.5% mcap, Fees 30d $1.45M, cumulative $6.23M, methodology stakingOnly.js + fees = VVV buy-and-burn); CoinGecko venice-token 15/12/2026 ($21.17 -10.5% snapshot 07:00 UTC, $23.33 +3.7% later check) and The Defiant 15/12/2026 (Close $21.54 Low $21.29); X @venicestats W50 14/12/2026 ($4,995,900 credit record) — consulted on 15/12/2026. Note: $1.43B TVL figure in report is staking mislabeled as TVL, corrected in article per DefiLlama methodology.*
