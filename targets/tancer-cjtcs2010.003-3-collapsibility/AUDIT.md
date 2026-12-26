# Blind Adversarial Audit — `tancer-cjtcs2010.003-3-collapsibility`

- **Target:** `targets/tancer-cjtcs2010.003-3-collapsibility/`
- **Auditor:** `audit-1` (strictly blind Pass-1 Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and canonical *CJTCS* VoR `cj10-03-1.pdf` + `contents.html`)
- **Verdict:** **`PASS`** (Theorem 1 — NP-completeness of Wegner's `3-COLLAPSIBILITY` — is mathematically sound, complete, and independently verified end-to-end; 3 minor non-blocking exposition nits listed in Section 5)

---

## 1. Primary Source & Definition Verification

Canonical Version of Record fetched directly from `https://cjtcs.cs.uchicago.edu/articles/2010/3/cj10-03-1.pdf` and `contents.html`:
- **Exact provenance match to [TARGET.md](file:///Users/kolin/Documents/open-math/targets/tancer-cjtcs2010.003-3-collapsibility/TARGET.md):** Martin Tancer, *"$d$-collapsibility is NP-complete for $d \ge 4$"*, *Chicago Journal of Theoretical Computer Science* **2010**, Art. 3, pp. 1–28 (published June 21, 2010; `721,885` bytes, `28` pages, SHA-256 `1264d4135f2611f6aae2dae3ec87a0fdd49dcba792d8875b119336a29cd7a65a`, `CC-BY 3.0`, `0` errata).
- **Theorems 1.1–1.2 (pp. 2–3):** Verified verbatim (`2-COLLAPSIBILITY` in P, `d-COLLAPSIBILITY` NP-complete for $d \ge 4$; bad $d$-collapsible face exists for $d \ge 3$ and not for $d \le 2$).
- **Definitions (pp. 1–3, 5):** Wegner's elementary $d$-collapse (`dim(sigma) <= d - 1`, unique inclusion-maximal superface `tau(sigma)` allowing `tau(sigma) = sigma`, deleting `[sigma, tau(sigma)]`), input encoding by set of faces, and distinction from Whitehead collapsibility match [PROOF.md](file:///Users/kolin/Documents/open-math/targets/tancer-cjtcs2010.003-3-collapsibility/PROOF.md) §1 faithfully.
- **Empty-face convention check:** Tancer (Fig. 1 p. 3, Lemma 4.1(ii) p. 16) permits collapsing $\sigma = \emptyset$ ($\dim(\emptyset) = -1 \le 2$), whereas `PROOF.md` §1 restricts $\sigma$ to non-empty faces ($1 \le |\sigma| \le 3$) and treats $K \searrow \emptyset$ as removing all non-empty faces. Because $\emptyset$ is collapsible in a complex $K'$ if and only if $K' = 2^S$ is a single full simplex—which already $1$-collapses to $\{\emptyset\}$ using non-empty vertices—both conventions define the exact same class of $3$-collapsible complexes and the exact same language `3-COLLAPSIBILITY` (see Nit 1).

---

## 2. Line-by-Line Verification of [PROOF.md](file:///Users/kolin/Documents/open-math/targets/tancer-cjtcs2010.003-3-collapsibility/PROOF.md)

### 2.1 Proposition 1 & Auxiliary Lemmas (§1–§2)
- **Proposition 1 ($\mathrm{NP}$ membership):** Verified airtight (sequence length $r \le |K|$, polynomial-time deterministic verification in $|K|$; holds identically under Tancer's $\sigma = \emptyset$ convention).
- **Lemma 1 (Triangles-first $3$-collapsing):** Verified airtight. The induction for $K_{\sigma'} \searrow K_\sigma$ ($\sigma' = \sigma \cup \{v_1\}$, $\eta_i = \sigma \cup \{v_i\}$ of size $\le 3$ with unique maximal superface $\tau \setminus \{v_1, \dots, v_{i-1}\}$), termination of the replacement procedure (strictly increasing length $\le |K|$), and commutation of maximal $\dim \le 1$ removals past $2$-face collapses are exact.
- **Lemma 2 (Collapsing a subcomplex):** Verified airtight; matches Tancer Lemma 5.3.
- **Lemma 3 (Strengthened spanning-tree collapsing):** Confirmed that Tancer's Lemma 5.4 (VoR p. 23: *"for every $(d-1)$-face $\eta \in K \setminus L$ there are at most two $d$-faces in $K \setminus L$ containing $\eta$"*) literally fails on the $7$-fold glued boundary triangles of $C(\rho)$ at $d = 3$. Restricting edges of the dual graph to degree-$2$ interior $2$-faces in $G^{\le 2}_3(K \setminus L)$ repairs the statement cleanly: each BFS step $i \ge 1$ collapses $\sigma_i = \tau_i \cap \tau_{p(i)}$, which cannot equal any earlier $\sigma_j$ ($j < i$) because $\sigma_j$'s only containing $3$-faces have indices $\le j < i$, so $\sigma_i$ remains present with unique maximal superface $\tau_i$; once all $3$-faces of $K \setminus L$ are deleted, downward closure of $L$ leaves only $\dim \le 2$ faces in $K_r \setminus L$, which collapse to $L$.
- **Lemma 4 (Gluing distant faces):** Verified airtight across all three claims. Because $\operatorname{dist}_C \ge 3$ between distinct faces of $\{\rho, \zeta_1, \dots, \zeta_t\}$, every face $\alpha \in C$ is a clique intersecting at most one glued face, every $\alpha \in C \setminus C'$ contains a private vertex $w \notin V(L)$ adjacent to vertices of at most one glued face (triangle inequality $1 + 1 = 2 < 3$), so $\pi$ is bijective on $C \setminus C'$, $L \cap C_{\mathrm{glued}} = 2^\sigma \cup \bigcup_r 2^{\gamma_r}$, no non-edge of $L$ becomes an edge of $C_{\mathrm{glued}}$, activation $L \cup C_{\mathrm{glued}} \searrow L \setminus \{\sigma\}$ preserves $L \setminus \{\sigma\}$ whenever $\sigma$ is maximal in $L$ and $\sigma, \gamma_1, \dots, \gamma_t$ are pairwise distinct, and every $\eta \in C_{\mathrm{glued}} \setminus \{\sigma\}$ of $\dim \le 2$ lies in $\ge 2$ maximal $3$-faces of $C_{\mathrm{glued}}$ with private vertices outside $V(L)$.

### 2.2 Repaired Connecting Gadget $C(\rho; \zeta_1, \dots, \zeta_t)$ (§3 & Proposition 2)
- **Tancer §3.3 defect confirmed:** Verified both analytically and in clean-room code that Tancer's literal $H / \approx^+$ (VoR pp. 11–12) subdivides $\{-e_i, e_j\}$ while leaving $\{e_i, e_j\} \subset \vartheta$ un-subdivided, creating $3$ spurious $3$-collapsible triangles $\{\bar{e}_i, \bar{e}_j, \bar{b}\}$ (from octants $(1,1,-1), (1,-1,1), (-1,1,1)$) alongside $\rho$.
- **Repaired $C(\rho)$:** Omitting boundary $1$-face subdivisions gives $|\mathcal{S}| = 7 + 9 + 3 + 7 = 26$, exact $3$-simplex count $1 + 3(12) + 3(16) + 18 = 103$, $24$ vertices, and $445$ non-empty faces. Because higher-dimensional faces are subdivided before lower-dimensional faces, no interior stellar vertex $v_\beta$ ($\beta \in \mathcal{S}$, $0 \in \beta$) is adjacent to both $e_i$ and $-e_i$, so $q$ is injective on all interior $2$-faces: every interior $2$-face has degree exactly $2$, the $3$ glued boundary $2$-faces $\{\bar{e}_i, \bar{e}_j, \bar{b}\}$ have degree exactly $7$, and $\rho$ is the unique $3$-collapsible face across all faces of $\dim \le 2$.
- **Concentric triangulation $D(\zeta_1, \dots, \zeta_t)$ ($t \ge 1$):** Confirmed $\xi = \{\bar{0}, v_{\{0,-e_1\}}, v_{\{0,-e_1,-e_2\}}, v_{\{0,-e_1,-e_2,-e_3\}}\} \in C(\rho)$ with $V(\xi) \cap \rho = \emptyset$; checked all three ordering cases ($c > b$, $a < c < b$, $c < a$) on shared quadrilateral walls $\{w_{a,s-1}, w_{b,s-1}, w_{a,s}, w_{b,s}\}$ confirming matching diagonal $\{w_{a,s-1}, w_{b,s}\}$; verified exact counts $103 + 36t$ facets and $24 + 12t$ vertices, pairwise distances $\ge 3$ ($\ge 4$ to $\rho$), and connectivity of $G^{\le 2}_3(C \setminus (C' \setminus \{\rho\}))$.

### 2.3 Six-Vertex Variable Switch $V_j$ (§4 & Lemma 5)
- **Structure:** $V_j = 2^{\{p^+_j, q^+_j, p^-_j, q^-_j, s_j\}} \cup 2^{\{p^+_j, q^+_j, p^-_j, q^-_j, t_j\}}$ has $6$ vertices, $14$ edges ($\{s_j, t_j\} \notin V_j$), $16$ triangles partitioned into $2$ initial ($\iota^\pm_j$), $6$ free ($F_j$), and $8$ attaching ($A_j$), $9$ tetrahedra, $2$ $4$-simplices, $48$ faces including $\emptyset$, with exact involution $\pi_j$.
- **Lemma 5 (Activation & Tidy-Up):** Traced every collapse by hand: collapsing $\lambda^+_j$, $\{p^+_j, q^+_j, p^-_j\}$, $\{p^+_j, q^+_j, q^-_j\}$ leaves exact maximal faces $Z^+_j \cup \{\iota^+_j\}$; after deleting $\iota^+_j$ via $O^+_j$, collapsing the $4$ attaching triangles $\{p^-_j, p^+_j, s_j\}$, $\{p^-_j, q^+_j, s_j\}$, $\{p^-_j, p^+_j, t_j\}$, $\{p^-_j, q^+_j, t_j\}$ deletes all $4$ tetrahedra of $Z^+_j$ while keeping $\iota^-_j$ intact and maximal in $U^+_j$ ($\dim U^+_j \le 2$), after which $U^+_j \setminus \{\iota^-_j\} \searrow \emptyset$. Symmetric via $\pi_j$ for FALSE.

### 2.4 Reduction $\mathcal{F}(\Phi)$, Completeness, and Soundness (§5, Lemmas 6–7)
- **Gluing disjointness & edge cases:** Verified that all $2m + 2n - 1$ connection roots $\sigma$ are pairwise distinct and disjoint from all target faces $\gamma_r$, every target face $\gamma_r$ attaches to at most one connection (guaranteed by distinct variables in each clause), $G^i$ has $0$ attaching triangles at $d = 3$, $\{s_j, t_j\} \notin \mathcal{F}(\Phi)$ globally (Lemma 4(1)), and exact facet count is $496m + 640n - 428 = O(m + n)$ for all $m \ge 1, n \ge 2$ (including unused variables / pure literals with $t = 0$; see Nit 2). Normalization handles tautological clauses, repeated literals, short clauses, and $n \le 1$ (see Nit 3 for empty clauses).
- **Completeness (§5.2):** Verified Lemma 2's hypothesis at every phase: in Phase 1, every face in $V_j \setminus R^+_j$ contains $\{p^+_j, q^+_j, x\}$ ($x \in \{p^-_j, q^-_j, s_j\}$), avoiding $O^+_j, O^-_j, T$; in Phase 2, collapsing one satisfied $\lambda^i_{j_r}$ leaves the other two liberation triangles intact for Phase 4's unused $O^\pm$ connections; in Phase 3, all $7$ attaching triangles of each $M_i$ survive inside $\{p^i_1, p^i_2, q^i, r^i\} \cup \{p^i_1, p^i_3, q^i, r^i\}$ until $T$ is collapsed; in Phase 4, every face of $(R^+_j \setminus \{\iota^+_j\}) \setminus U^+_j$ contains $p^+_j$ or $q^+_j$, avoiding $O^-_j$; Phases 5–6 eliminate all remaining $3$-simplices and collapse to $\emptyset$.
- **Soundness (§5.3, Lemmas 6–7):** Verified airtight against arbitrary interleaved collapse orders! By Lemma 1, every step $1 \le k \le \ell$ collapses a triangle (since $T \subseteq \mathcal{F}_\ell$ still has $3$-faces). In **Lemma 6**, before the first step $k_0 < \ell$ with $\sigma_{k_0} \in V_j$, downward closure forces $V_j, O^+_j, O^-_j, T \subseteq \mathcal{F}_{k_0}$, leaving only $\sigma_{k_0} \in \{\lambda^+_j, \lambda^-_j\}$; WLOG $\sigma_{k_0} = \lambda^+_j$ deletes $\Delta^{\mathrm{start}}_j$ while preserving $Z^+_j$ and $O^-_j$. At the first step $m^* - 1 \to m^*$ ($k_0 + 2 \le m^* \le \ell$) breaking $Z^+_j \subseteq \mathcal{F}_{m^*}$ or $O^-_j \subseteq \mathcal{F}_{m^*}$, $\sigma_{m^*-1}$ must be one of the $12$ triangles of $Z^+_j$: the $8$ boundary triangles $A_j$ are locked in $T$; $\lambda^-_j$ lies in two $s_j$-tetrahedra of $Z^+_j$ whose union is $\Delta^{\mathrm{start}}_j \notin \mathcal{F}_{m^*-1}$; $\{p^-_j, q^-_j, p^+_j\}$ and $\{p^-_j, q^-_j, q^+_j\}$ each lie in two tetrahedra whose union contains the non-edge $\{s_j, t_j\} \notin \mathcal{F}(\Phi)$; and $\iota^-_j$ lies in $\{p^-_j, q^-_j, p^+_j, t_j\} \in Z^+_j$ and in a $3$-face of $O^-_j$ containing a private vertex $w$ not co-occurring with $p^+_j$ in any face of $\mathcal{F}(\Phi)$. **Lemma 7** propagates activation backwards from $T$ through $M_n, M_{n-1}, \dots, M_2$ (for each $\eta_1, \eta_2$, three of its four triangles are $\iota^i_{\mathrm{merge}} \in \mathcal{F}_k$ or locked in $T$, forcing $\lambda^i_{\mathrm{merge}, 1}, \lambda^i_{\mathrm{merge}, 2}$) and into every $G^i$ (including base case $n = 2$), yielding a satisfying assignment $\nu$.

---

## 3. Verification of [verify.py](file:///Users/kolin/Documents/open-math/targets/tancer-cjtcs2010.003-3-collapsibility/verify.py)

Ran `.venv/bin/python -B -W error -u targets/tancer-cjtcs2010.003-3-collapsibility/verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS nodes=9727 imports=['ast', 'sys'] bad=[]
CONNECTING_GADGET_D3_OK lit_spurious=3 fixed_tets=103 fixed_verts=24 fixed_faces=445 checked=[(0, 103, 999), (1, 139, 4), (2, 175, 3), (3, 211, 3), (5, 283, 3)]
VARIABLE_SWITCH_V6_OK states=13 inv_states=12 can_p=True can_m=True can_both=False tidy_both=True
CLAUSE_MERGE_D3_OK clause_patterns=8/8 merge_patterns=4/4
END_TO_END_OK sat1_facets=2340 sat1_steps=8051 sat2_facets=2980 sat2_steps=10260 unsat_facets=6180 init_free=6/6 deadlocked=8/8
ALL_CHECKS_PASSED
```

Exact match to `TARGET.md`; independent AST inspection confirms `9727` AST nodes, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, zero `AugAssign`, zero floats/complex, `open_calls == 1`.

---

## 4. Independent Zero-Shared-Code Clean-Room Verification

Re-implemented the entire construction directly from [PROOF.md](file:///Users/kolin/Documents/open-math/targets/tancer-cjtcs2010.003-3-collapsibility/PROOF.md) in `/tmp/audit_tancer3/cleanroom_audit.py` (deleted after run; runtime `0.87s` for the adversarial UNSAT battery):
1. Independent AST audit of `verify.py`.
2. Literal Tancer §3.3 defect (`4` free $2$-faces) and repaired $C(\rho; \zeta_1, \dots, \zeta_t)$ for $t \in \{0, 1, 2, 3, 4, 6\}$: verified exact degree histogram `{1: 1, 2: *, 7: 3}` at $t = 0$, unique $3$-collapsible face $\rho$ across all faces of $\dim \le 2$, pairwise distance $\ge 3$, AND executed every elementary $3$-collapse of $C(\rho; \zeta_1, \dots, \zeta_t) \searrow C' \setminus \{\rho\}$ explicitly.
3. Real glued variable switch $V_j \cup O^+_j \cup O^-_j \cup T \cup \partial \Delta^4$ (`604` facets): `40` adversarial randomized collapse runs choosing arbitrary vertices/edges/triangles confirmed exact initial free faces `{\lambda^+, \lambda^-}` and `0` dual activations (`p_runs=24, m_runs=16, both=0`).
4. Full end-to-end edge case with an **unused variable** $x_4$ (both $O^+_4$ and $O^-_4$ have $t = 0$, $n = 2$, exact $2836$ facets, full collapse to $\emptyset$ in `9757` steps).
5. **Adversarial interleaved collapse attack** on the full `6,180`-facet UNSAT complex (all $8$ clauses on $3$ variables): `10` randomized runs picking arbitrary $3$-collapsible vertices, edges, or triangles in arbitrary interleaved order across gadgets all reached complete deadlock (`0` free faces of any $\dim \le 2$) with $T$ completely intact.

Verbatim clean-room stdout (exit `0`):

```text
CLEANROOM_AST_OK nodes=9727 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] open_calls=1
CLEANROOM_C_GADGET_OK lit_free=4 verified=[(0, 103, 24, 999), (1, 139, 36, 4), (2, 175, 48, 3), (3, 211, 60, 3), (4, 247, 72, 3), (6, 319, 96, 3)]
CLEANROOM_REAL_GLUED_V_OK facets=604 trials=40 p_runs=24 m_runs=16 both=0
CLEANROOM_SAT_UNUSED_VAR_OK facets=2836 steps=9757
CLEANROOM_ADVERSARIAL_UNSAT_OK facets=6180 runs=10 all_deadlocked=True T_intact=True steps_range=[4231,6364] elapsed=0.87s
CLEANROOM_ALL_PASSED
```

---

## 5. Minor Non-Blocking Nits (Optional Polish)

1. **Empty-face convention (§1 vs. Tancer 2010 Fig. 1):** Adding one sentence in §1 noting that Tancer's definition permits collapsing $\sigma = \emptyset$ (which is collapsible only on a single full simplex $2^S$, already $1$-collapsible via non-empty vertices) makes the equivalence with Tancer's exact definition explicit.
2. **Exact facet count (§5.1, line 191):** The text writes *"at most $496m + 640n - 428$ (with equality when every literal appears at least once...; note for $t = 0$, $103 + 36 \cdot 0 = 103$ matches identically)"* — since $103 + 36 \cdot 0 = 103$, it is exact equality $496m + 640n - 428$ for all $m \ge 1, n \ge 2$ unconditionally.
3. **Empty-clause remark (§5.1, line 170):** Standard `3-SAT` has non-empty $3$-literal clauses; if generalized $\le 3$-CNF with an empty clause $\Box$ were ever considered during normalization, outputting a fixed non-$3$-collapsible complex (e.g., $\partial \Delta^4$) handles it explicitly.
