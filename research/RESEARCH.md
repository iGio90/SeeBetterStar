# The gear wave in Seestar telescopes, and how to correct it without a guide camera

Giovanni "iGio90" Rocca and the Seestar community. Version of 2 January 2027.

**Status: experimental.** On most Seestars we measured, a slow wave that fits the gears moves the stars. By calculation it stretches stars on the S50 already in frames of 30 s; on the first four S50 Pros, 60 s frames are mostly fine. On the one night we tested it, correcting drift and wave made stars rounder on our S50 Pro. The data are still growing.

How sure this is, in sigma (section 4.2): on the new telescopes alone, measured by a rule sealed beforehand, "the wave follows the gears" stands at 4.3 for the S50, 3.1 for the S30 family and 1.7 for the S50 Pro. Over all telescopes measured it is 6.4, 5.2 and 4.0 if each telescope counts by itself, and 1.9, 1.0 and 1.6 if all telescopes of a model share one cause. "Correcting drift and wave makes stars rounder" stands at 2.4. That two S50s differ in the size of their wave is supported, not shown: 5.2 sigma, but 4.3 with another way to cut the data (section 4.3). The goal is 5 for each main claim.

This is independent work. It is not affiliated with or endorsed by ZWO.

The Seestar is well made and does what ZWO built it to do for its users. What we aim to correct here is not a Seestar problem: every mount driven by gears has a periodic error of its own. This research is for nerds: it tries to push the telescope beyond what it does today, in the constant search for perfection and for the love of experimenting.

## Who, why and how

**The schoolbus driver.** Giovanni "iGio90" Rocca. The project needed security research, engineering and clear nights: reading a telescope's firmware to learn how its motors and camera really work, building the tools to measure them, and knowing from many nights outside what a good picture needs.

**Why we made it.** We wanted 300 s exposures, and the Seestar S50 Pro stops at 120 s. Its camera driver counts an exposure in sensor lines, at most 65,527 of 1.82 ms, which is 119.3 s. If you ask for more, the driver still stops there. By its code, ZWO's camera library then takes the picture for one that came too early and discards it, with a line in a log. We slowed the sensor's clock 2.5 times, so the same number of lines lasts 298 s. That worked. But the stars do not stand still for that long, and this paper is about why.

**How the work was done.** Giovanni built a harness, a program in which AI models work as a team, each with its own role: Claude Mythos and Claude Opus 5.6 by Anthropic, and GPT and Gemini models by OpenAI and Google. Claude did most of the work: it read the firmware, wrote the code, designed the tests and made the measurements. GPT and Gemini mainly reviewed the plans.

They do not chat freely. The harness gives out the tasks, passes on the results and keeps the evidence. A plan is reviewed by models of at least two makers, mostly three, before work starts. The finished result is reviewed again before it counts, mostly by models of one maker, and nearly always by a Claude. A claim needs a source: a line of code, a log or a measurement. For the guided night, the check on real stars and the new telescopes, the rule for a "yes" was written down before anyone knew the result. Several of our own results did not survive this. For the main claims we now set the bar where physics sets it for a discovery: five sigma. That means chance alone, as we model it, would give a result at least this strong only about once in 3.5 million times. It is not the chance that we are wrong.

Giovanni set the goals, made the decisions and stood beside the telescope.

**Thanks**

- **The owners of the 20 community telescopes** and everyone who keeps the shared drive going.
- **Everyone who let their AI assistant join in**: measuring, checking our numbers and finding our mistakes.
- **David**, for finding the same period independently and for logging the axis.
- **Kai**, for running the correction on four telescopes and reporting it in public.
- **Don**, for three measured nights.

## Abstract

In EQ mode, the stars in Seestar pictures drift in a slow, regular wave along right ascension (RA), the east-west direction of the sky. We measured it in 25,550 single frames from 96 sessions on 20 community telescopes, spanning 348 hours, and on one S50 Pro of our own. On 6 of 6 S50s and 4 of 5 S50 Pros measured, the period of the strongest wave lies within 2 % of two turns of the RA motor. On 9 of 10 telescopes of the S30 family it lies within 5 % of one or two turns. The two that miss are P4, an S50 Pro, with 784 s and T11, an S30 Pro, with 515 s.

| Model | One motor turn | Two motor turns | Measured |
|---|---|---|---|
| S50 | 299 s | **598 s** | 591 to 602 s in all 17 sessions, 6 telescopes |
| S50 Pro | 484 s | **968 s** | 948 to 1,018 s in 26 sessions on one telescope, 956 to 967 s in 8 on a second, 925 to 1,053 s in 15 of 19 on ours, 968 s in one on a fourth; 789 and 869 s on a fifth |
| S30, S30 Pro | 798 s | 1,596 s | within 5 % of two turns in 28 of 42 sessions and of one turn in 6, 10 telescopes |

Nine of the 20 community telescopes are new in this version. How we judge a telescope was fixed and sealed before any of the nine was measured (section 2). All together, "the wave follows the gears" stands at 6.4 sigma for the S50, 5.2 for the S30 family and 4.0 for the S50 Pro; the new ones alone give 4.3, 3.1 and 1.7. If all telescopes of a model share one cause, 1.9, 1.0 and 1.6 are left (section 4.2).

The wave turns the RA axis to each side by 32 to 87 arcseconds (″) on the six S50s, 4 to 16″ on the five S50 Pros and 8 to 64″ on the S30 family. Two owners report larger waves on their own S50 Pros (section 7): 19 to 23″ on the axis (Don) and ±29″ (David; we do not know whether on the sky or on the axis).

We tested prediction on recorded frames; no mount was moved. On the S50 and S50 Pro the wave can be predicted: with the starting point from the first 35 minutes and the size from the telescope's other sessions, it took away part of the later motion in all 11 sessions of the first three S50s and in 45 of 47 sessions of the first S50 Pros. With the size from earlier nights only, it did so on 7 of 8 nights of four S50s (C1, C2, C3 and C12) and on all 34 nights of four S50 Pros (P1, P2, P4 and P5). By a stricter score, which takes no drift rate from the tested part of the night, the S50s stay at 7 of 8 and the S50 Pros have 30 of 34. C13, an S50 that we kept for another test, is not in this count. Run the same way afterwards, it failed on its one night (section 4.7).

