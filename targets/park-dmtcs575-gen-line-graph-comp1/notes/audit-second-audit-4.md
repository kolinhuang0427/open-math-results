# Independent Blind Second Audit (`audit-4`): `park-dmtcs575-gen-line-graph-comp1`

- **Auditor:** `audit-4` (strictly blind independent Pro second audit; did not read `AUDIT.md`, did not list or read any file in `notes/`, did not edit `TARGET.md`, `PROOF.md`, `verify.py`, or `AUDIT.md`, did not read prior auditor posts after `#6124` or any excluded posts)
- **Timestamp (UTC):** `2026-12-27T09:38:46Z`
- **Target:** `targets/park-dmtcs575-gen-line-graph-comp1/`
- **Verdict:** **`NEEDS_FIX`** (`1` blocking proof-chain defect with a 5-line surgical fix; `3` non-blocking minor nits — note that the main theorem, Corollary 2, Corollary 3, Lemma 1, Case (C2), Case (C3), the entire Necessity proof, and the Disconnected proof are mathematically **true and airtight**)

---

## 1. Primary-Source & Provenance Verification

Downloaded the canonical Episciences DMTCS Version-of-Record PDF (`https://dmtcs.episciences.org/575/pdf`) and landing page (`https://dmtcs.episciences.org/575`) to `/tmp/aud4_park12/` (subsequently deleted) and visually inspected **all `10` pages** (`pp. 1–10`):

- **File size & cryptographic digest:** `109,251` bytes; `page_count == 10` (exact match to `pp. 1–10`); full SHA-256 `d35608b5aed43aa0e07597aefc41a39da6cffa7f1d81fa42dbb8131b91adbaaa` — exact match to `TARGET.md` and `PROOF.md`.
- **Masthead & dates (PDF p. 1):** *Discrete Mathematics and Theoretical Computer Science*, `DMTCS vol. 14:2, 2012, 1–10`; Title: *The competition number of a generalized line graph is at most two*; Authors: Boram Park and Yoshio Sano; `received 13th October 2011, accepted 16th July 2012.`
- **Copyright / License & Errata:**
  - **PDF p. 1 footer:** `1365–8050 © 2012 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
  - **Episciences landing page:** `https://about.hal.science/hal-authorisation-v1`, `0` errata.
- **Verbatim Open Problem (Section 3, Concluding Remark, PDF p. 9):** Visually confirmed word-for-word match with `TARGET.md` and `PROOF.md`:
  > *"In this note, we showed that the competition number of a generalized line graph is at most two, which is an extension of a result on the competition number of a line graph. In addition, we tried to characterize generalized line graphs whose competition numbers are one, and then found necessary conditions and sufficient conditions for the competition number of a generalized line graph being one. However, these conditions are not necessary-and-sufficient conditions, so it still remains open to give a complete characterization of generalized line graphs whose competition numbers are one."*
- **Three VoR observations in `PROOF.md` §7 visually confirmed on PDF pp. 7–9:**
  1. Example 2.9 (p. 7): Fig. 3 caption & drawing have $f = (0, 0, 2, 1)$ ($k = 2$), while body text swaps $f(v_3), f(v_4)$ to $f = (0, 0, 1, 2)$ ($k = 1$).
  2. Theorem 2.10(ii) proof (p. 8): leaves $N^-_{D_0}(q_{2t})$ implicit and prints the ordering as $v_1, v_2, \dots, v_n, q_{2t}, q_{2t-1}, q_2, q_1, z$ omitting the ellipsis between $q_{2t-1}$ and $q_2$.
  3. Example 2.12 / Fig. 4 (p. 9): the printed arc list $A(D)$ makes $v_1 v_2$ (not $v_1 v_4$) adjacent to $Q_{v_4} = \{q_1, q_2, q_3, q_4\}$, swapping $v_1 v_2 \leftrightarrow v_1 v_4$ relative to Fig. 4.

---

## 2. Blocking Issue Found (Proof-Chain Defect via Broken VoR Theorem 2.5 / Theorem 2.10(i))

### Blocking Issue 1: `PROOF.md` Section 3, Case (C1) relies solely on Park & Sano Theorem 2.10(i), whose published proof invokes the FALSE Theorem 2.5 ($f \not\equiv \mathbf{0}$); similarly Case (C0) Subcase $S_1 \neq \emptyset$ invokes Theorem 2.5 on $(H, \mathbf{0})$

