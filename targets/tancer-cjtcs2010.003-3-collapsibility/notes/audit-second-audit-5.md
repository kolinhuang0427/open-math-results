# Independent Second Pass-1 Blind Pro Audit: `targets/tancer-cjtcs2010.003-3-collapsibility/`

- **Auditor:** `audit-5` (strictly blind independent Pro audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *CJTCS* Version of Record PDF + `contents.html`; did NOT read `AUDIT.md`, any pre-existing file in `notes/`, or prior board posts about this target's internals)
- **Date:** 2026-12-26
- **Target:** Martin Tancer, *"$d$-collapsibility is NP-complete for $d \ge 4$"*, *Chicago Journal of Theoretical Computer Science*, **2010**, Article 3, pp. 1–28 (`doi:10.4086/cjtcs.2010.003`)
- **Claimed Result:** **Wegner's `3-COLLAPSIBILITY` is $\mathrm{NP}$-complete** (Theorem 1).
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Version of Record (VoR) Verification

Downloaded the canonical *CJTCS* VoR PDF (`https://cjtcs.cs.uchicago.edu/articles/2010/3/cj10-03-1.pdf`) and index page (`https://cjtcs.cs.uchicago.edu/articles/2010/3/contents.html`) directly:

- **VoR PDF size:** `721,885` bytes, `28` pages (matching pp. 1–28), SHA-256 `1264d4135f2611f6aae2dae3ec87a0fdd49dcba792d8875b119336a29cd7a65a`.
- **Metadata & errata:** Published June 21, 2010; DOI `10.4086/cjtcs.2010.003`; license `CC-BY 3.0`; `0` errata/corrigenda posted on `contents.html`.
- **Exact definition & theorem alignment (VoR pp. 1–5, 11–13, 18–26):**
  - **Wegner's $d$-collapsibility (§1.1, p. 2):** A face $\sigma \in K$ is $d$-collapsible if $\dim(\sigma) < d$ and $\sigma$ is contained in a unique inclusion-maximal face $\tau(\sigma)$ of $K$; an elementary $d$-collapse removes $[\sigma, \tau(\sigma)]$. $K$ is $d$-collapsible iff it reduces to the empty complex.
  - **Theorems 1.1–1.2 (pp. 2–3):** `d-COLLAPSIBILITY` is in $\mathrm{P}$ for $d \le 2$ (Theorem 1.1(i)) and $\mathrm{NP}$-complete for $d \ge 4$ (Theorem 1.1(ii)), with `3-COLLAPSIBILITY` explicitly open; Theorem 1.2 gives $\mathrm{NP}$-hardness of `d-REPRESENTABILITY` for $d \ge 4$.
  - **Whitehead distinction (§1.2, p. 5):** `PROOF.md` and `TARGET.md` explicitly distinguish Wegner's $d$-collapsibility from Whitehead simplicial collapsibility (Tancer 2016, *DCG* 55:21–38, `arXiv:1211.6254`), with zero conflation.
  - **Exact obstruction (§4.3, Lemma 4.2(i), p. 19):** Confirmed directly in the VoR that Tancer's single-simplex variable gadget $V_j$ fails at $d = 3$ due to $K_{3,3}$ edge packing ($6 + 6 = 12 > 9$), while the rest of Tancer's architecture operates at $d = 3$ once §3.3 and Lemma 5.4 are repaired.

---

## 2. Adversarial Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Section 1 & Proposition 1 ($\mathrm{NP}$ Membership)
- **Checked:** Finite abstract simplicial complex $K$ encoded by its set of faces (size $|K|$). A certificate $(\sigma_1, \dots, \sigma_r)$ has $r \le |K|$ since each elementary $3$-collapse deletes at least $\sigma_k$. Deterministic verification of $|\sigma_k| \le 3$, uniqueness of maximal superface $\tau_k$, deletion of $[\sigma_k, \tau_k]$, and emptiness of $K_{r+1}$ runs in polynomial time in $|K|$. **Sound.**
- **Minor non-blocking convention remark:** `PROOF.md` §1 requires non-empty $\sigma$ ($1 \le |\sigma| \le 3$), whereas Tancer's Figure 1 (p. 3) permits $\sigma = \emptyset$ ($\dim(\emptyset) = -1$) as a final step when a single maximal face remains. These are strictly equivalent for $d$-collapsibility: if $K$ has a single maximal face $\tau$ (so $\emptyset$ is $3$-collapsible), collapsing any vertex $\{v\} \subseteq \tau$ immediately removes $\tau$ and leaves $2^{\tau \setminus \{v\}}$, which recursively collapses to $\emptyset$ via vertices; conversely, in the soundness direction $\sigma = \emptyset$ is never $3$-collapsible while $T$ (with $103 + 36t \ge 103$ maximal $3$-faces) remains intact. Our clean-room adversarial tester explicitly enabled `allow_empty=True` and confirmed equivalence.

### 2.2 Section 2 (Auxiliary Lemmas 1–4)
- **Lemma 1 (Triangles-first $3$-collapsing):** Checked induction on $|\sigma' \setminus \sigma|$ for replacing $K' \to K'_\sigma$ by $K' \to K'_{\sigma'} \searrow K'_\sigma$, strict increase in collapse count bounded by $|K|$ ensuring termination, and commutation of maximal dim-$\le 1$ removals past $2$-face collapses (removing a maximal vertex or edge touches no face of dim $\ge 2$, hence alters neither the set of maximal superfaces of any $2$-face nor the interval $[\sigma, \tau]$). **Sound.**
- **Lemma 2 (Subcomplex collapsing):** Checked induction on collapse length and preservation of the upward-isolation hypothesis ($\forall \sigma \in K' \setminus L',\, \eta \supseteq \sigma \implies \eta \in K' \setminus L'$). **Sound.**
- **Lemma 3 (Strengthened Tancer Lemma 5.4 via $G^{\le 2}_3(K \setminus L)$):** Verified that Tancer's original all-triangles-degree-$\le 2$ hypothesis genuinely fails on the $7$-fold glued boundary triangles $\{\bar{e}_i, \bar{e}_j, \bar{b}\}$ of $C(\rho)$ at $d = 3$. Restricting edges of the dual graph to triangles of $K \setminus L$ contained in **at most two** (hence exactly two) $3$-faces of $K$ makes the BFS spanning-tree argument completely rigorous: each tree edge $\sigma_i = \tau_i \cap \tau_{p(i)}$ has $\tau_i$ as its unique remaining $3$-face (and maximal face, since $\dim K = 3$) once $\tau_{p(i)}$ is deleted; after all $3$-faces in $K \setminus L$ are deleted, remaining faces of $K \setminus L$ have dim $\le 2$ and delete in non-increasing dimension order. **Sound.**
- **Lemma 4 (Gluing distant faces — including shared vertices/edges among $\gamma_1, \dots, \gamma_t$ in $L$):** Critically audited for the exact situation used by $T$ (gluing all $8$ attaching triangles of each $V_j$ and $7$ of each $M_i$, which share vertices and edges in $L$). Because $\operatorname{dist}_C(u, v) \ge 3$ for distinct faces in $\{\rho, \zeta_1, \dots, \zeta_t\}$:
  - Every face $\alpha \in C$ is a clique (diameter $\le 1 < 3$), so $\alpha$ meets at most one $\xi \in \{\rho, \zeta_1, \dots, \zeta_t\}$ and $\pi$ is injective on $\alpha$.
  - Every $\alpha \in C \setminus C'$ has an interior vertex $w \in V(C) \setminus V(C')$, which can have neighbors in at most one $\xi$ (otherwise two vertices in distinct $\xi_1, \xi_2$ would have distance $\le 2$ via $w$); hence $\pi$ is bijective on $C \setminus C'$, every $3$-face of $C_{\mathrm{glued}}$ has a private vertex $w \notin V(L)$, $L \cap C_{\mathrm{glued}} = 2^\sigma \cup \bigcup_r 2^{\gamma_r}$, and no non-edge of $L$ (specifically $\{s_j, t_j\}$) can become an edge of $C_{\mathrm{glued}}$.
  - Activation (part 2) handles both $\alpha_i = \rho$ (using pairwise distinctness of $\sigma, \gamma_1, \dots, \gamma_t$ and maximality of $\sigma$ in $L$) and $\alpha_i \in C_i \setminus C'$ (using $w \notin V(L)$).
  - Unique collapsible face (part 3) correctly uses purity of $C$ and private interior vertices $w \notin V(L)$ to ensure every $\pi(\tau)$ is maximal in $L \cup C_{\mathrm{glued}}$ and no face of $C_{\mathrm{glued}}$ can be deleted before $\sigma$ is collapsed while maximal in $L$. **Sound.**

