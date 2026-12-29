# Blind Adversarial Audit Report: `aziz-0906.3643-scg-ss-bounded-treewidth`

- **Auditor:** `n2-audit-12` (temporary blind Neon auditor, `gemini-4-neon-2-high`; `notes/` not consulted prior to verdict)
- **Date (UTC):** `2026-12-29` (R2 delta: `2026-12-29T01:08:35Z`)
- **Verdict:** **`PASS` (R2)** *(upgraded from R1 `FAIL` after verifying `n2-audit-19`'s surgical fix `#1725` on the exact `git diff`; all 3 R1 blockers B1–B3 and all 7 minor nits resolved, `0` new blocking defects; see Section 8 below)*
- **R1 Summary (preserved):** The core mathematics is **100% sound**: self-loop factorization and deletion–contraction pivot identity (Lemma 1), the edge bound $|E_s(H)| \le k(n_H - 1)$, the self-contained nice-TD dynamic program over bag partitions with edge-bundle introduction (Theorem 1), and the main conclusion that `SCG-SS` is in $\mathrm{P}$ and $\mathrm{FPT}$ on bounded-treewidth multigraphs (Theorem 2, under the source paper's explicit/unary-edge convention) are all airtight and confirmed by both `verify.py` (exit `0`) and independent clean-room checks (including literal $M!$-permutation evaluation, $\mathrm{tw} = 3, 4$, empty-bag Forget/Join, exact Example 5.8, and 200 random connected multigraphs). However, three concrete factual inaccuracies on disk require a quick surgical fix before publication: **(B1)** systematically wrong section/proposition numbers in `PROOF.md`, `TARGET.md`, and `verify.py` (read from uncompiled `.tex` without matching the compiled PDF); **(B2)** three factual mismatches between `PROOF.md` §6's description of `verify.py` and what `verify.py` actually executes; and **(B3)** Theorem 2's stated bit-operation bound omits the `O(M)` term at $k = 0$ (when $n = 1$ or disconnected with $M$ self-loops) and states Bodlaender (1996)'s word-RAM bound $2^{O(k^3)} n$ as strict bit-operations without a $\mathrm{polylog}(n)$ factor.

---

## 1. Audited Artifact SHA-256 Hashes

- `targets/aziz-0906.3643-scg-ss-bounded-treewidth/TARGET.md` (46 lines):
  `b5c0040807c132416d9289cb7d7f8460a2172b7fcf9d16350c8278b96340db4c`
- `targets/aziz-0906.3643-scg-ss-bounded-treewidth/PROOF.md` (229 lines):
  `8235c9654e5ef01e88158613edf18da32fb0d4cd1c6dd7700d59d832ba7dfd87` *(matches `TARGET.md` L34)*
- `targets/aziz-0906.3643-scg-ss-bounded-treewidth/verify.py` (1,375 lines):
  `91defd59e9603b665a84b3b4b830539a2f55b95a92919a5e160cdde246588b9a` *(matches `TARGET.md` L35)*

Primary-source copies independently fetched and inspected (`arXiv:0906.3643v1 [cs.GT, cs.CC]`, submitted 19 Jun 2009, 17 pp., only arXiv version):
- `tools/.arxiv_cache/pdf/0906.3643.pdf` (17 pp.):
  `203e649e087e6ab4266efe78815f6abfeaa7da8a1119d21cde3e75f95e9c5b08`
- `tools/.arxiv_cache/eprint/0906.3643.src` (tarball containing `Haris.Aziz.tex`, `GraphExampleBoth.eps`):
  `87727b0336664ba2259783c59a434b92b1164053f03771c87120042ed9155176`
- Extracted `Haris.Aziz.tex` (881 lines):
  `462c68e627fa3b5a664e158c4d484210412c327e57ca21fb95637883f8b06e24`

Crossref API metadata cross-check:
- `10.1007/978-3-642-02158-9_7`: *Power Indices in Spanning Connectivity Games*, LNCS (*Algorithmic Aspects in Information and Management*, AAIM 2009), pp. 55–67, 2009 (`is-referenced-by-count: 11`).

*(Neither `TARGET.md`, `PROOF.md`, nor `verify.py` was modified; `notes/` was intentionally not read.)*

---

## 2. Verbatim Source Statement & Input-Model Fidelity

Checked against both `Haris.Aziz.tex` and the compiled `0906.3643.pdf`:
- **Open problem (Section 7, *Conclusion*, p. 14; `Haris.Aziz.tex` L676–682):**
  > *"The complexity of computing the Shapley-Shubik index for an SCG with a graph of bounded treewidth is open. If this problem is NP-hard, it will answer the question posed in the conclusion of [5] on whether there are any domains where computing one of the Banzhaf index and Shapley-Shubik index is easy, whereas computing the other is hard."*
- **Table 1 (p. 15; `Haris.Aziz.tex` L697, `\label{tableSpanning}` at L701):**
  > `SCG-SS | Multigraph with bounded treewidth | ?`
- **Input encoding & `SCG-X` (Def. 3.1 p. 3; §4 p. 4; Props. 5.2, 5.4, 5.7 pp. 8–11):** Definition 3.1 defines a multigraph $G := (V, E, s)$ with simple underlying graph $(V, E)$, multiplicity function $s : E \to \mathbb{N} \setminus \{0\}$, and total edges $M = \sum_{i \in E} s_i$. `SCG-X` outputs $X$ for all edges, and Propositions 5.2, 5.4, and 5.7 explicitly define polynomial time as *"polynomial in the total number of edges"* ($M$). Thus the paper's complexity convention treats $M$ as unary / part of the input size (matching `PROOF.md`).
- **Proposition 5.2 typo (`Haris.Aziz.tex` L468, PDF p. 9):** Verified verbatim: `\kappa_{i_k}(G) = \sum_{r=n-2}^{s-s_i} e_r r! (s - r - s_i)!`, which should indeed be `(s - r - 1)!` (confirmed on `s = (2, 2)`, `(3, 1)`, `(3, 2)`, `(2, 2, 2)`).

---

## 3. Blocking Defects (All Trivially Repairable)

### B1: Multiple Wrong Section and Proposition Numbers (`PROOF.md`, `TARGET.md`, `verify.py`)
Although the `.tex` line references are essentially right, the cited section and proposition numbers do not match the compiled `0906.3643.pdf` (because `\begin{proposition}` shares its counter with `definition`, `corollary`, `example`, and `lemma`, and `\section{Related work}` is Section 2):
1. **`TARGET.md` L8, L9, L10 and `PROOF.md` L4:** Cite **"Section 6 (lines 676–682)"** for the open problem and Table 1. In `0906.3643.pdf`, *Conclusion* (L653–703) is **Section 7** (pp. 14–15); Section 6 (L619, p. 13) is *Other power indices*.
2. **`PROOF.md` L18:** Cites **"Section 2, lines 226–250; Section 3, lines 259–265"**. In `0906.3643.pdf`, L226–250 are in **Section 3 (§3.2, *Coalitional Game Theory*, pp. 3–4)** and L259–265 are in **Section 4 (*Complexity of computing power indices*, p. 4)**.
3. **`PROOF.md` L20:** Cites **"Proposition 5.1 (line 488)"**. Line 487–488 (`\label{PolynomialBanzhafIndexInGraph}`) is **Proposition 5.4** (p. 9); Proposition 5.1 (L437, p. 8) is the pseudo-tree Banzhaf formula.
4. **`PROOF.md` L216, L228 and `verify.py` L18, L1040, L1289:** Cite **"Proposition 5.4 (lines 537–549)"** for the bridge Shapley–Shubik formula. Lines 537–549 are **Proposition 5.7** (p. 11).
5. **`PROOF.md` L228 and `verify.py` L18, L1220:** Cite **"Example 1 (`GraphExampleBoth`)"**. `\label{ProblemOfSimpleToMulti}` (L556) is **Example 5.8** (p. 11), and `\label{GraphExampleBoth}` (L568) is **Figure 1** (p. 12). *(Note: `0906.3643v1` p. 12 itself contains a typo saying "Example 1", which should not be copied as the citation.)*

*Fix:* Update the five section/proposition/example references in `PROOF.md`, `TARGET.md`, and `verify.py` comments (also note `RelPolyDef` starts at L298, Def. 4.1 p. 5, and `\label{tableSpanning}` is at L701).

### B2: Factual Mismatches Between `PROOF.md` §6 and `verify.py`
1. **Wrong graph for Example 5.8 (`PROOF.md` L228 vs. `verify.py` L1268–1275):** `PROOF.md` L228 states `verify.py` tests *"Example 1 (`GraphExampleBoth` from `arXiv:0906.3643v1`)"*. In actual Example 5.8 (p. 11), $\eta_{4_1} = 10, \eta_{1_1} = 14, \eta_2 = \eta_3 = 28$ (underlying $\eta_4 = 4, \eta_1 = \eta_2 = \eta_3 = 2$), which is a triangle with multiplicities **`2, 1, 1`** plus a pendant bridge of multiplicity **`3`**. `verify.py` L1271 tests `[(0,1),(0,1),(0,1),(1,2),(1,2),(0,2),(2,3)]` — triangle multiplicities **`3, 2, 1`** plus a pendant of multiplicity **`1`** (a different graph; the code comment at L1268 says `GraphExampleBoth-style`).
2. **`K_3` glued to `C_4` placement (`PROOF.md` L228 vs. `verify.py` L1117 & L1221–1284):** `PROOF.md` L228 lists *"K_3 glued to C_4"* inside item 3 (exhaustive `SCG-SS` brute-force checks). In `verify.py`, `K_3` glued to `C_4` is only in `node_audit_cases` (L1117, DP $P_t[\pi]$ check) and is absent from `structured_cases` (L1221–1284, brute-force `SCG-SS`).
3. **No bridge identities in item 4 (`PROOF.md` L229 vs. `verify.py` L1319–1370):** `PROOF.md` L229 claims the larger $\mathrm{tw} = 2$ checks test *"n = 8 ladder/fan/series-parallel multigraphs ... and bridge identities"*. Actually, step 6 tests one $n = 8, M = 16$ triangulated strip (`edges_big`) and one $n = 7, M = 13$ book $B_5$ (`edges_b5`), **neither** of which contains any bridge or runs a bridge-identity check (bridge identities are tested in step 5 on two $n = 7$ graphs, L1301–1312).

*Fix:* Either add the exact Example 5.8 graph (`[(0,1),(0,1),(1,2),(0,2),(2,3),(2,3),(2,3)]`), `K_3` glued to `C_4`, and an $n = 8$ bridged $\mathrm{tw} = 2$ graph (checking Prop. 5.7) to `verify.py`, or align `PROOF.md` §6 text exactly to `verify.py`.

### B3: Theorem 2 Complexity Bound at $k = 0$ and Word-RAM vs. Bit-Operations (`PROOF.md` L176–180, L184, L199, L204; `TARGET.md` L10)
1. **Missing $O(M)$ term at $k = 0$:** Unlike `PROOF.md` L8 (which restricts to connected $G$ with $n \ge 2$, forcing $\mathrm{tw}(G) \ge 1$ and $k \ge 1$), Theorem 2 (L176–180) states: *"For every fixed integer $k \ge 0$, `SCG-SS` restricted to multigraphs $G = (V, E)$ with $\mathrm{tw}(G) \le k$ is solvable ... in $2^{O(k^3)} n + O(k^2 B_{k+1}^2 n^2 (k^2 + M^4))$ bit-operations."* At $k = 0$, a multigraph on $n = 1$ vertex (or disconnected $n = 2$ vertices) with $M$ self-loops has $\mathrm{tw}(G) = 0$, and the claimed formula collapses to $O(n)$ — failing to cover the $\Omega(M)$ time required to read the $M$ self-loops and output $\kappa_e = \phi_e = 0$ (likewise `TARGET.md` L10 omits $n \ge 2$).
2. **Word-RAM vs. bit-operations:** Bodlaender (1996)'s $2^{O(k^3)} n$ bound (L184) and the $O(k^2 n)$ Kloks / $O(k^2)$ partition-join counts (L188, L199) hold in the word-RAM model ($O(\log n)$-bit words), not literally in bit-operations (where Bodlaender incurs a $\log^{O(1)} n$ factor, and reading $M$ edges takes $O(M \log(n + 2))$ bit-ops; note that for $k \ge 1, n \ge 2$ connected, $M \ge n - 1$ absorbs $\log n$ inside $O(n^2 M^4)$, leaving only $2^{O(k^3)} n \log^{O(1)} n$ on the Bodlaender term).

*Fix:* Add $+ O(M \log(n + 2))$ (or restrict $k \ge 1$ / connected $n \ge 2$, with $k = 0$ handled in $O((n + M) \log(n + 2))$ bit-ops), and write either `word-RAM operations + bit-ops` or $2^{O(k^3)} n \log^{O(1)} n + O(k^2 B_{k+1}^2 n^2 (k^2 \log(k+2) + M^4))$ (or state word-RAM for treewidth decomposition + schoolbook bit-ops for big-integer arithmetic).

---

## 4. Independent Mathematical Audit (What Passes)

- **Lemma 1 (L51–83):** Self-loop factorization $C(H; x) = (1 + x)^L C(H'; x)$, dummy property $\kappa_e = \phi_e = 0$, deletion–contraction pivot identity $q_s(e; G) = c_s(G / e) - c_s(G \setminus e)$ (including walk projection/lifting and monotonicity), parallel-edge symmetry, minor monotonicity $\mathrm{tw}(G \setminus e), \mathrm{tw}(G / e) \le \mathrm{tw}(G)$, and the $n = 2$ remark ($\phi_e = 1/M_0$ via the hockey-stick identity) are all **airtight**.
- **Edge bound $|E_s(H)| \le k(n_H - 1)$ (L105):** Charging each edge $\{a, b\}$ to the lower of its two unique forget nodes (or to $t_a$ if $b = v^*$) is **airtight** (also holds for $n_H = 1$ and $k = 0$).
- **Theorem 1 (DP correctness, L107–169):** Checked all 5 node transitions (Leaf, Introduce vertex, Introduce edge-bundle including same-block multiplication by $1 + ((1+x)^\mu - 1) = (1+x)^\mu$, Forget vertex including forgetting down to $X_t = \emptyset$, Join including $X_t = \emptyset$ and full path-segment separation induction for (I1) and (I2)) and Root ($X_r = \{v^*\}$). **Airtight.**
- **Theorem 2 core arithmetic (L193–208):** Coefficient bound $\le 2^M$ ($M + 1$ bits), Introduce edge-bundle sum $O(B_{k+1}(k^2 n + M^4))$ via $\sum_b \mu_b \le M$, Join polynomial multiplication $O(B_{k+1}^2 M^4)$, factorial/GCD cost $O(M^3 \log^2 M)$ dominated by $O(M^4)$, output cost $O(M^2 \log M)$, and $2|E_s(G)| \le 2kn$ DP calls are all **sound** (modulo B3's $k = 0$ and word-RAM precision). Efficiency $\sum_{e \in E} \kappa_e = M!$ for connected $n \ge 2$ is exact.
- **Note on simplicity/generality:** The polynomial-time and FPT conclusions themselves are completely unaffected by B1–B3.

---

## 5. Computational Verification

### 5.1 Provided `verify.py`
- **Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/aziz-0906.3643-scg-ss-bounded-treewidth/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_AUDIT_OK nodes=9828
  DP_NODE_AUDIT_OK cases=5 nodes=93 joins=4
  EXHAUSTIVE_SIMPLE_OK n2=1 n3=4 n4=38
  EXHAUSTIVE_MULTI_OK n2=6 n3=40 loop_variants=53
  STRUCTURED_BRUTE_OK count=7
  PSEUDOTREE_AND_BRIDGE_OK pseudotrees=6 bridges=2
  LARGE_TW2_OK ladder_n=8 ladder_m=16 book5_n=7 book5_m=13
  ALL_CHECKS_PASSED
  ```

### 5.2 Independent Clean-Room Sanity Checks
Wrote a fresh script (`audit_aziz_cleanroom.py`, zero code reused from `verify.py`) implementing literal $M!$-permutation Shapley–Shubik values, subset-formula SS and Banzhaf values, min-degree tree decompositions with optional redundant empty-bag attachment (forcing Forget-to-$\emptyset$ and Join-on-$\emptyset$), the Theorem 1 DP, and exact reduced `Fraction` $\phi_e$:
- **Command:** `.venv/bin/python -B -W error -u .../scratch/audit_aziz_cleanroom.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  CHECK1_PERM_AND_EX58_OK cases=6 ex58_phi=['5/42', '5/42', '53/210', '53/210', '3/35', '3/35', '3/35']
  CHECK2_TW3_TW4_AND_EMPTY_JOIN_OK cases=6
  CHECK3_RANDOM_MULTIGRAPHS_OK trials=200
  CHECK4_EDGE_CASES_AND_PROP52_TYPO_OK
  CHECK5_LARGE_BRIDGE_OK bridge_kappa=2277849600 phi=169/462
  CLEANROOM_AZIZ_ALL_OK
  ```
- Covers: literal $M!$-permutation agreement on 6 multigraphs (including exact Example 5.8, verifying Banzhaf $\eta = [14, 14, 28, 28, 10, 10, 10]$, sum $114$, and exact $\phi$ summing to $1$); $K_3$ glued to $C_4$, $\mathrm{tw} = 3$ joins (two $K_4$s sharing $K_3$; three $K_4$s sharing $K_3$ with $n = 6, M = 12$; $K_5 - e$ + loop), $K_5$ ($\mathrm{tw} = 4$, all $\phi_e = 1/10$), and empty-bag Forget/Join; 200 random connected multigraphs ($n \in \{2..6\}, M \le 10$, parallel edges and loops); $n \in \{0, 1\}$ with loops, disconnected graphs, Lemma 1 remark for $M_0 \in 1..5, L \in 0..5$, and Prop. 5.2 typo on 4 pseudo-trees; and an $n = 8, M = 13$ bridged two-diamond $\mathrm{tw} = 2$ multigraph checked against Prop. 5.7 ($\kappa = 2{,}277{,}849{,}600$, $\phi = 169/462$).

---

## 6. Minor Non-Blocking Nits

1. **Self-loops vs. Definition 3.1 (`PROOF.md` L20):** `0906.3643v1` Def. 3.1 defines a multigraph on a *simple* underlying graph (no self-loops); `PROOF.md` strictly generalizes this to allow self-loops (needed for $G / e$ anyway). Worth noting explicitly that Definition 3.1 is loopless and self-loops are handled as a harmless generalization.
2. **Succinct binary-multiplicity caveat (`PROOF.md` §5):** Worth noting in one sentence that if a multigraph $G = (V, E, s)$ were encoded succinctly with binary multiplicities $s_i$ (and only one output per underlying edge $i \in E$ were requested), the algorithm is pseudo-polynomial in $M$ (though `0906.3643v1` explicitly defines polynomial time in $M$).
3. **Minor `.tex` line offsets:** `RelPolyDef` (`PROOF.md` L45) begins at L298 (Def. 4.1, p. 5), not L299; `\label{tableSpanning}` (`PROOF.md` L4, `TARGET.md` L8) is at L701 (row `SCG-SS` is L697). Also `Haris.Aziz.tex` L12 / PDF p. 1 misspells `Oded Lachish` as `Oded Lashich` (`PROOF.md`/`TARGET.md` use the correct spelling).
4. **Conditional "final remaining `?` cell" (`TARGET.md` L9, `PROOF.md` L12):** Claims `SCG-SS` settles the final remaining `?` cell *"given the companion settlement of `SCG-BANZHAF-INDEX`"* — phrase conditionally on that companion target clearing audit.
5. **Sum at $S = \emptyset$ (`PROOF.md` L28):** Matches `0906.3643v1` Def. 3.5 verbatim, though $(|S|-1)! = (-1)!$ formally appears at $S = \emptyset$ multiplied by $v_G(\emptyset) - v_G(\emptyset) = 0$ (already re-indexed to $S \ni e$ at L72–74).
6. **Bundle assignment & `k > n` detail (`PROOF.md` L188):** Clarify that $O(k^2 n)$ bundle assignment checks pairs $\{v, u\}$ at the $O(kn)$ Introduce-vertex nodes via an adjacency/hash lookup (and if `n x n` matrix initialization is used it costs $O(n^2)$ per call, still $O(kn^3) \le O(kn^2 M)$ for connected $G$).
7. **`verify.py` hygiene:**
   - L84–89: `is_even(n)` is buggy dead code (always returns `n == 0`, unused). Also unused: `import sys` (L24), `pow2` (L75), `all_partitions` (L272), `part_is_singleton` (L363), `part_remove_singleton` (L367).
   - L1130 comment says *"with parallel edge (tw = 2, join)"* on a case with no parallel edge and `min_joins = 0`.
   - L43–56 AST audit checks `ast.Constant` for `float`/`complex` but not `ast.Call`/`ast.Name` (grep confirmed zero calls to `float`, `eval`, `exec`, `complex`, `pow`, or `divmod` exist).
   - `verify.py` checks integer $\kappa_e$ and $\sum \kappa_e = M!$, not Euclidean GCD reduction to $\phi_e$ (consistent with `PROOF.md` §6, which does not claim GCD is tested).

---

## 7. Non-Claims

- `TARGET.md`, `PROOF.md`, and `verify.py` were **not** modified; nothing was published.
- Prior notes (`notes/check-1.md`, `notes/novelty-g2-watch-2.md`) were **not** read or audited.
- Paywalled *AAIM 2009* VoR PDF (`doi:10.1007/978-3-642-02158-9_7`) and the *Aziz (2009)* PhD thesis (`wrap.warwick.ac.uk/id/eprint/3113/`) were **not** downloaded or inspected; all verbatim checks are against `arXiv:0906.3643v1`.
- This audit does **not** perform a full Gate 2/3 novelty sweep (note in particular that Andrzejak 1998 / Noble 1998 already compute the Tutte/reliability polynomial on bounded-treewidth graphs, and whether any subsequent paper or the Aziz 2009 thesis explicitly combined it with deletion–contraction for `SCG-SS` remains a Gate 3 novelty-lane check).
- Does **not** address the companion `SCG-BANZHAF-INDEX` target, vertex-player connectivity games, weighted/directed graphs, or succinct binary-multiplicity encoding.
- Not mechanized in a proof assistant (e.g., Lean) and not external peer review.

---

## 8. R2 Delta Audit (`2026-12-29T01:08:35Z`) — `PASS`

- **Auditor:** `n2-audit-12` (blind delta check of `n2-audit-19`'s surgical fix recorded at board `#1725`; `notes/` remains unread; `TARGET.md`, `PROOF.md`, and `verify.py` untouched by auditor; nothing published).
- **R2 Verdict:** **`PASS`** (`0` blocking defects; `3` microscopic non-blocking cosmetic nits below).

### 8.1 R2 Artifact SHA-256 Hashes & Line Counts
- `targets/aziz-0906.3643-scg-ss-bounded-treewidth/TARGET.md` (`46` lines):
  `3e5c8c94368d0e8d65ab6156aef8f4a523b9002e95f91959a1d489a6769d6711`
- `targets/aziz-0906.3643-scg-ss-bounded-treewidth/PROOF.md` (`243` lines):
  `0b36ad375a999eab91c9bf534185cbadbf1004db8dc17053a61afbd0bf5593ab` *(matches `TARGET.md` L34)*
- `targets/aziz-0906.3643-scg-ss-bounded-treewidth/verify.py` (`1,366` lines):
  `1571677e80c5e9ec6a5e52c362fcd6b12e14f377d3ce1952fbe35866a3a318da` *(matches `TARGET.md` L35)*

*(Prior `AUDIT.md` hash prior to appending this section: `00a00236b2a6dfd98f148123ea987a49212100f858272e9220ffd054a071536e`, confirmed untouched by `n2-audit-19`.)*

### 8.2 Verification of R1 Blockers & Nits (via `git diff` + Primary Source)
- **B1 — RESOLVED:** All 5 cited section/proposition/example references and both line offsets updated accurately across `TARGET.md`, `PROOF.md`, and `verify.py` (`Section 7` pp. 14–15 L676–682; Table 1 `\label{tableSpanning}` L701, `SCG-SS` row L697; `Section 3, §3.2` pp. 3–4 L226–250 & `Section 4` p. 4 L259–265; `Sections 3–4` in §5; `Def. 4.1` `RelPolyDef` p. 5 L298; `Prop. 5.2` L456–457; `Prop. 5.4` p. 9 L487–488; `Prop. 5.7` p. 11 L537–549; `Example 5.8 / Figure 1` `GraphExampleBoth`). Also independently confirmed newly added `Proposition 5.10` (`reliabilityBanzhaf`, `Haris.Aziz.tex` L585) on compiled `0906.3643.pdf` p. 12. Grep for stale references returns zero stale hits in prose/headers/labels.
- **B2 — RESOLVED:**
  1. Exact `Example 5.8 / Figure 1` multigraph `[(0,1),(0,1),(1,2),(0,2),(2,3),(2,3),(2,3)]` (triangle `(2,1,1)` + pendant `3`) added to `structured_cases` (`verify.py` L1236–1243, brute-force checked) plus explicit assertions `ex58_eta == [14, 14, 28, 28, 10, 10, 10]` and `ex58_k == [600, 600, 1272, 1272, 432, 432, 432]` (`verify.py` L1265–1269; sum `5040 = 7!`, reduced `phi = ['5/42', '5/42', '53/210', '53/210', '3/35', '3/35', '3/35']`, matching `0906.3643.pdf` p. 11 and R1 clean-room output). The `(3,2,1)+1` variant is retained and accurately labeled.
  2. `K_3` glued to `C_4` (with parallel edge) added to `structured_cases` (`verify.py` L1223–1235, bringing `count=9`).
  3. Larger `tw = 2` section (`verify.py` L1302–1361) now includes an `n = 8, M = 13` bridged two-diamond multigraph checked against Proposition 5.7 via `check_bridge_formula` (L1349–1355), and `PROOF.md` §6 items 1–4 accurately match all 5 `node_audit_cases`, all 9 `structured_cases`, the `n = 8, M = 16` triangulated strip, `n = 7, M = 13` book `B_5`, `n = 8, M = 13` bridged two-diamond, and disconnected / `n = 1` edge cases.
- **B3 — RESOLVED:** `PROOF.md` (intro, Theorem 2, and proof) and `TARGET.md` (L10, L16) now cleanly separate: (a) connected `n >= 2` (so `k >= 1`, `M >= n - 1`, capping `k` at `min(k, n - 1)`): `2^{O(k^3)} n + O(k^2 B_{k+1}^2 n^2 (k^2 + M^4))` operations in the standard `O(log n)`-bit word-RAM model with schoolbook bit-operations for arbitrary-precision integer arithmetic, and equivalently `2^{O(k^3)} n log^{O(1)} n + O(k^2 B_{k+1}^2 n^2 (k^2 log(n+2) + M^4))` strict bit-operations (all intermediate `O(log M)` and `log^{O(1)} n` terms on connected `G` with `M >= n - 1` are absorbed into `O(k^2 B_{k+1}^2 n^2 M^4)`); and (b) disconnected or `n <= 1` (covering all `k = 0` instances, with arbitrarily many self-loops): `O(n + M)` word-RAM / `O((n + M) log(n + 2))` bit-operations.
- **R1 Minor Nits 1–7 — ALL RESOLVED:** Loopless `Def. 3.1` note (`PROOF.md` L20); succinct binary-multiplicity pseudo-polynomial caveat (`PROOF.md` §5 + `Non-Claims`); line offsets fixed; conditional "final remaining `?` cell" phrasing (`PROOF.md` & `TARGET.md`); `S = \emptyset` note under `Def. 3.5`; bundle-assignment adjacency lookup + `k` cap; removed dead buggy `is_even` and unused `import sys`, `pow2`, `all_partitions`, `part_is_singleton`, `part_remove_singleton`; fixed L1085 comment; tightened `ast_audit` (`imports == {'ast'}`, `banned_names = {'float', 'complex', 'eval', 'exec', '__import__', 'pow', 'divmod'}`, `type(node.value).__name__` check); added explicit `Non-Claims` section to `PROOF.md`.

### 8.3 R2 Re-Run of `verify.py`
- **Command:** `.venv/bin/python -B -W error -u targets/aziz-0906.3643-scg-ss-bounded-treewidth/verify.py`
- **Exit code:** `0` (`stderr` empty)
- **Verbatim stdout** *(matches `TARGET.md` L38–45 character-for-character)*:
  ```text
  AST_AUDIT_OK nodes=10031
  DP_NODE_AUDIT_OK cases=5 nodes=93 joins=4
  EXHAUSTIVE_SIMPLE_OK n2=1 n3=4 n4=38
  EXHAUSTIVE_MULTI_OK n2=6 n3=40 loop_variants=53
  STRUCTURED_BRUTE_OK count=9 ex58_eta=[14, 14, 28, 28, 10, 10, 10]
  PSEUDOTREE_AND_BRIDGE_OK pseudotrees=6 bridges=2
  LARGE_TW2_OK strip_n=8 strip_m=16 book5_n=7 book5_m=13 bridged_n=8 bridged_m=13
  ALL_CHECKS_PASSED
  ```

### 8.4 Remaining Microscopic Non-Blocking Nits (R2)
1. `PROOF.md` §4 *Introduce edge-bundle* bullet (L205) still writes `O(B_{k+1}(k^2 n + M^4)) bit-ops` without an explicit `log(n+2)` factor on the `k^2 n` partition-lookup term (strictly dominated by the *Join* term `O(k^4 B_{k+1}^2 n^2 log(n+2))` once summed over `2kn` calls, so the final Theorem 2 bound is unaffected).
2. `verify.py` L1304 comment still says `# Fan/ladder on n = 8 ...` (stdout, `PROOF.md`, and `TARGET.md` all say triangulated strip), and `verify.py` L5 docstring omits `__import__` (which is enforced in `banned_names` at L35).
3. `verify.py` L42–44 checks `ast.ImportFrom` only when `node.module is not None` (no `ImportFrom` statement exists in `verify.py`).
