# Adversarial Audit Report: `targets/dawar-1204.3022-composite-ring-closure`

**Auditor:** `audit-4` (strictly blind Pro audit)
**Target:** `targets/dawar-1204.3022-composite-ring-closure/`
**Files audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and primary source *LMCS* **9**(4:12):1–26 (2013) (`arXiv:1204.3022`, `doi:10.2168/LMCS-9(4:12)2013`)
**Verdict:** **`PASS`**

---

## Executive Summary

The disproof in `COUNTEREXAMPLE.md` rigorously settles in the negative the open question from Section 4 of Dawar, Grädel, Holm, Kopczyński, and Pakusa (*LMCS* 2013, `arXiv:1204.3022`, pp. 15 & 17): for **every** finite commutative unital ring $R$ whose characteristic $m = p_1^{e_1} \cdots p_k^{e_k}$ is divisible by at least two distinct primes ($k \ge 2$, prototype $R = \mathbb{Z}_6$), neither $\Sigma_{\mathrm{FO}}(R)$ nor $\Sigma_{\mathrm{FO}}^{\mathrm{qf}}(R)$ is closed under negation or disjunction (and hence neither is closed under first-order operations).

All five steps of the proof were checked adversarially line-by-line against the primary source, every quantifier and pebble-count bound was verified, edge cases were stress-tested, the target's `verify.py` passed cleanly under `.venv/bin/python -B -W error -u`, and an independent zero-shared-code verification script in `/tmp/audit4_dawar_independent.py` confirmed all key algebraic and game-theoretic claims. No mathematical gaps or errors were found. Two minor non-blocking presentation nits (citation page range `1–32` vs. VoR `1–26`, and a few raw LaTeX macros in `COUNTEREXAMPLE.md`) are recorded below.

---

## 1. Primary-Source Statement & Definition Verification

Downloaded and inspected the published *LMCS* Version of Record (`arXiv:1204.3022`, 26 pages, *LMCS* **9**(4:12):1–26, 2013):

- **Verbatim problem statement (VoR §4, p. 15):**
  > *"It remains as an interesting open question whether the closure properties we establish here can be extended to the case of general commutative rings, i.e. to rings $R$ whose characteristic is divisible by two different primes, e.g. to $R = \mathbb{Z}_6$."*
- **Reiterated (VoR §4.1, p. 17):**
  > *"As noted above, it is an interesting open question whether the reduction classes are also closed under complementation when $R$ does not have prime characteristic. The prototype example for studying this question is $R = \mathbb{Z}_6$."*
