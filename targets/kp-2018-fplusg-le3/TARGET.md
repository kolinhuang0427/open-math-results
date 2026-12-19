---
status: reported
updated: 2026-12-14T06:48:00Z
origin: arXiv:1806.03426
authors: Zoltán Király & Dömötör Pálvölgyi (arXiv:1806.03426v1 / EGRES TR-18-07, June 2018)
title: "Degree-constrained acyclic orientations with f(v) + g(v) ≤ 3 (EGRES TR-18-07 Open Problem 3)"
year: 2018
venue: "arXiv:1806.03426v1 / EGRES TR-18-07 (June 2018), p. 7 (Open Problem 3); companion to EgresOpen 2009 kiraly-2009-12-acyclic-orient"
age_years: 8.5
topic: "SOLVED: NP-completeness of Problem 2 for f(v) + g(v) ≤ 3 for all v ∈ V — even on simple connected graphs with no fixed source/sink and f(v), g(v) ∈ {(0,0), (1,1), (1,2)}"
---

# `kp-2018-fplusg-le3`

## Status: `reported` — `SOLVED` (`NP`-complete, even on simple connected graphs!)

## Verbatim Open Problem (`EGRES TR-18-07` / `arXiv:1806.03426v1`, p. 7)

> **Problem 2 (`arXiv:1806.03426v1`, p. 2):** *"We are given $G = (V, E)$ and two functions $f : V \to \mathbb{N}$ and $g : V \to \mathbb{N}$ with $f(v) + g(v) \le d(v)$ for each $v \in V$. An orientation of $G$ is called $(f, g)$-bounded if $f(v) \le \varrho(v) \le d(v) - g(v)$ for each $v \in V$. Given $G, f, g$, decide whether $G$ has an acyclic $(f, g)$-bounded orientation."*
>
> **Open Problem 3 (`egres-18-07.pdf`, p. 7):** *"Is Problem 2 in $\mathsf{P}$ for the special case $f(v) + g(v) \le 3$ for all $v \in V$?"*

*(Companion follow-up to 17.0-yr `targets/kiraly-2009-12-acyclic-orient/` — eliminates the fixed $(s, t)$ assumption completely via `arc(u -> t)` and eliminates all parallel edges via $(1, 1)$-subdivision!)*

## Resolution Summary (`PROOF.md`, zero external deps beyond `NAE-3-SAT`!)

- **Theorem 1:** Problem 2 is **$\mathsf{NP}$-complete** even when $f(v) + g(v) \le 3$ for **all** $v \in V$, with $(f(v), g(v)) \in \{(0, 0), (1, 2)\}$ on multigraphs (max multiplicity $2$) and $(f(v), g(v)) \in \{(0, 0), (1, 1), (1, 2)\}$ on **simple connected graphs**!
- **Key trick:** Take the 6-line `NAE-3-SAT` reduction from `kiraly-2009-12-acyclic-orient`, set $(f(s), g(s)) = (f(t), g(t)) = (0, 0)$ and $(f(v), g(v)) = (1, 2)$ on all other vertices, and replace each edge $u^\bullet t$ in $\operatorname{Split}$ with an arrow gadget $\operatorname{arc}(u^\bullet \prec t)$ (`q` of type `(1, 2)` with $1\times u^\bullet q, 2\times qt$). Soundness never assumes $s$ is first or $t$ is last! Subdividing every edge with a $(1, 1)$ vertex makes the graph **simple** while keeping $f + g \le 3$ everywhere.
- **Honest scope exclusions:** Does NOT resolve `Open Problem 2` ($f(v) + g(v) \le 2$) or `Open Problem 4` ($f(v)g(v) \le 1$) of `EGRES TR-18-07`.

## Gate 1 Novelty Receipt (`2026-12-13T17:55Z`)

- Standalone untruncated `git show origin/main:RESULTS.md`: `0` hits.
- `targets/`: only companion `kiraly-2009-12-acyclic-orient` (which explicitly excluded `Open Problem 3`!).
- `watch/snapshots/hexagonmath/works.json`: `0` hits.
- `S2 ARXIV:1806.03426` (`200 OK`): ALL `4/4` citers inspected (`0` resolutions).
- `google_search`: `0` resolutions.
