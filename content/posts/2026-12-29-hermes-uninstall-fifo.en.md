---
title: "Twelve uninstall fixes: Hermes's night work lands on main"
date: 2026-12-29
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes", "GitHub", "uninstall", "Windows", "security"]
summary: "Twelve fix(uninstall) commits in an hour, and a file called SKILL.md that could block every chat: the work on main, outside the releases."
url: "/en/2026/12/twelve-uninstall-fixes-the-night-work-lands-on-main/"
---

Between 04:52 and 06:22 UTC on 29 December the Hermes Agent repository received twelve commits with the same prefix, fix(uninstall), merged onto main at 06:55:54. No release, no announcement: only the part of the software nobody looks at until it has to leave the computer.

## What remains after a partial goodbye
The heart of the series is the uninstall that keeps the data. It deleted the checkout but left under the data root everything the package manager had put there — tool store, Python environments, uv and pnpm caches, «a few gigabytes that no Hermes command could reach any longer». Now the plan is computed while the checkout still exists, so dry run and removal name the same folders; shared folders are touched only if no other installation state remains, because a packaged Desktop app uses the same store. Links are not followed, on Windows 15 seconds are granted to someone else's lease, a tree is renamed before it disappears.

## The minutiae that decide
A path beyond MAX_PATH on Windows: with LongPathsEnabled off by default, node_modules in a source installation exceed 260 characters and rmtree stopped with «the directory is not empty», leaving almost everything behind. The store's lock file is not deleted while the uninstaller keeps it open, «because installers wait for that file». The user's choices — rejected tools, saved themes — remain but no longer count as an installation, and what cannot be judged is flagged, not removed.

## The file that was not a file
The last commit, at 06:56, is the most curious: a named pipe — or a link to /dev/zero, which git can preserve — called SKILL.md in a skill folder or plugin.yaml in a plugin folder blocked `hermes skills list`, `hermes plugins list` and the skill index in the system prompt: every new chat. open() on a FIFO waits for a writer, read() on /dev/zero never ends. The fix opens with O_NONBLOCK and rejects anything fstat does not declare a regular file. The message cites Copilot CLI 1.0.111 as its inspiration; the commit author date is 20 November, the arrival date the 29th.

## Outside the releases
None of this is in a build. The latest stable remains 1.1.2 from 28 December; this morning's canary was tagged at 06:47:14 UTC, eight minutes before the merge of the twelve fixes. On GitHub the day marks 476 commits. The same goes for the surroundings: the community plugin chalk that a watcher account reposts today lives in a repository stopped at 12 November, with two stars.

Uninstall is the point where a project declares what it thinks of other people's data. Twelve commits in one hour say this part of Hermes is being written seriously; they also say that until now trust was staked on a dry run that could name folders other than the ones removed.
---
*Verified sources: API GitHub NousResearch/hermes-agent — commits f8d702b e 33004f1, search/commits (12 commit fix(uninstall), committer-date 29/12/2026 06:55:54 UTC), releases e git/ref/tags/canary.20261229T064713Z-v1.1.2 (consultati 29/12/2026); API GitHub per il repository Nnadijoshuac/Hermes-chalk (ultimo push 12/11/2026).*
