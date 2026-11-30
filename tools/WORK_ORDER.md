##v3
# WORK ORDER: unattended paper work (read this first, every run)

Written 30 Nov 2026 for Guy Brown (Huanui College). Guy is away. Nobody is watching this run, so nobody can answer questions. The aim is to get through as many papers as possible **without ever putting a mistake on the live site**.

Read `tools/HANDOVER.md` in the repo (`Gocleebrown/physics-site`) as well. It holds the full rules and pipeline. Where this file is stricter, this file wins.

## 0. The one safety rule

**Never write to the live tab "read from here". Never push to `master`. Never change an existing row.**
All new work goes to the tab `staging`. Anything that does not fit goes to the tab `hold`. A one-line record of every run goes to the tab `log`. If a tab is missing, create it with the same 40 column headers as "read from here" (hold and log: see section 6).

If you are not 100% sure about anything, put it on `hold` with the reason. Holding is always correct. Guessing is never correct.

## 1. Where things are

- Sheet: `1mspkPndqlydcum52DiVx_oq0cbmV8F06igR8kISehTI`. Live tab "read from here". Tabs `staging`, `hold`, `log` for this work.
- Papers: Google Drive folder `papers` (id `1Gg87LWR87uai49IW554VrfKy4h-S9Nsh`). Files are named like `9702 Physics June 2024 Mark Scheme  22.pdf` and `... Question Paper  22.pdf`. Download with the Drive tool, then `pdftotext -layout`.
- Repo: `Gocleebrown/physics-site`. Clone it. Test tools are in `tools/` (`harness.js`, `build_test.js`). Run them from inside `tools/`.
- Progress list: tab `log`. Do papers in the order in section 7. Skip any paper already logged as done or held.

## 2. A paper is only started if BOTH PDFs are in the folder

You need the question paper and the mark scheme for the same session and variant. If either is missing, write one line to `log` ("missing QP/MS") and move on. Never build from memory or from the model answer alone.

## 3. What fits, and what does not

**Fits (build it):**
- Definitions, "state", "explain", conceptual written answers (keep the CIE wording).
- Calculations and "determine" questions where every number can be a random parameter.
- "Show that" parts, using the design in section 4.
- Pick-one-of-4 images (imageChoice) only if the 4 pictures can be drawn as clean SVG built in computed values, the way row 727/728 were done.
- Tables to fill in only if the table widget (HANDOVER section 5) handles them.

**Sketch / draw questions (agreed with Guy, 30 Nov 2026): build the pick-one-of-4 version** (imageChoice), the way row 727/728 was done. One correct picture and three plausible wrong ones, each drawn as SVG in computed values, with the marks of the original part. Say in the part text which graph/diagram to pick. Note in the `log` that it is a stand-in for a sketch. If you cannot draw four clean, clearly different options, hold the question.

**Does not fit, so put the whole question on `hold`:**
- Vector diagrams, ray diagrams and circuits the student must draw, where four clean pictures cannot be made.
- Reading values from a figure that cannot be redrawn from parameters.
- Practical or planning questions that need a figure or a table of results.
- Anything needing a new engine keyword or any change to `scripts/`.
- Anything where the mark scheme is ambiguous, or the QP and MS disagree, or a figure is missing.
- A question where you cannot make every mark in the MS reachable by a correct answer.

Hold the **whole question** (every part), not part of it, because one id is one whole question (HANDOVER Rule 8). Partial questions on staging are not allowed.

## 4. Rules that must be followed (all agreed with Guy)

1. Every keyword comes from a mark-scheme line. Derive keywords from the MS, never from the model answer. Accept CIE-correct answers only, not almost-correct ones.
2. Reword calculation questions from the CIE original. Keep definition/explain/conceptual wording.
3. Every number that can vary is a parameter. Every later part, keyword and explanation uses `${...}`, never a hard-coded paper number.
4. **"Show that" parts (the A mark must not be earnable by typing the printed value):**
   - A_keywords is a JSON list of lists (AND of ORs): `[[answer forms], [working evidence], ...]`.
   - The working evidence is the substitution or the unprinted constant or step the MS shows (for example `1.38e-23`, `9.81`, `2π`, a unit conversion `×10⁻³`, `½×T×v`).
   - Give each piece of evidence in every typed form a student might use: `e-3`, `×10⁻³`, `x10^-3`, `*10^-3`, `½×`, `1/2×`, `0.5×`, `/2`, either order of multiplication.
   - Where the MS says "not 1.67" or similar, use `maxsf:N:V` only if Guy has approved it for that kind of question (so far: absolute uncertainties). Otherwise hold.
