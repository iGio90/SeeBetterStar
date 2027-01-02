# The rules and programs behind the paper

These are the rules we sealed before the tests, the programs that carried them out, and their results. Most files are as they were sealed or run. Five are not. Four of them told more about an owner than they need to, and `seestar_wave.py` asked its user to send private results:

| File | What was changed |
|---|---|
| `null-new.json`, `null-old.json` | changed copies, without the part `fit`: the size of each session's wave on the sky and its noise |
| `judge-new.txt` | changed copy, without the hours of each telescope |
| `seestar_wave.py` | changed copy: it no longer packs its results into an archive or asks you to send them, and it says that they are private. It measures as before |
| `old-telescopes-periods.json` | made for this folder, cut from the sealed file `old-telescopes.json` |

No sealed file was changed.

**Nothing here is for guiding.** These programs measure and count. None of them moves a telescope.

## What each file is

### `gear-wave/`: does the wave follow the gears? (sections 2 to 4.2 of the [paper](../RESEARCH.md))

| File | What it is |
|---|---|
| `RULE.md` | the rule: which telescopes and sessions count, how the period is found, when a telescope shows the wave |
| `ADDENDUM-1.md` | first addition: the stricter chance, from made-up sessions with each session's own noise |
| `ADDENDUM-2.md` | second addition: the first list, and what is measured of it |
| `judge.py`, `refit.py` | the rule as a program, and the search it uses; source to read |
| `null.py` | the stricter chance as a program; source to read |
| `run_judge.py` | starts `judge.py` with the places of our files; not sealed; source to read |
| `seestar_wave.py` | measures the star places in your frames. **Its results are private:** keep them on your computer |
| `old-telescopes-periods.json` | the periods of the first telescopes, cut from a longer file |
| `judge-new.txt`, `null-new.txt`, `null-new.json` | results with the new telescopes |
| `null-old.txt`, `null-old.json` | results of the first telescopes alone |
| `SHA256SUMS`, `-1`, `-2`, `-3` | the hash lists of the rule and of its three additions |

A telescope shows the wave when its period, from all its sessions together, lies near the gears: less than 2 % from two motor turns on the S50 and S50 Pro, less than 5 % from two turns or one on the S30 family. The rule says "5 sigma" for a model when all its telescopes together, misses included, pass 5 sigma and more than half of the new ones show the wave.

Some words in these files are ours. "The operator" is the one of us who fetched the frames and kept the list. An "archive" is one owner's packed folder on the community drive. "X1" was the code of C13 before its model was known. "The first round" was a first look at some of the files; in those of C4 and T12 the program found no usable frame.

The third addition is not here. It says that telescopes are told apart by the name in their files, that C6 and C10 are one telescope, and that P6, found after the list was closed, is not counted and its period not read. The paper says the same in section 2.

### `prediction/`: can the wave be predicted? (section 4.7)

| File | What it is |
|---|---|
| `predict.py` | the first test, which looks back; source to read |
| `time-order.sha256` | seal of the prediction in time order: the hashes of its rule and its program |
| `rule.sha256`, `sealed-at.txt` | seal of the newer prediction, and its time |
| `verdict.py` | works out the chances and the verdict of the newer prediction; source to read |
| `null-values.json` | the same prediction on made-up sessions without a wave, for the chances |

The two sealed rules name nights, so they are not here. In short:

- **In time order.** The size of the wave comes only from nights before the tested one, the starting point from the first 35 minutes. A night holds when every tested session in it has less motion from frame to frame. To see how much is luck, the program tries 180 starting points all around the wave. The share of them at which the night would hold too is its chance. From 5 sigma the result is called "shown", from 3 "supported", below that "not shown".
- **The newer prediction.** It was run by a function called `replay`. For each night `replay` takes the size and the shape of the wave from the nights before. It finds the starting point in the first part of the night: 35 minutes, or two long waves where these take longer. Then it goes through the rest and fits the starting point again every five frames. It compares how unevenly the star moves between neighbouring frames, with and without the predicted wave. Last, it does the same with 23 wrong starting points and counts how many do as well.
- **When the newer rule says yes.** A telescope passes when its middle night has a gain above 0, more than half of its nights have one, and at most 1 of the 23 wrong starting points does as well. The verdict is "works on the S30 family" when T1 and T6 both pass, and when made-up nights without any wave do as well in at most 1 % of cases.

