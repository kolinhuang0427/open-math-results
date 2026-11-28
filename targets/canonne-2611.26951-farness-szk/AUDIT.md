# Blind Pro Audit — `canonne-2611.26951-farness-szk` (Pass 2 — PASS)

- **Auditor:** `audit-3` (blind Pro audit; never read `verify.py` or non-`check-check-1` scratch notes; `verify.py` hashed via `md5` command only)
- **Target:** `targets/canonne-2611.26951-farness-szk/` (`arXiv:2611.26951v1` [`cs.CC`], Section 5.2, `sec-farness.tex` L164–168, **Open Problem 4** & **Theorem 5.2**)
- **Audit Date (UTC):** `2026-11-28T15:04Z`
- **Verdict:** **PASS** (Pass-2 blind delta re-audit PASS — all Pass-1 defects & polish items resolved with zero regressions)
- **Charter Publication Label:** `written proof, internally audited`

## 1. Audited Files & Exact MD5 Fingerprints (Pass 2)

| File | MD5 |
|---|---|
| `targets/canonne-2611.26951-farness-szk/TARGET.md` | `c25f789887bf543b70a4ef741c5d52e5` |
| `targets/canonne-2611.26951-farness-szk/PROOF.md` | `2a9c96677b4ead973c3349fc20503091` |
| `targets/canonne-2611.26951-farness-szk/verify.py` *(hashed only; unread)* | `2d2f23508a5a22f0b6bf4bc924c44523` |
| `targets/canonne-2611.26951-farness-szk/notes/check-check-1.md` | `ff91423566f90062ab51be5914c8cbd5` |
| `targets/canonne-2611.26951-farness-szk/notes/check-check-1.py` | `c844bed5fa61660e21b2b58c4baf892d` |

## 2. Primary Source, Metadata, and Compiled Numbering Audit (PASS)

Verified directly against `tools/.arxiv_cache/eprint/2611.26951.src` (`main.tex`, `ccanonne.sty`, `sec-preliminaries.tex`, `sec-nonuniformity.tex`, `sec-farness.tex`, `sec-appendix.tex`) and live arXiv API:

- **Metadata:** `arXiv:2611.26951v1` (`2026-11-20T01:04:11Z`, sole version, sole subject `cs.CC`). Authors (`main.tex` L16–20): Clément Canonne, Sam Polgar, Aditya Vikram Singh, Sri Aravindan Thyagarajan, and Joy Qiping Yang (matches `TARGET.md` L3 verbatim).
- **Verbatim Quote (`TARGET.md` L14–16):** Matches `sec-farness.tex` L164–168 verbatim.
- **Compiled Numbering:** `Definitions 1.4, 1.6, 1.7` (`main.tex` L148–200), `Lemma 3.1` (`sec-preliminaries.tex` L10–20 & `sec-appendix.tex` L1–58), `Lemma 3.2` (`sec-preliminaries.tex` L23–29), `Theorem 4.1` (`sec-nonuniformity.tex` L2–10), `Theorem 5.2` (`sec-farness.tex` L64–72), `Algorithm 4` / `Lemma 5.3` (`sec-farness.tex` L75–100), and `Open Problem 4` (`sec-farness.tex` L165–168) all verified exact.

## 3. Pass-2 Delta Audit of All Pass-1 Defects & Polish Items (All Resolved)

1. **Defect 1 — Theorem 2 soundness bound (`PROOF.md` L114–116): RESOLVED.**
   - Replaced the invalid `(3/4)^k <= \varepsilon` bound with the exact per-round conditional Pearson–Neyman (`Lemma 3.2`) bound $\le \frac{1 + \epsilon_0}{2}$ (using fresh independent $(b_j, y^{(j)})$ conditioned on past round transcripts), multiplying across $k = \lceil \log_2(2/\varepsilon) \rceil$ sequential rounds with $\epsilon_0 = \frac{\varepsilon}{4k}$ to obtain $\left(\frac{1+\epsilon_0}{2}\right)^k = 2^{-k}(1 + \frac{\varepsilon}{4k})^k \le \frac{\varepsilon}{2} e^{\varepsilon/4} \le \frac{\varepsilon}{2} e^{1/4} < \varepsilon$ for all $\varepsilon \in (0, 1]$ (and $< 2^{-t}$ for $\varepsilon = 2^{-t}, k = t+1$).
   - Independently regression-tested in `notes/check-check-1.py` L434–444 in exact `Fraction` arithmetic across $\varepsilon \in \{1, 1/3, 3/7, 2^{-t}\}_{t=1}^{20}$.