On the S30 family it depends on the telescope. With the size from earlier nights only, the prediction took away part of the later motion on 20 of 21 nights on four telescopes (T5, T7, T8 and T9), but on 1 of 4 nights on a fifth (T1). T5 is our only plain S30: it held on 3 of 3 nights, but with another way to cut the data it loses a session in two other tests. T6, kept for another test, is not in this count. Run the same way afterwards, it held on 4 of 6 nights. A newer prediction, which keeps fitting the starting point during the night, took away 10 to 30 % of the motion from frame to frame, without the slow drift, on all 5 nights of T6 that were long enough for it and did almost nothing on T1 (section 4.7).

Small moves of the mount made stars rounder on the one night we tested. On our S50 Pro, blocks with corrections for drift and wave had stars stretched 24 % less than blocks without in the first half (4 of 4 pairs) and 17 % less in the second (3 of 4). Only the first half met our rule for a "yes". The telescope also kept more frames: 52 of 64 instead of 39 of 64. Among the kept frames the gain in star shape was smaller, 6 and 10 %. Both halves corrected the drift too, so the night does not show how much the wave did.

Short frames suffer too. By calculation, the wave alone drags a typical star on the celestial equator, where the drag is largest, in a 60 s frame by 15 to 35″ on the first three S50s, or 6 to 15 pixels, and by 1 to 3″ on the first four S50 Pros, or about one pixel.

## 1. Background

A Seestar in EQ mode follows the sky with one motor on its RA axis. The controller sends motor steps at a constant rate. It has no encoder that measures where the axis really is, and no periodic error correction. If the gears are not perfectly round or centred, the axis runs slightly ahead and behind, and the stars move back and forth.

This is called *periodic error*, and every geared mount has some. Usually a second camera watches a star, and the mount is corrected from it. A Seestar has no guide camera, so we asked:

1. Is there a regular wave, and what sets its period?
2. Is it the same on every telescope of a model?
3. Can it be predicted well enough to cancel it?

## 2. Data

| Source | Telescopes | Sessions | Frames | Hours |
|---|---|---|---|---|
| Community drive, S50 | 6 (C1 to C3, C11 to C13) | 17 | | |
| Community drive, S50 Pro | 4 (P2 to P5) | 37 | | |
| Community drive, S30 and S30 Pro | 10 (T1 to T9, T11) | 42 | | |
| **Community, total** | **20** | **96** | **26,161**, of which 25,550 measured | **348** |
| Of these new | 9 (C11 to C13, P5, T6 to T9, T11) | 44 | 12,229, of which 11,943 measured | 159 |
| Our own S50 Pro, autumn 2026 | 1 (P1) | 19 | 2,199 | 35 |
| Our own S50 Pro, December 2026 | P1 | several nights, unguided and guided | | |

- We used raw single frames in EQ mode, of 10 to 60 s, and of 120 s on the guided night. Stacked pictures hide the wave.
- A session is at least 40 frames over at least one hour on one target. Its hours run from its first to its last frame.
- We give no frames and hours by model, because they could point to single owners.
- We left out one target of our own telescope (P1): a mosaic, of which only 7 to 16 frames a night could be measured.

**How the new telescopes were chosen.** On 31 December 2026 we wrote down 17 more telescopes from the community drive. This list, the search, which sessions count and when a telescope shows the wave were all fixed and sealed before any of the 17 was measured. The rule and its programs lie [beside this paper](rules/README.md). We did not keep the names that the first telescopes carry in their files, so we could tell new from first by their owners only.

"The first telescopes" are C1 to C3, P1 to P4 and T1 to T5. We knew their periods when we made the rule. "The new ones" are the nine of the list that have a session that counts. The other eight have none:

| Left out | Model | Why |
|---|---|---|
| C4, C8, C9 | S50 | only mosaic frames |
| C6 | S50 | mosaic frames, and frames not taken in EQ mode |
| C5, C7 | S50 | mosaic frames, and too few others |
| T10, T12 | S30 | only mosaic frames |

- The list had 18 entries for these 17 telescopes: C6 stood on it twice, also as C10.
- Three more S50s on the drive have only mosaic frames and were not put on the list.
- **P6**, an S50 Pro, turned up after the list was closed. It is not counted, and we have not read its period. A note to the rule says so. It was sealed after some of the new telescopes were measured, but before any period was read.
- One of us saw C11's fitted period before the verdict, while looking at the format of a file. No rule was changed after that.

## 3. Method

### 3.1 Star positions

In every frame we find up to 400 stars in the middle of the picture and measure their centres with a Gaussian-weighted mean. One frame from the middle of the session is the reference. For every other frame we find the shift **m** and the rotation R that best carry the reference stars **r** onto the stars **q** of that frame:

$$\min_{R,\,\mathbf m}\ \sum_i \lVert R\,\mathbf r_i + \mathbf m - \mathbf q_i\rVert^2$$

We accept a frame only with at least 20 matched stars and a remaining error under 0.7 pixels. The shift, times the pixel scale, gives the star's place x(t) and y(t) along the two sides of the picture, in arcseconds. We take x as RA and y as declination, the north-south direction, and do not turn the picture. On our own telescope (P1) we measured that this is right: x lay along RA within 3° in autumn and within 1° in December. On the community telescopes we took it as given. It fits that on C1 to C3 and P2 hardly any of the wave shows along y (section 4.1).

### 3.2 Finding the period

The place along RA is modelled as

$$x(t) = \sum_k a_k\,D_k(t) \;+\; \sum_{j=1}^{b} c_j\,t^{\,j} \;+\; A\sin\frac{2\pi t}{P} + B\cos\frac{2\pi t}{P} \;+\; \varepsilon$$

- $D_k$ gives each piece between two dithers its own offset. A dither is a small move the telescope makes on purpose between frames. In the community frames it shows as a pause more than 4 s longer than usual. Our own frames follow each other less evenly: there it is a move more than 9″ off the usual rate along either side of the picture, or a gap of more than 1.9 times the usual one. Pieces of fewer than three frames are left out.
- The polynomial, of degree 1 to 5 depending on the session's length, removes slow drift, such as that of an axis that does not point exactly at the pole.
- $A$ and $B$ give the wave's size, $S=\sqrt{A^2+B^2}$, and its phase, the point of the wave where it starts.

We try many periods P and take the one that explains the most of what offsets and drift leave over. We call it the strongest wave. Outliers get less weight. There are four searches:

| Search | Periods tried | What it gives |
|---|---|---|
| Each session by itself | 700 from 150 to 2,000 s, 0.4 % apart, then refined between them | "Strongest period in each session" in section 4.2, and figure 2. On P1 it is the best of the 700, not refined |
| All sessions of a telescope together | 1,500 from 150 to 2,400 s | whether the telescope shows the wave, and so every sigma of section 4.2; "One period for all sessions" on P4 and the S30 family |
| All sessions together, near the gears | 641 within 8 % of two motor turns | "One period for all sessions" on the S50s and the other S50 Pros |
| Each session, near the gears | 41 within 2 % of two motor turns | the sizes |

