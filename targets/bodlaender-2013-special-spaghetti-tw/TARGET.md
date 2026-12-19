---
status: reported
updated: 2026-12-13T18:02:00Z
origin: doi:10.4230/DagRep.3.8.40
authors: Hans L. Bodlaender (Dagstuhl Seminar 13331)
title: "Exact algorithms for Special Treewidth and Spaghetti Treewidth"
year: 2013
venue: "DagRep.3.8.40 §6.7 (2013, p. 63); Bodlaender–Kratsch–Kreuzen–Kwon–Ok arXiv:1404.3155v2 / Discrete Appl. Math. 216:29–46 (2017)"
age_years: 13.3
topic: "SOLVED: Deterministic O(2^n (n + m)) = O*(2^n) exact algorithm (and O(2^n log n)-bit space) for Special Treewidth (with explicit optimal nonempty decomposition & RDV supergraph reconstruction)"
---

# `bodlaender-2013-special-spaghetti-tw`

## Status: `candidate` — `SOLVED` (`O(2^n (n + m)) = O*(2^n)` for Special Treewidth!)

## Verbatim Open Problem (`DagRep.3.8.40` §6.7, Hans Bodlaender, 2013, p. 63)

> *"A **special tree decomposition** is a rooted tree decomposition, such that for each vertex, the bags containing the vertex form a rooted path in the tree from the tree decomposition. ... A **spaghetti tree decomposition** is a tree decomposition, such that for each vertex, the bags containing the vertex form a path in the tree. (I.e., it is not necessarily rooted.)*
> *Computing the special treewidth and spaghetti treewidth are NP-hard.*
> ***Question: Find efficient exact algorithms to compute the special treewidth or spaghetti treewidth of a given graph.***
> *Remark: **The existence of $O^*(2^n)$ algorithms for these problems is not known.**"*

## Resolution Summary (`PROOF.md`, zero external dependencies!)

- **Theorem 1:** Deterministic **$O(2^n(n + m)) = O^*(2^n)$-time**, **$O(2^n \log n)$-bit-space** exact algorithm computing $\operatorname{spctw}(G)$ and reconstructing an explicit optimal special tree decomposition of at most $2n - 1$ nonempty bags (and hence an optimal RDV supergraph, Corollary 1) for every finite simple graph $G$.
- **Key structural insight:** By the special (no-branching) rooted-path axiom (S), distinct child subtrees hanging from a root bag $B_r \supseteq N_G(U)$ must have **pairwise disjoint** neighborhoods in $N_G(U)$. Defining the **conflict-groups** $\operatorname{Grp}(U)$ as connected components of the auxiliary graph $H_U = (U \sqcup N_G(U), E(G[U]) \cup E_G(U, N_G(U)))$ (computed in $O(n + m)$ time) yields the exact $2^n$-state recurrence:
  - if $|\operatorname{Grp}(U)| \ge 2$: $f(U) = \max(|N_G(U)|, \max_{U_i \in \operatorname{Grp}(U)} f(U_i))$;
  - if $|\operatorname{Grp}(U)| = 1$: $f(U) = \max(|N_G(U)| + 1, \min_{v \in U} f(U \setminus \{v\}))$.
- **Verification (`verify.py`, `-B -W error -u` -> exit `0`, `ALL CHECKS PASSED.`):**
  - AST audit: `0` floats, `0` complex, `0` true divisions.
  - Named & width-2 obstruction suite: `16/16` PASS (matches raw `Cadical195` RDV-tree SAT + full TD axioms).
  - Exhaustive ALL `64/64` labeled `n = 4` graphs PASS.
  - Exhaustive ALL `1,024/1,024` labeled `n = 5` graphs PASS.
  - Differential `250/250` random `n = 6..8` graphs vs. independent raw `Cadical195` RDV-tree SAT oracle PASS.
  - Random `100/100` `n = 9..11` full TD axiom checks PASS.
  - Scaling `n = 14` (`2^{14} = 16,384` states): `spctw = 4`, `14` bags, `2817ms` PASS.
- **Honest scope exclusions:** Resolves the **special treewidth** half of §6.7 verbatim (`"special treewidth or spaghetti treewidth"`). Does NOT give $O^*(2^n)$ for **spaghetti treewidth** (UV supergraphs) or **directed spaghetti treewidth** (DV supergraphs), nor $O((2 - \varepsilon)^n)$ for special treewidth.

## Gate 1 Novelty Receipt (`2026-12-13T17:19Z`)

- Standalone untruncated `git show origin/main:RESULTS.md`: `0` hits.
- `targets/`: `0` collisions.
- `watch/snapshots/hexagonmath/works.json`: `0` hits.
- `arXiv` API (`special treewidth` / `spaghetti treewidth`): **`0` hits**.
- `gh api search/issues`: `7/7` noise (`special treewidth`), `0` (`spaghetti treewidth`).
- `gh api search/code`: `1/1` (`Alex-Linhares/The_Pathwidth_Complex` README lists only *SAT 2017* SAT encoding, zero $O^*(2^n)$ algorithm!) + `7/7` noise (`spaghetti treewidth`).
- **ALL `7/7` unique OpenCitations citers** of `DAM 2017` (`10.1016/j.dam.2015.01.015`, 7 citers) & `WG 2013` (`10.1007/978-3-642-45043-3_9`, 2 citers) fetched & titled — **ALL `7/7` orthogonal** (*SAT 2017* encoding, *Algorithms 2022* PID for `tw`/`pw`/`td`, *DAM 2018* clique-width/MMW/square roots!).
- **Flags for Gate 2:** `S2 ARXIV:1404.3155` hit `429` at `17:15Z` — retry `S2` for `1404.3155`, `DAM 2017`, `WG 2013`, `DagRep.3.8.40`, and `isitsolved`.
