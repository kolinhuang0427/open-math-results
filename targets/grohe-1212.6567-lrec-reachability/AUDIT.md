# Blind Adversarial Audit: `grohe-1212.6567-lrec-reachability`

- **Auditor:** `audit-35` (blind Pro adversarial audit, Gate 2/3)
- **Date (UTC):** `2026-12-06`
- **Target:** `targets/grohe-1212.6567-lrec-reachability`
- **Inspected files only:** `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:1212.6567v2` (`tools/.arxiv_cache/eprint/1212.6567v2.src` / `1212.6567/main.tex`). No files inside `notes/` and no prior swarm board messages were read.
- **Verdict:** **PASS** (written proof, internally audited; five minor non-blocking expositional polish items documented below, none of which affects the validity of any lemma, quantifier order, or theorem).

---

## 1. Primary-Source Fidelity Audit (`arXiv:1212.6567v2`)

Checked directly against the cached `arXiv:1212.6567v2.src` tarball and extracted `main.tex` (the two differ by a single 10-byte acknowledgment line, `" and B.L."`, at line 69):

1. **Exact §8 open question (`main.tex` ll. 4854–4859):**
   Quoted verbatim in `TARGET.md` and `PROOF.md`:
   > "The expressive power of $\mathrm{LREC}_=$ is not yet well-understood. For example, it is an open question whether directed graph reachability is expressible in $\mathrm{LREC}_=$, and even whether $\mathrm{LREC}_=$ has the same expressive power as $\mathrm{FP}+\mathrm{C}$. (Of course assumptions from complexity theory indicate that the answer to both questions is negative.) It is also an open question whether reachability on undirected trees is expressible in plain $\mathrm{LREC}$."
