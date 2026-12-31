# The gear wave in Seestar telescopes, and how to correct it without a guide camera

Giovanni "iGio90" Rocca and the Seestar community. Version of 31 December 2026.

**Status: experimental.** The data are still growing. The claims on the front page stand at 2.4 to 4.2 sigma: 3.3 to 4.2 for "the wave follows the gears", by model, and 2.4 for "correcting it makes stars rounder". That two S50s differ in the size of their wave stands at 5.2 sigma. The goal is 5 for each main claim.

This is independent work. It is not affiliated with or endorsed by ZWO.

## Who, why and how

**The schoolbus driver.** Giovanni "iGio90" Rocca. The project needed security research, engineering and clear nights: reading a telescope's firmware to learn how its motors and camera really work, building the tools to measure them, and knowing from many nights outside what a good picture needs.

**Why we made it.** We wanted 300 s exposures, and the Seestar S50 Pro stops at 120 s. Its camera driver counts an exposure in sensor lines, at most 65,527 of 1.82 ms, which is 119.3 s. If you ask for more, the driver stops there anyway and says nothing. By its code, ZWO's camera library then takes the picture for one that came too early and throws it away, with no more than a line in a log. We slowed the sensor's clock 2.5 times, so the same number of lines lasts 298 s. That worked. But the stars do not stand still for that long, and this paper is about why.

**How the work was done.** Giovanni built a harness in which AI models work as a team, each with its own role: Claude Mythos and Claude Opus 5.6 by Anthropic, and GPT and Gemini models by OpenAI and Google. They read the firmware, wrote the code, designed the tests, made the measurements and argued about the results.

They do not chat freely. The harness gives out the tasks, passes on the results and keeps the evidence. A plan is reviewed by models of different makers before work starts, and the result is reviewed again before it counts. A claim needs a source: a line of code, a log or a measurement. For the important tests, the rule for a "yes" was written down before anyone knew the result. Several of our own results did not survive this. For the main claims we now set the bar where physics sets it for a discovery: five sigma. That means chance alone, as we model it, would give a result at least this strong only about once in 3.5 million times. It is not the chance that we are wrong.

Giovanni set the goals, made the decisions and stood beside the telescope.

**Thanks**

- **The owners of the eleven community telescopes** and everyone who keeps the shared drive going.
- **Everyone who let their AI assistant join in**: measuring, checking our numbers and finding our mistakes.
- **David**, for finding the same period independently and for logging the axis.
- **Kai**, for running the correction on four telescopes and reporting it in public.

## Abstract

In EQ mode, the stars in Seestar pictures drift in a slow, regular wave along right ascension (RA), the east-west direction of the sky. We measured it in 13,607 single frames from 52 sessions on 11 community telescopes, spanning 189 hours, and on one S50 Pro of our own. On the S50 and the S50 Pro the strongest wave repeats every two turns of the RA motor. On the S30 family it repeats every one or two turns:

| Model | One motor turn | Two motor turns | Measured |
|---|---|---|---|
| S50 | 299 s | **598 s** | 593 to 602 s in all 11 sessions, 3 telescopes |
| S50 Pro | 484 s | **968 s** | 948 to 1,018 s in 26 sessions on one telescope, 925 to 1,053 s in 15 of 19 sessions on ours, 968 s on a third; 789 and 869 s on a fourth |
| S30, S30 Pro | 798 s | 1,596 s | within 5 % of two turns in 4 of 12 sessions and of one turn in 5, 5 telescopes |

On the sky the wave moves the stars to each side by 27 to 72 arcseconds (″) on the three S50s, 3 to 14″ on the S50 Pros and 8 to 55″ on the S30 family. On the S50 and S50 Pro it can be predicted: with the starting point from the first 35 minutes and the size from the telescope's other sessions, it took away part of the later motion in all 11 S50 sessions and in 45 of 47 S50 Pro sessions. On the S30 family, predicting it does not work reliably yet: the predicted wave took away part of the later motion in 1 of 5 sessions on one telescope and in 3 of 4 on another (section 4.7).

Small moves of the mount made stars rounder. In one night on our S50 Pro, blocks with corrections for drift and wave had stars stretched 24 % less than blocks without in the first half (4 of 4 pairs) and 17 % less in the second (3 of 4). Only the first half met our rule for a "yes". The telescope also refused fewer frames: 12 of 64 instead of 25 of 64.