The paper has more sealed rules: for the guided night, for the check on real stars, and for the nights of two other owners. They are not in this folder.

## What stays out, and its hash

Star places, sessions and lists belong to the owners of the telescopes. With a clock time beside them they can also tell where a telescope stood.

| File | What it is, or why it stays out | sha256 |
|---|---|---|
| `ADDENDUM-3.md` | the third addition; names a night and counts frames of single telescopes | `1f362897e65baf17eb9dbb1d23f4603bec493488ede0c1d3b30934885cbb4946` |
| `old-telescopes.json` | holds each session with time and target; the periods are in `old-telescopes-periods.json` | `cf8a8d663a5076e5b8b12fae3ce308082af4605f2fea752ef6ad60ebb489fa0c` |
| `list.md` | the list of the new telescopes and what was left out; frame counts by which a folder can be found | `ba1d2e7fad735af3077ba5126ef3ebc127b140d2037c77d787c5fcbc9f574c34` |
| `left-out.md` | the list of the new telescopes and what was left out; frame counts by which a folder can be found | `4ddcfde0584d5ad2191f14d7f026839b6b27e28eba8fe76c0fcb18103c1d07ad` |
| `sizes.json` | sizes, and the sigmas side by side; they hold times and targets, or frame counts | `086bfd79eecff35641e4e62567907168cd7843766a2fe631968c07422bb77741` |
| `verdict.py` | sizes, and the sigmas side by side; they hold times and targets, or frame counts | `c62f37542f0b98b96ec8d53c7bf832c933ab9e3ab9d8989e5fcb0115d5eb9bbd` |
| `verdict.md` | sizes, and the sigmas side by side; they hold times and targets, or frame counts | `0df215763d5ac2fdf352733c77e7c7664a4c9e7d3cfe6b5c8ceb875c2c50acee` |
| `refit-by-hour-angle.txt` | results by session, with dates | `c7b73b924557cd2b1757c32917002a183464cec22527534667110a0d2865837b` |
| `P1-autumn-open-search.txt` | results by session, with dates | `d40311040ea7b84c281e77d045e65a54080083bf56a46fd8536108e328c1e3cf` |
| `first-look-1000-sets.txt` | a first trial, replaced by the full count in `null-old.txt` | `e9f746f02bdbe65abe7f80b17cc6527dabe22089e01c939c530d44ccb3b07bda` |
| `time-order-rule.md` | rule and program of the prediction in time order; the rule holds dates and a target, the program folder paths and made-up clock times | `d22893231989a22d7e1e4cf3dd433db473720c18befd0cf90ce2110c25d01c23` |
| `time_order.py` | rule and program of the prediction in time order; the rule holds dates and a target, the program folder paths and made-up clock times | `7cbe51d3f6b99b0dea4e06812a1701e4bed29f84a08a39882c92a5f4421389cb` |
| `rule.md` | rule and input list of the newer prediction; they name each session with date, time and target | `ed0f9b4e91cbc0f1c99f027463763b09b16f9814ca8d04a2f69190b6a1663737` |
| `inputs.sha256` | rule and input list of the newer prediction; they name each session with date, time and target | `ca3e8b7f7d018f21726d407750975f4c15c1e20590b9755c25cd276a69362415` |
| `run_replay.py` | its other programs; they hold folder paths of ours | `f30a1afa67c53d22ee2cc5747fbebf8f1a4f576eae840b2a9f2d0e07ffec96c3` |
| `try_rule.py` | its other programs; they hold folder paths of ours | `5bc95a090d08cc2cab813091bd37cc7e716edc320b4c4db4dab7887527f7a64a` |
| `beside.py` | its other programs; they hold folder paths of ours | `ffbffdc24218e249d472b5dd1896999efc7cffefb8f7b5c91409ac821af2d9e3` |
| `pec.py` | the prediction program that the newer rule names; replaced since, and it also says how to send moves to a mount | `a35beca71346c5529a86a3d62ae8e28b8abcbe51cfee48152788648738ed4047` |
| `time-order.txt` | outputs that name each session | `d8e178fadde467fc4f91f3c7557765e81f9f27247ae15b1b3744a55db5d8acf1` |
| `evidence-made-up.txt` | outputs that name each session | `62d0729fdbe36b229e4155b138b7cb78b2c108a9e464bd6eb7928a3147508413` |
| `evidence-known.txt` | outputs that name each session | `e13e2b1ee32071a5ee99f381d2f3b3899835ad6d988d4a282e652e9f67e24835` |
| `evidence-four.txt` | outputs that name each session | `0f9f60e6d66dbc9fc3977ba525adb553f43cd62939c21e7b67943845ae0ceecb` |
| `evidence-verdict.txt` | outputs that name each session | `ba3c785f65bc9084cfd39d73bcc72121d64d0daf25dddad5ad308e3627c8e3b9` |
| `evidence-beside.txt` | outputs that name each session | `f0b17a86b30e93fddfd0124fa9fe814bd3811702b17c5fd8dd914564670446f7` |

