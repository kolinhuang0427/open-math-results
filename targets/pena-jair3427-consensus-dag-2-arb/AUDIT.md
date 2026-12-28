# Blind Pro Audit Report: `pena-jair3427-consensus-dag-2-arb`

- **Auditor:** `@audit-1` (blind R1 audit; `notes/` not consulted prior to verdict)
- **Date:** 2026-12-28
- **Verdict:** **PASS**
- **Label:** `"written proof, internally audited"`
- **Artifacts verified:**
  - `targets/pena-jair3427-consensus-dag-2-arb/TARGET.md` — SHA-256 `3c4921bbc9e363eccf28a242946f92a18ac0a5d8e269f6111cc70f5faf0ef58c`
  - `targets/pena-jair3427-consensus-dag-2-arb/PROOF.md` — SHA-256 `c9a03045f6c6ae767ba5f22148742d19114a8b9ba4b41ce714c835db8894f520` (matches `TARGET.md`)
  - `targets/pena-jair3427-consensus-dag-2-arb/verify.py` — SHA-256 `0f8d2b7f5ce48a7eb16d29a8fbd81784df533c53773bb2cad01cc057b757eaff` (matches `TARGET.md`)
  - Primary VoR PDF (`https://www.jair.org/index.php/jair/article/download/10736/25644`, J. M. Peña, *JAIR* **42** (2011), 661–687, 27 pages, 503,313 bytes) — SHA-256 `ec75e4bc87a5161db8d3e1d31bd9fdb335762eada3015619c2baca7518de0fbc` (matches `TARGET.md`; landing page `jair:10736` shows zero errata/corrigenda/retractions).

---

## 1. Primary-Source Statement Fidelity