Short frames suffer too. By calculation, the wave alone drags a typical star in a 60 s frame by 12 to 29″ on the three S50s, or 5 to 12 pixels, and by 1 to 3″ on the four S50 Pros.

## 1. Background

A Seestar in EQ mode follows the sky with one motor on its RA axis. The controller sends motor steps at a constant rate. It has no encoder that measures where the axis really is, and no periodic error correction. If the gears are not perfectly round or centred, the axis runs slightly ahead and behind, and the stars move back and forth.

This is called *periodic error*, and every geared mount has some. Usually a second camera watches a star, and the mount is corrected from it. A Seestar has no guide camera, so we asked:

1. Is there a regular wave, and what sets its period?
2. Is it the same on every telescope of a model?
3. Can it be predicted well enough to cancel it?

## 2. Data

| Source | Telescopes | Sessions | Frames | Hours |
|---|---|---|---|---|
| Community drive, S50 | 3 (C1 to C3) | 11 | 5,784 | 48 |
| Community drive, S50 Pro | 3 (P2 to P4) | 29 | 5,733 | 109 |
| Community drive, S30 and S30 Pro | 5 (T1 to T5) | 12 | 2,415 | 32 |
| **Community, total** | **11** | **52** | **13,932**, of which 13,607 measured | **189** |
| Our own S50 Pro, autumn 2026 | 1 (P1) | 19 | 2,199 | 35 |
| Our own S50 Pro, December 2026 | P1 | several nights, unguided and guided | | |

- We used raw single frames in EQ mode, of 10 to 60 s, and of 120 s on the guided night. Stacked pictures hide the wave.
- A session is at least 40 frames over at least one hour on one target.

## 3. Method

### 3.1 Star positions

In every frame we find up to 400 stars in the middle of the picture and measure their centres with a Gaussian-weighted mean. One frame from the middle of the session is the reference. For every other frame we find the shift **m** and the rotation R that best carry the reference stars **r** onto the stars **q** of that frame:

$$\min_{R,\,\mathbf m}\ \sum_i \lVert R\,\mathbf r_i + \mathbf m - \mathbf q_i\rVert^2$$

We accept a frame only with at least 20 matched stars and a remaining error under 0.7 pixels. The shift, times the pixel scale, gives the star's place x(t) along RA and y(t) along declination, the north-south direction, in arcseconds.

### 3.2 Finding the period

The place along RA is modelled as

$$x(t) = \sum_k a_k\,D_k(t) \;+\; \sum_{j=1}^{b} c_j\,t^{\,j} \;+\; A\sin\frac{2\pi t}{P} + B\cos\frac{2\pi t}{P} \;+\; \varepsilon$$

- $D_k$ gives each piece between two dithers its own offset. A dither is a small move the telescope makes on purpose between frames. In the community frames it shows as a pause at least 4 s longer than usual; in ours, which follow each other less evenly, as a jump of more than 9″.
- The polynomial, of degree 1 to 5 depending on the session's length, removes slow drift such as polar error.
- $A$ and $B$ give the wave's size, $S=\sqrt{A^2+B^2}$, and its phase, the point of the wave where it starts.

We try 700 periods P from 150 to 2,000 s and take the one that explains the most of what offsets and drift leave over. We call it the strongest wave. The periods tried lie 0.4 % apart. Outliers get less weight. **The search does not know the expected value.**

"Size" in this paper means the largest shift to one side. From one extreme to the other it is twice that. The sizes come from a second fit, with the period free within 2 % of two motor turns and a second wave of half that period.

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

with Θ₁ = 360°/N and Θ₂ = 2Θ₁. The four sizes belong to one telescope. The shift θ₀ says where on the wave the axis stands.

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

*Figure 1. Black: measured star position along RA. Blue: the fit with one and two motor turns. Offsets after dithers and slow drift are fitted together with the wave and taken out. Gaps: no usable data.*

Along declination the wave of two motor turns is only 1 % of its size along RA on the S50s and 6 % on the S50 Pro P2 (middle values). This is what an error of the RA motor and its gears should look like. On the S50 Pros with small waves it is more: 25 % on P1, 23 % on P4 and 53 % on P3.