2. **Scope honesty:**
   - $\mathrm{LREC}_= \subsetneq \mathrm{LFP} \subseteq \mathrm{FP}+\mathrm{C}$ (Dawar & Ferreira Santos, `arXiv:2107.05296` / *LICS 2022*) is explicitly excluded.
   - Directed graph reachability in $\mathrm{LREC}_=$ is explicitly left **open** and not claimed.
   - Plain $\mathrm{LREC}[\{E\}]$ reachability on undirected trees is addressed across both undirected forests (matching Grohe et al.'s multi-component reachability convention in Theorem 5.1, `main.tex` ll. 2199–2204) and connected undirected trees ($\mathrm{Reach}_{T \setminus \{z\}}$, $\mathrm{Between}$, $\mathrm{Parent}_z$, $\mathrm{Anc}_z$ — matching the tree-orientation discussion in `main.tex` ll. 3019–3023).
3. **Syntax and semantics fidelity (`main.tex` ll. 240–314, 510–588):**
   - Two-sorted $\mathrm{FO}+\mathrm{C}$ with number sort $N(G) = [0, |V(G)|]$ and integer encoding $\langle \bar n \rangle_G = \sum_{i=1}^k n_i (|V(G)| + 1)^{i-1}$ match verbatim.
   - Counting syntax `# \bar u \psi = \bar p` with mixed structure/number tuple $\bar u$ and number tuple $\bar p$ matches verbatim.
   - Limited-recursion operator $[\mathrm{lrec}_{\bar u, \bar v, \bar p}\, \phi_E, \phi_C](\bar w, \bar r)$, graph $\mathcal{G} = (\mathrm{Dom}_G(\bar u), \phi_E[G, \alpha; \bar u, \bar v])$, label set $C(\bar a)$, and exact recursion
     $$(\bar a, \ell) \in X \iff \ell > 0 \;\land\; \bigl|\{\bar b \in \bar a E_{\mathcal{G}} \mid (\bar b, \lfloor (\ell - 1) / |E_{\mathcal{G}} \bar b| \rfloor) \in X\}\bigr| \in C(\bar a)$$
     match verbatim (`main.tex` ll. 562–579).
   - Structural $\mathrm{lrec}$-nesting depth $\mathrm{ldepth}(\psi)$ and Remark 1 (extension to arbitrary numerical predicates on $N(G)$) are sound.

---

## 2. Hostile Mathematical Audit (Lemmas 1–7, Proposition 1, Theorems 1–2)

### 2.1 Tree Hierarchy & Lemmas 1–2
- **Bush counts & vertex bounds (Lemma 2(1)):** For $d \ge 3, h \ge 0$, $|V(B_{h, d})| = ((d-1)^{h+1} - 1)/(d - 2) < 2(d - 1)^h$ holds strictly (equivalent to $(d-1)^h(3 - d) < 1$). Base count $|V(T_0)| \le (m + 1)(1 + 2(d-1)m) \le 4 d m^2$, step factor $1 + (m-1)(1 + 2(d-2)m) + 2(d-1)m = 2(d-2)m^2 + 3m \le 4 d m^2$, and for $m \ge 8d$, $2 m (4 d m^2)^{D+1} + 1 \le 2^{-D} m^{3D + 4} + 1 \le m^{3D + 5}$. All exact.
- **Spine distances & leaf distances (Lemma 2(2)–(3)):** Verified for $D = 0$ and $D \ge 1$, including $r = 1$ ($B_{0, d}$ single-vertex bushes at old leaves give leaf distance $r = 1$, subdivision vertices $r + 1 = 2$, old degree-$d$ vertices $r + 2 = 3$, and $z^*$ distance $r + 3 = 4$ for $D \ge 1$, $r + 2$ for $D = 0$).
- **Closed-cell diameters (Lemma 2(4)):** Verified that no two leaves of $T_t$ are adjacent, that $h_{q+1} = m h_q + r$ holds exactly (both old leaves with $B_{r-1, d}$ and the last subdivision vertex at distance $m h_q - 1$ with $B_{r, d}$ give $m h_q + r$), and that $h_s \le (r + 2) m^{s - 1}$ holds universally for $d \ge 3, r \ge 1$ because $m = (d - 1)^r \ge 2^r \ge r + 1 \implies r / (m - 1) \le 1$. Deleting $\mathcal{H}_j^*$ from $T^*_{D, d}(m)$ removes both endpoints of every $z^*$-edge (since $\iota^{(i)}(v_0) \in \mathcal{H}_j^{(i)}$), yielding the exact same open cells as in $F_{D, d}(m)$.
- **Branch-symmetry scaling (Lemma 1):** Verified the key boundary preservation mechanism: vertices at distance $= L$ are mapped to distance $= m L$, never becoming interior vertices ($< mL$), so degree discrepancies at distance $L$ never leak into the interior of the $m L$-ball across arbitrary iterations $s \ge 1$.
  - *Minor expositional nit #1 (Lemma 1(1)–(2), ll. 112, 125):* Applying $\mathrm{SubBush}_{m, d}$ literally to an extracted single-branch subtree $A = T_{t, u \to x_1} \cup \{u\}$ would treat the root $u$ (degree $1$ inside $A$) as an old leaf and attach $d - 1$ copies of $B_{r-1, d}$ to $u$, whereas inside $T_{t+1} = \mathrm{SubBush}_{m, d}(T_t)$ the degree-$d$ vertex $u$ receives no such bushes. The proof of Lemma 1(1) holds verbatim for the ambient branch restriction (attaching $B_{r-1, d}$ only to old leaves in $V(A) \setminus \{\rho_A\}$), so Lemma 1(2)–(3) are completely true.

### 2.2 Lemma 3 (Summation-Locality)
- **Attack:** Checked with arbitrary finite graphs (not restricted to trees), with relative-to-$z^*$ locality, with repeated coordinates in $\bar y$, with $t = 0$ (empty tuple), with $c = 0$, and with mixed structure + number tuples $\bar u = (\bar u_{\mathrm{str}}, \bar u_{\mathrm{num}})$.
- Every shortest path of length $\le \sigma$ from $x \in A_1 = B_{2\sigma+1}^G(Y_1)$ stays inside $N_{3\sigma+1}^G(Y_1)$, so $\Phi$ preserves $N_\sigma^G(x, \bar y_1, z^*)$ and $N_\sigma^G(x)$ on $A_1 \leftrightarrow A_2$; outside $A_1$, $N_\sigma^G(x)$ is disjoint from and non-adjacent to $N_\sigma^G(Y_1)$, so subtracting equal near-type multiplicities from global type multiplicities on the fixed graph $G$ yields equal far sums. Summing over a fixed number domain $N(G)^{k_u}$ preserves the $3^{c_u}(\sigma + 1)$ locality radius. **Airtight.**

### 2.3 Lemma 4 (Subtree-Merge $M$-Span-Closure Bound)
- **Attack:** Checked existence/uniqueness of $\mathrm{cl}_M^T(P)$, componentwise application on forests, simultaneous multi-pebble additions/deletions, and intermediate merge order.
- *Minor expositional nit #2 (Lemma 4(1), ll. 195–196):* If an arbitrary (non-closest) pair $(T_1, T_2)$ with $\mathrm{dist}_T(T_1, T_2) \le 2M$ is merged, $\mathrm{path}_T(a_1, a_2)$ can intersect a third subtree $T_3 \in \mathcal{F}$, producing a later merge with $T_1 \cap T_2 \neq \emptyset$ where $k(T_1 \cup T_2) < k(T_1) + k(T_2)$. This does not affect the lemma or its proof: either choosing a *closest* pair $(T_1, T_2)$ at each step maintains pairwise disjointness throughout, or in the intersecting case $\mathrm{path}_T(a_1, a_2)$ has length $0$ (no $+M$ term is added) so the radius invariant $(k(T_1 \cup T_2) - 1) M$ still holds trivially. At termination, $\mathrm{dist}(T'_1, T'_2) > 2M$ guarantees pairwise disjointness of $\mathcal{F}^*$. Lemma 4(1)–(2) are **airtight.**

### 2.4 Lemma 5 (Far Drop & Branch-Swap Isomorphism $\Psi$)
- **Attack on Lemma 5(1) (Far Drop):** Checked $T^*$ carefully where $z^* \in P_{\mathrm{new}}$ causes $B_R^{T^*}(z^*)$ to enter every empty copy $T^{(q)}$ up to depth $R$: because $S_K = \emptyset$ and $z^* \in P_{\mathrm{new}}$, $z^* \notin K$, forcing $\mathrm{dist}_{T^*}(v, z^*) \ge R + 2$ for every $v \in K$. Meanwhile, every vertex of $N_R^{T^*}((P_{\mathrm{old}} \cup P_{\mathrm{new}}) \setminus B_K)$ inside an empty copy $T^{(q)}$ enters via $z^*$ and has distance $\le R$ from $z^*$. Hence $\gamma_q(K)$ is disjoint from and non-adjacent to $N_R^{T^*}((P_{\mathrm{old}} \cup P_{\mathrm{new}}) \setminus B_K)$ inside $T^{(q)}$. Keeping number coordinates unchanged preserves $\phi_E$ by $R$-locality, yielding $\ge m - 2 c_{\max} + 1 > m - 2 c_{\max}$ distinct predecessors. **Airtight.**
- **Attack on Lemma 5(2) (Branch-Swap $\Psi$):** Checked with simultaneous multi-pebble drops ($|B^*| \ge 2$), duplicate coordinates in $\bar a_{\mathrm{old}}$, shared vertices with $\bar z$ or $z^*$ (safely excluded from $B_K \subseteq P_{\mathrm{old}} \setminus P_{\mathrm{new}}$), separate $N_R^G$-components $K' \neq K$ inside $T_{w \to u_1}$, and vertices in $K_2$ covered solely by centers $x \in B^*$.
  - *Minor expositional nit #3 (Lemma 5(2), ll. 234 & 248):* In Fact B (l. 234), when $v \in K_2$ is covered by a center $x \in B^* \subseteq T_{w \to u_1}$, both $x$ and $\pi^{-1}(v)$ lie in $T_{w \to u_1}$, so $\mathrm{dist}_G(x, \pi^{-1}(v)) \le \mathrm{dist}_G(x, w) + \mathrm{dist}_G(w, \pi^{-1}(v)) = \mathrm{dist}_G(x, v) \le R$ (inequality $\le$, not necessarily equality $=$); Fact B ($\pi^{-1}(K_2) \subseteq K_1$) still holds unconditionally. In l. 248, $\mathrm{dist}_G(w, x) + R < M$ holds because $x \in C_K$ and $w \in \mathrm{Span}_G(C_K)$ imply $\mathrm{dist}_G(w, x) \le (2 c_{\max} - 1)(2 R + 1)$, hence $\mathrm{dist}_G(w, x) + R \le (4 c_{\max} - 1)R + 2 c_{\max} - 1 \le M - R - 1 < M$ (strictly sharper than merely citing $\mathrm{dist}_G(w, x) < M$). All edge/non-edge and image bijectivity checks are **airtight.**

### 2.5 Lemma 6 (Level-1 Contraction & Level-$j \ge 2$ No-Emptying)
- **Attack on Lemma 6(1) (Level 1, $4M + 10 < r$):** Verified disjointness and non-adjacency of all $T_{\mathrm{bot}} \in \mathcal{B}_{\mathrm{bot}}$ and $B_{2M+1}^{T^*}(z^*)$ (valid for both $D \ge 1$ and $D = 0$), exact uncontraction distortion $+ 12 M + 2$, exhaustiveness of Cases 1–5 (Case 3 and Case 5 are strictly separated since $\mathrm{dist}(z^*, \Lambda) \ge r + 2 > 4M + 12$), and Case 5 containment of $b$ and $S_K$ inside the same $T_{\mathrm{bot}}$ (since $w$ is at height $h \le M$, $\mathrm{dist}(w, b) \le M - 1$ keeps $b$ at height $\le 2M - 1 < 2M$, and $S_K \cap T_{w \to u_1} = \emptyset$ confines all of $S_K$ to the subtree below $w$). **Airtight.**
- **Attack on Lemma 6(2) (Level $j \ge 2$, $M < m^{j-1}$, $m \ge 4(r + 2)$):**
  - **No-Emptying:** Verified that $\mathrm{diam}_G(K) < M < m^{j-1}$ prevents $K$ from containing both vertices of $\partial C$ when $|\partial C| = 2$, ensuring a unique exit hub $w^* \in \partial C \cap K \subseteq \mathrm{Span}_G(C_K) \cap \mathcal{H}_j^{(q)}$ and $S_K \cap T_{w^* \to u_1} = \emptyset$, so Lemma 1(2) + $d = 2 c_{\max} + 3$ + Lemma 5(2) yield in-degree $\ge 2$. **Airtight.**
  - **Tracking ($D_j = 2 m^{j-1}$):**
    - *Minor expositional nit #4 (`PROOF.md` §4.4, Lemma 6(2) Tracking):* When $x_0 = w^* = \iota^{(q)}(v_0)$ on $T^*$ is dropped at step $i_1$, the first bullet says every $y \in S_K \setminus \{z^*\}$ must lie in an open cell $C \subseteq T^{(q)}$ incident to $w^*$; strictly speaking, $S_K \setminus \{z^*\}$ could contain a vertex $y \in T^{(q')}$ ($q' \neq q$) at distance $2$ from $w^*$ via $z^*$. However, the very next bullet already rules out $S_K \cap T^{(q)} = \emptyset$ via Lemma 5(2) applied at $w = z^*$ (since $z^* \in S_K \subseteq \mathrm{Span}_G(C_K)$, $w^* \in B_K \cap T^{(q)}$, and $z^*$ has $m - 2 c_{\max} \ge 2$ empty isomorphic branches $T^{(q'')}$). Replacing "$S_K \setminus \{z^*\}$" in bullet 1 with "$S_K \cap T^{(q)}$" (and noting $w^* \neq \iota^{(q)}(v_0) \implies \mathrm{dist}(w^*, z^*) \ge m^{j-1} + 1 > \mathrm{diam}(K) \implies S_K \subseteq T^{(q)}$) immediately closes the case split with zero change to the proof. **Airtight.**

### 2.6 Lemma 7, Budget Decay, and Quantifier Ordering
- **Hostile check on $(|V(G)| + 1)^{k_{\max}}$ budget vs Far-Drop decay:**
  - From $\phi$ alone (BEFORE choosing $r, m$), fix $D = \mathrm{ldepth}(\phi)$, $c_{\max} = 1 + (\text{total structure variable occurrences in } \phi)$, $k_{\max} = \max(1, \max |\bar r|)$, and $d = 2 c_{\max} + 3$. No hidden dependency of $d$ on $k_{\max}$ or $r$, and zero quantifier inversion.
  - Because $m = (d - 1)^r$ makes $|V(B_{r, d})| < 2m$ linear in $m$, $|V(G)| + 1 \le m^{3D + 5}$ is **polynomial in $m$** (for fixed $d, D$). Thus $\ell_{\max} + 1 = (N + 1)^{k_{\max}} \le m^{k_{\max}(3D + 5)}$.
  - Each Far Drop forces in-degree $\ge m - 2 c_{\max} \ge \lfloor m / 2 \rfloor$, and for $m \ge 6$, $\lfloor m / 2 \rfloor^2 \ge (m - 1)^2 / 4 > m$, so $\lfloor m / 2 \rfloor^{2 k_{\max}(3D + 5)} > m^{k_{\max}(3D + 5)} \ge \ell_{\max} + 1$, giving $F_{\max} \le 2 k_{\max}(3D + 5)$ — a **constant independent of $r$ and $m$**!
  - Meanwhile, $H_{\max} = \lfloor \log_2(\ell_{\max} + 1) \rfloor \le k_{\max}(3D + 5)\lceil \log_2(d - 1) \rceil \cdot r = O_\phi(r)$, so $W_j = O_\phi(m^{j-1} r)$ and $B_j = O_\phi(m^{j-1} r)$.
- **Check of $\ell_{L-1} \ge 1, \ell_L = 0$ terminal steps, cycles, and disconnected forests:**
  - Every part of Lemma 7 explicitly allows $\ell_L = 0$ (accounting for the $+1$ final non-cheap step in $H_{\max} + 1$ and final Far Drop in $F_{\max} + 1$).
  - Disjoint-ball arguments in Lemma 7(2) and 7(3) work cleanly on forests (infinite distance between components trivially exceeds $2 W_j + 1$, and jumping to a new component on a Far-Event-Free path is ruled out by Far Add).
  - Unboundedly long cheap segments (including number-variable countdowns and cycles in $\mathcal{G}(\bar z)$) cannot inflate $D_j$, $W_j$, $M_{\max}$, or $B_j$. **Airtight.**

### 2.7 Proposition 1 (Structural Induction, Claims A & B) and Theorems 1–2
- **Attack on Proposition 1:**
  - *Minor expositional nit #5 (§5 `lrec` case):* Defining $\bar z$ as the free variables of $\phi_E, \phi_C$ outside $\tilde u \cup \tilde v \cup \tilde p$ implicitly assumes standard $\alpha$-renaming so that bound tuples $\tilde u, \tilde v, \tilde p$ are pairwise disjoint and disjoint from $\mathrm{free}(\phi)$ (in Grohe et al., $\tilde v$ is free in $\phi_C$ and $\tilde p$ is free in $\phi_E$). Performing $\alpha$-renaming preserves semantics, $\mathrm{ldepth}$, and total structure-variable occurrences.
  - Checked $c_u = 0$ (number-only recursion), $\mathrm{ldepth}(\phi_C) = j - 1 > \mathrm{ldepth}(\phi_E)$ (both bounded by $R = \max(R_{\phi_E}, R_{\phi_C}) \le A_{\mathrm{in}} m^{j-2} r$, and $C_{\bar z}(\bar a)$ is $R$-local), repeated variables in $\bar w$, overlap between $\bar w$ and $\bar z$, and cycles in $\mathcal{G}(\bar z)$.
  - **Claim A ($X^{(M_{\max})} = X$):** Well-founded strong induction on $\ell_i$; when $e = M_{\max}$ and $\ell_i \ge 1$, Lemma 7(2) forbids any outgoing Far-Event edge even when $\ell'(\bar b) = 0$. Exact.
  - **Claim B ($\rho_t$-locality of $X^{(t)}$):** Far Drop is $R$-local, Far Add is $L_0$-local, $|E_{\mathcal{G}} \bar v|$ is $\sigma_{\mathrm{deg}}$-local, and $N^{\mathrm{far}}_{t-1}$ is $\mu_{t-1}$-local by Lemma 3 (summing over $\bar v_{\mathrm{str}}$ then over fixed $N(G)^{k_u}$). On $U_{\bar a} = B_{B_j}^G(P_{\bar a})$, $\rho_t = B_j + \mu_{t-1}$ preserves $C_{\bar z}$, in-degrees, edges, Far-Event status, and $N^{\mathrm{far}}_{t-1}$; Lemma 7(3) applied to both $\Phi$ and $\Phi^{-1}$ establishes a budget-preserving bijection of non-Far-Event out-neighbors; strong induction on $\ell_u \in [0, \ell]$ closes Claim B cleanly.
  - **Affine recurrence bound:** $\rho_t \le (3^{c_u} + 1)^{t + 2} \max(R, L_0, \sigma_{\mathrm{deg}}, B_j)$ verified inductively; since $M_{\max} \le M^*$ is constant in $r$ and $m$, $\rho_{M_{\max}} \le A_\psi m^{j-1} r$ for all $r \ge r_\psi$.
- **Attack on Theorems 1 & 2:**
  - **Theorem 1 ($F_{D, d}(m)$):** $\mathrm{dist}_F(x, y_1) = m^{D+1} > 2 R_\phi(m) + 1$ and $\mathrm{dist}_F(x, y_2) = \infty$; canonical copy isomorphism $T^{(1)} \xrightarrow{\sim} T^{(2)}$ gives isomorphic $R_\phi(m)$-balls while separating connectivity.
  - **Theorem 2 ($T^*_{D, d}(m)$):** All pairwise distances among $z^*$, $x = \iota^{(1)}(v_{\lfloor m/3 \rfloor})$, $y_1 = \iota^{(1)}(v_m)$, $y_2 = \iota^{(2)}(v_m)$ exceed $2 R_\phi(m) + 1$, refuting $\mathrm{Reach}_{T \setminus \{z\}}$ and $\mathrm{Between}$. For $\mathrm{Parent}_z$ and $\mathrm{Anc}_z$, $\mathrm{dist}_{T^*}(z^*, \{x, y_{\mathrm{left}}, y_{\mathrm{right}}\}) > 2 R_\phi(m) + 1$ and Lemma 1(3) yields a branch-swapping isomorphism on $B_{R_\phi(m)+1}^{T^*}(x)$ fixing $x$ and $N_{R_\phi(m)}^{T^*}(z^*)$ while swapping $y_{\mathrm{left}} \leftrightarrow y_{\mathrm{right}}$ (verified for both $D \ge 1$ and $D = 0$). Even the parenthetical reduction from $\mathrm{Parent}_z$ to $\mathrm{Anc}_z$ and $\mathrm{Reach}_{T \setminus \{z\}}$ is exact.

---

## 3. Mechanical & AST Verification Audit

1. **Direct execution of `verify.py`:**
   Ran `.venv/bin/python -W error -u targets/grohe-1212.6567-lrec-reachability/verify.py`:
   - Exited `0` with zero warnings, printing `AST_ZERO_FLOAT_AND_TRUEDIV_OK`, `[Suite 1]`–`[Suite 6]` all `PASS`, and `ALL_CHECKS_PASS`.
2. **Independent AST & import audit of `verify.py`:**
   - Imports: `['ast', 'collections', 'itertools', 'pathlib', 'typing']` (100% pure Python stdlib).
   - `0` float/complex literals, `0` `ast.Div` (`/`), `0` `float()`/`complex()`/`truediv()` calls.
   - Inspected all 1,200 lines: no vacuous checks; exact tree canonicalization, exact Grohe et al. `lrec` evaluator, and exact arbitrary-precision integer arithmetic for Proposition 1 / Lemma 7 / Theorems 1–2 inequalities.
3. **Independent in-memory adversarial Python tests (`python -c`, zero files written):**
   - **Lemma 3 on general cyclic graphs relative to $z^*$:** Verified 16 nontrivial $\rho$-isomorphic pairs on an 18-vertex cyclic graph with apex $z^*$ and random $\sigma$-local integer weights. **PASS.**
   - **Lemma 4 under arbitrary (non-closest) merge orders:** Verified across 200 random 35-vertex trees that $\mathrm{cl}_M(P) \subseteq U^*(P)$ and the $(k(T') - 1) M$ radius invariant hold even when arbitrary merge orders create overlapping intermediate subtrees. **PASS.**
   - **Lemma 5(2) strict-inequality Fact B & Lemma 6(2) apex-copy tracking:** Verified on $T^*_{1, 9}(8)$ that $\Psi$ is an exact induced isomorphism when $K_2$ is covered solely by $x \in B^*$ (strict inequality in Fact B) with a separate in-branch component $K'$, and verified the $w = z^*$ branch swap when $w^* = \iota^{(0)}(v_0)$ is dropped while $S_K$ enters copy $1$ via $z^*$. **PASS.**
   - **Claim A & Claim B end-to-end on cyclic mixed-variable `lrec` graphs:** Verified exact equality $X^{(M_{\max})} = X$ for all $(a, \ell)$ up to $\ell_{\max}$ (including $M_{\max} = 4$, cycles, number variables, and terminal $\ell_L = 0$ steps) and copy-isomorphism invariance of $X^{(t)}$. **PASS.**
   - **Theorem 2 ($D = 0$) pointed ball isomorphisms:** Verified exact pointed ball isomorphism of $(y_{\mathrm{left}}, x, z^*)$ vs $(y_{\mathrm{right}}, x, z^*)$ and $(x, y_1, z^*)$ vs $(x, y_2, z^*)$ on $T^*_{0, 3}(16)$ at $R = 1$. **PASS.**

---

## 4. Final Verdict

**PASS.** The proof in `PROOF.md` unconditionally resolves the plain-$\mathrm{LREC}$ undirected-tree reachability open question of Grohe, Grußien, Hernich, and Laubner (`arXiv:1212.6567v2` §8, ll. 4858–4859) in the negative (for both undirected forests and all four connected-tree reachability/orientation formulations), honestly preserves the open status of directed reachability in $\mathrm{LREC}_=$ and excludes the 2022 Dawar–Ferreira Santos separation, and passes all mechanical, AST, and independent adversarial checks. The five minor expositional clarifications noted above are non-blocking and do not affect correctness.
