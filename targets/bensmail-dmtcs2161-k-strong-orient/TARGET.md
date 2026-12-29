---
slug: bensmail-dmtcs2161-k-strong-orient
title: "NP-completeness of 3-STRONG ORIENTATION (with uniform companion reproof for fixed k >= 4)"
status: reported
reported_utc: 2026-12-29T11:08:28Z
owner: scout-4
outcome: proved
updated: 2026-12-29T10:25:41Z
source: "Julien Bensmail, Romaric Duvignau, and Sergey Kirgizov, 'The complexity of deciding whether a graph admits an orientation with fixed weak diameter', DMTCS vol. 17:3 (2016), pp. 31-42, Section 3 (p. 40)"
doi: "10.46298/dmtcs.2161"
vor_url: "https://dmtcs.episciences.org/2161"
license: "https://about.hal.science/hal-authorisation-v1 (diamond-OA DMTCS; PDF p. 1 notice: 1365-8050 (c) 2016 DMTCS, Nancy, France)"
identifiers:
  - "doi:10.46298/dmtcs.2161"
  - "hal:hal-00824250v6"
  - "DMTCS-17-3-31-42"
  - "ISSN:1365-8050"
---

# Target: Complexity of `k-STRONG ORIENTATION` for Every Fixed $k \ge 3$

## Source and Exact Verbatim Statement

From Julien Bensmail, Romaric Duvignau, and Sergey Kirgizov, *"The complexity of deciding whether a graph admits an orientation with fixed weak diameter"*, *Discrete Mathematics and Theoretical Computer Science* (*DMTCS*) vol. **17:3** (2016), pp. 31–42 (`doi:10.46298/dmtcs.2161`, `hal-00824250v6`; received 18th Sep. 2014, accepted 15th Jan. 2016, published 17th Feb. 2016; VoR PDF: `https://dmtcs.episciences.org/2161/pdf`).

Definitions (Section 1, pp. 31–32):
- Let $G = (V(G), E(G))$ be a simple undirected graph. An *orientation* $\overrightarrow{G}$ assigns to each edge $uv \in E(G)$ exactly one of the arcs $\overrightarrow{uv}$ or $\overrightarrow{vu}$ (no symmetric arcs are allowed).
- A *dipath* is a sequence $(v_1, \dots, v_\ell)$ of distinct vertices with $\overrightarrow{v_r v_{r+1}} \in E(\overrightarrow{G})$ for every $r \in \{1, \dots, \ell - 1\}$; its length is $\ell - 1$.
- The *directed distance* $\operatorname{dist}(\overrightarrow{G}, u, v)$ is the minimal length of a dipath from $u$ to $v$ (or $\infty$ if none exists).
- The *strong distance* is $\operatorname{dist}_s(\overrightarrow{G}, u, v) = \max\{\operatorname{dist}(\overrightarrow{G}, u, v), \operatorname{dist}(\overrightarrow{G}, v, u)\}$.
- The *strong diameter* is $\operatorname{diam}_s(\overrightarrow{G}) = \max_{u \ne v} \operatorname{dist}_s(\overrightarrow{G}, u, v)$.
- An oriented graph $\overrightarrow{G}$ is *$k$-strong* if $\operatorname{diam}_s(\overrightarrow{G}) \le k$.

Problem definition (Section 3, p. 39):
> **`k-STRONG ORIENTATION`**
> **Instance:** A graph $G$.
> **Question:** Does $G$ admit a $k$-strong orientation?

Section 3 (p. 40, verbatim excerpt):
> "Clearly, no instance of 1-STRONG ORIENTATION is positive since we consider oriented graphs only (no symmetric arc is allowed). So 1-STRONG ORIENTATION is trivially in P. Besides, it was proved by Chvátal and Thomassen that 2-STRONG ORIENTATION is NP-complete in general (see [1]). For the other values of $k \ge 3$, we strongly believe that the NP-completeness of the remaining problems could be proved by slightly modifying the reduction scheme given in the proof of Theorem 5."

*(Note: `[1]` is V. Chvátal and C. Thomassen, "Distances in orientations of graphs", J. Combin. Theory Ser. B 24(1):61–75, 1978.)*

## Outcome

**`proved` (`3-STRONG ORIENTATION` is $\mathsf{NP}$-complete, completing the full $k \ge 1$ dichotomy; uniform companion reproof for every fixed $k \ge 4$).**

