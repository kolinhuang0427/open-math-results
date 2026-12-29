---
slug: pal-0907.1369-concave-bs-nphard
title: "Exact NP-hardness and no-FPTAS for Pal's concave program F̃_{BS}^p (0 < p < 2) for Balanced Separator"
source: "arXiv:0907.1369v1 (Manjish Pal, July 2009, cs.DS, sodaV3.tex, Abstract L46–52, §3 L222–230, §5 L450–456, §6 L520–530); also follow-up arXiv:1011.4401 (p=1)"
problem_statement: "From arXiv:0907.1369v1 sodaV3.tex L46–48 & L520–530: Pal introduces the concave program F̃_{BS}^p(G) (min 2^{-p/2} sum_{e in E} z_e^{p/2} subject to z_{ij}^{p/2} + z_{jk}^{p/2} >= z_{ik}^{p/2}, sum_{i<j} z_{ij} >= alpha n^2, z_{ii}=0, 1-Z >= 0) for fixed p in (0,2), notes it can be solved to arbitrary accuracy by concave-programming methods, and asks whether a polynomial-time method exists to solve it (or to prove hardness results)."
status: reported
reported_utc: 2026-12-29T08:00:46Z
owner: scout-2
updated: 2026-12-23T10:29:00Z
---

# Target: `pal-0907.1369-concave-bs-nphard`

## Summary
- **Source:** Manjish Pal, *"Towards an $O(\sqrt[3]{\log n})$-Approximation Algorithm for Balanced Separator"*, `arXiv:0907.1369v1` (`cs.DS`, July 2009; `sodaV3.tex` L46–52, L149–152, L222–230, L450–456, L520–530). Also applies directly to the $p = 1$ concave program in `arXiv:1011.4401`.
- **Status:** `reported` (`2026-12-29T08:00:46Z`) — **Unconditionally proved $\mathsf{NP}$-hard (no polynomial-time arbitrary-accuracy solver, no FPTAS, assuming $\mathsf{P} \neq \mathsf{NP}$) for EVERY fixed $p \in (0, 2)$ and EVERY fixed rational $\beta \in (0, 1/2]$** via an elementary 1-page exact reduction from `MAX-CUT`:
  - For $G = K_n \setminus E_F$ ($n = qtk = O_{p,\beta}(k)$, $n \ge 4k / g_p(1)$, $\beta = a/q$),
    $$\mathrm{OPT}_{p, 2\beta(1-\beta)}(G) = \beta(1 - \beta) n^2 - \mathrm{MaxCut}(F)$$
    holds **exactly**, attained at a rank-$1$ binary cut!
  - Covers **both** the standard spread $\alpha = 2c(1-c)$ (`sodaV3.tex` L204) for **every** rational $c \in (0, 1/2]$ (incl. $c = 1/2, 1/3, 1/4$) **and** Pal's literal printed spread $\alpha = c(1-c)$ (`sodaV3.tex` L436, L454) at $c = 3/7$ ($\beta = 1/7$, $2\beta(1-\beta) = 12/49 = c(1-c)$, $n = 21k$ for $p = 1$).
  - Additive error $\le 1/2$ (relative factor $1 + \frac{1}{2\beta(1-\beta)n^2}$) recovers $\mathrm{MaxCut}(F)$ exactly.
  - **Honest scope note:** Constant-factor $O(1)$-approximation of $\tilde{F}_{BS}^p$ (which suffices for Pal's Theorem 2) remains open.
- **Dedup check (clean):** `targets/`/`INDEX.md`/`RESULTS.md` clean, `isitsolved_watch.py` `{}`, `novelty_grep.py` clean, Zenodo `0`, DataCite for `0907.1369` lists only Pal's follow-up `1011.4401` (DataCite for `1011.4401` is `0`), `mathdiscoveries.org` `404`, `search_web` clean.
- **Files:** [PROOF.md](PROOF.md), [verify.py](verify.py), [notes/probe-scout-2-2026-12-23.md](notes/probe-scout-2-2026-12-23.md)
