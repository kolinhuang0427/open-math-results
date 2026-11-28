# `DRATCertify`: A Multi-Prover Interactive Protocol (`MIP`) for Certifying `DRAT` Refutations

**Resolves Open Problem (`arXiv:2611.14783v2` §7, `main.tex` `L1699–1703`)** in the exact $\MIP$ / $\EACertify$ framework of Philipp Czerner, Adrian Krauss, Josia Pietsch, and Javier Esparza (`2611.14783v2` §2.1, §4, `thm:eacertify`, `thm:main:formal`).

---

## Theorem (`DRATCertify`)

Let $\varphi = (C_0, \dots, C_{m-1})$ be a CNF formula over $n$ Boolean variables $X = \{x_0, \dots, x_{n-1}\}$ (with $n, m \le |\varphi|$), and let $\Phi$ be a `DRAT` refutation of $\varphi$. Let $\Psi$ be an `LRAT` expansion of $\Phi$ consisting of $M$ timeline clauses $(C_0, \dots, C_{M-1})$ (where $C_{M-1} = \bot$), death timestamps $d(u) \in \{u+1, \dots, M\}$, $R_{\mathrm{rat}}$ active `RAT`-partner checks, and $T_{\mathrm{res}}$ binary resolution/weakening chain steps across all `RUP` and `RAT` tasks, with $T := M + R_{\mathrm{rat}} + T_{\mathrm{res}} = O(|\Psi|_{\mathrm{LRAT}}) \le \mathrm{poly}(|\Phi|_{\mathrm{DRAT}})$ and expanded literal size $S_{\mathrm{exp}} := \sum_{u=0}^{M-1} |C_u| + \sum_{z=0}^{T_{\mathrm{res}}-1} |C^{\mathrm{chain}}_z| + \sum_{t=0}^{R_{\mathrm{rat}}-1}(|C_{\mathrm{step}(t)}| + |C_{\mathrm{partner}(t)}|) \le O(n \cdot T)$.

Over any prime field $\mathbb{F}_p$ with $p > \max(8 M^2 + 4 T,\; 4 n)$, there exists a multi-prover interactive certification protocol $\mathrm{DRATCertify}$ (one prover + one memoryless multilinear oracle $\omega$, equivalently two provers in `sec:mip`) such that:
1. **Verifier Complexity:** The verifier runs in **$O(|\varphi| + n^2 + (\log T)^2)$** time and exchanges $O(|\varphi| + n^2 + (\log T)^2)$ field elements (still $\mathrm{poly}(|\varphi|, \log T)$ and exponentially faster than $\Omega(T)$ `DRAT` verification whenever $T \gg n^2 + (\log T)^2$).
2. **Prover Complexity:** The honest prover runs in **$O(S_{\mathrm{exp}} \log M + T \log M) = \widetilde{O}(S_{\mathrm{exp}}) = \widetilde{O}(n \cdot T) \subseteq \mathrm{poly}(|\Phi|_{\mathrm{DRAT}})$** time.
3. **Completeness ($1$):** Every valid `DRAT` refutation $\Phi$ of $\varphi$ is accepted with probability $1$.
4. **Soundness:** Following `2611.14783v2` `thm:main:formal`, if $\varphi$ is satisfiable:
   - First, the multilinearity test (`fact:multilinearity-test`) rejects any oracle deviating significantly from multilinear polynomials with probability $\ge 1/2$ (amplifiable to $1 - 2^{-\kappa}$ by repeating the verifier $\kappa$ times in $O(\kappa(|\varphi| + n^2 + (\log T)^2))$ time).
   - Conditioned on passing the multilinearity test (or against any multilinear oracle), the EAC zero test accepts with probability at most $\frac{\mathrm{poly}(|\varphi|, n, \log T)}{p} \ll 2^{-40}$ (for $p = 2^{61} - 1$ or $\mathrm{poly}(n, M, T)$).

---

## 1. Preliminaries & Trace Representation

Following `arXiv:2611.14783v2` §2.2 (`L563–578`):
- Literals $\mathrm{Lit}(X) = \{x_0, \neg x_0, \dots, x_{n-1}, \neg x_{n-1}\}$ are indexed by $\lambda \in \{0, \dots, 2n-1\}$ where $\lambda = 2r$ denotes $x_r$, $\lambda = 2r + 1$ denotes $\neg x_r$, and $\overline{\lambda} = \lambda \oplus 1$ flips polarity ($l_0 \mapsto 1 - l_0$).
- Arithmetization: $\mathrm{Arith}\{x_r\} := 1 - x_r$, $\mathrm{Arith}\{\neg x_r\} := x_r$, and $\mathrm{Arith}\{C\} := 1 - \prod_{\lambda \in C} \mathrm{Arith}\{\lambda\} \in \mathrm{ML}[X]$. Thus on $\mathbb{B}^X = \{0,1\}^X$, $\mathrm{Arith}\{C\}(\alpha) = 1 \iff \alpha \models C$.
- Any `DRAT` proof $\Phi$ compiles (via unit propagation / `drat-trim`) to a timeline of $M$ clauses $C_0, \dots, C_{M-1}$ ($C_0,\dots,C_{m-1} = \varphi$, $C_{M-1} = \bot$), where each clause $u$ has birth time $u$ and deletion timestamp $d(u) \in \{u+1, \dots, M\}$ ($d(u) = M$ if never deleted). Immediately before step $i \in \{m, \dots, M-1\}$, the active database is:
  $$
  \mathcal{F}_i \;:=\; \{ u \in \{0, \dots, M-1\} \mid u < i < d(u) \}.
  $$
  Crucially, for every $i \in \{m, \dots, M-1\}$:
  $$
  \mathcal{F}_m \subseteq \{0, \dots, m-1\} = \varphi, \qquad \mathcal{F}_{i+1} \subseteq \mathcal{F}_i \cup \{i\},
  $$
  because $u < i+1 < d(u)$ implies either $u = i$ or $u < i < d(u)$. Hence deletions only shrink $\mathcal{F}_i$, so even arbitrary deletion timestamps $d(u)$ can never break soundness (while honest $d(u)$ preserves completeness).