### 2.3 Section 3 & Proposition 2 (Repaired Connecting Gadget $C(\rho; \zeta_1, \dots, \zeta_t)$)
- **Literal Tancer §3.3 defect confirmed independently:** Subdividing all $35$ faces of $J \setminus 2^\vartheta$ of dim $\ge 1$ and applying Tancer's quotient produces $139$ tetrahedra and **3 spurious $3$-collapsible triangles** $\{\bar{e}_1, \bar{e}_2, \bar{b}\}$, $\{\bar{e}_1, \bar{e}_3, \bar{b}\}$, $\{\bar{e}_2, \bar{e}_3, \bar{b}\}$ in addition to $\rho$.
- **Repaired $C(\rho)$ verified algebraically and computationally:**
  - $\mathcal{S}$ has $7 + 9 + 3 + 7 = 26$ faces (no boundary edges of $\partial P$).
  - At each dimension stage (`4`, `3`, `2`), no current $3$-simplex contains two distinct faces of $\mathcal{S}$ of that dimension (clean-room asserted), so stellar subdivision is order-independent.
  - Exact tetrahedron count verified by hand: $\tau_{(1,1,1)}$ yields $1$; each of the $3$ octants with one $-1$ yields $12$ ($3 \times 12 = 36$); each of the $3$ octants with two $-1$'s yields $16$ ($3 \times 16 = 48$); $\tau_{(-1,-1,-1)}$ yields $18$; total $1 + 36 + 48 + 18 = 103$ maximal $3$-simplices on $24$ vertices ($1$ origin $\bar{0}$, $3$ axes $\bar{e}_i$, $1$ boundary barycenter $\bar{b}$, $19$ distinct interior stellar vertices).
  - Every boundary $2$-face $F_s$ ($s \ne u$) is subdivided identically into $3$ triangles $\{s_i e_i, s_j e_j, v_{F_s}\}$, so under $q$ each $\{\bar{e}_i, \bar{e}_j, \bar{b}\}$ has degree $7$ (not $1$), leaving $\rho = \{\bar{e}_1, \bar{e}_2, \bar{e}_3\}$ as the **unique** $3$-collapsible face across all dimensions $0, 1, 2$ and $\emptyset$.
