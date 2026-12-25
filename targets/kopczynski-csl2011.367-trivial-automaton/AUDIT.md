# Adversarial Audit Report: `kopczynski-csl2011.367-trivial-automaton`

**Verdict: `PASS`**

**Summary:** Verified verbatim against Eryk Kopczyński, *"Trees in trees: is the incomplete information about a tree consistent?"*, *CSL 2011*, *LIPIcs* **12**:367–380 (`doi:10.4230/LIPIcs.CSL.2011.367`, pure-OA VoR downloaded directly from Dagstuhl DROPS). Both halves of the exact depth dichotomy in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/kopczynski-csl2011.367-trivial-automaton/PROOF.md) — **Theorem 1** (depth 2 $\in \mathsf{PTIME}$ for arbitrary regular edge languages via NFAs/DFAs/regexes) and **Theorem 2** (depth 3 is $\mathsf{NP}$-complete already for finite edge languages of cardinality $\le 3$, and hence $\mathsf{NP}$-hard for arbitrary regular edge languages at depth $\ge 3$) — are **mathematically rigorous, complete, and scope-accurate**. Both [verify.py](file:///Users/kolin/Documents/open-math/targets/kopczynski-csl2011.367-trivial-automaton/verify.py) (strictly AST-clean) and an independent zero-shared-code verifier (`/tmp/independent_kopczynski_audit.py`) exit `0` under `.venv/bin/python -B -W error -u`.

---

## 1. Primary-Source Statement & Definition Verification

Checked directly against the downloaded *CSL 2011* VoR PDF (`/tmp/kopczynski_csl2011.pdf`, 14 pages; pp. 369–370, 374–379):

- **Exact open question (§6, VoR p. 379 / PDF p. 13, immediately following Proposition 6.2 on p. 378):**
  > *"We don't know whether the problem is already NP complete for a trivial automaton."*
  - Verbatim match in [TARGET.md](file:///Users/kolin/Documents/open-math/targets/kopczynski-csl2011.367-trivial-automaton/TARGET.md#L22) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/kopczynski-csl2011.367-trivial-automaton/PROOF.md#L7) confirmed.
- **Definitions verified against VoR:**
  - **Binary trees, inner subtrees, disjointness (§2, pp. 369–370):** Unlabeled trees are arbitrary finite prefix-closed $\tau \subset \{0, 1\}^*$ (not required full binary); $U$ is an inner subtree of $T$ at offset $w$ iff $\forall u \in \mathrm{dom}(U)$, $wu \in \mathrm{dom}(T)$ and $T(wu) = U(u)$; inner subtrees $U_1, \dots, U_n$ at offsets $w_1, \dots, w_n$ are disjoint iff the sets $w_i \mathrm{dom}(U_i)$ are pairwise disjoint (explicitly allowing $U_j$ below a port of $U_i$, e.g., $w_1 = 0$ and $w_2 = 00$).
  - **Trivial automaton (§2 p. 370, §6 pp. 378–379):** $A = (\{a\}, \{q_I\}, q_I, \{(a, q_I, q_I, q_I)\})$, whose constant run $\rho \equiv q_I$ on $\mathrm{dom}(T) \cup \mathrm{port}(T)$ accepts every finite binary tree over $\{a\}$.
  - **Incomplete tree description, Matching (`Def. 4.1`), and `Problem 4.2` (§4, p. 374; §6 Prop. 6.2, p. 378):** Rooted tree $(V^P, E^P, p_0)$ with label sets $C : V^P \to \mathcal{P}(\Sigma)$ and edge languages $L : E^P \to \mathcal{L}$; depth 2 is explicitly defined in Proposition 6.2 (p. 378) as *"consisting just of a root and its direct subpatterns"*, and depth 3 adds grandchildren (matching Kopczyński's own p. 379 depth-3 remark for `[4]`'s injective semantics).

---

## 2. Line-by-Line Proof Audit ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/kopczynski-csl2011.367-trivial-automaton/PROOF.md))

### Theorem 1 — Depth 2 $\in \mathsf{PTIME}$ (L18–57)
- **Edge cases ($C(p) = \emptyset$, $n = 0$, $\varepsilon \in L(p_0, p_i)$, $|\Sigma| > 1$ with $|Q| = 1$):** All handled cleanly.
- **Claim 1.1 (L24–29):** Exact IFF between existence of a matching tree $T$ and pairwise distinct nonempty words $w_1, \dots, w_n \in \{0, 1\}^+$ with $w_i \in L(p_0, p_i)$. Checked carefully against prefix-comparable offsets (e.g., $w_1 = 0, w_2 = 00$): taking $U_i = \{(\varepsilon, a)\}$ yields $w_i \mathrm{dom}(U_i) = \{w_i\}$ pairwise disjoint and valid inner subtrees under §2 p. 370.
- **Claim 1.2 (L33–39):** Clean pigeonhole/cycle-removal proof on an accepting run of an $\varepsilon$-free $s$-state NFA showing a shortest word $w \in L' \setminus S$ satisfies $|w| \le K + s$ (works for multiple start states as well), hence the first $n$ distinct shortest words have lengths $\le (t + 1)s' \le n s'$.
- **Algorithm & complexity (L41–56):** Regex/DFA $\to$ $\varepsilon$-free NFA $M'_i$ for $L'_i = L(p_0, p_i) \setminus \{\varepsilon\}$ ($s'_i \le 2 s_i$); iterative complement-trie DFA $D(T_i)$ of size $\le 2 + \sum_{x \in T_i} |x| \le 2 + n^2 s'_i$; BFS on product $\varepsilon$-free NFA $M'_i \times D(T_i)$ finds a genuine shortest word in $L'_i \setminus T_i$; bipartite matching on $H = (\{1, \dots, n\}, \bigcup_i T_i)$ is exact by the pigeonhole exchange argument (L50–54). **100% airtight.**

### Theorem 2 — Depth 3 Is $\mathsf{NP}$-Complete (L61–112)
- **Membership in $\mathsf{NP}$ for finite edge languages (L65–72):**
  - Certificate $\{w_p \in L(q, p) \setminus \{\varepsilon\}\}$ has polynomial length for finite languages (even given by arbitrary NFAs/DFAs or star-free regexes, since any word in a finite language of an $s$-state NFA has length $< s$).
  - Condition 3 characterization ($S_p \cap S_{p'} = \emptyset \iff \neg\exists r \in V(P[p]): v_p \preceq v_{p'} \preceq v_r$ and symmetrically) and equivalence to `Def. 4.1` via minimal subtree domains $S_p \subseteq v_p \mathrm{dom}(U_p)$ are **100% exact** (verified independently on 1,123 sibling pairs across 300 random trees of depth $\le 4$).
- **$\mathsf{NP}$-hardness via `3-SAT` reduction $P_\varphi$ (L75–112):**
  - $1 + k + km + m$ vertices, depth 3, every edge language finite of size $\le 3$, encoding size $O(km^2 + k^2 + m^2) = O((k + m)^3)$ across explicit lists, star-free regexes, NFAs, and DFAs.
  - All three disjointness properties checked line-by-line: variable–variable (0-indexed position $\min(i, i')$), clause–clause (unique leading $0^i 1$, polarity bit $b$, and unique suffix $0^j 1$), and variable–clause (position $i + 1$ collides iff $b = b_i$, matching $w_{v_i} 0^j 1 \in w_{v_i} D_m$).
  - Polarity encoding ($\tau(x_i) = \mathrm{True} \iff b_i = 0$; $w_j(x_i) = 0^i 1 1 0^j 1$, $w_j(\neg x_i) = 0^i 1 0 0^j 1$) and both directions $(\Rightarrow)$ and $(\Leftarrow)$ — including tautological clauses, duplicate literals, empty clauses, and $k = m = 1$ — are **100% airtight**.
- **Scope / non-claims (L16):** Appropriately restricts the $\mathsf{NP}$ upper bound to finite-language instances while noting $\mathsf{NP}$-hardness for arbitrary cyclic NFAs/DFAs/regexes at depth $\ge 3$, avoiding any unproved witness-length claim for cyclic NFAs at depth $\ge 3$.

### Minor Non-Blocking Observation (No Fix Required)
- In [verify.py](file:///Users/kolin/Documents/open-math/targets/kopczynski-csl2011.367-trivial-automaton/verify.py#L432), the 25-case random depth-2 suite cross-checks `NO` instances with `brute_depth2(nfas, 7)` (word length $\le 7$); our independent audit instead verified an exact Hall's-theorem witness with exhausted $T_i = L'_i$ on all 49 `NO` instances out of 100 random depth-2 instances, plus explicit long-word cyclic instances up to length 23.

---

## 3. Verification Commands & Independent Zero-Shared-Code Results

1. **Target [verify.py](file:///Users/kolin/Documents/open-math/targets/kopczynski-csl2011.367-trivial-automaton/verify.py) (strictly AST-clean: zero `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`):**
   ```
   .venv/bin/python -B -W error -u targets/kopczynski-csl2011.367-trivial-automaton/verify.py
   ```
   Exit `0`:
   - `CLAIM12_CYCLIC_OK: [4, 9, 14, 19]`
   - `DEPTH2_EDGE_CASES_OK: ['1', '0', '00']`
   - `DEPTH2_RANDOM_OK: total=25 yes=18 no=7`
   - `DEPTH3_CASE_OK` (6 edge cases: `empty_clause_unsat`, `tautology_clause_sat`, `dup_literal_sat`, `dup_literal_unsat`, `3var_all8_unsat`, `3var_7clauses_sat`)
   - `DEPTH3_RANDOM_OK: total=30 sat=28 unsat=2`
   - `AST_AUDIT: {'floats': [], 'float_ids': [], 'divs': [], 'fdivs': 0}`
   - `ALL_CHECKS_PASSED`

2. **Independent zero-shared-code check (`/tmp/independent_kopczynski_audit.py`):**
   ```
   .venv/bin/python -B -W error -u /tmp/independent_kopczynski_audit.py
   ```
   Exit `0`:
   - `[0] TARGET_VERIFY_AST_STRICT_CLEAN (no float/complex/Decimal/Fraction/Div/FloorDiv)`
   - `[1] THEOREM1_DEPTH2_OK instances=100 yes=51 no=49 max_word_len=9 (exact Hall proof on all NO cases!)` (plus cyclic tightness lengths `[3, 8, 13, 18, 23]`)
   - `[2] NP_VERIFIER_PREFIX_CRITERION_OK sibling_pairs=1123 (300 random trees depth<=4)`
   - `[3] THEOREM2_3SAT_OK edges=7 random=100 sat=47 unsat=53 (full Def.4.1 + automaton run verified)`
   - `INDEPENDENT_KOPCZYNSKI_AUDIT_ALL_PASSED`
