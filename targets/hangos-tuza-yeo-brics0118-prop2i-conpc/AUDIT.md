# Blind Adversarial Audit Report: `hangos-tuza-yeo-brics0118-prop2i-conpc`

- **Auditor:** `n2-audit-11` (temporary Neon blind auditor; `notes/` completely unread)
- **Date (UTC):** 2026-12-29
- **Verdict:** **PASS**
- **Label:** `"written proof, internally audited"` (not peer-reviewed; not Lean-formalized)

## SHA-256 Hashes

| File | SHA-256 | Notes |
|---|---|---|
| `targets/hangos-tuza-yeo-brics0118-prop2i-conpc/TARGET.md` | `e76dfd6f4b8ff16522565815488a741db4073313d0d6d608a8aaa3c499e8eccb` | Audited, unmodified |
| `targets/hangos-tuza-yeo-brics0118-prop2i-conpc/PROOF.md` | `3130dc4fce9c8cf393ced6dd473bd85162aaeea8cb89e9a1972cb561e81152ed` | Audited, unmodified |
| `targets/hangos-tuza-yeo-brics0118-prop2i-conpc/verify.py` | `a165c659f75561bbb7321684e0c9e7197eaaec3ea6e9f08d22eec8f867c0d87b` | Audited, executed, unmodified |
| `targets/hangos-tuza-yeo-brics0118-prop2i-conpc/notes/check-1.md` | `62713269f167744381e852ed14088bfbd12831814505bd351273cbb40a4b146c` | **Not read** (blind audit) |
| `targets/hangos-tuza-yeo-brics0118-prop2i-conpc/notes/novelty-g2-watch-2.md` | `c67907802c0af5c8c845e86b9033d54cbe7db19c5f06238f8e9e6065a5d3a437` | **Not read** (blind audit) |
| `BRICS-RS-01-18.pdf` (`https://www.brics.dk/RS/01/18/BRICS-RS-01-18.pdf`, 200,925 B, 30 PDF pp.) | `2ef7a10da955a450bf917df231ee3e38a6a08d92786f01abea1920e76e06dd8` | Primary source PDF downloaded to auditor scratch and read directly |

---

## 1. Primary-Source Statement Fidelity

Verified directly against `BRICS-RS-01-18.pdf` (K. M. Hangos, Zs. Tuza, A. Yeo, *"Some Complexity Problems on Single Input Double Output Controllers"*, BRICS Report Series RS-01-18, ISSN 0909-0878, `Version of 2001–5–18`, 27 printed pp. / 30 PDF pp.):

- **Section 3 structural assumptions (printed pp. 4–5, PDF pp. 6–7):** Exact match. A (di)graph $G = (V, E)$ with given bipartition $X \cup Y = V$, $X \cap Y = \emptyset$, $X$ independent, $|Y| = 2|X|$, all $X$–$Y$ arcs oriented $X \to Y$ in the directed case (oppositely oriented arcs allowed inside $Y$). A *feasible* $P_3$ is a length-2 path (3 distinct vertices, need not be induced) containing precisely one vertex of $X$, with consecutive orientation $x \to y_1 \to y_2$ when $x$ is a starting vertex (and alternating $y_1 \leftarrow x \to y_2$ when $x$ is the middle vertex). Every vertex is assumed w.l.o.g. to lie in at least one feasible $P_3$.
- **Section 3.2 definitions & Proposition 2(i) (printed pp. 8–9, PDF pp. 10–11):** Exact match.
  - Verbatim (p. 8 / PDF p. 10): *"We call a set $A \subset V$ strongly $P_3$-independent if no two of its vertices are contained in the same feasible $P_3$ of $G$."*
  - Verbatim (p. 9 / PDF p. 11): *"For $A \subset V$, let $\mathcal{P}(A)$ denote the set of vertices $v \in V$ for which there exists some $w \in A$ and a feasible $P_3$ in $G$ containing both $v$ and $w$. Then $A \subseteq \mathcal{P}(A)$, by the choice $w = v$ for each $v \in A$."*
  - Verbatim Proposition 2 (p. 9 / PDF p. 11): *"If $G$ is $P_3$-partitionable, then each of the following conditions is satisfied for all strongly $P_3$-independent sets $A \subset V$. (i) $|\mathcal{P}(A)| \ge 3|A|$."*
- **Open complexity question (printed p. 9 / PDF p. 11):** Verbatim match to the quoted sentence in `TARGET.md` L15 and `PROOF.md` L24:
  - *"Though we do not know the time complexity of testing (i) in general, we can prove the following related assertion."*
  - **Proposition 3:** *"It can be tested in polynomial time whether the condition (i) of Proposition 2 holds for all subsets $A \subseteq X$."*