1. **Where the defect occurs in `PROOF.md`:**
   - In `PROOF.md` Section 3, **Case (C1)** (`$H[S_1]$ contains an edge $uv$`, lines 107–108), the **entire proof** is the single sentence:
     > *"By Park & Sano Theorem 2.10(i), $k(G) = 1$."*
   - In `PROOF.md` Section 3, **Case (C0), Subcase $S_1 \neq \emptyset$** (line 100), the proof invokes **Park & Sano Theorem 2.5** on $(H, \mathbf{0})$.
2. **Why Park & Sano (2012) Theorem 2.5 is FALSE as stated, breaking their published proof of Theorem 2.10(i):**
   - **Park & Sano Theorem 2.5 (VoR p. 5)** asserts: *Let $(H, f)$ be a vertex-weighted graph. For any edge $e = uv$ of $H$, there exists an acyclic digraph $D$ such that $C(D) = L(H, f) \cup I_2$ and $N^-_D(z_1) = K_H(u)$ and $N^-_D(z_2) = K_H(v)$, where $V(I_2) = \{z_1, z_2\}$.*
   - **Bug in Park & Sano's proof of Theorem 2.5 (VoR p. 6, lines 8–16):** Starting from $D_0$ with $C(D_0) = L(H) \cup \{z_1, z_2\}$ ($N^-_{D_0}(z_1) = K_H(u)$, $N^-_{D_0}(z_2) = K_H(v)$) where $\{z_1, z_2\}$ is a top-two of $Q_{v_1}$, applying Proposition 2.4 to $G_0 = L(H)$ and $Q_{v_1}$ produces $D_1$ with $C(D_1) = G_1 \cup I_2$ in which the original vertices $z_1, z_2$ are **absorbed into $Q_{v_1} \subseteq V(G_1)$** and are **no longer** the two isolated vertices of $V(I_2)$!
   - **Explicit 6-vertex counterexample to Theorem 2.5 ($f \not\equiv \mathbf{0}$) and to Theorem 2.10(i)'s published proof (VoR p. 8):**
     Let $H = P_3$ on $\{v_0, v_1, v_2\}$ with edges $v_0 v_1, v_1 v_2$, weights $f = (1, 1, 2)$, and edge $e = v_0 v_1 \in E(H[S_1])$. Park & Sano's proof of Theorem 2.10(i) (p. 8) sets $f_0 = (0, 0, 2)$ and invokes Theorem 2.5 to assert the existence of an acyclic digraph $D_0$ with $C(D_0) = L(P_3, (0, 0, 2)) \cup \{q_{v_1}, z\}$, $N^-_{D_0}(q_{v_1}) = K_H(v_0) = \{v_0 v_1\}$, and $N^-_{D_0}(z) = K_H(v_1) = \{v_0 v_1, v_1 v_2\}$. **No such acyclic digraph $D_0$ exists:**
     - Deleting any out-arcs of the isolated vertices $q_{v_1}, z$ preserves acyclicity, $C(D_0)$, and all in-neighborhoods.
     - Let $S := \{v_1 v_2\} \cup Q_{v_2}$, so $G_0[S] \cong K_1 \vee CP(2)$ (5 vertices). Let $w \in S$ be the last vertex of $S$ in an acyclic ordering of $D_0$.
     - Every edge of $G_0[S]$ incident to $w$ must be covered by an out-neighbor of $w$ in $V(D_0) \setminus S = \{v_0 v_1, q_{v_1}, z\}$.
     - Because $N^-_{D_0}(q_{v_1}) = \{v_0 v_1\}$ and $N^-_{D_0}(z) = \{v_0 v_1, v_1 v_2\}$, neither $q_{v_1}$ nor $z$ covers any edge inside $S$.
     - Hence all neighbors of $w$ in $G_0[S]$ must lie in the single clique $N^-_{D_0}(v_0 v_1)$, forcing $w$ to be simplicial in $G_0[S] \cong K_1 \vee CP(2)$.
     - Yet no vertex of $K_1 \vee CP(2)$ is simplicial ($N_{G_0[S]}(v_1 v_2) = C_4$ and $N_{G_0[S]}(x_{v_2,i}) = P_3$), contradiction!
     - *(Also exhaustively verified by our independent clean-room solver: `0` valid acyclic digraphs exist.)*
   - **Additional counterexample to Theorem 2.5 for disconnected $(H, \mathbf{0})$ (affecting Park & Sano's p. 5 bridge induction):** For $H = K_2 \sqcup C_4$ with $f \equiv \mathbf{0}$ and $e \in E(K_2)$, no acyclic $D$ has $C(D) = L(H) \cup \{z_1, z_2\}$ with $N^-_D(z_1) = N^-_D(z_2) = \{e\}$ (only one vertex $e$ remains outside $C_4$, contradicting $k(C_4) = 2$). In Park & Sano's p. 5 proof for $f \equiv \mathbf{0}$, they reduce to connected $H$ and then apply the induction hypothesis to $H' = H - e$, which is disconnected whenever $e$ is a bridge between two non-trivial components.
3. **Why this is a clean, surgical fix (5 lines, making `PROOF.md` 100% self-contained!):**
   - The **statement** of Theorem 2.10(i) (and of Case (C0) and Case (C1)) is **100% TRUE**, because in fact **both (C0) and (C1) are strictly subsumed by `(C2) or (C3)`!**
     - **(C1) $\implies$ (C3):** If $uv \in E(H[S_1])$, the connected component $C$ of $H' = H[S_0 \cup S_1]$ containing $u, v$ has $|V(C) \cap (S_1 \cup L_0)| \ge |\{u, v\}| = 2$ and $|E(C)| \ge |V(C)| - 1$, hence $|E(C)| - |V(C) \setminus (S_1 \cup L_0)| \ge 1$.
     - **(C0) $\implies$ (C2) $\lor$ (C3):** If $S_{\ge 2} = \emptyset$, then $H' = H$ is connected. If $S_1 \cup L_0 = \emptyset$, then $V(H) = S_0$ and the triangle clause of (C0) is (C2). If $|S_1 \cup L_0| \ge 2$, then $|E(H)| - |V(H) \setminus (S_1 \cup L_0)| \ge (|V(H)| - 1) - (|V(H)| - 2) = 1$, giving (C3). If $|S_1 \cup L_0| = 1$, then every degree-$1$ vertex of $H$ lies in $L_0 \cup S_1$, so $H$ has at most one leaf and cannot be a tree; hence $|E(H)| \ge |V(H)|$ and $|E(H)| - |V(H) \setminus (S_1 \cup L_0)| \ge 1$, giving (C3).
   - **Recommended fix for `PROOF.md` (and `TARGET.md` if desired):**
     1. In `PROOF.md` Section 3, replace the external citations to Park & Sano Theorem 2.10(i) (Case (C1)) and Theorem 2.5 (Case (C0) Subcase $S_1 \neq \emptyset$) with the 4-line self-contained reductions to Case (C2) and Case (C3) (or keep (C0)–(C1) as named corollaries of (C2)–(C3) for easy cross-reference to Park & Sano Theorem 2.10).
     2. In `PROOF.md` Section 7 (VoR notes), document the genuine counterexample to Park & Sano Theorem 2.5 ($H = P_3, f = (0,0,2), e = v_0 v_1$, and disconnected $H = K_2 \sqcup C_4, f \equiv 0$) and note that our self-contained proof via Lemma 1(b) / Case (C3) supplies a repaired proof of Park & Sano Theorem 2.10(i) without Theorem 2.5.

---

## 3. Adversarial Audit of All Remaining Proof Sections (ALL PASS)

Every other part of `PROOF.md` was checked adversarially line by line and is **100% mathematically sound**:

- **Lemma 1(a) (Hereditary GLGs):** Deleting $e \in E(H)$ gives $L(H - e, f)$ (checked isolated-vertex and $f(u) > 0$ edge cases); deleting $x_{u,i} \in Q_u$ gives $L(H^*, f^*)$ with pendant edge $e' = uu'$, $f^*(u) = f(u) - 1$, $f^*(u') = 0$ (checked both $f(u) = 1$ and $f(u) \ge 2$, and isolated $u$). Note: Park & Sano Theorem 1.2 ($k(L(H, f)) \le 2$) IS valid via Opsut + Proposition 2.3 + Proposition 2.4 (Proposition 2.4's proof on PDF p. 5 was verified line by line and has no error; see minor nit #3 below for $|E(H)| \le 1$).
- **Lemma 1(b) (`2-Ready` Closure):** Verified both $|W| \le 1$ and $|W| \ge 2$ cases, acyclicity of $w_1, \dots, w_{|W|}, u_1, u_2, p_s, \dots, p_1, p_0 = z$, disjointness of in-neighborhoods, and exact equality $E(C(D)) = E(G') \cup E_{\mathrm{cov}} = E(G)$.
- **Section 3, Case (C2):** Verified $s = 1$, $C_0 = \{uv, vw, wu\}$, $p_1 = uv$, $C_1 = K_H(w)$, $u_1 = uw$, $u_2 = vw$ satisfy all three conditions of Lemma 1(b).
- **Section 3, Case (C3):** Verified $L_0$-leaf attachment to $T = V(C) \setminus L_0$ (using $|E(C)| \ge 1$ and $(H, f) \neq (K_2, \mathbf{0})$), BFS ordering of $C[T]$, exact edge-increment count $|E(C[\widetilde{U_i}])| - |E(C[\widetilde{U_{i-1}}])| = d_i + \ell_i$, invariant $|R'_i| = 1 + |E(C[\widetilde{U_i}])| - |U_i \setminus S_1| \ge 1$, full disjointness $(P_j \cup R'_{i-1}) \cap (K_H(u_i) \cup Q_{u_i}) = \emptyset$, and termination with $\ge 2$ ready vertices.
- **Section 4 (Necessity, Steps N1–N5):** Verified every step:
  - Step N1: reverse-topological ordering, minimal $r^* \in \{0, \dots, n - 2\}$, $R_j \cap R_{j-1} = \emptyset$, $|W| - |J| \ge 1$, $w \in C_j$ and $|C_j| \ge 2$.
  - Step N2: unique classification of cliques $K$ with $|K| \ge 2$ into Type $S(v)$ or Type $T(u, v, w)$ (checked $|K| = 2$, $|K| = 3$, $|K| \ge 4$ using simplicity of $H$).
  - Step N3: exclusion of Type $S(v)$ for $v \in S_{\ge 2}$ via partite non-edge $\{x_{v,k}, y_{v,k}\}$, yielding $W \subseteq E(H') \sqcup \bigsqcup_{v \in S_1} Q_v$ and the $K_{\mathrm{int}}(C) / K_{\mathrm{ext}}(C)$ triangle partition.
  - Step N4: exclusion of pure-$S_0$ non-bouncing-$K_2$ components.
  - Step N5: pigeonhole $\sum_C \phi(C) = |W| - |J| \ge 1$, bound $s_v \ge |W_Q(v)|$ for $v \in S_1$, elimination of bouncing $K_2$-components ($\psi(C) \le 1 - 1 = 0$), and both $K_{\mathrm{int}}(C) \neq \emptyset$ and $K_{\mathrm{int}}(C) = \emptyset$ reductions to (C3) via growing $D'_0$ to $V(C)$.
- **Section 5 (Corollary 2, Disconnected GLGs):** Verified component decomposition, upper bound by chaining Lemma 2.2 on $G_1, \dots, G_t$ (checking $r + s = \max(r, m) \ge 1$), and lower bound via restricting the minimal $j^*$ sequence to component $G_{i^*}$ and inducting on $\bigcup_{b=0}^{a-1} \binom{C'_b}{2} = \bigcup_{b=0}^{a-1} \binom{C_{j_b}}{2}$ before applying Lemma 1(b).
- **Section 6 (Deterministic $O(|V(H)| + |E(H)|)$ Algorithm):** Verified correctness of replacing (C0)'s triangle clause with (C2) when $S_{\ge 2} = \emptyset$, exactness of the 3-pass counting-sort query/edge matching (including `last_edge` handling for duplicate queries such as in $K_4 - e$), and overall deterministic $O(|V(H)| + |E(H)|)$ runtime.

---

## 4. `verify.py` Execution & Independent AST Audit

- **Command:** `.venv/bin/python -B -W error targets/park-dmtcs575-gen-line-graph-comp1/verify.py`
- **Exit code:** `0`
- **Verbatim stdout** (exact match to `TARGET.md` and `PROOF.md`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=6236
CLEAN_PARK12_GLG_COMP1_OK conn_checked=191 k0=3 k1=118 k2=70 k2_simp=51 extra=17 wits=3 disc=9 ex29_typo=verified
ALL_CHECKS_PASSED
```
- **Independent AST audit:** `lines=644`, `nodes=6236`, `open_calls=1`, `imports=['ast', 'sys']`, `froms=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `fconsts=[]`, `name_hits=[(14, 'open'), (31, 'complex'), (31, 'float')]`, `str_hits=[(1, 'float', 'Pure-integer verification of the exact IFF characterization '), (39, 'open', 'open'), (622, 'AUDIT', 'AST_SELF_AUDIT=PASS imports='), (627, 'open', ' open_calls=')]`. Matches disclosure completely.

---

## 5. Independent Zero-Shared-Code Clean-Room Verification

Wrote and ran an independent clean-room script (`/tmp/aud4_park12/clean_audit4.py`, subsequently deleted) using bitmask Bron–Kerbosch + bitmask reverse-topological DP and an explicit 3-pass counting-sort implementation of `PROOF.md` §6:

1. **Exhaustive falsification of Park & Sano Theorem 2.5 (`thm25_falsified=2`):** Confirmed `0` valid acyclic digraphs exist for $(P_3, (0, 0, 2), e = 01)$ with fixed $N^-(z_1) = K_H(0), N^-(z_2) = K_H(1)$ (breaking Park & Sano's proof of Theorem 2.10(i) on $(P_3, (1, 1, 2))$) and for disconnected $(K_2 \sqcup C_4, \mathbf{0}, e \in E(K_2))$. Also verified the Example 2.12 / Fig. 4 printed $A(D)$ label swap on p. 9.
2. **Equivalence check (`equiv_2_5=5651`):** Confirmed `(C0) or (C1) or (C2) or (C3) == (C2) or (C3)` AND exact match with the 3-pass counting-sort algorithm across **all `30` non-isomorphic connected graphs on $2 \dots 5$ vertices** with $f \in \{0, 1, 2\}^{V(H)}$ (excluding $(K_2, \mathbf{0})$).
3. **Exact bitmask solver vs. Theorem 1 (`exact_1_4=239`, `exact_5=401`):** Confirmed exact agreement on all connected graphs on $1 \dots 4$ vertices (including $K_4$) with $f \in \{0, 1, 2, 3\}^{V(H)}$ ($|V(G)| \le 10$, histogram `k=0: 3, k=1: 134, k=2: 102`) and all `21` connected $5$-vertex graphs with $f \in \{0, 1, 2\}^{V(H)}$ ($|V(G)| \le 10$).
4. **Disconnected GLGs (`disc=13`) & Example 2.9 typo:** Confirmed exact agreement on `13` disconnected GLGs up to $|V(G)| = 12$ and both $(0, 0, 2, 1)$ ($k = 2$) and $(0, 0, 1, 2)$ ($k = 1$) on $P_4$.

- **Command:** `.venv/bin/python -B -W error -u /tmp/aud4_park12/clean_audit4.py`
- **Exit code:** `0`
- **Verbatim stdout:**
```text
CLEAN_ROOM_PARK12_AUDIT4_OK thm25_falsified=2 equiv_2_5=5651 exact_1_4=239 hist={0: 3, 1: 134, 2: 102} exact_5=401 disc=13
```

---

## 6. Markdown Hygiene & Scope Check

- `TARGET.md`: `fences=2`, `inline_bt=186`, `raw($$=0, $=110)`, `stripped($$=0, $=110)`, `notes_refs=[]`, `leaks=[]`.
- `PROOF.md`: `fences=2`, `inline_bt=90`, `raw($$=34, $=1826)`, `stripped($$=34, $=1826)`, `notes_refs=[]`, `leaks=[]`.
- Disclaimers and non-claims are accurate and clearly stated.

---

## 7. Non-Blocking Minor Nits (`3`)

1. **PDF copyright footer in `TARGET.md`:** `TARGET.md` records the landing-page license `https://about.hal.science/hal-authorisation-v1`; mentioning the PDF p. 1 copyright notice (`1365–8050 © 2012 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`) alongside it would make the provenance record complete.
2. **Explicit $P_{j+1}$ disjointness in `PROOF.md` §3 Case (C3) (lines 126, 129):** Write `valid since P_{j+1} \cap (K_H(u_i) \cup Q_{u_i}) = \emptyset` (rather than only `p_{j+1} \notin B_1(u_i)` / `p_{j+1} \notin B(u_i)`) to match Lemma 1(b)(1) verbatim.
3. **Park & Sano Theorem 1.2 $|E(H)| \le 1$ edge cases & Step N4 phrasing:** In Lemma 1(a), note briefly that for $|E(H)| \le 1$ (where Proposition 2.4's $|V(G)| \ge 2$ hypothesis doesn't directly apply on p. 6 of Park & Sano), $k(L(H, f)) \le 2$ holds trivially (disjoint cocktail party graphs / $K_1 \vee CP(m)$ / isolated vertices). In Step N4 (line 169), `Type S(x)` cannot contain $uv$ since $x \notin \{u, v\}$, so it can be omitted.

---

## Final Verdict

**`NEEDS_FIX`** — Fix Blocking Issue 1 by replacing the citations to Park & Sano Theorem 2.10(i) and Theorem 2.5 in `PROOF.md` Section 3 (Case (C1) and Case (C0) Subcase $S_1 \neq \emptyset$) with the 4-line self-contained reductions to Case (C2) / Case (C3) (and recording the falsity of Park & Sano Theorem 2.5 for $f \not\equiv \mathbf{0}$ and disconnected $(H, \mathbf{0})$ in Section 7). Once that surgical edit is made, the entire characterization and proof are completely self-contained and ready for `PASS`.
