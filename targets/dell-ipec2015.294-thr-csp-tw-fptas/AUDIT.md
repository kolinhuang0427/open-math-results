# Blind Adversarial Audit: `dell-ipec2015.294-thr-csp-tw-fptas`

**Verdict:** `PASS` (`blockers=0`, `nits=4`)

**Audited files:** [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py)

---

## 1. Primary-Source Alignment & Openness Check

- **Compiled VoR PDF verified directly:** Downloaded the LIPIcs *IPEC 2015* VoR PDF (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol043-ipec2015/LIPIcs.IPEC.2015.294/LIPIcs.IPEC.2015.294.pdf`, 13 pp., pp. 294–306). Exact file size `527,100` bytes and SHA-256 `10960b1474cd5aa270528f91d48f3daee958e9d2fc82feed83d680d9556b2811`, matching [TARGET.md](TARGET.md) L11 and L22.
- **Authors, title, venue & license footer (VoR p. 294):** Title *"Complexity and Approximability of Parameterized MAX-CSPs"*, authors Holger Dell, Eun Jung Kim, Michael Lampis, Valia Mitsou, and Tobias Mömke (exact order), DOI `10.4230/LIPIcs.IPEC.2015.294`, LIPIcs **43** (*IPEC 2015*), pp. 294–306. Page 1 footer reads `© Holger Dell, Eunjung Kim, Michael Lampis, Valia Mitsou, and Tobias Mömke; licensed under Creative Commons License CC-BY`.
- **Verbatim open problem & theorem numbers:**
  - Visually verified VoR Section 1.3 *"Results"*, p. 296 (PDF p. 3), character-for-character against [TARGET.md](TARGET.md) L27 and [PROOF.md](PROOF.md) L5: *"We complement this negative result with two algorithmic results: first, we show that the corresponding MAX-CSP is FPT parameterized by incidence vertex cover. Then, we use this algorithm as a sub-routine to obtain an FPT-AS for incidence feedback vertex set. Both of these algorithmic results also apply to the more general case of THRESHOLD constraints. We leave it as an interesting open problem to examine if the approximation algorithm for feedback vertex set can be extended to treewidth."*
  - Verified VoR Figure 2 (p. 297, `tw*` shaded blue/white stripes = W[1]-hard exact, FPT-AS open), Section 2 definitions (p. 298: unweighted literal-set Boolean constraints, `MAJORITY` threshold $\lceil |C|/2 \rceil$, general `THRESHOLD`, unsigned bipartite incidence graph $G^*_\psi$), Theorem 9 (p. 303: `MAJORITY` parameterized by $\mathrm{fvs}^*$ is W[1]-hard), Theorem 11 (p. 303: `MAX-THRESHOLD` parameterized by $\mathrm{vc}^*$ is FPT), and Theorem 12 (p. 304: FPT-AS for `MAX-THRESHOLD` parameterized by $\mathrm{fvs}^*$ in time $f(\mathrm{fvs}^*, \varepsilon) \cdot \mathrm{poly}(n)$).
- **Full-version (`arXiv:1511.05546v2`, *Algorithmica* 2017) & openness check (`oa_cr=0`):**
  - Retrieved `arXiv:1511.05546v2` via `tools/arxiv_fetch.py`. Confirmed the exact same open problem remains open on p. 4 of the 2017 full version, and independently verified the printed minus-sign typo in displayed inequality (1) of Theorem 5.4 (p. 18) cited in [PROOF.md](PROOF.md) L17.
  - Web searches over 2016–2026 surface no subsequent paper resolving the `MAX-MAJORITY`/`MAX-THRESHOLD` treewidth FPT-AS question.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Scope, Definitions & Preprocessing (L10–46)
- **Definitions match VoR:** Unweighted literal-set `MAX-THRESHOLD-CSP` (with `MAX-MAJORITY-CSP` as $t(C) = \lceil |C|/2 \rceil$, and also handling $\lfloor |C|/2 \rfloor$, constraint multisets, and complementary pairs). Scope and non-claim for arbitrary binary weights are accurately stated.
- **Preprocessing & trivial cases:** $\varepsilon \ge 1$ returns all-zero ($0 \ge (1-\varepsilon)\mathrm{OPT}(\phi)$). For $\varepsilon \in (0, 1)$, cancelling complementary pairs $\{x, \neg x\}$ (decrementing $t(C)$ by $1$, preserving both $\lceil |C|/2 \rceil$ and $\lfloor |C|/2 \rfloor$), dropping $t(C) > |C|$, counting $t(C) \le 0$ in $a \ge 0$, and removing degree-$0$ variables only deletes vertices/edges of $G^*_\phi$ (hence $k' := \mathrm{tw}(G^*_{\phi_{\mathrm{red}}}) \le k$). Since $a \ge 0$ and $1 - \varepsilon \in (0, 1)$, $a + (1 - \varepsilon)\mathrm{OPT}(\phi_{\mathrm{red}}) \ge (1 - \varepsilon)(a + \mathrm{OPT}(\phi_{\mathrm{red}}))$. The $m = 0$ branch handles $|X| = 0$, $k = 0$, and all-trivial/unsat instances exactly. Thereafter $m \ge 1$, $|X| \ge 1$, $k' \ge 1$, and every $C$ has $1 \le t(C) \le |C| \le |X|$ with no complementary pair. Airtight.

### 2.2 Step 1 & Lemma 1: Tree Decomposition Compression (L50–77)
- **Step A (non-anchor degree-1 pruning):** For $u \notin A$ with unique neighbor $v$, every $C \in X_u \cap \phi$ has $t(C) \neq u$, so the path from $u$ to $t(C)$ traverses $v$; connectedness of $T_C$ implies $X_u \cap \phi \subseteq X_v \cap \phi$. When $u = r_0$, $\mathrm{dist}(r_0, w) = 1 + \mathrm{dist}(v, w)$ for all $w \neq r_0$, so rerooting at $v$ leaves every anchor $t(C)$ unchanged. Any $x \in X_u \setminus X_v$ has $T_x = \{u\}$, so moving it (and $X^{\mathrm{loc}}(u)$) to $X^{\mathrm{loc}}(v)$ preserves invariants (1)–(4); any $x \in X_u \cap X_v$ keeps $T_x \setminus \{u\}$ nonempty/connected and all edges $(x, C)$ covered in $X_v$.
- **Step B (constant-constraint degree-2 compression):** Equality $X_u \cap \phi = X_p \cap \phi = X_c \cap \phi$ with $u \notin A$ non-root preserves connectedness of all $T_C$, anchors, and ancestor order. Checked all four cases for $x \in X_u \cap X$ (neither $p$ nor $c$: $T_x = \{u\}$, moves to $X^{\mathrm{loc}}(p)$; both $p$ and $c$: path $p-u-c$ contracts to $p-c$; only $p$ or only $c$: leaf $u$ of $T_x$ is deleted with edges covered in $X_p$ or $X_c$).
- **Lemma 1(5) size bound $|V(T^*)| \le (4k + 8)m$:** Every leaf of $T^*$ lies in $A$ (since Step A also prunes non-anchor degree-1 roots), giving $2 \le |L| \le |A| \le m$, $|R| \le |L| - 2 \le m - 2$, and $|S| = |A \cup R \cup \{r^*\}| \le 2m - 1$. Because $r^*, R \subseteq S$, every maximal interior path $P = (u_0, \dots, u_\ell)$ is strictly downward monotone; because $u_1, \dots, u_{\ell-1} \notin A$, $X_{u_0} \cap \phi \supseteq \dots \supseteq X_{u_{\ell-1}} \cap \phi$ drops strictly at most $|J| \le k + 1$ times. Termination of Step B forces every interior $i \in \{1, \dots, \ell - 1\}$ to satisfy $i \in J$, $i + 1 \in J$, or $i = \ell - 1$, yielding at most $2|J| + 1 \le 2k + 3$ interior nodes (which is mathematically tight) and $|V(T^*)| \le (2m - 1) + (2m - 2)(2k + 3) = (4k + 8)m - (4k + 7) \le (4k + 8)m$. Airtight.

### 2.3 Step 2: Heavy Deletion & Baker Residue-Depth Cut (L81–102)
- For $\delta \in (0, 1/4]$ and $k \ge 1$, $H(\delta) = \lceil (k+1)(4k+8)/\delta \rceil \ge 96$ and $B(\delta) = \lceil H(\delta)/\delta \rceil \ge 384 \ge 2$.
- Double-counting $\sum_{C \in \phi} |T^*_C| = \sum_{t \in V(T^*)} |X_t \cap \phi| \le (k+1)(4k+8)m \le \delta H m$ gives $|\mathcal{C}_{\mathrm{heavy}}| \le \delta m$.
- Each surviving $C \notin \mathcal{C}_{\mathrm{heavy}}$ meets at most $H$ depth residues mod $B$, so averaging over $r \in \{0, \dots, B-1\}$ gives $|\mathcal{C}_{r^*_{\mathrm{cut}}}| \le Hm/B \le \delta m$ (and at $m = 1$, $r^*_{\mathrm{cut}} = 1$ drops $0$ constraints). Thus $|\phi \setminus \phi'| \le 2\delta m$ and $|\phi'| \ge m/2 \ge 1$. Airtight.

### 2.4 Step 3 & Lemma 2: Components & Contracted Tree (L106–128)
- **Disjointness & connectivity (Lemma 2(1)):** Immediate from Lemma 1(2) and the bag-intersection definition of $\mathcal{I}(\phi')$.
- **Component size bounds (Lemma 2(2)):** Every $T^*(\mathcal{K}_i)$ avoids depths $\equiv r^*_{\mathrm{cut}} \pmod B$, so every node lies within depth $B - 2$ below its unique highest node $t_0$. For any parent-child edge $(t, t')$ inside $T^*(\mathcal{K}_i)$, connectedness of $\mathcal{K}_i$ in $\mathcal{I}(\phi')$ forces some $C \in \mathcal{K}_i$ with $\{t, t'\} \subseteq T^*_C$; at most $|X_t \cap \phi'| \le k + 1$ constraints each touch at most $H - 1$ children, bounding branching by $\Delta_{\mathrm{br}} = (k+1)(H-1) \ge 190$. Hence $|T^*(\mathcal{K}_i)| \le (\Delta_{\mathrm{br}}^{B-1} - 1)/(\Delta_{\mathrm{br}} - 1) < \Delta_{\mathrm{br}}^{B-1} \le ((k+1)H)^B$, and both $|\mathcal{K}_i|, |U_i| \le M(k, \delta) = (k+1)((k+1)H)^B$.
- **Variable containment & disjointness (Lemma 2(3)):** Verified that every variable of $C \in \mathcal{K}_i$ lies in $U_i \cup L_i$, that any $x \in L_i$ occurs only in constraints of $\mathcal{K}_i$ (all sharing its owning bag $t \in T^*(\mathcal{K}_i)$), that $L_1, \dots, L_q$ are pairwise disjoint and disjoint from $U$, and that no variable in $X^{\mathrm{loc}}(u)$ for a singleton node $u$ can appear in $\phi'$.
- **Contracted tree $\mathcal{T}$ (Lemma 2(4)):** Contracting pairwise vertex-disjoint connected subtrees of $T^*$ yields a tree $\mathcal{T}$; images $\pi(T^*_x)$ stay connected; each edge $e = (v, w)$ comes from a unique bridge edge $(t, u)$ of $T^*$ and satisfies $S_{v,w} = U_v \cap U_w = (X_t \cap X_u) \cap X$ of size $\le k + 1$. Airtight.

### 2.5 Step 4: Exact Bottom-Up DP & Corrected ILP (L132–163)
- **Additive decomposition & consistency:** By Lemma 2(3)–(4), fixing $\sigma : U_v \to \{0, 1\}$ decouples all child subtrees $X_{\mathrm{sub}}(w) \setminus S_{v,w}$ and any local pool $L_i$ completely; hence $F_{\mathrm{root}}(\emptyset) = \mathrm{OPT}(\phi')$, and top-down traversal assigns every non-local variable consistently along its connected subtree in $\mathcal{T}$.
- **Corrected `+`-sign ILP (eq. (1)):** Both directions of the equivalence between integer feasibility of (1) ($p \le 3^M - 1$ variables, RHS in $[-|X|, |X|]$) and simultaneous satisfiability of $\mathcal{S} \subseteq \mathcal{K}_i^{\mathrm{res}}$ are verified verbatim (no complementary literal pairs remain after preprocessing, so positive and negative literal sets in $(C_j)_{\mathrm{res}}$ are disjoint).
- **FPT runtime:** At most $4^M m$ ILPs of dimension $p < 3^M$, solved deterministically via Lenstra (1983) / Kannan (1987) in time $p^{O(p)} \cdot \mathrm{poly}(L_{\mathrm{ILP}})$ (explicit feasible integer witnesses are produced directly); overall time $g(k, \delta) \cdot \mathrm{poly}(N)$. Airtight (with minor runtime-paragraph precision nits noted below).

### 2.6 Step 5: Linear Lower Bound on $\mathrm{OPT}(\phi)$ & Conclusion (L165–176)
- **`MAX-MAJORITY-CSP`:** For any $\sigma$ and its bitwise negation $\bar{\sigma}$, $t + (|C| - t) = |C|$ implies $\max(t, |C| - t) \ge \lceil |C|/2 \rceil \ge \lfloor |C|/2 \rfloor$, so $\mathrm{OPT}(\phi) \ge m/2$ ($c(k) = 1/2$).
- **`MAX-THRESHOLD-CSP`:** Applying Steps 2–3 analytically with $\delta_0 = 1/4$ yields $|\phi'_0| \ge m/2$ and $q_0 \ge m/(2M_0) \ge 1$ components. Picking one constraint $C_i \in \mathcal{K}_i$ per component, drawing $\sigma : U^{(0)} \to \{0, 1\}$ uniformly at random, and setting each private local pool $L_i^{(0)} \cap \mathrm{var}(C_i)$ to $\tau_i$ (well-defined because $U^{(0)}, L_1^{(0)}, \dots, L_{q_0}^{(0)}$ are pairwise disjoint by Lemma 2(3)) satisfies $C_i$ with probability $2^{-|U_i \cap \mathrm{var}(C_i)|} \ge 2^{-M_0}$. Linearity of expectation gives $\mathrm{OPT}(\phi) \ge \mathrm{OPT}(\phi'_0) \ge \frac{m}{2 M_0 2^{M_0}} = c(k) m$ with explicit computable $c(k) > 0$.
- **Approximation & determinism:** Setting $\delta = \varepsilon c(k)/2 \in (0, 1/4)$ guarantees $|\phi \setminus \phi'| \le 2\delta m = \varepsilon c(k) m \le \varepsilon \mathrm{OPT}(\phi)$, so $\mathrm{sat}(\phi, \sigma^*) \ge \mathrm{OPT}(\phi') \ge (1 - \varepsilon)\mathrm{OPT}(\phi)$ deterministically in time $f(k, \varepsilon) \cdot \mathrm{poly}(N)$. Airtight.

---

## 3. Verifier, Determinism & Hygiene Audit

- **Script metadata & AST purity ([verify.py](verify.py)):**
  - SHA-256: `82a8a756106456bdf4061c87b1700a0b171492ba3d605c29d11929eb08a88a52` (`sha8=82a8a756`), `2,011` lines, `17,087` AST nodes — exact match with [TARGET.md](TARGET.md) L40 and [PROOF.md](PROOF.md) L6.
  - Imports: `['ast', 'signal', 'sys']` only (zero aliases, zero `ImportFrom`). Pure integer arithmetic only (`Add`, `Sub`, `Mult`, `Not`; zero `/`, `//`, `**`, `%`, bitwise ops, `AugAssign`, `USub`, `float`/`complex` literals or calls, `pow`, `eval`, `exec`, `input`, `compile`, `__import__`, `sys.argv`, or `random`; `float`/`complex` appear only inside `isinstance(node.value, (float, complex))` at L197 of `self_ast_audit()`). `signal.alarm(30)` enforced at L1974.
- **Execution & determinism:**
  - Command: `.venv/bin/python -u -B -W error targets/dell-ipec2015.294-thr-csp-tw-fptas/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`.
  - Exit codes: `RC=[0, 0]`, empty stderr, byte-identical stdout (`DET=True`):
    `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=17087`, `SUITE1_PREPROC_EDGES=PASS checks=17`, `SUITE2_LEMMA1_COMPRESSION=PASS checks=7`, `SUITE3_LEMMA2_CUT_TREE=PASS checks=13`, `SUITE4_ILP_DP_VS_BF=PASS edges=9 lcg_total=40 maj=20 thr=20 multi_comp=27 with_local=29`, `SUITE5_LOWER_BOUND_E2E=PASS checks=15 e2e_runs=24`, `ALL_CHECKS_PASSED`.
- **Independent stress tests:** Verified exact DP vs. $2^{|X|}$ brute force on (i) a disconnected incidence graph bridged by an empty bag with a pruned non-anchor root (`opt=3`, `wk=3`, compressed to `4` bags), and (ii) a multiset instance with exact duplicate constraints, all-negative literals, and `7` local-pool variables (`opt=3`, `wk=3`, exact match).
- **Hygiene & leak scan:** [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) have zero local URI links, zero local user paths, zero stray mention tokens, zero raw LaTeX cross-reference commands, balanced display and inline math delimiters (`TARGET.md`: 0 display / 8 inline; `PROOF.md`: 30 display / 1344 inline), and `NO_PYCACHE=OK`.

---

## 4. Blockers & Non-Blocking Nits

### Blockers (`0`)
None.

### Minor Non-Blocking Nits (`4`)
1. **License version label in `TARGET.md`:** [TARGET.md](TARGET.md) YAML L12 writes `license: CC-BY 3.0`, whereas the compiled IPEC 2015 VoR PDF p. 294 footer prints `Creative Commons License CC-BY` without an explicit version number (as noted in [TARGET.md](TARGET.md) L23).
2. **Bodlaender (1996) runtime notation at $k = 1$:** [PROOF.md](PROOF.md) L50 and L176 write $k^{O(k^3)}(|X| + m)$, which evaluates to $1 \cdot (|X| + m)$ at $k = 1$; writing $2^{O(k^3)}(|X| + m)$ avoids the $k = 1$ notation artifact (harmless since $k = 1$ forests are decomposed in $O(|X| + m)$ linear time).
3. **Minor runtime-paragraph bounds in Step 4 ([PROOF.md](PROOF.md) L159–160):** (a) L159 gives the sparse ILP encoding length $L_{\mathrm{ILP}} = O(pM + (p + M)\log(|X| + 2)) = O(3^M(M + \log(|X| + 2)))$, whereas a dense $(2p + M) \times p$ constraint matrix for the $2p$ box bounds has encoding length $O(p^2 + (p + M)\log(|X| + 2)) = O(9^M + 3^M \log(|X| + 2))$; (b) L160 states top-down reconstruction takes $O(N)$ time, whereas traversing $\mathcal{T}$ with $|V(\mathcal{T})| \le (4k + 8)m$ takes $O(km + |X|)$ time (or $O(k^2 m + |X|)$ if rewriting all $U_v$). Both remain strictly inside $g(k, \delta) \cdot \mathrm{poly}(N)$.
4. **Extra hardening checks in `self_ast_audit()` ([verify.py](verify.py) L186–218):** While [verify.py](verify.py) itself satisfies every pure-integer rule with zero violations, `self_ast_audit()` does not explicitly check `alias.asname is not None` or add `pow`, `input`, and `argv` to its forbidden sets (and references `float`/`complex` by name inside `isinstance` at L197 rather than via `type(...).__name__`).
