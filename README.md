# SeeBetterStar

Guiding for Seestar telescopes with their own camera. No guide camera, no extra hardware.

> **The tool is coming.** It will be released as an **experimental** version, and it stays experimental until its results reach 5 sigma.

## Why

In EQ mode, the gears of a Seestar move the stars back and forth in a slow, regular wave. Longer exposures turn it into stretched stars and refused frames.

![Star position over two hours on an S50 Pro and an S50](research/figure-1-wave.png)

![One 300 s frame without and with guiding](research/figure-4-guided-300s.jpg)

SeeBetterStar learns this wave from the telescope's own frames and corrects it with small moves of the mount.

## Research

How we found the wave, the math, and the results on 12 telescopes: **[read the research](research/RESEARCH.md)**.

## Where we are

Sigma says how rarely chance alone, as we model it, would give a result at least this strong. At 5 sigma that is about 1 in 3.5 million. It is not the chance that we are wrong.

| Claim | Now | Goal |
|---|---|---|
| The wave follows the gears, S50 | 4.2 sigma | 5 |
| The wave follows the gears, S50 Pro | 3.3 sigma | 5 |
| The wave follows the gears, S30 and S30 Pro | 3.9 sigma | 5 |
| Correcting it makes stars rounder | 2.4 sigma, one night on one S50 Pro | 5 |

So far we ourselves have tested the correction on one telescope, our own S50 Pro. Apart from that, Kai reports in public that it runs on an S50, an S30, an S30 Pro and an S50 Pro. We have not checked this, and it does not count in the table. Others report on their own telescopes: [results from others](research/RESEARCH.md#7-results-from-others).

On the S30 family, our prediction of the wave does not work reliably yet: it took away part of the motion in 1 of 5 sessions on one telescope and in 3 of 4 on another. Kai's post names an S30 and an S30 Pro, but gives no numbers for them.

New measurements update the research. Every update is reviewed before it is published here.

---

Giovanni "iGio90" Rocca and the Seestar community. Independent work, not affiliated with or endorsed by ZWO.