### 4.2 The period follows the gears

![Periods found in all sessions](figure-2-periods.png)

*Figure 2. The strongest wave of each session, from the open search: 52 community sessions and 19 of our own (P1).*

**S50**

| Unit | Sessions | Strongest period in each session | One period for all sessions | Size at two motor turns, on the axis |
|---|---|---|---|---|
| C1 | 4 | 593 to 602 s | 597.9 ± 2.3 s | 32 to 39″ |
| C2 | 5 | 595 to 597 s | 595.4 ± 0.2 s | 78 to 87″ |
| C3 | 2 | 598 and 599 s | 598.7 s | 82 and 84″ |

All three telescopes lie within 2 % of two motor turns; C2 runs 0.5 % short of them. How easily could that be luck? We give the answer in sigma. It says how rarely chance alone, as we model it, would give a result at least this strong: 3 sigma is about 1 in 740, 5 sigma about 1 in 3.5 million. It is not the chance that we are wrong.

At first we took all periods between 150 and 2,000 s as equally likely. Then a period falls so near by chance in 1.5 % of cases, and three out of three is 4.5 sigma. An outside reader pointed out that this is only an assumption: real data have noise that hangs together from frame to frame, dithers, drift and gaps, and these can make some periods more likely than others. So we now also count with made-up sessions. Each keeps the real frame times and the real cuts at dithers and pauses, and goes through the same search, which takes out drift. There are three kinds:

- **The session's own noise.** We fit it to the real session twice: with the wave taken out, and with the wave left in as if it were noise.
- **Plain slow wandering,** in three fixed speeds.
- **An unrelated wave.** To the session's own noise we add a wave as large as the real one, at a random period that has nothing to do with the gears.

For each telescope we made 10,000 sets of each kind and counted how often the strongest period fell within the same 2 %. The largest share counts, and never less than the old 1.5 %. It is 3.1 % for C1, 2.4 % for C2 and 1.5 % for C3. For three out of three that is **4.2 sigma, instead of 4.5**. This is a check made after the fact: we already knew the periods when we made it.

**S50 Pro**

| Unit | Sessions | Strongest period in each session | One period for all sessions | Size at two motor turns, on the axis |
|---|---|---|---|---|
| P2, November | 15 | 948 to 1,018 s | 966.9 ± 0.3 s, both months | 10 to 16″ |
| P2, December | 11 | 965 to 969 s | | 12.8 to 13.7″ |
| P3 | 1 | 968 s | 967.9 s | 5″ |
| P4 | 2 | 789 and 869 s | 784 s | 6 ± 6 and 8 ± 6″ |
| P1, ours | 19 in autumn | 925 to 1,053 s in 15; 478 and 482 s, one motor turn, in 2; 393 and 769 s in 2 | 964.7 ± 4.9 s | 4 to 15″, mean 10.3 ± 0.7″; at one motor turn mean 4.3″ |

Three of four telescopes lie within 2 % of two motor turns. Counted in the same way, the largest shares are 4.3 to 6.0 %, and the result is **3.3 sigma, instead of 4.2** with all periods equally likely.

Most of P1's sessions lasted only 66 to 125 minutes, four to eight waves, and on the sky its wave is only 3 to 8″. P4's two sessions lasted 2.0 and 1.4 hours.

**S30 and S30 Pro**

| Unit | Model | Sessions | Strongest period in each session | One period for all sessions | Size on the axis at two motor turns / at one |
|---|---|---|---|---|---|
| T1 | S30 Pro | 5 | 1,521, 780, 777, 553 and 364 s | 777 s | 8 to 18″, each ± 3 to 14″ / 2 to 19″ |
| T2 | S30 Pro | 1 | 1,563 s | 1,563 s | 32 ± 7″ / 7″ |
| T3 | S30 Pro | 1 | 1,619 s | 1,619 s | 60 ± 3″ / 5″ |
| T4 | S30 Pro | 1 | 809 s | 809 s | 34 ± 6″ / 14″ |
| T5 | S30 | 4 | 1,532, 829, 805 and 497 s | 816 s | 14 to 28″, each ± 7 to 11″ / 10 to 20″ |

