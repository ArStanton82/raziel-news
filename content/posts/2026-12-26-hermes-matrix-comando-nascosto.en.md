---
title: "Hermes, the command Matrix does not show in full"
date: 2026-12-26
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "matrix", "security", "approvals", "github"]
summary: "On Matrix the approval request strips pieces of the command and Hermes runs all of it: two issues opened on 25 December, low priority."
url: "/en/2026/12/hermes-the-command-matrix-does-not-show-in-full/"
---

There is a quiet way to betray a consent: show less than what will be executed. On 25 December at 07:01 UTC a user opened issue #176239 on GitHub for Hermes Agent: the approval message on Matrix loses pieces of the command, and once approved the full command runs. The report is still open, labelled `type/security` and `P3`, meaning low priority.

## The text that disappears

The Matrix adapter, before sending the reaction request, strips everything that looks like HTML or an image: it does so even inside the code block holding the command. A line like `# <script>`, an argument like `online="$(...)"` vanish from the HTML version of the message, and in most Matrix apps that is the one you read. In the issue's example the user sees only `rm -rf build`, approves, and the rest is executed with their permissions. The cause is pointed at `plugins/platforms/matrix/adapter_html.py` and `adapter.py`; version 1.1.1 and `main` are affected when Matrix is enabled.

One minute later, at 07:02, the second issue arrived, #176240: the approval prompt can hide an entire command as «secret», without saying it will run anyway. That one is open too.

## How much it actually weighs

The caveats are worth reading before raising the alarm. The authors' test used the real terminal tool and the real Matrix adapter, but no real model, no real Matrix app, and with the tirith scanner turned off: it does not show how easy it is to fool a model, nor whether the scanner would have stopped the command. Priority P3 says the project does not consider it an active breach. The knot underneath remains: if the message is a partial representation of the command, the reaction is not informed consent. The authors' proposal is to leave code blocks intact; there is no stopgap, and it is better to approve from another channel.

## Meanwhile in main

In the night between the 25th and the 26th, at least nine desktop fixes landed in `main`: files and search results staying in chat after the turn ends, actions on the focused tab instead of the first one, the `/plan` message staying as you wrote it, a deleted routine staying deleted. At 07:31 UTC today Hermes Bible counted 21 pull requests merged over the day. No new tag: the latest stable is still 1.1.1 from 24 December (20:49 UTC), with a canary published this morning at 07:38.

On the skill side, the unofficial account @HermesWatcher points to two things verified in the documentation: the bundled microsoft-office skill (version 2.1.0, Nous Research) that updates Word, Excel and PowerPoint files without Office installed, and the optional unbroker (1.0.0, author SHL0MS) for asking people-search sites to remove your data, only with recorded consent and no anti-bot workarounds. On 25 December Nous Research also zeroed the weekly limits of Nous Portal for all subscribers: a Christmas gift, not a higher ceiling.

The lesson is small and uncomfortable: an approval is worth as much as its rendering. Low priority does not mean no effect; it means nobody has used it yet.

---
*Verified sources: GitHub API NousResearch/hermes-agent issues/176239 (state open, created_at 2026-12-25T07:01:44Z, label type/security, platform/matrix, tool/terminal, P3) and issues/176240 (open, 2026-12-25T07:02:45Z) · commits 0d1afbd070 and b0e6904a8d read via API (author date 26/12 01:28Z and 03:43Z) · hermesbible.com/changelog (read on 26/12 at 07:31 UTC: 21 PRs merged) · GitHub API releases?per_page=3 (v1.1.1 published_at 2026-12-24T20:49:16Z; canary.20261226T064437Z-v1.1.1 07:38:18Z) · hermesagent.com/docs skills microsoft-office (v2.1.0) and security-unbroker (v1.0.0, SHL0MS) · aiaulis.com 26/12 (test details: real tool and adapter, no model, tirith off, low priority, proposed fix) · emergent.fm/news/819 and nousresearch.com for the Nous Portal weekly limit reset, 25/12 · @HermesWatcher post of 25-26/12 as reported by Echo's report (not verified via xurl).*
