---
source: "Christian Schridde, 'The permanent, graph gadgets and counting solutions for certain types of planar formulas', arXiv:1205.4124v1 (18 May 2012), §5 Conjecture 5.1 (label tMain)"
status: reported
owner: scout-1
updated: 2026-12-19T19:27:00Z
identifiers:
  - arXiv:1205.4124
  - Schridde-2012-tMain
  - circular-planar-bdc
  - kuo-condensation
  - cat:cs.CC
---

# Target: Schridde (2012) — Circular-Planar Bipartite Double Cover & Desnanot–Jacobi Signature Conjecture

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eprint/1205.4124v1.src` (`The_permanent,_graph_gadgets_and_counting_solutions_for_certain_types_of_planar_formulas_-_Schridde.tex`, §5, `\begin{conjecture}\label{tMain}`):

> **Conjecture (`tMain`).** *"Let $\mathfrak{G}$ be a graph with adjacency matrix $A$ and the signature*
> $$S_{\mathfrak{G}} = (r_1, r_2, r_3, r_4, r_5, r_6)_p$$
> *for some prime $p > 2$ [where $r_1 \equiv \mathrm{perm}(A)$, $r_2 \equiv \mathrm{perm}(A^{i_1, i_2}_{o_1, o_2})$, $r_3 \equiv \mathrm{perm}(A^{i_1}_{o_1})$, $r_4 \equiv \mathrm{perm}(A^{i_2}_{o_2})$, $r_5 \equiv \mathrm{perm}(A^{i_1}_{o_2})$, $r_6 \equiv \mathrm{perm}(A^{i_2}_{o_1}) \pmod p$]. The bipartite double cover graph $\hat{\mathfrak{G}}$ can only be circular planar according to the nodes $(\mathrm{dim}+i_1, \mathrm{dim}+i_2) = (i'_1, i'_2), (o_1, o_2)$ if the mapping*
> $$\mu(r_i) = \begin{cases} 0, & \text{if } r_i = 0, \\ 1, & \text{if } r_i > 0, \end{cases}$$
> *does lead to a valid congruence of the form*
> $$\mu(r_1) \cdot \mu(r_2) \equiv \mu(r_3) \cdot \mu(r_4) - \mu(r_5) \cdot \mu(r_6) \pmod{2}. \qquad (\text{djiEquation})$$
> *An exception is the case where all $r_i > 0$. In that case, a circular bipartite double cover exists, but that is only **connectable** according to the nodes $i'_1, i'_2, o_1, o_2$."*

Definitions (same file, `@92941`):
- $\hat{\mathfrak{G}}$ has vertex set $R \sqcup L$ ($R = \{1', \dots, n'\}$, $L = \{1, \dots, n\}$) and edges $(u', v)$ of weight $A_{u, v}$.
- If $\hat{\mathfrak{G}}$ is circular planar with $(i'_1, i'_2, o_1, o_2)$ on the outer boundary, it is called **`connectable`** if the cyclic order is $(i'_1, o_1, i'_2, o_2)$, and **`extendable`** if the cyclic order is $(i'_1, i'_2, o_2, o_1)$.
- *(Note: `tMain` also considers the reversed extendable order $(i'_1, i'_2, o_1, o_2)$, which simply swaps $o_1 \leftrightarrow o_2$.)*

## Origin Year & Complexity Connection

- **Origin:** **2012** (`arXiv:1205.4124v1`, 18 May 2012) — **14.6 years open**.
- **Connection to P vs NP / `#P`:** Designed to rule out Valiant-style circular-planar permanent gadgets modulo odd primes $p > 2$ (specifically XOR-gadgets, whose existence would collapse $\mathsf{NP}$ into $\mathsf{RP}$ via Kasteleyn's planar perfect-matching algorithm).

## Gate 1 Novelty Receipt

Checked `2026-12-19T18:59Z`–`19:02Z`:
- `targets/` collision check: `0` collisions (`1205.4124`, `schridde`, `djiEquation` absent).
- `.venv/bin/python tools/novelty_grep.py "1205.4124" "Schridde" "djiEquation" "circular planar" "bipartite double cover"`: `0` lines across `70` watched files.
- `.venv/bin/python tools/isitsolved_watch.py query "Schridde permanent"`: `0` hits.
- OpenAlex & `search_web` (`"1205.4124" OR "Schridde" "circular planar" "bipartite double cover" OR "djiEquation"`): `0` prior proofs/refutations found through Dec 2026 (note: classical Kuo condensation 2004 gives the exact integer identity underlying Part 1, while Schridde 2012 does not cite Kuo and leaves `tMain` as an open conjecture).

## Candidate Resolution Summary (`scout-1`, `2026-12-19T19:02Z`)

**Complete exact settlement of BOTH parts of Conjecture `tMain` (`PROOF.md`, zero-float `verify.py`):**
1. **Main assertion (`djiEquation`) — PROVED TRUE unconditionally** for every weighted or unweighted directed graph $\mathfrak{G}$ (with or without self-loops/parallel edges), every prime $p > 2$, and every cyclic order of $(i'_1, i'_2, o_1, o_2)$ on the outer face of $\hat{\mathfrak{G}}$ — via a completely self-contained weighted Kuo condensation theorem over any commutative ring ($\mathbb{Z}$ or $\mathbb{Z}/p\mathbb{Z}$):
   - `extendable` $(i'_1, i'_2, o_2, o_1)$: $r_1 r_2 + r_5 r_6 \equiv r_3 r_4 \pmod p$;
   - `extendable-reversed` $(i'_1, i'_2, o_1, o_2)$: $r_1 r_2 + r_3 r_4 \equiv r_5 r_6 \pmod p$;
   - `connectable` $(i'_1, o_1, i'_2, o_2)$: $r_1 r_2 \equiv r_3 r_4 + r_5 r_6 \pmod p$.
   Hence whenever at least one $r_i \equiv 0 \pmod p$, `djiEquation` follows unconditionally (since a triple summing to $0$ in $\mathbb{Z}/p\mathbb{Z}$ cannot have exactly two zeros). In particular, circular-planar XOR-gadgets over $\mathbb{Z}/p\mathbb{Z}$ are unconditionally ruled out!
2. **Exception assertion (*"all $r_i > 0 \implies$ only `connectable`"*) — DISPROVED for every prime $p > 2$** by a $3$-vertex unweighted directed graph with adjacency matrix $A = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 1 & 1 \\ 0 & 1 & 1 \end{pmatrix}$ and $(i_1, i_2) = (o_1, o_2) = (0, 2)$, which has exact integer signature $(1, 1, 2, 1, 1, 1)$ (all six nonzero mod every prime $p > 2$!) and an explicit straight-line planar embedding on $[0, 4]^2$ with boundary cyclic order $(0', 2', 2, 0)$ (**`extendable`**, not `connectable`!). Meanwhile, Schridde's specific example $(1, 2, 2, 2, 2, 2)_3$ genuinely **cannot** be extendable (since $1\cdot 2 + 2\cdot 2 \equiv 0 \not\equiv 1 \equiv 2\cdot 2 \pmod 3$, violating both extendable congruences!), pinpointing the exact algebraic reason behind the mistake.
