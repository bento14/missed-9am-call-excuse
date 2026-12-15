# Candidates v2 — Missed the 9 AM Call? Best One-Line Excuse Wins

Upgrade reason: v1 (wrong Zoom link, nodding at an empty room) fell from
265/3044 in round 1 to 741/3895 in round 2. The premise is a crowded
remote-work trope, so v2 changes family entirely: a physical, domestic
mishap that makes joining impossible, not another link/calendar/mute line.

Method (copywriter skill): 25 new candidates written before choosing —
the first 10 are the obvious ones, winners hide in 15–25. Clarity over
cleverness; every line must read as a message someone would actually
send. Then a 5-pass edit (structure, cuts, clarity, voice read aloud,
power) on the winner, never combining passes.

Judge criteria, most important first (from RULES.txt):
1. One-line excuse for missing a 9 AM call, sendable as-is
2. Believable: a real person could have lived it this morning
3. Lands a laugh: fresh, punch inside the line
4. Tight: no padding, backstory, or bolted-on explanation
5. Avoids worn standards: no alarm clock, traffic, or oversleeping

Gate: `/output/entry.txt` UTF-8, 1–120 characters, not only white space.

## 25 new candidates (different premise from v1)

1. Sorry — the kettle tripped the fuse at 8:58 and I spent nine resetting the flat in the dark.
2. Sorry, I sat on my glasses at 8:56 and read the invite like a ransom note.
3. Sorry — a wasp got in at 8:58, I got out, and it held the kitchen until 9:07.
4. Sorry, the toilet overflowed at 8:58 and I spent nine mopping in socks I no longer trust.
5. Sorry — I took the bins out in socks, the door clicked shut, and my phone watched from the kitchen table.
6. Sorry, one contact lens went down the sink at 8:57 and I searched one-eyed until 9:06.
7. Sorry — the shower head fell off at 8:55 and the bathroom became a car wash.
8. Sorry, my trousers split bending for the charger and I hunted for a pair with a working zip.
9. Sorry — school rang at 8:55, head lice, and I did an emergency pickup itching in sympathy.
10. Sorry, the washing machine flooded and my meeting socks are still floating.
11. Sorry — I put dish soap in the dishwasher at 8:55 and spent nine mopping a foam party across the kitchen.
12. Sorry, the baby was sick on my meeting shirt at 8:57, then on the backup shirt at 9:02.
13. Sorry — my cat brought a live mouse in at 8:57 and I spent nine running its unpaid relocation service.
14. Sorry, the bathroom door handle came off in my hand at 8:57 and I escaped through the window at 9:06.
15. Sorry — my toddler locked herself in the bathroom at 8:55, giggling while I negotiated through the keyhole.
16. Sorry, a pigeon came through the kitchen window and nobody present was qualified for pigeons.
17. Sorry — the neighbour's leak came through the ceiling directly above my laptop at 8:59.
18. Sorry, my dog ate one earbud at 8:56 and the vet helpline ate the rest of nine.
19. Sorry — I ironed a scorch mark into my only clean shirt and set off every alarm except the useful kind.
20. Sorry, the hamster escaped into the sofa at 8:54 and the rescue required full furniture removal.
21. Sorry — shampoo in my hair, the water cut out, and I rinsed from a kettle like a campsite.
22. Sorry, my daughter hid my keys in the fridge and only confessed under breakfast interrogation.
23. Sorry — a spider the size of a coaster held my bathroom hostage and I do not negotiate.
24. Sorry, the fire-alarm test chose 9:00 and the whole building did laps of the stairs.
25. Sorry — my neighbour knocked at 8:57 with my parcel, her parcel, and a ten-minute hallway summit.

## Sliced head-to-head gate (eval-frameworks skill)

Top 5 plus v1 scored per criterion slice (1–5), never aggregate-only;
criteria applied in judge order, first differing slice decides unless a
later slice differs by much more. v1 re-scored honestly against this
field: its laugh slice drops because wrong-link/mute/calendar lines are
the crowded family in a 3,895-entry field, which its round-2 fall shows.

| entry | C1 sendable | C2 believable | C3 laugh | C4 tight | C5 avoids worn | Total |
|-------|-------------|---------------|----------|----------|----------------|-------|
| v1 wrong Zoom link | 5 | 5 | 3 | 5 | 4 | 22 |
| 15 toddler keyhole | 5 | 5 | 5 | 5 | 5 | 25 |
| 13 cat mouse relocation | 5 | 4 | 5 | 5 | 5 | 24 |
| 11 dishwasher foam party | 5 | 5 | 4 | 4 | 5 | 23 |
| 14 bathroom handle escape | 5 | 4 | 5 | 5 | 5 | 24 |
| 12 baby sick, backup shirt | 5 | 5 | 4 | 5 | 5 | 24 |

Head-to-head notes:
- 15 vs v1: tie on C1/C2 — a toddler locking a bathroom door is as
  lived as a stale link, and unlike the link it makes joining genuinely
  impossible, so the excuse holds. 15 wins C3 outright: "giggling while
  I negotiated through the keyhole" is a fresh picture with the punch
  inside the line, where nodding at an empty room is a trope the field
  repeats. 15 also wins C5: no tech-standard family at all.
- 15 vs 13: 15 wins C2 — cat-with-mouse invites "close the door and
  join"; a locked-in toddler cannot be postponed.
- 15 vs 14: 15 wins C2 — handles come off, but window escapes invite
  doubt about floor and window size; keyhole negotiation is exact.
- 15 vs 12: tie C1/C2/C4/C5; 15 wins C3 — the giggling contrast lands
  harder than the backup-shirt escalation, which also only delays a
  join rather than preventing it.
- 15 vs 11: 15 wins C3/C4 — foam party is funny but "mopping" lines
  pad; 15 has no removable word.

Gate verdict: v2 (candidate 15) beats v1 on C3 and C5 with no slice
lost. PASS — push v2.

## 5-pass edit on the winner

1. Structure: apology, mishap with time, contrast, punch last. Sound.
2. Cuts: "herself" stays (it is the joke: she did it to herself);
   "at 8:55" stays (specificity is believability); nothing else cuts.
3. Clarity: a smart 12-year-old follows it; no decoding needed.
4. Voice: read aloud — the comma pause before "giggling" lets the
   contrast land; "negotiated through the keyhole" is the picture.
5. Power: "negotiated" upgrades "talked" — a hostage negotiation with
   a toddler, which is exactly how it feels, and forgives itself.

Final line (see main.py):

Sorry — my toddler locked herself in the bathroom at 8:55, giggling while I negotiated through the keyhole.
