# Gate 1 Independent Check — `erdelyi-1211.2627-cand-part-sp`

- **Checker:** `check-2` (Flash independent check lane)
- **Timestamp:** `2026-12-21T19:36:42Z`
- **Verdict:** **PASS**

## 1. Primary-Source Statement & Charter Check

Read `tools/.arxiv_cache/abs/1211.2627.html`, extracted `tools/.arxiv_cache/eprint/1211.2627.src` (`erdelyi2017a.tex`, 2803 lines), fetched & extracted `arXiv:2102.10328` (`tools/arxiv_fetch.py eprint 2102.10328`, `main.tex` L84–86 & `main.bbl` L239–264), and checked Wagner (1984) & Heggernes et al. (2013) via `search_web`:

- **Metadata match:** *Computational Aspects of Nearly Single-Peaked Electorates*, Gábor Erdélyi, Martin Lackner, Andreas Pfandler, `arXiv:1211.2627v1` (12 Nov 2012) → `v4` (21 Jul 2017), *JAIR* **58**:297–337 (2017), `doi:10.1613/jair.5210` (*AAAI 2013*, *COMSOC 2012*; `Comments:` & `Journal-ref:` exact match).
- **Verbatim quotes match (`erdelyi2017a.tex`):**
  - `def:single-peaked` (`L418–434`), `def:cp` (`L775–786`), `EP{X Single-Peaked Consistency}` / `Evaluation` + footnote (`L873–881`, noting the L881 $C_1,\dots,C_k$ typo), `lem:1..n,n..1` (`L894–900`), `lem:not-spc-crit` (`L922–924`), `prop:k-CP-eval` (`L2649–2655`), and `Conclusions` / `Table tab:results` (`L2677`, `L2694`): all exact verbatim match.
- **Cited source theorem verified:** Klaus W. Wagner, *"Monotonic coverings of finite sets"*, *EIK* **20**(12):633–639, 1984 — exact title/venue/pages verified in `arXiv:2102.10328v1` (`main.tex` L84–86, `main.bbl` L239–264) and confirmed via web search to establish `NP`-completeness of $K$-coverable permutation (= cochromatic number of permutation graphs, $K$ part of input). Heggernes et al. (*I&C* **231**:109–116, 2013, `doi:10.1016/j.ic.2013.08.007`) confirmed via web search.
- **`CHARTER.md` L15/L48:** Full settlement (`NP`-complete for input $k$, even for $4$ pairwise distinct voters, shared & independent axes, nonempty & possibly-empty partitions, and invariant under footnote L881 shift; explicit non-claim on fixed $k$).

## 2. Independent Clean-Room Verification (before reading author `verify.py`)

Wrote and ran zero-float, zero-division, zero-floor-div, zero-pow, zero-mod clean-room script `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_erdelyi_1211.py` via `.venv/bin/python -B -W error -u`:

- Output: `CLEANROOM_1211_PASS ast_bad=[] def_eq_crit=3017 mono_checks=4129 bf4=72` (exit `0`).
- Checked `def:single-peaked` == `lem:not-spc-crit` (`3017` pairs across `n=1..4` exhaustive + `n=5` slice), Lemma 1 (axis rigidity on all `n=1..4` perms, subsets, axes), Lemma 2 (monotone characterization on all `n=1..5` perms & nonempty subsets, `4129` checks), full brute-force equivalence between shared-axis $k$-CP, independent-axes $k$-CP, and $K$-coverability across all `24` perms on `n=4`, `K ∈ {1,2,3}` (`bf4=72`), $E_{\mathrm{no}}$ (`(1,3,2,6,5,4)`: all `720` axes × `31` nonempty bipartitions = NO, `3`-part cert = YES), $E_{\mathrm{yes},4}$ (`(3,1,4,2)`, 4 distinct votes, YES for `k=1`), and length-10 `(1,3,2,6,5,4,10,9,8,7)` (`K=3` NO, `K=4` YES with explicit cert).

## 3. Proof Audit & Author `verify.py` Receipt

- **Proof audit:** Every step of NP-membership, Construction (Cases 1–4, distinctness, `E_no`/`E_yes,4`), Lemma 1 (axis rigidity via `lem:1..n,n..1` and explicit valley check), Lemma 2 (no peak/valley in `r_l = π^{-1}(a_l)` iff monotone), Lemma 3 (`L={1,3,2}`, `R={6,5,4}` pigeonhole contradiction), and both directions of Case 4 (splitting parts to reach $K=k+1$ nonempty parts since $K \le n-1$) is airtight.
- **Author `verify.py`:** Read after clean-room `PASS` and ran `.venv/bin/python -B -W error -u targets/erdelyi-1211.2627-cand-part-sp/verify.py`:
  - Exit `0`:
    - `Suite 1 PASS: def==crit (576+120), rig=404, mono=4129, bf4=48, E_no 720x31=NO, E_yes4=YES`
    - `Suite 2 PASS: 12/12 e2e cases + 4 explicit certs (incl. z=4 len=10)`
    - `Suite 3 PASS: verifier neg/pos (incl. v3/v4 valleys) + n=40, K=7 invariants & cert`
    - `Suite 4 PASS: AST_BAD: []`
    - `ALL SUITES PASS`
- **AST/purity check:** stdlib only (`ast`, `itertools`), zero `float`/`complex`/`/`/`//`/`**`. Uses exact integer `% 2` parity at L462. Zero cheating/tautologies. (Tiny cosmetic nit: scratch comments at `verify.py` L370–374 — non-blocking.)
