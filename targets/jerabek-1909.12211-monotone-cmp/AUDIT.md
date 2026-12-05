# Blind Adversarial Audit: `targets/jerabek-1909.12211-monotone-cmp`

- **Auditor:** `audit-15` (strictly blind Pro audit; zero files under `notes/` read)
- **Target:** Emil Jeřábek, *"On the complexity of the clone membership problem"*, *Theory of Computing Systems* 65 (2021) / `arXiv:1909.12211v4` (22 Sep 2020), Problem 4.15 (p. 26) & Corollary 4.14(iv)
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, and primary sources `tools/.arxiv_cache/pdf/1909.12211.pdf` (`arXiv:1909.12211v4`) & D. Zuckerman, *Theory of Computing* 3 (2007), pp. 103–128
- **Verdict:** **`PASS`** (zero blocking defects; minor non-blocking exposition/comment notes recorded below)

---

## 1. Primary-Source Match (`arXiv:1909.12211v4`)

1. **Problem 4.15 & Corollary 4.14(iv) verbatim check:**
   - `arXiv:1909.12211v4`, p. 26 states verbatim:
     - **Corollary 4.14(iv):** *"If $\mathrm{MPT}_\alpha^k \subseteq [B] \subseteq \mathrm{M}$ for some $k \in \mathbb{N}$ and $\alpha \in 2$, then $B\text{-}\mathrm{CMP}$ is in $\Theta_2^P$. If $[B] \supseteq \mathrm{MPT}_\alpha^2$, $B\text{-}\mathrm{CMP}$ is $\mathrm{coDP}$-hard."*
     - **Problem 4.15:** *"What is the complexity of $B\text{-}\mathrm{CMP}$ for $\mathrm{MPT}_\alpha^k \subseteq [B] \subseteq \mathrm{M}$?"*
   - `TARGET.md` and `PROOF.md` quote both verbatim with no scope weakening.
