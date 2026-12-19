# Blind Audit: `targets/hmr-1408.1461-dord3-npc`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; independently verified by exact zero-float computation)

## 1. Primary Source Verification (`arXiv:1408.1461v1`)

Checked directly against the arXiv TeX source `1408.1461v1` (Pavol Hell, Bojan Mohar, and Arash Rafiey, *"Ordering without forbidden patterns"*, *ESA 2014*, LNCS 8737:554–565):
- **Induced ordered subgraphs (`paper.tex` Abstract L90–96):** $\mathrm{ORD}(\mathcal{F})$ asks for a linear ordering of $V(H)$ avoiding every pattern in $\mathcal{F}$ as an induced ordered subgraph.
- **Open question (`paper.tex` §Conclusion L1473–1490):** Verbatim match (noting the TeX macro `\DORD` renders as `DiOrd` and L1490 prints `$\mathcal{D} \in \mathcal{D}_3$` for `$\mathcal{F} \subseteq \mathcal{D}_3$` / `$\mathcal{F} \in \mathcal{D}_3$`). The paper's cited digraph examples (`[adjust-interval]`, `[arash]`) are general loopless digraphs permitting digons (opposite arcs).
- **Scope exclusions:** Honestly notes that digons are used and the strictly narrower *oriented-graph* variant (forbidding digons in both $H$ and $\mathcal{F}$) and undirected dichotomy conjecture (L1492–1493) are not addressed.

## 2. Line-by-Line Proof Audit

- **Pattern set $\mathcal{F} = \mathcal{F}_1 \cup \mathcal{F}_2 \subseteq \mathcal{D}_3$ (L11–30):**
  - $\mathcal{F}_1$: all $3 \times 3 = 9$ loopless $3$-vertex ordered digraphs on $\{1, 2, 3\}$ with digon $\{1, 3\}$ and neither $\{1, 2\}$ nor $\{2, 3\}$ a digon.
  - $\mathcal{F}_2$: the $4$ non-monotone orderings $P_1, P_2, P_3, P_4$ of a pure directed $2$-path $x \to y \to z$ (no digons, no arc between $x$ and $z$, $y \neq 2$).
  - Disjoint ($\mathcal{F}_1 \cap \mathcal{F}_2 = \emptyset$), $|\mathcal{F}| = 13$. Exact.
- **$\mathsf{NP}$ membership (L42–43):** Certificate is a linear ordering of $V(H)$; $O(N^3)$ triple check against fixed $13$-element $\mathcal{F}$. Airtight.
- **$\mathsf{NP}$-hardness via $\mathrm{Betweenness}$ (L45–96):**
  - Invalid triples with repeated vertices map to the fixed $9$-vertex NO-instance $H_0$ from $V_0 = \{0, 1, 2\}, \mathcal{T}_0 = \{(0, 1, 2), (1, 0, 2)\}$.
  - General instance $(V, \mathcal{T})$ ($n = |V|, m = |\mathcal{T}|$) maps to loopless $H$ on $n + 3m$ vertices, $8m$ arcs: ground set $V$ (independent), $3$ private clones $a'_j, b'_j, c'_j$ per triple with digons to $a_j, b_j, c_j$ and single arcs $a'_j \to b'_j \to c'_j$.
  - *Structural Observations 1 & 2 (L64–67):* Digons occur iff $\{x, y\} = \{v, c\}$ ($c \in C(v)$); single arcs form $m$ vertex-disjoint pure directed $2$-paths, so no other $3$-vertex subset can induce a pattern in $\mathcal{F}_2$. Airtight.
  - *Completeness ($\Rightarrow$, L75–80):* Placing each block $B(v) = \{v\} \cup C(v)$ contiguously in the $\pi$-order with $v$ first guarantees: (i) any $x \prec y \prec z$ with digon $\{x, z\}$ has $x = v, z \in C(v), y \in C(v)$, making $\{x, y\}$ a digon (hence $\notin \mathcal{F}_1$); (ii) each $\{a'_j, b'_j, c'_j\}$ inherits the $\pi$-order of $(a_j, b_j, c_j)$, placing $b'_j$ strictly between $a'_j$ and $c'_j$ (hence $\notin \mathcal{F}_2$). Airtight.
  - *Soundness ($\Leftarrow$, L82–96):* If $x \prec y \prec z$ with $x, z \in B(v)$ and $y \notin B(v)$, then $y$ forms no digon with $B(v)$; if $v \in \{x, z\}$ then $(x, y, z) \in \mathcal{F}_1$; if $v \notin \{x, z\}$ then either $y \prec v$ giving $(x, y, v) \in \mathcal{F}_1$ or $v \prec y$ giving $(v, y, z) \in \mathcal{F}_1$ (exhaustive over all 4 positions of $v$ relative to $x \prec y \prec z$). Hence all blocks $B(v)$ are pairwise disjoint contiguous intervals; restricting $\prec$ to $V$ yields $\pi$, and $\mathcal{F}_2$-freeness on $\{a'_j, b'_j, c'_j\}$ forces $b_j$ strictly between $a_j$ and $c_j$ in $\pi$. Airtight.

## 3. Independent Zero-Float Verification

Written and executed from scratch (pure `int`, zero floats, BEFORE inspecting `verify.py`):
1. **Exact raw bit-level solver (`solve_dord_raw` with 1-step exact $\mathcal{F}$-pattern forward-checking, zero proof assumptions):** Verified exact equivalence between $\mathrm{Betweenness}$ and $\mathrm{DORD}(\mathcal{F})$ across 8 YES/NO instances (6 to 14 vertices, including $H_0$ on 9v and cyclic 3-triple NO on 12v), plus verified both soundness extraction and completeness construction on all YES instances.
2. **Fixed NO-instance $H_0$ (9 vertices):** Confirmed 0 $\mathcal{F}$-free orderings across all $9! = 362{,}880$ permutations.
3. **Target `verify.py` (inspected post-audit):** Pure `int` zero-float script; ran `.venv/bin/python -B -W error -u targets/hmr-1408.1461-dord3-npc/verify.py` -> `PASS`.

## 4. Minor Non-Blocking Notes

- In `paper.tex` L60, the source macro `\DORD` renders as `DiOrd` (`\hbox{\sc DiOrd}`), whereas `TARGET.md` and `PROOF.md` write `DORD` matching the macro name (completely clear and unambiguous).
