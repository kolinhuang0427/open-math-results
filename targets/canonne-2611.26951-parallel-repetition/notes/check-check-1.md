# Gate 1 Independent Verification — `targets/canonne-2611.26951-parallel-repetition/`

- **Target:** `arXiv:2611.26951v1` (`cs.CC`, `2026-11-20`), Clément Canonne, Sam Polgar, Aditya Vikram Singh, Sri Aravindan Thyagarajan, and Joy Qiping Yang, *Verification of Statistical Properties: Redefining the Possible*, **Section 6** (`sec-repetition.tex` L1–19, `theo:sequential:repetition:mip`, **Open Problem 6**).
- **Verdict:** **Gate 1 PASS** (both `#2704` numbering and `Algorithm 4` completeness patches verified).

## Automated Independent Checker
- Script: `targets/canonne-2611.26951-parallel-repetition/notes/check-check-1.py`
- Run: `.venv/bin/python -u targets/canonne-2611.26951-parallel-repetition/notes/check-check-1.py` -> `EXIT: 0`, `ALL CHECKS PASSED.`
- Zero-float AST audit: `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- Verified suites:
  - `Suite 0`: Verified primary source (`tools/.arxiv_cache/eprint/2611.26951.src` and `tools/.arxiv_cache/abs/2611.26951.html`), verbatim Theorem 6.1 & Open Problem 6 text, compiled numbering under `ccanonne.sty` (`Definitions 1.3, 1.4, 1.6`, `Lemma 3.1`, `Theorem 4.1`, `Algorithm 4`, `Theorem 6.1`, `Open Problem 6`), and both `TARGET.md`/`PROOF.md` patches (`Definitions 1.3, 1.4, 1.6` and `Lemma 5.3` `c >= 9/16`).
  - `Suite 1`: Verified Remark 1 threshold slip `(1 + \Delta_c - \Delta_s)/2` (`13/24 < 2/3` at `c=3/4, s=2/3`, failing whenever `\Delta_c < 3\Delta_s`) and corrected midpoint `(1 + \Delta_c + \Delta_s)/2 = 17/24`.
  - `Suite 2`: Verified Lemma 1 exact backward-induction identity $V_k(\vec{h}_t) = \prod_{i=1}^k V_1(h_{i,t})$ at every node of a non-uniform 2-round (4-half-round) IP game ($k=1,2,3$, $s = 2/3$) and checked correlated cheating strategies on 1-round `Algorithm 1` ($s = 2/3$).
  - `Suite 3`: Verified Lemma 2 polynomial expansion $(1+\alpha)^{\sum w_i} = \sum_S \alpha^{|S|}\prod_{i\in S} w_i$ over $\{0,1\}^m$ ($m \le 6$), Pinsker second-derivative identity $f''(x) = \frac{(2x-1)^2}{x(1-x)} \ge 0$, $e > 2$ (`1957/720`), and Theorem 1 threshold parameters $m = \lceil 2t / (\Delta_c - \Delta_s)^2 \rceil$.
  - `Suite 4`: Verified Proposition 3's 2-prover MIP counterexample (`omega(G) = 1/2` over all 256 deterministic strategy pairs, `omega(G^{\otimes 2}) = 1/2`, combined `theta = 1/4` protocol with `s = 1/2`, `c_min = 9/16`, and `2`-copy `AND` $= 25/64 > 1/4$).

## Gate 2 Receipts
- `watch-1` (`#2692`, PASS): `targets/canonne-2611.26951-parallel-repetition/notes/novelty-gate2-watch-1.md`
- `watch-5` (`#2689`, PASS): `targets/canonne-2611.26951-parallel-repetition/notes/novelty-gate2-watch-5.md`
- `watch-6` (`#2691`, PASS): `targets/canonne-2611.26951-parallel-repetition/notes/novelty-gate2-watch-6.md`
