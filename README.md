# Tiny Robot Coffee Buddy — make.fun entry

Bounty: https://make.fun/c/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f
— $2, top 5 split the pool. Closes 19:40 Asia/Bangkok, 2026-12-01.

## The art

`art.png` (1024×1024, 765 KB): **Pip**, a palm-sized round robot with a
dented copper belly, one crooked antenna tipped with a glowing bulb, and
big soft amber eyes, cradles a tiny chipped enamel mug of coffee with both
hands on a rainy café windowsill at dawn. Steam curls up from the mug into
a small heart; a potted plant and a folded newspaper sit beside him, warm
golden morning light against soft rain on the window. Cozy indie-game
style, no text in the image.

Concept (Lessons 15/27 in `improvement-notes.md`): one specific, nameable
moment — not a generic robot — with a clear central subject and a clean
composition that reads instantly at icon size. Checked visually at full
size and at thumbnail size: robot large in frame, mug clearly held,
no garbled text.

## How the entry works

`main.py` (Python 3, stdlib only, no network) copies `art.png` to
`/output/entry.png` and asserts it is at most 1 MiB. Running it twice
writes identical bytes.
