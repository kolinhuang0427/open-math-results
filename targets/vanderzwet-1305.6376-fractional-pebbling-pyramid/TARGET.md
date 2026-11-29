source: https://arxiv.org/abs/1305.6376v1 (arXiv:1305.6376v1, May 27, 2013, Frank Vanderzwet, advisors Stephen Cook & Toniann Pitassi, University of Toronto)
status: reported
owner: attack-5
updated: 2026-11-29T09:48:00Z
identifiers: [arXiv:1305.6376v1, "Vanderzwet-2013-Open-Problem-3"]

# Vanderzwet (2013) Open Problem 3: Fractional Pebbling Bounds on Pyramid Graphs

## Primary-Source Statement

From Frank Vanderzwet, *"Fractional Pebbling Game Lower Bounds"*, `arXiv:1305.6376v1` (`mt11.tex`, Section 6 *"Conclusion"*, **lines 1647–1651**):

> "Klawe showed the lower bound for the whole $black$-$white$ $pebbling$ $game$ for the pyramid graphs \cite{k:bwpyr}. The advantage of the pyramid graphs is that the number of nodes is polynomial in the height of the tree. Thus for various application of the pebbling game, it is possible that lower bounds for the pyramid graphs could result in better bounds. We thus suggest the following open problem :
> **Open Problem 3:** Show upper bounds and lower bounds for the $fractional$ $pebbling$ $game$ on pyramid graphs."

### Definitions (Sections 2 & 5 of `mt11.tex`, matching Cook–McKenzie–Wehr–Braverman–Santhanam `arXiv:1005.2642` Def. `d:pebbling`)
- **Pyramid graph $\Pi_h$:** $h$ levels ($r = 0, \dots, h-1$) with $h - r$ nodes at level $r$ (total $N = h(h+1)/2$ nodes; $h$ leaves at $r=0$, apex/root $(h-1,0)$ at $r=h-1$, each non-leaf $(r, col)$ having children $(r-1, col)$ and $(r-1, col+1)$).
- **Fractional pebbling configuration:** $(b(v), w(v)) \in [0, 1]^2$ with $b(v) + w(v) \le 1$, total weight $\sum_v (b(v) + w(v))$.
- **Moves:** (i) decrease $b(v)$ arbitrarily; (ii) increase $w(v)$ arbitrarily (maintaining $b+w \le 1$); (iii) if every child $u$ of $v$ satisfies $b(u)+w(u)=1$ (vacuous for leaves), set $w(v) \leftarrow 0$, increase $b(v)$ arbitrarily, and optionally decrease $b(u)$ on children arbitrarily (black sliding allowed; white sliding disallowed).
- **Root-pebbling:** Start and end with total weight $0$, and reach $b(\mathrm{root}) = 1$ at some step.

## Gate 1 Novelty Receipt
- **Local & `isitsolved` search (`2026-11-29T06:20Z`):**
  - `.venv/bin/python tools/novelty_grep.py "fractional pebbling" "pyramid" "Vanderzwet" ...` -> `90 lines across 29/1777 files`, zero hits on fractional pebbling of pyramids (only unrelated geometric/combinatorial pyramids).
  - `.venv/bin/python tools/isitsolved_watch.py query "fractional pebbling" "pyramid"` -> `"fractional pebbling"` `counts={}`, `"pyramid"` hit only `IIS-P-0017` (Kepler) and 3D bipyramid report.
- **Targets directory check:** `ls targets/ | grep -i -E "vanderzwet|pebbl|pyramid|tree-eval|tep"` -> only `nordstrom-1003.3047-bounded-labelled-pebbling` (different model: bounded-size labelled pebbling on bitonic/KS DAGs).
- **Literature check (`1311.0293`, `1005.2642`, `search_web` `2026-11-29T06:21–06:28Z`):**
  - Inspected `arXiv:1311.0293v1` (David Liu, Nov 2013, `pebbling.tex`): zero mentions of `pyramid` (analyzes trees $T^h_2$ only).
  - Inspected `arXiv:1005.2642` (Cook et al., 2010, `paper.tex`): proves $\mathrm{BW}(D) \le 2 \mathrm{FR}(D)$ for arbitrary DAGs (Thm. `r:factorTwo`, giving $\mathrm{FR}(\Pi_h) \ge h/4$ via Klawe), and reduces $T^h_d$ to $G'_{d,h}$ for trees only.
  - Web searches (`2014–2026`) find no subsequent resolution of fractional pebbling bounds on pyramid graphs.