**The first two searches do not know the expected value.** On the S50s and the S50 Pros but P4, the second and the third agree within 1 s, and both give the same hits.

"Size" in this paper means the largest shift to one side of one wave. From one extreme to the other that wave moves a star by twice as much. The short wave on top can add to this, but never takes from it. The sizes come from the fourth search, with the period free within 2 % of two motor turns and a second wave of half that period.

### 3.3 From the sky to the axis

A turn of the RA axis moves a star less the closer it is to the pole:

$$S_{\text{sky}} = S_{\text{axis}}\cos\delta$$

where δ is the declination. We list sizes on the axis.

### 3.4 What the gears predict

The motor makes 200 full steps per turn, a constant in the controller. The gears reduce it by a factor N, so one motor turn moves the axis by 360°/N. At the speed of the sky (86,164.1 s per turn) that takes

$$P_1 = \frac{86164.1}{N}\ \text{s}, \qquad P_2 = 2P_1$$

| Model | Gears N | Axis per motor turn | P₁ | P₂ |
|---|---|---|---|---|
| S50 | 2 × 144 = 288 | 1.2500° | 299.18 s | 598.36 s |
| S50 Pro | 2 × 89 = 178 | 2.0225° | 484.07 s | 968.14 s |
| S30 | 2 × 54 = 108 | 3.3333° | 797.82 s | 1,595.63 s |

The numbers are those the telescope's controller calculates with. They name no gears for the S30 Pro. We use those of the S30 for it.

Each model has one 2:1 stage. With that stage at the motor, the shaft behind it turns once in two motor turns.

### 3.5 The wave as a function of the motor angle

For the correction, time is replaced by the angle θ of the RA axis, counted in motor steps:

$$w(\theta) = a\sin\frac{2\pi(\theta+\theta_0)}{\Theta_1} + b\cos\frac{2\pi(\theta+\theta_0)}{\Theta_1} + c\sin\frac{2\pi(\theta+\theta_0)}{\Theta_2} + d\cos\frac{2\pi(\theta+\theta_0)}{\Theta_2}$$

with Θ₁ = 360°/N and Θ₂ = 2Θ₁. The four sizes belong to one telescope and give its wave its shape. The shift θ₀ says where on the wave the axis stands. If all five are fitted at once, many sets of them give the same wave. So our recipe for an owner is: take the shape from other nights, keep it fixed, and learn only the shift each evening. In steps:

1. Fit each earlier session with the long and the short wave together (section 3.2).
2. Take the middle value of the long wave's size over these sessions.
3. Take the mean of the short wave, measured against the long one, so that their place to each other is kept.
4. Leave these numbers as they are. In the evening try all shifts, and take the one that fits the first 35 minutes best.

What we did ourselves was in part different. The first test in section 4.7 took the shape from the telescope's other sessions, later ones and those of the same night too. The tests after it took it from earlier nights only. In the second half of the guided night (section 4.6) the shape came from the same evening, from frames taken before the guiding began.

### 3.6 Why it matters for a picture

While the shutter is open, the star follows the wave. The largest smear by the long wave in an exposure of T seconds is about

$$\Delta x_{\max} \approx S\,\frac{2\pi T}{P}$$

For S = 11″ and P = 968 s that is 4.3″ in 60 s and 8.6″ in 120 s, or about 2 and 4 pixels of an S50 Pro.

A frame only shows the mean position of the star, so a measured wave looks a little too small. This share of it is left:

$$\frac{\sin(\pi T/P)}{\pi T/P}$$

At P = 484 s it is 97.5 % in 60 s and 90.2 % in 120 s frames. Our sizes are corrected for this.

## 4. Results

### 4.1 The wave can be seen by eye

![Star position over two hours on an S50 Pro and an S50](figure-1-wave.png)

*Figure 1. Black: measured star position along RA, in units of that session's long wave: 1 is its size. Blue: the fit with one and two motor turns. Offsets after dithers and slow drift are fitted together with the wave and taken out. Gaps: no usable data.*

We compared the two axes on the first telescopes only. Along declination the wave of two motor turns is only 1 % of its size along RA on the three S50s and 6 % on the S50 Pro P2 (middle values). This is what an error of the RA motor and its gears should look like. On the S50 Pros with small waves it is more: 25 % on P1, 23 % on P4 and 53 % on P3.

### 4.2 The period follows the gears

![Periods found in all sessions](figure-2-periods.png)

*Figure 2. The strongest wave of each session, from the first search of section 3.2: 96 community sessions and 19 of our own (P1). New are C11 to C13, P5, T6 to T9 and T11.*

**S50**

| Unit | Sessions | Strongest period in each session | One period for all sessions | Size at two motor turns, on the axis |
|---|---|---|---|---|
| C1 | 4 | 593 to 602 s | 597.9 ± 2.3 s | 32 to 39″ |
| C2 | 5 | 595 to 597 s | 595.4 ± 0.2 s | 78 to 87″ |
| C3 | 2 | 598 and 599 s | 598.7 s | 82 and 84″ |
| C11, new | 1 | 592 s | 592.4 s | 55 ± 7″ |
| C12, new | 3 | 598 to 601 s | 599.3 ± 0.7 s | 50 to 53″, mean 51.2 ± 1.0″ |
| C13, new | 2 | 591 and 601 s | 600.6 s | 51 and 51″, each ± 1″ |

All six telescopes measured lie within 2 % of two motor turns. C2 runs 0.5 % short of them, and C11, with its one session, 1.0 %. How easily could that be luck? We give the answer in sigma. It says how rarely chance alone, as we model it, would give a result at least this strong: 3 sigma is about 1 in 740, 5 sigma about 1 in 3.5 million. It is not the chance that we are wrong.

At first we took all periods between 150 and 2,000 s as equally likely by ratio, not by seconds: one between 300 and 600 s is then as likely as one between 600 and 1,200 s, because both ranges span a factor of two. So a period falls this near by chance in 1.5 % of cases, and the first three telescopes, three out of three, gave 4.5 sigma. An outside reader pointed out that this is only an assumption: real data have noise that hangs together from frame to frame, dithers, drift and gaps, and these can make some periods more likely than others. So we now also count with made-up sessions. Each keeps the real frame times and the real cuts at dithers and pauses, and goes through the second search of section 3.2, which takes out drift. There are three kinds:

