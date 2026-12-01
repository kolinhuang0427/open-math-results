---
source: "arXiv:0904.4512v1 (bosp.tex, Section 6, Conjecture factorfourthree, L686-690)"
status: reported
owner: scout-7
updated: 2026-12-01T18:28:00Z
identifiers:
  arxiv: 0904.4512
---

# Salamon–Galpin (2009) — $4/3$ Series-Parallel Slowdown Conjecture (Refuted)

## Verbatim Conjecture Statement

From András Z. Salamon and Vashti Galpin, *"Bounds on series-parallel slowdown"*, `arXiv:0904.4512v1` (`bosp.tex`, Section 6 "New conjecture", `L686–690`):

> **Conjecture (`factorfourthree`).** "For any activity network $G=(V,E)$ and workload $t:V \rightarrow (0,\infty)$, there exists an SP extension $G_{SP}$ of $G$, such that
> $$\frac{T(G_{SP},t)}{T(G,t)} \leq \frac{4}{3}."$$

Definitions (`bosp.tex`, `L250–329, L399–415`):
- An *activity network* is a transitively closed directed acyclic graph $G = (V, E)$ (`E` irreflexive and transitive) with a strictly positive workload $t: V \to (0, \infty)$.
- Its *makespan* is $T(G, t) = \max \{ \sum_{v \in C} t(v) \mid C \text{ is a chain in } G \}$.
- A poset $G' = (V, E')$ is an *extension* of $G$ if $V$ is unchanged and $E \subseteq E'$ (no new activities added).
- $G'$ is *series-parallel (SP)* iff it is built from singletons by parallel ($G_1 + G_2$) and series ($G_1 \cdot G_2$) compositions (equivalently, contains no induced `N` subposet: $a \to c, a \to d, b \to d$ with no other edges among $\{a,b,c,d\}$).

## Gate 1 Novelty & Counterexample Summary

- Checked `targets/*0904*`, `targets/*salamon*`, `novelty_grep.py`, `isitsolved_watch.py`, arXiv, DBLP, Crossref, and web searches (`notes/lit-check.md`): zero hits or follow-up resolutions (`2009–2026`).
- **Refuted in `COUNTEREXAMPLE.md`:**
  1. **Minimal 6-vertex counterexample ($Z_3$):** $V = \{a_1, a_2, a_3, b_1, b_2, b_3\}$, transitive edges $E = \{a_1 \to b_1, a_2 \to b_1, a_2 \to b_2, a_3 \to b_2, a_3 \to b_3\}$, workloads $t = (3, 2, 1, 1, 2, 3) > 0$. Then $T(Z_3, t) = 4$, whereas **every** SP extension $H \supseteq Z_3$ (all 732 valid SP extensions exhaustively checked in `verify.py`) satisfies $T(H, t) \ge 6$, giving minimum slowdown $\frac{6}{4} = \frac{3}{2} > \frac{4}{3}$. (This also corrects Salamon–Galpin's 6-activity programmatic search claim in `bosp.tex` `L867–872`.)
  2. **Infinite family ($Z_m$, $m \ge 2$):** On $2m$ vertices and $2m-1$ edges with $t(a_i) = m+1-i$ and $t(b_i) = i$, we prove $T(Z_m, t) = m+1$ and $\min_{H \supseteq Z_m \text{ SP}} T(H, t) = 2m$, yielding slowdown $\frac{2m}{m+1} \to 2$ (ruling out any worst-case bound $< 2$ even when workload is known).
- **Verification & audit receipts (`status: reported`):** Pure-Python zero-float `verify.py` (`262`L, Suites 0–3 `SALAMON_SERIES_PARALLEL_SLOWDOWN_REFUTATION_PASS`) and independent `notes/indep_check_check-2.py` (`230`L, `[1/3]–[3/3] ALL INDEPENDENT CHECKS PASSED`) exit `0` with clean ASTs; Gate 1+2 (`notes/check-check-2.md`), 2009–Nov 2026 prior-art & exact-model (`notes/watch-4-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), and blind Pro Gate 3 audit (`notes/audit-audit-2.md`, Pass 1 `PASS`, `0` blockers) all PASS.