2. **Clone lattice coverage:**
   - Checked against Fact 2.2 and Fig. 1 (Post's lattice) of `arXiv:1909.12211v4` (pp. 4–5): every completely meet-irreducible clone containing $\mathrm{MPT}_0^k$ ($k \ge 2$) is among $\mathrm{M}, \mathrm{P}_1 = T_1^1, T_0^1, \dots, T_0^k$. Thus every clone $C$ with $\mathrm{MPT}_\alpha^k \subseteq C \subseteq \mathrm{M}$ ($k \ge 1, \alpha \in \{0,1\}$) is one of $\mathrm{M}$, $\mathrm{MP}_0 = \mathrm{MT}_0^1$, $\mathrm{MP}_1 = \mathrm{MT}_1^1$, $\mathrm{MP} = \mathrm{MPT}_0^1 = \mathrm{MPT}_1^1$, $\mathrm{MT}_\alpha^m$ ($m \ge 2$), or $\mathrm{MPT}_\alpha^m$ ($m \ge 2$). All are covered.
   - Because $\mathrm{MPT}_0^1 = \mathrm{MPT}_1^1 = \mathrm{MP} \supseteq \mathrm{MPT}_0^2$, restricting WLOG to $k \ge 2$ loses no generality.
3. **Input representation & non-nullary convention:**
   - Matches Jeřábek §2.1 & §4: $\mathrm{Op} = \bigcup_{n \ge 1} \mathrm{Op}_n$ (non-nullary), $B$ finite, inputs given as either $B$-circuits or $B$-formulas. Both circuits and formulas are proved $\Theta_2^P$-complete, even with singleton generator $|F| = 1$. (Moreover, since $f_{\mathrm{even}}, f_{\mathrm{odd}} \in \mathrm{MP}$ have positive arity and preserve $0$ and $1$, the reduction also remains valid if nullary constants are allowed.)
   - **Reduction notion (non-blocking note):** Jeřábek §2.2 defines $\mathcal{C}$-hardness via logspace many-one reductions ($\le_m^{\mathrm{L}}$), whereas `PROOF.md` establishes $\Theta_2^P$-completeness under deterministic polynomial-time many-one reductions ($\le_m^{\mathrm{P}}$) because Zuckerman (2007) provides a deterministic polynomial-time reduction. `PROOF.md` and `TARGET.md` state $\le_m^{\mathrm{P}}$ explicitly, and $\Theta_2^P$ is closed under $\le_m^{\mathrm{P}}$.

---

## 2. Hostile Mathematical Proof Audit (`PROOF.md`)

### 2.1 Post's Lattice Criterion (§1)
- **Verified:** All subclones of $\mathrm{MP}$ are $\mathrm{MP}$, $\mathrm{MPT}_0^m$ ($m \ge 2$), $\mathrm{MPT}_1^m$ ($m \ge 2$), $\mathrm{DM} = \mathrm{MPT}_0^2 \cap \mathrm{MPT}_1^2$, $\mathrm{MPT}_0^\infty$, $\mathrm{MPT}_1^\infty$, $[\land]$, $[\lor]$, and $\bot$.
- Since $\mathrm{DM}, \mathrm{MPT}_1^r$ ($r \ge 2$), $\mathrm{MPT}_1^\infty, [\lor] \subseteq \mathrm{MT}_1^2$, while $\mathrm{MPT}_0^r$ ($r \ge m+1$), $\mathrm{MPT}_0^\infty, [\land], \bot \subseteq \mathrm{MT}_0^{m+1}$, any $f \in \mathrm{MP}$ with $f \notin \mathrm{MT}_1^2$ and $f \in \mathrm{MT}_0^m \setminus \mathrm{MT}_0^{m+1}$ ($m \ge 2$) necessarily satisfies $[f] = \mathrm{MPT}_0^m$. **Airtight** (including boundary case $m = 2$).

### 2.2 Lemma 1 (Deterministic $\theta_{m-1}^m$ over $\{\theta_k^{k+1}, \land\}$)
- **Verified:** For fixed $k \ge 2$ and every $m \ge k + 1$:
  - $\theta_k^{k+1} \in \mathrm{MPT}_0^k$ (for $k = 2$, $\theta_2^3 \in \mathrm{DM} \subsetneq \mathrm{MPT}_0^2$; for $k \ge 3$, $[\theta_k^{k+1}] = \mathrm{MPT}_0^k$ by Jeřábek Lemma 3.9) and $\land \in \mathrm{MPT}_0^\infty \subseteq \mathrm{MPT}_0^k$.
  - $\theta_{m-1}^m(z_1, \dots, z_m) \equiv \bigwedge_{S \in \binom{[m]}{k+1}} \theta_k^{k+1}(z_S)$ holds identically: $\le 1$ zero forces $\le 1$ zero on every $(k+1)$-subset, while $\ge 2$ zeros at $\{a, b\}$ lie in some $(k+1)$-subset $S \supseteq \{a, b\}$ (possible since $m \ge k+1 \ge 3 > 2$), yielding $0$.
  - Arranged as a balanced binary $\land$-tree, size is $2\binom{m}{k+1} - 1 = O(m^{k+1})$ and depth is $\lceil \log_2 \binom{m}{k+1} \rceil + 1 = O(\log m)$ for fixed $k$. **Airtight.**

### 2.3 Lemma 2 ($G[K_{k+1}]$ Clique-Blowup Gadget)
- **Verified:** For any nonempty simple graph $G = (V, E)$ and $H = G[K_{k+1}]$:
  - Every set in $\mathcal{C}_{k+1}(H)$ is a genuine $(k+1)$-clique (for oriented $u \to v$, $u \neq v$ since $G$ is simple, and $|\{u,a\} \cup (\{v\} \times [k])| = |\{u,a\} \cup (\{v\} \times ([k+1]\setminus\{1\}))| = k+1$).
  - Since $[k] \cup ([k+1] \setminus \{1\}) = [k+1]$ (for all $k \ge 1$), every intra-block and cross-block edge of $H$ lies in at least one clique in $\mathcal{C}_{k+1}(H)$, with $|\mathcal{C}_{k+1}(H)| \le |V| + 2(k+1)|E| = O(|V|^2)$ for fixed $k$.
  - $\chi(G) \le \chi(H) \le (k+1)\chi(G)$ and $\chi(H) \ge k+1$ hold for all nonempty $G$, including $K_1$, edgeless graphs, disconnected graphs, and graphs with isolated vertices.
  - $h_G \in \mathrm{MPT}_0^k$ (balanced binary $\land$-tree of depth $O(\log |V|)$), $h_G(0^{V(H)}) = 0$ (since $V \neq \emptyset$ and $k \ge 1$), $h_G(1^{V(H)}) = 1$, and $h_G(a) = 1 \iff I(a) = \{w : a_w = 0\}$ is an independent set of $H$.
  - For every $m \ge 1$ (including $m = 1$, where $h_G \in \mathrm{MT}_0^1 = \mathrm{MP}_0$ matches $1 < \chi(H)$): $h_G \notin \mathrm{MT}_0^m \iff \exists$ $m$ (possibly overlapping, possibly empty) independent sets covering $V(H) \iff \chi(H) \le m$, so $h_G \in \mathrm{MT}_0^m \iff m < \chi(H)$. **Airtight.**

### 2.4 Lemma 3 (Threshold Aggregation & Basis Conversion to Arbitrary $B$)
- **Verified:**
  - $F \in \mathrm{MP}$ (monotone, $F(0^{\mathrm{all}}) = 0$, $F(1^{\mathrm{all}}) = 1$).
  - $F \notin \mathrm{MT}_1^2$: since $c \ge 3$ and $n \ge 2$, $x_n, x_{n+1}, x_{n+2}$ and block $Y^{(0)}$ all exist; the explicit witnesses $b^0, b^1$ satisfy $F(b^0) = F(b^1) = 0$ and $b^0 \lor b^1 = 1^{\mathrm{all}}$ for every $u \in \{0, \dots, n\}$.
  - $F \in \mathrm{MT}_0^{c-1+u}$: in any $q \le c - 1 + u$ satisfying assignments with coordinatewise AND $= 0^{\mathrm{all}}$, each row makes at most $1$ of the $m$ arguments $0$, yet all $c$ single variables $x_{n+j}$ and all $u$ UNSAT-type blocks $h_{G_i}$ (since $\chi(H_i) > c + n \ge q + 1 > q$, hence $h_{G_i} \in \mathrm{MT}_0^q$) must take value $0$ in at least one row—giving $\ge c + u > q$ distinct arguments, contradiction.
  - $F \notin \mathrm{MT}_0^{c+u}$: the explicit $q = c + u$ assignments $a^0, \dots, a^{q-1}$ make exactly $1$ argument $0$ per row (hence $F(a^r) = 1$ for all $r$, using empty color classes if $\chi(H_i) < c$ and $h_{G_i}(1^{V(H_i)}) = 1$) while zeroing every variable at least once. Works cleanly at all boundary cases $u = 0$, $u = n$, and $c = k$ (note: if $c = k$, Lemma 2(3) forces $\chi(H_i) \ge k + 1 > c$ so $u = n \ge 2$, giving $c - 1 + u \ge k + 1$, whereas if $u < n$ some SAT-type graph exists so $c \ge k + 1$ and $c - 1 + u \ge k$; thus $c - 1 + u \ge \max(2, k)$ always holds, consistent with $F \in \mathrm{MPT}_0^k$).
  - **Circuit and formula size under arbitrary basis $B \supseteq \mathrm{MPT}_0^k$:** Before basis translation, each $h_{G_i}$ is substituted $\binom{m-1}{k} \le m^k = \mathrm{poly}(m)$ times into the outer $\theta_{m-1}^m$ formula, giving a $\{\theta_k^{k+1}, \land\}$-formula of size $O(m^{k+1} + n m^k |V(H_i)|^2) = \mathrm{poly}(|w|)$ and **balanced depth** $D = O(\log m + \max_i \log |V(H_i)|) = O(\log |w|)$. Because $B$ is a fixed finite basis with $\{\theta_k^{k+1}, \land\} \subseteq [B]$, substituting fixed constant-depth $B$-formulas for $\theta_k^{k+1}$ and $\land$ produces a $B$-circuit of depth $O(D) = O(\log |w|)$, and unravelling via Jeřábek Lemma 2.3(ii) yields a $B$-formula of size $a_B^{O(\log |w|)} = \mathrm{poly}(|w|)$ with **no exponential tree-unrolling blowup** even when $B$ does not directly contain $\theta_k^{k+1}$ or $\land$ (and even when fixed $B$-expressions duplicate input variables). **Airtight.**

### 2.5 Section 3 (Zuckerman Chromatic Gap & $\Theta_2^P$-Completeness)
- **Verified against Zuckerman (2007), *Theory of Computing* 3, pp. 103–128 (Theorem 1.2, Theorem 1.9, Lemma 2.8, Theorem 7.1, Lemma 7.3):**
  - Jeřábek Lemma 3.10 yields $2n_w$ CNFs ($n_w = |w|^{c_0} + 1$) with $0 < j \le 2n_w$, $\phi_i \in \mathrm{SAT} \iff i < j$, $w \in L \iff j$ even; converting to `3-SAT` and appending two UNSAT formulas when $|w| = 0$ ($n_w = 1$) gives $n = \max(2, |w|^{c_0}+1) \ge 2$ preserving $j$ and parity.
  - Equal-size padding to common syntactic size $M = \mathrm{poly}(|w|)$ ensures identical Feige–Kilian graph vertex count $|V(G_{\phi_i})| = 2^{r(M)+f}$ (Theorem 7.1 / Feige–Kilian 1998) and identical strong $(K = N^{1/8}, s)$-disperser $\mathrm{DIS} : [N = 2^{R(M)}] \times [D] \to [2^{r(M)+f}]$ (Theorem 1.9 with $\varepsilon = 1/8$, $N = \mathrm{poly}(M) \ge M$).
  - For $G_i = \mathrm{DIS}(G_{\phi_i}^D)$ on $V_0 = \mathrm{DIS}([N])$:
    - Once $s \cdot 2^{r(M)+f} > 1$ (guaranteed for sufficiently large $M$), every fiber $\mathrm{DIS}^{-1}(v)$ has size $< N^{1/8}$ by Lemma 2.8 of Zuckerman, so $N_0 = |V_0| \in (N^{7/8}, N]$ is identical across all $i$.
    - By Lemma 7.3(1) and Theorem 1.2's choice $\gamma = \varepsilon / c(\varepsilon)$, $\phi_i \in \mathrm{SAT} \implies \chi_f(G_i) \le s^{-\gamma D} \le N^{1/8}$, and Lovász's greedy set-cover bound gives $\chi(G_i) \le H_{N_0} \chi_f(G_i) \le (1 + \ln N_0) \chi_f(G_i) \le (1 + \ln N)N^{1/8}$. Since $\chi(G_i) \in \mathbb{Z}$, $\chi(H_i) \le (k+1)\chi(G_i) \le (k+1)\lfloor(1+\ln N)N^{1/8}\rfloor \le c$.
    - By Lemma 7.3(2), $\phi_i \in \mathrm{UNSAT} \implies \alpha(G_i) < N^{1/8} \implies \chi(H_i) \ge \chi(G_i) \ge \chi_f(G_i) > N_0 / N^{1/8} > N^{3/4}$.
  - Gap separation check: Setting $X = N^{1/8} \ge 4(k+1)n \ge 24$, we have $1 + \ln N = 1 + 8\ln X < X^2$, $k + 1 \le X/8$, $n \le X/12$, hence $(k+1)(1+\ln N)N^{1/8} + n < X^4/8 + X/12 < X^6 = N^{3/4}$. Thus $c < N^{3/4} - n$ holds with huge margin for $M = \mathrm{poly}(|w|)$.
  - Clone membership check: $u_{\mathrm{even}} = n - \lceil j/2 \rceil$, $u_{\mathrm{odd}} = n - \lfloor j/2 \rfloor$, $[f_{\mathrm{even}}] = \mathrm{MPT}_0^{c-1+u_{\mathrm{even}}}$, $[f_{\mathrm{odd}}] = \mathrm{MPT}_0^{c-1+u_{\mathrm{odd}}}$. Since $\mathrm{MPT}_0^a \subseteq \mathrm{MPT}_0^b \iff a \ge b$ for $a, b \ge 2$ and $\lfloor j/2 \rfloor \le \lceil j/2 \rceil$, always $[f_{\mathrm{odd}}] \subseteq [f_{\mathrm{even}}]$ and $f_{\mathrm{even}} \in [\{f_{\mathrm{odd}}\}] \iff \lceil j/2 \rceil = \lfloor j/2 \rfloor \iff j$ is even $\iff w \in L$. **Airtight.**

### 2.6 Section 4 (Dual Case $\mathrm{MPT}_1^k \subseteq [B] \subseteq \mathrm{M}$)
- **Verified:** Duality $f \mapsto f^d$ is a bijective involution satisfying $(f(g_0, \dots, g_{n-1}))^d = f^d(g_0^d, \dots, g_{n-1}^d)$, $\mathrm{M}^d = \mathrm{M}$, $(\mathrm{MPT}_1^k)^d = \mathrm{MPT}_0^k$, $(\theta_k^{k+1})^d = \theta_2^{k+1}$, $(\theta_{m-1}^m)^d = \theta_2^m$, $\land^d = \lor$, and $[F^d] = [F]^d$. Gatewise replacement $g^d \mapsto g$ maps $B^d$-circuits/formulas to $B$-circuits/formulas computing $f_{\mathrm{odd}}^d, f_{\mathrm{even}}^d$, preserving membership. **Airtight.**

---

## 3. Mechanical, AST, & Independent Adversarial Verification

1. **Execution of `verify.py`:**
   - Command: `.venv/bin/python -u targets/jerabek-1909.12211-monotone-cmp/verify.py` -> **exit code 0** (`ALL MONOTONE B-CMP CHECKS PASSED`).
2. **AST cleanliness check on `verify.py`:**
   - Float literals: `[]` (0)
   - `float()` calls: `[]` (0)
   - `ast.Div` (`/`): `[]` (0)
   - Imports: `itertools.combinations` only. Pure exact integer bitmask arithmetic verified.
3. **Independent adversarial exact tests (run in scratch, zero files added to target directory):**
   - Lemma 1 & dual verified exhaustively for $k \in \{1, 2, 3, 4\}$, $m \in \{k+1, \dots, \min(10, k+6)\}$.
   - Lemma 2 verified exhaustively on $K_1$ ($k=1,2,3$), $2K_1$, $K_2 \sqcup K_1$, $P_4$, $K_2$ ($k=3$), and $C_5$ ($k=1,2$), including strict fractional-chromatic drop $\chi(C_5) = 3$ vs $\chi(C_5[K_3]) = 8 < 9$ confirming exact $h_{C_5} \in \mathrm{MT}_0^m \iff m < 8$.
   - Lemma 3 & full $\Theta_2^P$ parity reduction verified end-to-end over a non-standard single-gate basis $B = \{g\}$ with $g(x_1, x_2, x_3, x_4) = \theta_2^3(x_1, x_2, x_3 \land x_4)$ ($[B] = \mathrm{MPT}_0^2$, containing neither $\theta_2^3$ nor $\land$ directly) and its dual $B^d = \{g^d\}$ ($[B^d] = \mathrm{MPT}_1^2$), verifying full $2^{15}$-row monotonicity, exact duality $F^d(x) = \neg F(\neg x)$, exact clone levels $[f_{\mathrm{even}}], [f_{\mathrm{odd}}]$, and exact membership $f_{\mathrm{even}} \in [\{f_{\mathrm{odd}}\}] \iff j$ is even across all $j \in \{0, 1, 2, 3, 4\}$ ($n=2, c=3$).
   - Single-gate basis $B = \{\theta_3^4\}$ simulation $\land(a,b) = \theta_3^4(a,a,b,b)$ verified.
   - Exact integer verification of $(k+1)(1 + \lceil \log_2 N \rceil) N^{1/8} + n < N^{3/4}$ at $N = (4(k+1)n)^8$ passed for all $k \in [2, 50]$ and $n \in \{2, 3, 5, 10, 100, 1000\}$.

---

## 4. Separation of Blocking Defects vs. Non-Blocking Notes

### Blocking Defects
- **None.**

### Non-Blocking Notes (Exposition / Polish Only)
1. **Reduction strength (`PROOF.md` Main Theorem vs Jeřábek §2.2):** Jeřábek §2.2 uses logspace reductions ($\le_m^{\mathrm{L}}$) throughout his paper, while `PROOF.md` uses deterministic polynomial-time reductions ($\le_m^{\mathrm{P}}$) due to Zuckerman (2007). This is transparently stated in `PROOF.md` and `TARGET.md` and is standard for $\Theta_2^P$-completeness.
2. **Terminology on dummy padding clause (`PROOF.md` §3, line 96):** Calling $(z_r \lor z_r \lor z_r)$ "tautological" is slightly imprecise (it is satisfiable rather than a tautology; $(z_r \lor \neg z_r \lor z_r)$ is tautological). Because $z_r$ is a fresh dummy variable, equisatisfiability is completely unaffected. Adding an explicit sentence noting that independent dummy variables/clauses plus fixed-width literal encoding equalize variable count, clause count, and bit-length $M$ would further tighten exposition.
3. **Attribution of $N_0 \in (N^{7/8}, N]$ (`PROOF.md` §3, line 96):** Zuckerman's Lemma 7.3 states $\alpha(G') < K$ and $\chi_f(G') > |V'|/K$; the lower bound $|V'| = N_0 > N/K = N^{7/8}$ follows from the strong $(N^{1/8}, s)$-disperser property (Lemma 2.8 of Zuckerman) once $s|V(G_{\phi_i})| > 1$ (guaranteed for sufficiently large $M$).
4. **Pure-integer threshold $c$ (`PROOF.md` §3, line 100):** While $\lfloor(1+\ln N)N^{1/8}\rfloor$ is computable in $\mathrm{poly}(N) = \mathrm{poly}(|w|)$ time via transcendence measures (Baker/Mahler), replacing it by the pure-integer upper bound $(1 + \lceil \log_2 N \rceil)\lceil N^{1/8} \rceil$ avoids transcendence considerations entirely while still satisfying $c < N^{3/4} - n$.
5. **Minor comment/typo nits:**
   - `TARGET.md` line 33 writes uppercase `$\Theta_{m-1}^m$` once instead of `$\theta_{m-1}^m$`.
   - `verify.py` line 126 docstring of `check_r0_membership` has inverted wording (immediately corrected by the inline comment on line 127; the implementation is exact).
   - `verify.py` line 163 comment mentions `C_5 (chi=3)` whereas `test_graphs` runs `K2`, `P3`, `K3` (independently verified on `C_5` above).

---

## Final Verdict

**`PASS`** — The proof in `PROOF.md` is mathematically sound, complete, and faithfully resolves Problem 4.15 of Jeřábek (`arXiv:1909.12211v4`), with clean, float-free exact verification in `verify.py`.