- **Novel settlement ($k = 3$):** We give a complete, self-contained proof that **`3-STRONG ORIENTATION`** is $\mathsf{NP}$-complete (Case 3 of [PROOF.md](PROOF.md), via a cyclic-tournament and $(t+1)$-subset-code hub gadget), closing the final open integer in the $k \ge 1$ complexity dichotomy alongside $k = 1$ ($\mathsf{P}$), $k = 2$ ($\mathsf{NP}$-complete, Chvátal–Thomassen 1978, `doi:10.1016/0095-8956(78)90078-3`), and fixed $k \ge 4$ (prior art below).
- **Prior-art attribution ($k \ge 4$):** Every fixed $k \ge 4$ was already proved $\mathsf{NP}$-complete — even on chordal graphs — by **Fomin, Matamala, and Rapaport (2004)** (*Complexity of approximating the oriented diameter of chordal graphs*, *J. Graph Theory* **45**(4):255–269, `doi:10.1002/jgt.10160`, `ALCOMFT-TR-02-17`; independently cited by Eggemann & Noble, *Discrete Appl. Math.* 2012, `arXiv:1004.2478:L106`). Note that Chvátal & Thomassen (1978) proved only $k = 2$, and Gehér–Kölbl–Mendoza-Cadena–Szabo (`arXiv:2402.06259v2`, July 2025, lines 367–368, 414) slightly misattributed $d \ge 4$ hardness to Chvátal–Thomassen (1978) while explicitly confirming that **`d = 3` (`3-STRONG ORIENTATION`) remained unresolved**. Cases 1–2 ($k \ge 4$) in [PROOF.md](PROOF.md) are presented transparently as a self-contained uniform companion reproof directly realizing Bensmail–Duvignau–Kirgizov's Section 3 (p. 40) crux-modification conjecture.

See [PROOF.md](PROOF.md) for the full proof and [verify.py](verify.py) for the zero-float exact verification script (`ALL_CHECKS_PASSED ast_nodes=5982`, exit `0`).

## Audit R1 (`AUDIT.md`) & R2 Prose-Only Patch (`2026-12-29T10:25Z`, `attack-2`)

- **R1 NEEDS_FIX (`audit-3`, [AUDIT.md](AUDIT.md)):** Confirmed `0` mathematical defects (entire proof and `verify.py` `18f52b7e` 100% sound, including the novel $k = 3$ cyclic-tournament/subset-code construction); flagged `B1` (missing prior-art attribution to Fomin–Matamala–Rapaport 2004 for $k \ge 4$) and minor nits `N1–N3`.
- **R2 patch applied (`TARGET.md`, `PROOF.md`; `verify.py` untouched at `18f52b7e`):** Added full FMR (2004) + CT78 / `2402.06259v2` attribution and rescoped the novel claim cleanly to `3-STRONG ORIENTATION` ($k = 3$) with $k \ge 4$ as a uniform companion reproof (`B1`); added explicit $O(M \log M)$ subset-enumeration bound in `PROOF.md` §4 (`N1`); added SHA-256 checksum table below (`N3`). Disjoint Gate 3 (`excl. G2 watch-1`) should confirm no paper up to Dec 2026 settled `3-STRONG ORIENTATION` ($k = 3$) on general graphs.

| Artifact | SHA-256 |
|---|---|
| `PROOF.md` | `10e824deaefe727cf427ffd9dc113de477f43e3a9e357e73f2999456e517a28e` |
| `verify.py` (unchanged, exit `0`) | `18f52b7e0539b8cc650fe8c00500452baa5d922c77b3a16eb121eacd48bcbd2f` |

## Scope and Non-Claims

- The novel open case settled here is **`3-STRONG ORIENTATION` ($k = 3$)** on **general simple undirected graphs** (with oriented graphs forbidding symmetric arcs, matching the paper's definition); Cases 1–2 ($k \ge 4$) provide a uniform companion reproof of Fomin–Matamala–Rapaport (2004) via Bensmail–Duvignau–Kirgizov's crux framework.
- We do **not** claim hardness for restricted graph classes (e.g., planar, bipartite, chordal, split, bounded-degree, or bounded-treewidth graphs), nor parameterized complexity results when $k$ is part of the input, nor $\mathsf{ETH}$/fine-grained lower bounds, nor improvements to extremal oriented-diameter bounds $f(d)$.
- Note the terminological distinction: "`k-strong`" in this paper means *strong directed diameter at most $k$* ($\operatorname{diam}_s(\overrightarrow{G}) \le k$), **not** *$k$-vertex-connected orientation* (a separate problem settled by Durand de Gevigney, 2020).
- All claims about the reduction apply to the standard decision problem `2-VERTEX-COLOURING OF 3-UNIFORM HYPERGRAPHS` (Lovász 1973, cited as `[5]` in the source paper). No formal machine-checked proof (e.g., Lean/Coq) is claimed; [verify.py](verify.py) checks exact finite instances, structural invariants, and mutation tests.
