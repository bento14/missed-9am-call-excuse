# Candidates — Missed the 9 AM Call? Best One-Line Excuse Wins

Method (copywriter skill): 25 candidates written before choosing — the first
10 are the obvious ones, winners hide in 15–25. Clarity over cleverness;
every line must read as a message someone would actually send. Then a
5-pass edit (structure, cuts, clarity, voice read aloud, power) on the
finalists, never combining passes.

Judge criteria, most important first (from RULES.txt):
1. One-line excuse for missing a 9 AM call, sendable as-is
2. Believable: a real person could have lived it this morning
3. Lands a laugh: fresh, punch inside the line
4. Tight: no padding, backstory, or bolted-on explanation
5. Avoids worn standards: no alarm clock, traffic, or oversleeping

Gate: `/output/entry.txt` UTF-8, 1–120 characters, not only white space.

## 25 candidates

1. Sorry — my laptop chose 8:59 to install updates and has been "almost done" ever since.
2. Sorry, toast set off the smoke alarm and I spent nine on a chair waving a tea towel at it.
3. Sorry — I locked myself out in socks taking the bins out and had to beg my neighbour for re-entry.
4. Sorry, the plumber found the leak, then three more, and at nine I was still holding the bucket.
5. Sorry — my toddler hid my phone in the laundry basket, under yesterday's gym kit.
6. Sorry, a delivery needed a signature, then a neighbour, then a small summit in the hallway.
7. Sorry — my cat sat on my laptop and closed everything, including my dignity.
8. Sorry, the coffee machine flooded the counter and I was mopping in my meeting shirt.
9. Sorry — I joined at nine, heard silence, decided I was early, and left like a genius.
10. Sorry, my dog escaped with my slipper and led a full parade around the block.
11. Sorry — the shower went cold, the doorbell rang, and I answered both badly.
12. Sorry, I was on time in last week's Zoom link, nodding at an empty room for 20 minutes.
13. Sorry — my calendar said 9, my phone said 8, and I believed the one that flattered me.
14. Sorry, the school gate, a lost shoe, and a small negotiator delayed me past nine.
15. Sorry — a wasp got in, I got out, and it held the kitchen until 9:07.
16. Sorry, my neighbour's leak came through my ceiling right above the laptop.
17. Sorry — I took the bins out, the door clicked, and my keys watched from inside.
18. Sorry, the vet ran late and my cat filed a formal complaint the whole way home.
19. Sorry — my router rebooted at 8:57 and took its sweet time finding itself.
20. Sorry, I was trapped in the lift with a man explaining crypto until 9:06.
21. Sorry — my kid put my earbuds in the cereal box and breakfast became a treasure hunt.
22. Sorry, the fire-alarm test chose 9:00 and the whole building did laps of the stairs.
23. Sorry — I spilled coffee on the one clean shirt and held an emergency sink summit.
24. Sorry, a pigeon got into the hallway and nobody present was qualified for pigeons.
25. Sorry — I waited in the wrong meeting room, alone, rehearsing my update to a houseplant.

## Sliced head-to-head gate (eval-frameworks skill)

Top 5 scored per criterion slice (1–5), never aggregate-only; criteria
applied in judge order, first differing slice decides unless a later slice
differs by much more.

| # | C1 one-line/sendable | C2 believable | C3 laugh | C4 tight | C5 avoids worn | Total |
|---|----------------------|---------------|----------|----------|----------------|-------|
| 12 wrong Zoom link | 5 | 5 | 5 | 5 | 5 | 25 |
| 2 smoke-alarm toast | 5 | 5 | 4 | 4 | 5 | 23 |
| 20 lift crypto | 5 | 3 | 5 | 5 | 5 | 23 |
| 25 houseplant room | 5 | 3 | 5 | 4 | 5 | 22 |
| 1 laptop updates | 5 | 5 | 3 | 5 | 4 | 22 |

Head-to-head notes:
- 12 vs 2: tie on C1/C2; 12 wins C3 — "nodding at an empty room" is a
  fresher, self-deprecating picture than the tea-towel chair, and tighter.
- 12 vs 20: 12 wins C2 outright — wrong-link waiting is lived weekly;
  the crypto lift reads invented.
- 12 vs 25: same family; 12 wins C2 (a stale link beats rehearsing to a
  houseplant) and C4 (no bolted-on prop).
- 12 vs 1: 12 wins C3/C5 — updates-at-8:59 is itself a worn standard.

## 5-pass edit on the winner

1. Structure: apology → claim of punctuality → reveal → duration. Sound.
2. Cuts: "on time" → "punctual" (one word, sets up the contrast harder);
   added "just" as the hinge before the reveal; nothing else removable.
3. Clarity: a smart 12-year-old follows it; no decoding needed.
4. Voice: read aloud — pause at the dash lands the reveal; "nodding at an
   empty room" is the picture that stays.
5. Power: "punctual — just in last week's Zoom link" makes the excuse
   sting (criterion 2) while forgiving itself (criterion 3).

Final line (see main.py):

Sorry, I was punctual — just in last week's Zoom link, nodding at an empty room for 20 minutes.