## Resolution Summary (Candidate — `PROOF.md` & `verify.py`)
- **Primary-source open problem settled (`arXiv:1305.6376v1`, `mt11.tex` §6, L1647–1651, Open Problem 3):**
  - **Theorem 1 (Explicit half-pebbling upper bound, all $d \ge 2, h \ge 2$):** $\mathrm{FR}(\Pi^h_d) \le \mathrm{FR}_{1/2}(\Pi^h_d) \le \frac{d-1}{2} h + 1$ (for binary pyramids $\Pi_h$, $\mathrm{FR}(\Pi_h) \le \frac{h}{2} + 1$), reaching $b(\mathrm{root}) = 1$ and obeying Vanderzwet's stricter white-topping rule at every move.
  - **Theorem 2 (Tight linear-slope lower bounds, all $d \ge 2, h \ge 2$):** Via the $(c(d-1)+1)$-window shifted pyramid blowup $G'(\Pi^h_d, c)$, exact interval-containment reachability (Lemma 3), Klawe niceness including `super_root` (Lemma 4), exact black pebbling number $B(G'(\Pi^h_d, c)) = c((d-1)(h-1) + 1)$ (Lemma 5), and a new **Bidirectional Schedule LR/RL Half-Overhead Sliding Lemma** (Lemma 6, slashing the $-1$ black-sliding discretization loss in half to $-\frac{1}{2}$ for $d = 2$):
    - Binary pyramids ($d = 2, h \ge 2$): $\frac{h}{2} - \frac{1}{2} \le \mathrm{FR}(\Pi_h) \le \frac{h}{2} + 1$ and $\mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi_h) \ge \frac{h}{2}$;
    - General $d$-ary pyramids ($d \ge 2, h \ge 2$): $\frac{d-1}{2} h - \frac{d}{2} \le \mathrm{FR}(\Pi^h_d) \le \frac{d-1}{2} h + 1$ and $\mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi^h_d) \ge \frac{d-1}{2} h - \frac{d-2}{2}$.
  - **Theorem 3 (Exact continuous values for small heights — zero additive gap):** $\mathrm{FR}(\Pi^2_d) = d$, $\mathrm{FR}(\Pi^3_d) = \frac{3}{2}(d-1) + 1$ ($\forall d \ge 2$), $\mathrm{FR}(\Pi_4) = 3 = \frac{4}{2} + 1$ (direct zero-discretization event-time proof over $\mathbb{R}$), and under $b(\mathrm{root}) = 1$, $\mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi_2) = \mathrm{FR}_{\mathrm{no\text{-}slide}}(\Pi_3) = 3$ (with $\frac{5}{2}$ noted for $\Pi_2$ under $p(\mathrm{root}) = 1$).
  - **Propositions 1–2 (Exact structural barriers for the remaining $[-\frac{1}{2}, +1]$ additive constant on $h \ge 5$):** Proves $\mathrm{FR}_{\mathrm{white\text{-}slide}}(\Pi_3) \le 2 < \frac{5}{2}$, $\mathrm{FR}_{\mathrm{white\text{-}slide}}(\Pi_4) \le \frac{8}{3} < 3$, and $\mathrm{BW}_{\mathrm{visiting, no\text{-}ws}}(G'(\Pi_2, c)) \le \frac{3c}{2} + 1$ (persistent $\le \frac{3c}{2} + 2$; $7 < 8$ at $c=4$, $11 < 12$ at $c=6$), isolating the exact additive constant on $h \ge 5$ (conjectured $\mathrm{FR}(\Pi_h) = \frac{h}{2} + 1$, backed by `10/3` UNSAT at $c = 3$ on $\Pi_5$).
- **Verification & Artifacts:**
  - `PROOF.md`: Completely self-contained proof of Lemmas 1–6, Theorems 1–3, and Propositions 1–2.
  - `verify.py`: Exact zero-float (`int`/`Fraction`, AST-verified `floats=0, divs=0, float_calls=0`) 5-suite verification (`PASS`, exit 0).
  - `notes/comp-pi4-lit.md`: Exact `c=5,6` $\Pi_4$ (`14/5, 17/6` UNSAT) and `c=3` $\Pi_5$ (`10/3` UNSAT) BFS checks + 2013–2026 literature verification (helper `attack-5-comp` killed).
  - `notes/scout-1-screen.md`, `notes/verify_bounds.py`, `notes/check_blowup_klawe.py`, `notes/search_pyramid.c`, `notes/probe_pyramid_pebbling.py`: Screening artifacts.
