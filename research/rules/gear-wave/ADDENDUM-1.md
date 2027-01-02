# Addendum 1 to RULE.md: a stricter chance, from each session's own noise

Written on 31 December 2026 after an outside reader's remark, before any new telescope was measured or opened. `RULE.md` and its files stay as sealed. This addendum can only raise a chance and lower a sigma, never the reverse. `null.py` beside it carries it out.

## 1. What was missing

`RULE.md` 5.1 lets every period from 150 to 2,000 s count as alike. That is a choice, not a fact. Its check 5.2 uses wandering of three fixed kinds, not the noise of each telescope. So two questions are asked apart:

- **Could noise alone put its strongest period there?** (A, B)
- **Could a real wave that has nothing to do with the gears lie there?** (C)

## 2. Made-up sessions

Each made-up session keeps the real frame times, the real cuts at pauses (dithers, refused frames, short breaks) and its number of frames, and goes through the same search. All sessions of a telescope are made up together and give one period, as in `RULE.md` 3.4. Any offset at a cut and any drift of the form the search knows is taken out by it exactly (tried: 3 in 10^12), so adding the real ones changes nothing.

- **A, quiet:** noise fitted to the session after its telescope's best wave is taken out: wandering with its own size and time scale (10 to 5,000 s), plus independent noise from frame to frame. Offsets, drift and wave count as unknown in that fit (restricted likelihood), so that what they swallow is given back. The noise has a smooth spectrum, so taking out the wave leaves no hole at its period.
- **B, loud:** the same with nothing taken out, so that the whole wave counts as noise. It is a second shape of noise for the case that A is too quiet, not an upper bound.
- A and B each run twice: with **rough** wandering (Ornstein-Uhlenbeck) and with **smooth** wandering (Matern 3/2), which fits the sessions better: neighbouring steps of the real leftovers are alike, those of rough wandering are not.
- **C, unrelated wave:** the better fitting noise of A plus a sine as large as the telescope's own best wave in each session, at a random period from 150 to 2,000 s and with a random starting point per session. "Random" is taken in three ways: alike by ratio, by second, by frequency.
- The three wanderings of `RULE.md` 5.2 run too.

## 3. The chance that counts

1. For each telescope, old or new, the largest of: 1.54 or 7.73 % from `RULE.md` 5.1, the two of A, the two of B, the three of C, the three wanderings. A share is (hits + 1) / (sets + 1); no margin for luck is taken off.
2. The strength of the wave is not used: a set counts as a hit wherever its period lies in the window, also when its wave is far weaker than the real one. How often a set is as strong as the real wave is printed and decides nothing.
3. **Sets:** 10,000 of each kind for each telescope. A share of 1 % is then known to 0.1 %. 1,000 give 0.3 %, enough for a first look only.
4. The sigma is worked out as in `RULE.md` 5.3 to 5.5. The verdict "5 sigma" needs both `judge.py` and `null.py` under the bar; the lower sigma is the one told.
5. Beside every sigma stands the number for one shared cause: if something unrelated to the gears moved all telescopes of a model alike, they count once.
6. On the old telescopes this is a check made after the fact and is called that. Trials with 25 to 500 sets on them were seen while this was written; they showed that all three sigmas fall.

## 4. What it cannot do

Sigma answers only "how often would this null give as much". It is not the chance that the gears are the wrong explanation. The largest of many nulls is strict, but it covers only the nulls tried. Not covered: noise no model here fits (after the smooth fit the leftovers of C1 and P4 still hang together a little), single wild places, drift of another form, and frames lost because of the motion itself. P1's cuts depend on its star places; the made-up sets keep the real cuts. The telescopes are taken as independent; 3.5 shows what is left when they are not. C comes close to the plain share of the window for a strong wave and is no evidence of its own.

Two reviewers, one for the statistics and one for the script, checked the draft; the smooth wandering, 3.5 and most of this section come from them.
