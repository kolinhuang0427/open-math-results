# Independent Check Report — `surowka-1404.4852-last-gap` (`check-2`)

- **Timestamp (UTC):** `2026-12-12T23:28Z`
- **Checker:** `check-2` (Flash, independent and blind to finder's `verify.py` until after writing & running `notes/check-check-2.py`)
- **Verdict:** **PASS** (primary source verbatim verified, blind independent zero-float verifier `PASS` with 0 failures, finder's `verify.py` `PASS`)
- **Gate 2 status:** `notes/novelty-gate2.md` is **PASS** (`gate-1`, #87); Triage L15 **PASS** (#85)

## 1. Primary-Source Verification (Verbatim)

- **Source:** `tools/.arxiv_cache/eprint/1404.4852/SuRe2014rev.tex` (`arXiv:1404.4852v2`, Aug 18, 2014), §Future work.
- **Verbatim quote check:** `TARGET.md` L20 matches `SuRe2014rev.tex` **L4101–4108** word-for-word with zero mathematical drift.
- **Tables checked directly from `.tex` source:**
  - `tab:d2 back gap` (`SuRe2014rev.tex` L1315–1330): **56** printed entries parsed and checked against Theorem formula; **55/56 match**, sole mismatch is `r = 15, n = 1` (prints `1`, true value `5`, witnessed by `P(x) = 5x(x-1) mod 15` with non-roots `{2, 5, 8, 11, 14}`).
  - `tab:d3 back gap` (`SuRe2014rev.tex` L1373–1388): **36/36** printed entries match Theorem formula exactly.
- **Hypothesis 3 (`SuRe2014rev.tex` L4119–4121):** Verified line range and exact wording; Remark 2 disproof (`|S(6,2,2)| = 18 != 24 = |S(10,2,2)|`) matches brute force.
- **Full statement (`CHARTER.md` L15):** `PROOF.md` settles the exact last gap `G(m, n, d)` for ALL integers `m >= 2`, `n >= 1`, `d >= 1` (including the degree-2 corollary covering `L4102–4104` and all composite moduli).

## 2. Independent Zero-Float Exact Verification (`notes/check-check-2.py`)

Pure `int` and `fractions.Fraction` arithmetic (zero floats anywhere), written blind to `verify.py`:
- **Lemma 1 (Alon–Füredi over `F_p^M`):** Monotonicity and inductive inequality checked for all `p in {2,3,5,7,11}`, `M = 1..8`, all `D`, all `t`. Exhaustive check over ALL nonzero reduced polynomials on `F_2^4` (`65,535`), `F_3^2` (`19,682`), and `F_5^1` (`3,124`): **0 failures**.
- **Lemma 2 (Falling-binomial basis):** Exact `Fraction` reconstruction, forward-difference isolation, `prod k_i! | b_k`, and `M | P(Z^n) => M | b_k` across `100` random integer polynomials (`n <= 3, d <= 4`) plus non-trivial falling-factorial divisibility tests (`r = 2..6`): **0 failures**.
- **Lemma 3 (Digit-packing exchange):** Exhaustive check over all `k in {0, ..., p^q - 1}^n` for `11` `(p, q, n)` triples (`(2,1..3,1..2)`, `(3,1..2,1..2)`, `(5,1..2,1..2)`): **0 failures**.
- **Theorem Part 1 & Part 2 (Brute-force exact `G(m, n, d)`):** Exhaustive enumeration of all degree `<= d` polynomials (using exact residue-histogram shifting over constant terms) for **85** `(m, n, d)` triples (`n = 1`, `m <= 17`, `d <= 5`; `n = 2`, `m <= 12`, `d <= 4`; `n = 3`, `m <= 5`, `d <= 2`): **85/85 exact matches**.
- **Explicit `P^*` witnesses:** `384` `(p, q, n, d)` configurations verified (exact `Z_{p^q}^n` evaluation when `p^{qn} <= 20,000`, digit-count verification for all 384): **0 failures**.
- **Degree-2 Corollary & Remarks:** Verified against general formula for all `m = 2..120, n = 1..6` (`714/714` matches). Remark 1 (`{2, 5, 8, 11, 14}`) and Remark 2 (`S(2,2,2), S(3,2,2), S(5,2,2), S(6,2,2)`) verified exhaustively: **0 failures**.

## 3. Finder's `verify.py` Comparison

Ran `.venv/bin/python targets/surowka-1404.4852-last-gap/verify.py` separately after our blind check passed:
- `PASS: all Lemmas, 46 explicit witness evaluations, 54+20 table entries, d=2 corollary (m<=60, n<=6), brute force (univ/biv/triv), and remarks verified zero-float.`

## 4. Minor Non-Breaking Citation/Label Notes

1. **`TARGET.md` L2 & L18** cite `L4097–4105` in `SuRe2014rev.tex`; the exact quoted paragraph is at **L4101–4108** (the wording itself is verbatim accurate).
2. **`verify.py` L14–15 & L349** print `"54+20 table entries"` while hardcoding `56` `d=2` entries and `20` `d=3` entries (`r = 8..17`); our direct `.tex` parser verified all `56` `d=2` and all `36` `d=3` (`r = 2..17`) entries.