- **The session's own noise.** We fit it to the real session twice: with the wave taken out, and with the wave left in as if it were noise.
- **Plain slow wandering,** in three fixed speeds.
- **An unrelated wave.** To the session's own noise we add a wave as large as the real one, at a random period that has nothing to do with the gears.

For each telescope we made 10,000 sets of each kind and counted how often the strongest period fell within the same 2 %. The largest share counts, and never less than the old 1.5 %. It is 3.1 % for C1, 2.4 % for C2 and C11, 2.0 % for C12 and 1.5 % for C3 and C13. For six out of six that is **6.4 sigma, or 1.9 if all S50s share one cause; the three new ones alone give 4.3**. The first three alone give 4.2, and that is a check made after the fact: we already knew their periods when we made it.

We also chose the 2 % after looking at the first telescopes. Only the new ones are free of that, so their sigma always stands beside the one for all. The sealed rule counts the chance with two programs, and we give the lower sigma of the two. One of them drew 1,000 sets for each kind of noise, the other 10,000; every sigma above is from the one with 10,000. The counting error this leaves moves a sigma by about 0.03 or less (one standard error), and by up to 0.1 if all shares were two errors higher. That covers the draw only, not whether the kinds of noise are the right ones, nor the frames lost because of the motion itself.

**S50 Pro**

| Unit | Sessions | Strongest period in each session | One period for all sessions | Size at two motor turns, on the axis |
|---|---|---|---|---|
| P2, first target | 15 | 948 to 1,018 s | 966.9 ± 0.3 s, both targets | 10 to 16″ |
| P2, second target | 11 | 965 to 969 s | | 12.8 to 13.7″ |
| P3 | 1 | 968 s | 967.9 s | 5″ |
| P4 | 2 | 789 and 869 s | 784 s | 6 ± 6 and 8 ± 6″ |
| P5, new | 8 | 956 to 967 s | 963.5 ± 1.3 s | 7 to 13″, mean 10.0 ± 0.7″ |
| P1, ours | 19 in autumn | 925 to 1,053 s in 15; 478 and 482 s, one motor turn, in 2; 393 and 769 s in 2 | 964.7 ± 4.9 s | 4 to 15″, mean 10.3 ± 0.7″; at one motor turn mean 4.3″ |

Four of five telescopes measured lie within 2 % of two motor turns. P4 misses, with 784 s. Counted in the same way, the largest shares are 4.3 to 6.0 %, and the result is **4.0 sigma, or 1.6 if all S50 Pros share one cause; the one new telescope alone gives 1.7**. This does not reach 5.

Most of P1's sessions lasted only 66 to 125 minutes, four to eight waves, and on the sky its wave is only 3 to 8″. P4's two sessions were about as short.

**S30 and S30 Pro**

| Unit | Model | Sessions | Strongest period in each session | One period for all sessions | Size on the axis at two motor turns / at one |
|---|---|---|---|---|---|
| T1 | S30 Pro | 5 | 1,521, 780, 777, 553 and 364 s | 777 s | 8 to 18″, each ± 3 to 14″ / 2 to 19″ |
| T2 | S30 Pro | 1 | 1,563 s | 1,563 s | 32 ± 7″ / 7″ |
| T3 | S30 Pro | 1 | 1,619 s | 1,618 s | 60 ± 3″ / 5″ |
| T4 | S30 Pro | 1 | 809 s | 809 s | 34 ± 6″ / 14″ |
| T5 | S30 | 4 | 1,532, 829, 805 and 497 s | 816 s | 14 to 28″, each ± 7 to 11″ / 10 to 20″ |
| T6, new | S30 Pro | 7 | 1,811, 1,594, 1,587, 1,574, 760, 507 and 307 s | 1,589 s | 14 to 35″, each ± 3 to 14″, mean 24.0 ± 3.1″ / 7 to 13″ |
| T7, new | S30 Pro | 7 | 1,535 to 1,618 s | 1,604 s | 45 to 64″, each ± 3 to 12″, mean 54.2 ± 2.4″ / 2 to 11″ |
| T8, new | S30 Pro | 9 | 1,576 to 1,613 s | 1,601 s | 40 to 46″, each ± 2 to 7″, mean 43.4 ± 0.6″ / 3 to 7″ |
| T9, new | S30 Pro | 6 | 1,596 to 1,662 s in 5; 588 s in one | 1,628 s | 16 to 59″, each ± 4 to 11″, mean 38.6 ± 5.7″ / 2 to 5″ |
| T11, new | S30 Pro | 1 | 515 s | 515 s | 16 ± 6″ / 3″ |

The errors at one motor turn are 1 to 7″. Within 5 %, 28 of 42 sessions show two motor turns best and six show one turn. Taken together, the sessions of nine of the ten telescopes measured give one or two motor turns: two on T2, T3, T6, T7, T8 and T9, one on T1, T4 and T5. T11 misses, with 515 s. T5 is the only plain S30 among the ten; the others are S30 Pros.

Single sessions can scatter widely. T6's seven run from 307 to 1,811 s, and only three of them lie near two turns; together they give 1,589 s.

Counted in the same way, within 5 % and with two places to hit, the largest shares are 7.7 % for T11 and 12.4 to 15.0 % for the others. The result is **5.2 sigma, or 1.0 if the whole family shares one cause; the five new ones alone, four of which show the wave, give 3.1**. T11's owner had filtered its frames. Our rule asks for the result a second time without such telescopes: without T11, 9 of 9 show the wave and give 5.6 sigma, the new ones alone 4 of 4 and 3.4. By the same rule this decides nothing.

**All sigmas side by side**

| Model | Show the wave | All together | If they share one cause | New ones alone | First ones alone |
|---|---|---|---|---|---|
| S50 | 6 of 6 measured, new 3 of 3 | **6.4** | 1.9 | 4.3 | 4.2 |
| S50 Pro | 4 of 5 measured, new 1 of 1 | **4.0** | 1.6 | 1.7 | 3.3 |
| S30 family | 9 of 10 measured, new 4 of 5 | **5.2** | 1.0 | 3.1 | 3.9 |

All together, the S50 and the S30 family pass our goal of 5 sigma, if each telescope counts by itself. The new ones alone do not pass it on any model.

With the first, simpler assumption (all periods equally likely by ratio, no made-up sessions), the columns "all together", "new" and "first" would be 6.7, 4.5 and 4.5 for the S50, 5.0, 2.2 and 4.2 for the S50 Pro, and 6.0, 3.6 and 4.5 for the S30 family.

**If the telescopes are not independent**