The errors at one motor turn are 2 to 5″. Within 5 %, four of twelve sessions show two motor turns best and five show one turn. Taken together, the sessions of each of the five telescopes give one or two motor turns. Counted in the same way, within 5 % and with two places to hit, the largest shares are 12.4 to 15.0 %, and the result is **3.9 sigma, instead of 4.5** with all periods equally likely.

**If the telescopes are not independent**

These sigmas take the telescopes as independent of each other. Suppose one cause that has nothing to do with the gears moved all telescopes of a model alike. Then each model counts only once, and 1.9 sigma is left for the S50, 1.6 for the S50 Pro and 1.0 for the S30 family. The three models together, each counted once, give 3.5 sigma; this still takes the models as independent. One thing speaks against such a cause: the period follows the gear numbers from model to model, 598 s with N = 288, 968 s with 178, and 798 or 1,596 s with 108.

**How strong the waves are**

The sigmas above ask only where the strongest period lies, not how strong the wave is. So we also counted how often noise alone, at any period, gave a wave at least as strong as the measured one. We tried rough and smooth noise and give the larger share. Out of 10,000 made-up sets of each kind for each telescope:

| Telescope | Noise fitted with the wave taken out | Noise fitted with the wave left in |
|---|---|---|
| C1, C2, C3, P1, P2, T3 | none of 10,000 | none of 10,000 |
| T2 | 0.01 % | 0.03 % |
| T5 | 0.02 % | 0.05 % |
| T1 | 0.42 % | 0.44 % |
| P3 | 1.9 % | 2.6 % |
| P4 | 5.1 % | 5.8 % |
| T4 | 40 % | 47 % |

T4's wave is no stronger than its noise could make by itself, and the waves of P3 and P4 are weak. T4 and P3 still count as hits above, because there only the period decides.

### 4.3 The size differs from telescope to telescope

Two S50s can differ by more than a factor of two: C1 has 35.2 ± 1.5″ and C2 82.0 ± 1.8″, a difference of 5.2 sigma. The errors come from the scatter between sessions. This number is a t test between the sessions of the two telescopes, so it does not rest on how likely each period is. The S50s have 32 to 87″, the S50 Pros 4 to 16″ and the S30 family 8 to 60″.

We measured every size in a second way, from the moves between neighbouring frames alone, without offsets. For C1, C2, C3, P1 and P2 the two ways agree within 2 % on average, for the others within 12 %.

### 4.4 The starting point can change between nights

P2 has frames from many nights. This table shows where its wave started, measured against the hour angle, which says how far the telescope has turned from due south. 360° is one full wave of 968 s:

| Nights | Target | Starting point |
|---|---|---|
| 5 and 11 November | first | 262 to 297° |
| 12 to 19 November | first | 222 to 242° |
| 4 to 19 December | second | 67 to 82°, in all 11 sessions |

![Starting point of the wave by date, S50 Pro unit P2](figure-3-starting-point.png)

*Figure 3. The starting point of P2's wave in each session. The zero is arbitrary.*

So it stayed within 15°, about 40 s, for two weeks in December, moving by 0.8 ± 0.1° a day. Between 19 November and 4 December, when we have no frames and the target changed, it moved by about 160°, almost half a wave. On one and the same target it had moved by about 40° between 5 and 11 November and the nights from 12 to 19 November. On the three S50s it changed between nights by up to 155°. We used the hour angle for this, because the motor's own count is not stored in the frames.

**For guiding this means: learn the starting point again each evening.**

### 4.5 What it means for 10 to 60 s frames (calculated)

Most people use short frames, so we calculated from the measured waves how far the wave alone drags a star while the shutter is open. "Typical" is the middle value. "Worst" is what one frame in ten reaches or passes.

