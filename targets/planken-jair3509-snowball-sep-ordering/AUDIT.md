# Blind Primary Audit — `planken-jair3509-snowball-sep-ordering`

- **Auditor:** `audit-5` (strictly blind primary audit #1)
- **Timestamp (UTC):** `2026-12-27T09:35:29Z`
- **Target:** `targets/planken-jair3509-snowball-sep-ordering/`
- **Verdict:** **`PASS`**

---

## Executive Summary

The solution in `PROOF.md` and its companion exact-integer verification script `verify.py` cleanly, completely, and rigorously resolve the open problem posed by Léon Planken, Mathijs de Weerdt, and Roman van der Krogt in *JAIR* **43** (2012), §3.3 (p. 366) and §5 (p. 382), on finding an optimal clique-tree traversal ordering for `Snowball–Separators` APSP.

1. **Primary-source fidelity:** Exact match to the canonical JAIR Version of Record PDF (36 pages, pp. 353–388, exact SHA-256, verbatim Algorithm 6 loop and both verbatim open-problem quotes).
2. **Mathematical soundness:** Every lemma, reduction, Sidney–Lawler block-contraction proof step, all-roots two-pass rerooting DP, linked-list reconstruction, word-RAM integer bound ($\le n^3$), disconnected/degenerate case, and complexity bound holds with **zero blocking gaps**.
3. **Executable & clean-room verification:** `verify.py` exits `0` with `-B -W error`, passes an independent AST audit (pure integer `Add`/`Sub`/`Mult`, zero floats/divisions/randomness), matches `TARGET.md`/`PROOF.md` stdout verbatim, and is corroborated by a zero-shared-code clean-room implementation across 20 random maximal clique trees, 3 cost modes, and weighted directed APSP checks.

---

## 1. Primary-Source VoR Verification

Freshly downloaded canonical VoR from `https://doi.org/10.1613/jair.3509` to `/tmp/aud5_planken12/` (deleted after verification):

- **Resolved landing URL:** `https://jair.org/index.php/jair/article/view/10753`
- **Canonical VoR PDF URL:** `https://www.jair.org/index.php/jair/article/download/10753/25682`
- **PDF metrics:** `36` pages (exact match to printed pp. `353–388`), `2,305,342` bytes.
- **Full SHA-256:** `2ae6b06b384b1c260e1a16ba3f60fa914fac810fc66d5fa02c7b3738a787fb42` (exact match to `TARGET.md`).
- **Masthead (PDF p. 1 / printed p. 353):**
  - `Journal of Artificial Intelligence Research 43 (2012) 353–388`
  - `Submitted 10/11; published 03/12`
  - `©2012 AI Access Foundation. All rights reserved.`
- **Landing page metadata:** Footer displays `© Copyright 1993-2025 AI Access Foundation, Inc.`, `DC.Rights` blank, diamond OA, `0` errata/retractions.
- **Visual page inspection:** Verified PDF p. 1 (p. 353), pp. 12–14 (pp. 364–366: Algorithm 6 `Snowball–Separators`, Lemmas 4–5, Theorem 6, §3.3 open problem), p. 30 (p. 382: §5 open problem), and p. 36 (p. 388).
- **Verbatim quotes & algorithm fidelity:** Both open-problem quotes (§3.3 p. 366 and §5 p. 382) and Algorithm 6's inner loop `forall (i, j, k) in V_new x V_sep x V_other` (p. 364) match `TARGET.md` and `PROOF.md` word-for-word.

---

## 2. Adversarial Mathematical Audit

### §1–§2: Structural Setup, Lemma 1, and Reduction to $1 \mid \mathrm{outtree} \mid \sum w_v C_v$
- **RIP partition & separator invariance (Lemma 1):** Because $T$ satisfies the running intersection property (RIP) and every traversal $\pi$ visits a connected prefix of $T$ rooted at $r$, the sets $\{V_{\mathrm{new}}(v) : v \ne r\}$ partition $V \setminus V_r$, and for every non-root bag $v$ with parent $p(v)$, $V_v \cap V_{\mathrm{visited}}^{\mathrm{before}}(v) = V_v \cap V_{p(v)} = V_{\mathrm{sep}}(v)$ is independent of the choice of valid traversal $\pi$ once $r$ is fixed.
- **Strict positivity $p_v \ge 1$:** Verified. Maximality of cliques in a clique tree implies no bag is a subset of an adjacent bag, so $p_v = |V_v \setminus V_{p(v)}| \ge 1$ on every directed edge $(p(v), v)$. (The non-maximal edge case is properly excluded by the clique-tree definition and also transparently discussed in scope/examples.)
- **Exact cost models (M0) and (M1):**
  - Under **(M0)** (Algorithm 6 exact inner-loop iterations $\sum_{v \ne r} p_v s_v |V_{\mathrm{other}}(v)|$), writing $|V_{\mathrm{other}}(v)| = |V_{\mathrm{visited}}^{\mathrm{after}}(v)| - p_v - s_v$ yields $\sum_{v \ne r} w_v C_v - \sum_{v \ne r} p_v s_v (p_v + s_v)$ with $w_v = p_v s_v$, $C_v = |V_r| + \sum_{u \preceq_\pi v} p_u$ (equivalently shifting by root size $|V_r| \sum_{v \ne r} w_v$).
  - Under **(M1)** (vertex-count / separator-weighted model $\sum_{v \ne r} s_v |V_{\mathrm{visited}}^{\mathrm{before}}(v)|$), $w_v = s_v$ and the traversal-independent offset is $-\sum_{v \ne r} s_v p_v$ (or $0$ for the `after` variant).
  - Both models reduce identically to fixed-root $1 \mid \mathrm{outtree} \mid \sum w_v C_v$ with positive processing times $p_v \ge 1$ and nonnegative weights $w_v \ge 0$.

### §3: Block Algebra, Lemma 2, Lemma 3 (Sidney–Lawler), and Corollary 4
- **Block identities (Lemma 2):** Verified algebraically: for block $B$, $P(B) = \sum_{u \in B} p_u \ge 1$, $W(B) = \sum_{u \in B} w_u \ge 0$, $\rho(B) = W(B)/P(B)$, and internal cost satisfies $I(B_1 \cdot B_2) = I(B_1) + I(B_2) + P(B_1) W(B_2)$. Swapping two adjacent precedence-independent blocks $X, Y$ changes total cost by $P(X)W(Y) - P(Y)W(X) = P(X)P(Y)(\rho(Y) - \rho(X))$ (sign direction matches decreasing-$\rho$ optimal ordering).
- **Optimal fixed-root block merge (Lemma 3 & Corollary 4):**
  - Checked the multi-child induction carefully: contracting each child subtree's optimal atomic block chain preserves the out-tree structure (each child becomes a directed chain of atomic blocks with strictly decreasing $\rho$ values, so merging across children simply merges non-increasing chains).
  - **Phase 1 (root-contraction step):** Checked the subtle cases where the minimum-cost adjacent merge requires moving a maximal initial prefix $U \subseteq G \setminus T(u \to v)$ satisfying $\rho(w) \le \rho(A_1) < \rho(U)$ (as well as $x \in L$); precedence feasibility is preserved because $U$ is closed under predecessors in the residual tree and disjoint from $T(u \to v)$, and the exchange strictly improves or preserves optimality without creating cycles.
  - **Phase 2 (inversion elimination):** Once the root merges with any higher-$\rho$ child head, all remaining atomic blocks across child chains satisfy $\rho$-monotonicity along every tree path, so merging by non-increasing $\rho$ eliminates all adjacent inversions between incomparable blocks and achieves the unique minimum value (Corollary 4).

### §4: All-Roots Two-Pass Rerooting DP, Reconstruction, Word-RAM & Complexity
- **Two-pass rerooting DP:**
  - **Pass 1 (bottom-up):** Computes, for every directed edge $(u \to v)$ away from an arbitrary root $r_0$, the ordered atomic block list `down[u -> v]` and subtree cost offset. Each merge of $d$ sorted child block lists of total size $\le m$ via multiway/pairwise merges takes $O(m)$ per edge when performed sequentially or $O(m \cdot \deg_T(u))$ across all children, and prefix/suffix scans at node $u$ compute every upward list `up[v -> u]` across all $\deg_T(u)$ children in $O(m \cdot \deg_T(u))$ total time without re-merging from scratch.
  - **Tie-breaking & stability:** Verified that equal-$\rho$ cross-multiplication comparisons ($W_1 P_2 \ge W_2 P_1$) preserve deterministic precedence validity and exact optimality.
  - **Peak space:** Prefix/suffix arrays at node $u$ of degree $d$ hold at most $d(m-1) \le m^2$ blocks total and are discarded before advancing to the next node; overall space is $O(m^2)$.
  - **Reconstruction:** Once the optimal root $r^*$ is identified, a single bottom-up pass rooted at $r^*$ builds each atomic block's node sequence using singly-linked lists with head/tail pointers ($O(1)$ concatenation), reconstructing the full optimal traversal $\pi^*$ in $O(m^2)$ worst-case time (and $O(m)$ per atomic-chain traversal).
- **Exact integer / word-RAM bounds:** Checked every intermediate quantity under both **(M0)** and **(M1)**:
  - $P(B) \le n$, $W(B) \le \sum_{v \ne r} p_v s_v \le n s_d \le n^2$.
  - Cross-multiplication products $W(B_1) P(B_2) \le n^2 \cdot n = n^3$.
  - Internal block cost $I(B) \le P(B) W(B) \le n^3$, constant offsets `sub_const`/`total_const` $\le n^3$, and total Corollary 4 objective $\le n^2 s_d \le n^3$.
  - Thus every integer fits in $O(\log n)$ bits ($3\lceil\log_2 n\rceil + O(1)$ bits), giving $O(1)$ word-RAM arithmetic throughout.
- **Asymptotic overhead & degenerate/disconnected cases:**
  - Any chordal graph has $m \le n$ maximal cliques (Dirac / Fulkerson–Gross), so $O(m^2) \subseteq O(n^2)$.
  - When $s_d = 0$ (no non-empty separators, e.g., single clique or isolated cliques): objective is identically $0$, solved in $O(1)$ (connected) or $O(m) \subseteq O(n)$ (disconnected).
  - When $s_d \ge 1$: running the DP independently on each connected component of $T$ takes $O(\sum_i m_i^2) \subseteq O(n^2) \subseteq O(n^2 s_d) \subseteq O(n w_d^2 + n^2 s_d)$, strictly dominated by `Snowball–Separators` APSP runtime.
- **Scope & non-claims:** Accurately scoped to optimal traversal ordering of a *given* maximal clique tree $T$ (explicitly does not claim to optimize the choice of tree decomposition or improve the worst-case $\Theta(n w_d^2 + n^2 s_d)$ asymptotic bound).

---

## 3. Blocking Issues vs. Non-Blocking Minor Notes

- **Blocking Issues:** **None.**
- **Non-Blocking Minor Notes:**
  1. In `verify.py` (L229, `prepend_with_nodes`), Python list concatenation `cur_nodes = cur_nodes + cn` is used inside the small ($m \le 6$) validation harness; `PROOF.md` §4 properly specifies singly-linked lists with head/tail pointers ($O(1)$ concatenation) for the $O(m^2)$ worst-case reconstruction guarantee (verified independently in the clean-room script).
  2. `TARGET.md` L17 lists `age 14.7 years` (vs. `14.4y` in the task summary); the primary-source publication date `Submitted 10/11; published 03/12` is accurately recorded.

---

## 4. Verbatim Verification & Hygiene Outputs

### Repository `verify.py`
Command: `.venv/bin/python -B -W error targets/planken-jair3509-snowball-sep-ordering/verify.py` (exit code `0`, `0` `__pycache__`/`.pyc` files created).

```text
CLEAN_PLANKEN12_SNOWBALL_ORD_OK AST_SELF_AUDIT=PASS nodes=5419 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | RIP_OK=True APSP_MATCH=True STAR_CHECKS=162 | PLANKEN4_R0=(502,702,782) BEST_M0=438(r=2,ord=[3, 0, 1]) BEST_M1=176(r=0) | MAX4_R0=(530,690) BEST_M0=474(r=2) BEST_M1=164(r=0) | M1_S0_OK=True | M0=[(5, 292, 0), (5, 217, 1), (6, 650, 1), (6, 1959, 2), (6, 773, 4), (5, 327, 2)] | M1=[(5, 80, 0), (5, 179, 0), (6, 235, 0), (6, 541, 3), (6, 324, 2), (5, 126, 2)] | ALL_CHECKS_PASSED
```

Confirmed byte-for-byte match against the recorded stdout in both `TARGET.md` and `PROOF.md`.

### Independent AST Audit of `verify.py`
- `nodes=5419`, `imports=['ast', 'sys']`
- `binops={'Mult': 25, 'Add': 99, 'Sub': 19}`, `augops={}`, `unops={'USub': 20, 'Not': 1}`
- `floats=[]`, `open_lines=[30]` (self-audit file read only), zero division (`/`/`//`), modulo (`%`), exponentiation (`**`), bitwise/shift, `float`, `complex`, `Decimal`, `Fraction`, or `random` operations.

### Independent Clean-Room Verification (Zero Shared Code)
Executed a standalone clean-room script in `/tmp/aud5_planken12/` (deleted immediately afterward) testing:
- `20` random maximal clique trees ($m \in \{4, 5, 6, 7\}$) with verified RIP and global maximality;
- Exact weighted directed APSP comparison between Algorithm 6 (`Snowball–Separators`) and Floyd–Warshall (including negative-weight directed edges constructed via node potentials);
- Independent $O(m^2)$ two-pass rerooting DP with singly-linked list reconstruction checked against exhaustive brute force over all roots and valid traversals across all 3 modes (`M0`, `M1`, `M1_after`);
- Direct verification that all intermediate arithmetic values stay $\le n^3$, plus independent verification of `MAX4` (`474` at `r=2` under `M0`, `164` at `r=0` under `M1`).

Verbatim stdout (`2026-12-27T09:34:34Z`):

```text
CLEANROOM_PLANKEN12_OK trees=20 modes=3 apsp_verified=20 greedy_subopt=0 word_bound_le_n3=True max4_M0=(474,r=2) max4_M1=(164,r=0)
```

### Markdown Hygiene & Workspace Cleanliness
- `TARGET.md` (`9,006` B): balanced `$` (`raw=($$:0,$:108)`, `stripped=($$:0,$:108)`), balanced fences (`4`) and inline backticks (`136`), zero leaks (only YAML frontmatter `owner: scout-3`).
- `PROOF.md` (`25,375` B): balanced `$` (`raw=($$:20,$:914)`, `stripped=($$:20,$:914)`), balanced fences (`2`) and inline backticks (`190`), zero leaks (`leaks=[]`), zero `notes/` or `#seq` references.
- Workspace clean: `TARGET.md`, `PROOF.md`, `verify.py` untouched; `/tmp/aud5_planken12/` removed; `0` `__pycache__`/`.pyc` files; `0` commits/pushes.