These sigmas take the telescopes as independent of each other. Suppose one cause that has nothing to do with the gears moved all telescopes of a model alike. Then each model counts only once, and 1.9 sigma is left for the S50, 1.6 for the S50 Pro and 1.0 for the S30 family. The three models together, each counted once, give 3.5 sigma; this still takes the models as independent. One thing speaks against such a cause: the period follows the gear numbers from model to model, 598 s with N = 288, 968 s with 178, and 798 or 1,596 s with 108.

**How strong the waves are**

The sigmas above ask only where the strongest period lies, not how strong the wave is. So we also counted how often noise alone, at any period, gave a wave at least as strong as the measured one. We tried rough and smooth noise and give the larger share. Out of 10,000 made-up sets of each kind for each telescope:

| Telescope | Noise fitted with the wave taken out | Noise fitted with the wave left in |
|---|---|---|
| C1 to C3, C11 to C13, P1, P2, P5, T3, T6 to T9 | none of 10,000 | none of 10,000 |
| T2 | 0.01 % | 0.03 % |
| T5 | 0.02 % | 0.05 % |
| T1 | 0.42 % | 0.44 % |
| P3 | 1.9 % | 2.6 % |
| P4 | 5.1 % | 5.8 % |
| T11 | 31 % | 40 % |
| T4 | 40 % | 47 % |

The waves of T4 and T11 are no stronger than their noise could make by itself, and the waves of P3 and P4 are weak. T4 and P3 still count as hits above, because there only the period decides. T11 and P4 still count as misses. If a wave counted only when noise is as strong in less than 5 % of the sets, T4 would fall: 8 of 10 telescopes of the S30 family, and at least 4.6 sigma instead of 5.2. The S50, the S50 Pro and the new telescopes would stay as they are. This is an explanation, not our rule.

"None of 10,000" does not mean never: it allows up to 0.03 % (at 95 %).

### 4.3 The size differs from telescope to telescope

Two S50s seem to differ in size: C1 has 35.2 ± 1.5″ and C2 82.0 ± 1.8″, 2.3 times as much. That they differ at all stands at 5.2 sigma, and at 4.3 with another way to cut the data (end of this section), so we call this supported, not shown. That C2 has more than twice the size of C1 stands at only 2.3 sigma. The errors come from the scatter between sessions. These numbers are from a t test, which sets the difference of two means against that scatter, so they do not rest on how likely each period is. It takes the sessions as independent, but C1's four come from two nights. The three new S50s lie between the two, at 51 to 55″.

On the axis, the six S50s have 32 to 87″ and the ten telescopes of the S30 family 8 to 64″. The five S50 Pros we measured have 4 to 16″. P2's 10 to 16″ are two to three times the 5″ of P3's one session. Reports from others go higher: 19 to 23″ on Don's S50 Pro, on the axis, and ±29″ on David's, on the sky or on the axis (section 7). So S50 Pros seem to differ in size by several times. Two to three times is our own measurement, anything above it rests on the reports.

We measured every size in a second way, from the moves between neighbouring frames alone, without offsets. For C1, C2, C3, C12, C13, P1, P2, P5 and T8 the two ways agree within 2 % on average, for the others within 12 %.

**With another way to cut at dithers.** Where a session is cut into pieces (section 3.2) is our choice. So we later did the count again with another cut. There, only a jump of the star begins a new piece, not a pause. Each step is held against the path of up to 6 frames before and after it, with room for a gear wave. It counts as a jump from 4 times its error, and also where even a jump of 87″ could not be told from the error. This is a check made afterwards: the sizes, the periods and the results of the sealed rule stay as they are above. The sigmas for "the wave follows the gears", as above and with the other cut:

| Model | All together | Other cut | If they share one cause | Other cut | New ones alone | Other cut | First ones alone | Other cut |
|---|---|---|---|---|---|---|---|---|
| S50 | 6.4 | 6.1 | 1.9 | 1.6 | 4.3 | 4.2 | 4.2 | 3.9 |
| S50 Pro | 4.0 | 4.1 | 1.6 | 1.6 | 1.7 | 1.7 | 3.3 | 3.4 |
| S30 family | 5.2 | 5.8 | 1.0 | 0.8 | 3.1 | 3.9 | 3.9 | 3.9 |

With each model counted only once, the three together give 3.2 sigma instead of 3.5. The new numbers rest on 1,000 made-up sets for each kind of noise, not 10,000. T1, P1, C13 and T6 are in them with their old chance and result, so this is no new count of all 21 telescopes.

No model crosses 5 sigma by this, up or down. The S30 family rises only because T11 would then count as a hit. With T11 as a miss it has 5.1, and 2.9 for the new ones alone. Both are less than the 5.2 and 3.1 above, so this is no gain.

C1 and C2 come out larger with the other cut, at 42.5 and 91.1″, and which size is right is open. In a 60 s frame the wave then drags a typical star about a fifth more on C1, a tenth more on C2 and about the same on C3. Of the 17 S50 sessions, 16 instead of 17 lie near two motor turns. T5 loses a session in two tests of section 4.7. **Neither the sealed test in time order nor the newer prediction was run with this cut.**

### 4.4 The starting point can change between nights

P2 has frames from many nights. Sessions 6 to 15 are from later nights than sessions 1 to 5. This table shows where its wave started, measured against the hour angle: how far the telescope has turned about its RA axis since the target crossed the meridian, the north-south line overhead. 360° is one full wave of 968 s:

| Sessions, in their order | Target | Starting point |
|---|---|---|
| 1 to 5 | first | 262 to 297° |
| 6 to 15 | first | 222 to 242° |
| 16 to 26 | second | 67 to 82° |

![Starting point of the wave by session, S50 Pro unit P2](figure-3-starting-point.png)

*Figure 3. The starting point of P2's wave in each session. The sessions stand in their order only, because dates would tell when the owner was observing. The zero is arbitrary.*

So it stayed within 15°, about 40 s, over all 11 sessions of the second target. From the first target to the second it moved by about 160°, almost half a wave. On the first target alone it had moved by about 40° from sessions 1 to 5 to sessions 6 to 15. On the first three S50s it changed between nights by up to 155°. We used the hour angle for this, because the motor's own count is not stored in the frames.

**For guiding this means: learn the starting point again each evening, after each move to another target, and after a park or restart.** On our own telescope it differed between targets on the same evening. Parks and restarts we have tested on one evening only, by the motor's count. With the first park and restart, the zero of the count moved by 36 arcminutes against the sky. That is as much as 53 degrees of the 968 s wave, and we do not know the cause. Over the next four parks, one of them with a restart, it stayed within 1.2 arcminutes. We have not tested a new alignment or a meridian flip, in which the telescope turns over as the target crosses the meridian, so learn again after those too.

