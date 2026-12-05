# Fingerprints

Every site you build with **scroll-craft** gets one row here, appended after it
ships. The registry exists so your next build can prove it is a different page
rather than a re-skin of one you already made.

This file is **yours**. It starts empty on purpose: the gate is about not
repeating *yourself*, so it has nothing to say until you have built something.

The rules and the gate live in the skill's
`references/uniqueness.md`. Short version:

**A new build must differ from EVERY row below on at least 4 of the 6
dimensions.** Four against each row individually, not four on average across the
table. If a planned build fails, change the plan. Never edit a row to make room
for it.

The six dimensions are: **grammar**, **nav treatment**, **hero device**,
**act-sequence shape**, **close pattern**, **signature move**.

Dimension 6 is free, because a signature move is unique by definition. So the
gate really asks for three more out of the remaining five, and a build that
changes only grammar and world will fail it.

---

## The registry

| Build | Grammar | Nav treatment | Hero device | Act-sequence shape | Close pattern | Signature move | World | Port |
|---|---|---|---|---|---|---|---|---|

*(empty: your first build has nothing to clear, so build whatever the interview
points at. From the second onwards, this table is the constraint.)*

---

## What is taken

Add a bullet here whenever a build claims something a later build should avoid
reusing: a grammar, a nav treatment, a close pattern, a signature move, an
act-count-and-length band. The shared columns are what the next build inherits
as a constraint, so writing them down is the whole point.

Nothing is taken yet.

---

## Appending a row

After shipping, add one line to the table and one bullet to **What is taken** if
the build claimed something new. Fill every column. Say what the build shares
with existing rows.

Rows are append-only. A build that has been superseded stays in the table,
because the space it occupies is still occupied.

---

## Worked example

The skill's author kept a registry of twelve builds across eight page grammars.
If you want to see what a filled-in table looks like, and which shapes tend to
collide, read `EXAMPLES.md` in the scroll-craft repository. Treat it as
illustration only: those rows are somebody else's builds and they do **not**
constrain yours.
| mejorapaginas-v2 | split stage | divider as chrome: side labels pill + fix progress ticks | split hero, both headlines + name input over two built webs | pin(6) fix → 4 flow rows with per-side reveal → pin(1.8) collapse; 3 acts, ~9.8vh | divider collapses to the left edge, CTA (WhatsApp) in the winning column, name prefilled | the visitor's business name rewrites the old web, the new web and the close | light brand (#2445d4 on #f5f7fc) | v2/ |
| mejorapaginas-v3 | filmic one-shot | fixed frosted bar, wordmark + one CTA | pinned hero with a live CSS-3D phone carrying the visitor's business | pin(2) hero → pin(3.6) 96-frame exploded-view sequence → pin(1.8) count → pan(5) robots rail → flow reveal on paper → pin(1.3) spotlight close; 6 acts, ~14.7vh | pinned close with spotlight and magnetic WhatsApp CTA, name prefilled | an old website exploding into pieces that reassemble as a phone site, scrubbed by scroll | night navy + brand blue, paper cut for the network | v3/ |