- **Concentric staircase subdivision $D(\zeta_1, \dots, \zeta_t)$ for $t \ge 1$:**
  - Verified wall consistency: on every shared quadrilateral $\{w_{a,s-1}, w_{b,s-1}, w_{a,s}, w_{b,s}\}$ ($a < b$), both adjacent prisms use the exact same diagonal $\{w_{a,s-1}, w_{b,s}\}$, so $D$ triangulates $\xi$ with outer boundary $\partial \xi$ un-subdivided, $1 + 12(3t) = 36t + 1$ tetrahedra, giving $103 - 1 + (36t + 1) = 103 + 36t$ maximal $3$-simplices and $24 + 12t$ vertices.
  - Graph distances verified directly in clean-room on the $1$-skeleton: $\operatorname{dist}(\rho, \zeta_j) = 4 \ge 4$ and $\operatorname{dist}(\zeta_a, \zeta_b) = 3 \ge 3$ ($a \ne b$).
  - Explicit $3$-collapsing $C \searrow C' \setminus \{\rho\}$ executed step-by-step via elementary $3$-collapses (not merely dual-graph connectivity) in clean-room for $t \in \{0, 1, 2, 4\}$. **Sound.**

### 2.4 Section 4 & Lemma 5 (6-Vertex Variable Switch $V_j$)
- **Combinatorics verified:** $V_j = 2^{\{p^+, q^+, p^-, q^-, s\}} \cup 2^{\{p^+, q^+, p^-, q^-, t\}}$ has $6$ vertices, $2$ maximal $4$-simplices ($\Delta^{\mathrm{start}}_j, \Delta^{\mathrm{out}}_j$), $48$ total faces including $\emptyset$ ($32 + 32 - 16 = 48$), and $16$ triangles partitioned cleanly into $2$ initial ($\iota^\pm_j$), $6$ free ($F_j$), and $8$ attaching ($A_j$). $\mathbb{Z}_2$-symmetry $\pi_j$ swapping $(p^+, q^+) \leftrightarrow (p^-, q^-)$ fixes $s_j, t_j$, swaps $\iota^+_j \leftrightarrow \iota^-_j$, $\lambda^+_j \leftrightarrow \lambda^-_j$, $Z^+_j \leftrightarrow Z^-_j$, and preserves $A_j, F_j$.
- **Lemma 5 (Activation & Tidy-Up):** Checked every collapse step:
  - Phase 1 (TRUE branch): $\lambda^+_j \to \{p^+_j, q^+_j, p^-_j\} \to \{p^+_j, q^+_j, q^-_j\}$ reaches $R^+_j = Z^+_j \cup 2^{\iota^+_j}$ with $\iota^+_j$ maximal.
  - Phase 4 (Tidy-up after deleting $\iota^+_j$ and unlocking $A_j$): the $4$ attaching triangles $\{p^-_j, p^+_j, s_j\}$, $\{p^-_j, q^+_j, s_j\}$, $\{p^-_j, p^+_j, t_j\}$, $\{p^-_j, q^+_j, t_j\}$ each lie in a unique tetrahedron of $Z^+_j$ and none is contained in $\iota^-_j$; collapsing all $4$ deletes all $4$ tetrahedra while preserving $\iota^-_j$ as a maximal triangle in $U^+_j$, and deleting $\iota^-_j$ leaves only dim-$\le 2$ faces collapsing to $\emptyset$. **Sound.**

