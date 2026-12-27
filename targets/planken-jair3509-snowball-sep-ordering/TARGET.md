---
slug: planken-jair3509-snowball-sep-ordering
title: "Optimal Clique-Tree Traversal Ordering for Snowball-Separators APSP"
status: reported
outcome: proved
owner: scout-3
updated: "2026-12-27T09:43:52Z"
source: "L. Planken, M. de Weerdt, & R. van der Krogt, Computing All-Pairs Shortest Paths by Leveraging Low Treewidth, Journal of Artificial Intelligence Research 43 (2012), 353-388, Section 3.3 (p. 366) and Section 5 (p. 382)"
doi: "10.1613/jair.3509"
vor_url: "https://www.jair.org/index.php/jair/article/view/10753"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10753/25682"
vor_pdf_sha256: "2ae6b06b384b1c260e1a16ba3f60fa914fac810fc66d5fa02c7b3738a787fb42"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2012 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.3509", "jair:10753/25682", "arXiv:1401.4609"]
tags: ["graph-algorithms", "apsp", "treewidth", "clique-tree", "separators", "scheduling", "diamond-oa"]
---

# Target: Optimal Clique-Tree Traversal Ordering for `Snowball–Separators` APSP

- **Source:** Léon Planken, Mathijs de Weerdt, and Roman van der Krogt, *Computing All-Pairs Shortest Paths by Leveraging Low Treewidth*, *Journal of Artificial Intelligence Research* **43** (2012), 353–388 (submitted `10/11`, published `03/12`; age `14.7` years as of Dec 2026), §3.3 (*Improving Run-Time Complexity Using Separators*, Algorithm 6 & Theorem 6, pp. 364–366 / PDF pp. 12–14) and §5 (*Discussion / Future Work*, p. 382 / PDF p. 30).
- **PDF checked (publisher VoR):** `36` pages (exact match to printed `pp. 353–388`), `2,305,342` bytes, SHA-256 `2ae6b06b384b1c260e1a16ba3f60fa914fac810fc66d5fa02c7b3738a787fb42` (byte-identical to self-deposit `arXiv:1401.4609`), zero errata/corrigenda/retractions on the publisher landing page.

## Verbatim Problem Statement

**§3.3, after Theorem 6** (p. 366 / PDF p. 14):
> "It also turns out that a good heuristic is to first visit child nodes connected to the already visited subtree by a large separator, postponing the processing of children connected by a small separator, because the set of visited vertices is then still small. In this way, the sum of terms $|V_{\mathrm{sep}} \times V_{\mathrm{visited}}|$ is kept low. In our implementation, we therefore used a priority queue of clique nodes ordered by their separator sizes. Future research must point out whether it is feasible to determine an optimal traversal of the clique tree within the given time bounds."

**§5** (p. 382 / PDF p. 30):
> "In our current implementation of **Snowball–Separators**, we used a priority queue to decide heuristically which clique tree node to visit next, giving precedence to nodes connected by a large separator to the part of the clique tree already visited. As noted before, we defer answering the question whether an optimal ordering can be found efficiently to future work."

In Algorithm 6 (`Snowball–Separators`, p. 364 / PDF p. 12), the total running time bound is $O(n w_d^2 + n^2 s_d)$, where $w_d$ is the induced width and $s_d \le w_d$ is the largest minimal separator induced by vertex ordering $d$. For a fixed clique tree $T = \langle C, S \rangle$ of maximal cliques ($m = |C|$) and traversal starting at root $r \in C$, each subsequent node $v \in C \setminus \{r\}$ enters from its unique already-visited parent $p(v)$ and executes $|V_{\mathrm{new}}(v)| \cdot |V_{\mathrm{sep}}(v)| \cdot |V_{\mathrm{other}}(v)|$ relaxation iterations, where $V_{\mathrm{new}}(v) = V_v \setminus V_{p(v)}$, $V_{\mathrm{sep}}(v) = V_v \cap V_{p(v)}$, and $V_{\mathrm{other}}(v) = V_{\mathrm{visited}}^{\mathrm{before}}(v) \setminus V_v$.

## Summary of Result (`outcome: proved`)

Full self-contained proof in `PROOF.md`:

