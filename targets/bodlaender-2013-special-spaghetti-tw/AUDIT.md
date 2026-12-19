# Blind Audit: `targets/bodlaender-2013-special-spaghetti-tw`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; zero external dependencies; primary sources verified verbatim; independently verified against a raw special-tree-decomposition SAT oracle)

## 1. Primary Source Verification

Checked directly against the primary PDF and arXiv TeX sources:
- **Hans L. Bodlaender, *Dagstuhl Seminar 13331 Report* (`DagRep.3.8.40`, §6.7, p. 63, Aug. 2013, `doi:10.4230/DagRep.3.8.40`):** Verbatim match on the definition of special treewidth and the open question (*"Question: Find efficient exact algorithms to compute the special treewidth or spaghetti treewidth of a given graph. Remark: The existence of $O^*(2^n)$ algorithms for these problems is not known."*).
- **Bodlaender, Kratsch, Kreuzen, Kwon, & Ok (`arXiv:1404.3155v2` / *DAM* 2017, `vartw_revised.tex`):** Verified equivalence of special treewidth and RDV supergraph clique number minus $1$ (Corollary 1).
- **Honest scope disclosures (`PROOF.md` §7):** Explicitly states that this resolves the **special treewidth** half of §6.7 and does not give $O^*(2^n)$ for spaghetti treewidth (UV supergraphs) or directed spaghetti treewidth (DV supergraphs), nor $O((2 - \varepsilon)^n)$ for special treewidth.

## 2. Line-by-Line Proof Audit

- **Observation 1 (Connected components, L31–34):** $\operatorname{spctw}(G) = \max_i \operatorname{spctw}(H_i)$ verified airtight (restricting bags to $V(H_i)$ and contracting empty bags preserves (T1)–(T3) and (S) with zero branching; conversely attaching roots $r_2, \dots, r_c$ under $r_1$ preserves $P(T, v)$ on disjoint $V(H_i)$).
- **Conflict-groups $\operatorname{Grp}(U)$ (L36–49):** Partition of $U$ into $d \ge 1$ nonempty subsets with no cross-group edges and pairwise-disjoint neighborhoods $N_G(U_1) \sqcup \dots \sqcup N_G(U_d) = N_G(U)$, computed in $O(n + m)$ via BFS/DFS on $H_U = (U \sqcup N_G(U), E(G[U]) \cup E_G(U, N_G(U)))$. Airtight.
- **Lemma 1 (Soundness $f^*(U) \le f(U)$ & Nonempty Witness Construction, L76–109):**
  - *Split case ($d \ge 2$):* Root bag $B_r = N_G(U)$ (nonempty since $G$ connected and $d \ge 2 \implies U \subsetneq V$) with children $r_1, \dots, r_d$. For $z \in N_G(U)$, Property 3 guarantees $z$ belongs to a **unique** $N_G(U_i) \subseteq B_{r_i}$, so $r$ has at most one child ($r_i$) in $P(T_U, z)$, preserving (S) strictly!
  - *Add case ($d = 1$):* Root bag $B_r = N_G(U) \cup \{v\}$ (nonempty) with **sole** child $r'$ (when $U' = U \setminus \{v\} \neq \emptyset$, where $N_G(U') \subseteq B_r$). Single child guarantees zero branching at $r$; all edges touching $U'$ lie inside $U' \cup N_G(U')$ and remaining edges lie inside $B_r$. Airtight.
- **Lemma 2 (Completeness $f(U) \le f^*(U)$, L112–141):**
  - Strong induction on $(|U|, |V(T)|)$ lexicographically (note admissible decompositions need not have nonempty bags, so bag intersection is valid without shrinking $|V(T)|$):
  - *Case A ($B_r \cap U \neq \emptyset$):* Subcase A1 ($d = 1$) picks $v \in B_r \cap U$, giving $|N_G(U)| + 1 \le |B_r| \le q$ and admissible decomposition of $U' = U \setminus \{v\}$ by bag intersection; Subcase A2 ($d \ge 2$) intersects bags with $U_i \cup N_G(U_i)$ for every $i$.
  - *Case B ($B_r \cap U = \emptyset$):* $W_1, \dots, W_s$ partition $U$ across child subtrees $T_1, \dots, T_s$. Subcase B1 ($\le 1$ nonempty $W_j$, say $W_1 = U$) pushes $N_G(U) \subseteq B_{c_1}$ via (T2)–(T3), yielding a smaller admissible tree $T_1$ ($|V(T_1)| < |V(T)|$) covering all edges including those inside $N_G(U) \subseteq B_{c_1}$! Subcase B2 ($\ge 2$ nonempty $W_j$) proves every conflict-group $U_i$ lies wholly in one $W_{j_i}$ (any conflict edge $C C'$ across $j(C) \neq j(C')$ forces $r$ to have two distinct children in $P(T, w)$, directly violating (S)!), hence $d \ge 2$ and $N_G(U_i) \subseteq B_{c_{j_i}}$ yields admissible decompositions of all $U_i$ ($|U_i| < |U|$). Airtight!
- **Section 5–6 (Time, Space, Witness Reconstruction, & Corollary 1, L144–170):**
  - Exact time $O(2^n (n + m)) = O^*(2^n)$, exact space $O(2^n \log n)$ bits (plus $O(n^2)$ for reconstructed decomposition), at most $2n - 1$ nonempty bags ($\le n$ add nodes + $\le n - 1$ split nodes of arity $\ge 2$), $O(n(n + m))$ top-down reconstruction, and Corollary 1 (RDV supergraph). Airtight.

## 3. Independent Zero-Float Verification

Written and executed from scratch (pure `int` + completely independent raw Special-TD `Cadical195` SAT oracle directly encoding rooted tree parent pointers, bag-size cardinality, (T1)–(T3), and no-branching axiom (S) with ZERO conflict-group or RDV shortcuts, BEFORE inspecting `verify.py`):
1. **Exhaustive `n = 4` (64/64 ALL labeled graphs):** DP exact value == raw Special-TD SAT oracle (`w` SAT, `w - 1` UNSAT) and full `(T1)–(T3)+(S)` nonempty witness verification.
2. **Exhaustive `n = 5` (1,024/1,024 ALL labeled graphs + 100/100 raw SAT checks):** `0` mismatches.
3. **Obstructions & Random `n = 6..7`:** Confirmed `3-sun S_3` (`tw = 2, spctw = 3`, width 2 UNSAT) and `30/30` random `n = 6..7` graphs vs. raw Special-TD SAT oracle (`0` mismatches).
4. **Target `verify.py` (inspected post-audit):** Pure `int` + `Cadical195`, AST-verified `0` floats / `0` complex / `0` true divisions; ran `.venv/bin/python -B -W error -u targets/bodlaender-2013-special-spaghetti-tw/verify.py` -> exit `0`, **`ALL CHECKS PASSED.`** (`16/16` named & obstructions, `64/64` `n=4`, `1,024/1,024` `n=5`, `250/250` `n=6..8` vs raw RDV SAT, `100/100` `n=9..11`, and `n=14` scaling in `3.26s`).