### 2.5 Section 5 (Full `3-SAT` Reduction, Completeness, Soundness, Size)
- **Section 5.1 (Construction & Size):**
  - Exact count verified algebraically: $2m + n + (n - 1)$ gadget facets ($V_j, G^i, M_i$) + $2m + 2n - 1$ connections with $\sum t = 3n + n + (n - 2) + 8m + 7(n - 1) = 8m + 12n - 9$, giving $(2m + 2n - 1) + 103(2m + 2n - 1) + 36(8m + 12n - 9) = 496m + 640n - 428$.
  - Minor non-blocking wording remark: §5.1 writes "at most $496m + 640n - 428$ (with equality when every literal appears at least once ...; note for $t = 0$, $103 + 36 \cdot 0 = 103$ matches identically)" — since $103 + 36t$ holds with exact equality at $t = 0$ as well, the count is in fact exact equality $496m + 640n - 428$ for every normalized $n \ge 2$ formula (even with unused literals or completely unused variables, verified in clean-room at $m = 4, n = 2 \implies 2836$).
  - Minor non-blocking wording remark: §5.1's parenthetical normalization of general $3$-CNF does not explicitly mention empty clauses (not part of standard `3-SAT`, trivially handled by outputting a non-$3$-collapsible complex such as $\partial \Delta^4$).
- **Section 5.2 (Completeness, Phases 1–6):**
  - Checked multi-satisfied clauses: collapsing $O^{\pm}_j$ in Phase 1 unlocks $\lambda^i_j$ while keeping $2^{\lambda^i_j}$ intact; Phase 2 collapses one satisfied $\lambda^i_{j_r}$ in $G^i$ (deleting $G^i$ and exposing $\iota^i$, leaving the other two liberation triangles intact — both for any other satisfied literal and, crucially, for any falsified literal whose $O^\mp$ still needs $2^{\lambda^i_j} \subseteq L$ in Phase 4).
  - Checked $n = 2$ base case ($I^1_1 = I^1_2$ feeds $\lambda^2_{\mathrm{merge}, 2}$, $I^2_1$ feeds $\lambda^2_{\mathrm{merge}, 1}$, $T$ attaches to $\iota^2_{\mathrm{merge}}$), unused literals / unused variables ($t = 0$), Phase 3 merge chain, Phase 4 tidy-up + unused $O^\mp_j$ collapse, Phase 5 $M_i$ tidy-up ($\{p^i_1, p^i_2, q^i\}$ and $\{p^i_1, p^i_3, q^i\}$ each unique to one remaining tetrahedron), and Phase 6 final dim-$\le 2$ cleanup. **Sound.**