### 4.5 What it means for 10 to 60 s frames (calculated)

Most people use short frames, so we calculated from the measured waves how far the wave alone drags a star while the shutter is open. All calculated drags in this section are for a star on the celestial equator, where the drag is largest; elsewhere it shrinks with cos δ (section 3.3). We did this for the first telescopes only; the new ones are not in it. "Typical" is the middle value. "Worst" is what one frame in ten reaches or passes.

| Telescope | 10 s | 20 s | 30 s | 60 s |
|---|---|---|---|---|
| **S50**, C1: typical / worst | 2 / 4″ | 5 / 8″ | 7 / 12″ | 15 / 23″ |
| **S50**, C2 | 6 / 9″ | 12 / 19″ | 18 / 28″ | 35 / 55″ |
| **S50**, C3 | 6 / 9″ | 12 / 18″ | 18 / 27″ | 35 / 54″ |
| **S50 Pro**, P1, ours | under 1 / 1″ | 1 / 2″ | 1 / 3″ | 2 / 7″ |
| **S50 Pro**, P2 | 1 / 1″ | 1 / 2″ | 2 / 3″ | 3 / 6″ |
| **S50 Pro**, P3 | under 1 / 1″ | under 1 / 1″ | 1 / 2″ | 1 / 3″ |
| **S50 Pro**, P4 | under 1 / 1″ | 1 / 2″ | 1 / 3″ | 3 / 6″ |

One pixel is 2.4″ on an S50 and about 2.3″ on an S50 Pro. The frames of these three S50s were of 10 to 30 s.

To see what this does to a picture, take a round star 5″ wide. In a 60 s frame the wave alone makes it this much longer than wide, measured at half its peak brightness:

| | Typical | Worst tenth |
|---|---|---|
| S50 | 2.8 to 6.8 times | 4.7 to 11.0 times |
| S50 Pro | 1.0 to 1.1 times | 1.1 to 1.5 times |

- **On the S50 the wave drags stars the most, and already in short frames.** At 30 s, a typical star is dragged by 3 to 7 pixels on the three telescopes in the table. At 60 s it is 6 to 15 pixels.
- **On the four S50 Pros in the table, 60 s frames are mostly fine.** The wave costs a typical star about one pixel, and one to three in the worst tenth. At 120 s it is about twice as much. Two other owners report larger waves (section 7); there it costs more. Drift comes on top.
- **S30 family, T1 to T5:** at 60 s a typical star is dragged by 2 to 10″, depending on the telescope.

We checked this on real stars: 146 unguided 60 s frames from one night with our S50 Pro. The stars were longer along RA when wave and drift moved them faster, and not across it. Their squared width along RA, less that across it, grew by 0.77 of the amount calculated from that night's own star places, not from the table above (95 % range 0.42 to 1.15). For the length of the drag that means 0.88 (0.65 to 1.07). Of 5,000 wrong starting points of the wave 0.26 % did as well: 2.8 sigma. The rule was written down and locked before the stars were measured. On a second night, with 37 frames and a smaller drag, no link showed: 0.23 (−0.90 to 1.63), again in squared width.

### 4.6 The guided night

On 27/28 December 2026 we took frames set to 120 s, which last 119.3 s, with our S50 Pro. Each half of the night had eight blocks of eight frames, corrected (C) or not (A), in the order A C C A C A A C. Neighbouring blocks make four pairs in each half.

- **First half:** corrected by the drift and a wave of 484 s, both fitted to the last 16 frames before each block. Declination was corrected too.
- **Second half, on another field:** corrected by the known wave of 968 and 484 s, the last picture and the drift. Declination was not corrected.

First the wave itself: its shape, measured earlier in the evening, took away 29 to 57 % of the motion from frame to frame in all eight uncorrected blocks. As a check we moved the wave to other starting points. Only 0 to 2 % of them did better.

Stretch says how much longer than wide a star is. The rule for a "yes" was the corrected block better in all four pairs, and a mean gain of at least the size in the second column:

| Less than without correction | Needed | First half | Second half |
|---|---|---|---|
| Star stretch | 10 % | **24 %, 4 of 4 pairs: yes** | 17 %, 3 of 4 |
| Slow drift along RA | 25 % | 39 %, 3 of 4 | 79 %, 4 of 4, but the connection broke in the last corrected block |
| Motion along RA from frame to frame | 20 % | 19 %, 3 of 4 | 13 %, 2 of 4 |
| Slow drift along declination | 50 % | 46 %, 4 of 4 | not corrected |
| Frames refused by the telescope | | 3 of 32 instead of 10 | 9 of 32 instead of 15 |

The stretch was measured after the night with a stricter method than the one used that night. Over all eight pairs it was 21 ± 5 % less, with 7 of 8 pairs better. If the correction did nothing, each pair's gain could as well have the opposite sign. Of the 256 ways to set the eight signs, 2 give a mean gain this large: a chance of 0.8 %, one-sided, or 2.4 sigma. By the count of better pairs alone, 7 of 8, it is 1.8. This puts the two corrections together; the first half alone gives 1.5 sigma, the second 1.2. It also takes for granted that the pairs are independent and that no slow change of the night favoured the corrected blocks: their order was fixed, not drawn by lot.

**The night does not show how much of the gain came from the wave.** Both halves corrected the drift too, and the drift was as large as the wave.

Among the frames the telescope kept, the gain in star shape was smaller, 6 and 10 %. A good part of the benefit is that fewer frames were lost that night. We did not test why the telescope refused them.

### 4.7 The wave can be predicted

We tested this in several ways, always by replaying recorded frames. The first test holds only the first telescopes. We took the starting point from the first 35 minutes of each session and the size from the other sessions of the same telescope, later ones and those of the same night too. So this looks back; it is not yet a forecast. We thought of this test after we had seen the data, and no mount was moved in it. Then we compared the rest of the session with this wave. The table shows how much of the motion from frame to frame, without the slow drift, it took away:

| Unit | Sessions with less motion | Middle gain |
|---|---|---|
| S50: C1, C2, C3 | 4 of 4, 5 of 5, 2 of 2 | 50 %, 25 %, 56 % |
| S50 Pro: P1, P2, P4 | 17 of 19, 26 of 26, 2 of 2 | 18 %, 50 %, 22 % |
| S30 family: T1, T5 | 1 of 5, 3 of 4 | −4 %, 16 % |

