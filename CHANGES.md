# Sylvester's cubic: changes from the uploaded draft (pp. 5–7)

Split out of the combined "Three historical problems" draft on 16 Dec 2026 as a standalone note.

## Split
- New title "The first failures of Sylvester's 1879 cubic-form prediction", an abstract, and numbered sections 1–3. Section 1 renamed "Sylvester's observation" so it doesn't repeat the title.
- Per-page grey notes merged into one Notes section and a numbered reference list. Added "No assertion is made that these are the earliest proofs" and "not peer reviewed", matching the other notes.
- "Page 5/6" references now point to Sections 1/2.

## Fixes from the review (also in the combined draft)
- "At most one prime above p can divide x − θy … and one must since p | N(x − θy)".
- Field facts noted as checked in PARI/GP, class number certified; unconditional Thue solver gives the same failures.
- Euler identity x F_x + y F_y = 3F written out in the local argument.
- After the uniform bound: k = 1 is Stewart–Xiao, the content is uniformity in k, far from sharp for fixed k ≥ 2. "z log k/B + log k = o(z)" made explicit.

## For you to confirm
- Sylvester's footnote (557, 593, 53²) and the Selmer section 8.1 numbering (sources not reachable here).
- Reference titles for Selmer and Stewart–Xiao were filled in from the citations; worth a glance.
- verify_sylvester.py and Sylvester_1879.md are cited from your bundle, which was not uploaded.

## scripts/
sylvester.py (class number, units, θ^72 = 1 mod M, 26 certificate counts), cert_sanity.py, sylvester2.py (PARI thue: failures among eligible primes ≤ 1000), local.py (local solvability), with outputs.

## Layout and author block (16 Dec 2026, after first Zenodo release)
- Author line added under the title: Nicholas Perry, ORCID 0009-0006-4412-4445 (linked), Independent researcher, Council Bluffs, Iowa. PDF metadata now names the author and title.
- Layout changed from the uploaded draft's style to the style of the earlier published notes: navy sans-serif title and numbered sections, theorem statements in shaded boxes, "Research draft" running header, author name in the footer.
- The footer "Independent draft · Historical priority unverified" and the closing "not been peer reviewed" sentence are replaced by the standard line "Prepared with AI assistance in the research, writing and code. Independent review is pending."
- No mathematical content changed.