- **Non-assumption of `(*)`:** Confirmed. Neither Proposition 2 nor Section 3.2 assumes the Neighborhood-Matching Condition `(*)` (indeed, the paragraph immediately following Proposition 2 discusses sets violating `(*)`, and the remark after Proposition 3 compares `(i)` on subsets of $X$ against `(*)`). `TARGET.md` and `PROOF.md` also accurately disclose that the reduced instances violate `(*)` on $X^* \cup X^+$ ($n(X^* \cup X^+) = |Z^*| = a$, $m(X^* \cup X^+) = a$, so $2a < 2(a + b)$ since $b \ge 1$).
- **Rest of report checked (PDF pp. 12–30):** No later section resolves or alters the complexity of Proposition 2(i). (Age: 2001-05-18 to 2026-12-28 is 25.6 years, accurate.)

---

## 2. Line-by-Line Mathematical Audit

- **Section 3 (`coNP` membership, L36–45):** Verified. Because the bipartition $(X, Y)$ is given and $X$ is independent with all $X$–$Y$ arcs directed $X \to Y$, enumerating all unordered pairs of distinct (out-)neighbors of each $x \in X$ and all ordered pairs $(y_1, y_2)$ with $y_1 \in N^{(+)}(x)$ and $y_2 \in N^{(+)}(y_1) \cap (Y \setminus \{y_1\})$ captures all and only feasible $P_3$'s in $O(|X||Y|^2) \le O(|V|^3)$ time. The conflict graph $H$ captures strong $P_3$-independence as independence in $H$ and (via assumption (5)) $\mathcal{P}(A) = N_H[A]$. A subset $A \subset V$ certifies `¬TEST-(i)` in polynomial time. Note also that the instance assumptions (1)–(5) are polynomial-time checkable, so `TEST-(i)` $\in \mathrm{coNP}$ holds as a full language (and complementation with `¬TEST-(i)` is sound).
- **Section 4.1 (Claim 1, L52–66):** Verified. For simple $F = (U, W)$ with $n_0 \ge 2$, $m_0 \ge 1$, $1 \le q \le m_0$, setting $p = 2m_0 + 3$, $n = n_0 + 2p \ge 12$, $M = 2m_0 + p = 4m_0 + 3 \ge 7$, $k = q + p$ gives $6 \le k < M$ and $2k - M - 2 = 2q + 1 \ge 3$. Each edge yields two mutually exclusive 2-conjunctions on distinct variables summing to $1$ iff the edge crosses the cut; the $p$ disjoint padding conjunctions $(w_r \wedge w_r')$ are simultaneously satisfied by setting them all true and contribute $\le p$ otherwise. Thus $\max_\tau \mathrm{sat}(\tau) = \mathrm{maxcut}(F) + p$.
- **Section 4.2 (Parameters & construction, L67–103):** Verified. $L = 3M + 1 \ge 22$, $D = 2nL + M \ge 535$, $a = 2q + 1 \ge 3$ (so $z_1$ exists), $b = nL + M - k + 1 \ge nL + 1 \ge 265$. Exact algebraic checks:
  - (1) $a + 2b = (2k - M - 2) + (2nL + 2M - 2k + 2) = 2nL + M = D$.
  - (2) $2a + b = (4k - 2M - 4) + (nL + M - k + 1) = nL - M + 3k - 3$.
  - (3) $2a + b = n(3M + 1) - M + 3k - 3 \ge 5M + 2 \ge 37 > 0$.
  All 9 vertex groups are pairwise disjoint; distinctness of variables in each $C_j$ prevents duplicate arcs; no loops, parallel edges, or antiparallel arcs occur.
- **Section 4.3 (Structural invariants & size, L104–116):** Verified. Strictly 3-layered simple DAG ($X \to L_2 \to L_3$), $|X| = nD + a + b$, $|Y| = (2nD + a) + (2nL + M) = 2|X|$, and every vertex is explicitly covered by a valid feasible $P_3$. Polynomial bounds $|V| = O((n_0 + m_0)^2 m_0)$ and $|E| = O((n_0 + m_0)^3 m_0^2)$ are correct. (Bonus check: every reduced instance is also weakly connected and both $\mathsf{E}$-free and $\mathsf{E}'$-free, since $N(X) = L_2$ is independent and no vertex of $L_2$ has two $X$-neighbors of degree $\ge 2$; this does not conflict with Theorem 2 of BRICS RS-01-18 because the instances fail `(*)` and are all non-$P_3$-partitionable.)
- **Section 4.4 (Claim 2, L117–134):** Verified. Strict 3-layering forces every undirected or directed feasible $P_3$ to be either $y_1 - x - y_2$ ($y_1, y_2 \in L_2$ distinct) or $x - y_1 - y_2$ ($y_1 \in L_2, y_2 \in L_3$). Hence $G_{\mathrm{dir}}$ and $G_{\mathrm{und}}$ share identical feasible $P_3$'s and identical conflict graph $H$. Exhaustive case-split over $x_{i,d}$, $x_s^*$, $x_r^+$ (using $L_3 \neq \emptyset$ so all pairs in item 5 appear) matches items 1–5 exactly, with no spurious edges.
- **Section 4.5 (Claim 3, L135–208):** Verified.
  - **Forward ($\Leftarrow$):** $A$ avoids $X$ and $X^* \cup Z^* \cup X^+$ (so $A \subsetneq V$), satisfies Claim 2 independence on all 5 edge classes, has $|A| = nD + nL + t^*$, and achieves $\mathcal{P}(A) = V$ (even $\mathcal{P}(A) \subseteq V$ suffices). Using (2), $|V| - 3|A| = (2a + b) - nL + M - 3t^* = 3(k - t^* - 1) \le -3 < 0$ for $t^* \ge k$. (Note: this even yields $|A| = |V|/3 + (t^* - k + 1) > |V|/3$, simultaneously violating Proposition 2(ii).)
  - **Converse ($\Rightarrow$):** Additivity of $\Delta(S) = |\mathcal{P}(A) \cap S| - 3|A \cap S|$, trivial bound $\Delta(S) \ge -2|A \cap S| \ge -2|S|$, and triangle bound $\Delta(V_i) \ge 0$ (4) are exact (even for arbitrary mixtures of $x_{i,d}, t_{i,d}, f_{i,d}$ and partial picks in $V_i$).
    - *Case 1a* ($A \cap L_3 = A \cap (X^* \cup Z^* \cup X^+) = \emptyset$): $\Delta(V) \ge \sum_i \Delta(V_i) \ge 0$.
    - *Case 1b* ($A \cap L_3 = \emptyset$, $A \cap (X^* \cup Z^* \cup X^+) \neq \emptyset$): $\Delta(L_3) = a + 2b$; partitioning $X^* \cup Z^* \cup X^+$ into $a - 1$ edges $P_s$ (each $\Delta \ge -1$) and the $(b + 2)$-vertex star $P_1$ centered at $z_1$ ($\Delta = b - 1 \ge 0$ if $z_1 \in A$, else $\Delta \ge 1 - 2u \ge -(2b + 1)$ for $u \in [1, b + 1]$) gives $\Delta(V) \ge (a + 2b) - (a - 1) - (2b + 1) = 0$. This also rigorously establishes Proposition 3 ($|\mathcal{P}(A)| \ge 3|A|$ for every $A \subseteq X$, all of which are strongly $P_3$-independent).
    - *Case 2* ($A \cap L_3 \neq \emptyset$): $\Delta(X^* \cup Z^* \cup X^+) = 2a + b$. The trichotomy of Subcases 2a, 2b, and 2c (Types (A), (C+), (C-)) is exhaustive over all $i \in \{1, \dots, n\}$ and handles isolated variables as well as variables of pure polarity (since $U_i^+, U_i^-$ have size $L \ge 22$). Subcase 2a gives $\Delta(V) \ge (2a + b) + 3D - 2D > 0$. Subcase 2b (and its exact symmetric counterpart) gives $\Delta(V) \ge (2a + b) + 2D - 2D = 2a + b > 0$. In Subcase 2c, Type (A) has $\Delta(B_i) \ge 0$ (even with $x_{i,d}$ or mixed $t/f$ picks), while Types (C+) and (C-) have $\Delta(B_i) \ge L - 2L = -L$ (even with partial $|A \cap T_i| \in [1, D - 1]$). If $u \ge 1$, $\Delta(V) \ge 3(k - 1) + uL - 3M \ge 1 > 0$. If $u = 0$, the induced $\tau$ satisfies every $c_j \in A \cap C$ ($t \le t^*$) and puts all $M - t^*$ falsified $c_j$ into $(\mathcal{P}(A) \cap C) \setminus A$, giving $\Delta(C) \ge (M - t^* + t) - 3t \ge M - 3t^*$ and $0 > \Delta(V) \ge 3(k - t^* - 1)$, forcing $t^* \ge k$.
- **Section 4.6 (Conclusion, L209–212):** Verified. `MAX-CUT` $\le_p$ `¬TEST-(i)` yields `coNP`-hardness of `TEST-(i)`; combined with `coNP` membership, `TEST-(i)` is `coNP`-complete in both directed and undirected settings.

---

## 3. Computational Verification

### 3.1 Repository Verifier (`verify.py`)

- **Command executed:**
  ```
  .venv/bin/python -B -W error -u targets/hangos-tuza-yeo-brics0118-prop2i-conpc/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```
  ALL_CHECKS_PASSED AST_NODES=5655 P3_TRIPLES=225 PROP3_SUBSETS=8512 WITNESSES=12 MAXCUT_CASES=8 BLOCK_CONFIGS=320283 DFS_INDEP_SETS=528
  ```

### 3.2 Independent Clean-Room Sanity Checks

Wrote and ran a clean-room exact-integer verifier (`clean_audit.py` in the auditor's isolated scratch directory, no code copied from `verify.py`, no files added to `targets/`):

1. **BRICS RS-01-18 Example 1 ($\mathsf{E}$ and $\mathsf{E}'$):** Verified both directed and undirected feasible $P_3$ enumerations (4 triples in $\mathsf{E}$ for both; 3 directed and 4 undirected in $\mathsf{E}'$), confirming `{y1, y2, y4}` and all its pairs violate `(i)` in both, and `{x1, y2}`, `{x1, y4}` violate `(i)` in $\mathsf{E}'$ (while `{x1, y2}` satisfies `(i)` with $|\mathcal{P}| = 6$ in $\mathsf{E}$).
2. **Full unscaled `MAX-CUT` $\to G$ materialization:**
   - $K_2$ ($q = 1$): $n = 12, M = 7, k = 6, L = 22, D = 535, a = 3, b = 266, |X| = 6689, |Y| = 13378, |V| = 20067, |E| = 304684$, $440{,}305$ feasible $P_3$'s. Exhaustively checked Claim 1 over all $2^{12} = 4096$ assignments (including suboptimal padding).
   - $K_2 \sqcup K_1$ ($q = 1$, testing isolated vertices): $n = 13, M = 7, k = 6, L = 22, D = 579, a = 3, b = 288, |X| = 7818, |Y| = 15636, |V| = 23454, |E| = 356376$, $515{,}310$ feasible $P_3$'s. Exhaustively checked Claim 1 over all $2^{13} = 8192$ assignments.
   - For both, verified strict 3-layering, $|Y| = 2|X|$, weak connectivity, $\mathsf{E}$- and $\mathsf{E}'$-freeness, failure of `(*)` on $X^* \cup X^+$, full vertex coverage, tight $\Delta = 0$ on $X^* \cup X^+$ ($|\mathcal{P}| = 807$ and $873$), and direct $P_3$-streamed forward witnesses at $t^* = k$ ($\Delta = -3$) and $t^* = k - 1$ ($\Delta = 0$).
3. **Zero-symmetry brute-force DFS on 30-vertex materialized YES and NO instances** ($n = 2, M = 3, k = 3, L = 1, D = 3, a = 1, b = 3$): Confirmed exact equality of directed, undirected, and formula conflict graphs, Proposition 3 over all $2^{10} = 1024$ subsets of $X$, and exact minimum $\Delta$ across every independent set (YES: `74,365` independent sets, $\min \Delta = -3$; NO: `73,441` independent sets, $\min \Delta = 0$).
4. **Extended block-configuration check on real unscaled $(L, D, a, b)$** (including `x1`, `xD`, and mixed `tf` modes omitted by `verify.py`): Verified exact `min Δ` across 25 randomized `MAX-2-CONJ` instances ($n \in \{2, 3\}, M \in \{3, 4, 5\}$), explicit isolated-variable YES/NO instances ($n = 3$, variable 3 unused), and explicit $a = 3$ instances ($n = 2, M = 7, k = 6, L = 22, D = 95, b = 46$) across $t^* \in \{4, 5, 6, 7\}$ yielding $\min \Delta = 0, 0, -3, -6$ respectively.
5. **Additional `MAX-CUT` parameter/Claim 1 checks:** $K_3 \sqcup 2K_1$ ($q = 2, 3$) and $C_5$ ($q = 4, 5$). All passed (`CLEAN_AUDIT_ALL_PASSED`, exit code `0`).

---

## 4. Blocking Defects

None.

---

## 5. Minor Non-Blocking Nits

1. **`PROOF.md` L71 (asymptotic parenthetical):** States `D = O(m_0^2), a, b = O(m_0^2)`, which omits $n_0$ when $F$ has many isolated vertices ($n_0 \gg m_0$). `PROOF.md` L115 gives the correct `O((n_0 + m_0) m_0)` bounds, and polynomiality holds unconditionally.
2. **`PROOF.md` L50, L218 (citation):** Cites Karp (1972) for unweighted simple `MAX-CUT`; Karp (1972) proved weighted `MAX-CUT`, while unweighted `SIMPLE MAX-CUT` is Garey–Johnson–Stockmeyer (1976) / Garey–Johnson (1979, [ND16]).
3. **`PROOF.md` L20 (empty-graph edge case):** Notes "$A = V$ is never strongly $P_3$-independent since every vertex lies in a feasible $P_3$ of size $3$"; strictly, for $V = \emptyset$, $A = V = \emptyset$ is vacuously strongly $P_3$-independent, though $|\mathcal{P}(\emptyset)| = 0 \ge 0$ holds trivially anyway.
4. **`PROOF.md` (local symbol reuse):** `T_i` vs `T_{i,d}`; `u` used for a vertex of $F$, Subcase 1b star-leaf count, $u_{i,r}^\pm$, and Subcase 2c Type-(A) count; variables indexed $v_i$ ($i \in [n]$) in §4.2 after $v_u, w_r, w_r'$ in §4.1. All unambiguous in context.
5. **`TARGET.md` L10–15 (label formatting):** The header reads `Exact Open Problem (verbatim, BRICS RS-01-18 printed p. 9 / PDF p. 11)`, while L11 and L13 are accurate paraphrases/condensations spanning pp. 4–5 and 8–9 and only the quoted L15 is verbatim.
6. **`verify.py` (minor code/docstring nits):** Unused `import sys` (L22); dead `mat_cases[0]` entry (L523, immediately overwritten on L529 because L523 failed $a + 2b = 2nL + M$); docstring L11–12 says `(both YES and NO thresholds)` for all six `MAX-CUT` graphs whereas the four bipartite graphs (`K_2, P_3, C_4, K_{2,3}`) only test YES thresholds (since $\mathrm{maxcut} = m_0$); `real_cases` (L552–560) only exercises $a \in \{1, 2\}$ and `verify_all_block_configs` omits dominated `x_{i,d}` and mixed `t/f` modes (both covered by our clean-room audit above); `verify_zero_symmetry_dfs` (L572–575) only tests a scaled $D = 1$ instance where Subcase 2a fires (`dfs_best == -3`).

---

## 6. Non-Claims & Scope Boundaries

- **Journal VoR not inspected:** This audit verified the primary technical report `BRICS-RS-01-18.pdf` (2001-05-18) verbatim. The paywalled journal version (*Discrete Applied Mathematics* 157(5):1146–1158, 2009, `doi:10.1016/j.dam.2008.03.028`) was not downloaded; any difference in Section 3.2 wording between the 2001 report and the 2009 journal article is not directly checked here.
- **Bounded novelty / citation check:** This is a blind mathematical and source-fidelity audit, not a Gate 3 novelty audit (`notes/novelty-g2-watch-2.md` was left unread). In a quick spot-check, Semantic Scholar listed 1 citer of the DAM 2009 paper (Bazgan–Tuza–Vanderpooten 2010, *"Satisfactory graph partition, variants, and generalizations"*, EJOR 206(2):271–280), whereas OpenAlex reported `cited_by_count: 5` for `W1990539350` (DAM 2009) and `0` for `W2280070684` (BRICS), with the OpenAlex `filter=cites:W1990539350` listing endpoint rate-limited (daily IP budget exhausted) at audit time. Gate 3 novelty review should inspect those OpenAlex citers and standard post-2009 sources as usual.
- **Variant restricted to graphs satisfying `(*)`:** As disclosed in `TARGET.md` and `PROOF.md`, the complexity of `TEST-(i)` restricted to graphs already satisfying the Neighborhood-Matching Condition `(*)` (Proposition 1) is **not** settled by this proof.
- **Other conditions of Proposition 2:** `PROOF.md` claims only `TEST-(i)` (though the same reduction implies `coNP`-completeness of testing Proposition 2(ii)); conditions (iii) and (iv) are not claimed or audited.
- **No formal proof or peer review:** No Lean formalization was produced or checked, and this internal audit does not substitute for external peer review.