P2's 26 sessions are 18 nights, and 18 of 18 is 4.5 sigma against a chance of one half; the S50s' 11 sessions are 9 nights, 2.9 sigma. P1's 19 sessions are 10 nights; in 8 of them every session had less motion, 1.6 sigma. P4 has only two sessions, P3, T2, T3 and T4 one each.

**The same in time order.** Here the size comes only from nights before the tested one, so the first night of a telescope is no test. The rule was sealed before the run. For the first telescopes this is a check made after the fact. For C12, P5, T7, T8 and T9, the new ones in the table, this prediction was new, but we knew their periods and sizes, and we had already tried the newer prediction below on them. A night holds when every session in it has less motion.

The main score takes one number from the tested part of the night: its middle rate of drift, which is taken out with and without the prediction alike. The stricter score takes that rate from the first 35 minutes and nothing from the tested part. On P1 both scores still look at the tested moves to find the dithers (section 3.2). Gain and sigma are by the main score; the gain is the middle one of all tested sessions, not of the nights:

| Unit | Nights that hold | By the stricter score | Middle gain | Sigma |
|---|---|---|---|---|
| S50: C1, C2, C3 | 1 of 1, 4 of 4, 1 of 1 | 1 of 1, 4 of 4, 1 of 1 | 54 %, 22 %, 56 % | 3.4 together |
| S50, new: C12 | 1 of 2 | 1 of 2 | 11 % | 0.0 |
| S50 Pro: P1, ours | 9 of 9 | 8 of 9 | 22 % | 4.9 |
| S50 Pro: P2 | 17 of 17 | 16 of 17 | 48 % | 5.9 |
| S50 Pro: P4 | 1 of 1 | 1 of 1 | 21 % | 0.4 |
| S50 Pro, new: P5 | 7 of 7 | 5 of 7 | 34 % | 4.0 |
| S30: T5 | 3 of 3 | 3 of 3 | 26 % | 2.3 |
| S30 Pro: T1 | 1 of 4 | 0 of 4 | −4 % | below 0 |
| S30 Pro, new: T7, T8, T9 | 5 of 5, 8 of 8, 4 of 5 | 5 of 5, 8 of 8, 4 of 5 | 30 %, 29 %, 14 % | 5.8 together |

By the main score C12 misses one of its two nights, T9 one of five and T1 three of four. P1, P2 and P4 together hold on 27 of 27 nights. T1 and T5 together hold on 4 of 7, 1.4 sigma. C13 and T6 are not in the table, because we kept them for the newer prediction below. After that test we ran this one on them too: C13's one night had 35.7 % more motion, and T6 held on 4 of 6 nights. With them it would be 7 of 9 nights on the S50 and, without T1, 24 of 27 on the S30 family.

With another starting point a night can hold by luck: in about 3 of 10 cases in the middle, and in 8 to 43 % depending on the night. The sigma puts the chances of the nights together as if the nights were independent, but nights of one telescope share what was learned before them. It says how rarely a wrong starting point would do as well, and nothing about the gears. The sigmas under the first table took one half for every night, which gives lower ones.

**T5, our only plain S30.** In the first test 3 of its 4 sessions had less motion, 16 % in the middle; with the other cut of section 4.3 it is 2 of 4 and 1 %. In time order all 3 of its nights hold, by both scores. Another replay on sessions we already knew, which also learns from earlier ones only, was run with both cuts: there one of T5's three sessions goes from 23 % less motion to 26 % more. So for the plain S30 this is a first sign, no more.

**A newer prediction.** It takes the size from earlier nights too, but keeps fitting the starting point during the night. We tested it on four telescopes it had not been tried on: T6 and T1, both S30 Pros, P1 and C13. The rule was sealed first; the periods and sizes were known. It learns for 53 minutes on the two S30 Pros and for 35 on P1 and C13 before it predicts.

On the S30 family it depends on the telescope. On T6 it took away 10 to 30 % of the motion from frame to frame, without the slow drift, on all 5 nights: 10, 24, 22, 30 and 29 %. On T1, whose wave is weaker, it did almost nothing: −1.5, 11 and 3 % on 3 nights, 3 % in the middle. Here the gain of a night is the mean of its sessions; above, each session had to gain. P1 had less motion on 8 of 8 nights, 22 % in the middle, and C13 on its one night, 68 %. On P1, T1 and T6 that is one night fewer than above, because one was too short for this test; on T6 it was one of the two that the way in time order missed.

By the sealed rule the verdict is "works on the S30 family". It rests on two S30 Pros, and T6 carries it. T1 passed only just: one more night without help, or one more wrong starting point that does as well, and the verdict would have been "undecided". This too is a replay: no mount was moved, and no plain S30 was among the four. What the two sealed rules above say, and why the rules themselves stay with us, stands [beside this paper](rules/README.md).

**From one night to the next.** Don's three nights (section 7) allow two more tests, each on two nights. We knew the period and the size before the rule was sealed.

| What comes from the nights before | Nights that hold | Less motion | Luck |
|---|---|---|---|
| The size; the starting point comes from the evening's first 35 minutes | 2 of 2 | 36.5 % and 36.6 % | 1.3 sigma: not ruled out |
| The size and the starting point | 1 of 2 | 18.3 % on one, 2.6 % more motion on the other | no better than luck |

Between the nights the starting point had moved by 33 and by 59 degrees of the wave, and we do not know why. This is a replay of stored star places: no mount was moved. It enters no count and no sigma of the gear wave.

### 4.8 Single frames of 300 s

On 30 December 2026 we took single frames of 298 s with our S50 Pro. A normal Seestar cannot do this: we changed the software on our own telescope and slowed the clock of its sensor 2.5 times. The command for the sensor's clock is public in our project SeeLongerStar. It is not needed for the correction and could go wrong on other telescopes. The 298 s frames are labelled 300 s in the figures. RA was corrected by the known wave and the drift with a small move every 30 s, declination by the drift.

![The galaxy NGC 2903 in one 300 s frame without and with guiding](figure-4-guided-300s.jpg)

*Figure 4. NGC 2903 in Leo, single frames of 298 s from our own telescope with changed software. The frame without guiding was started five and a half minutes after the guided one.*

| NGC 2903, one frame each | Star length / width |
|---|---|
| Without guiding, before | 1.85 |
| **Guided** | **1.10** |
| Without guiding, after | 1.61 |

These three frames are all we have of this field at this length. One guided frame against two without guiding is an example and no proof. It is counted in no sigma.

![The same stars close up](figure-5-stars.jpg)

