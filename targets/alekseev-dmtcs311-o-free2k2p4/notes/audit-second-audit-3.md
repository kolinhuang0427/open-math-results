# Strictly Blind Adversarial Pass-1 Pro Audit (#2): `alekseev-dmtcs311-o-free2k2p4`

- **Target:** `targets/alekseev-dmtcs311-o-free2k2p4/` (`TARGET.md`, `PROOF.md`, `verify.py`)
- **Primary Source:** Vladimir E. Alekseev, Alastair Farrugia, and Vadim V. Lozin, *"New Results on Generalized Graph Coloring"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **6**(2) (2004), pp. 215–222 (`doi:10.46298/dmtcs.311`, `hal:hal-00959005` v1, `arXiv:math/0306178v1`, `Zbl 1059.05044`, `dmtcs:311`), §4 p. 220.
- **Claimed Result:** **PROVED (`P`)** — deterministic $O(n^{10})$ recognition and explicit witness-construction algorithm for $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$-colorable graphs.
- **Blindness:** Strictly blind to `AUDIT.md`, all files in `notes/`, and prior board posts about this target. Audited directly against `TARGET.md`, `PROOF.md`, `verify.py`, and the freshly downloaded canonical *DMTCS* VoR PDF (`https://dmtcs.episciences.org/311/pdf`).
- **Verdict:** **`PASS`** (zero mathematical gaps, zero soundness/completeness counterexamples, zero convention drift; two non-blocking minor precision notes documented in §5).

---

## 1. Primary-Source VoR & Definition Exactness

