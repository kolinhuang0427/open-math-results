# Adversarial Audit — `targets/raviv-1306.3766-min-depth3-unate-arith`

- **Auditor:** `audit-44` (strictly blind; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/1306.3766.src` — zero files under `notes/` read)
- **Date (UTC):** `2026-12-06`
- **Primary Source:** Netanel Raviv, *"Truth Table Minimization of Computational Models"*, `arXiv:1306.3766v1` (`PaperForArchive.tex`, Chapter 3, §3.1.1 ll. 458–465, §3.2.4 ll. 1134–1144, §3.2.5 ll. 1269–1288, §3.3 ll. 1493–1497)
- **Verdict:** **`PASS`**

---

## Executive Verdict

**`PASS`.** Theorem 1 (deterministic polynomial-time $\mathrm{NP}$-completeness of $\mathrm{Min}\Pi_3^A$ simultaneously under $L_{\mathrm{leaf}}, L_{\mathrm{mon}}, L_{\mathrm{node}}, L_{\mathrm{node}}^+$), Theorem 2 (exact exponential $\Pi_3^A$ lower bounds for $T_k^n$ and $\mathrm{OR}_n$ and barrier status across all four §3.3 models), and Theorem 3 (exact $O(n \cdot 2^n)$ unate/monotone depth-3 collapse, two-way $\Pi_3^A$ vs. $\Sigma_3^A$ separations, and dual-rail CNF characterization) are **mathematically sound, complete, and faithful to the primary source**. Every lemma survived adversarial line-by-line inspection and independent exact computation. Four minor, non-blocking wording/implementation polish items are recorded in Section 6; none affects the validity of any theorem or proof.

---

## 1. Primary-Source Match, Model Fidelity, and Scope Honesty

Checked verbatim against `PaperForArchive.tex` inside `tools/.arxiv_cache/eprint/1306.3766.src`:

1. **Exact Model Match ($\Pi_3^A$ over $\mathbb{F}_2$):**
   - Raviv defines bounded-depth alternating formulas (l. 419), arithmetic formulas over a finite field with $\cdot, +$ replacing $\land, \lor$ where $\Pi_k^A$ has top multiplication gate and $\Sigma_k^A$ has top addition gate (l. 423), and specializes in §3.2.5 (ll. 1269–1288) to $\mathbb{F}_2$ with gates $\{\oplus, \land\}$, constants $\{0, 1\}$, **no negations at leaves** (explicitly stated l. 1274 and confirmed by l. 1278: *"For $\Sigma_2^A$ formulas the minimization algorithm is trivial over $\mathbb{F}_2$, since this model is simply the unique multilinear representation of the function"*), and primary size measure **number of variable leaves excluding constants** (ll. 1274, 1287).
   - `PROOF.md` Definition 1.1 matches this model identically ($\bigwedge \bigoplus \bigwedge$ over $\mathbb{F}_2$, constants $\{0,1\}$, no negation gates) and simultaneously proves $\mathrm{NP}$-completeness under Raviv's primary variable-leaf measure $L_{\mathrm{leaf}}$, monomial count $L_{\mathrm{mon}}$, and total node count $L_{\mathrm{node}}, L_{\mathrm{node}}^+$ (matching Raviv's general formula node-count definition on l. 412).
   - **Full variable dependence (Raviv Remark 1.1, l. 81):** Independently verified that every truth table produced by the Theorem 1 reduction depends on **all** $n = 768 L$ variables: for every $b \in \{0, \dots, L-1\}$ and every $i \in B_b$, $D_b \in Z$ ($f(D_b) = 0$) whereas $|D_b \setminus \{i\}| = 767 < \min_{a \in A_{\mathrm{graph}}} |a| = 759 L$ (for all $L \ge 2$) and $D_{b'} \not\subseteq D_b \setminus \{i\}$, so $D_b \setminus \{i\} \notin U_A$ and $f(D_b \setminus \{i\}) = 1$.

2. **Polynomial-Time Constructibility in Truth-Table Size $2^n$:**
   - Input graph $G = (V, E)$ has $N = |V| \ge 3$ and $\Delta(G) \le 4$, so $|E| \le 2 N$ and $M = |\Gamma| = 10 N + 3(N - 1) + |E| \le 15 N - 3$.
   - Lemma 3 sets fixed universal constants $Q_0 = 256$, $Q = 3 Q_0 = 768$, denominator $80$, $\alpha = 4$, and $k = 6 \lceil \log_2 M \rceil$, $L = 80 k = 480 \lceil \log_2 M \rceil$.
   - Hence $n = 768 L = 368{,}640 \lceil \log_2 M \rceil = O(\log N)$ with fixed universal constant $368{,}640$ (zero hidden dependence on $N$ or $M$).
   - Consequently, the output truth table length is
     $$2^n = \left(2^{\lceil \log_2 M \rceil}\right)^{368{,}640} < (2 M)^{368{,}640} < (30 N)^{368{,}640} = O\big(N^{368{,}640}\big) = \mathrm{poly}(N).$$
   - Each entry $f(x)$ ($x \in \{0,1\}^n$) is computed deterministically in $O(|A| \cdot n) = O(N \log N)$ time by testing $y \subseteq \bar{u}$ for all $u \in A$ ($|A| = 8N + L$) and checking the $O(1)$-time rules (H1)–(H4). Total reduction time is deterministic $O(N^{368{,}641} \log N) = \mathrm{poly}(|G_0|)$ (many-one Karp reduction, no randomness, no advice, no promise).

3. **Scope Honesty:**
   - Raviv §3.3 (l. 1497) explicitly lists four open problems: $\mathrm{MinUnate}\Pi_3$, $\mathrm{MinUnate}\Sigma_3$, $\mathrm{Min}\Sigma_3^A$, and $\mathrm{Min}\Pi_3^A$ (plus $\mathrm{minMon}\Pi_3$ in §3.1.1, ll. 458–465).
   - Both `TARGET.md` and `PROOF.md` honestly report that Theorem 1 completely settles $\mathrm{Min}\Pi_3^A$, Theorem 3(1) collapses $\mathrm{MinUnate}\Pi_3 \equiv_p \mathrm{MinMon}\Pi_3 \equiv_p \mathrm{MinMon}\Sigma_3 \equiv_p \mathrm{MinUnate}\Sigma_3$, and both $\mathrm{Min}\Sigma_3^A$ and the collapsed unate/monotone depth-3 equivalence class remain open (with precise obstructions explained in §5.3).

---

## 2. Line-by-Line Proof Audit

### Observation 1.2 (Canonical Form & $\mathrm{NP}$ Membership) — **PASS**
- Checked all non-canonical formula simplifications against all four size measures ($L_{\mathrm{leaf}}, L_{\mathrm{mon}}, L_{\mathrm{node}}, L_{\mathrm{node}}^+$):
  - Deleting constant-$0$ terms in bottom $\bigwedge$ gates, stripping constant-$1$ factors from bottom $\bigwedge$ gates (collapsing all-`1` products to a constant-$1$ input of the middle $\bigoplus$), collapsing $x_i \land x_i = x_i$, folding multiple constant-$1$ inputs of a middle $\bigoplus$ mod $2$, canceling $M_T \oplus M_T = 0$, and deleting $P_j \equiv 1$ factors under the top $\bigwedge$ are all monotone non-increasing under all four measures.
  - For $f$ computed in Lemma 1, $f(\mathbf{0}) = 1$, so no bare variable $x_i$ or constant $0$ can sit directly under the top $\bigwedge$.
- Checked the $K \ge (n + 2) 2^n$ cutoff: the $1$-factor ANF has $L_{\mathrm{mon}} \le 2^n - 1$, $L_{\mathrm{leaf}} \le n \cdot 2^{n-1}$, and $L_{\mathrm{node}}^+ \le 1 + 1 + 1 + (2^n - 1 - n) + n \cdot 2^{n-1} = (n/2 + 1) 2^n + 2 - n \le (n + 2) 2^n$ for all $n \ge 1$ (and for $n = 0$, constants have size $\le 1 < 2$). For $K < (n + 2) 2^n$, any canonical witness under any of the four measures has $\mathrm{poly}(2^n)$ encoding size and is verifiable on all $2^n$ inputs in $\mathrm{poly}(2^n)$ time.

### Lemma 1 (Antichain–Hole Partition Theorem) — **PASS**
- **(1) Zero-constant & support:** $\mathbf{0} \notin A \implies \mathbf{0} \notin U_A \implies f(\mathbf{0}) = 1$. Since every canonical $Q_j(\mathbf{0}) = 0$, $F(\mathbf{0}) = \prod_j c_{j,0} = 1 \implies c_{j,0} = 1$ for all $j$. Hence $F = 1 - \mathbf{1}_{\bigcup_j \mathrm{supp}(Q_j)}$, giving $\mathrm{supp}(Q_j) \subseteq Z$ and $\bigcup_j \mathrm{supp}(Q_j) = Z$.
- **(2) Monomial inclusion & universal lower bounds:** Any inclusion-minimal $T_0 \in \mathcal{T}_j$ gives $Q_j(T_0) = 1 \implies T_0 \in Z \subseteq U_A$, so every $T \in \mathcal{T}_j$ lies in the upset $U_A$. For any $a \in A$, $a \in Z$ (as $H \subseteq U_A \setminus A$), so $\exists j$ with $Q_j(a) = 1$; by the antichain property, no $x \subsetneq a$ lies in $U_A \supseteq Z \supseteq \mathrm{supp}(Q_j)$, so $\mathbb{F}_2$ Möbius inversion yields $c_{j, a} = \bigoplus_{x \subseteq a} Q_j(x) = Q_j(a) = 1$, hence $a \in \mathcal{T}_j$. Summing over $j$ gives $L_{\mathrm{mon}}(F) \ge |A|$ and $L_{\mathrm{leaf}}(F) \ge \sum_{a \in A} |a|$ for *every* $\Pi_3^A$ formula $F$ computing $f$ (via Observation 1.2).
- **(3) Exact equality iff:** Since $|a| \ge 1$ for all $a \in A$ and $|T| \ge 1$ for all $T \in \mathcal{T}_j$, both $L_{\mathrm{leaf}}(F) = \sum_{a \in A} |a|$ and $L_{\mathrm{mon}}(F) = |A|$ are equivalent to $\mathcal{T}_1, \dots, \mathcal{T}_r$ being a partition of $A$, in which case $Q_j(x) = |\mathcal{T}_j \cap S_A(x)| \bmod 2$ vanishes automatically off $U_A$ and matches $f$ iff (C1) and (C2) hold.
- **Independent check:** Exhaustively verified across all $127$ pairs $(A, H)$ at $n = 3$ (under both $L_{\mathrm{leaf}}$ and $L_{\mathrm{mon}}$, over all $256$ possible factors including constants). Zero counterexamples.

### Lemma 2 (Degree-4 Graph 3-Coloring Splitter) — **PASS**
- $J = K_2 + \overline{K_3}$ has $\deg(a) = \deg(b) = 4$, $\deg(x) = \deg(y_1) = \deg(y_2) = 2$; all $6$ proper 3-colorings force $\chi(x) = \chi(y_1) = \chi(y_2)$ and every port color extends in $2$ ways.
- A rooted binary tree of $d - 2$ copies of $J$ (for $d \ge 5$) yields $1$ root $x$-port and $d - 1$ leaf $y$-ports ($d$ ports of internal degree $2$, internal merged vertices of degree $2 + 2 = 4$). Attaching $1$ original edge per port yields degree $3 \le 4$ at every port, preserves simplicity (no self-loops or parallel edges), pads $|V(G_0)| < 3$ with isolated vertices, and has size $O(|V(G_0)| + |E(G_0)|)$.

### Lemma 3 (Deterministic $(256, L, L/80)$ Low-Agreement Code) — **PASS**
- Checked all exact integer inequalities for every $M \ge 2$:
  - $259^{80} < 3 \cdot 256^{80}$ (verified exactly in Python);
  - $(3/4)^3 = 27/64 < 1/2$, so for $b = \lceil \log_2 M \rceil \ge 1$ and $k = 6 b$, $(3/4)^k = (27/64)^{2b} < 2^{-2b} \le 1/M^2$;
  - $\mathbb{E}[\Phi(\gamma)] = \binom{M}{2} (259/256)^{80k} < \frac{M^2}{2} \cdot 3^k = \frac{M^2}{2} (3/4)^k 4^k < \frac{1}{2} 4^k < 4^k$.
- Checked exact conditional expectation when fixing $\gamma^{(i)}_b = v$: pairs with $s < i$ are fixed; pairs with $s > i$ have $\gamma^{(s)}_b$ uniform and independent of $\gamma^{(r)}_b$ (including when $r = i < s$), giving constant factor $259/256$; pairs $(j, i)$ with $j < i$ contribute $W_{j, i} (1 + 3 \cdot \mathbf{1}[\gamma^{(j)}_b = v]) (259/256)^{L - 1 - b}$. Thus minimizing $\sum_{j < i,\, \gamma^{(j)}_b = v} W_{j, i}$ minimizes the exact conditional expectation.
- Checked intermediate integer bit-width: since $(259/256) > 1$ and all terms are positive, every intermediate weight satisfies $W_{r, s} \le \mathbb{E}[\Phi \mid \text{past}] \le \mathbb{E}[\Phi] < 4^k = 2^{12 \lceil \log_2 M \rceil} = \mathrm{poly}(M)$ ($O(\log M)$ bits).
- Independent verification confirmed exact integer inequalities for all $M \in [2, 2000]$, exact rational `Fraction` monotonicity of conditional expectation at every step on a toy instance, and literal execution with `use_formula_k=True` on $M = 260 > 256$ ($k = 54, L = 4320, \max\mathrm{agree} = 17 < 54$).

### Section 4 (Lemmas 4–6 & Theorem 1: Reduction, Completeness, Soundness, Gap) — **PASS**
- **Counts and bounds:** Verified all $8$ element definitions per vertex $v \in V$:
  - $R_{v, c}$: $1$ in $A_0$, $\le 4$ in $A_1$, $0$ in $A_2$ (total $\le 5$);
  - $v_1$: $1$ in $A_0$, $0$ in $A_1$, $\le 8$ in $A_2$ (total $\le 9$);
  - $v_2, v_3$: $0$ in $A_0$, $0$ in $A_1$, $\le 6$ in $A_2$ (total $\le 6$);
  - $v', v''$: $1$ in $A_0$, $0$ in $A_1$, $2$ in $A_2$ (total $= 3$).
  - Every $u \in A_{\mathrm{graph}}$ satisfies $|\bar{u}| \le 9 L \implies |u| \ge 759 L$, and no element uses both $A_1$ and $A_2$.
- **Lemma 4 (Antichain & exact $\widetilde{S}(\hat{\gamma})$):**
  - For $\gamma \notin \mathcal{C}(u)$, $|\hat{\gamma} \cap \bar{u}| < 8(L/80) = L/10 < L$, and $\hat{\gamma} \not\subseteq \bar{D}_b$ since $\bar{D}_b$ is $0$ on $B_b$. Exact.
  - Checked all pairwise incomparabilities across $A_{\mathrm{graph}} \sqcup A_{\mathrm{dummy}}$ (including all $56$ ordered pairs within a single vertex $v$, noting $y_{\mathrm{eq}, v, 31}$ ensures $v_1, v_2, v_3$ are pairwise incomparable even when $\deg_G(v) = 0$). Since $|\bar{D}_b| = 768(L - 1) > 9 L$ for all $L \ge 2$, $A$ is strictly an antichain in $\{0,1\}^n \setminus \{\mathbf{0}\}$, and $H \subseteq U_A \setminus A$ because (H1)–(H4) only match sets of sizes $\{2, 4, 6\}$.
- **Lemma 5 (Shared-codeword clique, exact switch intersection, triple-vertex exclusion):**
  - (1) $y$ having $\ge 1$ one per block excludes every $D_b$.
  - (2) Disjoint $\mathcal{C}(u), \mathcal{C}(w)$ yield $\le 1 \cdot 1 + \max(4^2, 8^2) = 65$ same-sub-alphabet pairs, covering $< 65 L / 80 < L$ blocks.
  - (3) For $R_{v, c}$ and $z \in \{v_1, v', v''\}$, $\mathcal{C}_1(z) = \emptyset$, $\mathcal{C}_2(R_{v, c}) = \emptyset$, and $\mathcal{C}_0(R_{v,c}) = \mathcal{C}_0(z) = \{y_{h_v}\}$, so $\bar{R}_{v,c} \cap \bar{z} = \hat{y}_{h_v}$ bit-for-bit, forcing $y = \hat{y}_{h_v}$.
  - (4) For distinct $u, v, w \in V$ and $u_a, v_b, w_c \in \widetilde{S}(y)$, non-matching pairs between $\mathcal{C}(u_a)$ and $\mathcal{C}(v_b)$ give $\le 64$ pairs if $\{u, v\} \in E$ (or $\le 65$ with $0$ matching pairs if $\{u, v\} \notin E$), plus at most $8$ pairs between $y_{\{u, v\}}$ and $\mathcal{C}_2(w_c)$ (since $w \notin \{u, v\}$), totaling $\le 72$ pairs and $< 72 L / 80 < L$ blocks.
- **Lemma 6 (Exhaustive classification of all $2^n$ vectors $y$):**
  - Independently recomputed $E(H_{\mathrm{share}})$ from all $10N + 3(N-1) + |E|$ codewords and verified every clique case (A, B, C) and the exact correspondence between Classes 0, 1.1–1.7 and rules (H1)–(H4) (including $y = \mathbf{0}$ falling into Class 0, and checking that (H4)'s $\{0, 2\}$ overlap with (H3) is consistent).
  - Crucially, on $C_{20}$ ($M = 277 > 256$), our independent adversarial test confirmed that collision-induced vectors in $\bar{v}_{0,1} \cap \bar{v}_{0,2} \cap \bar{v}_{1,1} \cap \bar{v}_{1,2}$ actually realize exact $(2, 2)$ subsets as $\widetilde{S}(y)$ across $16$ colliding blocks — showing both why (H4) is mathematically indispensable and that Completeness handles it seamlessly.
- **Completeness & Soundness + Simultaneous Additive Gap:**
  - Verified parity vectors $\pi(\widetilde{S}(y)) \in \mathbb{F}_2^{3 + L}$ across all 8 Lemma 6 classes in Completeness, and verified every node count ($1$ top $\bigwedge$, $3 + L$ middle $\bigoplus$ all of fan-in $\ge 2$, $|A|$ bottom $\bigwedge$ all of fan-in $\ge 768 \ge 2$, $K_{\mathrm{leaf}}$ variable leaves, $3 + L$ constant-$1$ leaves $\implies K_{\mathrm{node}} = K_{\mathrm{leaf}} + |A| + L + 4$, $K_{\mathrm{node}}^+ = K_{\mathrm{leaf}} + |A| + 2 L + 7$).
  - Verified the Soundness Claim: any monomial $T \in U_A \setminus U_{A_{\mathrm{graph}}}$ must lie in $U_{A_{\mathrm{dummy}}}$, hence contains all of some block $B_b$, so $M_T(\overline{\hat{\gamma}}) = 0$ identically on every codeword $\gamma \in \Gamma$. Steps 1–6 then rigidly force a proper 3-coloring of $G$ regardless of the number of factors $r$ and even when $G$ is disconnected (since $T$ is a fixed spanning path independent of $E$).
  - Verified the antichain guarantees $(U_{A_{\mathrm{graph}}} \setminus A_{\mathrm{graph}}) \cap A = \emptyset$, so any NO instance has an extra monomial $T^* \in \mathcal{M} \setminus A$ with $|T^*| \ge 759 L$, giving $L_{\mathrm{mon}}(F) \ge K_{\mathrm{mon}} + 1$, $L_{\mathrm{leaf}}(F) \ge K_{\mathrm{leaf}} + 759 L$, and $L_{\mathrm{node}}^+(F) \ge L_{\mathrm{node}}(F) \ge K_{\mathrm{leaf}} + |A| + 759 L + 2 > K_{\mathrm{node}}^+ > K_{\mathrm{node}}$ (even if a fan-in-1 top $\bigwedge$ gate at $r = 1$ is omitted).

### Section 5 (Theorems 2 & 3) — **PASS**
- **Theorem 2:**
  - $T_k^n$: Direct corollary of Lemma 1 on $A = \binom{[n]}{k}, H = \emptyset$; upper bound achieved by $\prod_{|a|=k} (1 \oplus M_a)$. Exact.
  - $\mathrm{OR}_n$: Direct proof from $Z = \{\mathbf{0}\}$ forcing every non-trivial factor $P_j \equiv \mathrm{OR}_n$ whose unique ANF has $2^n - 1$ monomials and $n \cdot 2^{n-1}$ variable leaves (constants inside $\bigoplus$ cannot reduce ANF size). Exact for all $n \ge 1$.
  - Barrier status citations (Grigoriev–Razborov 2000 for $\Sigma_3^A$; Pitassi–Robere 2017 for monotone formulas, hence unate depth-3 as well) are accurate.
- **Theorem 3(1) (Unate/Monotone $O(n \cdot 2^n)$ collapse):**
  - Verified all four directions under variable-leaf size, bottom-gate/term count, and total gate count. Notably, for any dummy variable $x_i$ ($p_i^+ = p_i^- = 0$) of a non-constant unate function, setting its appearing literal to $0$ in $\Pi_3$ (resp. $1$ in $\Sigma_3$) kills every bottom term/clause containing it, so dummy variables indeed never appear in any minimal formula under any of the three measures; De Morgan duality $f^*(x) = \neg f(\neg x)$ gives exact $O(2^n)$ bijection between $\mathrm{MinMon}\Pi_3$ and $\mathrm{MinMon}\Sigma_3$.
- **Theorem 3(2) (Two-way $\Pi_3^A$ vs. $\Sigma_3^A$ separation):**
  - Verified $\Sigma_3^A(\mathrm{OR}_n) = n$ vs. $\Pi_3^A(\mathrm{OR}_n) = n \cdot 2^{n-1}$.
  - Verified the analytical proof of $L_{\mathrm{leaf}}(\Sigma_3^A(g_2)) \ge 6$ line-by-line (degree-$4$ term costs $\ge 4$, remaining budget $\le 1$ allows at most one hyperplane $H$, $|g_2^{-1}(1)| = 9$ and $|g_2^{-1}(0)| = 7$ rule out both $c = 0$ and $c = 1$), and independently confirmed exact $L_{\mathrm{leaf}}(\Sigma_3^A(g_2)) = 8$ and $L_{\mathrm{leaf}}(\Sigma_3^A(E_2^4)) = 7 < 12 = L_{\mathrm{leaf}}(\Pi_3^A(E_2^4))$.
  - Verified the $7$-leaf $\Sigma_3^A$ identity for $E_2^4$ algebraically over $\mathbb{F}_2$.
- **Theorem 3(3) (Dual-rail CNF characterization):**
  - Verified both directions of the formal statement rigorously (testing $(x^{(i)}, y^{(i)})$ for (i), and the exact bijection between $\{x_i \lor y_i = 1\}$ and $\{0, 1, *\}^m$ for (ii), confirming that tautological clauses containing both $x_i, y_i$ always evaluate to $1$ on $\rho$-inputs).

---

## 3. Verification of `verify.py` & Independent Adversarial Computations

### Execution of `verify.py`
Command run:
```bash
.venv/bin/python -W error -u targets/raviv-1306.3766-min-depth3-unate-arith/verify.py
```
Result: exited `0` in `52643 ms`, printing `ALL_CHECKS_PASS (52643 ms)`. Every number reported in `PROOF.md` §6 matched stdout identically:
- `[Suite 0] AST_ZERO_FLOAT_AND_TRUEDIV_OK`
- `[Suite 1] Lemma 1 PASS: n=4 (155 inst, YES=11), n=5 (73 inst, YES=10), n=6 switch (YES opt=16==16, NO opt=21>16)`
- `[Suite 2] Lemma 2 PASS: K2+Kbar3 (6/243 valid, all force equality); K6 -> (|V|=78, max_deg=4, 3-col=False); K3,5 -> (|V|=44, max_deg=4, 3-col=True)`
- `[Suite 3] Lemma 3 PASS: exact integer bounds M in [2..1000]; M=270>256 -> L=1920, max_ag=8<24`
- `[Suite 4] Lemmas 4-6 & Theorem 1 PASS: K3(M=39,L=1200,ag=0<15), K4(M=55,L=1360,ag=0<17), C5(M=67,L=1360,ag=0<17), W4(M=70,L=1440,ag=0<18), Petersen(M=142,L=1680,ag=0<21), K4+Circ14(M>256)(M=265,L=1920,ag=8<24)`
- `[Suite 5] Theorems 2 & 3 PASS: exact Pi_3^A(T_k^n)=k*C(n,k) & Pi_3^A(OR_n)=n*2^(n-1); exact n=4 separations Pi_3^A(g2)=4 < Sigma_3^A(g2)=8, Sigma_3^A(E_2^4)=7 < Pi_3^A(E_2^4)=12, Sigma_3^A(OR_4)=4 < Pi_3^A(OR_4)=32; 104/256 3-var unate collapse; dual-rail Theorem 3(3)`

Code review of `verify.py` found zero circularity, zero hardcoding of proof answers, and genuine exact algorithms (`solve_min_pi3A_exact` is exact even when $f(\mathbf{0}) = 0$, and `gen_affine_subspaces_n4` + bucket-Dijkstra computes exact $\mathrm{Min}\Sigma_3^A$ via matroid minimum-weight bases over all $306$ non-trivial affine subspaces of $\mathbb{F}_2^4$).

### Independent Adversarial In-Memory Tests (Zero Stray Files Left on Disk)
1. **Lemma 1 exhaustive $n = 3$ check:** Independently enumerated all $127$ non-empty `(antichain, hole)` pairs at $n = 3$, computing exact $\mathrm{Min}\Pi_3^A$ by full closure over all $256$ Boolean functions under both $L_{\mathrm{leaf}}$ and $L_{\mathrm{mon}}$ and comparing against exhaustive set-partition search: `127/127 PASS`.
2. **Lemma 3 exact rational monotonicity & literal formula check:** Verified $\binom{M}{2} 3^k < 4^k$ for all $M \in [2, 2000]$; verified exact `fractions.Fraction` conditional expectation is monotonically non-increasing at all $30$ steps on $(Q_0=4, \alpha=4, M=6, L=5)$; ran the literal `use_formula_k=True` ($k = 6 \lceil \log_2 M \rceil$) algorithm on $M = 260 > 256$ ($k = 54, L = 4320, \max\mathrm{agree} = 17 < 54$, $\max W < 4^k$): `PASS`.
3. **Theorem 1 unconstrained partition & edge-case graphs:**
   - Unconstrained arbitrary-$r$ partition search over codeword parity constraints (allowing any $r \ge 1$): $K_3$ had exactly $48 = 6 \cdot 2^3$ valid partitions (all with $r = 3$), $C_5$ had exactly $960 = 30 \cdot 2^5$ (all with $r = 3$), and $K_4$ had $0$: `PASS`.
   - Tested edge-case graphs not in `verify.py`: empty graph $\overline{K_3}$ ($M=36$), disconnected YES graph $K_3 \sqcup K_3$ ($M=81$), disconnected NO graph $K_4 \sqcup \overline{K_2}$ ($M=81$), and colliding YES graph $C_{20}$ ($M = 277 > 256, L = 1920, \max\mathrm{agree} = 8 < 24$): all `PASS`.
   - Verified on $C_{20}$ that $\bar{v}_{0,1} \cap \bar{v}_{0,2} \cap \bar{v}_{1,1} \cap \bar{v}_{1,2}$ has $16$ collision blocks and realizes the exact $(2,2)$ hole $\{v_{0,1}, v_{0,2}, v_{1,1}, v_{1,2}\}$ covered by (H4), and that $\min_{u \in A_{\mathrm{graph}}} |u| = 1{,}461{,}176 > 767$, confirming $f$ depends on all $1{,}474{,}560$ variables.
4. **Theorems 2 & 3 independent re-implementation:**
   - Exact DP verified $L_{\mathrm{leaf}}(\Pi_3^A(T_2^4)) = 12 = 2\binom{4}{2}$ (not included in `verify.py`'s Suite 5).
   - Independent raw-linear-form BFS/DP (starting from all $30$ affine linear forms without RREF matroid greedy) reproduced all $306$ non-trivial affine subspaces of $\mathbb{F}_2^4$ and exact $\Sigma_3^A$ costs $g_2 \mapsto 8$, $E_2^4 \mapsto 7$, $\mathrm{OR}_4 \mapsto 4$: `PASS`.
   - Tested Theorem 3(3) exact iff across $200$ random `(S, C)` pairs at $m = 2, 3$ (including empty clauses, unit clauses, and tautological clauses): `200/200 PASS`.

---

## 4. Minor Non-Blocking Observations (No Repair Required for PASS)

1. **Informal gloss of Theorem 3(3) (`PROOF.md` l. 25, `TARGET.md` l. 66):** The executive summary describes Theorem 3(3) as an *"exact bijection with resolution-closed (all-prime-implicate) CNFs below $\mathbf{1}_S$"*. Strictly speaking, for a strict inequality $C < F_S$ (e.g., $m = 3$, $S = \{000, 110, 111\}$ with $C$ containing the rail clauses, all $4$ prime implicates of $\mathbf{1}_S$, and $(\neg z_1 \lor z_3)$ without its resolvent $(\neg z_2 \lor z_3)$), $C \le F_S$ holds even though $C$ is not resolution-closed for its own function $\mathbf{1}_{\{000, 111\}}$, and $C$ may also contain redundant tautological clauses $(x_i \lor y_i \lor \cdots)$. The **formal statement and proof of Theorem 3(3)** (`PROOF.md` §5.2) are 100% exact and unaffected.
2. **Fan-in-1 top gate convention in $L_{\mathrm{node}}$ (`PROOF.md` §4.3):** For a $1$-factor ($r = 1$) formula in Soundness, if a fan-in-1 top $\bigwedge$-gate is not charged, the lower bound is $K_{\mathrm{leaf}} + |A| + 759 L + 2$ instead of $+3$, which still strictly exceeds $K_{\mathrm{node}}^+ = K_{\mathrm{leaf}} + |A| + 2 L + 7$ for every $L \ge 1$. Note also that $L_{\mathrm{node}}$ counts total nodes *including* variable leaves (matching Raviv l. 412), not internal gates only.
3. **Word-RAM vs. bit-model runtime in Lemma 3 (`PROOF.md` l. 125):** The $O(M^2 \log M)$ bound counts additions and comparisons on $O(\log M)$-bit integers (equivalently $O(M^2 \log^2 M)$ bit operations), which is still strongly polynomial.
4. **Sentinel constant in `verify.py` (l. 430):** `best_cost = 1 << 200` is safe for all tested regimes ($M \le 1000$, where $4^k \le 2^{120}$ and $2^{48}$ under minimal $k$), though initializing `best_cost = None` would remove any upper cap on $M$.