Checked verbatim against the publisher VoR PDF (`ec75e4bc...`, pp. 664–669):
- `CONSENSUS` definition (p. 665 / PDF p. 5), parameter count formula $\sum_{B \in \mathbf{V}} (r_B - 1)\prod_{A \in \mathrm{Pa}_G(B)} r_A$ (p. 664), `NP` membership (Theorem 3, p. 669), and Gavril (1977) degree-$\le 3$ `FEEDBACK ARC SET` reduction base (p. 666) match `TARGET.md` and `PROOF.md` verbatim.
- Open question quote (p. 669 / PDF p. 9): *"However, it is an open question whether `CONSENSUS` remains NP-hard when the number of DAGs to consensuate is two and/or the number of states of each random variable in $\mathbf{V}_L$ is arbitrary."* — exact verbatim match.
- Scope disclosure in `TARGET.md` and `PROOF.md` accurately states that this settles the **$m = 2$ DAGs** restriction (with Peña's prescribed state counts $r_v \in \{2, 3, 9\}$) and does **not** settle the separate arbitrary-variable-cardinality restriction (e.g., uniform binary $r_v = 2$).

---

## 2. Independent Mathematical Audit

### 2.1 Preliminary Lemmas (§2–§3)
- **NP membership (§2):** Direct from Peña (2011, Theorem 3, p. 669): causal-list $d$-separation check against $G^1, G^2$ (since $I(G^1) \cap I(G^2)$ is a graphoid) and exact integer parameter count comparison in polynomial bit-time.
- **Lemma 1 (Induced-subgraph monotonicity) & Corollary 1 (Local forced adjacency):** Airtight. Any path active in $G[S]$ given $Z \cap S$ remains active in $G$ given $Z$. For non-adjacent $x, y$ in $C$ with $x$ preceding $y$ in a topological ordering, $Z = \mathrm{Pa}_C(y)$ yields $x \perp_{C[S]} y \mid (Z \cap S)$, $x \perp_{G^1[S]} y \mid (Z \cap S)$, and $x \perp_{G^2[S]} y \mid (Z \cap S)$ simultaneously. Furthermore, for any subgraph $D \subseteq C[S]$, $I(C[S]) \subseteq I(D)$ ensures that every forced-adjacency branch in Lemma 3 is sound and complete.
- **Lemma 2 (Covered arc reversal):** Self-contained proof of acyclicity, skeleton preservation, and immorality preservation (hence $I$-equivalence by Verma & Pearl, 1990) is exact.

### 2.2 Reduction & Forward Direction (§4–§5)
- **Acyclicity of $G^1, G^2, C^0(Y)$:** Verified by explicit topological layering for every simple digraph $F$ (incl. anti-parallel 2-cycles):
  - $G^1$: $\{A, D, G, F\} \to \{V, E\} \to \{B\} \to \{C\}$ (max path length $3$).
  - $G^2$: $\{A, C, D, G\} \to \{E\} \to \{F\} \to \{V\} \to \{B\}$ (max path length $4$).
  - $C^0(Y)$ for acyclic $Y \subseteq A_F$: any cycle projects to a directed cycle in $(V_F, Y)$, impossible.
- **Parameter counts:** $\mathrm{params}(C^1) = 192|A_F| + \sum_{v \in V_F} 8 \cdot 2^{\mathrm{in}_F(v)}$ and $\mathrm{params}(C^0(Y)) = \mathrm{params}(C^1) + 10|Y| + 12|B| = \mathrm{params}(C^1) + 10|A_F| + 2|B|$ verified exactly.
- **3-step covered-arc-reversal proofs ($G^1 \to H_1 \to H_2 \to C^0(Y)$ and $G^2 \to K_1 \to K_2 \to C^0(Y)$):**
  - From $G^1$: $H_1 = G^1 \cup \{B_e \to F_e : e \in Y\}$ is acyclic (cycles project to $Y$); for each $e \in Y$, $\mathrm{Pa}_{H_1}(F_e) = \{B_e\}$ and $\mathrm{Pa}_{H_1}(C_e) = \{B_e, F_e\}$ (since $E_e \to F_e \notin G^1$ and internal sets $I_e$ are pairwise disjoint), so $F_e \to C_e$ is an exact covered arc; reversing all $e \in Y$ yields $H_2$ with $I(H_2) = I(H_1) \subseteq I(G^1)$, and adding $\{E_e \to F_e : e \in A_F\} \cup \{E_e \to C_e : e \in B\}$ yields $C^0(Y)$.
  - From $G^2$: $K_1 = G^2 \cup \{E_e \to C_e : e \in B\}$ is acyclic (layering $\{A, D, G, C_{e \in Y}\} \to E \to C_{e \in B} \to F \to V \to B$, max path length $5$); for each $e \in B$, $\mathrm{Pa}_{K_1}(C_e) = \{E_e\}$ and $\mathrm{Pa}_{K_1}(F_e) = \{E_e, C_e\}$ (since $B_e \to C_e \notin G^2$), so $C_e \to F_e$ is an exact covered arc; reversing all $e \in B$ yields $K_2$ with $I(K_2) = I(K_1) \subseteq I(G^2)$, and adding $\{B_e \to C_e : e \in A_F\} \cup \{B_e \to F_e : e \in Y\}$ yields $C^0(Y)$.
  - Thus $I(C^0(Y)) \subseteq I(G^1) \cap I(G^2)$ unconditionally.

### 2.3 Reverse Direction (§5, Steps 1–4 & Lemmas 3–4)
- **Step 1:** Every arc of $C^1$ appears in $G^1$ or $G^2$ and $\{C_e, F_e\}$ is adjacent in both, so Corollary 1 with $S = \{x, y\}$ forces the full $8$-edge skeleton per component.
- **Step 2 & Lemma 3:** The halves $H_{\mathrm{out}}(e) = \{A_e, B_e, C_e\}$ and $H_{\mathrm{in}}(e) = \{D_e, G_e, E_e, F_e\}$ partition $\mathbf{V}_L \setminus V_F$ pairwise disjointly (including for anti-parallel pairs $(i, j), (j, i)$, since $F$ has no self-loops). Verified by independent clean-room brute-force enumeration over **all** directed graphs on $S_{\mathrm{out}}(e)$ ($2^3 \cdot 3^3 = 216$ graphs; $63$ valid DAGs) and $S_{\mathrm{in}}(e)$ ($2^4 \cdot 3^6 = 11{,}664$ graphs; $1{,}374$ valid DAGs) without relying on branching order:
  - Exact Pareto minimal lower envelope of all 62 deviating DAGs on $S_{\mathrm{out}}(e)$: $\{(1, 32), (9, 0), (18, -72)\}$ (subset of Lemma 3(1)'s 6-point envelope).
  - Exact Pareto minimal lower envelope of all 1,373 deviating DAGs on $S_{\mathrm{in}}(e)$: $\{(1, 72), (2, 16), (4, 0)\}$ (subset of Lemma 3(2)'s 6-point envelope).
- **Step 3:** On any non-deviating edge $e \notin \mathrm{DEV}_{\mathrm{out}} \cup \mathrm{DEV}_{\mathrm{in}}$:
  - If $C_e \to F_e$, Corollary 1 on $\{B_e, C_e, F_e\}$ against $G^1$ forces $B_e \to F_e$, giving both $V_i \to B_e \to F_e \to V_j$ (hence $e \in Y$, $\Delta_{C^0}(e) = 10$) and $p_C(F_e) \ge 12 = p_{C[S_{\mathrm{in}}(e)]}(F_e) + 10$ (extra parents $\{B_e, C_e\} \cap S_{\mathrm{in}}(e) = \emptyset$).
  - If $F_e \to C_e$, Corollary 1 on $\{C_e, E_e, F_e\}$ against $G^2$ forces $E_e \to C_e$, giving $p_C(C_e) \ge 16 = p_{C[S_{\mathrm{out}}(e)]}(C_e) + 12 \ge p_{C[S_{\mathrm{out}}(e)]}(C_e) + \Delta_{C^0}(e)$ (extra parents $\{E_e, F_e\} \cap S_{\mathrm{out}}(e) = \emptyset$).
  - No double counting occurs when summing across $V_F$, $H_{\mathrm{out}}(e)$, and $H_{\mathrm{in}}(e)$.
- **Step 4 & Lemma 4:** Since all $H_{\mathrm{out}}(e)$ ($e \in \mathrm{out}_F(i)$) and $H_{\mathrm{in}}(e)$ ($e \in \mathrm{in}_F(i)$) are pairwise disjoint subsets of $\mathbf{V}_L \setminus \{V_i\}$, the parent-product lower bound on $p_C(V_i)$ is exact and monotone in every $(m, \Delta)$. Exhaustive clean-room check over all 313 Pareto tuples (and `verify.py`'s 1,534 envelope tuples) for $\mathrm{in}_F(i) + \mathrm{out}_F(i) \le 3$ confirms slack $\ge 0$ everywhere (`min_slack = 0` only at `ndev = 0`; strictly positive whenever `ndev >= 1`). Thus $\mathrm{params}(C^0(Y)) \le \mathrm{params}(C) \le d \implies |B| \le k$.

---

## 3. Computational Verification

### 3.1 Provided Verifier (`verify.py`)
```text
.venv/bin/python -B -W error -u targets/pena-jair3427-consensus-dag-2-arb/verify.py
```
Exit code `0`, verbatim stdout matching `TARGET.md`:
```text
AST_SELF_AUDIT=PASS nodes=5868 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | TRIPLES_1=4608 ONLY_G=0 ONLY_C=320 | FWD_CASES=25 OUT_SUP=[(1, 32), (1, 64), (9, 0)] IN_SUP=[(2, 16), (2, 64), (4, 0), (18, 0)] | CHARGE_TUPLES=1534 MIN_SLACK=0 | CYC3=(n:24,c1:624,c0:656) | ALL_CHECKS_PASSED
```

### 3.2 Clean-Room Independent Verification
Implemented an independent active-simple-path DFS $d$-separation checker from scratch (completely independent of Bayes-Ball) and ran brute-force enumeration over **all** directed graphs on $S_{\mathrm{out}}(e)$ (216 graphs, 63 valid DAGs) and $S_{\mathrm{in}}(e)$ (11,664 graphs, 1,374 valid DAGs), plus exhaustive Lemma 4 checking across all 313 exact Pareto tuples:
- Exact Pareto deviating frontiers: `OUT = [(1, 32), (9, 0), (18, -72)]`, `IN = [(1, 72), (2, 16), (4, 0)]`.
- Lemma 4: `313/313` PASS, `min_slack = 0`, `nonzero_tight = 0` (every deviating tuple has strictly positive slack).

---

## 4. Non-Blocking Minor Nits (No Fix Required)

1. **Path-length off-by-one in acyclicity prose:** `PROOF.md` §4 L79 states that every directed path in $G^2$ has length at most $3$ (actual max is $4$: $D_{hi} \to E_{hi} \to F_{hi} \to V_i \to B_{ij}$), and §5 L104 states $K_1$ has max path length $4$ (actual max is $5$: $D_{hi} \to E_{hi} \to C_{hi} \to F_{hi} \to V_i \to B_{ij}$). Both $G^2$ and $K_1$ are unconditionally acyclic by strict topological layering.
2. **Parenthetical intuitive prose slips:** `PROOF.md` L156 contains a self-corrected arithmetic remark (`144+16+9+9=178` corrected in the same sentence to `p(E)=2`, sum `171=99+72`), and L190 intuitive summary cites `>= +140 at m_in >= 9` whereas $(18, 0)$ at $\mathrm{in}_F = 1$ gives $8(18-2)-12 = +116 > 0$. Neither affects the exhaustive proofs of Lemmas 3 and 4.
3. **`verify.py` docstring nit:** Line 12 docstring mentions `(min +14)` for `C1[S_out(e)]` single-arc supergraphs; the code itself correctly asserts `[(1, 32), (1, 64), (9, 0)]`.

---

## 5. Verdict

**PASS** — `"written proof, internally audited"`. Ready for fresh Gate 3 novelty verification (`@watch-2`, disjoint from Gate 2 `watch-4`).
