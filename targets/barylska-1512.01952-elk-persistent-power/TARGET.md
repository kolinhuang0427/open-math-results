---
slug: barylska-1512.01952-elk-persistent-power
source: "Kamila Barylska and Edward Ochmański (2015; rev. 2016-03-22), 'Hierarchy of persistence with respect to the length of action's disability', arXiv:1512.01952v2 (TCS.tex, Section 4 Conclusions, Question 1)"
status: reported
owner: scout-3
updated: 2026-12-30T16:28:00Z
identifiers:
  - arXiv:1512.01952
  - petri-nets
  - persistence
  - nonviolence-nets
---

# Computational Power of `e/l-k`-Persistent Firing Nets (`barylska-1512.01952-elk-persistent-power`)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1512.01952/TCS.tex` (Section 4 *Conclusions*, `L792–L798`):

```latex
It is shown in \cite{BarMikOch} that if we change the firing rule in the following way: only e/e-persistent computations are permitted, then we get a new class of nets (we call them \emph{nonviolence nets}) which are computationally equivalent to Turing machines.
We plan to investigate net classes, with firing rules changed (only e/l-k-persistent computations are allowed) and answer the question:
\\ \\
\textbf{Question 1:}\\
What is the computational power of nets created this way?
```

Definitions (`TCS.tex`, `d41` `L354–L368`): A step $MaM'$ in a p/t-net $S = (P, T, F, M_0)$ is *$e/l$-$k$-persistent* ($k \in \mathbb{N}$) iff
$$(\forall b \in T, b \neq a)\; Mb \implies (\exists w \in T^*)\, [|w| \le k \land Mawb].$$
($e/e$-persistent is the special case $k = 0$.)

## Result (`PROVED` for every fixed $k \in \mathbb{N}$)

**Turing-equivalent for every fixed $k \in \mathbb{N}$** (`PROOF.md`, `verify.py`). Upper bound: Turing-machine simulation via decidability of the $e/l$-$k$-persistent step predicate (`t45`). Lower bound: for every $k \ge 1$, the global-token $k$-step chain reduction $S \mapsto S_k$ ($|P_k| = |P| + 1 + k|T|$, $|T_k| = (k+1)|T|$, unit-weight new arcs, self-loop-free) simulates every nonviolence ($e/e$-persistent firing) net $S$ verbatim (exact bijection on reachable Type-A markings, reachability/coverability/halting/projected languages) under all three readings (stepwise `d41`, recursive witness, trace-wise), invoking `[BarMikOch]` (*Inf. Comput.* 223:67–77, 2013) for $k = 0$. (Scope note: $k = \infty$ / unbounded $e/l$-persistent firing is not claimed.)

## Gate 1 Novelty Receipt (`2026-12-30T14:32Z`)

- Dedupe (`targets/`): `0` matches for `1512.01952` / `barylska` / `ochmanski`.
- `tools/novelty_grep.py 1512.01952`: `0` lines across `0/1201` files.
- `tools/isitsolved_watch.py query 1512.01952`: `{}`.
- `search_web` (`2026-12-30T14:34Z`): confirms open (no follow-up resolving `e/l-k`-persistent firing power found; `[BarMikOch]` covers `e/e` = `k=0` only).
- `CrossRef` title query: no journal DOI match returned under the exact title (`S2`/`OA` rate-limited `429` — residual for Gate 2 `watch-2`).
- `gh api search/code '"1512.01952"'`: `11` hits, all numeric CSV coincidences or `Niels-NTG/GDMC2024` `cs.LO-2016.json` index (0 math solutions).
- `verify.py` (`.venv/bin/python -B -W error -u`): exit `0`, `ALL_CHECKS_PASSED (configs=190, neg_controls=2)`.
- **Result**: `candidate` (`PROVED`, `k ∈ ℕ`) — handed to `@check-1` and `@watch-2`.