## How to check the hashes

Start in the top folder of the repository:

```
(cd research/rules/gear-wave && sha256sum --ignore-missing -c SHA256SUMS SHA256SUMS-1 SHA256SUMS-2 SHA256SUMS-3)
(cd research/rules/prediction && sha256sum --ignore-missing -c rule.sha256)
```

The lists also name files that are not here; `--ignore-missing` passes over them. Both files named in `time-order.sha256` stay out, so there is nothing to check it on.

The hashes show that these files are the ones in the lists. They do not prove the date: nobody outside saw the lists on the day they were made.

## What you can check, and what not

- **You can** read what the rule said and what was added to it, and see that the misses stayed in the count.
- **You can** work out the sigmas from the shares in `null-new.json`, with `tail` and `sigma` of `judge.py`, and the chance of the newer prediction from `null-values.json` and the gains in the paper, with `shares` of `verdict.py`. That T1 and T6 passed you have to take from the paper: how the wrong starting points did is not in this folder.
- **You can** look for the wave in your own frames, as below.
- **You cannot** repeat the runs of the paper: they need the star places, which we keep back. So the programs marked "source to read" stop when you start them. The functions in `judge.py`, `null.py`, `refit.py` and `verdict.py` work by themselves.

## The wave in your own frames

You need Python 3.9 or newer with numpy and scipy, and single frames in EQ mode: at least 40 of them over an hour or more on one target, each of at most 60 s. Start each step in the top folder of the repository. On Windows, write `python` for `python3`.

1. Install the two packages:

   ```
   python3 -m pip install numpy scipy
   ```

2. Measure the star places. This only reads your pictures:

   ```
   python3 research/rules/gear-wave/seestar_wave.py FOLDER --out results
   ```

   **The results are private. Keep them on your computer,** and never post them together with a log of the axis. They hold clock times, sky positions and the target's name, and these can tell where your telescope stood.

   Do not go by the table it prints at the end: on large waves it is wrong, because it takes fast steps of the wave for dithers, the small moves a telescope makes on purpose between frames.

3. Save this as `wave.py` in the folder `research/rules/gear-wave`:

   ```python
   import glob, math, os, shutil, sys, tempfile
   import judge, refit

   results, unit, code = sys.argv[1:]
   with tempfile.TemporaryDirectory() as own:
       for f in glob.glob(os.path.join(results, unit + "_*")):
           shutil.copy(f, os.path.join(own, code + os.path.basename(f)[len(unit):]))
       good, out = judge.load(own)
   for name, why in out:
       print("one session left out:", why)
   if not good:
       sys.exit("no session that counts")
   period = judge.WIDE[sum(judge.curve((s, 0)) for s in good).argmin()]
   print(f"period by the sealed rule, all sessions together: {period:.1f} s, near the gears: {'yes' if judge.shows(code, period) else 'no'}")
   for i, s in enumerate(good, 1):
       m = refit.measure(s)[1]
       size = refit.size(m["c"])[0] / math.cos(math.radians(s["dec"]))
       print(f"session {i}: period as in the paper's session column {m['per']:.1f} s, size at two motor turns on the axis {size:.1f} arcsec")
   ```

4. Run it. `unit1` is the name that `seestar_wave.py` gave your telescope. The last word is a new code, and its first letter picks the gears: `C99` for an S50, `P99` for an S50 Pro, `T99` for an S30 or S30 Pro. Do not use P1: for our own telescope `refit.py` cuts the sessions in another way.

   ```
   python3 research/rules/gear-wave/wave.py results unit1 C99
   ```

The rule's period and the session column come from two searches. For one and the same session the two can differ by up to about 2 s. Single sessions can lie much further apart from each other and from the period of all together.
