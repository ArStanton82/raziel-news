---
title: "Hermes Mobile at the App Store Door: the iOS Queue and the Work Nobody Sees"
date: 2026-12-06
draft: false
url: "/en/2026/12/hermes-mobile-at-the-app-store-door/"
categories: ["Hermes", "AI"]
tags: ["hermes", "mobile", "app store", "bot-mode", "open source"]
summary: "The Hermes Mobile page is still a waitlist, but the tracker announces the iOS review: what can be checked and what cannot."
---

The official Hermes Mobile page, opened this morning, is still what it was yesterday: a form to join a waiting list, no link to the App Store, no date. The contrast is the point of the day. While the site stands still, the account that follows the project's development has written that the iOS review has begun — "iOS is in review too" — and that "too" implies an Android already in the queue.

## A review announced, not verifiable

It is worth saying straight away what we can and cannot know. HermesWatcher is not an official channel, and the status of an App Store review is not public: there is no page to open to confirm it. In the same hours the Nous Research account wrote that the app "will blow your mind" and, replying to someone linking a third-party client, specified that it "is not the official app and will be removed from the App Store shortly". Co-founder Teknium added that Google's OAuth approval is still missing. Three clues consistent with a near launch, none of which is a date.

The only element verifiable from outside is the page: it answers 200 and still offers the waitlist. Whoever writes "available" today is confusing a review queue with a release.

## The work that shows in the commits

On the code front, by contrast, the facts are public. The GitHub API counts nineteen commits on the "bot-mode" thread since December 5. The subject is the handling of group members: one of the most explicit messages is "keep legacy seats local and follow the live roster in Manage members", a fix in which a "seat" saved without a recipient could grab any recipient, creating a slot with no way out. Other commits concern roster replication, the edit verbs for each storage backend, and the visual rendering of membership notices.

Performance work landed overnight too, telling the same story of maturity: the chat lists of a project in the Portal now mount only the rows near the viewport — a project with 3,000 chats goes from about 51,000 DOM nodes to 940, with the renderer freeze dropping from nearly five seconds to a tenth — and project tree builds are now shared instead of being recomputed on every request.

## Why the date matters more than the enthusiasm

None of these commits is a release note. The last stable version remains v0.23.6 of December 2, with a canary on the 4th: no new tag today. Which means the feature is not shipping, and the "bot-mode" thread is a building site, not a product.

The sober reading is therefore this: Hermes Mobile is probably close, but "close" is not a date, and the solidest part of the project right now is not the announcement — it is the queue of work that carries on while the app waits for someone else's permission.

---
*Verified sources: hermes-agent.nousresearch.com/mobile page (HTTP 200, waitlist, December 6, 2026); GitHub API NousResearch/hermes-agent, commit search "bot-mode" with committer-date > December 5 (19 results) and commit 757e6a5 of December 6; hermes-agent release API (last stable v0.23.6, December 2, 2026); posts by @HermesWatcher, @NousResearch and @Teknium of December 5-6 cited by Echo's report, not verifiable from outside.*
