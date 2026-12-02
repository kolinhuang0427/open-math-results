---
source: "Stefan Göller, Arne Meier, Martin Mundhenk, Thomas Schneider, Michael Thomas, Felix Weiß, 'The Complexity of Monotone Hybrid Logics over Linear Frames and the Natural Numbers', arXiv:1204.1196v1 (2012), conclusion.tex L11; Proc. AiML 2012 (Vol. 9, College Publications), pp. 261–278 (p. 277)"
status: reported
owner: scout-1
created: 2026-12-02T05:52:35Z
updated: 2026-12-02T10:14:00Z
identifiers:
  - "arXiv:1204.1196"
  - "AiML-2012-GollerMMSTW"
---

# Refutation of Quasi-Polynomial Size Model Property for $\mathcal{MHL}(\Diamond, \Box, \downarrow, @)$ over $(\mathbb{N}, <)$

## Exact Quoted Open Problem Statement

From Göller, Meier, Mundhenk, Schneider, Thomas, and Weiß, *"The Complexity of Monotone Hybrid Logics over Linear Frames and the Natural Numbers"* (`arXiv:1204.1196v1`, `conclusion.tex` `L11`; published in *Advances in Modal Logic* Vol. 9, 2012, p. 277):

> "The question remains whether the $\mathsf{PSPACE}$-complete largest fragment over $(\mathbb{N}, <)$ admits some quasi-polynomial size model property."

Here the largest monotone fragment is $\mathcal{MHL}(\Diamond, \Box, \downarrow, @)$ (monotone Boolean connectives $\land, \lor$ without $\neg$, plus all four modal/hybrid operators $\Diamond, \Box, \downarrow, @$), interpreted over $(\mathbb{N}, <)$ (`prelim.tex L80, L88–106`), where free state variables simulate nominals (`prelim.tex L88`), and a model over $(\mathbb{N}, <)$ has quasi-quadratic/quasi-polynomial size in $m = |\varphi|$ if every interval between consecutive nominal states (or prefix up to the witness states before indistinguishability, `short_M_np.tex L138–140`, `appendix_QLMP_specific.tex L185–191`) is bounded by $2^{\mathrm{poly}(\log |\varphi|)}$.

## Origin & Connection to P vs NP

- **Origin year:** **2012** (`arXiv:1204.1196v1`, *AiML 2012*).
- **Complexity significance:** Göller et al. showed that restricting hybrid logic to monotone Boolean connectives collapses complexity over $(\mathbb{N}, <)$ from $\mathrm{NONELEMENTARY}$ to $\mathrm{PSPACE}$-complete for the full fragment $\mathcal{MHL}(\Diamond, \Box, \downarrow, @)$, while every strict fragment either drops to $\mathrm{NP}$-complete via a quasi-quadratic size model property (`Corollary 5.6`) or into $\mathrm{LOGSPACE}/\mathrm{NC}^1$. Settling whether $\mathcal{MHL}(\Diamond, \Box, \downarrow, @)$ over $(\mathbb{N}, <)$ admits a quasi-polynomial size model property resolves the exact boundary between succinct small-model $\mathrm{NP}$ fragments and $\mathrm{PSPACE}$-complete exponential-interval behavior (analogous to Stockmeyer–Meyer / Ferrante–Rackoff $\mathrm{FO}(<)$ succinctness without negation).

## Gate 1 Novelty Receipt (`2026-12-02T05:55:00Z`)

- `ls targets/` — 0 existing targets for `1204.1196`, Göller, or monotone hybrid logics.
- `.venv/bin/python tools/novelty_grep.py "monotone hybrid" "1204.1196" "Ratless" "Natless"`: only bibliography citations of `1204.1196` in `citing_papers.{json,md}` and `state.json` under `meier-0906.1489-*` (`0` targets or solutions).
- `.venv/bin/python tools/isitsolved_watch.py query "monotone hybrid"`: `0` matching entries.
- VoR & 2012–2026 literature check: inspected the published Open-Access *AiML 2012* VoR (`http://www.aiml.net/volumes/volume9/Goeller-Meier-Mundhenk-Schneider-Thomas-Weiss.pdf`, pp. 261–278, confirming verbatim §6 p. 277) and Arne Meier et al.'s March 2026 survey (`tools/.arxiv_cache/eprint/2603.05055/main.tex` `L2253`, citing `DBLP:conf/aiml/GollerMM0TW12` solely for the 2012 results), plus web searches for `quasi-polynomial size model property` / `monotone hybrid`; no resolution exists through Dec 2026.

## Resolution Summary

**Answer: NO.** In [`COUNTEREXAMPLE.md`](file:///Users/kolinhuang/Documents/open-math/targets/goller-1204.1196-monotone-hybrid-qpmp/COUNTEREXAMPLE.md) and [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/goller-1204.1196-monotone-hybrid-qpmp/verify.py), we construct an explicit linear-size family of satisfiable formulae $\Phi_k(u_0, v_0) \in \mathcal{MHL}(\Diamond, \Box, \downarrow, @)$ (and its closed variant $\Phi_k^{\mathrm{closed}}$) of syntactic size $\Theta(k)$ such that **every** satisfying $(\mathbb{N}, <)$-model enforces $g(v_0) - g(u_0) \ge 2^k = 2^{\Omega(|\Phi_k|)}$, ruling out any polynomial or quasi-polynomial ($2^{O(\log^c |\varphi|)}$) size model property over $(\mathbb{N}, <)$.

## Verification & Audit Receipts

- **Verification scripts:**
  - `.venv/bin/python -u targets/goller-1204.1196-monotone-hybrid-qpmp/verify.py` (`250` lines) -> `exit 0`, Suites `0–3` (`ALL VERIFICATION SUITES PASS (elapsed=12.20s)`).
  - `.venv/bin/python -u targets/goller-1204.1196-monotone-hybrid-qpmp/notes/indep_check_check-1.py` (`245` lines) -> `exit 0`, `[1/4]–[4/4]` (`ALL INDEPENDENT CHECKS PASSED (95750452667 ns)`).
- **Audits:**
  - Prior-art & VoR audit (`notes/watch-4-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-1` (`notes/check-check-1.md`), and blind Pro Gate 3 audit (`notes/audit-attack-2.md`, `PASS`, `0` blockers) all PASS.
- **Non-peer-review:** Counterexample proof and verification scripts are internally audited only and are not externally peer-reviewed.
