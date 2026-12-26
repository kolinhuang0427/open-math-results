# Blind Adversarial Audit — `habib-dmtcs269-p4-indiff-2sweep`

- **Target:** `targets/habib-dmtcs269-p4-indiff-2sweep/`
- **Auditor:** `audit-1` (strictly blind Pro P1; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the canonical *DMTCS* VoR PDF `dmtcs:269`)
- **Verdict:** **`PASS`** (counterexample $G_7$, refutation of all $k$-sweep Lex-BFS variants and reversals, and minimality $n = 7$ are completely sound and exhaustively verified; 4 minor non-blocking nits listed in Section 5)

---

## 1. Primary Source & VoR Verification

Canonical Version of Record fetched directly from `https://dmtcs.episciences.org/269/pdf`:
- **Exact match to [TARGET.md](file:///Users/kolin/Documents/open-math/targets/habib-dmtcs269-p4-indiff-2sweep/TARGET.md):** `53,678` bytes, `6` pages matching published `pp. 173–178`, SHA-256 `b2e80d65ad9d9b5423ac05ef1b7234d2c7b0a041257aa7664a6b19080ea11098`.
- **Metadata:** Michel Habib, Christophe Paul, and Laurent Viennot, *"Linear time recognition of $P_4$-indifference graphs"*, *Discrete Mathematics and Theoretical Computer Science* **4** (2001), pp. 173–178 (`received Oct 22, 1999, revised October, 2000, accepted Mar 16, 2001`).
- **Definitions checked verbatim against the VoR PDF:**
  - **$P_4$-indifference graph & ordering (§1, p. 173):** A chordless path $a, b, c, d$ (edges $ab, bc, cd$) satisfies $a < b < c < d$ or $d < c < b < a$ (invariant under ordering reversal).
  - **Prime $P_4$-indifference $\implies$ interval graph (Theorem 1, p. 174 & §4, p. 177):** Any $P_4$-indifference graph with a $C_4$ has a homogeneous set (non-trivial module $2 \le |M| \le n - 1$), and any $C_4$-free $P_4$-indifference graph is an interval graph; hence every prime $P_4$-indifference graph is an interval graph.
  - **Minimal interval representation & Corollary 3 (§3, pp. 175–176):** Integer intervals in $[1, N]$ with $N$ minimal; overlap means intersecting without containment; relation $\prec$ defined by the three clauses of Corollary 3 (illustrated in Fig. 2, p. 177), matching `verify_cor3_relation` in [verify.py](file:///Users/kolin/Documents/open-math/targets/habib-dmtcs269-p4-indiff-2sweep/verify.py) exactly.
  - **Verbatim §4 (*Conclusions*), p. 177 remark:** Matches word-for-word (*"It seems that restricted to prime $P_4$-indifference graphs, 2 sweeps of Lex-BFS computes a $P_4$-indifference ordering (it can be a simplification of the presented algorithm). But up to now, we do not know how to avoid the modular decomposition."*), immediately following the 6-vertex non-prime example (caption Fig. 3, referred to as "figure 4" in the preceding line of text). `TARGET.md` transparently notes this is an explicit tentative conjecture in the Conclusions rather than a formally numbered Conjecture environment.
  - **Lex-BFS and reversal convention ([RTL76], [COS98], §4 p. 177):** Because $P_4$-indifference is reversal-invariant and **no** Lex-BFS ordering of $G_7$ (under any start vertex or tie-breaking rule) is a $P_4$-indifference ordering, the refutation holds regardless of forward vs. backward ordering convention and rules out every $k$-sweep Lex-BFS ($k \ge 1$, including Lex-BFS$^+$, Lex-BFS$^-$, Lex-BFS$^*$) and its reversal.

---

## 2. Proof Audit of [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/habib-dmtcs269-p4-indiff-2sweep/COUNTEREXAMPLE.md)

- **Construction & Step 1 ($G_7$ structure):** Intervals $I_0=[2,2], I_1=[1,1], I_2=[1,3], I_3=[2,5], I_4=[3,4], I_5=[4,4], I_6=[5,5]$ yield exact edge set $\{02, 03, 12, 23, 24, 34, 35, 36, 45\}$ ($n=7, m=9$), connected, interval, chordal, $C_4$-free. Global minimality of $N = 5$ also holds directly via the $5$ distinct maximal cliques $\{1,2\}, \{0,2,3\}, \{2,3,4\}, \{3,4,5\}, \{3,6\}$ (see Nit 2).
- **Step 2 (Primality):** All 5 case bullets partition $(1 \in M?, 6 \in M?)$ (with $(T, F)$ split by $2 \in M?$) exhaustively and every distinguisher check is exact. Independently confirmed across all $119$ subsets of size $2 \le |M| \le 6$.
- **Step 3 ($P_4$-indifference):** Exactly $4$ induced $P_4$s: $(0,2,4,5)$, $(1,2,3,5)$, $(1,2,3,6)$, $(1,2,4,5)$. Identity ordering $(0,1,2,3,4,5,6)$ satisfies all four; Corollary 3's relation $\prec$ consists of the $7$ directed edges $\{(0,2),(1,2),(2,3),(2,4),(3,5),(3,6),(4,5)\}$, which is acyclic and whose linear extensions together with their reversals coincide with all $20$ valid $P_4$-indifference orderings out of $7! = 5040$.
- **Step 4 (No Lex-BFS ordering is $P_4$-indifference):** Sound and complete. Every $P_4$-indifference ordering starts in $\{0, 1, 5, 6\}$. In any Lex-BFS (indeed, even plain BFS) ordering starting at $v_1$, every vertex of $N(v_1)$ precedes every vertex outside $\{v_1\} \cup N(v_1)$; all four cases $v_1 \in \{0, 1, 5, 6\}$ contradict the $P_4$ monotonicity constraints. *(Two minor sign-reversal typos in the parenthetical hypotheses of the $v_1 = 5$ and $v_1 = 6$ bullets on lines 78–79 are documented in Nit 1; the deduction itself is intact.)*
- **Step 5 (Consequence for all $k$-sweep Lex-BFS & witness table):** Sound; every row of the 7-row 2-sweep Lex-BFS$^+$ table matches our clean-room computation verbatim.
- **Remark on Minimality ($n = 7$):**
  - The $M \le n - 1$ proof (surjectivity of $l$ and $r$ onto $\{1, \dots, M\}$ by minimality of $M$, forcing $l(v) = r(v)$ and $0$ edges if $M = n$) and connectedness of prime graphs for $n \ge 3$ are completely sound.
  - Exhaustive clean-room verification over **all** $2^{\binom{n}{2}}$ labeled graphs for $n = 4, 5, 6$ (without even assuming intervality) confirms every claim:
    - $n = 4$ ($64$ graphs): unique prime $P_4$-indifference graph $P_4$ ($6$ Lex-BFS, $4/6$ fail 1-sweep, $0/6$ fail 2-sweep Lex-BFS$^+$).
    - $n = 5$ ($1{,}024$ graphs): exactly $2$ prime $P_4$-indifference classes — $P_5$ ($6/8$ fail 1-sweep, $0/8$ fail 2-sweep Lex-BFS$^+$) and the bull ($10/14$ fail 1-sweep, $0/14$ fail 2-sweep Lex-BFS$^+$), matching line 103's exact counts!
    - $n = 6$ ($32{,}768$ graphs): exactly $6$ prime $P_4$-indifference classes, and **all $6$** admit at least one $P_4$-indifference Lex-BFS ordering (`zero_valid_lbfs=0`), while $3$ classes already have 2-sweep Lex-BFS$^+$ failures from some starting vertices/sweeps; the specific $n = 6$ interval graph $[3,3],[4,4],[1,2],[1,1],[2,3],[2,4]$ on line 104 is confirmed prime, $P_4$-indifference, has $2/24$ valid Lex-BFS orderings, and fails 2-sweep Lex-BFS$^+$ from starts $s \in \{2, 3\}$.

---

## 3. Verification of [verify.py](file:///Users/kolin/Documents/open-math/targets/habib-dmtcs269-p4-indiff-2sweep/verify.py)

Ran `.venv/bin/python -B -W error -u targets/habib-dmtcs269-p4-indiff-2sweep/verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS nodes=3226
G7_STRUCTURE_OK n=7 m=9 connected=True c4_free=True prime=True min_rep=True max_pt=5
P4_AND_COR3_OK num_p4=4 num_valid_orders=20 cor3_edges=7 cor3_acyclic=True
ALL_LBFS_FAIL_OK total_lbfs=38 valid_p4_indiff_lbfs=0 first_vertices=[0, 1, 5, 6]
TWO_SWEEP_LBFSP_WITNESSES_OK starts_checked=7 all_failed=True
ALL_CHECKS_PASSED
```

- Exact match to `TARGET.md`; independent AST audit confirms `3226` nodes, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=['Add']`, zero floats/complex/div/mod/pow/shifts/bitwise ops, `open_calls == 1`.

---

## 4. Independent Zero-Shared-Code Clean-Room Verification

Ran an independent bitmask-based clean-room script (`/tmp/audit_habib269/cleanroom_audit.py`, deleted after run; runtime `1.91s`), independently checking `verify.py` AST, all properties of $G_7$ (all $5040$ permutations, Corollary 3 linear extensions, all $38$ Lex-BFS orderings & reversals, all $7$ 2-sweep Lex-BFS$^+$ witness rows), **all** $64 + 1{,}024 + 32{,}768$ labeled graphs on $n = 4, 5, 6$, the $n = 6$ interval graph from line 104, and Fig. 3 of `dmtcs269.pdf` (`0/40` valid Lex-BFS):

```text
CLEANROOM_AST_OK nodes=3226 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] open_calls=1
CLEANROOM_G7_OK n=7 m=9 p4s=4 valid_perms=20 cor3=7 lbfs=38 valid_lbfs=0
CLEANROOM_N4_EXHAUSTIVE_OK total_graphs=64 prime_p4_indiff_classes=1 zero_valid_lbfs=0 classes_with_2sweep_fail=0
  N4_DETAILS=[(3, 1, 6, 4, 0)]
CLEANROOM_N5_EXHAUSTIVE_OK total_graphs=1024 prime_p4_indiff_classes=2 zero_valid_lbfs=0 classes_with_2sweep_fail=0
  N5_DETAILS=[(4, 2, 8, 6, 0), (5, 1, 14, 10, 0)]
CLEANROOM_N6_EXHAUSTIVE_OK total_graphs=32768 prime_p4_indiff_classes=6 zero_valid_lbfs=0 classes_with_2sweep_fail=3
  N6_DETAILS=[(5, 3, 10, 8, 0), (6, 3, 18, 15, 0), (7, 3, 24, 22, 7), (8, 3, 26, 24, 13), (8, 4, 22, 19, 0), (9, 5, 24, 22, 2)]
CLEANROOM_N6_REMARK_AND_FIG3_OK valid_lbfs6=2/24 fail_starts_6=[2, 3] fig3_lbfs=40 fig3_valid=0 elapsed=1.91s
CLEANROOM_ALL_PASSED
```

---

## 5. Minor Non-Blocking Nits (Optional Polish)

1. **`COUNTEREXAMPLE.md` lines 78–79 (two sign-reversal typos in Step 4):**
   - Line 78: *"while $5 = v_1 <_\sigma 3$. Then $P^{(2)} = (1, 2, 3, 5)$ with $3 <_\sigma 5$ forces $5 <_\sigma 3 <_\sigma 2 <_\sigma 1$"* — `"with 3 <_\sigma 5"` should read `"with 5 <_\sigma 3"`.
   - Line 79: *"while $6 = v_1 <_\sigma 3$. Then $P^{(3)} = (1, 2, 3, 6)$ with $3 <_\sigma 6$ forces $6 <_\sigma 3 <_\sigma 2 <_\sigma 1$"* — `"with 3 <_\sigma 6"` should read `"with 6 <_\sigma 3"`.
   Both are transparent typographical reversals immediately following the correct inequalities (`5 = v_1 <_\sigma 3` and `6 = v_1 <_\sigma 3`) and preceding the correct forced chains; the proof itself is unaffected.
2. **`COUNTEREXAMPLE.md` Step 1 & `verify.py` `is_minimal_rep()` (global minimality of $N = 5$):** Deleting a single point verifies local minimality (which equals global minimality on prime interval graphs), and citing the $5$ distinct maximal cliques $\{1,2\}, \{0,2,3\}, \{2,3,4\}, \{3,4,5\}, \{3,6\}$ makes global minimality ($N \ge 5$) immediate by Helly's property.
3. **`COUNTEREXAMPLE.md` line 103 (bull labeling for `(1, 0, 2, 3, 4)`):** Specifying the path-plus-chord labeling ($0\!-\!1\!-\!2\!-\!3\!-\!4$ with chord $1\!-\!3$) clarifies why `(1, 0, 2, 3, 4)` is a failing 1-sweep Lex-BFS ordering on both $P_5$ and the bull.
4. **`verify.py` coverage note:** `verify.py` verifies `G_7` (and not the $n \le 6$ minimality remark, which is confirmed independently above) and uses `+=` (`AugAssign(Add)`), consistent with `TARGET.md`'s description.