In Round 0, the prover sends the integer parameters $(M, R_{\mathrm{rat}}, T_{\mathrm{res}})$ with $m < M$, $T = M + R_{\mathrm{rat}} + T_{\mathrm{res}}$, and $|Y| = \lceil \log_2(M+1) \rceil$, $|R| = \lceil \log_2 n \rceil$, $|L| = |R| + 1 = \lceil \log_2(2n) \rceil$, $|W| = \lceil \log_2(\max(2, R_{\mathrm{rat}})) \rceil \ge 1$, $|Z| = \lceil \log_2(\max(2, T_{\mathrm{res}})) \rceil \ge 1$, and shared antecedent index width $K_{\mathrm{ant}} := \max(|Y|, |Z|)$ (`A_1, A_2 \in \{0,1\}^{K_{\mathrm{ant}}}`). The verifier checks $m < M < 2^{|Y|}$, $R_{\mathrm{rat}} \le 2^{|W|}$, $T_{\mathrm{res}} \le 2^{|Z|}$ (with $[A < 2^k] \equiv 1$ and $[2^k \le A] \equiv 0$ when a bound equals $2^k$), and **$p > \max(8 M^2 + 4 T,\; 4 n)$** in $O(\log T)$ time. Note that $|Y| = \lceil \log_2(M+1) \rceil \le \lfloor \log_2 M \rfloor + 1$ gives $2^{|Y|} \le 2M$ and **$2^{2|Y|} \le 4 M^2 < p/2$**, $2^{K_{\mathrm{ant}}} \le \max(2M, 2\max(1, T_{\mathrm{res}})) \le 2T < p/2$, and $|L| = \lceil \log_2(2n) \rceil \implies$ **$2^{|L|} < 4 n < p$**, eliminating all modular wraparounds.

---

## 2. Oracle Functions & `EAC` Gadgets (`DRATCertify`)