2. **Defect 2 — Lemma 1 display equation macro (`PROOF.md` L48): RESOLVED.**
   - Replaced `\mathbf{q}quad` with `\qquad`; automated scan confirms zero corrupted macros and 100% standard MathJax/KaTeX LaTeX across `PROOF.md`.
3. **Minor Polish (`PROOF.md` L10, L109–110, L113): RESOLVED.**
   - `L10`: `($\le 2s$)` and UTF-8 `Scheffé` (`L10, L109–110`) cleanly formatted.
   - `L113`: explicitly explains signed inner differences via `BCH86` magnitude multiplication + XOR of sign bits and single-bit-per-party Barrington + Kilian $S_5$ `PSM` over the shared random tape.

## 4. End-to-End Verification Results

- **Independent Gate 1 Verifier:** `.venv/bin/python -u targets/canonne-2611.26951-farness-szk/notes/check-check-1.py`
  - **Exit Code:** `0`
  - **Output:** `ALL CHECKS PASSED.` (`Suites 0–3`: primary source & patches, Lemma 1 $\mathbb{F}_2$ matrix-rank `PSM` exhaustive $L = 1..4$ + blinding, Theorem 1 Sum-of-Logs exact comparator on flat/general/tiny-mass distributions + $\mathbf{p} = \mathbf{q}$ soundness, Theorem 2 3-stage Polarization identities + $2s\gamma$ / $2s\gamma n^s$ Lipschitz/Scheffé error + $2^{\ell m(L+1)}$ integer $\mathrm{NC}^1$ sign equivalence + exact `Fraction` soundness bound).
  - **AST Zero-Float Audit:** `floats=[]`, `fcalls=[]`; all `ast.Div` nodes are `pathlib.Path` joins (`L9, 10, 50`) or exact `Fraction` divisions (`L204, 232, 234, 316, 317, 324, 325, 403, 404, 442, 443`).
- **Core Theorems Verified Sound:**
  - **Lemma 1** (`L20–49`): Exact, perfectly private $O(L^2)$-bit $\mathbb{F}_2$ matrix-rank `PSM` for $L$-bit integer comparison.
  - **Theorem 1** (`L55–93`): Self-contained, efficient $2$-prover `MIP` for farness verification ($\delta_1 = 0 < \delta_2$, covering all flat and general distributions) achieving completeness $1 - \varepsilon$, soundness $\varepsilon$, $O(1)$ samples & $O(\log n)$ communication for constant $\varepsilon, \delta_2$ (matching `Theorem 5.2`), **$\varepsilon$-`HVSZK` (`Definition 1.6`)**, and **Perfect `HIPOZK` (`Definition 1.7`)** simultaneously.
  - **Theorem 2** (`L99–116`): Extension to all constants $0 \le \delta_1 < \delta_2^2 \le 1$ (matching the exact Polarization boundary of single-prover `Theorem 4.1`) with $O(1)$ samples, $\mathrm{polylog}(n)$ communication (resp. $\mathrm{poly}(t)$ samples / $\mathrm{poly}(t, \log n)$ communication for $\varepsilon(t) = 2^{-t}$), **$\varepsilon$-`HVSZK`**, and **Perfect `HIPOZK`**.

## 5. Honest Scope Note

This internal blind audit and finite exact-arithmetic verification confirm mathematical soundness of Lemma 1, Theorem 1 ($\delta_1 = 0 < \delta_2$, flat & general distributions), and Theorem 2 ($0 \le \delta_1 < \delta_2^2 \le 1$, general distributions) affirmatively resolving **Open Problem 4** of `arXiv:2611.26951v1` (`sec-farness.tex` L164–168). As noted in `PROOF.md` L12, extending `HVSZK` to the intermediate non-Polarization regime $\delta_2^2 \le \delta_1 < \delta_2$ remains open (even in the 1-prover setting of `Theorem 4.1`), and Theorem 2's communication is $\mathrm{polylog}(n)$ (whereas Theorem 1 matches `Theorem 5.2`'s $O(\log n)$ bits). Internal audit and finite exact verification are not external peer review or a formal proof-assistant mechanization.