*Figure 5. Top: the same stars of the NGC 2903 field, guided and without guiding. Bottom: the Owl Nebula field, guided: one frame, the stack, and the stack after BlurXTerminator and NoiseXTerminator. The brightness is scaled for each star. Each frame lasts 298 s and comes from our own telescope with changed software.*

![The Owl Nebula and M 108](figure-6-owl.jpg)

*Figure 6. The Owl Nebula (M 97) and M 108, all frames guided: one frame, 14 frames stacked, and the stack after BlurXTerminator and NoiseXTerminator. Each frame lasts 298 s and comes from our own telescope with changed software. The stack leaves out the two frames with the longest stars. BlurXTerminator makes stars rounder by itself.*

All frames of the Owl field are guided, so there is none without guiding to compare them with. In 16 of them, stars were typically 1.2 times as long as wide, from 1.08 in the best frame to 1.69 in the worst. The stack leaves out the two frames with the longest stars, 1.59 and 1.69. Two more guided tries gave no usable frame: one on the Owl field and an earlier one on NGC 2903.

A stricter measure takes only lone stars that are not overexposed, and fits its window to the shape of the stars instead of a tight box. By it the stars are mostly longer:

| Star length / width | As above | Stricter |
|---|---|---|
| NGC 2903, guided | 1.10 | 1.15 |
| NGC 2903, without guiding, before | 1.85 | 2.56 |
| NGC 2903, without guiding, after | 1.61 | 2.13 |
| Owl field, guided, middle frame | 1.2 | about 1.3 |
| Owl field, guided, worst frame | 1.69 | 2.5 |

The guided single frames and the plain stack show the pictures as they came out with guiding. BlurXTerminator makes stars smaller and rounder by itself.

## 5. The correction

Our program, SeeBetterStar, uses the main camera's own frames. No second camera is needed. We have tested guiding on one S50 Pro only, and on the guided night with earlier ways of correcting: this is the version made after that night. It needs a known wave: a new owner has to measure the wave of their own telescope first, on other nights (sections 3.1 to 3.5).

1. **Learn.** The first 16 frames of 120 s, about 33 minutes, are not corrected. They give the starting point θ₀ and the current drift.
2. **Predict along RA.** The next position is the change of the known wave since t₀ plus the slope of the last 2,000 s:

$$\hat x(t) = \left[w(\theta(t)) - w(\theta(t_0))\right]\cos\delta + s\,(t-t_0)$$

3. **Correct along RA.** Every 30 s, also during an exposure, the difference between the prediction and what has been corrected so far is worked out. If it reaches 2″, a small move corrects it. Many small moves are needed: one large jump in the middle of an exposure makes each star appear twice.
4. **Correct along declination.** There it is mainly drift. The gears have some slack, so the program makes single steps between two frames, and only one way within a block.
5. **Stay safe.** A move is at most 15″, the net sum on each axis is limited to 600″, and at anything unexpected the program stops moving and keeps taking pictures.

**A known limit.** On five of the six S50s (C2, C3, C11, C12 and C13) the long wave alone, at its mean size on each telescope, moves the axis by 16 to 26″ in 30 s where it is fastest, and by 27″ in C2's largest session. So 15″ on the axis every 30 s cannot follow it: these telescopes need smaller moves more often, and we have not tried this on an S50.

## 6. How you can help

- In EQ mode, save the single frames too, not only the stacked picture: turn on "Save each frame" in the app. They are .fit files in the folder MyWorks, in the target's folder that ends in "_sub".
- Stay on one target for three hours or more, with 20 to 60 s frames. No dithering is best. This is for measuring the wave. The 120 s in section 5 are for our program.
- To get in touch, open an issue in this repository. Please put no frames in it: they hold the place where you stood. No frames or files belong in public at all, because a clock time together with RA or with an axis angle can tell where the telescope stood, even when the place is blanked.
- Tell us the model, and whether you moved, parked or realigned the telescope between nights.
- Several nights in a row are the most useful, because they show when the starting point changes.

## 7. Results from others

These are reports from others about their own telescopes, and one night that we measured ourselves on a telescope of another owner. We have not checked David's and Kai's reports. For Don's we checked the star places. None of this enters a sigma of the gear wave.

**David** found the wave independently in their own M 78 frames. David reports a period of **967.5 s**, against 968.1 s from the gears of the S50 Pro, and a size of about ±29″. We do not know whether this is on the sky or on the axis. The wave of about 8 minutes was much weaker. Dithering was on in those frames. David also logged the motor axis and reports that it ran steadily at 15.04″ per second, the speed of the sky. We draw no conclusion from that: an even motor count is no proof of an even axis.

**Don** measured three nights on M 33 with their own S50 Pro: 1,489 measured frames of 30 s, 12.4 hours of frames within about 15 hours. Don reports strongest periods of **961.6, 963.8 and 963.8 s**, against 968.1 s from the gears, and on two of the nights a second wave of about 482 s, close to one motor turn (484 s).

We then ran our own search on the star places that Don measured. It gives 962.3, 966.9 and 964.1 s, and 963.8 s for all three nights together. The size is 18.6, 19.5 and 22.9″ on the axis. We checked the places, not the frames: how the stars were measured in the pictures is Don's work. Don's telescope is not counted, because its data came to us together with their result.

Don also reports that their AI program rebuilt the method from the text of sections 3.2 to 3.6 alone, without our code, and that on the same star places it gave the same periods as ours within 0.7 s and the same sizes within about half an arcsecond. Because the star places are the same, this checks the method and not the frames. The rebuilt program searched only within 2 % of the period from the gears, so it is no second finding of the period. We have not seen that program.

**Kai** wrote in a public post on 31 December 2026 that they "confirmed [the] technique of Seestar periodic error correction". Kai changed their own version of the control software ALP so that it controls four telescopes at once from one Raspberry Pi 5, all with the correction: an S50, an S30, an S30 Pro and an S50 Pro. In Kai's words, "one can use a measured and stored periodic error for each scope, and apply a correction to it during your normal live collection".

The post shows two 120 s frames of Algol, one without and one with the correction. It does not say which telescope took them. One pair of frames is an example and no proof.

The post names an S30 and an S30 Pro as running with the correction, but gives no numbers for them. Our own finding stands apart from this: on the S30 family, it depends on the telescope whether our prediction of the wave works (section 4.7).

**Q2**: we measured one night of Q2's S50 Pro ourselves and judged it by a rule sealed beforehand. The answer is "cannot tell": this night can neither show nor rule out the wave. Q2 knew the period before, so the night enters no sigma.