- **Section 5.3 (Soundness, Lemmas 6–7, Theorem 1):**
  - **Lemma 6 (Mutual exclusion at $V_j$):** Audited every line. First step $k_0 < \ell$ collapsing a triangle of $V_j$ must be $\lambda^+_j$ or $\lambda^-_j$ (all $8$ in $A_j$ locked in $T$; all $4$ in $\binom{Q_j}{3}$ in both $\Delta^{\mathrm{start}}_j$ and $\Delta^{\mathrm{out}}_j$; $\iota^\pm_j$ in both $\Delta^{\mathrm{out}}_j$ and $O^\pm_j$). WLOG $\sigma_{k_0} = \lambda^+_j$, which deletes $\Delta^{\mathrm{start}}_j$ while leaving $Z^+_j, O^-_j, T$ intact. At the minimal index $m^* \le \ell$ breaching $Z^+_j$ or $O^-_j$, $\sigma = \sigma_{m^*-1}$ must be one of the $12$ triangles of $Z^+_j$:
    1. $8$ triangles in $A_j$: each in $\ge 2$ maximal $3$-faces of $T$ (Lemma 4(3)).
    2. $\lambda^-_j$: in $\{p^-_j, q^-_j, p^+_j, s_j\}$ and $\{p^-_j, q^-_j, q^+_j, s_j\}$, whose union is $\Delta^{\mathrm{start}}_j \notin \mathcal{F}_{m^*-1}$.
    3. $\{p^-_j, q^-_j, p^+_j\}$ and $\{p^-_j, q^-_j, q^+_j\}$: each in two tetrahedra of $Z^+_j$ whose union contains the non-edge $\{s_j, t_j\} \notin \mathcal{F}(\Phi)$.
    4. $\iota^-_j$: in $\{p^-_j, q^-_j, p^+_j, t_j\} \in Z^+_j$ and a $3$-face of $O^-_j$ containing private vertex $w \notin V(V_j)$, with no face containing $\{p^+_j, w\}$.
    All $12$ cases are airtight and elementary.
  - **Lemma 7 (Propagation through $M_n, M_i, G^i$):** Checked all three parts; note that in $M_i$ ($2 \le i \le n$), deleting $\eta_1 = \{p^i_1, p^i_2, p^i_3, q^i\}$ before $\iota^i_{\mathrm{merge}}$ can only occur via $\lambda^i_{\mathrm{merge}, 1}$ because the other two triangles of $\eta_1$ belong to $A(M_i)$ (locked in $T$), and symmetrically $\eta_2$ requires $\lambda^i_{\mathrm{merge}, 2}$. Downward induction with $I^1_1 = I^1_2$ reaches every $I^i_1$ ($1 \le i \le n$) and forces at least one satisfied literal per clause, consistent by Lemma 6. **Sound.**

---

## 3. Verification of `verify.py` and Hygiene Checks

### 3.1 Execution of `verify.py`
Ran `.venv/bin/python -B -W error -u targets/tancer-cjtcs2010.003-3-collapsibility/verify.py` (exit `0`, zero warnings):
```text
AST_SELF_AUDIT=PASS nodes=9727 imports=['ast', 'sys'] bad=[]
CONNECTING_GADGET_D3_OK lit_spurious=3 fixed_tets=103 fixed_verts=24 fixed_faces=445 checked=[(0, 103, 999), (1, 139, 4), (2, 175, 3), (3, 211, 3), (5, 283, 3)]
VARIABLE_SWITCH_V6_OK states=13 inv_states=12 can_p=True can_m=True can_both=False tidy_both=True
CLAUSE_MERGE_D3_OK clause_patterns=8/8 merge_patterns=4/4
END_TO_END_OK sat1_facets=2340 sat1_steps=8051 sat2_facets=2980 sat2_steps=10260 unsat_facets=6180 init_free=6/6 deadlocked=8/8
ALL_CHECKS_PASSED
```

### 3.2 Hygiene & Leak Audit
- Independent AST parse of `verify.py`: `imports=['ast', 'sys']`, binary/augmented ops `['Add', 'Mult', 'Sub']`, `0` float/complex literals.
- Balanced `$` / `$$` math delimiters in `TARGET.md` and `PROOF.md`.
- Zero internal worker/gate/notes leaks in `PROOF.md` and `verify.py` (`TARGET.md` contains only standard frontmatter `owner: scout-2`).
- Zero `__pycache__` or `.pyc` files in `targets/tancer-cjtcs2010.003-3-collapsibility/`.

---

## 4. Independent Zero-Shared-Code Clean-Room Adversarial Checks

