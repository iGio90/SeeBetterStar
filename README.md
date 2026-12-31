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

5 sigma means less than one chance in a million that luck alone gives the result.

| Claim | Now | Goal |
|---|---|---|
| The wave follows the gears, S50 | 4.5 sigma | 5 |
| The wave follows the gears, S50 Pro | 4.2 sigma | 5 |
| The wave follows the gears, S30 and S30 Pro | 4.5 sigma | 5 |
| Correcting it makes stars rounder | 2.4 sigma, one night on one S50 Pro | 5 |

New measurements update the research. Every update is reviewed before it is published here.

---

Giovanni "iGio90" Rocca and the Seestar community. Independent work, not affiliated with or endorsed by ZWO.
