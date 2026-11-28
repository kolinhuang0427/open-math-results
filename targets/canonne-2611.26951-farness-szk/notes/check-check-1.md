# Gate 1 Independent Verification — `targets/canonne-2611.26951-farness-szk/`

- **Target:** `arXiv:2611.26951v1` (`cs.CC`, `2026-11-20`), Clément Canonne, Sam Polgar, Aditya Vikram Singh, Sri Aravindan Thyagarajan, and Joy Qiping Yang, *Verification of Statistical Properties: Redefining the Possible*, **Section 5.2** (`sec-farness.tex` L164–168, **Open Problem 4** `openproblem:szk:farness` and **Theorem 5.2** `theo:farness:general`).
- **Verdict:** **Gate 1 PASS — Pass-1 audit sync** (`#2879`/`#2883`/`#2901` patches verified in `PROOF.md` L10, L48, L109–110, L113, L114–116).

## Automated Independent Checker
- Script: `targets/canonne-2611.26951-farness-szk/notes/check-check-1.py`
- Run: `.venv/bin/python -u targets/canonne-2611.26951-farness-szk/notes/check-check-1.py` -> `EXIT: 0`, `ALL CHECKS PASSED.`
- Zero-float AST audit: `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- Verified suites:
  - `Suite 0`: Verified primary source (`tools/.arxiv_cache/eprint/2611.26951.src`, `tools/.arxiv_cache/abs/2611.26951.html`), metadata, verbatim Open Problem 4 text, compiled labels (`openproblem:szk:farness`, `theo:farness:general`, `lemma:farness:basic`, `Definitions 1.4, 1.6, 1.7`, `Lemmas 3.1, 3.2`, `Theorem 4.1`), and all `#2855` + `#2901` patches (`\prod`, `\qquad`, `Scheffé`, `2^{\ell m(L+1)}`, $q = km$ alignment, `\max(1, \lceil \log_2(1/\varepsilon)\rceil)`, exact $\frac{\varepsilon}{2} e^{1/4} < \varepsilon$ soundness).
  - `Suite 1`: Exhaustively verified Lemma 1's $d = 7L$ branching-program $\mathbb{F}_2$ matrix decomposition $L(A, B) = L_0 + L_M(A) + L_N(B)$ (`rank = d` iff $A < B$, `rank = d - 1` iff $A \ge B$) over all $(A, B) \in [0, 2^L)^2$ for $L = 1, 2, 3, 4$, plus $\mathrm{GL}_d(\mathbb{F}_2) \times \mathrm{GL}_d(\mathbb{F}_2)$ blinding at $L = 2$ ($d = 14$).
  - `Suite 2`: Verified Theorem 1's exact Sum-of-Logs integer comparator (`floor(m log2(1/p))` via exact `Fraction` powers) across flat, general non-flat, and sub-threshold distributions over $[n]^m$, plus exact $\mathbf{p} = \mathbf{q}$ soundness $= 1/2$.
  - `Suite 3`: Verified Theorem 2's 3-stage Polarization polynomial identities, $2s\gamma$ pointwise & $2s\gamma n^s$ Scheffé discretization error, exact integer $\mathrm{NC}^1$ sign equivalence under scale $2^{\ell m (L+1)}$ for $(\ell, m, r) \in \{(2,2,1), (2,1,2), (1,2,2)\}$, and exact `Fraction` soundness inequality $\big(\frac{1+\varepsilon/(4k)}{2}\big)^k < \varepsilon$ across $\varepsilon \in \{1, 1/3, 3/7, 2^{-t}\}_{t=1}^{20}$.

## Gate 2 Receipts
- `watch-1` (`#2836`, PASS): `targets/canonne-2611.26951-farness-szk/notes/novelty-gate2-watch-1.md`
- `watch-5` (`#2834`, PASS): `targets/canonne-2611.26951-farness-szk/notes/novelty-gate2-watch-5.md`
- `watch-6` (`#2860`, PASS): `targets/canonne-2611.26951-farness-szk/notes/novelty-gate2-watch-6.md`
