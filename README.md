# SeeBetterStar

In equatorial (EQ) mode, stars can move back and forth along the telescope's east-west tracking direction. We found a repeating motion that fits the gears on 6 of 6 S50s, 4 of 5 S50 Pros and 9 of 10 telescopes of the S30 family. Only one of those ten was a plain S30.

By calculation, in a 60 s frame this motion alone can stretch a typical star across 6 to 15 pixels on the first three S50s we studied. On the first four S50 Pros it is about one pixel. Both hold for a star on the celestial equator, where the effect is largest.

You can [measure the motion](research/rules/README.md#the-wave-in-your-own-frames) now. Our experimental guiding tool has not been released.

> **The tool is coming.** It will be released as an **experimental** version, and it stays experimental until the claim that stars get rounder reaches 5 sigma.

## Why

The motion is a slow, regular wave. On the S50 and S50 Pro its period lies close to two turns of the motor that follows the sky, the RA motor; on the S30 and S30 Pro, close to one or two. That points to the gears. The longer the exposure, the more the wave stretches the stars.

![Star position over two hours on an S50 Pro and an S50](research/figure-1-wave.png)

*Two hours on an S50 Pro and on an S50. 1 is the size of the wave in that session.*

![One 300 s frame without and with guiding](research/figure-4-guided-300s.jpg)

*The galaxy NGC 2903, one frame without and one with guiding. The frames last 298 s and come from our own S50 Pro with changed software. A normal Seestar cannot take them.*

SeeBetterStar is designed to correct this wave with small moves of the mount. It uses the telescope's own frames: no guide camera, no extra hardware. We have tested guiding ourselves on one S50 Pro. The present design needs measurements from earlier nights, and faster corrections on most S50s we measured.

## Research

How we found the wave, the math, and the results on 21 telescopes: **[read the research](research/RESEARCH.md)**. The sealed rules and the programs we can show lie [beside it](research/rules/README.md).

## Where we are

Sigma says how rarely chance alone, as we model it, would give a result at least this strong. At 5 sigma that is about 1 in 3.5 million. It is not the chance that we are wrong.

| Claim | Measured | New telescopes alone | All together | All, if they share one cause | Goal |
|---|---|---|---|---|---|
| The wave follows the gears, S50 | 6 of 6 telescopes | 4.3 sigma | 6.4 sigma | 1.9 sigma | 5 |
| The wave follows the gears, S50 Pro | 4 of 5 telescopes | 1.7 sigma | 4.0 sigma | 1.6 sigma | 5 |
| The wave follows the gears, S30 and S30 Pro | 9 of 10 telescopes | 3.1 sigma | 5.2 sigma | 1.0 sigma | 5 |
| Correcting drift and wave makes stars rounder | one night on one S50 Pro | none | 2.4 sigma | | 5 |

The new telescopes are the nine that we measured after the rule for judging them was sealed. We knew the first ones when we made the rule, so the sigma of the new ones alone stands first. "All together" takes each telescope as a case of its own. If one cause that has nothing to do with the gears moved all telescopes of a model alike, the model counts only once, and the next column is left.

So far we ourselves have tested the correction on one telescope, our own S50 Pro. Apart from that, Kai reports in public that such a correction runs in Kai's own version of the program ALP on an S50, an S30, an S30 Pro and an S50 Pro. We have not checked this, and it does not count in the table. Others report on their own telescopes: [results from others](research/RESEARCH.md#7-results-from-others).

**Can the wave be predicted?** Mostly, but on the S30 family it depends on the telescope. We tested this on recorded frames; no mount was moved. The size of the wave came from earlier nights only. A night counts when the prediction took away part of the motion in every session of it. The stricter score takes no drift rate from the tested part of the night:

| Model | Nights | By the stricter score |
|---|---|---|
| S50, 4 telescopes | 7 of 8 | 7 of 8 |
| S50 Pro, 4 telescopes | 34 of 34 | 30 of 34 |
| S30, 1 telescope | 3 of 3 | 3 of 3 |
| S30 Pro, 4 telescopes | 18 of 22 | 17 of 22 |

Three more telescopes were tested this way only afterwards: another S50 Pro improved on 2 of 2 nights, an S30 Pro on 4 of 6, an S50 not on its one night. On our only plain S30, one of the three sessions that gained in an earlier test is lost when we cut the data in another way. A newer prediction helped on all 5 nights of one S30 Pro that were long enough for it, and did almost nothing on another.

Kai's post names an S30 and an S30 Pro, but gives no numbers for them.

New measurements update the research. Every update is reviewed before it is published here.

## Licence

The programs, that is the `.py` files, are under the [MIT licence](LICENSE-MIT.txt). Everything else is under [CC BY 4.0](LICENSE-CC-BY-4.0.txt): the texts, the pictures, and the rules and results in `research/rules/`. © 2027 iGio90. Results that others gave us are in the paper only as far as their owners allowed, under CC BY 4.0 as part of it; their raw data are not here.

---

Giovanni "iGio90" Rocca and the Seestar community. Independent work, not affiliated with or endorsed by ZWO.