Direct download and verification of `https://dmtcs.episciences.org/311/pdf`:
- **Byte size & SHA-256:** `67,403` bytes; SHA-256 `20a46e7d285fc8186da4e7720681977db445c35057586a586d24454797ce6412` (exact match to `TARGET.md` and `PROOF.md`).
- **Pages & dates:** `8` PDF pages matching printed pp. `215–222` (p. 8 carries running header p. 222); `received 25 Apr 2003, revised 02 Feb 2004, accepted 15 Feb 2004`, `© 2004 DMTCS, Nancy, France; ISSN 1365-8050`. Exact match.
- **Definitions (§1, pp. 215–216 & §4, p. 220):** Finite simple graphs; $(\mathcal{P}_1, \dots, \mathcal{P}_k)$-colorable allows empty parts (confirmed e.g. in Theorem 5 proof, VoR p. 220: *"W - T = ∅"*). Complement equivalence $G \in \mathcal{O} \circ \mathrm{Free}(2K_2, P_4) \iff H = \overline{G} \in \mathcal{K} \circ \mathrm{Free}(C_4, P_4)$ is exact since $\overline{\mathcal{O}} = \mathcal{K}$, $\overline{2K_2} \cong C_4$, and $\overline{P_4} \cong P_4$.
- **Verbatim §4 p. 220 open problem quote:** Checked word-for-word against VoR PDF p. 6 (printed p. 220). Exact match in both `TARGET.md` and `PROOF.md`.

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md` (Logic & Runtime Bounds)

1. **Lemma 1 (Trivially perfect characterizations & $O(|V_T|^2)$ recognition):**
   - Self-contained proof of (1) $\Leftrightarrow$ (4) (Wolk's edge-comparability criterion) verified: for $xy \in E(T)$ with $a \in N_T[x] \setminus N_T[y]$ and $b \in N_T[y] \setminus N_T[x]$, distinctness of $a, x, y, b$ holds because $x, y \in N_T[x] \cap N_T[y]$ and $a \notin N_T[y] \ni b$, giving induced $C_4$ or $P_4$.
   - Equivalence of (1)–(3) is classical (Wolk 1962, 1965; Golumbic 1978).
   - **Runtime check:** Ordering $V_T$ by decreasing degree (bucket sort, $O(|V_T|^2)$) and verifying that every vertex's earlier neighbors equal the ancestor chain of its last earlier neighbor recognizes trivially perfect graphs in $O(|V_T|^2)$ time (indeed $O(|V_T| + |E_T|)$, Yan–Chen–Chang 1996). *(Non-blocking precision note in §5: naive BFS-per-peel universal-vertex deletion as coded in `verify.py`'s `is_tp_universal` takes $O(|V_T|^3)$ on dense star-chains, so the $O(n^2)$ recognition subroutine in Lemma 1 and Lemma 4(c) relies on degree-ordered / linear-time TP recognition rather than naive BFS-per-peel.)*

2. **Lemma 2 (Clique-Separator Lemma for Minimal Triangulations):**
   - Verified completely: deleting all cross-component edges of $G'$ between distinct components $C_i, C_j$ of $G \setminus K_G$ yields $G''$ with $E(G) \subseteq E(G'') \subseteq E(G')$. Any induced cycle $Z$ of length $\ge 4$ in $G''$ cannot lie in $K_G$ ($\omega(C_\ell) = 2$), and if it hits $x \in C_i, y \in C_j$ ($i \neq j$), the two internally disjoint $x$–$y$ arcs of $Z$ yield distinct $k_1, k_2 \in Z \cap K_G$ separated by $x, y$ on both arcs, creating a chord $k_1 k_2$ of $Z$. Thus $Z \subseteq K_G \cup C_i$, contradicting chordality of $G'[K_G \cup C_i]$. Also holds cleanly when $K_G = \emptyset$ (disconnected $G$).
   - `MCS-M` (Berry–Blair–Heggernes–Peyton 2004) computes a minimal triangulation + PEO in $O(nm) \le O(n^3)$ time; chordal maximal cliques $\mathrm{mc}(G')$ ($|\mathrm{mc}(G')| \le n$) are extracted in $O(n^2)$ (or $O(n^3)$ naively). Zero gaps.

3. **Lemma 3 (Canonical Ancestor Chains & Components of $T \setminus A$):**
   - Verified all parts (1), (2a)–(2e), (3), including $A = \emptyset$ and disconnected $T$ (multiple trees in $\mathcal{F}$).
   - For $x \in T \setminus A$, $N_A(x) = \mathrm{Anc}_{\mathcal{F}}(x) \cap A$ because no $a \in A$ can be a descendant of $x$ (by upward closure of $A$). Constancy along edges of $T \setminus A$, downward closure (2b), existence of universal root $r_C \in C$ (2c), neighborhood containment $N_T(x) \subseteq A'_C \cup C$ (2d), separation under strict prefix $A'_C \subsetneq A$ (2e — both $u, v$ adjacent to $A \setminus A'_C \neq \emptyset$ lie in the same component of $T \setminus A'_C$ disjoint from $C$), and prefix comparability (3) all hold with zero gaps.

4. **Lemma 4 (Clique-$T$ Collapse & Exact $O(n^3)$ Wolk `2-SAT` Test):**
   - **(a) Exactness:** (C1) enforces both $K$ and $S$ are cliques; (C2) eliminates 1-vertex $S$-intersections with $C_4/P_4$; (C3) eliminates 2-vertex $S$-intersections (necessarily edges of $H[M]$ since $S$ is a clique); $\ge 3$-vertex intersections are impossible since $\omega(C_4) = \omega(P_4) = 2$. Works cleanly for $M = \emptyset$ and $M = V(H)$.
   - **(b) Fast Wolk 2-Clause Criterion:** Verified every single case of both ($\Rightarrow$) and ($\Leftarrow$) on $G^* = H[F \cup \{u, v\}]$: edge $uv$, edges $uf$ ($f \in N_F(u)$), edges $vf$ ($f \in N_F(u)$ and $f \in N_F(v) \setminus N_F(u)$ via $D(v)$), and all $F$-edges $f_1 f_2$ across all subsets $S_1, S_2 \in \{\emptyset, \{v\}, \{u, v\}\}$ (in particular $(S_1, S_2) = (\{v\}, \{u, v\})$ reduces to comparability in $H[F \cup \{u\}]$ since $N_{G^*}[f_i] = N_{F \cup \{u\}}[f_i] \cup \{v\}$). Zero gaps.
   - **(c) Runtime:** Co-bipartite check $O(n^2)$, $H[F]$ TP check $O(n^2)$, (C2) via $n$ calls to $O(n^2)$ TP recognition = $O(n^3)$, $D(u)$ precomputation $O(n^3)$, (C3) via $O(n)$ per edge $uv \in E(H[M])$ = $O(n^3)$, Tarjan `2-SAT` on $\le n$ vars and $O(n^2)$ clauses = $O(n^2)$ (Tarjan reverse-topological SCC ordering `comp[+i] < comp[-i]` is exact). Total: $O(n^3)$.

5. **Theorem 5 (3-Set Polynomial Clique-Cover Theorem — Adversarial Attack):**
   - **Step 0–3:** Trivial cases ($K = \emptyset$, $T$ clique), $M_H \in \mathcal{F}_0$ covering $K$, $T_0 = M_H \cap T$, inclusion-maximal $\mathcal{A}_{\max} \neq \emptyset$ (including $\mathcal{A}_{\max} = \{\emptyset\}$), representative non-edge $e_A = \{u_A, v_A\} \subseteq T_0 \subseteq M_H$ ($u_A < v_A$, note $|D_{e_A}| \ge 2$ since $u_A, v_A \notin B_{e_A}$). Lemma 2 on $H[D_{e_A}]$ with clique separator $K \cap D_{e_A}$ confines $M_A \cap (T \setminus A)$ to at most one component $C_A$ of $T \setminus A$.
   - **Step 4:**
     - **Case 4(a):** $C_A = \emptyset$ or $M_H \cap M_A \cap C_A = \emptyset \implies (M_H \cap Y_A) \cap T \subseteq A$ (clique), $M^* = M_H \cap Y_A \in$ Family 2.
     - **Case 4(b):** $C_A \neq \emptyset$ and $A'_A = A$ (automatically absorbs $A = \emptyset$!): any non-edge $\{x, y\} \subseteq M_H \cap C_A \subseteq T_0$ has $A \cup \{r\} \subseteq A(x, y)$ ($r \in C_A$ universal in $C_A$), contradicting maximality of $A \in \mathcal{A}_{\max}$. Hence $M_H \cap C_A$ is a clique and $(M_H \cap Y_A) \cap T \subseteq A \cup (M_H \cap C_A)$ is a clique (Family 2).
     - **Case 4(c):** $C_A \neq \emptyset$, $M_H \cap M_A \cap C_A \neq \emptyset$, $A'_A \subsetneq A$, $M_H \cap C_A$ clique. Picking $z_2 \in M_H \cap M_A \cap C_A \subseteq Z_1$, canonical smaller endpoint $u_A$ (symmetric with $v_A$) satisfies $u_A z_2 \notin E(H)$ (Lemma 3(2e)) and $A(u_A, z_2) = A'_A$ (verified via Lemma 3(2b, 2d)). Choosing $Y_2 \in \mathcal{Y}_{\{u_A, z_2\}}$ covering $K$, Lemma 2 + Lemma 3(2e) confine $Y_2 \cap (T \setminus A'_A)$ to at most one of $A \setminus A'_A$ and $C_A$, so $(M_H \cap Y_A \cap Y_2) \cap T$ lies in $A$ or $A'_A \cup (M_H \cap C_A)$, both cliques (Family 3).
   - **Step 5 (Extremal minimal side-branch argument):**
     - Negating 4(a)–(c) for every $A \in \mathcal{A}_{\max}$ yields $C_A \neq \emptyset$, $M_H \cap M_A \cap C_A \neq \emptyset$, $A'_A \subsetneq A$ (hence $A \neq \emptyset$), and $M_H \cap C_A$ non-clique.
     - Choosing $A^* \in \mathcal{A}_{\max}$ minimizing $|C_{A^*}|$, picking a non-edge $\{x, y\} \subseteq M_H \cap C^* \subseteq T_0$ and maximal $A_2 \in \mathcal{A}_{\max}$ containing $A(x, y) \supseteq A'_* \cup \{r\}$ ($r \in C^*$ universal in $C^*$): downward closure Lemma 3(2b) forces **both** $u_2, v_2 \in C^*$, and Lemma 3(2d) forces $A'_* \subsetneq A_2 \subseteq A'_* \cup C^*$ (so $r \in A_2 \setminus A'_* \subseteq C^*$, hence $A_2 \neq A^*$ and $e_2 \neq e_1$).
     - Both $A'_*, A'_2$ are upward-closed in $A_2$ (works even if $A'_* = \emptyset$), hence comparable (Lemma 3(3)).
     - **Subcase 5(i) ($A'_* \subsetneq A'_2$):** Any $w \in A'_2 \setminus A'_*$ lies in $C^*$; every $z \in C_2$ is adjacent to $w \in A_2$ and outside $A_2$, hence a strict descendant of $w \in C^*$, so $C_2 \subseteq C^* \setminus \{w\}$, giving $|C_2| < |C^*|$ — contradiction!
     - **Subcase 5(ii) ($A'_2 \subseteq A'_*$):** Disjointness $C^* \cap C_2 = \emptyset$ holds because any $z \in C^* \cap C_2$ would differ from $r \in A_2 \cap C^*$ and be adjacent to $r$ (universal in $C^*$), forcing $r \in A'_2 \subseteq A'_*$, impossible. Then $(Y_1 \cap Y_2) \cap T \subseteq A'_* \sqcup (A^* \setminus A'_*) \sqcup (A_2 \setminus A'_*)$. Canonical smaller endpoints $u^*, u_2$ satisfy $u^* \neq u_2$, $u^* u_2 \notin E(H)$, and $A(u^*, u_2) = A'_*$. Any $Y_3 \in \mathcal{Y}_{\{u^*, u_2\}}$ covering $K$ separates $A^* \setminus A'_*$ from $A_2 \setminus A'_* \subseteq C^*$ (Lemma 2 + Lemma 3(2e)), so $(Y_1 \cap Y_2 \cap Y_3) \cap T \subseteq A^*$ or $A_2$ (both cliques), lying in Family 4.
   - **Candidate counts & total $O(n^{10})$ runtime (§4):**
     - Preprocessing: $O(n^2) + (1 + \binom{n}{2}) O(nm) \le O(n^5)$.
     - Candidate families: Family 0 ($2$), Family 1 ($O(n^2)$), Family 2 ($O(n^4)$), Family 3 ($O(n \cdot n^2 \cdot n \cdot n \cdot n) = O(n^6)$), Family 4 (collecting deduplicated unordered pairs $\{e_1, e_2\}$ takes $\le O(n \cdot n^4) = O(n^5)$ time and yields $\le \binom{\binom{n}{2}}{2} = O(n^4)$ pairs, times $(n + 1)^3$ triples $(Y_1, Y_2, Y_3)$ = $O(n^7)$ candidates).
     - Each candidate tested in $O(n^3)$ time $\implies$ total deterministic worst-case time $O(n^5 + n^7 \cdot n^3) = O(n^{10})$. Zero gaps!

---

## 3. Independent `verify.py` Execution, AST Audit, & Hygiene Checks

1. **Execution:** `.venv/bin/python -B -W error -u targets/alekseev-dmtcs311-o-free2k2p4/verify.py` exited with code `0`, produced `0` `__pycache__` directories, and matched the verbatim stdout in `TARGET.md` and `PROOF.md` character-for-character.
2. **Independent AST Audit of `verify.py`:**
   - `LINES`: `1377`
   - `AST_NODES`: `12189`
   - `IMPORTS`: `['ast', 'sys']` (exact match to `TARGET.md` / `PROOF.md`)
   - `BINOPS`: `['Add', 'Mult', 'Sub']`
   - `AUGOPS`: `[]`
   - `UNOPS`: `['Not', 'USub']`
   - `OPEN_LINES`: `[10]`
   - `FC_CONSTS`: `[]`
   - `FC_REFS`: `[(38, 'float'), (38, 'complex')]` (solely inside `ast_self_audit()`)
   - Exact match to every single metadata claim in `TARGET.md` and `PROOF.md`.
3. **Delimiters & Leaks:**
   - `TARGET.md`: `bt3=2` (even), `raw_dd=2` (even), `stripped_dd=2` (even), `stripped_single_d=114` (even); `0` internal leaks outside frontmatter `owner: scout-4`.
   - `PROOF.md`: `bt3=4` (even), `raw_dd=22` (even), `stripped_dd=22` (even), `stripped_single_d=2122` (even); `0` internal leaks.
   - `verify.py`: `0` internal leaks.

---

## 4. Independent Zero-Shared-Code Clean-Room Stress Test (Including Forced `Step5_3set`!)

A standalone zero-shared-code script (`/tmp/clean_alekseev_audit3.py`, deleted after execution) was written from scratch implementing:
1. True **$O(|V_T|^2)$ degree-sorted ancestor-chain TP recognition** (`is_tp_deg_o_n2`), cross-checked against direct 4-tuple $(C_4, P_4)$-free and complement $(2K_2, P_4)$-free checks on `400` random graphs ($n = 4 \dots 12$);
2. Independent `MCS-M` triangulation, Kosaraju `2-SAT`, Wolk $O(n^3)$ `CheckCliqueCover`, and blind Stages 0–4 recognition vs. exact brute-force clique enumeration on:
   - `9` explicit edge cases (`n=0`, `n=1`, `K_4`, disconnected `C_4 + K_2`, `C_6`, `K_{3,3}`, `K_{3,3}-e` [confirmed `NO`], `2C_4`, `C_5 + C_5`);
   - Exhaustive all `1,099` labeled graphs on $n = 1 \dots 5$ (`FP=0, FN=0`, noting every $n \le 5$ graph is `YES` since deleting any edge leaves $\le 3$ vertices);
   - `500` random graphs on $n = 6 \dots 10$ across wide densities (`453` `YES`, `47` `NO`, `FP=0, FN=0`);
3. **Forced `Step5_3set` adversarial trap (`n = 17`):** Since `verify.py`'s Check 8 hit `Step5_3set` `0` times, we explicitly engineered a symmetric 2-subtree trap ($A^* = \{a_0, a_1\}$, $A_2 = \{a_0, r\}$, $K = K_L \sqcup K_R$ forcing $r \in M_{A^*} \cap C^*$ and $a_1 \in M_{A_2} \cap C_2$ so $(Y_1 \cap Y_2) \cap T$ contains the non-edge $\{a_1, r\}$!). Across `400` randomized triangulation oracle trials, **`Step5_3set` was explicitly triggered (`2` hits) alongside `Step5_2set` (`95` hits)**, and every invariant of Subcase 5(ii) ($A'_2 \subseteq A'_*$, $C^* \cap C_2 = \emptyset$, $u^* u_2 \notin E(H)$, $(Y_1 \cap Y_2 \cap Y_3) \cap T$ a clique covering $K$, and `2-SAT` success) passed `100%`.

Exact verbatim clean-room stdout:
```text
CLEAN1_TP_ON2_VS_4TUPLE=PASS graphs=400 tp_yes=102
CLEAN2_EDGE_CASES=PASS count=9 K33_minus_e=NO
CLEAN3_EXHAUSTIVE_N1_5=PASS graphs=1099 yes=1099 FP=0 FN=0
CLEAN4_RANDOM_N6_10=PASS graphs=500 yes=453 no=47 FP=0 FN=0
CLEAN5_STEP5_3SET_TRAP=PASS blind_tag=Fam2 oracle_400=[('Step1_MH', 84), ('Step4a', 219), ('Step5_2set', 95), ('Step5_3set', 2)]
```

---

## 5. Non-Blocking Minor Precision Notes

1. **TP recognition implementation note (Lemma 1 & Lemma 4(c)):** `PROOF.md` invokes an $O(n^2)$ TP test described as *"universal-vertex peeling"*. While TP recognition is indeed $O(n^2)$ (and even $O(n + m)$ via decreasing-degree ancestor-chain verification, Wolk / Yan–Chen–Chang 1996, verified in `CLEAN1_TP_ON2_VS_4TUPLE`), a naive BFS-per-peel loop (as used for simplicity in `verify.py`'s `is_tp_universal`) would run in $O(n^3)$ on dense star-chains. This does not affect Theorem 1's $O(n^{10})$ bound.
2. **Unused import in `verify.py` (line 2):** `import sys` is imported and included in `allowed_imports = {"ast", "sys"}`, though `sys` is not called in `verify.py`.

---

## 6. Final Verdict

**`PASS`** — Complete, self-contained, gap-free proof that $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$-colorable graph recognition is in $\mathsf{P}$ via a deterministic $O(n^{10})$ algorithm (Theorem 1), matching Alekseev–Farrugia–Lozin (*DMTCS* **6**(2), 2004, §4 p. 220) verbatim, verified by `verify.py` (exit `0`, AST exact match) and by our independent zero-shared-code clean-room stress test (including forced `Step5_3set` verification, `FP=0, FN=0`).

---

## 7. Blind Pass-2 Delta Sign-Off (`updated: "2026-12-27T02:15:25Z"`)

Re-verified all patched regions of `PROOF.md`, `TARGET.md`, and `verify.py` strictly blindly (without reading `AUDIT.md` or other `notes/` files):

1. **Lemma 1 & Lemma 4(c) $O(|V_T|^2)$ TP recognition (`PROOF.md` & `verify.py`):**
   - Verified the self-contained ($\Rightarrow$) and ($\Leftarrow$) proof of degree-descending rooted-forest TP recognition in `PROOF.md` Lemma 1 (true-twin unbranched vertical chains, ancestor-precedes-descendant ordering, exact parent/depth recovery, and $O(k + |E_T|) \le O(k^2)$ time via two neighbor scans + $\le |N^<(v_i)|$ parent-pointer steps).
   - Verified `verify.py`'s `is_tp_deg_forest(adj, verts)` (lines `145–204`) matches Lemma 1 verbatim and replaces `is_tp_universal` at all call sites (`REMAINING_is_tp_universal=0`, `COUNT_is_tp_deg_forest=11`).
2. **Asymptotic & implementation wording (`PROOF.md` & `TARGET.md`):**
   - Preprocessing bound $O(n(n+m)) \le O(n^3)$ per triangulation / $O(n^3(n+m)) \le O(n^5)$ total (covering $m < n$), Lemma 4(c) length-$|F|$ characteristic-array wording, and explicit `mcs_m` BFS-per-label implementation note citing Berry et al. (2004) for the asymptotic bound are all accurate and mutually consistent.
3. **`verify.py` strictness, Case 4(a) alignment, & Check 8 trap coverage:**
   - Removed unused `import sys` (`allowed_imports = {"ast"}`), tightened `allowed_unaryops = (ast.USub, ast.Not)`, aligned Step 4(a) to `MH.intersection(MDA).intersection(CA)` (line `903`), and added `make_sym_2branch_trap(4)` (`40` reps in Check 8, `traps=160` total) with explicit assertions confirming `Step5_3set >= 1` (`11` hits) and `Step4c_3set >= 1` (`4` hits).
4. **Execution, AST, stdout, delimiters, leaks, & `__pycache__`:**
   - `.venv/bin/python -B -W error -u targets/alekseev-dmtcs311-o-free2k2p4/verify.py`: exit `0`, `0` `__pycache__`, exact verbatim stdout match in `TARGET.md` and `PROOF.md`.
   - Independent AST audit: `LINES=1428`, `AST_NODES=12713`, `IMPORTS=['ast']`, `BINOPS=['Add', 'Mult', 'Sub']`, `AUGOPS=[]`, `UNOPS=['Not', 'USub']`, `OPEN_LINES=[9]`, `FC_CONSTS=[]`, `FC_REFS=[(37, 'float'), (37, 'complex')]` — exact match to `TARGET.md` and `PROOF.md`.
   - Delimiters & leaks: `TARGET.md` (`bt3=2`, `raw_dd=2`, `stripped_dd=2`, `stripped_single_d=118`), `PROOF.md` (`bt3=4`, `raw_dd=22`, `stripped_dd=22`, `stripped_single_d=2274`), `0` leaks in `TARGET.md`, `PROOF.md`, and `verify.py`.

**Pass-2 Verdict:** **`PASS`** (zero remaining issues).
