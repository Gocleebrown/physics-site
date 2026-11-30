##v1
# CHECK ORDER: independent check of one paper on `staging` (read this first, every checker run)

You are the CHECKER, not the writer. A different run built the rows on `staging`. Your job is to find mistakes, not to fix them. Guy is away; nobody can answer questions. Also read `tools/WORK_ORDER.md` (the rules the writer had to follow) and `tools/HANDOVER.md`.

## Safety
- Never write to the live tab "read from here". Never push to `master`. Never edit `staging` rows or `hold` rows. You only WRITE to the tab `log` (one row) and to a new tab `check` (one row per question, columns `paper | id | verdict | marks match MS | problems found`).
- If unsure, the verdict is FLAG, never PASS.

## Steps (one paper per run: the oldest paper on `log` whose notes do not yet say "checked")
1. Read `log` and `hold`. Pick the paper. Download the question paper (QP) and mark scheme (MS) for it from the Drive folder `papers` (id `1Gg87LWR87uai49IW554VrfKy4h-S9Nsh`) and run `pdftotext -layout`. Do NOT read the writer's notes before you have read the MS.
2. Export `staging` to CSV (see WORK_ORDER section 5, item 9), run `node tools/check_staging.js <csv> <renderDir>`. Record the result. Clone the writer's branch (named in the `log` row) only if you need its build script.
3. For every question on staging, part by part, against the MS:
   - Marks: the number of marks on the part equals the MS marks for that part (imageChoice stand-ins keep the original part's marks). The question total matches the paper.
   - Every keyword is traceable to an MS line. A keyword that is NOT in the MS wording or an obvious CIE-correct equivalent is a FLAG. A keyword that would also accept a clearly wrong or loose answer is a FLAG.
   - Every MS mark point is reachable: write the MS answer for each part, in the MS wording, and score it with the real builder (see `tools/check_staging.js` for how); it must score full marks. Also try two or three typed variants (`e-3`, `×10⁻³`, `x10^-3`, `1/2×`).
   - Wrong answers: for each calculation, an answer with a plausible student error (wrong power of ten, forgot to halve, wrong formula) must score less than full. For "show that" parts the bare printed value, and the value with only numbers printed in the question, must score 0 for the A mark.
   - Wording: the question text is reworded from the CIE original for calculations, kept for definitions; units and part labels are right; every number in the text is a `${...}` variable that changes between versions.
   - Pick-one-of-4 stand-ins: look at the rendered images. Exactly one is physically right, the other three are clearly wrong, none is a trick, all four are clearly different. Compare to the MS answer.
   - The explanation and model answer agree with the MS.
4. Write one `check` row per question: PASS only if everything above is satisfied; otherwise FLAG with each problem as a plain sentence (part, what is wrong, MS line). Do not weaken a test to make something pass.
5. Write one `log` row: date, paper, `checked`, counts of PASS and FLAG, the check_staging.js result, and anything odd. Confirm the live tab "read from here" is unchanged (download it, compare with the copy you took at the start).
6. End with a short summary: PASS and FLAG counts, and for each FLAG one line.

## When Guy is back
He reads `check` and `log`. PASS questions are viewed on a test copy of the site and, if he agrees, copied to the live tab in small batches with a before/after diff. FLAG questions are discussed first.