Using the exact multilinear oracle model (`sec:mip` + `thm:eacertify`), the oracle $\omega$ provides multilinear polynomials over $\mathbb{F}_p$ encoding:
1. **Clause timeline (`Y`-indexed):**
   - $p(X, Y) \in \mathrm{ML}[X, Y]$: clause polynomials $p_u(X) = \mathrm{Arith}\{C_u\}$ ($0 \le u < M$).
   - $\mathrm{pos}(Y, R), \mathrm{neg}(Y, R) \in \mathrm{ML}[Y, R]$ and $\mathrm{lit}(Y, L) \in \mathrm{ML}[Y, L]$: literal incidences.
   - $\hat{d}(Y, Y') \in \mathrm{ML}[Y, Y']$: deletion timestamps $d(u) \in \{u+1, \dots, M\}$.
   - $\widehat{\mathrm{piv}}(Y, L) \in \mathrm{ML}[Y, L]$: equal to $1$ at $(i, \overline{\ell_i})$ if step $i$ is `RAT` on pivot $\ell_i$, and $0$ everywhere for `RUP`, $i < m$, or $i \ge M$.
   - $c(Y'), s(Y') \in \mathrm{ML}[Y']$: active `RAT`-partner counts $c(i)$ and prefix offsets $s(i) = \sum_{u < i} c(u)$ ($0 \le i \le M$).
   - $\widehat{\mathrm{rupEnd}}(Y, Z) \in \mathrm{ML}[Y, Z]$: resolution endpoint $z = \mathrm{rupEnd}(i) < T_{\mathrm{res}}$ for `RUP` steps $m \le i < M$.
2. **Sorted `RAT` Task Table (`W`-indexed, guarded by $[W < R_{\mathrm{rat}}]$):**
   - $\widehat{\mathrm{step}}(W, Y)$, $\widehat{\mathrm{partner}}(W, Y')$, $\widehat{\mathrm{ratEnd}}(W, Z)$, $\mathrm{isTaut}(W)$, auxiliary linked scalars (`step_int`, `partner_int`, `s_step`, `c_step`), and a **single packed** bit-table oracle $\mathrm{slack}(W, B) \in \mathrm{ML}[W, B]$ with $|B| := \lceil \log_2(4|Y|) \rceil = O(\log \log M)$ storing $\delta$ at $B \in [0, |Y|)$, $\eta$ at $B \in [|Y|, 2|Y|)$, and $\gamma$ at $B \in [2|Y|, 4|Y|)$ (and $0$ for $B \ge 4|Y|$; active-partner inequalities use direct `[A < B]` comparators without slack bits). Define the $O(|Y|)$-term EAC projections $\mathrm{int}_{\delta}(W) := \sum_{j=0}^{|Y|-1} 2^j \mathrm{Pev}_{\mathrm{idx}(B, j)}\mathrm{slack}(W, B)$, $\mathrm{int}_{\eta}(W) := \sum_{j=0}^{|Y|-1} 2^j \mathrm{Pev}_{\mathrm{idx}(B, |Y|+j)}\mathrm{slack}(W, B)$, and $\mathrm{int}_{\gamma}(W) := \sum_{j=0}^{2|Y|-1} 2^j \mathrm{Pev}_{\mathrm{idx}(B, 2|Y|+j)}\mathrm{slack}(W, B)$.
3. **`LRAT` Resolution Chain Table (`Z`-indexed, $0 \le z < T_{\mathrm{res}}$):**
   - $p^{\mathrm{chain}}(X, Z) \in \mathrm{ML}[X, Z]$, `chainStep` $\widehat{\mathrm{cstep}}(Z, Y)$, scalar $\mathrm{cstep\_int}(Z)$, antecedent flags $\mathrm{fromTL}_1(Z), \mathrm{fromTL}_2(Z)$, pointers $\hat{a}_1(Z, A_1), \hat{a}_2(Z, A_2)$ over width $K_{\mathrm{ant}}$, and auxiliary antecedent clause polynomials $p_{A_1}(X, Z), p_{A_2}(X, Z) \in \mathrm{ML}[X, Z]$.

Using standard $\mathrm{EACertify}$ comparators (`[A < B]`, `[A < bound]`, and $[B = A + 1] := \mathrm{Succ}_k(A, B)$ of circuit size $O(\log T)$ and individual degree $1$), every `DRAT` validity requirement reduces to a constant-size collection ($|W_{\mathrm{fn}}| = O(1)$ oracle functions!) of `EAC` zero identities of **constant individual degree $\le 5$** and **total EAC circuit size $O(|\varphi| + n + (\log T)^2)$**:

### (G1) Binary, Functional, Initial, & Empty-Clause Constraints
- `GadgetBinary` on all $O(1)$ $\{0,1\}$ tables ($p, \mathrm{pos}, \mathrm{neg}, \mathrm{lit}, \hat{d}, \widehat{\mathrm{piv}}, \widehat{\mathrm{step}}, \widehat{\mathrm{partner}}, \widehat{\mathrm{rupEnd}}, \widehat{\mathrm{ratEnd}}, \mathrm{isTaut}, p^{\mathrm{chain}}, \widehat{\mathrm{cstep}}, \mathrm{fromTL}_k, \hat{a}_k, p_{A_k}$, and the single packed oracle $\mathrm{slack}(W, B)$).
- Domain-guarded `GadgetFunction` (and range bounds where noted):
  - $\hat{d}(Y, Y')$ unique over $Y' \in \{0,1\}^{|Y|}$ on $[Y < M]$.
  - $\widehat{\mathrm{step}}(W, Y)$, $\widehat{\mathrm{partner}}(W, Y')$ unique on $[W < R_{\mathrm{rat}}]$.
  - $\widehat{\mathrm{rupEnd}}(Y, Z)$ unique over $Z \in \{0,1\}^{|Z|}$ on $[m \le Y < M] \cdot (1 - \mathrm{isRAT}(Y))$ (dummy $0$ outside).
  - $\widehat{\mathrm{ratEnd}}(W, Z)$ unique over $Z \in \{0,1\}^{|Z|}$ on $[W < R_{\mathrm{rat}}] \cdot (1 - \mathrm{isTaut}(W))$ (dummy $0$ outside).
  - $\widehat{\mathrm{cstep}}(Z, Y)$, $\hat{a}_1(Z, A_1)$, $\hat{a}_2(Z, A_2)$ unique on $[Z < T_{\mathrm{res}}]$.
- `GadgetInitial` on $p$ for $0 \le u < m$, `GadgetEmptyClause` at $u = M - 1$ ($\mathrm{Pev}_{\mathrm{idx}(Y, M-1)} p \equiv 0$).

### (G2) Syntactic Clause Structure (`GadgetClause`) — $O(|\varphi| + n^2)$ Verifier, $O(S_{\mathrm{exp}})$ Prover
For $q(X, Y) := 1 - p(X, Y)$, letting $L = (l_0, l_1, \dots, l_{|R|})$ with $|L| = |R| + 1$:
- $\mathrm{Deg}_{Y, R}(\mathrm{pos}(Y, R) \cdot \mathrm{neg}(Y, R)) \equiv 0$,
- $\mathrm{Deg}_{Y, L}([2n \le L] \cdot \mathrm{lit}(Y, L)) \equiv 0$,
- $O(\log n)$-size literal-to-bit sync via variable renaming (`\mathrm{Pev}_{l_0:=0}` and `\mathrm{Pev}_{l_0:=1}` identifying $(l_1,\dots,l_{|R|})$ with $R$):
  $$\mathrm{Deg}_{Y, R}\bigl(\mathrm{lit}(Y, 0 \| R) - \mathrm{pos}(Y, R)\bigr) \equiv 0, \qquad \mathrm{Deg}_{Y, R}\bigl(\mathrm{lit}(Y, 1 \| R) - \mathrm{neg}(Y, R)\bigr) \equiv 0,$$
- and clause multilinearity (already multilinear in $X$, no outer $\mathrm{Deg}_X$ needed):
$$
\mathrm{Deg}_{R, Y} \left( [Y < M] \sum_{r=0}^{n-1} \chi_{R, r} \Big[ (1 - \mathrm{pos} - \mathrm{neg})(\mathrm{Pev}_{x_r:=1} q - \mathrm{Pev}_{x_r:=0} q) + \mathrm{pos} \cdot \mathrm{Pev}_{x_r:=1} q + \mathrm{neg} \cdot \mathrm{Pev}_{x_r:=0} q \Big] \right) \equiv 0.
$$
By induction on $n$, any binary $p_u = 1 - q_u$ satisfying these identities has either $q_u \equiv 0$ ($p_u \equiv 1$, tautology) or $p_u = \mathrm{Arith}\{C_u\}$ where $C_u = \{x_r : \mathrm{pos}(u, r)=1\} \cup \{\neg x_r : \mathrm{neg}(u, r)=1\}$ (with $\mathrm{lit}(u, \cdot)$ uniquely determined whenever $p_u \not\equiv 1$). For any $r \notin \mathrm{vars}(C_u)$, $\mathrm{pos}(u,r) = \mathrm{neg}(u,r) = 0$ and $\mathrm{Pev}_{x_r:=1} q_u - \mathrm{Pev}_{x_r:=0} q_u \equiv 0$, so only the $L_{\mathrm{tot}} = \sum_u |C_u|$ nonzero variable-clause incidences contribute, giving $O(n + L_{\mathrm{tot}}) \le O(S_{\mathrm{exp}})$ prover time.

### (G3) Deletions & Pivot Validity (`GadgetRegressive` & `GadgetPivot`)
- Deletions: $\mathrm{Deg}_{Y, Y'}([Y < M]\hat{d}(Y, Y') \cdot ([Y' \le Y] + [M < Y'])) \equiv 0$ enforces $u < d(u) \le M$ for all $u < M$.
- Pivots: Let $\mathrm{isRAT}(Y) := 2^{|L|} \mathrm{Pev}_{\sigma_{2^{-1}}^L} \mathrm{Deg}_L(\widehat{\mathrm{piv}}(Y, L))$ (linear in $Y$; since $2^{|L|} < 4n < p$, no mod-$p$ sum wraparound can occur). Enforce $\mathrm{GadgetBinary}(\mathrm{isRAT})$, **both** lower and upper timeline bounds $\mathrm{Deg}_Y(([Y < m] + [M \le Y]) \cdot \mathrm{isRAT}(Y)) \equiv 0$, $\mathrm{Deg}_{Y, L}(\widehat{\mathrm{piv}}(Y, L) \cdot [2n \le L]) \equiv 0$, and pivot membership $\ell_i \in C_i$ via $\mathrm{lit}_{\mathrm{flip}}(Y, L) := (1 - l_0)\,\mathrm{Pev}_{l_0:=1}\mathrm{lit}(Y, L) + l_0\,\mathrm{Pev}_{l_0:=0}\mathrm{lit}(Y, L)$:
  $$
  \mathrm{Deg}_{Y, L}\Big( [m \le Y < M]\, \widehat{\mathrm{piv}}(Y, L) \cdot \big(1 - \mathrm{lit}_{\mathrm{flip}}(Y, L)\big) \Big) \equiv 0.
  $$

### (G4) Exact Deterministic `RAT`-Partner Count & Prefix Partition (`GadgetCount` & `GadgetOffset`)
Using a dedicated $|Y|$-bit timestamp register $Y''$ (distinct from the chain register $Z$), guard both $[Y < M]$ and $[Y' < M]$ inside the count so no out-of-bounds indices $Y, Y' \ge M$ can ever contribute or steal pigeonhole slots:
$$
\mathrm{Deg}_{Y'}\left( c(Y') - [Y' < M]\, 2^{2|Y|+|L|} \mathrm{Pev}_{\sigma_{2^{-1}}^{Y,Y'',L}} \mathrm{Deg}_{Y,Y'',L}\Big( [Y < M] \cdot [Y < Y'] \cdot \hat{d}(Y, Y'') \cdot [Y' < Y''] \cdot \mathrm{lit}(Y, L) \cdot \widehat{\mathrm{piv}}(Y', L) \Big) \right) \equiv 0.
$$
For every $i \in \{0,\dots,M-1\}$, this forces $c(i) = |\mathcal{A}_i|$ in $\mathbb{Z}$ ($0 \le c(i) \le M$), where $\mathcal{A}_i := \{ j \in \mathcal{F}_i \mid \overline{\ell_i} \in C_j \}$ if $\mathrm{isRAT}(i) = 1$ and $\mathcal{A}_i = \emptyset$ otherwise, and forces $c(i) = 0$ for all $i \ge M$.
Next enforce $s(0) = 0$, $s(M) = R_{\mathrm{rat}}$, and:
$$
\mathrm{Deg}_{Y, Y'}\Big( [Y < M] \cdot \mathrm{Succ}_{|Y|}(Y, Y') \cdot \big(s(Y') - s(Y) - c(Y)\big) \Big) \equiv 0.
$$
Since $c(i) \ge 0$ and $\sum_{i < M} c(i) = R_{\mathrm{rat}} \le M^2 < p/8$, there is zero modular wraparound in $\mathbb{F}_p$: $s(i) \in [0, R_{\mathrm{rat}}]$ in $\mathbb{Z}$ and the intervals $I_i := [s(i), s(i) + c(i))$ ($m \le i < M$) partition $\{0, \dots, R_{\mathrm{rat}}-1\}$.

### (G5) `RAT` Task Table Bijection (`GadgetTaskTable`)
Guarded by $[W < R_{\mathrm{rat}}]$, first enforce in-bounds clause indices:
- $\mathrm{Deg}_{W, Y}([W < R_{\mathrm{rat}}]\,\widehat{\mathrm{step}}(W, Y)\,[M \le Y]) \equiv 0$ and $\mathrm{Deg}_{W, Y'}([W < R_{\mathrm{rat}}]\,\widehat{\mathrm{partner}}(W, Y')\,[M \le Y']) \equiv 0$.
- Scalar links (reducing $Y, Y'$ before $W$): $\mathrm{Deg}_{W, Y}([W < R_{\mathrm{rat}}] \widehat{\mathrm{step}}(W, Y)(\mathrm{step\_int}(W) - \mathrm{int}(Y))) \equiv 0$, $\mathrm{Deg}_{W, Y}([W < R_{\mathrm{rat}}] \widehat{\mathrm{step}}(W, Y)(s_{\mathrm{step}}(W) - s(Y))) \equiv 0$, $\mathrm{Deg}_{W, Y}([W < R_{\mathrm{rat}}] \widehat{\mathrm{step}}(W, Y)(c_{\mathrm{step}}(W) - c(Y))) \equiv 0$, and $\mathrm{Deg}_{W, Y'}([W < R_{\mathrm{rat}}] \widehat{\mathrm{partner}}(W, Y')(\mathrm{partner\_int}(W) - \mathrm{int}(Y'))) \equiv 0$.
Then enforce:
1. **Slice bounds** via $|Y|$-bit nonnegative packed slacks $\mathrm{int}_{\delta}(W), \mathrm{int}_{\eta}(W) \in [0, 2^{|Y|}-1]$:
   $\mathrm{Deg}_W([W < R_{\mathrm{rat}}](\mathrm{int}(W) - s_{\mathrm{step}}(W) - \mathrm{int}_{\delta}(W))) \equiv 0$ and $\mathrm{Deg}_W([W < R_{\mathrm{rat}}](c_{\mathrm{step}}(W) - 1 - \mathrm{int}_{\delta}(W) - \mathrm{int}_{\eta}(W))) \equiv 0$ (since $2^{|Y|} + R_{\mathrm{rat}} \le 2M + M^2 < p/2$, equality mod $p$ forces $s(\mathrm{step}(t)) \le t < s(\mathrm{step}(t)) + c(\mathrm{step}(t))$ in $\mathbb{Z}$, hence $t \in I_{\mathrm{step}(t)}$).
2. **Strict lexicographic order** on $\mathrm{key}(W) := M \cdot \mathrm{step\_int}(W) + \mathrm{partner\_int}(W)$ via $\mathrm{Succ}_{|W|}(W, W')$ and $2|Y|$-bit packed slack $\mathrm{int}_{\gamma}(W) \in [0, 2^{2|Y|}-1]$:
   $\mathrm{Deg}_{W, W'}([W' < R_{\mathrm{rat}}] \mathrm{Succ}_{|W|}(W, W')(\mathrm{key}(W') - \mathrm{key}(W) - 1 - \mathrm{int}_{\gamma}(W))) \equiv 0$ (since $2^{2|Y|} \le 4M^2 < p/2$, this forces $\mathrm{key}(t) < \mathrm{key}(t+1)$ in $\mathbb{Z}$ and $\mathrm{partner}(t) < \mathrm{partner}(t+1)$ whenever $\mathrm{step}(t) = \mathrm{step}(t+1)$).
3. **Active partner validity** (via direct `[A < B]` comparators, individual degree $\le 3$ in $W$, reducing $Y, Y', Y'', L$ before $W$):
   - $\mathrm{Deg}_{W, Y, Y'}([W < R_{\mathrm{rat}}]\,\widehat{\mathrm{step}}(W, Y)\,\widehat{\mathrm{partner}}(W, Y')\,[Y \le Y']) \equiv 0$ (forces $\mathrm{partner}(t) < \mathrm{step}(t)$),
   - $\mathrm{Deg}_{W, Y, Y', Y''}([W < R_{\mathrm{rat}}]\,\widehat{\mathrm{step}}(W, Y)\,\widehat{\mathrm{partner}}(W, Y')\,\hat{d}(Y', Y'')\,[Y'' \le Y]) \equiv 0$ (forces $\mathrm{step}(t) < d(\mathrm{partner}(t))$),
   - $\mathrm{Deg}_{W, Y}([W < R_{\mathrm{rat}}]\widehat{\mathrm{step}}(W, Y)(1 - \mathrm{isRAT}(Y))) \equiv 0$, and:
   $$
   \mathrm{Deg}_{W, Y, Y', L}\Big( [W < R_{\mathrm{rat}}] \cdot \widehat{\mathrm{step}}(W, Y) \cdot \widehat{\mathrm{partner}}(W, Y') \cdot \widehat{\mathrm{piv}}(Y, L) \cdot (1 - \mathrm{lit}(Y', L)) \Big) \equiv 0.
   $$

**Pigeonhole Bijection Lemma:** Since $c(i) = 0$ outside $m \le i < M$ and $\mathrm{step}(t) \in [m, M-1]$ for all $t \in [0, R_{\mathrm{rat}})$, the intervals $I_i$ ($m \le i < M$) partition $\{0, \dots, R_{\mathrm{rat}}-1\}$ with $|I_i| = c(i) = |\mathcal{A}_i|$, every $t \in I_i$ satisfies $\mathrm{step}(t) = i$, and $t \mapsto \mathrm{partner}(t)$ maps $I_i$ strictly increasingly (injectively) into $\mathcal{A}_i \subseteq \{0, \dots, M-1\}$. Hence $t \mapsto \mathrm{partner}(t)$ is a **bijection** $I_i \xrightarrow{\sim} \mathcal{A}_i$ for every `RAT` step $i \in \{m, \dots, M-1\}$.

### (G6) `LRAT` Resolution Chains & Resolvent Implication (`GadgetChainValid`, `GadgetTaskEnds`)
Guarded by $[Z < T_{\mathrm{res}}]$ and wrapped in `Deg` (reducing $Y, Y'', A$ before $Z$):
- Link `cstep_int(Z)` via $\mathrm{Deg}_{Z, Y}([Z < T_{\mathrm{res}}]\widehat{\mathrm{cstep}}(Z, Y)(\mathrm{cstep\_int}(Z) - \mathrm{int}(Y))) \equiv 0$, and enforce $m \le \mathrm{chainStep}(z) < M$ via $\mathrm{Deg}_{Z, Y}([Z < T_{\mathrm{res}}]\widehat{\mathrm{cstep}}(Z, Y)([Y < m] + [M \le Y])) \equiv 0$.
- For each antecedent $k \in \{1, 2\}$ with pointer $\hat{a}_k(Z, A) \in \mathrm{ML}[Z, A]$ over shared width $K_{\mathrm{ant}} = \max(|Y|, |Z|)$ (denoting $A_Y := A|_{0..|Y|-1}, A_Z := A|_{0..|Z|-1}$, and excess high bits $A_{\mathrm{hi}, Y}, A_{\mathrm{hi}, Z}$):
  - If $\mathrm{fromTL}_k(z) = 1$: check high bits zero, $A_Y < M$, and active interval $a_k(z) < \mathrm{chainStep}(z) < d(a_k(z))$ via **four separate** `Deg` sums (degree $\le 4$ in $Z$, $\le 2$ in $Y, Y'', A$; zero multi-term summing):
    $$\mathrm{Deg}_{Z, A}\bigl([Z < T_{\mathrm{res}}]\,\mathrm{fromTL}_k(Z)\,\hat{a}_k(Z, A)\,\mathrm{int}(A_{\mathrm{hi}, Y})\bigr) \equiv 0,$$
    $$\mathrm{Deg}_{Z, A}\bigl([Z < T_{\mathrm{res}}]\,\mathrm{fromTL}_k(Z)\,\hat{a}_k(Z, A)\,[M \le A_Y]\bigr) \equiv 0,$$
    $$\mathrm{Deg}_{Z, Y, A}\bigl([Z < T_{\mathrm{res}}]\,\mathrm{fromTL}_k(Z)\,\widehat{\mathrm{cstep}}(Z, Y)\,\hat{a}_k(Z, A)\,[Y \le A_Y]\bigr) \equiv 0,$$
    $$\mathrm{Deg}_{Z, Y, Y'', A}\bigl([Z < T_{\mathrm{res}}]\,\mathrm{fromTL}_k(Z)\,\widehat{\mathrm{cstep}}(Z, Y)\,\hat{a}_k(Z, A)\,\hat{d}(A_Y, Y'')\,[Y'' \le Y]\bigr) \equiv 0.$$
  - If $\mathrm{fromTL}_k(z) = 0$: check high bits zero, $A_Z < Z$, and same step via **three separate** `Deg_{Z, A}` sums (degree $\le 4$ in $Z$, $\le 2$ in $A$; no squaring or summing, preventing mod-$p$ quadratic-residue cancellation):
    $$\mathrm{Deg}_{Z, A}\bigl([Z < T_{\mathrm{res}}](1-\mathrm{fromTL}_k(Z))\hat{a}_k(Z, A)\,\mathrm{int}(A_{\mathrm{hi}, Z})\bigr) \equiv 0,$$
    $$\mathrm{Deg}_{Z, A}\bigl([Z < T_{\mathrm{res}}](1-\mathrm{fromTL}_k(Z))\hat{a}_k(Z, A)\,[Z \le A_Z]\bigr) \equiv 0,$$
    $$\mathrm{Deg}_{Z, A}\bigl([Z < T_{\mathrm{res}}](1-\mathrm{fromTL}_k(Z))\hat{a}_k(Z, A)\,(\mathrm{cstep\_int}(Z) - \mathrm{cstep\_int}(A_Z))\bigr) \equiv 0.$$
- Link the antecedent clause oracle $p_{A_k}(X, Z) \in \mathrm{ML}[X, Z]$ (already multilinear in $X$, no `Deg_X` needed):
  $$
  \mathrm{Deg}_{Z, A}\Big( [Z < T_{\mathrm{res}}]\, \hat{a}_k(Z, A) \big[ \mathrm{fromTL}_k(Z)\big(p_{A_k}(X, Z) - p(X, A_Y)\big) + (1 - \mathrm{fromTL}_k(Z))\big(p_{A_k}(X, Z) - p^{\mathrm{chain}}(X, A_Z)\big) \big] \Big) \equiv 0.
  $$
- Resolution soundness: $\mathrm{Deg}_X \mathrm{Deg}_Z([Z < T_{\mathrm{res}}] \cdot p_{A_1}(X, Z) \cdot p_{A_2}(X, Z) \cdot (1 - p^{\mathrm{chain}}(X, Z))) \equiv 0$ (degree $4$ in $Z$).
- Task endpoints (explicitly enforcing **`Z < T_{res}`** on both `rupEnd` and `ratEnd` via separate non-cancelling `Deg` identities):
  - For every `RUP` step $i \in \{m, \dots, M-1\}$ (`isRAT(i) = 0`): enforce $z < T_{\mathrm{res}}$ and $\mathrm{chainStep}(z) = i$ via two separate `Deg_{Y, Z}` identities:
    $$\mathrm{Deg}_{Y, Z}\bigl([m \le Y < M](1 - \mathrm{isRAT}(Y))\widehat{\mathrm{rupEnd}}(Y, Z)[T_{\mathrm{res}} \le Z]\bigr) \equiv 0,$$
    $$\mathrm{Deg}_{Y, Z}\bigl([m \le Y < M](1 - \mathrm{isRAT}(Y))\widehat{\mathrm{rupEnd}}(Y, Z)(\mathrm{int}(Y) - \mathrm{cstep\_int}(Z))\bigr) \equiv 0,$$
    and soundness:
    $$\mathrm{Deg}_X\mathrm{Deg}_{Y, Z}\bigl((1 - \mathrm{isRAT}(Y)) [m \le Y < M] \widehat{\mathrm{rupEnd}}(Y, Z) p^{\mathrm{chain}}(X, Z) (1 - p(X, Y))\bigr) \equiv 0.$$
  - For every `RAT` task $t \in \{0, \dots, R_{\mathrm{rat}}-1\}$ ($i = \mathrm{step}(t)$, $j = \mathrm{partner}(t)$), set $q = 1 - p$. Since $\lambda = 2r$ represents $x_r$ and $\lambda = 2r + 1$ represents $\neg x_r$, $\sum_{r=0}^{n-1}(\chi_{L,2r} \mathrm{Pev}_{x_r:=0} q + \chi_{L,2r+1} \mathrm{Pev}_{x_r:=1} q)$ equals $\mathrm{Pev}_{\overline{\ell(\lambda)}:=\mathrm{TRUE}}\, q$ (equivalently $\mathrm{Pev}_{\ell(\lambda):=\mathrm{FALSE}}\, q$). Because $\widehat{\mathrm{piv}}(i, \lambda) = 1$ at $\lambda = \overline{\ell_i}$, $\overline{\ell(\lambda)} = \ell_i$, evaluating $(1 - p_j)|_{\ell_i:=\mathrm{TRUE}}$. Enforce $z < T_{\mathrm{res}}$ and $(1 - \mathrm{isTaut}(t)) \implies \mathrm{chainStep}(\mathrm{ratEnd}(t)) = i$ via two `Deg_{W, Z}` identities:
    $$\mathrm{Deg}_{W, Z}\bigl([W < R_{\mathrm{rat}}](1 - \mathrm{isTaut}(W))\widehat{\mathrm{ratEnd}}(W, Z)[T_{\mathrm{res}} \le Z]\bigr) \equiv 0,$$
    $$\mathrm{Deg}_{W, Z}\bigl([W < R_{\mathrm{rat}}](1 - \mathrm{isTaut}(W))\widehat{\mathrm{ratEnd}}(W, Z)(\mathrm{step\_int}(W) - \mathrm{cstep\_int}(Z))\bigr) \equiv 0,$$
    and (reducing $Y, Y', Z, L$ before $W$, individual degree $5$ in $W$, $\le 4$ in $Z$, $\le 3$ elsewhere):
    $$
    \mathrm{Deg}_X \mathrm{Deg}_{W, Y, Y', Z, L} \Big( [W < R_{\mathrm{rat}}] \widehat{\mathrm{step}}(W, Y)\widehat{\mathrm{partner}}(W, Y')\widehat{\mathrm{piv}}(Y, L) \big(\mathrm{isTaut}(W) + (1 - \mathrm{isTaut}(W))\widehat{\mathrm{ratEnd}}(W, Z) p^{\mathrm{chain}}(X, Z)\big) (1 - p(X, Y)) \sum_{\lambda=0}^{2n-1} \chi_{L, \lambda} \mathrm{Pev}_{\overline{\ell(\lambda)}:=\mathrm{TRUE}}(1 - p(X, Y')) \Big) \equiv 0.
    $$

---

## 3. Completeness, Soundness, and Complexity Proofs

1. **Completeness ($1$):** Given any valid `DRAT` refutation $\Phi$ of $\varphi$, running unit propagation produces the `LRAT` timeline $(C_u, d(u))$, sorted active `RAT` partner pairs $(i, j)$ ($0 \le j < i < M$), and binary resolution/weakening chains for each `RUP` clause and non-tautological `RAT` resolvent $C_i \cup (C_j \setminus \{\overline{\ell_i}\})$ (padded with dummy $0$ on `rupEnd`/`ratEnd` outside their domain guards, and $c(i)=0$ for $i \ge M$). Because every identity is wrapped in `Deg` over the appropriate domain guards, all polynomial identities vanish identically on $\mathbb{B}^*$ and hence in $\mathbb{F}_p[\dots]$, so $\Pr[\text{accept}] = 1$.

2. **Soundness:** By `2611.14783v2` `thm:main:formal`, if a pair of provers causes the verifier to accept with probability $> 1/2 + \varepsilon_{\mathrm{zero}}$ (or $> 2^{-\kappa} + \varepsilon_{\mathrm{zero}}$ with $\kappa$ repetitions of `fact:multilinearity-test`, where $\varepsilon_{\mathrm{zero}} \le \frac{\mathrm{poly}(|\varphi|, n, \log T)}{p}$ by Schwartz–Zippel + `thm:eacertify`), then the oracle passes both the multilinearity test and all EAC zero checks (G1)–(G6) identically for a multilinear interpretation $\omega$:
   - By `[T_{res} <= Z]` vanishing in (G6), every `rupEnd(i)` and active `ratEnd(t)` strictly satisfies $z < T_{\mathrm{res}}$. For each $z < T_{\mathrm{res}}$, the separate `(G6)` identities enforce (since $2^{K_{\mathrm{ant}}} \le 2T < p/2$, preventing any mod-$p$ wraparound or cancellation) that each antecedent has $A_{\mathrm{hi}, Y} = 0$ and $A_Y \in \mathcal{F}_{\mathrm{chainStep}(z)}$ when $\mathrm{fromTL}_k(z) = 1$, and $A_{\mathrm{hi}, Z} = 0$, $0 \le A_Z < z < T_{\mathrm{res}}$, and $\mathrm{chainStep}(A_Z) = \mathrm{chainStep}(z)$ when $\mathrm{fromTL}_k(z) = 0$. By strong induction on $z < T_{\mathrm{res}}$, if $\alpha \models \mathcal{F}_{\mathrm{chainStep}(z)}$, then $p_{A_1}(z)(\alpha) = p_{A_2}(z)(\alpha) = 1$, whence $p^{\mathrm{chain}}_z(\alpha) = 1$.
   - By `[M <= Y]` vanishing in `(G3)`–`(G5)`, every `isRAT(i)=1`, `step(t)`, and `partner(t)` lies strictly in $[0, M-1]$, giving the exact Pigeonhole Bijection $I_i \xrightarrow{\sim} \mathcal{A}_i$ for all $m \le i < M$.
   - Suppose $\varphi$ is satisfiable. Then $\mathcal{F}_m \subseteq \varphi$ is satisfiable. Assume inductively $\alpha \models \mathcal{F}_i$ ($m \le i < M$):
     - If $\mathrm{isRAT}(i) = 0$: $z = \mathrm{rupEnd}(i) < T_{\mathrm{res}}$ has $\mathrm{chainStep}(z) = i$, so $p^{\mathrm{chain}}_z(\alpha) = 1$ and $p^{\mathrm{chain}}_z(1 - p_i) \equiv 0$, forcing $p_i(\alpha) = 1$, hence $\alpha \models \mathcal{F}_i \cup \{p_i\} \supseteq \mathcal{F}_{i+1}$.
     - If $\mathrm{isRAT}(i) = 1$ with pivot $\ell_i$ (variable $x_k$, $\widehat{\mathrm{piv}}(i, \overline{\ell_i}) = 1$): if $p_i(\alpha) = 1$, done. If $p_i(\alpha) = 0$, set $\alpha' := \alpha[\mathrm{TRUE}(\ell_i) / x_k]$. Since $p_i(\alpha) = 0$, $p_i \not\equiv 1$, so by (G2)–(G3) $p_i = \mathrm{Arith}\{C_i\}$ with $\ell_i \in C_i$, whence $p_i(\alpha') = 1$. For any $j \in \mathcal{F}_i$:
       - If $\mathrm{lit}(j, \overline{\ell_i}) = 0$: by (G2), $p_j$ is either $\equiv 1$ or $\mathrm{Arith}\{C_j\}$ with $\overline{\ell_i} \notin C_j$, so $p_j$ is monotone in $\ell_i$ and $p_j(\alpha') \ge p_j(\alpha) = 1$.
       - If $\mathrm{lit}(j, \overline{\ell_i}) = 1$: then $j \in \mathcal{A}_i$, so by the Pigeonhole Bijection Lemma there is $t \in I_i$ with $\mathrm{step}(t) = i, \mathrm{partner}(t) = j$. Either $\mathrm{isTaut}(t) = 1$, or $z = \mathrm{ratEnd}(t) < T_{\mathrm{res}}$ has $\mathrm{chainStep}(z) = i$ and $p^{\mathrm{chain}}_z(\alpha) = 1$. Evaluating (G6) at $\lambda = \overline{\ell_i}$ gives $(1 - p_i(\alpha))(\mathrm{Pev}_{\ell_i:=\mathrm{TRUE}}(1 - p_j))(\alpha) = 0$; since $p_i(\alpha) = 0$, $p_j(\alpha') = (\mathrm{Pev}_{\ell_i:=\mathrm{TRUE}}\, p_j)(\alpha) = 1$.
       Hence $\alpha' \models \mathcal{F}_i \cup \{p_i\} \supseteq \mathcal{F}_{i+1}$.
   - Inducting to $i = M-1$ gives $\alpha \models p_{M-1}$, contradicting `GadgetEmptyClause` ($p_{M-1} \equiv 0$). Therefore $\varphi$ is unsatisfiable.

3. **Runtime Bounds:**
   - **Verifier:** Under `2611.14783v2` `alg:verifier`, `alg:unify-claims`, and `fact:multilinearity-test`: (i) `GadgetInitial` takes $O(|\varphi|)$ time; (ii) `(G2)` clause multilinearity and `(G6)` `RAT` endpoint each generate $2n$ claims on $p(X, \cdot)$ differing across all $n$ variables in $X$, taking $O(n^2)$ time and communication via `UnifyClaims` (while `(G2)` literal sync uses $O(\log n)$ variable renaming); (iii) because all $4|Y|$ slack bits are packed into the **single** oracle $\mathrm{slack}(W, B)$, the total oracle-function count is exactly $|W_{\mathrm{fn}}| = 27 = O(1)$ (9 timeline, 9 `RAT`-task including `slack`, 9 chain), so `fact:multilinearity-test` runs with $\varepsilon = \frac{1}{4|W_{\mathrm{fn}}|} = \frac{1}{108} = \Theta(1)$ (under the standard field-size condition $p > 16 \max_f |V_f| / \varepsilon = O(n + \log T)$, satisfied by $p = 2^{61}-1$ or sufficiently large $p = \Omega(M^2 + T + n)$) in $O(n + \log T)$ queries/time, `GadgetBinary(slack)` is a single size-$O(\log T)$ EAC, the `int_\delta`/`int_\eta`/`int_\gamma` projections use $O(|Y|\log\log M) \ll O((\log T)^2)$ `Pev` nodes, and `UnifyClaims` on the $4|Y| + O(1)$ claims of $\mathrm{slack}(W, B)$ across $|W| + |B| = O(\log T)$ variables takes $O(|Y| \log T) = O((\log T)^2)$ time. All gadgets have constant individual degree $\le 5$, so total verifier runtime and communication are **$O(|\varphi| + n^2 + (\log T)^2)$**.
   - **Prover:**
     - On `(G4)`, we evaluate the $|Y| = O(\log M)$ levels of `Deg_{Y'}` via a **block sweep-line DP**: at each level $b \in \{0, \dots, |Y|-1\}$ fixing the top $b$ bits of $Y'$, each active literal incidence $(u, \lambda)$ ($\lambda \in C_u$) is active on the timestamp interval $[u+1, d(u)-1]$; maintaining prefix sweep-line accumulators (`+val` at $u+1$, `-val` at $d(u)$) indexed by $\lambda \in \{0, \dots, 2n-1\}$ across $0 \le i < M$ coupled with sparse $\widehat{\mathrm{piv}}(i, \lambda)$ reads costs $O(L_{\mathrm{tot}} + M)$ operations per level, or **$O(L_{\mathrm{tot}} \log M + M \log M) \subseteq O(S_{\mathrm{exp}} \log M)$** total prover time.
     - On `(G5)`/`(G6)`, reducing $Y, Y', Y'', L, A$ before $W$ and $Z$ reduces every table lookup to $O(R_{\mathrm{rat}} + T_{\mathrm{res}} + M)$ sparse terms (`lem:y-index:product:efficient`), the single packed oracle $\mathrm{slack}(W, B)$ has size $O(R_{\mathrm{rat}} \log M) \le O(T \log M)$ nonzeros, and all `Deg_X` calls satisfy `lem:y-index:degree-reduction-x:optimized` (`2611.14783v2` `L2336`; $\le 1$ pivot variable $x^\ast_z$ in (G6) chains, $0$ exceptions in (G6) task ends), running in $O(S_{\mathrm{exp}} + T \log M)$ time.
     - Combining gives total prover runtime **$O(S_{\mathrm{exp}} \log M + T \log M) = \widetilde{O}(S_{\mathrm{exp}}) = \widetilde{O}(n \cdot T) \subseteq \mathrm{poly}(|\Phi|_{\mathrm{DRAT}})$**.

---

## 4. Exact Verification Prototype (`verify.py`)

`targets/czerner-2611.14783-drat-mip/verify.py` implements the full multilinear oracle and verifies:
- **Exact completeness & `GF(p)` algebraic consistency** (`p = 2^61 - 1`, zero floats, including the single packed `slack(W, B)` oracle and direct `[A < B]` active-partner comparators) across three benchmarks: (1) a 4-variable `DRAT` refutation requiring deletion (`d C_8`) before a non-`RUP` `RAT` step (`C_9 = (x_0)`), (2) a pure-literal `RAT` step (`c(i)=0`) + tautological `RAT` resolvent, and (3) a pure-`RUP`-with-deletions refutation (`R_rat = 0`), plus random-point `GF(p)` checks of the `Deg`-wrapped `(G2)`–`(G6)` and `slack(W, B)` identities.
- **Exact adversarial soundness** against **12 cheating-prover attacks**: (1) missing active `RAT` partner, (2) duplicate partner, (3) non-clause `XOR` oracle trick, (4) clause resurrection on a satisfiable CNF, (5) cyclic/cross-step chain reuse, (6) false pivot $\ell_i \notin C_i$, (7) out-of-bounds `rupEnd(1) = 3 >= T_res = 3` on SAT $\varphi = (x_0)$, (8) out-of-bounds `step(0) = 9, partner(0) = 8 >= M = 8` on SAT $\varphi = (\neg x_0)$, (9) wraparound decreasing-key attack (`M=16, T=20`) rejected at Round 0 for `p = 1109 <= 8M^2 + 4T` and caught at `p = 2129 > 8M^2 + 4T`, **(10)–(11) full cheating-prover `DRATOracle` instances of the out-of-bounds `A_Z = 3 >= T_res = 3` quadratic-residue cancellation attacks on SAT $\varphi = (x_0)$ over BOTH $p = 2129$ (`M=2, r = 372`) and $p = 2^{61} - 1$ (`M=8, A_{hi,Z}=2, r = 1033321771269002680`) confirming the legacy combined L125 formula passes while the split `(G6)` identities reject both**, and **(12) full cheating-prover `DRATOracle` instance of the out-of-bounds `rupEnd(1) = 3 = T_res` linear-cancellation attack (`cstep_int(3) = 2`) confirming the legacy combined L133 formula passes while the split `(G6)` `rupEnd` identities reject it**.

Execution of `.venv/bin/python -u targets/czerner-2611.14783-drat-mip/verify.py` prints `PASS` with `AST_FLOATS: []` and `FLOAT_CALLS: []`. $\square$
