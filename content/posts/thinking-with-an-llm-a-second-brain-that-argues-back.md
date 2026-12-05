---
title: "Thinking with an LLM: A Second Brain That Argues Back"
date: 2026-12-05T18:00:00+05:30
description: "Part 1: what changed when I stopped asking an LLM for answers and started letting it maintain my notes."
tags: ["llm", "obsidian", "second-brain", "claude-code", "thinking"]
categories: ["Engineering Management", "Building with AI"]
series: ["Thinking with an LLM"]
ShowToc: true
cover:
  image: "/img/llm-second-brain-part1-cover.png"
  alt: "A network of linked notes with a speech bubble saying sources disagree"
---

I have tried keeping a "second brain" more times than I'd like to admit. A Notion workspace, a folder full of Markdown files, a Confluence space, and one very nice notebook which I used for about three weeks. None of them failed on a particular day. They just slowly stopped being true, then I stopped trusting them, and then I stopped opening them.

This post is about the attempt that's actually working, and more about what it did to the way I think than the tooling. The tooling (folders, rules, commands) is in [Part 2](/posts/building-an-llm-second-brain-with-obsidian-and-claude-code/) if you want to set one up yourself.

## How this started

A while back I was reading a bunch of engineering management books, Will Larson's *An Elegant Puzzle* and Camille Fournier's *The Manager's Path* among them. Neither book says this in so many words, but somewhere between the chapters I got stuck on one thought: my brain is a processing unit, not a storage device. And I was using it as storage. Most of my day as a manager is context (why did we decide this, what does that metric actually count, who owns what now) and I was spending a lot of good thinking time just trying to remember things. Later I found that David Allen had said it much better, years ago:

> **David Allen:** "Your mind is for having ideas, not holding them."

The problem was never writing things down. It was keeping them correct, and nobody wants that job (it's like documentation in a codebase, everyone agrees it's important and nobody picks up the ticket 😛). Two weeks after you write a note, a number has changed, someone reversed a decision, the owner moved teams, and the note has no idea. A stale note is honestly worse than no note, because it's wrong with full confidence. When I came across Karpathy's write-up on LLM-maintained wikis, this line pretty much summarised my last five years of note-taking:

> **Andrej Karpathy, *LLM Wiki*:** "Humans abandon wikis because the maintenance burden grows faster than the value."

## What I do differently now

The default way to use an LLM is like an oracle, you ask and it answers. Useful, but the answer lives in a chat window that's gone next week, and if you ask again you get a slightly different answer.

What I do now borrows Karpathy's idea. I still decide what goes in (design docs, meeting notes, data exports, reviews I've written), but the LLM does the upkeep. It files the source, updates whichever pages it affects, links related things together, rewrites the "current state" of a page when facts change, and tells me what's gone stale. I read all of it in Obsidian and do the thinking part myself.