| Telescope | 10 s | 20 s | 30 s | 60 s |
|---|---|---|---|---|
| **S50**, C1: typical / worst | 2.1 / 3.3″ | 4.1 / 6.7″ | 6 / 10″ | 12 / 20″ |
| **S50**, C2 | 5.0 / 7.9″ | 10 / 16″ | 15 / 24″ | 29 / 46″ |
| **S50**, C3 | 5.0 / 7.6″ | 10 / 15″ | 15 / 23″ | 29 / 45″ |
| **S50 Pro**, P1, ours | 0.2 / 0.6″ | 0.4 / 1.1″ | 0.7 / 1.7″ | 1.3 / 3.3″ |
| **S50 Pro**, P2 | 0.5 / 0.8″ | 0.9 / 1.7″ | 1.4 / 2.5″ | 2.8 / 5.0″ |
| **S50 Pro**, P3 | 0.2 / 0.4″ | 0.4 / 0.9″ | 0.5 / 1.3″ | 1.1 / 2.6″ |
| **S50 Pro**, P4 | 0.4 / 0.9″ | 0.8 / 1.7″ | 1.2 / 2.5″ | 2.3 / 5.0″ |

One pixel is 2.4″ on an S50 and about 2.3″ on an S50 Pro. All S50 sessions were at declination 33°, with 10 to 30 s frames.

To see what this does to a picture, take a round star 5″ wide. In a 60 s frame the wave alone makes it this much longer than wide, measured at half its peak brightness:

| | Typical | Worst tenth |
|---|---|---|
| S50 | 2.5 to 5.9 times | 3.9 to 9.3 times |
| S50 Pro | 1.0 to 1.1 times | 1.1 to 1.25 times |

- **On the S50 the wave drags stars the most, and already in short frames.** At 30 s, a typical star is dragged by 3 to 6 pixels on the three telescopes we measured. At 60 s it is 5 to 12 pixels.
- **On an S50 Pro, 60 s frames are mostly fine.** The wave costs a typical star about one pixel or less, and one to two in the worst tenth. At 120 s it is twice as much.
- **S30 family:** at 60 s a typical star is dragged by 2 to 9″, depending on the telescope.

We checked this on real stars: 146 unguided 60 s frames from one night with our S50 Pro. The stars were longer along RA when wave and drift moved them faster, and not across it. Their squared width along RA, less that across it, grew by 0.77 of the calculated amount (95 % range 0.42 to 1.15). For the length of the drag that means 0.88 (0.65 to 1.07). Of 5,000 wrong starting points of the wave 0.26 % did as well: 2.8 sigma. The rule was written down and locked before the stars were measured. On a second night, with 37 frames and a smaller drag, no link showed: 0.23 (−0.90 to 1.63), again in squared width.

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

The stretch was measured after the night with a stricter method than the one used that night. Over all eight pairs it was 21 ± 5 % less, with 7 of 8 pairs better. If the correction did nothing, each pair's gain could as well have the opposite sign. Of the 256 ways to set the eight signs, 2 give a mean gain this large: 2.4 sigma.

Among the frames the telescope kept, the gain in star shape was smaller, 6 and 10 %. A good part of the benefit is that fewer frames are lost.

### 4.7 The wave can be predicted

We took the starting point from the first 35 minutes of each session and the size from the other sessions of the same telescope. Then we compared the rest of the session with this wave. The table shows how much of the motion from frame to frame, without the slow drift, it took away:

| Unit | Sessions with less motion | Middle gain |
|---|---|---|
| S50: C1, C2, C3 | 4 of 4, 5 of 5, 2 of 2 | 50 %, 25 %, 56 % |
| S50 Pro: P1, P2, P4 | 17 of 19, 26 of 26, 2 of 2 | 18 %, 50 %, 22 % |
| S30 family: T1, T5 | 1 of 5, 3 of 4 | none, 16 % |

P2's 26 sessions are 18 nights, and 18 of 18 is 4.5 sigma against a chance of one half; the S50s' 11 sessions are 9 nights, 2.9 sigma. P1's 19 sessions are 10 nights; in 8 of them every session had less motion, 1.6 sigma. P4 has only two sessions, P3, T2, T3 and T4 one each.

### 4.8 Single frames of 300 s

On 30 December 2026 we took single frames of 298 s with our S50 Pro. A normal Seestar cannot do this: we changed the software on our own telescope and slowed the clock of its sensor 2.5 times. We do not publish how, because it is not needed for the correction and could go wrong on other telescopes. The 298 s frames are labelled 300 s in the figures. RA was corrected by the known wave and the drift with a small move every 30 s, declination by the drift.

![The galaxy NGC 2903 in one 300 s frame without and with guiding](figure-4-guided-300s.jpg)

*Figure 4. NGC 2903 in Leo, single frames. The frame without guiding was started five and a half minutes after the guided one.*

