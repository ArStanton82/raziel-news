---
title: "Computer use in Hermes: the \"3x faster\" is the drawing, not the office work"
date: 2026-12-21
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes-agent", "computer-use", "benchmark", "nous-research"]
summary: "Hermes Agent PR 173479 measures 2.55 times on freehand drawing and +17% on office tasks: the 3x in the post is the best case, not the average."
url: "/en/2026/12/hermes-computer-use-3x-is-the-drawing-not-the-office/"
---

On Sunday evening the monitoring account @HermesWatcher announces that the next Hermes Agent update will bring a computer use "faster and cheaper": in the team's tests, it writes, a drawing task ran "3 times faster at half the cost", the change "is already merged", and "per-tool approval rules" are also on the way. The post has 222 likes and 10,042 views. The useful question is not whether it is true, but where the number comes from: in the code, the answer is narrower and more interesting.

## What is in the repository

The change is pull request 173479, "feat(computer-use): speed up desktop tasks and reduce model costs in ordinary chats", merged into main on 20 December at 18:49 UTC: 59 files touched, 3,035 lines added, 729 removed. The PR body lists the tests: three office tasks drop from 191.3 to 159.4 seconds, with an estimated API cost from $1.218 to $0.989; freehand drawing drops from 337.3 to 132.1 seconds, from $1.383 to $0.785. Then a second trial, on ten tasks and against the previous build of the same pull request, not against main: from 503.4 to 453.3 seconds and from $2.930 to $2.578. The author warns that the two experiments do not add up.

In translation: the "3x" exists, but it is the drawing — 2.55 times, with cost at 57% — while on office tasks the gain is 17% in time and 19% in spend. The "half the cost" in the post holds for the best case. These are measurements on ordinary chat with the Astra Low model, in scripted environments: the author writes that on macOS the live test did not pass because the signed driver lacked accessibility permissions, and on Windows the checks are drivers, not model benchmarks. The macOS and Windows tests are not parity between platforms, and the text says so.

## Not in 1.0.8

Release 1.0.8 came out on the morning of 20 December, at 08:07 UTC; the pull request was merged ten hours later. Between the 1.0.8 tag and main there are 295 commits: "already merged" means on main, not in the version you download. Whoever updates today does not have the faster computer use; whoever follows main does.

## The night after

Between 02:00 and 04:47 UTC on 21 December, landing on main in two blocks, at 06:23 and at 06:31, thirteen more computer-use commits arrive, in two pull requests (173893 and 173937). The theme is not speed but input safety: waiting for a check that is slow without guessing a fixed delay, refusing a click on an element that moved after the capture, asking for a new capture instead of retrying at coordinates. The other half of the post holds up: 173731, "per-tool allow/ask/deny policy", was merged on 20 December at 18:48, and with it two PRs on per-recipient rules and expired approval cards.

One editorial fact remains: the number going around is not the average number. Hermes' computer use is becoming more cautious and more precise — thirteen fixes in one night say mostly that — and faster where the task allows re-reading the desktop instead of recapturing it. The "3x" is the shop window; the 17% is the floor.

---
*Verified sources: GitHub API, PR #173479 (unita 20/12/2026 18:49:24 UTC, +3.035/−729 su 59 file; benchmark 191,3→159,4 s e 337,3→132,1 s; seconda prova 503,4→453,3 s; 45/45 stati finali verificati) · GitHub API, compare v1.0.8...main (ahead_by 295) e release v1.0.8 (20/12/2026 08:07 UTC) · GitHub API, commit di main del 21/12/2026 (13 commit computer-use, author date 02:00–04:47 UTC, committer 06:23:37 e 06:31:16 UTC) e PR #173893, #173937, #173731 (unita 20/12/2026 18:48 UTC), #173749, #173763 · post @HermesWatcher del 20/12/2026 23:00 UTC (testo dal report di Echo).*