1. **Exact reduction to $1 \mid \mathrm{outtree} \mid \sum w_v C_v$ for fixed root $r$:** By the running-intersection property, $V_{\mathrm{new}}(v)$ ($v \neq r$) partitions $V \setminus V_r$ (with $p_v = |V_{\mathrm{new}}(v)| \ge 1$ for maximal cliques). Setting $C_v = |V_r| + \sum_{u \preceq_\pi v} p_u$, both Algorithm 6's exact inner-loop count **(M0)** ($w_v = p_v s_v$, offset $p_v s_v (p_v + s_v)$) and §3.3's alternative objective **(M1)** $\sum s_v |V_{\mathrm{visited}}^{\mathrm{before}}(v)|$ ($w_v = s_v$, offset $s_v p_v$) reduce identically to single-machine weighted completion time on the rooted out-tree $T_r$, which is solved optimally by the classical block-contraction decomposition of Sidney (1975) and Lawler (1978) (proved self-containedly in `PROOF.md`).
2. **All-roots $O(m^2) \subseteq O(n w_d^2 + n^2 s_d)$ two-pass rerooting algorithm:** Storing only `(W, P, I)` integer triples per block (with exact $O(1)$ internal-cost concatenation $I(B_1 \cdot B_2) = I(B_1) + I(B_2) + P(B_1) W(B_2)$ and exact cross-multiplied ratio comparisons $W_1 P_2 \ge W_2 P_1$), a bottom-up pass followed by a top-down prefix/suffix merge pass computes the globally optimal root $r^*$ and traversal $\pi^*$ in $O(m \sum_v \deg_T(v)) = O(m^2)$ time and $O(m^2)$ space on the word RAM (all integers bounded by $n^3$), followed by one $O(m^2)$ linked-list reconstruction pass for $r^*$. Since $m \le n$, this runs in $O(n)$ time when $s_d = 0$ and $O(n^2) \subseteq O(n^2 s_d) \subseteq O(n w_d^2 + n^2 s_d)$ time whenever $s_d \ge 1$ (and component-by-component on disconnected graphs).
3. **Greedy suboptimality and rerooting separation:** On the `26`-vertex `4`-clique graph, largest-separator-first at root $c_0$ uses `702` iterations vs. `502` optimal at $c_0$ (and `782` middle), while rerooting to $c_2$ lowers the global optimum to **`438`** (order `[3, 0, 1]`). On the strictly maximal `4`-clique variant (`c3_max = c3 \ {14}`, $p_v \ge 1$ both ways), root $c_0$ separates `530 < 690` and rerooting to $c_2$ gives **`474`**.

## Literature & Novelty Check

Independent prior-art review completed `2026-12-27T06:17Z`:
- Publisher VoR (`36` pp., `pp. 353–388`, `2,305,342` B, SHA `2ae6b06b…fb42`) matches self-deposit `arXiv:1401.4609` byte-for-byte; `0` errata/corrigenda/retractions.
- Citation coverage: `29` Crossref citations, `65` OpenAlex citations (`2026:5, 2025:2`), `31/31` OpenCitations v2 citations, `64/64` Semantic Scholar citations (through Dec 2026), and `31/31` OpenCitations v2 citations of the *ICAPS 2011* precursor (`10.1609/icaps.v21i1.13465`).
- Full-text scans of `15` disjoint non-self non-VoR open-access PDFs (`634` pp. total), including Planken's `200`-page 2013 TU Delft PhD thesis (*Algorithms for Simple Temporal Reasoning*, `doi:10.4233/uuid:2e41be6a-5220-421c-bef8-bbb8f91c128f`), which explicitly still defers optimal clique-tree ordering to future work, plus Dec 2026 algebraic path work (`arXiv:2612.32549`), ESA 2016, TALG 2018, and multiagent STP follow-ups; `0/900` relevant local snapshot hits, `0` matching registry entries, and `0` prior proofs applying Sidney/Lawler scheduling or two-pass all-roots rerooting to `Snowball–Separators`.
- **Disclosed residuals:** Classical fixed-root $1 \mid \mathrm{outtree} \mid \sum w_v C_v$ belongs to Sidney (1975) and Lawler (1978); closed-access papers (e.g., ACM supernodal APSP 2020, Springer/Elsevier 2014–2024 follow-ups) and some unavailable index queries were not full-text scanned.

## Verification

Command:
```text
.venv/bin/python -B -W error -u targets/planken-jair3509-snowball-sep-ordering/verify.py
```

Verbatim stdout (exit code `0`):
```text
CLEAN_PLANKEN12_SNOWBALL_ORD_OK AST_SELF_AUDIT=PASS nodes=5419 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | RIP_OK=True APSP_MATCH=True STAR_CHECKS=162 | PLANKEN4_R0=(502,702,782) BEST_M0=438(r=2,ord=[3, 0, 1]) BEST_M1=176(r=0) | MAX4_R0=(530,690) BEST_M0=474(r=2) BEST_M1=164(r=0) | M1_S0_OK=True | M0=[(5, 292, 0), (5, 217, 1), (6, 650, 1), (6, 1959, 2), (6, 773, 4), (5, 327, 2)] | M1=[(5, 80, 0), (5, 179, 0), (6, 235, 0), (6, 541, 3), (6, 324, 2), (5, 126, 2)] | ALL_CHECKS_PASSED
```

AST self-audit disclosures (all confined to `ast_self_audit`, zero runtime float/complex/forbidden calls): `open` (`Name`, L30), `complex` (`Name`, L59; `Str`, L60, L74), `float` (`Name`, L59; `Str`, L60, L74), `divmod`/`eval`/`exec`/`pow`/`round` (`Str`, L74).

## Scope and Non-Claims

- Completely settles exact optimal root and traversal ordering of a **fixed clique tree $T$** of maximal cliques for `Snowball–Separators` under both exact inner-loop count **(M0)** and §3.3's alternative objective **(M1)** in $O(m^2) \subseteq O(n w_d^2 + n^2 s_d)$ word-RAM time.
- Does **not** claim optimal *choice of tree decomposition / clique tree $T$* itself (which is `NP`-hard via treewidth), optimal elimination ordering $d$, or cache/constant-factor runtime minimization beyond the exact **(M0)** and **(M1)** cost models.
- Planken (2013) thesis (`doi:10.4233/uuid:2e41be6a-5220-421c-bef8-bbb8f91c128f`) also defers this question to future work.
- Nothing in this file or `PROOF.md` has been externally peer-reviewed or formalized in Lean 4.
