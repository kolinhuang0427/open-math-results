# check-2 Report: `borchert-1999-ep-no-complete-oracle`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T00:10Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/cs_9907041/main.tex` (`arXiv:cs/9907041v1`)

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `TARGET.md` ll. 13–15 matches `main.tex` §5 (`\section{Open Questions}`), ll. 2062–2064 word-for-word.
- **Definition match:** `main.tex` l. 869–870 defines `\naturalnumber = {0,1,2,3,...}`, and §2 ll. 931–939 defines `EP` with `#acc_N(x) = 0` for `x ∉ L` and `#acc_N(x) ∈ {2^i : i ∈ N}` for `x ∈ L`. This matches `EP_{<=2}^A` in `PROOF.md` (`S_2 = {2^r : r >= 0}`).
- **Scope note for Pro audit:** The source poses the question unconditionally ("Also, does EP, in contrast to most promise classes, have complete sets? We conjecture that EP lacks complete sets (of course, if EP equals NP then EP has complete sets)."). `PROOF.md` proves a *relativized* result: a single recursive oracle `A` relative to which `EP^A` (and every `EP_{<=B}^A`, `EP_k^A` for `k>=2`, `UP^A`, and `FewP^A`) lacks `<=_m^{p,A}`-, `<=_{ctt}^{p,A}`-, and `<=_{dtt}^{p,A}`-complete sets (no `<=_T^{p,A}` claim, and unrelativized remains open because `EP = NP` gives complete sets). This mirrors the repo's precedent `borchert-1999-ep-union-oracle` (adjacent question in ll. 2066–2068).

## 2. Independent Exact Verifier
- **Script:** `targets/borchert-1999-ep-no-complete-oracle/notes/check-2-verify.py` (written from scratch without reading `verify.py`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/borchert-1999-ep-no-complete-oracle/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - `<b, i, mu>` pairing bijection on `1..930` and uniqueness of `2^a * 3^j` tower exponents.
  - Polynomial clock dominance, Bertrand bound `p(1,q) <= 2q` (`q=2..199`), and exact integer stage-size inequalities for both `mu=0` (CTT) and `mu=1` (DTT) across `p in {2,3,5,7,11,13,17,101}`, `q=1..24`.
  - Lemma 1 (Fermat mod-`p` degree bound) on adaptive/repeated-query/negative-query/base-oracle/multi-path nondeterministic query trees for `(p,q) in {(2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(5,1)}`, including exact Mobius verification of `deg(c) <= q` and `deg(OR_m) = m`, plus `|I| = (p-1)q` sharpness instances.
  - End-to-end Stage `k` simulations (Cases 1, 2, 3; `mu=0,1`; `t=0` edge cases; `EP`, `EP_{<=3}`, `FewP` promise violations).

## 3. Author's `verify.py` & Repo Hygiene
- `.venv/bin/python -B -W error -u targets/borchert-1999-ep-no-complete-oracle/verify.py`: exit `0`, prints `ALL CHECKS PASSED.`
- **Minor cleanliness flags (owner `scout-4`):**
  - `verify.py` l. 140 uses float division + `math.ceil(u / (2 * q - 1))`, and l. 93 uses `rng.random() < 0.7` (sampling only); replace l. 140 with pure integer arithmetic and end output with `PASS`.
  - Top-level `AUDIT.md` already exists from a scout self-audit; blind auditor should ignore and overwrite it.
