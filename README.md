# KitabMilan

**Finding missing textbooks when delivery totals match**

Patram Innovision Hackathon by BharatGen. Theme: **Track 1: Paperwork on autopilot (BharatGen Playground, no code)**

- [Watch the demo video](https://satyamsanu-max.github.io/kitabmilan/video.html) (1 min 36 s, AI voices)
- [Try the practice demo](https://satyamsanu-max.github.io/kitabmilan/)
- [Read the two-page report](KitabMilan-Report.pdf)
- [Download the full package](KitabMilan-Submission.zip)

![KitabMilan finds 20 short and 20 extra on packet T03](Screenshots/2-T03-shortage-and-route.jpg)

## The problem
A school expects 300 textbooks and counts 300 at delivery. Class 6 can still be 20 maths books short if Class 7 got 20 extra. KitabMilan helps a school stock keeper spot that before signing the receipt.

## How it works
1. Patram 1.5 reads the depot challan and the school receipt tally into tables. A third read looks for missing evidence.
2. A Check block with 20 rules compares the school, challan, session and every class, subject and medium in code.
3. It returns MATCH, REVIEW (recount) or RESCAN (get a clearer copy). A person handles every REVIEW and RESCAN.

## Run it
1. Sign in at https://playground.bharatgen.com/vision/studio/build
2. Select **Import** and choose `KitabMilan-v4.json`.
3. Upload one complete PDF from `Test/` and press **Run it live** (25 credits).
4. Read **Route** in "Compare both lists by book" and compare it with `Evaluation/Expected.csv`.
   - MATCH: every check passes
   - REVIEW: pauses at "Recount affected books"
   - RESCAN: pauses at "Request a clearer copy"
5. Record the route before you edit or approve anything. Press **Stop run** before loading the next PDF.
6. For the comparison method, import `Baseline.json` and repeat (5 credits).

`python evaluate.py` prints the score table from the recorded results. It does not call the model.

## Results on 20 synthetic packets
| | Baseline | KitabMilan |
|---|---|---|
| Correct decisions | 13/20 | 20/20 |
| Problem packets cleared in error | 3/12 | 0/12 |
| Clean packets cleared | 6/8 | 8/8 |
| Correct requests for a new copy | 0/4 | 4/4 |
| Correct on held-out layout C | 3/6 | 6/6 |

Both JSON files were frozen before scoring (`FROZEN.txt`). Hosted model output may vary between runs.

The first baseline response on T12 was slow and its text was not saved, so that case uses the second run.

## Files
- `KitabMilan-Report.pdf`: two-page write-up
- `Practice/`: 4 packets used while building
- `Test/`: 20 scored packets
- `Evaluation/`: expected routes, answer key, results, and raw output per run
- `KitabMilan-demo-v2.mp4`: demo video
- `Demo/index.html`: offline practice page. It uses local rules, not Patram.

## Limits
All forms are fictional, in English, with 2 to 4 book lines. At most two pages and 12 lines per page are supported. Different spellings of one subject go to REVIEW. The shortage figure is not meaningful on a RESCAN. On T17 every Patram reader missed a blank count, and only a code rule caught it. These results do not predict accuracy on phone photos or real records.
