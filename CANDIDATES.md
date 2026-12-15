# Candidates v3 — Missed the 9 AM Call? Best One-Line Excuse Wins

Upgrade reason: v2 (toddler locked in the bathroom, negotiated through
the keyhole) fell from 2667/4558 in round 5 to 2692/4656 in round 6,
score 476972. Diagnosis: the premise only fits a parent of a toddler,
talking through a keyhole strains believability, and nothing in it
truly stops an audio join. v3 changes family to a universal adult
mishap that physically separates the sender from phone, keys and
laptop at once: being locked out of your own home.

Method (copywriter skill): 25 candidates written before choosing —
the first 10 are the obvious ones, winners hide in 15-25. Clarity
over cleverness; every line must read as a message someone would
actually send. Then a 5-pass edit (structure, cuts, clarity, voice
read aloud, power) on the winner, never combining passes.

Judge criteria, most important first (from RULES.txt):
1. One-line excuse for missing a 9 AM call, sendable as-is
2. Believable: a real person could have lived it this morning
3. Lands a laugh: fresh, punch inside the line
4. Tight: no padding, backstory, or bolted-on explanation
5. Avoids worn standards: no alarm clock, traffic, or oversleeping

Gate: `/output/entry.txt` UTF-8, 1-120 characters, not only white space.

## 25 new candidates (locked-out / separated-from-the-call family)

1. Sorry — I took the bins out in socks at 8:57, the door clicked shut, and my phone watched from the kitchen table.
2. Sorry — I locked myself out in my socks at 8:57; my phone, keys and dignity are all still on the kitchen table.
3. Sorry — the smart lock updated at 8:58, shut me in the hallway, and now only recognises my neighbour.
4. Sorry — I stepped out for a parcel at 8:57 and the door shut behind me like it had been waiting all year.
5. Sorry — my keys are inside, my phone is inside, and I am outside in slippers explaining myself to a hedge.
6. Sorry — I went to check the post in my dressing gown and the flat decided I lived in the corridor now.
7. Sorry — the door shut at 8:57 with me in pyjamas and my laptop, phone and shoes holding a meeting without me.
8. Sorry — I popped out to wave at the courier and my front door took that as my resignation.
9. Sorry — I am locked out in a bathrobe; the spare key is with a neighbour who is, of course, on holiday.
10. Sorry — I stepped onto the balcony at 8:58 and the door locked, leaving me to present to the pigeons.
11. Sorry — my cat shut the door at 8:57 and is now sitting by my phone, declining to help.
12. Sorry — I carried the recycling out at 8:56 and the wind closed the door with real commitment.
13. Sorry — I am outside in one slipper; the other slipper, my keys and my phone are having the 9 AM call.
14. Sorry — the lift stopped between floors at 8:56 and my only colleague was a man eating a whole cucumber.
15. Sorry — I got stuck in my jumper at 8:57, arms up, and had to be rescued by the postman.
16. Sorry — I superglued my thumb to my phone case at 8:57 and spent nine as its unwilling accessory.
17. Sorry — I sneezed at 8:58, put my back out, and have been addressing the ceiling ever since.
18. Sorry — my chair collapsed at 8:59 and I spent nine negotiating with the floor.
19. Sorry — I stepped out in a towel for a parcel at 8:57, the door clicked shut, and the parcel was for next door.
20. Sorry — I stepped out in my bathrobe for a parcel at 8:57, the door clicked shut, and the parcel was for next door.
21. Sorry — I went out to move the bins and came back to a door that had changed its mind about me.
22. Sorry — my neighbour is cutting me a spare key while I stand here in pyjamas holding an empty mug.
23. Sorry — I locked myself out watering one plant; it is thriving, I am not.
24. Sorry — the door shut at 8:57 and my phone is inside, ringing bravely to an empty kitchen.
25. Sorry — I stepped out for milk at 8:52 in slippers and the door, the shop queue and fate all said no.

## Sliced head-to-head gate (eval-frameworks skill)

Top 5 plus v2 scored per criterion slice (1-5), never aggregate-only;
criteria applied in judge order, first differing slice decides unless
a later slice differs by much more. v2 re-scored honestly: its round
5 to 6 fall says the field is beating it, and the slices show why —
parent-only premise (C1/C2), keyhole talk (C2), join still possible.

| entry | C1 sendable | C2 believable | C3 laugh | C4 tight | C5 avoids worn | Total |
|-------|-------------|---------------|----------|----------|----------------|-------|
| v2 toddler keyhole | 4 | 3 | 4 | 5 | 5 | 21 |
| 20 bathrobe parcel | 5 | 5 | 5 | 5 | 5 | 25 |
| 2 socks, dignity | 5 | 5 | 4 | 5 | 5 | 24 |
| 19 towel parcel | 4 | 4 | 5 | 5 | 5 | 23 |
| 13 one slipper | 5 | 4 | 5 | 4 | 5 | 23 |
| 7 pyjamas meeting | 5 | 5 | 4 | 4 | 5 | 23 |

Head-to-head notes:
- 20 vs v2: 20 wins C1 — any adult can send it, no toddler required.
  20 wins C2 — doors click shut behind people every morning; nobody
  negotiates through a keyhole, and a locked-out sender genuinely
  cannot join, where v2's sender could join on audio. 20 wins C3:
  the double misfortune (bathrobe lockout, then the parcel was not
  even yours) puts a second punch at the end of the line. C4/C5 tie.
- 20 vs 2: tie C1/C2/C4/C5; 20 wins C3 — "dignity on the table" is
  a wry list, the wrong-parcel twist is a story that lands harder.
- 20 vs 19: 20 wins C1/C2 — a bathrobe is sendable to a boss and
  likelier than answering a door in a towel; same laugh, cleaner.
- 20 vs 13: 20 wins C2/C4 — one slipper invites "hop back in";
  a shut door ends the argument, in fewer words.
- 20 vs 7: tie C1/C2/C5; 20 wins C3/C4 — the meeting-without-me
  image is cute but longer, and has no final twist.

Gate verdict: v3 (candidate 20) beats v2 on C1, C2 and C3 with no
slice lost. PASS — push v3.

## 5-pass edit on the winner

1. Structure: apology, errand with time, door, twist last. Sound.
2. Cuts: "my" before bathrobe stays (it is his own front door);
   "at 8:57" stays (specificity is believability); nothing else cuts.
3. Clarity: a smart 12-year-old follows it; no decoding needed.
4. Voice: read aloud — the comma before "and the parcel" is the
   beat where the second misfortune lands.
5. Power: "clicked shut" over "closed" — the small sound is the
   exact moment he knew; "for next door" ends on the sting.

Final line (see main.py):

Sorry — I stepped out in my bathrobe for a parcel at 8:57, the door clicked shut, and the parcel was for next door.
