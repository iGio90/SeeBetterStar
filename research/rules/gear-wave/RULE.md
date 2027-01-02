# Rule for newly measured telescopes: does the wave repeat every two motor turns?

Written on 31 December 2026 before any star of the new telescopes was measured. Known by then: the community drive holds at least three more S50 and three more S30 Pro, judged by file names only. `judge.py` beside this file carries the rule out. Where the two differ, this text holds and the difference is told.

## 1. What is measured

1. **The list comes first.** Before the first measurement the operator writes down every telescope found on the drive, per model, each with its code: S50 C4, C5, ...; S30 and S30 Pro T6, T7, ...; S50 Pro P5, P6, ... in the order of the list. Every telescope on the list is measured. None is added, dropped or put off after a result was seen.
2. **All its sessions are measured.** If that is too much to download, the five sessions with the most files, chosen by file count before measuring, and the list says so.
3. **A telescope counts once and is new.** The header's telescope name decides. If it is one of the old telescopes (C1 to C3, P1 to P4, T1 to T5), or two owners' folders hold the same one, it is no new telescope; new sessions of an old telescope are told apart and enter no count. If the header names none, different owners count as different telescopes.
4. **One verdict**, when the whole list is measured. Telescopes found later make a second list with its own verdict; the first one stays in the record.

## 2. Which sessions count

1. EQ mode by the header, never by the file name. Single raw frames of at most 60 s, one target, one exposure length, one filter. A pause over 45 minutes or a move of over 1 degree begins a new session. This is what `seestar_wave.py` does.
2. At least 40 frames whose stars were matched, over at least one hour from the first to the last of them.
3. Not counted: a session with stars matched in fewer than half of its frames; one with fewer than 30 frames, or fewer than 15 more than the fit has free numbers, left after the cuts of section 3.
4. **Mosaics do not count:** "mosaic" in the name of file or target, or star places over 2,700 arcsec apart along either axis (the widest old session has 2,360).
5. A telescope without a counted session is named with the reason and is no part of the count. One with a single short session counts in full, also when it does not show the wave.

## 3. The search

1. The corrected search of the review, `refit.py`: a free offset for each stretch; a new stretch begins at a pause over 4 s longer than the session's middle gap, never at a fast step of the stars; stretches under 3 frames are left out; a slow drift of degree 1 to 5, one more for each 40 minutes.
2. So a short pause (dither, focus, a refused frame) only costs an offset. A pause over 45 minutes begins a new session.
3. Along RA (x), 1,500 periods from 150 to 2,400 s, evenly spaced in ratio.
4. **Several sessions give one period.** Each session keeps its own size, starting point, offsets and drift; their curves are added, and the period with the best sum is the telescope's. Sessions are printed beside it and decide nothing.

## 4. When a telescope shows it

- **S50:** its period lies less than 2 % from 598.4 s, two motor turns.
- **S30 family:** less than 5 % from 1,595.6 s (two turns) or from 797.8 s (one turn). Which of the two is told and decides nothing.
- **S50 Pro,** if one turns up: less than 2 % from 968.1 s.

Every other period, the edge of the search included, is "does not show it".

## 5. The sigma

1. **Chance of one telescope by luck:** all periods from 150 to 2,000 s count as alike: 1.54 % for the S50 and S50 Pro, 7.73 % for the S30 family.
2. **Checked for each telescope, old and new:** 1,000 made-up sets each of wandering of 200, 600 and 3,000 s at its real frame times go through the same search. If more of them fall into the window than in 1, by over two errors, the larger share is that telescope's chance.
3. Chance that at least as many telescopes show it by luck as did, each with its own chance; one-sided, given in sigma.
4. Three numbers are always told together: the old ones alone, **the new ones alone**, and all together.
5. **Verdict "5 sigma":** all together, those that miss included, have a chance under 2.87 in 10 million, and more than half of the new telescopes show it.
6. The windows of 2 and 5 % were chosen after looking at the old telescopes. Only the new ones alone are free of that. So the paper may say "5 sigma" only with the number of the new ones alone beside it. The same count with 2, 3 and 5 % is printed for comparison and decides nothing.

What it takes, by chance 1 of this section:

| New ones that show it | S50, all together | S50, new alone | S30 family, all together | S30 family, new alone |
|---|---|---|---|---|
| 1 of 1 | 5.3 | 2.2 | 5.1 | 1.4 |
| 2 of 2 | 6.0 | 3.5 | 5.5 | 2.5 |
| 2 of 3 | 5.7 | 3.2 | 5.2 | 2.1 |
| 3 of 3 | 6.7 | 4.5 | 6.0 | 3.3 |

The check of point 2 was tried on old telescopes before sealing: T5 gets 11.5 % (1,000 sets). With it the S30 family has 4.98 sigma after 1 of 1, just short of the bar, and 5.09 after 2 of 3.

## 6. What may be said afterwards

"n of m telescopes measured", with all m named by code, the misses with their period. Never "every S50". Sizes are told with their errors and take no part in this verdict.
