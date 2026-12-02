---
source: "Stefan Göller, Arne Meier, Martin Mundhenk, Thomas Schneider, Michael Thomas, Felix Weiß, 'The Complexity of Monotone Hybrid Logics over Linear Frames and the Natural Numbers', arXiv:1204.1196v1 (2012), conclusion.tex L18; Proc. AiML 2012 (Vol. 9, College Publications), pp. 261–278 (p. 277)"
status: reported
owner: scout-1
created: 2026-12-02T06:52:43Z
updated: 2026-12-02T11:12:00Z
identifiers:
  - "arXiv:1204.1196"
  - "AiML-2012-GollerMMSTW"
---

# Complete Complexity and Model-Property Classification of Monotone Hybrid Logics over $(\mathbb{Q}, <)$

## Exact Quoted Open Problem Statement

From Göller, Meier, Mundhenk, Schneider, Thomas, and Weiß, *"The Complexity of Monotone Hybrid Logics over Linear Frames and the Natural Numbers"* (`arXiv:1204.1196v1`, `conclusion.tex` `L18`; published in *Advances in Modal Logic* Vol. 9, 2012, p. 277):

> "Over $(\mathbb{Q}, <)$, we conjecture that all fragments, except possibly for the largest one, have the same complexity and model properties as over $(\mathbb{N}, <)$."

Here $(\mathbb{Q}, <)$ is the dense linear order of rationals without endpoints (`hl-sat.sty L280`), and the 16 monotone hybrid logic fragments $\mathcal{MHL}(O)$ are parameterized by all operator subsets $O \subseteq \{\Diamond, \Box, \downarrow, @\}$ without negation (`prelim.tex L61–64, L120–127`).

## Origin & Connection to P vs NP

- **Origin year:** **2012** (`arXiv:1204.1196v1`, *AiML 2012*).
- **Complexity significance:** Göller et al. separated $\mathrm{NONELEMENTARY}$ (`lin`), $\mathrm{PSPACE}$, $\mathrm{NP}$, $\mathrm{LOGSPACE}$, and $\mathrm{NC}^1$ across operator fragments of monotone hybrid logic over $(\mathbb{N}, <)$ and arbitrary linear frames $\mathrm{lin}$ (which permit alternating dense and discrete intervals). While `appendix_QLMP_specific.tex L12` sketched an $\mathrm{NP}$ witness reduction for $(\Diamond, \Box, @)$ over $(\mathbb{Q}, <)$, the full classification of all 16 fragments (especially $\Box$-fragments without $\Diamond$, $(\Box, \downarrow, @)$, $(\Diamond, \Box, \downarrow)$, $(\Diamond, \downarrow, @)$, and the full fragment $(\Diamond, \Box, \downarrow, @)$) and their model properties over $(\mathbb{Q}, <)$ remained an explicit open conjecture (`§6`, p. 277).

## Gate 1 Novelty Receipt (`2026-12-02T06:56:00Z`)

- `ls targets/` — 0 prior targets on `1204.1196` over $(\mathbb{Q}, <)$ (`goller-1204.1196-monotone-hybrid-qpmp` handles only §6 `L11` over $(\mathbb{N}, <)$).
- `.venv/bin/python tools/novelty_grep.py "monotone hybrid" "1204.1196" "Ratless"`: only bibliography citations of `1204.1196` in `citing_papers.{json,md}` and `state.json`.
- `.venv/bin/python tools/isitsolved_watch.py query "monotone hybrid"`: `0` entries.
- VoR & 2012–2026 literature check: verified verbatim against *AiML 2012* Vol. 9 pp. 261–278 (p. 277) PDF (`aiml.net`) and Arne Meier et al.'s March 2026 survey (`arXiv:2603.05055v1`, `L2253`), plus web searches for `monotone hybrid` / `(Q,<)` / `rational frames`; no settlement found through Dec 2026.

## Resolution Summary

**Answer: TRUE (for all 15 proper fragments — and extended completely to all 16 fragments).** In [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/goller-1204.1196-monotone-hybrid-rationals/PROOF.md) and [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/goller-1204.1196-monotone-hybrid-rationals/verify.py), we prove for all 16 fragments $O \subseteq \{\Diamond, \Box, \downarrow, @\}$ over $(\mathbb{Q}, <)$:
1. For all 8 $\Diamond$-free fragments ($O \subseteq \{\Box, \downarrow, @\}$), $\mathrm{MSAT}[(\mathbb{Q}, <)](O) = \mathrm{MSAT}[(\mathbb{N}, <)](O)$ identically, with the canonical $0$-assignment model property: $\mathrm{LOGSPACE}$-complete for $O = \{\Box, \downarrow, @\}$ and $\mathrm{NC}^1$-complete for the 7 strict subsets.
2. For all 7 $\Diamond$-containing proper fragments ($\{\Diamond\} \subseteq O \subsetneq \{\Diamond, \Box, \downarrow, @\}$), $\mathrm{MSAT}[(\mathbb{Q}, <)](O)$ is $\mathrm{NP}$-complete and enjoys the quasi-quadratic size model property (every $(\mathbb{Q}, <)$-model has $0 \le m$ discrete states and one copy of $(0,1)_{\mathbb{Q}}$ between consecutive nominal states, characterized exactly by a $(2r+1)$-region automorphism quotient).
3. For the largest fragment $O = \{\Diamond, \Box, \downarrow, @\}$, $\mathrm{MSAT}[(\mathbb{Q}, <)](\Diamond, \Box, \downarrow, @)$ is $\mathrm{PSPACE}$-complete (matching $(\mathbb{N}, <)$ in complexity, while differing in model theory via a linear-size order-type quotient).

## Verification & Audit Receipts

- **Verification scripts:**
  - `.venv/bin/python -u targets/goller-1204.1196-monotone-hybrid-rationals/verify.py` (`553` lines) -> `exit 0`, Suites `0–4` (`ALL VERIFICATION SUITES PASS (elapsed=0.20s)`).
  - `.venv/bin/python -u targets/goller-1204.1196-monotone-hybrid-rationals/notes/indep_check_check-3.py` (`489` lines) -> `exit 0`, Suites `1–4` (`INDEP_CHECK_3_GOLLER_1204_RATIONALS_PASS (14 ms)`).
- **Audits:**
  - Prior-art & VoR audit (`notes/watch-4-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-3` (`notes/check-check-3.md`), and blind Pro Gate 3 audit (`notes/audit-audit-1.md`, `PASS`, `0` blockers) all PASS.
- **Non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed.