| NGC 2903, one frame each | Star length / width |
|---|---|
| Without guiding, before | 1.85 |
| **Guided** | **1.10** |
| Without guiding, after | 1.61 |

These three frames are all we have of this field at this length. One guided frame against two without guiding is an example and no proof. It is counted in no sigma.

![The same stars close up](figure-5-stars.jpg)

*Figure 5. Top: the same stars of the NGC 2903 field, guided and without guiding. Bottom: the Owl Nebula field, guided: one frame, the stack, and the stack after BlurXTerminator and NoiseXTerminator. The brightness is scaled for each star.*

![The Owl Nebula and M 108](figure-6-owl.jpg)

*Figure 6. The Owl Nebula (M 97) and M 108, all frames guided: one frame, 14 frames stacked, and the stack after BlurXTerminator and NoiseXTerminator.*

In 16 guided frames of the Owl field, stars were typically 1.2 times as long as wide, from 1.08 in the best frame to 1.69 in the worst. The stack leaves out the two frames with the longest stars, 1.59 and 1.69. Two more guided tries gave no usable frame: one on the Owl field and an earlier one on NGC 2903.

By another, stricter measure, which takes only lone stars that are not overexposed and fits its window to the shape of the stars instead of a tight box, the stars are mostly longer: in the Owl frames about 1.3 in the middle and 2.5 in the worst instead of 1.2 and 1.69, and on NGC 2903 1.15 guided against 2.56 and 2.13 without guiding, instead of 1.10 against 1.85 and 1.61.

Only the single frames and the plain stack show what guiding did. BlurXTerminator makes stars smaller and rounder by itself.

## 5. The correction

Our program, SeeBetterStar, uses the main camera's own frames. No second camera is needed. This is the version made after the guided night.

1. **Learn.** The first 16 frames of 120 s, about 33 minutes, are not corrected. They give the starting point θ₀ and the current drift.
2. **Predict along RA.** The next position is the change of the known wave since t₀ plus the slope of the last 2,000 s:

$$\hat x(t) = \left[w(\theta(t)) - w(\theta(t_0))\right]\cos\delta + s\,(t-t_0)$$

3. **Correct along RA.** Every 30 s, also during an exposure, the difference between the prediction and what has been corrected so far is worked out. If it reaches 2″, a small move corrects it. Many small moves are needed: one large jump in the middle of an exposure makes each star appear twice.
4. **Correct along declination.** There it is mainly drift. The gears have some slack, so the program makes single steps between two frames, and only one way within a block.
5. **Stay safe.** A move is at most 15″, the net sum on each axis is limited to 600″, and at anything unexpected the program stops moving and keeps taking pictures.

## 6. How you can help

- In EQ mode, save the single frames too, not only the stacked picture.
- Stay on one target for three hours or more, with 20 to 60 s frames. No dithering is best.
- Tell us the model, and whether you moved, parked or realigned the telescope between nights.
- Several nights in a row are the most useful, because they show when the starting point changes.

## 7. Results from others

These are reports from others about their own telescopes. We have not checked them, and they count in no sigma.

**David** found the wave independently in their own M 78 frames. David reports a period of **967.5 s**, against 968.1 s from the gears of the S50 Pro, and a size of about ±29″, about twice our largest S50 Pro value. The wave of about 8 minutes was much weaker. Dithering was on in those frames. David also logged the motor axis and reports that it ran steadily at 15.04″ per second, the speed of the sky. We draw no conclusion from that: an even motor count is no proof of an even axis.

**Kai** wrote in a public post on 31 December 2026 that they "confirmed [the] technique of Seestar periodic error correction". Kai changed their own version of the control software ALP so that it controls four telescopes at once from one Raspberry Pi 5, all with the correction: an S50, an S30, an S30 Pro and an S50 Pro. In Kai's words, "one can use a measured and stored periodic error for each scope, and apply a correction to it during your normal live collection".

The post shows two 120 s frames of Algol, one without and one with the correction. It does not say which telescope took them. One pair of frames is an example and no proof.

The post names an S30 and an S30 Pro as running with the correction, but gives no numbers for them. Our own finding stands apart from this: on the S30 family, our prediction of the wave does not work reliably yet (section 4.7).