5. Absolute-uncertainty answers: `maxsf:1:V` for the 1 s.f. rule (engine ##v10). Percentage uncertainties are not limited.
6. Count marks as `marks.cap || marks.length`.
7. No apostrophes inside JSON keyword cells. A cell starting with `+` or `=` needs a leading apostrophe. Write cells one at a time with `update_values`.
8. Part labels, units and figures follow HANDOVER sections 3 to 6.
9. Do not edit, tidy or "improve" any existing row on any tab, ever.

## 5. Tests every new question must pass before it goes on staging

Run the real builder (`tools/harness.js`, `genericBuilder`, `applyCieMarking`) on 200 random versions of each part:

1. The model answer scores full marks.
2. An answer written the way the mark scheme writes it scores full marks.
3. Two or three typed variants (`e-3`, `×10⁻³`, `x10^-3`, `1/2×`) score full marks.
4. A wrong answer scores nothing (or only the C mark where the working is right).
5. Blank, "Yes" and a sentence containing the printed answer score nothing.
6. For "show that": the bare printed number, the number plus other printed numbers, and working with the key step missing all score nothing.
7. The question builds with no "null", "undefined" or "NaN" anywhere in the text.
8. `build_test.js` reports no "model answer not full".

If any check fails and you cannot fix it by a clearly correct keyword change, put the question on `hold` with the failing check. Do not weaken a test to make it pass.

9. **Run `node tools/check_staging.js <staging.csv> <renderDir>`** on your finished staging rows (export the `staging` tab to CSV: copy it into a scratch spreadsheet with `copy_sheet_to_another_spreadsheet`, delete the default Sheet1, download the CSV with Drive `download_file_content`, then trash the scratch file). It must print "all checks passed". It builds 200 random versions of every question through the real builder and checks: no null/undefined/NaN, model answer scores full, blank and "Yes" score 0, the printed numbers alone score 0, imageChoice has 4 different options. Convert the SVGs it writes to PNG (`rsvg-convert`) and LOOK at them: the CORRECT one must be physically right and the other three clearly wrong.
10. **Keep your build script.** Put it in a branch named `build-<paper>` (for example `build-w25p24`) under `tools/rebuild/`, push the branch, and open a PR with the REST API (never merge it, never push to master). The checker and Guy need it to re-run your tests.

## 6. Tabs

- `staging`: same 40 columns as "read from here". Same row rules (Rule 8: one id per whole question, params and computed values on the partIndex-0 row).
- `hold`: columns `paper | id | question | reason | what Guy needs to decide`. One row per held question.
- `log`: columns `date | paper | built | held | tests passed | notes`. One row per run. Be honest about what was not finished.

## 7. Order and size of a run

- **One paper per run.** Stop after one paper, even if time is left. A mistake then stays small.
- Order (only papers with BOTH the question paper and mark scheme in the folder; papers already in the live sheet are skipped, check by paper and id): Nov 2025 p24; Nov 2025 p42, p43, p44; Jun 2025 p42, p43, p44. Older papers (2023, 2024) have mark schemes only so far; skip them until Guy adds the question papers. Guy may change this order; if a `log` row says "Guy: do X next", do that first.
- New ids follow the recent style: `9702_w25_p24_q1` (series letter, year, paper, question). Paper column: `9702_w25_p24`. Level in column A as in neighbouring rows.
- Before starting, check which ids are already in "read from here" and on `staging`. Never create a duplicate id.

## 8. When you finish a run

1. Write the `log` row (include the branch name of your build script and the result of check_staging.js).
2. Re-read `staging` and confirm only the new rows were added and nothing in "read from here" changed (download the live tab, compare with the copy you took at the start).
3. End with a short summary: paper, how many questions built, how many held and why, anything odd (for example a bug in an existing row; report it, never fix it).

## 9. When Guy is back

He reads `log` and `hold`, looks at `staging` on a test copy of the site, and says which rows to move across. Only then are rows copied to "read from here", in small batches, with a before/after diff.