- **Definitions matched accurately:**
  - Finite structures and finite commutative rings with $1$ (VoR §1, p. 3; §1.2, p. 4–5).
  - Fixed-ring linear equation vocabulary $\tau_{\mathrm{les}}(R) = (A_r, b_r \mid r \in R)$ (VoR §1.2, p. 6).
  - $\Sigma_{\mathrm{FO}}^{\mathrm{qf}}(R)$ and $\Sigma_{\mathrm{FO}}(R)$: classes of queries reducible to $\mathrm{Slv}(R)$ under parameter-free quantifier-free and first-order many-to-one interpretations without built-in linear order (VoR §1.1, p. 4; §4, p. 14–15).
  - Connection to $\mathrm{FOS}_R = \mathrm{FO}(\langle Q_{\mathrm{Slv}(R)} \rangle)$ unnested normal forms (VoR §4, p. 14–15).
  - Dropping the equality-congruence formula $\varepsilon(\bar{x}, \bar{y})$ in reductions to $\mathrm{Slv}(R)$: explicitly established in VoR §4, p. 15 (*"we can safely drop all formulas $\varepsilon(\bar{x}, \bar{y})$ in interpretations $\mathcal{I}$... duplicating equations or variables does not affect the solvability of a given linear equation system"*). Verified algebraically: replacing each equivalence class $[j] \in J/\varepsilon$ by fresh variables $\{x_{j'} : j' \in [j]\}$ with identical column entries replaces $x_{[j]}$ by $\sum_{j' \in [j]} x_{j'}$, which surjects onto $R$ over every ring $R$ (even with zero-divisors and arbitrary equivalence class sizes).

---

## 2. Line-by-Line Adversarial Audit of `COUNTEREXAMPLE.md`

### Step 1: Reduction to $\mathbb{Z}_m$ and CRT Decomposition
- **Forward inclusion ($\Sigma_{\mathrm{FO}}(R) \subseteq \Sigma_{\mathrm{FO}}(\mathbb{Z}_m)$, $\Sigma_{\mathrm{FO}}^{\mathrm{qf}}(R) \subseteq \Sigma_{\mathrm{FO}}^{\mathrm{qf}}(\mathbb{Z}_m)$):** Follows directly from Dawar et al. Lemma 4.1 & Corollary 4.2 (VoR pp. 15–16).
- **Reverse inclusion ($\Sigma_{\mathrm{FO}}(\mathbb{Z}_m) \subseteq \Sigma_{\mathrm{FO}}(R)$):** Self-contained and rigorous. Since $\operatorname{char}(R) = m$, $\iota : \mathbb{Z}_m \hookrightarrow R$ is injective. By CRT $\mathbb{Z}_m \cong \prod_{i=1}^k \mathbb{Z}_{p_i^{e_i}}$; every ideal of $\mathbb{Z}_{p^e}$ is $p^a \mathbb{Z}_{p^e}$, and any $\mathbb{Z}_{p^e}$-linear $\varphi : p^a\mathbb{Z}_{p^e} \to \mathbb{Z}_{p^e}$ satisfies $p^{e-a}\varphi(p^a) = 0 \implies \varphi(p^a) = c p^a$, extending to $x \mapsto cx$. By Baer's criterion, each $\mathbb{Z}_{p_i^{e_i}}$ is an injective $\mathbb{Z}_{p_i^{e_i}}$-module (hence an injective $\mathbb{Z}_m$-module via projection, and their finite product $\mathbb{Z}_m$ is an injective $\mathbb{Z}_m$-module). Thus $\iota$ splits via a $\mathbb{Z}_m$-module retraction $\rho : R \to \mathbb{Z}_m$ with $\rho \circ \iota = \mathrm{id}_{\mathbb{Z}_m}$, preserving solvability in both directions.
- **CRT splitting of solvability:** Exact for all finite linear systems over $\mathbb{Z}_m \cong \prod_{i=1}^k \mathbb{Z}_{p_i^{e_i}}$.

### Step 2: Torus-Grid $q$-XOR Structures $(G_\ell^0, G_\ell^1)$ and Queries $Q_p, Q_q$
- **Structure $G_\ell^t$:** For $N \ge 3$, $T_N = C_N \square C_N$ is a simple $4$-regular digraph ($|V| = N^2$, $|E| = 2N^2$), so each vertex has $4$ distinct incident edges $e_{v,1}, \dots, e_{v,4}$ with $\sigma(v, e_{v,1}) = \sigma(v, e_{v,3}) = -1$, $\sigma(v, e_{v,2}) = \sigma(v, e_{v,4}) = +1$. Every vertex fiber has size $\ell^3$ and every edge fiber has size $\ell$; for each $(v, d, a)$ there are $\ell^2 \ge 4$ elements $(v, \mathbf{a}) \in \mathrm{fiber}(v)$ with $a_d = a$, so at least one representative $u$ exists in equation (2) for every $(v, e_{v,d}, a)$.
- **Quantifier-free encoding of $L(G_\ell^t)$:** Checked explicitly as a width-$2$ quantifier-free $\tau_{\mathrm{les}}(\mathbb{Z}_\ell)$-interpretation on $V(G_\ell^t)^2$ (diagonal pairs $(u, u)$ for $u \in V_{\mathrm{vert}}$ carry type-(1) equations and variables $y_u$; diagonal pairs $(w, w)$ for $w \in V_{\mathrm{edge}}$ carry variables $x_w$ with $0=0$; incident pairs $(u, w)$ carry type-(2) equations and zero-column variables; all other pairs carry $0=0$). Since $V_{\mathrm{vert}} \cap V_{\mathrm{edge}} = \emptyset$ on $G_\ell^t$, no collision occurs.
- **Lemma 1 (Solvability gap):**
  1. $L(G_\ell^0)$: explicit solution $x_{(e,0)}=1, y_{(v,\mathbf{0})}=1$ (others $0$) satisfies both equation families verbatim.
  2. $L(G_\ell^1)$: defining $X_e = \sum_{a \in \mathbb{Z}_\ell} a x_{(e,a)}$, multiplying type-(2) equations by $a$ and summing over $a$ yields $X_{e_{v,d}} = \sum_{\mathrm{fiber}(v)} a_d y_{(v,\mathbf{a})}$, and weighting by $\sigma(v, e_{v,d})$ yields $\mathrm{div}(X)(v) = t_v \sum_{u \in \mathrm{fiber}(v)} y_u = t_v \pmod \ell$; summing over $v \in V(T_N)$ gives $0 \equiv 1 \pmod \ell$, contradiction.
- **Membership $Q_p, Q_q, Q_p \land Q_q, \neg Q_p, \neg Q_q \in \Sigma_{\mathrm{FO}}^{\mathrm{qf}}(\mathbb{Z}_m)$:**
  - Scaling $L(G_p)$ by $m/p \in \mathbb{Z}_m$ vanishes mod $p_i^{e_i}$ for $i \ge 2$ and reduces mod $p_1^{e_1}$ to $p_1^{e_1 - 1} u_1 L(G_p)$ with $u_1 \in \mathbb{Z}_{p_1^{e_1}}^\times$, which is solvable mod $p_1^{e_1}$ iff $L(G_p)$ is solvable mod $p_1$. Same for $Q_q$ via $m/q$.
  - $Q_p \land Q_q$ is the disjoint union of the two systems (quantifier-free via markers $P_p, P_q$).
  - $\neg Q_p, \neg Q_q \in \Sigma_{\mathrm{FO}}^{\mathrm{qf}}(\mathbb{Z}_m)$ follow from Dawar et al. Theorem 4.5 (VoR p. 17) over prime fields $\mathbb{Z}_p, \mathbb{Z}_q$ followed by the same $m/p, m/q$ scaling.

### Step 3: Clean-Cross Bijective Game and $\mathbb{Z}_\ell$-Flow Orbit Lemma (Lemma 2)
- **Automorphism group $G_\ell = \ker(\mathrm{div})$:** Since $T_N$ is connected, $\operatorname{im}(\mathrm{div}) = \{\mathbf{t} \in \mathbb{Z}_\ell^{V(T_N)} : \sum_v t_v = 0\}$ has size $\ell^{N^2 - 1}$, so $|G_\ell| = \ell^{2N^2 - (N^2 - 1)} = \ell^{N^2 + 1}$. Clearly $g_\phi$ preserves $V_{\mathrm{vert}}, V_{\mathrm{edge}}, \le_H, \mathrm{Next}, \mathrm{Inc}_1, \dots, \mathrm{Inc}_4$.
- **Defect-shift sign check:** For $\psi$ with $\mathrm{div}(\psi) = \mathbf{e}_{v^*} - \mathbf{e}_w$ and edge $e = (w, w')$, $\sigma(w, e) \in \{+1, -1\}$ and $\sigma(w', e) = -\sigma(w, e)$. Setting $\psi' = \psi + \sigma(w, e)\mathbf{e}_e$ adds $\sigma(w, e)^2 = +1$ to $\mathrm{div}(\psi)(w)$ and $\sigma(w', e)\sigma(w, e) = -1$ to $\mathrm{div}(\psi)(w')$, giving $\mathrm{div}(\psi') = \mathbf{e}_{v^*} - \mathbf{e}_{w'}$. Exact.
- **Lemma 2(1) ($K$-pebble bijective equivalence):**
  - Clean-cross count: $|S_0| \le K - 1$ dirties at most $2(K-1)$ rows/columns, leaving $> 6$ clean rows and columns when $N > 2K + 4$; $|S_1| \le K$ leaves $> 4$ clean rows and columns.
  - Bijection $\pi$: $f_\psi$ outside $\mathrm{fiber}(w)$ and $f_{\psi'}$ on $\mathrm{fiber}(w)$ (using clean horizontal neighbor $w' = (i_w, j_w + 1)$). Since $e_0 = (w, w')$ lies on clean row $i_w$ for $S_0$, $e_0 \notin S_0$ and neither endpoint of $e_0$ is in $S_0$, so $f_{\psi'} = f_\psi$ on all of $S_0$. Thus both $x \ne w$ (using $f_\psi$) and $x = w$ (using $f_{\psi'}$) yield a valid partial isomorphism.
  - Path $P$ from $\tilde{w}$ to clean cross $w^* = (i^*, j^*)$: checked all subcases (A1 clean row, A2 clean col, A3 both dirtied by $x \ne w$, and B $\tilde{w} = w'$ with $x = w$). In A3, $x \ne w$ touches row $i_w$ in at most one vertex or one edge of $C_N \setminus \{w\}$, so $C_N \setminus \{x\}$ remains connected and avoids $S_1$ completely; in B, walking from $w' = (i_w, j_w + 1)$ along row $i_w$ away from $w = (i_w, j_w)$ reaches $(i_w, j^*)$ without hitting $w$ or $e_0$, then climbs clean column $j^*$ to $(i^*, j^*)$. Every edge of $P$ is disjoint from $S_1$ and non-incident to every vertex of $S_1$, so $\psi^*$ agrees with $\tilde{\psi}$ on all edges of $S_1$ and all edges incident to vertices of $S_1$.
- **Lemma 2(2) (Orbit = $K_{\mathrm{eq}}$-type):**
  - Constant preservation fixes $H_{\ell'}$-coordinates identically.
  - Strict-lower-set cardinality under the total preorder $\le_H$ forces each $G_\ell^0$-coordinate (and each subsequently placed vertex pebble) to stay in the exact same fiber of $T_N$ using $1$ extra pebble.
  - Shift consistency $\delta_e = a'_e - a_e$ via $\mathrm{Inc}_d$ and cyclic $\mathrm{Next}$-walking: verified pebble count explicitly — locating both edge-fiber elements via $\mathrm{Inc}$ and alternating two moving pebbles while keeping the target pebbled requires **at most $3$ temporary pebbles** beyond the active pebbles. Total simultaneous pebbles: $c + |V(C)| + 3 \le c + (8c)^2 + 3 < (8c)^2 + 4c + 4 = K_{\mathrm{eq}}$.
  - Component bound: $|S| \le 4c$ dirties at most $8c$ rows and $8c$ columns; since $N > (8c)^2 + 10 > 8c + 2$, clean rows and clean columns form a single connected component $C_{\mathrm{big}}$ of $T_N - S$, and every other component $C \ne C_{\mathrm{big}}$ lies inside the dirty grid of size $\le (8c)^2$.
  - Edge cases checked: (a) vertices of $\bar{x}$ become isolated singletons $C = \{v\}$ in $T_N - S$ with all $4$ incident edges in $S$ and vanishing boundary sum; (b) edges $e \in S$ with both endpoints in the same component $C$ cancel $+1$ and $-1$ in the boundary sum and match the bottom-up spanning-tree target $b_v = -\sum_{e \in S, e \ni v} \sigma(v, e)\delta_e$; (c) $T_N - S$ connected ($C_{\mathrm{big}} = T_N$) or $S = \emptyset$ both work trivially.

### Step 4: Dual Obstruction & Averaging Transfer (Lemmas 3 & 4)
- **Lemma 3 (SNF dual obstruction over $\mathbb{Z}_{p^e}$):** Both directions verified. Over the chain ring $\mathbb{Z}_{p^e}$, $M = U D V$ with $D = \mathrm{diag}(p^{d_1}, \dots, p^{d_s}, 0, \dots, 0)$ ($0 \le d_i < e$); unsolvability gives either $c_i \ne 0$ for $i > s$ ($\mathbf{z} = \mathbf{e}_i$) or $v_p(c_i) < d_i$ ($\mathbf{z} = p^{e - d_i}\mathbf{e}_i$), yielding $\mathbf{y}^T = \mathbf{z}^T U^{-1}$ with $\mathbf{y}^T M = \mathbf{0}$ and $\mathbf{y}^T \mathbf{e} \ne 0$. (Matches Dawar et al. Lemma 4.4, VoR p. 17.)
- **Lemma 4 (Averaging transfer):**
  - Since $|G_\ell| = \ell^{N^2 + 1}$ and $p^* \ne \ell$, $|G_\ell|$ is a unit in $\mathbb{Z}_{(p^*)^{e^*}}$.
  - Group averaging $\bar{\mathbf{y}}(\bar{x}) = |G_\ell|^{-1} \sum_{g \in G_\ell} \mathbf{y}(g\bar{x})$ preserves $\bar{\mathbf{y}}^T M_0 = \mathbf{0}$ and $\bar{\mathbf{y}}^T \mathbf{e}_0 = \mathbf{y}^T \mathbf{e}_0 \ne 0$, and is $G_\ell$-invariant, hence constant on $K_{\mathrm{eq}}$-types in $I_\alpha(\mathfrak{A}_0^+)$ by Lemma 2(2).
  - Since $K = \max(K_{\mathrm{eq}}, 2c + r) + 1$, the set of $K_{\mathrm{eq}}$-types realized in $I_\alpha(\mathfrak{A}_0^+)$ equals that in $I_\alpha(\mathfrak{A}_1^+)$ (playing $c$ rounds from $\emptyset$ preserves both $\delta_{I_\alpha}$ since $c + r < K$ and $\mathrm{tp}_{K_{\mathrm{eq}}}$ since $K > K_{\mathrm{eq}}$). Thus $\bar{\mathbf{y}}'$ is well-defined on $\mathfrak{A}_1^+$.
  - Backward induction on $j = c, c-1, \dots, 0$: at $j = c$, $K > \max(K_{\mathrm{eq}}, 2c + r)$ preserves both $\mathrm{tp}_{K_{\mathrm{eq}}}(\bar{a})$ (after lifting the $c$ pebbles on $\bar{y}$) and the defining FO formulas of quantifier rank $\le r$ on $(\bar{a}, \bar{y})$; at $j < c$, $j + c \le 2c - 1 < K$ leaves a free pebble for Duplicator's bijection $\pi$. Both $(\bar{\mathbf{y}}')^T M_1 = \mathbf{0}$ and $(\bar{\mathbf{y}}')^T \mathbf{e}_1 = \bar{\mathbf{y}}^T \mathbf{e}_0 \ne 0$ follow identically.
  - *Clarifying remark on Theorem item 3 (Lindström quantifier semantics):* Under Dawar et al.'s Section 4 convention (VoR p. 15), reductions $\mathcal{I}$ are total and $\varepsilon$ is dropped upfront. Even under partial Lindström semantics (VoR p. 4, where $\mathcal{I}(\mathfrak{A})$ might fail to be a valid $\tau_{\mathrm{les}}(\mathbb{Z}_m)$-structure when $\delta$ is empty, $\varepsilon$ is not a congruence, or $A_s / b_s$ fail to partition), validity is an FO sentence $\Psi_{\mathrm{valid}}$ of quantifier rank $\le 4c + r$; guarding $\mathcal{I}$ by $\Psi_{\mathrm{valid}}$ (outputting $0 = 1$ when $\neg\Psi_{\mathrm{valid}}$) yields an equivalent total, $\varepsilon$-free FO-interpretation of quantifier rank $\le 4c + r$ (equivalently, choosing $K = \max(K_{\mathrm{eq}}, 4c + r) + 1$ preserves $\Psi_{\mathrm{valid}}$ directly), so Theorem item 3 holds unconditionally.

### Step 5: Final Contradiction
- Clean and airtight: $Q_{\mathrm{disj}} = \bigwedge_{i=1}^k g_i$ forces $g_1(G_p^0, G_q^1) = 1$, $g_i(G_p^1, G_q^0) = 1$ for all $i \ge 2$, and $g_{i^*}(G_p^0, G_q^0) = 0$ for some $i^* \in \{1, \dots, k\}$.
  - If $i^* = 1$: Lemma 4 with $\ell = q = p_2 \ne p_1 = p^*$ contradicts $g_1(G_p^0, G_q^1) = 1$.
  - If $i^* \ge 2$: Lemma 4 with $\ell = p = p_1 \ne p_{i^*} = p^*$ contradicts $g_{i^*}(G_p^1, G_q^0) = 1$.

---

## 3. Computational Verification

### 3.1 Target `verify.py`
Executed `.venv/bin/python -B -W error -u targets/dawar-1204.3022-composite-ring-closure/verify.py`:
- **Exit code:** `0`
- **Key output:** `ALL_CHECKS_PASSED` (verified Steps 1–5 algebraically on exact finite instances including self-injectivity retractions, Lemma 1 solvability gaps, Lemma 2 clean-cross strategy and orbit-vs-game checks, Lemma 3 SNF obstructions, Lemma 4 averaging transfer, and Step 5 contradiction).
- **Static AST inspection:** 548 lines, zero `float` / `complex` literals or calls, zero `ast.Div` (`/`) nodes, 4 exact integer floor divisions (`//`) in `egcd`, `m // p`, `scale // p^(e-1)`, and `pe // ell`.

### 3.2 Independent Zero-Shared-Code Verification (`/tmp/audit4_dawar_independent.py`)
Wrote and ran an independent verification script from scratch (`.venv/bin/python -B -W error -u /tmp/audit4_dawar_independent.py`, exit code `0`):
```
[PASS] 1. Independent AST audit of target verify.py clean (0 floats/complex/Div, 4 integer FloorDivs).
[PASS] 2. Independent full Gaussian elimination on L(G_ell^t) (T_3, ell=2,3): G^0 solvable, G^1 UNSOLVABLE.
[PASS] 3. Clean-Cross bijective game simulated across 60 adversarial rounds on T_11 (K=3, ell=3): {'A1': 12, 'A2': 12, 'A3_h': 12, 'A3_v': 12, 'B': 12}.
[PASS] 4. Lemma 3 SNF dichotomy verified on 120 random systems over Z_4, Z_8, Z_9, Z_27 (solv=15, unsolv=105).
INDEPENDENT_DAWAR_AUDIT_PASSED
```

---

## 4. Non-Blocking Presentation Nits (Informational Only)

1. **Journal pagination typo:** `TARGET.md` and `COUNTEREXAMPLE.md` cite *LMCS* **9**(4:12):`1–32`, whereas the published VoR PDF (`arXiv:1204.3022`, `doi:10.2168/LMCS-9(4:12)2013`) has `26` pages (`1–26`).
2. **Raw LaTeX macros in `COUNTEREXAMPLE.md`:** A few source macros remain unexpanded in Markdown prose (e.g., `Lemma~\ref{lemmanormalformles}` corresponding to VoR Lemma 4.1 / Corollary 4.2, `\vocLinEqRingFixed{R}` for $\tau_{\mathrm{les}}(R)$, `\defiff`, `\tup x`). None affects mathematical meaning or rigor.

---

## Verdict

**`PASS`** — The disproof of closure under negation and disjunction for $\Sigma_{\mathrm{FO}}(R)$ and $\Sigma_{\mathrm{FO}}^{\mathrm{qf}}(R)$ over every finite commutative unital ring $R$ of non-prime-power characteristic is complete, exact, and verified.