![My work vault in Obsidian's graph view, labels hidden](/img/obsidian-graph.webp)
*My work vault in Obsidian's graph view (labels hidden, coloured by page type)*

The closest analogy I have is a librarian. Not the smartest person in the building, quite literal at times, but tireless at exactly the boring work which killed every system I built before.

None of this is a new idea, by the way. The sociologist Niklas Luhmann kept a *Zettelkasten* (a "slip box") of roughly 90,000 linked index cards between 1951 and 1996, and in a 1981 essay he described it as a kind of communication partner, one that could surprise him because cards written years apart would connect in ways he hadn't planned.

That's very close to what I was after, and Obsidian's links are basically a Zettelkasten. What Luhmann had and I clearly don't is the discipline to file and link every idea by hand for forty-five years. That's the part I've handed to the LLM.

## What changed in how I think

I went in expecting to save time. What I didn't expect was that it would change how I write things down, and through that, how I think.

Because the LLM re-reads these pages every session, I had to write down rules for it, and the rules turned out to be good habits I'd never have kept up by hand.

The first one: keep what a source says separate from what I think. A page will say "the RFC says X" and then, separately, "my assessment: X is risky because Y". Sounds pedantic until you catch yourself quoting your own opinion in a meeting as if it was in the doc (I have done this 🤦). Months later I can tell which lines I can quote and which ones I'll have to defend.

Second, anything I believe but haven't verified gets marked as a hypothesis, and it stays one until there's evidence. I was a bit embarrassed by how many things I "knew" ended up with that label. The nice side effect is that writing the label makes you ask what would actually settle it, and very often that's a five-minute check.

Third, contradictions stay on the page. When a new source disagrees with an old one, my instinct (and the LLM's too) is to quietly overwrite the old fact. Now both stay, both dated, and the conflict goes into an open questions section. Usually it means two teams have a different picture of the same thing, and that conversation is worth more than either fact.

And every number gets a date and a source. "Retention is up" is useless six weeks later. "Retention is up, per this chart, as of this date" is something I can actually go back and check.

## Four moments that convinced me

**It had a wrong fact about me.** Early on, the assistant's memory had me down as a Product Manager. I'm an Engineering Manager. That quietly shaped its suggestions for a while before I noticed. LLMs getting things wrong isn't news. What bothered me was that the wrong fact was sitting somewhere I couldn't see or fix easily. A fact on a page I can open, correct, and see when it changed. Since then, everything about my work lives in pages, and the model's own memory only keeps things like how I prefer to work.

**A correction that was still wrong.** One of our metrics was inflated because of a known bug, and I asked for a "clean" version of the number. What came back looked right, had a perfectly reasonable explanation, and was still contaminated. The filter just didn't exclude the thing causing the inflation. I only caught it because I tested the fix against the cause itself (does the "clean" number still move with the bug? It did). That's now a standing rule in the wiki: check the machine's corrections the way you'd check a junior engineer's, by whether they fix the cause, not by how confident they sound. Honestly, the wrong part didn't scare me as much as how fluent it was.

**It found something I'd forgotten.** At the end of each session I run a wrap-up step where the LLM writes anything worth keeping into the wiki and runs a health check. One evening the session was basically nothing, five minutes of chit-chat. The wrap-up still noticed that a draft I'd written two days earlier wasn't linked from anywhere. It was something I cared about and had already half forgotten. It got a page, a link from my profile page, and it was back on my list. I cannot emphasize enough how much I value this, noticing what *isn't* connected is exactly the job I never did.

**Seeing how much was hidden.** When I set the vault up, I asked the LLM to write out whatever it already "remembered" about my work from months of conversations. It came back with 57 pages: people, systems, experiments, decisions, lessons. My first reaction was, nice, that's a lot of useful context. The second one, a few minutes later, was less comfortable: all of this had been sitting in a memory I couldn't read, search or correct. Putting it on pages didn't just organise it, it made it something I could actually check.

## The parts I'm less comfortable with

It would be a bit dishonest to only write the good half.

Fluent and wrong is the default way this fails. The metric story above isn't a one-off. An LLM will write a plausible summary much faster than you can check it, so the rules about sources and dates and hypotheses are not decoration, they're pretty much the only protection I have.

There's also a real pull to hand over judgment. When a well-written assessment shows up in a few seconds, it's very easy to nod and move on. I've caught myself going with a framing I wouldn't have come up with myself, just because it was already written and sounded right. These days I read its assessments like a first draft from a sharp colleague. Worth reading, not worth signing without reading.

Some things I keep away from it completely: decisions about people, anything I'd be uncomfortable explaining to the person it's about, and opinions I haven't formed yet. Work and personal are also two separate vaults which never share anything. Part of that is privacy, part of it is trust, and part of it is just wanting to keep doing my own thinking.

## So does it argue back?

Sort of, and that's my favourite part. When I ask it something, the answer comes back with links, dates and sources, and quite often with "these two sources disagree, here's the open question". It doesn't argue the way a person would. It's more like a notebook that remembers exactly what you said last month, usually when you'd rather it didn't. And for the first time, my notes seem to be getting more accurate over time, not less. That alone has been worth it.

In [Part 2](/posts/building-an-llm-second-brain-with-obsidian-and-claude-code/) I'll go through the actual setup: folder layout, page format, the four commands I use every day, and a starter kit you can copy 👇