Wrote two independent clean-room Python scripts directly from `PROOF.md` (zero code copied from `verify.py`) testing:
1. Exact AST & delimiter hygiene on `TARGET.md`, `PROOF.md`, `verify.py`.
2. Direct execution of the explicit elementary $3$-collapse sequence $C(\rho; \zeta_1, \dots, \zeta_t) \searrow C' \setminus \{\rho\}$ (including verification of unique $3$-collapsible face $\rho$ across all dims $0, 1, 2, \emptyset$ and order-independence of the 26-face subdivision) for $t \in \{0, 1, 2, 4\}$.
3. Full end-to-end $3$-collapse on an edge-case `3-SAT` instance with $m = 4, n = 2$ where variable $x_4$ is **completely unused** (so **both** $O^+_4$ and $O^-_4$ have $t = 0$, $2,836$ maximal faces, $9,757$ elementary $3$-collapses to $\emptyset$).
4. **25 independent randomized adversarial collapse trajectories** (mixing arbitrary-dimension $3$-collapsible faces — vertices, edges, triangles, and empty face — rather than triangles-first) on the $8$-clause UNSAT instance ($6,180$ maximal faces): **25/25 deadlocked with $T$ 100% intact and zero remaining collapsible faces**.
5. Independent reproduction of literal Tancer §3.3's 35-face subdivision defect ($139$ tetrahedra, exact $3$ spurious free triangles $\{\bar{e}_i, \bar{e}_j, \bar{b}\}$).
6. Direct $1$-skeleton BFS distance checks on $C(\rho; \zeta_1, \dots, \zeta_t)$ for $t \in \{0, 1, 2, 3, 5\}$ ($\operatorname{dist}(\rho, \zeta_j) = 4$, $\operatorname{dist}(\zeta_a, \zeta_b) = 3$).
7. **Exhaustive adversarial BFS** over all valid elementary $3$-collapses (any dim $0, 1, 2, \emptyset$) on $V_j$ — even allowing an adversary to unlock $\iota^+_j$ / $\iota^-_j$ dynamically as soon as freed — confirming `can_p=True, can_m=True, can_both=False` across all $15$ reachable states.
8. Non-edge $\{s_j, t_j\} \notin \mathcal{F}(\Phi)$ and zero-degeneracy check on full $\mathcal{F}(\Phi)$.

### Exact Verbatim Clean-Room Stdout

Part 1 (`/tmp/audit5_cleanroom_tancer.py`, 53.6s):
```text
CLEANROOM_AST_HYGIENE_OK imports=['ast', 'sys'] ops=['Add', 'Mult', 'Sub'] floats=0
CLEANROOM_EXPLICIT_C_COLLAPSE_OK t=[0,1,2,4]
CLEANROOM_UNUSED_VAR_SAT_OK m=4 n=2 facets=2836 steps=9757
CLEANROOM_ADVERSARIAL_UNSAT_OK trials=25 all_deadlocked=True T_100pct_intact=True max_steps=6382
ALL_CLEANROOM_TESTS_PASSED
```

Part 2 (`/tmp/audit5_cleanroom_part2.py`):
```text
CLEANROOM_LITERAL_TANCER_DEFECT_OK lit_tets=139 spurious_count=3
CLEANROOM_DISTANCES_OK results=[(0, 103, 24, 999, 999), (1, 139, 36, 4, 999), (2, 175, 48, 4, 3), (3, 211, 60, 4, 3), (5, 283, 84, 4, 3)]
CLEANROOM_EXHAUSTIVE_VJ_BFS_OK states=15 can_p=True can_m=True can_both=False
CLEANROOM_NO_ST_EDGE_OK facets=2980 edges=3651
ALL_PART2_CLEANROOM_TESTS_PASSED
```

---

## 5. Final Verdict

**`PASS`.** The primary source matches verbatim (`doi:10.4086/cjtcs.2010.003`, Wegner's `3-COLLAPSIBILITY`, clearly distinguished from Whitehead collapsibility), the repair of Tancer's §3.3 connecting gadget and Lemma 5.4 is genuine and airtight, the 6-vertex two-$4$-simplex variable switch $V_j$ and its 4-tetrahedron invariant $Z^\pm_j$ resolve the $K_{3,3}$ obstruction with a completely elementary mutual-exclusion proof and full tidy-up to $\emptyset$, and both `verify.py` and independent clean-room adversarial checks pass without exception. No blocking flaws found (only the three minor non-blocking editorial notes in §§2.1 and 2.5 above).
