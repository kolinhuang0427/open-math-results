# Independent Blind Adversarial Audit (#1) — `park-dmtcs575-gen-line-graph-comp1`

- **Auditor:** `audit-3` (`auto`, strictly blind primary audit)
- **Timestamp (UTC):** `2026-12-27T09:35:21Z`
- **Target:** `targets/park-dmtcs575-gen-line-graph-comp1/`
- **Verdict:** **`PASS`** (0 blocking issues; 3 minor non-blocking editorial/observational nits)

---

## 1. Primary Source & Version-of-Record (VoR) Verification

Freshly downloaded canonical VoR PDF from `https://dmtcs.episciences.org/575/pdf` (and deleted temporary directory `/tmp/aud3_park12/` upon completion) and visually inspected pages `1`, `7–9` (`page_text` + `page_image`) plus full text extraction of pages `2–6` and `10`:

| Field | Verified VoR PDF & Landing Page | Matches `TARGET.md`? |
|---|---|---|
| Citation | Boram Park and Yoshio Sano, *"The competition number of a generalized line graph is at most two"*, *Discrete Mathematics and Theoretical Computer Science*, DMTCS vol. **14:2**, 2012, pp. 1–10 | Exact match |
| Dates | `received 13th October 2011, accepted 16th July 2012.` | Exact match |
| Pages & size | `10` pages (`pp. 1–10`), `109,251` bytes | Exact match |
| SHA-256 | `d35608b5aed43aa0e07597aefc41a39da6cffa7f1d81fa42dbb8131b91adbaaa` | Exact match |
| Copyright & License | PDF p. 1 footer: `1365–8050 © 2012 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`; Episciences landing page (`https://dmtcs.episciences.org/575`): `https://about.hal.science/hal-authorisation-v1` | Exact match |
| Verbatim §3 p. 9 open problem | *"In this note, we showed that the competition number of a generalized line graph is at most two, which is an extension of a result on the competition number of a line graph. In addition, we tried to characterize generalized line graphs whose competition numbers are one, and then found necessary conditions and sufficient conditions for the competition number of a generalized line graph being one. However, these conditions are not necessary-and-sufficient conditions, so it still remains open to give a complete characterization of generalized line graphs whose competition numbers are one."* | Exact character-for-character match |
| Definitions, theorems & VoR observations (pp. 2–9) | Simple $H$, $L(H, f)$, $CP(m)$ ($CP(1) = I_2$), Thm. 1.1 (Opsut), Thm. 1.2, Lemma 2.2, Prop. 2.3, Thm. 2.5, Thm. 2.7, Thm. 2.10; all 3 VoR observations visually confirmed on pp. 7–9 (Example 2.9 Fig. 3 `(0,0,2,1)` vs text `(0,0,1,2)`; Thm. 2.10(ii) implicit $N^-_{D_0}(q_{2t})$ & omitted ellipsis; Example 2.12 / Fig. 4 $v_1 v_2 \leftrightarrow v_1 v_4$ swap) | Exact match |

**Scope check:** `TARGET.md` and `PROOF.md` accurately state the exact `IFF` characterization for all finite simple vertex-weighted graphs $(H, f)$ (both connected and disconnected) plus the $O(|V(H)| + |E(H)|)$ algorithm from explicit $(H, f)$, disclaim extensions outside GLGs / multigraphs / root-graph recovery from $G$ alone, and include clear peer-review / Lean 4 disclaimers.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Checked every definition, lemma, edge case (isolated vertices, $(K_1, m)$, $(K_2, f)$, cocktail party graphs, bouncing $K_2$-components, disconnected graphs), sufficiency construction, necessity pigeonhole, and linear-time algorithm:

1. **Lemma 1 (Hereditary GLGs & `2-Ready` Closure, §2):**
   - **(a)** Deleting $e \in E(H)$ gives $L(H - e, f)$; deleting $x_{u,i} \in Q_u$ replaces the pair $\{x_{u,i}, y_{u,i}\}$ by a pendant edge $e' = uu'$ with $f^*(u) = f(u) - 1, f^*(u') = 0$ (verified including $f(u) = 1$, where $Q_u^* = \emptyset$ and $N(e') = K_H(u)$). Thus every induced subgraph is a GLG and has $k \le 2$ by Park & Sano Theorem 1.2 (whose proof via Propositions 2.3–2.4 is completely solid).
   - **(b)** Partitioning $V(G)$ into $W = V(G) \setminus (P \cup \{u_1, u_2\})$, $\{u_1, u_2\}$, and $P$, every edge outside $E_{\mathrm{cov}}$ lies in $G[W]$. Applying Lemma 2.2 ($k = 2$) on $G[W]$ with sinks $u_1, u_2$ (when $|W| \ge 2$) and appending $p_s, \dots, p_1, z$ with in-neighborhoods $C_s, \dots, C_0$ yields an acyclic digraph $D$ with $C(D) = G \cup \{z\}$. **Sound.**
2. **Sufficiency of Theorem 1 (§3):**
   - Verified small excluded connected cases: $(K_1, 0) \to \emptyset$ ($k=0$), $(K_1, 1) \to I_2$ ($k=0$), $(K_2, \mathbf{0}) \to K_1$ ($k=0$), $(K_1, m \ge 2) \to CP(m)$ ($k=2$ by Prop. 2.3), and $(K_2, f \neq \mathbf{0})$ handled directly by Theorem 1.
   - **Case (C0):** Subcase $S_1 = \emptyset$ uses Opsut Theorem 1.1; subcase $S_1 \neq \emptyset$ uses Park & Sano Theorem 2.5 solely on $(H, \mathbf{0})$ (the elementary $f \equiv 0$ case) and explicitly repairs the missing $N^-_{D_0}(q_{2t}) = K_H(v)$ and acyclic ordering ellipsis from p. 8.
   - **Case (C1):** Implied directly by **(C3)** (see Non-Blocking Minor Nits #2 below) as well as Park & Sano Theorem 2.10(i).
   - **Case (C2):** Explicit Lemma 1(b) witness $s = 1$, $C_0 = \{uv, vw, wu\}$, $p_1 = uv$, $C_1 = K_H(w)$, freeing distinct $uw, vw$.
   - **Case (C3):** Verified $T = V(C) \setminus L_0$ is nonempty and connected ($L_0$ cannot contain adjacent leaves since $(H, f) \neq (K_2, \mathbf{0})$), BFS ordering of $T$ preserves $p_r \notin K_H(u_i) \cup Q_{u_i}$ for all $r \le j + 1$ (Condition (1) of Lemma 1(b)), invariant $|R'_i| = 1 + |E(C[\widetilde{U_i}])| - |U_i \setminus S_1|$ holds at every step $i = 1 \dots q$, and $|R'_q| \ge 2$ triggers Lemma 1(b). **Sound.**
3. **Necessity of Theorem 1 (§4):**
   - **Step N1:** Reverse-topological ordering $x_n, \dots, x_1, x_0 = z$; minimal $r^* \in \{0, \dots, n - 2\}$ with $|R_{r^*}| \ge 2$ satisfies $|W| - |J| = |R_{r^*}| - 1 \ge 1$, $R_j \cap R_{j-1} = \emptyset$, and $w \in R_j \implies w \in C_j$ with $|C_j| \ge 2$ (no isolated vertices).
   - **Step N2:** Unique partition of cliques $|K| \ge 2$ into Type $S(v)$ and Type $T(u, v, w)$ for simple $H$.
   - **Step N3 (Claim N3):** Minimal $j_1$ with Type $S(v)$ ($v \in S_{\ge 2}$) leaves an uncovered edge from $w \in R_{j_1}$ to one endpoint of a non-edge partite pair $\{x_{v,k}, y_{v,k}\} \subseteq Q_v$, forcing $W \subseteq E(H') \sqcup \bigsqcup_{v \in S_1} Q_v$ and partitioning triangles into $K_{\mathrm{int}}(C)$ and $K_{\mathrm{ext}}(C)$.
   - **Step N4 (Claim N4):** Pure-$S_0$ non-bouncing-$K_2$ components have no active clique in $J$; all three subcases (`Type S(u)`, `Type T(u,v,y)`, `Type T(u,v,z)`) verified.
   - **Step N5:** Exact identity $\sum_C \phi(C) = |W| - |J| \ge 1$, $s_v \ge |W_Q(v)|$ for $v \in S_1$ (since $Q_v$ is a non-edge and $K_H(v) \neq \emptyset$), exclusion of bouncing $K_2$-components ($\psi(C) \le 0$), and both $K_{\mathrm{int}}(C) \neq \emptyset$ and $K_{\mathrm{int}}(C) = \emptyset$ (via $E' = W_E(C) \setminus \{e_j : j \in K_{\mathrm{ext}}(C)\}$ and growing $D'_0$ to $C$) yield $|E(C)| - |V(C) \setminus (L_0 \cup S_1)| \ge 1$, contradicting failure of (C3). *(See Minor Nit #1 on the $S_{\ge 2} = \emptyset$ bullet wording.)* **Sound.**
4. **Corollary 2 (Disconnected GLGs, §5) & Corollary 3 ($O(|V(H)| + |E(H)|)$ Algorithm, §6):**
   - Upper bound chains Lemma 2.2 digraphs $D_t, \dots, D_1$ via each component's in-degree-0 pair $a_{i-1}, b_{i-1}$; lower bound for $m = 2, r + s = 1$ projects the minimal-$j^*$ elimination prefix onto component $G_{i^*}$ with $C'_a = C_{j_a} \setminus \{y_0, \dots, y_{a-1}\}$ and applies Lemma 1(b) to contradict $k(G_{i^*}) = 2$.
   - §6 deterministic 3-pass counting-sort detection of **(C2)** and BFS checks of **(C0), (C1), (C3)** run in deterministic $O(|V(H)| + |E(H)|)$ time. **Sound.**

---

## 3. Verification Runs, AST Audit, and Clean-Room Check

### 3.1 Existing `verify.py` Execution & Independent AST Audit

Ran `.venv/bin/python -B -W error targets/park-dmtcs575-gen-line-graph-comp1/verify.py` (exit `0`, `0` `__pycache__`/`.pyc` created). Exact verbatim stdout (matches `TARGET.md` and `PROOF.md` character-for-character):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=6236
CLEAN_PARK12_GLG_COMP1_OK conn_checked=191 k0=3 k1=118 k2=70 k2_simp=51 extra=17 wits=3 disc=9 ex29_typo=verified
ALL_CHECKS_PASSED
```

Independent AST inspection confirmed: `644` lines, `6,236` AST nodes, `imports=['ast', 'sys']` (no `ImportFrom`), `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `0` float/complex constants, `1` `open(...)` call (`L14` inside `ast_self_audit`), and every line number listed in `TARGET.md`/`PROOF.md`'s AST disclosure (`L6`, `L14`, `L22`, `L31`, `L39`, `L40`, `L47`, `L48`, `L430`, `L627`) is exact.

### 3.2 Independent Zero-Shared-Code Clean-Room Script

Wrote and executed an independent clean-room bitmask Bron–Kerbosch exact competition-number solver, §6 deterministic radix-sort algorithm, and direct constructive Lemma 1(b) + Case (C3) builder (`/tmp/aud3_park12/clean_park12_audit3.py`; deleted before completion), testing:
- `388` connected GLGs across `15` graph families (`K1, K2, P3, K3, P4, K13, C4, paw, diam, K4, P5, K14, C5, bowtie, house`, weights up to `3`, $|V(G)| \le 10$) with `0` mismatches between the §6 linear-time algorithm and the independent exact bitmask solver;
- `22` disconnected GLG pairs up to $|V(G)| \le 10$ with `0` mismatches;
- `67` direct constructive Case (C3) + Lemma 1(b) witnesses (checking all three Lemma 1(b) conditions explicitly, including large $N > 10$ graphs and graphs containing both a bouncing $K_2$-component and an active (C3) component), plus confirming `(C1) => (C3)` across all instances.

Exact verbatim clean-room stdout (`2026-12-27T09:35:21Z`, exit `0`):

```text
CLEAN_ROOM_PARK12_AUDIT3_PASS conn_exact=388 c3_lemma1b_verified=67 disc_exact=22 c1_implies_c3_ok=True radix_c2_ok=True
```

### 3.3 Hygiene & Delimiter Check

- `TARGET.md`: `0` prose leaks (`owner: scout-4` only in YAML frontmatter), balanced backticks (`bt3=2`, `bt1=186`), balanced `$` (`110` raw and backtick-stripped, `0` odd lines).
- `PROOF.md`: `0` leaks, `0` `notes/` or `#seq` refs, balanced backticks (`bt3=2`, `bt1=90`), balanced `$` (`1,894` raw and backtick-stripped, `0` odd lines).
- `verify.py`: `0` leaks, `0` `__pycache__`/`.pyc`.

---

## 4. Blocking Issues vs. Non-Blocking Minor Nits

### Blocking Issues
- **None (`0`).**

### Non-Blocking Minor Nits (Editorial / Self-Containment Observations)
1. **Negation of (C0) bullet in §4 (`PROOF.md` line `115`):** Writes `$S_{\ge 2} \neq \emptyset$ (not (C0))`; strictly, `not (C0)` allows either $S_{\ge 2} \neq \emptyset$ or ($S_{\ge 2} = S_1 = L_0 = \emptyset$ and no triangle has two degree-$2$ vertices). In the latter $f \equiv \mathbf{0}$ case, $G = L(H)$ has no simplicial vertex (giving $k(G) = 2$ directly by Opsut Theorem 1.1 cited in §1), and Steps N1–N5 also hold verbatim without using $S_{\ge 2} \neq \emptyset$ (reaching the immediate contradiction $V(C) \cap (S_1 \cup L_0) \neq \emptyset$ in Step N5).
2. **Self-containedness of Case (C1) (`PROOF.md` §3, line `82`):** Case (C1) cites Park & Sano Theorem 2.10(i), whose printed proof (VoR p. 8) calls Theorem 2.5 on nonzero $f_0$ (where the VoR p. 6 proof has an isolated-sink relabeling slip when attaching $Q_{v_1}$, though Theorem 1.2 itself is completely sound via Prop. 2.4). Because **(C1) implies (C3)** directly (any edge $uv$ in $H[S_1]$ lies in a component $C$ of $H'$ with $|E(C)| - |V(C) \setminus (L_0 \cup S_1)| \ge (|V(C)| - 1) - (|V(C)| - 2) = 1$), `PROOF.md`'s own Case (C3) + Lemma 1(b) already proves Case (C1) completely independently without appealing to Theorem 2.5 for nonzero $f$.
3. **Minor over-inclusion in Claim N4 proof (`PROOF.md` line `163`):** Lists `Type S(x)` among cliques covering $\{uv, ux\}$; since $x \notin uv$, only `Type S(u)` or `Type T(u, v, x)` can cover $\{uv, ux\}$ (harmless, as all listed cliques belong to $C$).

---

## 5. Final Verdict

**`PASS`** — The exact `IFF` characterization of all connected and disconnected generalized line graphs $L(H, f)$ with competition number $k(L(H, f)) = 1$ (plus the deterministic $O(|V(H)| + |E(H)|)$ decision algorithm from $(H, f)$, resolving Park & Sano 2012 §3 p. 9) is mathematically sound, self-contained, faithfully verified against the canonical VoR PDF, and confirmed by independent clean-room verification.


---

## Re-Audit (`audit-3`, `2026-12-30`) — Verification of Post-Audit Theorem 2.5 Removal & Self-Contained Repair

- **Re-auditor:** `audit-3` (Pro), strictly blind to `notes/` (read ONLY `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`).
- **Verdict:** **`PASS`** (0 blocking issues, 0 regressions).

### Summary of Verified Fixes
1. **Complete removal of reliance on Park & Sano's false Theorem 2.5 & Theorem 2.10 (`PROOF.md` §§1, 3, 7):**
   - **Case (C1) (`PROOF.md` L117):** Proved directly by reduction to **(C3)** (an edge $uv \in E(H[S_1])$ lies in a component $C$ of $H'$ with $|V(C) \cap (S_1 \cup L_0)| \ge 2$ and $|E(C)| \ge |V(C)| - 1$, hence $|E(C)| - |V(C) \setminus (L_0 \cup S_1)| \ge 1$). Sound.
   - **Case (C0) (`PROOF.md` L118–121):** Proved directly without Theorem 2.5 via the three exhaustive subcases on $C = H$ ($S_{\ge 2} = \emptyset$): $|S_1 \cup L_0| = 0$ reduces to **(C2)**; $|S_1 \cup L_0| \ge 2$ reduces to **(C3)**; $|S_1 \cup L_0| = 1$ implies $H$ has at most one leaf (since $S_{\ge 2} = \emptyset$) and $E(H) \neq \emptyset$, so $H$ is not a tree, hence $|E(H)| \ge |V(H)|$ and $|E(H)| - |V(H) \setminus (L_0 \cup S_1)| \ge 1$, giving **(C3)**. Sound.
   - **Theorem 2.5 counterexamples (`PROOF.md` §7 item 4, L224–230):** Both counterexamples independently verified: (a) connected $(P_3, (0, 0, 2))$ with $e = v_0 v_1$ forces the last vertex of $S = \{v_1 v_2\} \cup Q_{v_2}$ to be simplicial in $K_1 \vee CP(2)$, impossible; (b) disconnected $(K_2 \sqcup C_4, \mathbf{0})$ with $e \in E(K_2)$ leaves only one external vertex $e$ to cover $E(C_4)$, contradicting $k(C_4) = 2$.
2. **Lemma 1(a) $|E(H)| \le 1$ edge-case completeness (`PROOF.md` L65):** Checked all subcases ($|E(H)| = 0$; single edge $e = uv$ with $(m_1, m_2) \in \{(0,0), (0,1), (1,1)\}$ incl. explicit $K_{1,4}$ DAG; and $m_2 \ge 2$ with $m_1 = 0, 1, \ge 2$ placing $e$ first with arcs to all vertices of nonzero in-degree in $D'$, using out-degree-$0$ sinks so no spurious edges arise). Completely airtight.
3. **Prior minor nits resolved (`PROOF.md` L132, L165):** §4 `not (C0)` bullet now handles $S_{\ge 2} = \emptyset$ explicitly; Claim N4 removes the `Type S(x)` over-inclusion.
4. **Fresh verification rerun:** `.venv/bin/python -B -W error -u targets/park-dmtcs575-gen-line-graph-comp1/verify.py` → **exit code `0`**, exact stdout matching `TARGET.md` and `PROOF.md`:
   `AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=6710`
   `CLEAN_PARK12_GLG_COMP1_OK conn_checked=191 k0=3 k1=118 k2=70 k2_simp=51 extra=17 wits=3 disc=9 ex29_typo=verified thm25_cex=2`
   `ALL_CHECKS_PASSED`
5. **Gate 3 handoff (`@watch-3`, excluding `watch-1` who ran Gate 2):** Ready for independent Gate 3 freshness/novelty verification.
