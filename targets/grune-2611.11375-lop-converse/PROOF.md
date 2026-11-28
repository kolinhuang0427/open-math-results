# Refutation of the Non-Uniform and Relativized Converse of Lemma `lem:LOP-complete-derived-NPS` for Unrestricted Non-Negative Integral Weights

## Target & Source Attribution

- **Primary source:** Christoph Grüne, James B. Orlin, Lasse Wulf, *Linear Objective Problems: A Complexity Framework for Bilevel Optimization*, `arXiv:2611.11375v1` (`cs.CC`, `cs.DM`, `math.CO`, `math.OC`, submitted 8 Nov 2026).
- **Exact locations in `arXiv:2611.11375v1`:**
  - **Section 8 (Conclusion)**, `src/conclusion.tex` L36–38:
    > *"A second question concerns the converse of `\Cref{lem:LOP-complete-derived-NPS}`: if a problem admits all non-negative integral weight functions, does `\NPS`-completeness of the derived problem imply `\LOP`-completeness? `\Cref{rem:converse-fails}` only rules this out for restricted weight classes."*
  - **Section 3.2.3 ($\LOP$-Completeness)**, `src/framework.tex` L639–677 (`lem:LOP-complete-derived-NPS`, `rem:converse-fails`, and following paragraph).
  - **Section 7.2 (Duals of Problems in $\LOP$)**, `src/regret-max.tex` L192–322 (`def:dual-lop`, `lem:dual-lop`, `lem:tse-dual`, `thm:dual-lop-complete`).
- **Companion verification script:** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/grune-2611.11375-lop-converse/verify.py) (100% exact integer/rational arithmetic, zero floats, AST-audited).

---

## Executive Summary & Explicit Scope Boundaries

Let $\Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0, \sigma)$ denote the linear objective decision problem based on an $\NPS$ problem $\Pi_0 = (\I_0, \U, \sol_0)$ with optimization sense $\sigma \in \{\min, \max\}$, admitting **all** non-negative integral weight functions $w : \U(I_0) \to \mathbb{Z}_{\ge 0}$ and **all** integral thresholds $t \in \mathbb{Z}$. Let $\Pi_\Lambda$ be the derived $\NPS$ problem (`lem:lop-to-nps`).

We establish four self-contained theorems that resolve the non-uniform and relativized versions of the open question in the **negative** (for both $\sigma = \min$ and $\sigma = \max$), identify why naive decision-level and algebraic approaches fail, and pinpoint the exact remaining uniform unrelativized barrier:

1. **Theorem 1 (Unconditional Non-Uniform $\NPS/\mathrm{poly}$ Refutation — Both $\min$ and $\max$, Zero Oracles):**
   There exists a problem $\Pi_0 \in \NPS/\mathrm{poly}$ (using polynomial-length advice $\alpha_M \in \{0,1\}^{O(M^4)}$ at total input length $M$) such that for $\Lambda = \Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0, \min)$ (and dually for $\Lambda^D = \Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0^D, \max)$):
   - $\Pi_\Lambda$ (and $\Pi_{\Lambda^D}$) lies in $\NPS/\mathrm{poly}$, is **$\NPS/\mathrm{poly}$-complete** (under $\mathsf{P}/\mathrm{poly}$ SE-reductions), and is **uniformly $\NPS$-hard** (via an explicit uniform deterministic polynomial-time SE-reduction from `Sat-L`, using zero advice); yet
   - every tight instance $(I_0^*, w^*, t^*)$ of $\Lambda$ (or $\Lambda^D$) with $|I_0^*| = L$ admits at most $4{,}608{,}000\, L^3$ distinct valid `Sat-L` solution projections onto any embedded literal set $f^*(L(\psi_m))$ ($m \ge 1$). Consequently, $\Lambda$ and $\Lambda^D$ are **not $\LOP/\mathrm{poly}$-complete** — indeed they admit no polynomial-size (even uncomputable!) tight solution-embedding (TSE) reduction from `0-Sat-L`.

2. **Theorem 2 (Double Relativization Refutation — Both $\min$ and $\max$):**
   - **Part A (Probability-$1$ Random Oracle $\mathcal{O}$, where $\mathsf{P}^{\mathcal{O}} \neq \mathsf{NP}^{\mathcal{O}}$):** With probability $1$ over a uniformly random Boolean oracle $\mathcal{O}$, there exists $\Pi_0^{\mathcal{O}} \in \NPS^{\mathcal{O}}$ such that $\Lambda^{\mathcal{O}} = \Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0^{\mathcal{O}}, \min)$ (and $(\Lambda^{\mathcal{O}})^D$) has an $\NPS^{\mathcal{O}}$-complete derived problem, yet is **not $\LOP^{\mathcal{O}}$-complete** (even against arbitrary adaptive, non-uniform polynomial-size TSE-reductions).
   - **Part B (Explicit Deterministic Oracle $\mathrm{TQBF}$, where $\mathsf{P}^{\mathrm{TQBF}} = \mathsf{NP}^{\mathrm{TQBF}} = \mathsf{PSPACE}^{\mathrm{TQBF}}$):** There exists an explicit $\Pi_0^{\mathrm{TQBF}} \in \NPS^{\mathrm{TQBF}}$ such that $\Lambda^{\mathrm{TQBF}} = \Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0^{\mathrm{TQBF}}, \min)$ (and $(\Lambda^{\mathrm{TQBF}})^D$) has an $\NPS^{\mathrm{TQBF}}$-complete derived problem, yet is **not $\LOP^{\mathrm{TQBF}}$-complete** (even against arbitrary polynomial-size TSE-reductions).
   - **Barrier Consequence:** No relativizing proof (whether under $\mathsf{P} \neq \mathsf{NP}$ or under $\mathsf{P} = \mathsf{PSPACE}$) and no proof that extends to $\NPS/\mathrm{poly}$ can prove the converse of `lem:LOP-complete-derived-NPS` for unrestricted non-negative integral weights.

3. **Theorem 3 (Unconditional Bit-Scaling Turing Reduction — Decision Barrier):**
   For every $\Pi_0 \in \NPS$ and unrestricted $\Lambda = \Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0, \sigma)$ ($\sigma \in \{\min, \max\}$), the decision language $L_\Lambda$ reduces via a deterministic polynomial-time Turing reduction to the **tight-decision promise problem** $(L_{\mathrm{tight}}, L_{\mathrm{no}})$ using at most $1 + |\U(I_0)|(\lfloor \log_2 \max(W, 1) \rfloor + 1)$ strictly promise-valid queries (where $W := \max_{u \in \U(I_0)} w(u)$, or $0$ if $\U(I_0) = \emptyset$). Thus whenever $L_\Lambda$ is $\NP$-hard, $(L_{\mathrm{tight}}, L_{\mathrm{no}}) \notin \mathsf{P}$ (unless $\mathsf{P} = \mathsf{NP}$) and $(L_{\mathrm{tight}}, L_{\mathrm{no}}) \notin \mathsf{NP} \cap \mathsf{coNP}$ (unless $\mathsf{NP} = \mathsf{coNP}$). This explains why any separation must exploit the **optimal-solution multiplicity/structure** (as Theorems 1–2 do) rather than the decision hardness of tight instances.

4. **Theorem 4 (Exact Polyhedral & Algebraic Structural Thresholds):**
   - **(a) Fixed-Instance Cardinality Dichotomy:** Every threshold-feasible family $\mathcal{T} = \sol_{t_0}(w_0)$ of size $|\mathcal{T}| \in \{1, 2\}$ is unconditionally tightenable by an explicit $w^* \in \mathbb{Z}_{\ge 0}^{\U}$, whereas at $|\mathcal{T}| = 3$ tightening fails even on constant-cardinality 1-hot `Sat-L` assignments ($N = 2$).
   - **(b) 1-Hot Symmetrization Theorem:** If $\sol_{t_0}(w_0) \subseteq \mathcal{A}_N$ (pure 1-hot assignments with no auxiliary elements) and $t_0 \ge \sum_{k=1}^N \max(w_0(\ell_k), w_0(\bar\ell_k))$, then $\sol_{t_0}(w_0)$ is unconditionally tightenable by $w^*(\ell_k) = w^*(\bar\ell_k) = \max(w_0(\ell_k), w_0(\bar\ell_k))$ and $w^*|_A = w_0|_A$ — explaining why solution-dependent auxiliary tags are necessary in Theorems 1–2.
   - **(c) Unconditional Total Balanced-Polymorphism Impossibility:** If $\sol_0(I_0)$ is closed coordinatewise under any family of non-dictatorial Boolean operations $\Phi_1, \dots, \Phi_m : \{0,1\}^k \to \{0,1\}$ obeying a positive linear balance identity $\sum_{j=1}^m d_j \Phi_j(b) = \sum_{i=1}^k c_i b_i$ ($\sum d_j = \sum c_i$, $c_i, d_j > 0$; e.g., $\land+\lor$, $2\,\mathrm{Maj}_3 + \oplus_3$, or order statistics), then $\Pi_\Lambda$ is **unconditionally not $\NPS$-complete** (without any complexity assumptions!).

> **Honest Scope Boundary:** Constructing a **uniform, unrelativized** counterexample $\Pi_0 \in \NPS$ (zero advice, zero oracle) remains **open**. Theorems 1 and 2 unconditionally rule out all relativizing and all non-uniformizing positive proofs, and Section 7 pins down the exact derandomization / hitting-set obstruction separating Theorem 1 from a uniform unrelativized $\NPS$ refutation.

---

## Section 1: Formal Preliminaries

We follow Sections 3.1–3.2 and 7.2 of `arXiv:2611.11375v1` verbatim:

1. **$\NPS$, $\NPS^A$, and $\NPS/\mathrm{poly}$ (`def:NP-S`):**
   A problem $\Pi = (\I, \U, \sol)$ lies in $\NPS$ if $\I \subseteq \{0,1\}^*$ is decidable in polynomial time, $|\U(I)| \le \mathrm{poly}(|I|)$ with $\U(I)$ explicitly constructible in polynomial time, $\sol(I) \subseteq 2^{\U(I)}$, and there is a polynomial-time verifier $V(I, C)$ accepting iff $I \in \I$, $C \subseteq \U(I)$, and $C \in \sol(I)$. For an oracle $A \subseteq \{0,1\}^*$, $\NPS^A$ allows $V^A$ (and instance recognition) polynomial-time oracle access to $A$. For non-uniform advice, $\NPS/\mathrm{poly}$ equips $V$ with a polynomial-length advice string $\alpha_L \in \{0,1\}^{p(L)}$ depending only on $L = |I|$.

2. **Unrestricted Linear Objective Problem $\Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0, \sigma)$ (`def:lop-opt`, `def:LOP`):**
   Given $\Pi_0 = (\I_0, \U, \sol_0)$ and $\sigma \in \{\min, \max\}$, $\Lambda = \Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0, \sigma)$ has instances $I = (I_0, w, t)$ with $I_0 \in \I_0$, **arbitrary** $w : \U(I_0) \to \mathbb{Z}_{\ge 0}$ (encoded in binary), and **arbitrary** $t \in \mathbb{Z}$. Its threshold-feasible solution set is $\sol_t(I) := \{S \in \sol_0(I_0) : w(S) \le t\}$ ($\sigma = \min$) or $\{S \in \sol_0(I_0) : w(S) \ge t\}$ ($\sigma = \max$), where $w(S) := \sum_{u \in S} w(u)$, and $\sol_{\mathrm{opt}}(I) := \arg\sigma_{S \in \sol_0(I_0)} w(S)$ (empty if $\sol_0(I_0) = \emptyset$). Its derived $\NPS$ problem (`lem:lop-to-nps`) is $\Pi_\Lambda = (\I_\Lambda, \U, \sol_t)$.

3. **Tightness and TSE Reductions (`def:tight`, `lem:tight-characterization`, `def:tight-se-reduction`, `lem:tse-optimal`):**
   For $\sigma = \min$, threshold $t$ is *tight* for $I = (I_0, w, t)$ iff $\sol_t(I) \neq \emptyset$ and $\sol_{t-1}(I) = \emptyset$, equivalently $\sol_0(I_0) \neq \emptyset$ and $t = \min_{S \in \sol_0(I_0)} w(S)$ (for $\sigma = \max$, $\sol_t(I) \neq \emptyset$ and $\sol_{t+1}(I) = \emptyset$). On every tight instance, $\sol_t(I) = \sol_{\mathrm{opt}}(I)$.
   A *tight solution-embedding (TSE) reduction* $(g, f)$ from $\Lambda_1$ to $\Lambda_2$ maps instances $I \mapsto g(I)$ and produces injective maps $f_I : \U_1(I) \hookrightarrow \U_2(g(I))$ such that:
   - $\sol_{t_1}(I) \neq \emptyset \iff \sol_{t_2}(g(I)) \neq \emptyset$;
   - if $I$ is tight, then $g(I)$ is tight; and
   - if $I$ is tight, then writing $\U_{\mathrm{emb}} := f_I(\U_1(I))$,
     $$\{S' \cap \U_{\mathrm{emb}} : S' \in \sol_{\mathrm{opt}}(g(I))\} = \{f_I(S) : S \in \sol_{\mathrm{opt}}(I)\}.$$
   A *polynomial-size TSE reduction* merely requires $|g(I)| \le p(|I|)$ for some polynomial $p$ (strictly generalizing uniform $\mathsf{P}$, non-uniform $\mathsf{P}/\mathrm{poly}$, and oracle $\mathsf{P}^A$ TSE reductions).

4. **Canonical Tautological Test Family $\psi_m$ in `0-Sat-L` (`thm:cook-levin-lop`):**
   For every integer $m \ge 1$, let $\psi_m$ be the `0-Sat-L` instance (`src/framework.tex` L687–699) with literal universe $L(\psi_m) := \{x_1, \bar x_1, \dots, x_m, \bar x_m\}$, clause set $C(\psi_m) := \{\{x_i, \bar x_i\} : 1 \le i \le m\}$, weights $w \equiv 0$, and threshold $t = 0$. Every subset $S \subseteq L(\psi_m)$ with $|S \cap \{x_i, \bar x_i\}| = 1$ for all $i \in \{1,\dots,m\}$ is optimal, so $\psi_m$ is a tight yes-instance of `0-Sat-L` with $|\sol_{\mathrm{opt}}(\psi_m)| = 2^m$ and encoding length $|\psi_m| = \Theta(m \log m)$ (in particular, polynomial in $m$).
   If $(g, f)$ is a TSE reduction from `0-Sat-L` to $\Lambda$, then $I^* = g(\psi_m)$ is tight and EVERY $S' \in \sol_{\mathrm{opt}}(I^*)$ satisfies:
   - **(P1)** $|S' \cap \U_{\mathrm{emb}}| = m$;
   - **(P2)** $|S' \cap \{f^*(x_i), f^*(\bar x_i)\}| = 1$ for all $i \in \{1, \dots, m\}$; and
   - **(P3)** $|\{S' \cap \U_{\mathrm{emb}} : S' \in \sol_{\mathrm{opt}}(I^*)\}| = 2^m$.

5. **Duality for $\sigma = \max$ (`def:dual-lop`, `lem:dual-lop`, `lem:tse-dual`):**
   For $\Lambda = \Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0, \min)$, its dual $\Lambda^D = \Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0^D, \max)$ has $\sol_0^D(I_0) = \{\U(I_0) \setminus S : S \in \sol_0(I_0)\}$, the **same** unrestricted weight set $\mathbb{Z}_{\ge 0}^{\U(I_0)}$, and the **same** unrestricted threshold set $\mathbb{Z}$ (since $\delta(I_0, w, t) = (I_0, w, w(\U) - t)$ is a bijection on $\mathbb{Z}$ for each fixed $w$). Moreover, $\sol(\psi_m)^D = \sol(\psi_m)$, so $\delta_1(\psi_m, 0, 0) = (\psi_m, 0, 0)$ is a tight yes-instance of `(0-Sat-L)^D` with the identical solution set. By `lem:tse-dual` (whose proof holds verbatim for arbitrary polynomial-size TSE reductions), any polynomial-size TSE reduction $(g, f)$ from `0-Sat-L` to $\Lambda^D$ yields a tight instance $I^* = \delta^{-1}(g(\psi_m))$ of $\Lambda$ (with identical $I_0^*$ and $f^*$) satisfying (P1)–(P3).

---

## Section 2: Core Deterministic & Finite-Field Tools (Lemmas 1–5)

### Lemma 1 (Explicit Irreducible Field $\mathbb{F}_{2^{B_L}}$ via Lifting the Exponent)
For every integer $L \ge 1$, define
$$r(L) := \min\bigl\{r \in \mathbb{Z}_{\ge 2} : 2 \cdot 3^r \ge 10 L\bigr\}, \qquad B_L := 2 \cdot 3^{r(L)}.$$
Then:
1. $B_L$ is even, $B_L \ge 18$, and $10 L \le B_L < 30 L$ for all $L \ge 1$.
2. For every integer $r \ge 0$, the trinomial $P_r(x) := x^{2 \cdot 3^r} + x^{3^r} + 1 \in \mathbb{F}_2[x]$ is **irreducible** over $\mathbb{F}_2$. Hence $\mathbb{F}_{2^{B_L}} \cong \mathbb{F}_2[x]/(P_{r(L)}(x))$ is explicitly constructible in deterministic $\mathrm{poly}(L)$ time and $O(L)$ space.

**Proof.**
1. For $L = 1$, $r(1) = 2$ gives $B_1 = 18 \in [10, 30)$. For $L \ge 2$, $2 \cdot 3^2 = 18 < 20 \le 10 L$, so $r(L) \ge 3$ and minimality of $r(L)$ gives $2 \cdot 3^{r(L)-1} < 10 L$, hence $B_L = 3 \cdot (2 \cdot 3^{r(L)-1}) < 30 L$.
2. Note that $P_r(x) = (x^{3^{r+1}} - 1)/(x^{3^r} - 1) = \Phi_{3^{r+1}}(x)$ is the $3^{r+1}$-th cyclotomic polynomial over $\mathbb{F}_2$, of degree $\varphi(3^{r+1}) = 2 \cdot 3^r$. Over $\mathbb{F}_2$, $\Phi_{3^{r+1}}(x)$ factors into irreducible polynomials of common degree $d = \mathrm{ord}_{3^{r+1}}(2)$ (the multiplicative order of $2$ modulo $3^{r+1}$), so $P_r(x)$ is irreducible iff $\mathrm{ord}_{3^{r+1}}(2) = 2 \cdot 3^r$.
   We prove by induction on $r \ge 0$ that
   $$2^{2 \cdot 3^r} \equiv 1 + c_r \cdot 3^{r+1} \pmod{3^{r+2}} \quad \text{for some } c_r \in \mathbb{Z} \text{ with } 3 \nmid c_r.$$
   - *Base ($r = 0$):* $2^2 = 4 = 1 + 1 \cdot 3^1 \pmod{9}$, so $c_0 = 1$ ($3 \nmid c_0$).
   - *Inductive step ($r \to r + 1$):* Write $2^{2 \cdot 3^r} = 1 + a \cdot 3^{r+1}$ with $3 \nmid a$. Cubing gives
     $$2^{2 \cdot 3^{r+1}} = (1 + a \cdot 3^{r+1})^3 = 1 + a \cdot 3^{r+2} + a^2 \cdot 3^{2r+3} + a^3 \cdot 3^{3r+3} \equiv 1 + a \cdot 3^{r+2} \pmod{3^{r+3}},$$
     since $2r + 3 \ge r + 3$ and $3r + 3 \ge r + 3$ for all $r \ge 0$, with $3 \nmid a$.

   Now let $d := \mathrm{ord}_{3^{r+1}}(2) \mid 2 \cdot 3^r$. Since $2^{3^r} \equiv (-1)^{3^r} = -1 \not\equiv 1 \pmod{3}$, $d$ is even; and by the induction applied at $r - 1$ (for $r \ge 1$), $2^{2 \cdot 3^{r-1}} \equiv 1 + c_{r-1} \cdot 3^r \not\equiv 1 \pmod{3^{r+1}}$, so $d \nmid 2 \cdot 3^{r-1}$. The only divisor of $2 \cdot 3^r$ dividing neither $3^r$ nor $2 \cdot 3^{r-1}$ is $d = 2 \cdot 3^r$. Thus $P_r(x)$ is irreducible over $\mathbb{F}_2$. $\square$

---

### Setup of the Tag-and-Spoiler Architecture

Fix $L \ge 1$, $1 \le N \le L$, and $B := B_L \in [10 L, 30 L)$ ($B$ even, $B \ge 18$).
- **Literal set:** $L_N := \{\ell_1, \bar\ell_1, \dots, \ell_N, \bar\ell_N\}$, with assignment family $\mathcal{A}_N := \{S \subseteq L_N : |S \cap \{\ell_i, \bar\ell_i\}| = 1\ \forall i \in \{1,\dots,N\}\}$ ($|\mathcal{A}_N| = 2^N$).
- **Auxiliary set:** $A_L := \{a_1, \dots, a_B\}$, disjoint from $L_N$. Total universe $\U := L_N \sqcup A_L$, of size
  $$D := 2N + B \le 2L + (30L - 2) = 32 L - 2.$$
- **Spoiler family:** $\mathcal{J}_L := \{J \subseteq A_L : |J| \ge B/2 + 1\}$.
- **Complement-folding map:** Define $\mathrm{fold} : 2^{A_L} \to \binom{A_L}{\le B/2}$ by
  $$\mathrm{fold}(R) := \begin{cases} R & \text{if } |R| \le B/2, \\ A_L \setminus R & \text{if } |R| > B/2. \end{cases}$$
  Let $\mathcal{D}_B$ denote the distribution of $\mathrm{fold}(R)$ when $R$ is uniform in $2^{A_L}$:
  $$\Pr_{\tau \sim \mathcal{D}_B}[\tau = B'] = \begin{cases} 2^{-B + 1} & \text{if } |B'| < B/2, \\ 2^{-B} & \text{if } |B'| = B/2, \\ 0 & \text{if } |B'| > B/2. \end{cases}$$
- **Tagged feasible family:** Given any base family $\mathcal{M} \subseteq \mathcal{A}_N$ and any tag map $\tau : \mathcal{A}_N \to \binom{A_L}{\le B/2}$, define
  $$\sol_0(\mathcal{M}, \tau) := \{S \cup \tau(S) : S \in \mathcal{M}\} \cup \mathcal{J}_L \subseteq 2^{L_N \sqcup A_L}.$$
  **Base recovery property:** With $w_0|_{L_N} \equiv 0$, $w_0|_{A_L} \equiv 1$, and $t_0 := B/2$, every $S \cup \tau(S)$ has $w_0(S \cup \tau(S)) = |\tau(S)| \le B/2 = t_0$, whereas every spoiler $J \in \mathcal{J}_L$ has $w_0(J) = |J| \ge B/2 + 1 > t_0$. Hence
  $$\sol_{t_0}(\sol_0(\mathcal{M}, \tau), w_0) = \{S \cup \tau(S) : S \in \mathcal{M}\}, \qquad \{S' \cap L_N : S' \in \sol_{t_0}\} = \mathcal{M}.$$

---

### Lemma 2 (Spoiler Cap Lemma — Deterministic)
Let $\sol_0 = \sol_0(\mathcal{M}, \tau)$ as above, $w^* \in \mathbb{Z}_{\ge 0}^{L_N \sqcup A_L}$, $t^* \in \mathbb{Z}$, and let $f^* : L(\psi_m) \hookrightarrow L_N \sqcup A_L$ ($m \ge 1$) be injective with $\U_{\mathrm{emb}} := f^*(L(\psi_m))$. Suppose $(I_0, w^*, t^*)$ is tight (so $t^* = \min_{S' \in \sol_0} w^*(S') \ge 0$ and $\sol_{t^*} = \sol_{\mathrm{opt}}$) and EVERY $S' \in \sol_{\mathrm{opt}}$ satisfies **(P1)** ($|S' \cap \U_{\mathrm{emb}}| = m$) and **(P2)** ($|S' \cap \{f^*(x_i), f^*(\bar x_i)\}| = 1$ for all $i \in \{1,\dots,m\}$). Set
$$Z(w^*) := \{a \in A_L : w^*(a) = 0\}, \qquad k(w^*) := |A_L \setminus Z(w^*)| = \#\{a \in A_L : w^*(a) > 0\}.$$
Then:
1. **$k(w^*) \le B/2 - 2$ is impossible.**
2. **If $k(w^*) \ge B/2 - 1$, then $|\{J \cap \U_{\mathrm{emb}} : J \in \mathcal{J}_L \cap \sol_{\mathrm{opt}}\}| \le 2$.**

**Proof.**
1. *Suppose $k(w^*) \le B/2 - 2$.* Then $|Z(w^*)| = B - k(w^*) \ge B/2 + 2$. Every $J \subseteq Z(w^*)$ with $|J| \ge B/2 + 1$ lies in $\mathcal{J}_L \subseteq \sol_0$ and has $w^*(J) = 0$. Since $w^* \ge 0$ and $t^*$ is tight, we must have $t^* = 0$, so every such $J$ belongs to $\sol_{\mathrm{opt}}$.
   - If $Z(w^*) \cap \U_{\mathrm{emb}} = \emptyset$, choose any $J \subseteq Z(w^*)$ of size $B/2 + 1$; then $|J \cap \U_{\mathrm{emb}}| = 0 \neq m$, violating (P1).
   - If there exists $u \in Z(w^*) \cap \U_{\mathrm{emb}}$, since $|Z(w^*) \setminus \{u\}| \ge B/2 + 1$, pick $J_1 \subseteq Z(w^*) \setminus \{u\}$ of size $B/2 + 1$ and set $J_2 := J_1 \cup \{u\} \subseteq Z(w^*)$ (size $B/2 + 2$). Both $J_1, J_2 \in \sol_{\mathrm{opt}}$, yet $|J_2 \cap \U_{\mathrm{emb}}| = |J_1 \cap \U_{\mathrm{emb}}| + 1$, contradicting (P1).

2. *Suppose $k(w^*) \ge B/2 - 1$.* If $\mathcal{J}_L \cap \sol_{\mathrm{opt}} = \emptyset$, the count is $0 \le 2$. Assume $\mathcal{J}_L \cap \sol_{\mathrm{opt}} \neq \emptyset$; since $\mathcal{J}_L \subseteq \sol_0$, tightness forces $t^* = \min_{J \in \mathcal{J}_L} w^*(J)$, so $\mathcal{J}_L \cap \sol_{\mathrm{opt}} = \arg\min_{J \in \mathcal{J}_L} w^*(J) =: \mathcal{C}$.
   - *Subcase 2a ($k(w^*) = B/2 - 1$):* Then $|Z(w^*)| = B/2 + 1$. The unique $J \in \mathcal{J}_L$ contained in $Z(w^*)$ is $J = Z(w^*)$ (weight $0$), while every other $J \in \mathcal{J}_L$ contains an element of $A_L \setminus Z(w^*)$ and thus has $w^*(J) \ge 1 > 0$. Hence $\mathcal{C} = \{Z(w^*)\}$, contributing $1 \le 2$ projection.
   - *Subcase 2b ($k(w^*) \ge B/2$):* Then $|Z(w^*)| \le B/2$. Order $A_L$ as $w^*(a_1) \le w^*(a_2) \le \dots \le w^*(a_B)$, and let $\theta := w^*(a_{B/2 + 1}) \ge 1$. Set
     $$F := \{a \in A_L : w^*(a) < \theta\}, \qquad B_{\mathrm{tie}} := \{a \in A_L : w^*(a) = \theta\}, \qquad r := B/2 + 1 - |F| \ge 1.$$
     For every $J \in \mathcal{J}_L$, since $|J \setminus F| - r = |F \setminus J| + (|J| - (B/2 + 1))$, we have the exact identity
     $$w^*(J) - \bigl(w^*(F) + \theta r\bigr) = \sum_{a \in F \setminus J} (\theta - w^*(a)) \;+\; \theta\bigl(|J| - (B/2 + 1)\bigr) \;+\; \sum_{a \in J \setminus (F \cup B_{\mathrm{tie}})} (w^*(a) - \theta).$$
     Since $\theta \ge 1$ and $|J| \ge B/2 + 1$, every term on the right-hand side is non-negative, and all three vanish simultaneously iff $F \subseteq J \subseteq F \cup B_{\mathrm{tie}}$ and $|J| = B/2 + 1$. Hence
     $$\mathcal{C} = \Bigl\{F \cup R : R \in \binom{B_{\mathrm{tie}}}{r}\Bigr\} \subseteq \sol_{\mathrm{opt}}.$$
     Suppose $|\{J \cap \U_{\mathrm{emb}} : J \in \mathcal{C}\}| \ge 2$, and pick $J_1, J_2 \in \mathcal{C}$ with $J_1 \cap \U_{\mathrm{emb}} \neq J_2 \cap \U_{\mathrm{emb}}$. By (P2), there exists $i \in \{1, \dots, m\}$ such that $J_1$ and $J_2$ contain opposite literals of $x_i$, say $f^*(x_i) \in J_1 \setminus J_2$ and $f^*(\bar x_i) \in J_2 \setminus J_1$. Because $F \subseteq J_1 \cap J_2$ and $J_1 \cup J_2 \subseteq F \cup B_{\mathrm{tie}}$, both $f^*(x_i)$ and $f^*(\bar x_i)$ lie in $B_{\mathrm{tie}}$ (and outside $F$).
     - If $r \ge 2$: since $|B_{\mathrm{tie}}| \ge r \ge 2$, pick $R \in \binom{B_{\mathrm{tie}}}{r}$ containing both $f^*(x_i)$ and $f^*(\bar x_i)$. Then $J = F \cup R \in \mathcal{C} \subseteq \sol_{\mathrm{opt}}$ has $|J \cap \{f^*(x_i), f^*(\bar x_i)\}| = 2 \neq 1$, contradicting (P2).
     - If $r = 1$: every $b \in B_{\mathrm{tie}} \setminus \{f^*(x_i), f^*(\bar x_i)\}$ would yield $J = F \cup \{b\} \in \mathcal{C} \subseteq \sol_{\mathrm{opt}}$ with $J \cap \{f^*(x_i), f^*(\bar x_i)\} = \emptyset$, contradicting (P2). Thus $B_{\mathrm{tie}} = \{f^*(x_i), f^*(\bar x_i)\}$ and $|\mathcal{C}| = 2$.

     In all subcases, $|\{J \cap \U_{\mathrm{emb}} : J \in \mathcal{J}_L \cap \sol_{\mathrm{opt}}\}| \le 2$. $\square$

---

### Lemma 3 (Deletion-to-Strict-Inequality Lemma — Deterministic)
For every even $B \ge 2$, every $w^* \in \mathbb{Z}_{\ge 0}^{A_L}$, and every integer $d \ge 1$,
$$\Pr_{\tau \sim \mathcal{D}_B}\bigl[w^*(\tau) < d\bigr] \;\ge\; \frac{1}{B} \cdot \Pr_{\tau \sim \mathcal{D}_B}\bigl[w^*(\tau) = d\bigr].$$

**Proof.**
Let $\mathcal{E}_d := \{B' \subseteq A_L : |B'| \le B/2,\; w^*(B') = d\}$ and $\mathcal{L}_d := \{B'' \subseteq A_L : |B''| \le B/2,\; w^*(B'') < d\}$. For each $B' \in \mathcal{E}_d$, since $w^*(B') = d \ge 1$, there exists a smallest-index element $p(B') \in B'$ with $w^*(p(B')) \ge 1$. Define $\phi(B') := B' \setminus \{p(B')\}$. Then:
1. $|\phi(B')| = |B'| - 1 < B/2$ and $w^*(\phi(B')) \le d - 1 < d$, so $\phi(B') \in \mathcal{L}_d$;
2. because $|\phi(B')| < B/2$, $\Pr_{\mathcal{D}_B}[\tau = \phi(B')] = 2^{-B+1} \ge \Pr_{\mathcal{D}_B}[\tau = B']$; and
3. for every $B'' \in \mathcal{L}_d$, any $B' \in \phi^{-1}(B'')$ has the form $B'' \cup \{p\}$ with $p \in A_L \setminus B''$, so $|\phi^{-1}(B'')| \le B$.

Summing over $B' \in \mathcal{E}_d$ gives
$$\Pr_{\mathcal{D}_B}[w^*(\tau) = d] = \sum_{B' \in \mathcal{E}_d} \Pr_{\mathcal{D}_B}[\tau = B'] \le \sum_{B'' \in \mathcal{L}_d} |\phi^{-1}(B'')| \cdot \Pr_{\mathcal{D}_B}[\tau = B''] \le B \cdot \Pr_{\mathcal{D}_B}[w^*(\tau) < d]. \quad \square$$

---

### Lemma 4 (Hyperplane Sign-Pattern Count & Column-Hadamard Integer Representative)
For any $(w, t) \in \mathbb{Z}_{\ge 0}^D \times \mathbb{Z}_{\ge 0}$, define its **zero-weight set and threshold sign partition** on $\{0, 1\}^D$:
$$Z(w) := \{j \in [D] : w_j = 0\},$$
$$E(w, t) := \{x \in \{0,1\}^D : w \cdot x = t\}, \quad L(w, t) := \{x \in \{0,1\}^D : w \cdot x < t\}, \quad G(w, t) := \{x \in \{0,1\}^D : w \cdot x > t\}.$$
Suppose $D \ge 3$. Then:
1. *(Face Count)* The number of distinct tuples $(Z(w), E(w, t), L(w, t), G(w, t))$ realizable as $(w, t)$ ranges over $\mathbb{Z}_{\ge 0}^{D+1}$ is at most
   $$(2^{D+1} + 2D + 1)^{D+1} < 2^{(D+2)(D+1)}.$$
   In particular, for $D \le 32 L - 2$ ($L \ge 1$), the number of distinct tuples is strictly less than $2^{1024 L^2} < 2^{1100 L^2}$.
2. *(Column-Hadamard Representative)* Set $W_{\max}(D) := (D + 1)^{D + 1}$. For every $(w, t) \in \mathbb{Z}_{\ge 0}^{D+1}$, there exists an integer representative $(\tilde w, \tilde t) \in \{0, 1, \dots, W_{\max}(D)\}^{D+1}$ having the **identical** tuple $(Z(\tilde w), E(\tilde w, \tilde t), L(\tilde w, \tilde t), G(\tilde w, \tilde t)) = (Z(w), E(w, t), L(w, t), G(w, t))$.

**Proof.**
1. Let $F(n, d)$ be the maximum number of faces of all dimensions ($0, 1, \dots, d$) in an arrangement of $n$ hyperplanes in $\mathbb{R}^d$. We claim $F(n, d) \le (2n + 1)^d$ for all $n \ge 0, d \ge 0$.
   - *Base:* $F(n, 0) = 1 = (2n+1)^0$ and $F(0, d) = 1 = 1^d$.
   - *Induction:* Adding an $n$-th hyperplane $H$ intersects a subset of existing faces in an arrangement of at most $n - 1$ hyperplanes inside $H \cong \mathbb{R}^{d-1}$, creating at most $F(n-1, d-1)$ new faces inside $H$ and splitting at most $F(n-1, d-1)$ existing faces into two, so
     $$F(n, d) \le F(n-1, d) + 2 F(n-1, d-1) \le (2n - 1)^d + 2(2n - 1)^{d-1} \le (2n + 1)^d,$$
     where the last inequality follows from the binomial expansion $(2n + 1)^d = ((2n - 1) + 2)^d \ge (2n - 1)^d + 2d(2n - 1)^{d-1}$ for $d \ge 1$.
   Now consider the arrangement in $\mathbb{R}^{D+1}$ of the $n = 2^D + D$ hyperplanes $\{w \cdot x - t = 0\}$ ($x \in \{0, 1\}^D$) and $\{w_j = 0\}$ ($j \in [D]$). Two points $(w, t)$ in the same relative-interior face determine the exact same sign of every hyperplane, hence the same tuple $(Z, E, L, G)$. For $D \ge 3$, $2D + 1 < 2^{D+1}$, so $F(2^D + D, D + 1) \le (2^{D+1} + 2D + 1)^{D+1} < (2^{D+2})^{D+1} = 2^{(D+2)(D+1)}$. When $D \le 32 L - 2$, $(D+2)(D+1) \le 32L (32L - 1) < 1024 L^2 < 1100 L^2$.
2. Fix $(w, t) \in \mathbb{Z}_{\ge 0}^{D+1}$ with tuple $(Z, E, L, G)$, and define the polyhedron $P \subseteq \mathbb{R}^{D+1}$ of points $y = (w', t') \in \mathbb{R}_{\ge 0}^{D+1}$ satisfying:
   $$w'_j = 0\ (j \in Z), \quad w'_j \ge 1\ (j \notin Z), \quad w' \cdot x - t' = 0\ (x \in E), \quad w' \cdot x - t' \le -1\ (x \in L), \quad w' \cdot x - t' \ge 1\ (x \in G).$$
   Because $(w, t)$ is integral, every strict inequality has integer slack $\ge 1$, so $(w, t) \in P \neq \emptyset$. Because $P \subseteq \mathbb{R}_{\ge 0}^{D+1}$ contains no line, $P$ is pointed and therefore has at least one vertex $y^{(0)} \in P$. At $y^{(0)}$, $D + 1$ linearly independent constraints of $P$ hold with equality: $A_0 y^{(0)} = b_0$, where $A_0 \in \{-1, 0, +1\}^{(D+1) \times (D+1)}$ is invertible and $b_0 \in \{-1, 0, +1\}^{D+1}$.
   Let $\Delta := |\det A_0| \in \mathbb{Z}_{\ge 1}$, and set $(\tilde w, \tilde t) := \Delta \cdot y^{(0)}$.
   - By Cramer's rule, $\tilde y_k = \Delta \cdot y^{(0)}_k = \pm \det(A_0^{(k)}) \in \mathbb{Z}$, where $A_0^{(k)}$ replaces column $k$ of $A_0$ by $b_0$.
   - Since every entry of $A_0^{(k)}$ lies in $\{-1, 0, +1\}$, every **column** of $A_0^{(k)}$ has Euclidean norm at most $\sqrt{D + 1}$. By Hadamard's inequality applied to the columns of $A_0^{(k)}$,
     $$0 \le \tilde y_k = |\det(A_0^{(k)})| \le (\sqrt{D+1})^{D+1} = (D+1)^{(D+1)/2} \le (D+1)^{D+1} = W_{\max}(D).$$
   - Because $y^{(0)} \in P$ and $\Delta \ge 1$ is a positive scalar, scaling $y^{(0)}$ by $\Delta$ preserves all zero-equalities and multiplies every $\le -1$ (resp. $\ge 1$) slack by $\Delta \ge 1$, so $(\tilde w, \tilde t) \in \{0, \dots, W_{\max}(D)\}^{D+1}$ induces the exact same tuple $(Z, E, L, G)$. $\square$

---

### Lemma 5 (Exact $K$-wise Independent Tight-Capacity Lemma — Self-Contained)
Fix $L \ge 1$, $1 \le N \le L$, $B := B_L \in [10 L, 30 L)$, $D := 2N + B \le 32 L - 2$, and any subset $\mathcal{M} \subseteq \mathcal{A}_N$. Set
$$K := 2400 L^2 \quad (\text{even, } K = 2r \text{ with } r = 1200 L^2), \qquad T := 32 B K < 2{,}304{,}000\, L^3.$$
Let $\{\tau(S)\}_{S \in \mathcal{M}}$ be **$K$-wise independent** random variables with common marginal distribution $\mathcal{D}_B$ (for instance, $\tau(S) = \mathrm{fold}(P_h(\mathrm{enc}_N(S)))$ for a uniform polynomial $P_h(X) = \sum_{j=0}^{K-1} h_j X^j$ over $\mathbb{F}_{2^B}$ where $\mathrm{enc}_N : \mathcal{A}_N \hookrightarrow \mathbb{F}_{2^B}$ maps $S \mapsto \sum_{i=1}^N \mathbf{1}[\ell_i \in S] x^{i-1}$, OR fully independent draws from $\mathcal{D}_B$).

Define the **good event** $\mathcal{G}(\mathcal{M})$ that for **every** $(w^*, t^*) \in \mathbb{Z}_{\ge 0}^{D+1}$ with $k(w^*) \ge B/2 - 1$:
> either there exists $S \in \mathcal{M}$ with $w^*(S \cup \tau(S)) < t^*$ (i.e., $t^*$ is not tight on $\mathcal{M}$), OR both
> $$\#\{S \in \mathcal{M} : w^*(S) = t^* \text{ and } w^*(\tau(S)) = 0\} < T \qquad \text{and} \qquad \#\{S \in \mathcal{M} : w^*(S) < t^* \text{ and } w^*(S \cup \tau(S)) = t^*\} < T.$$

Then:
1. $\Pr\bigl[\neg \mathcal{G}(\mathcal{M})\bigr] < 2400 L^2 \cdot 2^{-1300 L^2} < 2^{-1286 L^2}$.
2. Whenever $\mathcal{G}(\mathcal{M})$ holds, **every** tight instance $(I_0, w^*, t^*)$ on $\sol_0(\mathcal{M}, \tau)$ whose optimal set satisfies (P1) and (P2) for some injective $f^* : L(\psi_m) \hookrightarrow L_N \sqcup A_L$ ($m \ge 1$) satisfies
   $$|\{S' \cap \U_{\mathrm{emb}} : S' \in \sol_{\mathrm{opt}}(I_0, w^*, t^*)\}| \le 2T < 4{,}608{,}000\, L^3.$$

**Proof.**
First, we establish two elementary $K$-wise independent tail inequalities for $K = 2r$ even and $K$-wise independent indicators $Z_1, \dots, Z_M \in \{0, 1\}$ with $p_i = \Pr[Z_i = 1]$ and $\mu = \sum_{i=1}^M p_i$:

- **Tail Bound A (Upper tail via $K$-th binomial moment):** For any integer $T > K$,
  $$\Pr\Bigl[\sum_{i=1}^M Z_i \ge T\Bigr] \le \frac{\mathbb{E}\bigl[\binom{\sum_i Z_i}{K}\bigr]}{\binom{T}{K}} = \frac{\sum_{i_1 < \dots < i_K} p_{i_1} \cdots p_{i_K}}{\binom{T}{K}} \le \frac{\mu^K / K!}{(T - K)^K / K!} = \Bigl(\frac{\mu}{T - K}\Bigr)^K,$$
  using $K$-wise independence in the equality, non-negativity of the multinomial expansion $(\sum_i p_i)^K \ge K! \sum_{i_1 < \dots < i_K} p_{i_1} \cdots p_{i_K}$, and $K! \binom{T}{K} = \prod_{j=0}^{K-1}(T - j) > (T - K)^K$.

- **Tail Bound B (Zero-hit lower tail via $2r$-th centered moment):** Assume $\mu > 0$, and let $\bar Z_i := Z_i - p_i$. Then $\mathbb{E}[\bar Z_i] = 0$, and for every integer $a \ge 2$, since $0 \le p_i \le 1$,
  $$|\mathbb{E}[\bar Z_i^a]| \le p_i (1 - p_i)^a + (1 - p_i) p_i^a \le p_i (1 - p_i)^2 + (1 - p_i) p_i^2 = p_i (1 - p_i) \le p_i.$$
  Expanding $\mathbb{E}[(\sum_{i=1}^M \bar Z_i)^{2r}] = \sum_{(i_1,\dots,i_{2r}) \in [M]^{2r}} \mathbb{E}[\bar Z_{i_1} \cdots \bar Z_{i_{2r}}]$ and using $2r$-wise independence, every tuple in which some index appears with multiplicity $1$ contributes $0$. Surviving tuples have $s \in \{1, \dots, r\}$ distinct indices $\{u_1 < \dots < u_s\} \subseteq [M]$ and define a partition of $\{1, \dots, 2r\}$ into $s$ blocks of size $\ge 2$ together with one of $s!$ assignments of the $s$ blocks to $\{u_1, \dots, u_s\}$. Letting $S_{\ge 2}(2r, s)$ be the number of unordered partitions of $\{1, \dots, 2r\}$ into $s$ blocks of size $\ge 2$, we have $S_{\ge 2}(2r, s) \le \binom{2r}{s} s^{2r - s}$ (choose the $s$ block-minima in $\binom{2r}{s}$ ways, ordering the $s$ blocks by their minima, and assign the remaining $2r - s$ positions in at most $s^{2r - s}$ ways). Since $\sum_{u_1 < \dots < u_s} s! \prod_{b=1}^s p_{u_b} \le \mu^s$, $\binom{2r}{s} \le 4^r$, and $s \le r$,
  $$\mathbb{E}\Bigl[\Bigl(\sum_{i=1}^M \bar Z_i\Bigr)^{2r}\Bigr] \le \sum_{s=1}^r S_{\ge 2}(2r, s) \cdot \mu^s \le \sum_{s=1}^r 4^r r^{2r - s} \mu^s.$$
  By Markov's inequality on $\Pr[\sum Z_i = 0] \le \Pr[(\sum \bar Z_i)^{2r} \ge \mu^{2r}]$, whenever $\mu \ge 16 r = 8 K$,
  $$\Pr\Bigl[\sum_{i=1}^M Z_i = 0\Bigr] \le \sum_{s=1}^r 4^r \Bigl(\frac{r}{\mu}\Bigr)^{2r - s} \le \sum_{s=1}^r 4^r \Bigl(\frac{1}{16}\Bigr)^r = r \cdot 4^{-r} = \frac{K}{2} \cdot 2^{-K}.$$

Now fix ONE equivalence class $(Z, E, L, G)$ of Lemma 4(1) with $k(w^*) = B - |Z \cap A_L| \ge B/2 - 1$ (so $|Z \cap A_L| \le B/2 + 1$), and pick any representative $(w^*, t^*)$. Partition $\{S \in \mathcal{M} : w^*(S) \le t^*\}$ into
$$G_0 := \{S \in \mathcal{M} : w^*(S) = t^*\}, \qquad G_1 := \{S \in \mathcal{M} : w^*(S) < t^*\}.$$
Note that whether the good condition fails for $(w^*, t^*)$ depends **solely** on the equivalence class $(Z, E, L, G)$:
- Event $\mathcal{E}_0$: $\sum_{S \in G_0} \mathbf{1}[\tau(S) \subseteq Z \cap A_L] \ge T$.
- Event $\mathcal{E}_1$: $\sum_{S \in G_1} \mathbf{1}[w^*(S \cup \tau(S)) < t^*] = 0$ AND $\sum_{S \in G_1} \mathbf{1}[w^*(S \cup \tau(S)) = t^*] \ge T$.

**Bound on $\Pr[\mathcal{E}_0]$:**
For each $S \in G_0$, since $|Z \cap A_L| \le B/2 + 1$ and $\Pr_{\mathcal{D}_B}[B'] \le 2^{-B+1}$ for all $B'$,
$$\Pr[\tau(S) \subseteq Z \cap A_L] \le 2^{|Z \cap A_L|} \cdot 2^{-B+1} \le 2^{-B/2 + 2} \le 2^{-5L + 2}.$$
Because $|G_0| \le |\mathcal{A}_N| = 2^N \le 2^L$, the expected count satisfies $\mu_0 \le 2^L \cdot 2^{-5L + 2} = 2^{-4L + 2} \le 1/4$. Since $T - K = (32 B - 1) K \ge 575 K \ge 1$, Tail Bound A yields
$$\Pr[\mathcal{E}_0] \le \Bigl(\frac{1/4}{1}\Bigr)^K = 4^{-K} = 2^{-2K}.$$

**Bound on $\Pr[\mathcal{E}_1]$:**
For each $S \in G_1$, set $d_S := t^* - w^*(S) \ge 1$, $X_S := \mathbf{1}[w^*(\tau(S)) = d_S]$, $Y_S := \mathbf{1}[w^*(\tau(S)) < d_S]$, $p_S := \mathbb{E}[X_S]$, $q_S := \mathbb{E}[Y_S]$, $\mu := \sum_{S \in G_1} p_S$, and $\nu := \sum_{S \in G_1} q_S$.
- *Case 1 ($\mu < T / 4$):* Since $T = 32 B K \ge 2 K$, we have $T - K \ge T / 2$, so Tail Bound A yields
  $$\Pr[\mathcal{E}_1] \le \Pr\Bigl[\sum_{S \in G_1} X_S \ge T\Bigr] \le \Bigl(\frac{\mu}{T - K}\Bigr)^K < \Bigl(\frac{T/4}{T/2}\Bigr)^K = 2^{-K}.$$
- *Case 2 ($\mu \ge T / 4 = 8 B K$):* By Lemma 3, $q_S \ge p_S / B$ for every $S \in G_1$, so $\nu \ge \mu / B \ge 8 K = 16 r$. Tail Bound B yields
  $$\Pr[\mathcal{E}_1] \le \Pr\Bigl[\sum_{S \in G_1} Y_S = 0\Bigr] \le \frac{K}{2} \cdot 2^{-K}.$$

In both cases, $\Pr[\mathcal{E}_0 \cup \mathcal{E}_1] \le 2^{-2K} + \frac{K}{2} \cdot 2^{-K} \le K \cdot 2^{-K}$ (since $K = 2400 L^2 \ge 2400$). By Lemma 4(1), taking a union bound over all $< 2^{1100 L^2}$ equivalence classes $(Z, E, L, G)$ yields
$$\Pr\bigl[\neg \mathcal{G}(\mathcal{M})\bigr] < 2^{1100 L^2} \cdot 2400 L^2 \cdot 2^{-2400 L^2} = 2400 L^2 \cdot 2^{-1300 L^2} < 2^{-1286 L^2}$$
(since $2400 L^2 < 2^{12} \cdot 2^{2 L^2} \le 2^{14 L^2}$ for all $L \ge 1$). This proves (1).

For (2), suppose $\mathcal{G}(\mathcal{M})$ holds and $(I_0, w^*, t^*)$ is tight satisfying (P1)–(P2) for $\psi_m$ ($m \ge 1$). Since $w^* \ge 0$ and $\sol_0 \neq \emptyset$, $t^* \ge 0$. By Lemma 2(1), $k(w^*) \ge B/2 - 1$. Because $t^*$ is tight, no $S \in \mathcal{M}$ has $w^*(S \cup \tau(S)) < t^*$; hence $\mathcal{G}(\mathcal{M})$ guarantees strictly fewer than $T$ optimal solutions from $G_0$ and strictly fewer than $T$ optimal solutions from $G_1$ (while no $S \in \mathcal{M}$ with $w^*(S) > t^*$ can have $w^*(S \cup \tau(S)) \le t^*$). Combined with Lemma 2(2) (at most $2$ valid projections from $\mathcal{J}_L$), the total number of distinct projections in $\{S' \cap \U_{\mathrm{emb}} : S' \in \sol_{\mathrm{opt}}\}$ is at most $(T - 1) + (T - 1) + 2 = 2T < 4{,}608{,}000\, L^3$. $\square$

---

## Section 3: Proof of Theorem 1 (Unconditional Non-Uniform $\NPS/\mathrm{poly}$ Counterexample)

**Theorem 1.** *There exists a problem $\Pi_0 \in \NPS/\mathrm{poly}$ (using polynomial-length advice $\alpha_M \in \{0,1\}^{O(M^4)}$ at total input length $M$) such that for $\Lambda := \Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0, \min)$ and its dual $\Lambda^D = \Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0^D, \max)$:*
1. *Both derived problems $\Pi_\Lambda$ and $\Pi_{\Lambda^D}$ lie in $\NPS/\mathrm{poly}$, are **$\NPS/\mathrm{poly}$-complete** (under $\mathsf{P}/\mathrm{poly}$ SE-reductions), and are **uniformly $\NPS$-hard** (under deterministic polynomial-time SE-reductions without advice); yet*
2. *Neither $\Lambda$ nor $\Lambda^D$ admits a polynomial-size (in particular, $\mathsf{P}$ or $\mathsf{P}/\mathrm{poly}$) TSE reduction from `0-Sat-L`.*

**Proof.**
**Construction of $\Pi_0 \in \NPS/\mathrm{poly}$:**
- **Instances $\I_0$:** All CNF formulas $\varphi$ of `Sat-L` (encoded in binary, length $L = |\varphi| \ge 1$, number of variables $N = N(\varphi) \le L$; if $N = 0$, $\sol_0(\varphi) := \sol_{\text{Sat-L}}(\varphi)$ with $\U(\varphi) := \emptyset$, which trivially has $|\sol_{\mathrm{opt}}| \le 1$). For $N \ge 1$, set $B := B_L = 2 \cdot 3^{r(L)} \in [10 L, 30 L)$ and $K := 2400 L^2$.
- **Advice string:** For each base length $L \ge 1$, let $h_L^* \in (\mathbb{F}_{2^{B_L}})^K \cong \{0,1\}^{B_L K}$ ($B_L K < 72{,}000\, L^3$ bits) be the seed constructed below, determining $P_{h_L^*}(X) = \sum_{j=0}^{K-1} (h_L^*)_j X^j$ over $\mathbb{F}_{2^{B_L}} = \mathbb{F}_2[x]/(P_{r(L)}(x))$ (Lemma 1). To obey the exact Karp–Lipton convention where advice depends solely on total input length $M$ (both for $\Pi_0$ with $M = |\varphi|$ and for $\Pi_\Lambda$ with $M = |(\varphi, w, t)| \ge |\varphi|$), define the bundled advice string at input length $M$ by $\alpha_M := (h_1^*, h_2^*, \dots, h_M^*)$, which has polynomial length $\sum_{L=1}^M B_L K_L < 72{,}000\, M^4 = O(M^4)$ bits. Given any input of total length $M$ containing a formula $\varphi$ of length $L \le M$, the verifier extracts block $h_L^*$ from $\alpha_M$ in polynomial time.
- **Universe & Solutions:** $\U(\varphi) := L_N \sqcup A_L$, and $\sol_0(\varphi) := \sol_0(\sol_{\text{Sat-L}}(\varphi), \tau_{h_L^*})$ where $\tau_{h_L^*}(S) := \mathrm{fold}(P_{h_L^*}(\mathrm{enc}_N(S)))$ for $S \in \mathcal{A}_N$ (note $N \le L < B_L$, so $\mathrm{enc}_N : \mathcal{A}_N \hookrightarrow \mathbb{F}_{2^{B_L}}$ is injective!).
- **Membership in $\NPS/\mathrm{poly}$:** Given $(\varphi, C)$ and advice $\alpha_{|\varphi|}$ (extracting $h_L^*$ for $L = |\varphi|$): accept immediately if $C \subseteq A_L$ and $|C| \ge B_L/2 + 1$; otherwise verify $S := C \cap L_N \in \sol_{\text{Sat-L}}(\varphi)$, evaluate $\tau_{h_L^*}(S)$ via Horner's rule over $\mathbb{F}_2[x]/(P_{r(L)}(x))$ in $\mathrm{poly}(L)$ time, and accept iff $C \cap A_L = \tau_{h_L^*}(S)$. Likewise, $\Pi_\Lambda$ and $\Pi_{\Lambda^D}$ lie in $\NPS/\mathrm{poly}$ using $\alpha_{|(\varphi, w, t)|}$.

**Existence of the universal good advice $h_L^*$:**
Draw $h_L \in (\mathbb{F}_{2^{B_L}})^K$ uniformly at random. For each **fixed** formula $\varphi$ of length $L$ with $N(\varphi) \ge 1$, the points $\{\mathrm{enc}_N(S) : S \in \mathcal{A}_N\}$ are distinct elements of $\mathbb{F}_{2^{B_L}}$, so the random evaluations $\{P_{h_L}(\mathrm{enc}_N(S)) : S \in \mathcal{A}_N\}$ are $K$-wise independent and uniform in $\mathbb{F}_{2^{B_L}}$ (by Vandermonde invertibility), hence $\{\tau_{h_L}(S)\}_{S \in \mathcal{A}_N}$ are $K$-wise independent with marginal $\mathcal{D}_{B_L}$.
By Lemma 5(1), $\Pr_{h_L}[\neg \mathcal{G}(\sol_{\text{Sat-L}}(\varphi))] < 2^{-1286 L^2}$. Since there are at most $2^L$ binary strings $\varphi$ of length $L$, a union bound gives
$$\Pr_{h_L}\Bigl[\exists \varphi \in \I_0 \cap \{0,1\}^L : \neg \mathcal{G}(\sol_{\text{Sat-L}}(\varphi))\Bigr] < 2^L \cdot 2^{-1286 L^2} \le 2^{-1285 L^2} < 1 \qquad (\forall L \ge 1).$$
Hence there exists a seed $h_L^* \in \{0,1\}^{B_L K}$ satisfying $\mathcal{G}(\sol_{\text{Sat-L}}(\varphi))$ **simultaneously for all $\varphi \in \I_0 \cap \{0,1\}^L$**.

**Proof of (1) ($\NPS/\mathrm{poly}$-completeness and uniform $\NPS$-hardness of $\Pi_\Lambda$ and $\Pi_{\Lambda^D}$):**
For $\Pi_\Lambda$, the uniform polynomial-time map $\varphi \mapsto (\varphi, w_0, t_0)$ with $w_0|_{L_N} \equiv 0$, $w_0|_{A_L} \equiv 1$, $t_0 := B_L / 2$ (and $w_0 = \emptyset, t_0 = 0$ if $N = 0$), paired with the identity embedding $\mathrm{id}_{L_N} : L_N \hookrightarrow L_N \sqcup A_L$, yields $\sol_{t_0}(\varphi, w_0, t_0) = \{S \cup \tau_{h_L^*}(S) : S \in \sol_{\text{Sat-L}}(\varphi)\}$, whose intersection with $L_N$ is $\sol_{\text{Sat-L}}(\varphi)$! Since `Sat-L` is uniformly $\NPS$-complete (`thm:cook-levin-lop`) — and also $\NPS/\mathrm{poly}$-complete under $\mathsf{P}/\mathrm{poly}$ SE-reductions (hardcoding the poly-size advice of any $\Pi' \in \NPS/\mathrm{poly}$ verifier into a Tseitin CNF formula whose satisfying assignments project bijectively onto $\sol'(I')$) — $\Pi_\Lambda$ is both uniformly $\NPS$-hard and $\NPS/\mathrm{poly}$-complete.
For $\Pi_{\Lambda^D}$ ($\sigma = \max$), map $\varphi \mapsto (\varphi, w_0, w_0(\U) - t_0) = (\varphi, w_0, B_L/2)$ paired with the literal-flip bijection $\mathrm{flip} : L_N \hookrightarrow L_N \sqcup A_L$ ($\ell_i \mapsto \bar\ell_i$, $\bar\ell_i \mapsto \ell_i$). By `lem:dual-lop`(2), $\sol^D_{B_L/2}(\varphi, w_0, B_L/2) = \{\U \setminus (S \cup \tau_{h_L^*}(S)) : S \in \sol_{\text{Sat-L}}(\varphi)\}$, and for every $S \in \mathcal{A}_N$, $(\U \setminus (S \cup \tau_{h_L^*}(S))) \cap L_N = L_N \setminus S = \mathrm{flip}(S)$. Thus $\Pi_{\Lambda^D}$ is likewise uniformly $\NPS$-hard and $\NPS/\mathrm{poly}$-complete.

**Proof of (2) (Failure of $\LOP$-completeness):**
Suppose $(g, f)$ is a polynomial-size TSE reduction from `0-Sat-L` to $\Lambda$, so $|g(\psi_m)| \le p(m)$ for a polynomial $p$ and all $m \ge 1$. For each $m \ge 1$, $I^* = (\varphi^*, w^*, t^*) = g(\psi_m)$ is a tight yes-instance of length $L := |\varphi^*| \le p(m)$ satisfying (P1)–(P3). If $N(\varphi^*) = 0$, $|\sol_{\mathrm{opt}}| \le 1 < 2^m$; if $N(\varphi^*) \ge 1$, Lemma 5(2) gives
$$2^m = |\{S' \cap \U_{\mathrm{emb}} : S' \in \sol_{\mathrm{opt}}(I^*)\}| \le 4{,}608{,}000\, L^3 \le 4{,}608{,}000\, p(m)^3,$$
which is false for all sufficiently large $m$ (since $2^m$ grows exponentially in $m$). By Section 1.5 (`lem:tse-dual`), the identical bound rules out any polynomial-size TSE reduction from `0-Sat-L` to $\Lambda^D$. $\square$

---

## Section 4: Proof of Theorem 2 (Double Relativization Refutation)

### Universal $\NPS^A$-Complete Base Problem $\Pi_{\mathrm{Univ}}^A$

For any oracle $A \subseteq \{0,1\}^*$, define $\Pi_{\mathrm{Univ}}^A = (\I_{\mathrm{Univ}}, \U_{\mathrm{Univ}}, \sol_{\mathrm{Univ}}^A)$ as follows:
- **Instances $\I_{\mathrm{Univ}}$:** Triples $I_0 = \langle M, x, 1^N \rangle$ ($N \ge 1$) encoded in a standard prefix-free binary format with $L := |I_0| > N$, where $M$ is a deterministic oracle Turing machine with a read-only input tape, a read-only witness tape, work tapes, and an oracle query tape.
- **Universe:** $\U_{\mathrm{Univ}}(I_0) := L_N = \{\ell_1, \bar\ell_1, \dots, \ell_N, \bar\ell_N\}$.
- **Solutions:** $\sol_{\mathrm{Univ}}^A(I_0)$ consists of all $S \in \mathcal{A}_N$ such that $M^A(x, b(S))$ accepts within at most $N$ computational steps, where $b(S) \in \{0,1\}^N$ is defined by $b(S)_i := \mathbf{1}[\ell_i \in S]$.

**Claim 4.1.** *For every oracle $A \subseteq \{0,1\}^*$, $\Pi_{\mathrm{Univ}}^A$ is $\NPS^A$-complete (via uniform polynomial-time SE-reductions without oracle calls).*

*Proof.* Clearly $\Pi_{\mathrm{Univ}}^A \in \NPS^A$ (simulate $M^A(x, b(S))$ for $N$ steps). Let $\Pi' = (\I', \U', \sol') \in \NPS^A$ have instance recognition, universe construction, and verifier $V^A(I', C)$ all bounded by a polynomial $p(|I'|)$, with $|\U'(I')| = q \le p(|I'|)$ (elements $u_1, \dots, u_q$). Let $M_V$ be the fixed oracle TM that, on input $(I', b)$ with $b \in \{0,1\}^N$, **ignores** all witness bits $b_{q+1}, \dots, b_N$: it verifies $I' \in \I'$, constructs $\U'(I') = \{u_1, \dots, u_q\}$, reads only the first $q$ bits $b_1, \dots, b_q$ of $b$, and runs $V^A(I', \{u_i : 1 \le i \le q,\; b_i = 1\})$. Because $M_V$ never scans past position $q$ of the witness tape, its total step count is bounded by a fixed polynomial $q_V(|I'|) \ge q$ completely independent of $N$. Setting $N := q_V(|I'|) + 1 \ge q$ (note $N \ge 1$ even when $q = 0$), $g(I') := \langle M_V, I', 1^N \rangle$, and $f_{I'}(u_i) := \ell_i \in L_N$ ($1 \le i \le q$) gives an injective $f_{I'}$ with $\U_{\mathrm{emb}} = \{\ell_1, \dots, \ell_q\}$ (empty if $q = 0$). Leaving $b_{q+1}, \dots, b_N$ unrestricted means $S \in \sol_{\mathrm{Univ}}^A(g(I'))$ iff $\{u_i : \ell_i \in S \cap \U_{\mathrm{emb}}\} \in \sol'(I')$, so $\{S \cap \U_{\mathrm{emb}} : S \in \sol_{\mathrm{Univ}}^A(g(I'))\} = \{f_{I'}(C) : C \in \sol'(I')\}$ holds identically (including $q = 0$). $\square$

---

### Theorem 2A (Probability-$1$ Random Oracle Refutation, where $\mathsf{P}^{\mathcal{O}} \neq \mathsf{NP}^{\mathcal{O}}$)

**Theorem 2A.** *Let $\mathcal{O} \subseteq \{0,1\}^*$ be a uniformly random Boolean oracle (for which $\mathsf{P}^{\mathcal{O}} \neq \mathsf{NP}^{\mathcal{O}}$ with probability $1$ by Bennett–Gill 1981). With probability $1$ over $\mathcal{O}$, there exists $\Pi_0^{\mathcal{O}} \in \NPS^{\mathcal{O}}$ such that for $\Lambda^{\mathcal{O}} := \Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0^{\mathcal{O}}, \min)$ and its dual $(\Lambda^{\mathcal{O}})^D$ ($\sigma = \max$):*
1. *Both derived problems $\Pi_{\Lambda^{\mathcal{O}}}$ and $\Pi_{(\Lambda^{\mathcal{O}})^D}$ are $\NPS^{\mathcal{O}}$-complete; yet*
2. *Neither $\Lambda^{\mathcal{O}}$ nor $(\Lambda^{\mathcal{O}})^D$ admits a polynomial-size (in particular, $\mathsf{P}^{\mathcal{O}}$ or $\mathsf{P}^{\mathcal{O}}/\mathrm{poly}$) TSE reduction from `0-Sat-L`.*

**Proof.**
For each $I_0 = \langle M, x, 1^N \rangle \in \I_{\mathrm{Univ}}$ of length $L = |I_0| > N \ge 1$, set $B := B_L \in [10 L, 30 L)$ and $\U(I_0) := L_N \sqcup A_L$. Let $\mathrm{enc}(I_0)$ be a prefix-free binary encoding of $I_0$ (e.g. doubling each bit and terminating with `01`, so $|\mathrm{enc}(I_0)| = 2L + 2$). For each $S \in \mathcal{A}_N$ and $j \in \{0, \dots, B - 1\}$, define the oracle query string
$$\mathrm{key}(I_0, S, j) := 1 \,\|\, \mathrm{enc}(I_0) \,\|\, b(S) \,\|\, \mathrm{bin}_{\lceil \log_2 B \rceil}(j).$$
Define the raw tag subset $R^{\mathcal{O}}(I_0, S) := \{a_{j+1} \in A_L : \mathcal{O}(\mathrm{key}(I_0, S, j)) = 1\}$, folded tag $\tau^{\mathcal{O}}(I_0, S) := \mathrm{fold}(R^{\mathcal{O}}(I_0, S))$, and
$$\sol_0^{\mathcal{O}}(I_0) := \sol_0\bigl(\sol_{\mathrm{Univ}}^{\mathcal{O}}(I_0),\, \tau^{\mathcal{O}}(I_0, \cdot)\bigr) = \{S \cup \tau^{\mathcal{O}}(I_0, S) : S \in \sol_{\mathrm{Univ}}^{\mathcal{O}}(I_0)\} \cup \mathcal{J}_L.$$

- **Membership in $\NPS^{\mathcal{O}}$ and $\NPS^{\mathcal{O}}$-completeness of $\Pi_{\Lambda^{\mathcal{O}}}, \Pi_{(\Lambda^{\mathcal{O}})^D}$:**
  Checking $C \in \sol_0^{\mathcal{O}}(I_0)$ requires at most $N$ steps of $M^{\mathcal{O}}$ plus $B = O(L)$ oracle queries $\mathrm{key}(I_0, S, j)$, all in $\mathrm{poly}(L)$ time. Mapping $I_0 \mapsto (I_0, w_0, B_L/2)$ with $w_0|_{L_N} \equiv 0, w_0|_{A_L} \equiv 1$ and $\mathrm{id}_{L_N}$ (resp. $\mathrm{flip}$ for $(\Lambda^{\mathcal{O}})^D$) SE-reduces $\Pi_{\mathrm{Univ}}^{\mathcal{O}}$ to $\Pi_{\Lambda^{\mathcal{O}}}$ (resp. $\Pi_{(\Lambda^{\mathcal{O}})^D}$), which is therefore $\NPS^{\mathcal{O}}$-complete by Claim 4.1.

- **Exact Independence & Borel–Cantelli Capacity Bound:**
  Fix any $I_0 = \langle M, x, 1^N \rangle \in \I_{\mathrm{Univ}}$ of length $L > N$.
  1. Every query made by $M^{\mathcal{O}}(x, b(S'))$ during its $N$-step computation has length $\le N$, whereas $|\mathrm{key}(I_0, S, j)| > 2L + N > N$. Thus $\mathcal{M}^{\mathcal{O}}(I_0) := \sol_{\mathrm{Univ}}^{\mathcal{O}}(I_0)$ is a deterministic function of $\mathcal{O}|_{\{0,1\}^{\le N}}$.
  2. Because $\mathrm{enc}(I_0)$ is prefix-free and $I_0$ determines $N$ and $B_L$, the map $(S, j) \mapsto \mathrm{key}(I_0, S, j)$ is injective on $\mathcal{A}_N \times \{0, \dots, B_L - 1\}$, and all these keys have length $> N$.
  3. Conditioned on **any** realization of $\mathcal{O}|_{\{0,1\}^{\le N}}$, $\mathcal{M}^{\mathcal{O}}(I_0)$ is fixed while $\{\tau^{\mathcal{O}}(I_0, S)\}_{S \in \mathcal{A}_N}$ are **mutually independent** (a fortiori, $K$-wise independent for $K = 2400 L^2$) draws from $\mathcal{D}_{B_L}$!

  By Lemma 5(1), $\Pr_{\mathcal{O}}[\neg \mathcal{G}(\mathcal{M}^{\mathcal{O}}(I_0)) \mid \mathcal{O}|_{\{0,1\}^{\le N}}] < 2^{-1286 L^2}$; taking expectation over $\mathcal{O}|_{\{0,1\}^{\le N}}$ removes the conditioning. Taking a union bound over all $\le 2^L$ instances $I_0 \in \I_{\mathrm{Univ}} \cap \{0,1\}^L$ gives
  $$\Pr_{\mathcal{O}}\bigl[\exists I_0 \in \I_{\mathrm{Univ}} \cap \{0,1\}^L : \neg \mathcal{G}(\mathcal{M}^{\mathcal{O}}(I_0))\bigr] < 2^L \cdot 2^{-1286 L^2} \le 2^{-1285 L^2}.$$
  Since $\sum_{L=1}^{\infty} 2^{-1285 L^2} < \infty$, the First Borel–Cantelli Lemma guarantees that with probability $1$ over $\mathcal{O}$, there exists a finite threshold $L_0(\mathcal{O})$ such that $\mathcal{G}(\mathcal{M}^{\mathcal{O}}(I_0))$ holds for **every** $I_0 \in \I_{\mathrm{Univ}}$ of length $L \ge L_0(\mathcal{O})$.
  Let $C(\mathcal{O}) := \max\{2^{|I_0|} + 2 : |I_0| < L_0(\mathcal{O})\} < \infty$. On this probability-$1$ event, by Lemma 5(2) (and Lemma 2 for $|I_0| < L_0(\mathcal{O})$), **every** tight instance $(I_0^*, w^*, t^*)$ of $\Lambda^{\mathcal{O}}$ satisfying (P1)–(P2) for $\psi_m$ ($m \ge 1$) produces at most $\max(C(\mathcal{O}),\; 4{,}608{,}000\, |I_0^*|^3)$ distinct `Sat-L` projections. No polynomial-size TSE reduction $(g, f)$ (even adaptive and uncomputable!) can match $2^m$ projections for large $m$. By Section 1.5 (`lem:tse-dual`), the same holds for $(\Lambda^{\mathcal{O}})^D$. $\square$

---

### Theorem 2B (Explicit Deterministic $\mathrm{TQBF}$ Oracle Refutation, where $\mathsf{P}^{\mathrm{TQBF}} = \mathsf{NP}^{\mathrm{TQBF}} = \mathsf{PSPACE}^{\mathrm{TQBF}}$)

**Theorem 2B.** *Let $A := \mathrm{TQBF}$ (for which $\mathsf{P}^{\mathrm{TQBF}} = \mathsf{NP}^{\mathrm{TQBF}} = \mathsf{PSPACE}^{\mathrm{TQBF}}$). There exists an explicit problem $\Pi_0^{\mathrm{TQBF}} \in \NPS^{\mathrm{TQBF}}$ such that for $\Lambda^{\mathrm{TQBF}} := \Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0^{\mathrm{TQBF}}, \min)$ and its dual $(\Lambda^{\mathrm{TQBF}})^D$ ($\sigma = \max$):*
1. *Both derived problems $\Pi_{\Lambda^{\mathrm{TQBF}}}$ and $\Pi_{(\Lambda^{\mathrm{TQBF}})^D}$ are $\NPS^{\mathrm{TQBF}}$-complete; yet*
2. *Neither $\Lambda^{\mathrm{TQBF}}$ nor $(\Lambda^{\mathrm{TQBF}})^D$ admits a polynomial-size (in particular, $\mathsf{P}^{\mathrm{TQBF}}$ or $\mathsf{P}^{\mathrm{TQBF}}/\mathrm{poly}$) TSE reduction from `0-Sat-L`.*

**Proof.**
Fix $I_0 = \langle M, x, 1^N \rangle \in \I_{\mathrm{Univ}}$ of length $L = |I_0| > N \ge 1$, and set $B := B_L \in [10 L, 30 L)$, $D := 2N + B \le 32 L - 2$, $K := 2400 L^2$, $T := 32 B K$, and $W_{\max} := (D + 1)^{D + 1}$. Write $\mathcal{M}(I_0) := \sol_{\mathrm{Univ}}^{\mathrm{TQBF}}(I_0)$.

Call a seed $h \in (\mathbb{F}_{2^B})^K \cong \{0,1\}^{BK}$ **good for $I_0$** if, writing $\tau_h(S) := \mathrm{fold}(P_h(\mathrm{enc}_N(S)))$ over $\mathbb{F}_{2^B} = \mathbb{F}_2[x]/(P_{r(L)}(x))$, for **every** bounded integer pair $(\tilde w, \tilde t) \in \{0, \dots, W_{\max}\}^{D+1}$ with $k(\tilde w) \ge B/2 - 1$:
- either there exists $S \in \mathcal{M}(I_0)$ with $\tilde w(S \cup \tau_h(S)) < \tilde t$, OR
- both $\#\{S \in \mathcal{M}(I_0) : \tilde w(S) = \tilde t,\; \tilde w(\tau_h(S)) = 0\} < T$ and $\#\{S \in \mathcal{M}(I_0) : \tilde w(S) < \tilde t,\; \tilde w(S \cup \tau_h(S)) = \tilde t\} < T$.

**Step 1 (Existence & Equivalence with $\mathcal{G}(\mathcal{M}(I_0))$):**
By Lemma 4(2), every $(w^*, t^*) \in \mathbb{Z}_{\ge 0}^{D+1}$ with $k(w^*) \ge B/2 - 1$ shares its exact tuple $(Z, E, L, G)$ with some $(\tilde w, \tilde t) \in \{0, \dots, W_{\max}\}^{D+1}$ (also having $k(\tilde w) = k(w^*) \ge B/2 - 1$). Since the conditions above depend solely on $(Z, E, L, G)$, a seed $h$ is good for $I_0$ **if and only if** $\tau_h$ satisfies $\mathcal{G}(\mathcal{M}(I_0))$ of Lemma 5! By Lemma 5(1), $\Pr_h[\mathcal{G}(\mathcal{M}(I_0))] > 1 - 2^{-1286 L^2} > 0$, so the **lexicographically first good seed** $h^*(I_0) \in \{0,1\}^{BK}$ is uniquely well-defined for every $I_0 \in \I_{\mathrm{Univ}}$.

**Step 2 (Prefix-Extension Language is in $\mathsf{PSPACE}$):**
Define $Q_{\mathrm{pref}} := \{(I_0, p) : I_0 \in \I_{\mathrm{Univ}},\; |p| \le B_L K_L,\; \exists h \in \{0,1\}^{B_L K_L} \text{ extending } p \text{ that is good for } I_0\}$.
We verify $Q_{\mathrm{pref}} \in \mathsf{DSPACE}(O(L^3)) \subseteq \mathsf{PSPACE}$:
1. Testing $S \in \mathcal{M}(I_0)$ simulates $M^{\mathrm{TQBF}}(x, b(S))$ for at most $N < L$ steps, answering each $\mathrm{TQBF}$ query $\Phi$ (of length $|\Phi| \le N$) recursively in $O(N)$ deterministic space without an oracle — total space $O(L)$.
2. Iterating over all $h \in \{0,1\}^{BK}$ extending $p$ uses a single $BK$-bit counter ($O(L^3)$ space); evaluating $\tau_h(S)$ via Horner's rule over $\mathbb{F}_2[x]/(P_{r(L)}(x))$ uses $O(B) = O(L)$ working space.
3. Each bounded integer entry $\tilde w_j, \tilde t \in \{0, \dots, (D+1)^{D+1}\}$ takes $O(D \log D) = O(L \log L)$ bits, so iterating over all $(\tilde w, \tilde t) \in \{0, \dots, W_{\max}\}^{D+1}$ uses a single counter of $(D+1) \cdot O(L \log L) = O(L^2 \log L)$ bits.
4. For each $(\tilde w, \tilde t)$, scanning $S \in \mathcal{A}_N$ ($N$-bit counter) and maintaining the two counts up to $T = O(L^3)$ uses $O(L^2 \log L)$ space.

Total deterministic space is $O(L^3)$. By the $\mathsf{PSPACE}$-completeness of $\mathrm{TQBF}$, there exists a deterministic polynomial-time reduction $R_{\mathrm{pref}}$ mapping $(I_0, p)$ to a QBF formula $R_{\mathrm{pref}}(I_0, p)$ of size $\mathrm{poly}(L)$ such that $(I_0, p) \in Q_{\mathrm{pref}} \iff R_{\mathrm{pref}}(I_0, p) \in \mathrm{TQBF}$.

**Step 3 ($\Pi_0^{\mathrm{TQBF}} \in \NPS^{\mathrm{TQBF}}$, $\NPS^{\mathrm{TQBF}}$-completeness, and Refutation of $\LOP^{\mathrm{TQBF}}$-completeness):**
Define $\sol_0^{\mathrm{TQBF}}(I_0) := \sol_0(\mathcal{M}(I_0), \tau_{h^*(I_0)})$. Given $(I_0, C)$, the polynomial-time oracle verifier $V^{\mathrm{TQBF}}(I_0, C)$:
1. Accepts immediately if $C \subseteq A_L$ and $|C| \ge B/2 + 1$.
2. Otherwise checks $S := C \cap L_N \in \mathcal{M}(I_0)$ in $O(N)$ time using the $\mathrm{TQBF}$ oracle directly.
3. Recovers $h^*(I_0)$ bit-by-bit in $BK = O(L^3)$ adaptive $\mathrm{TQBF}$ queries: initialize $p \leftarrow \varepsilon$; for $i = 1, \dots, BK$, query $R_{\mathrm{pref}}(I_0, p \| 0) \in \mathrm{TQBF}$ and set $p \leftarrow p \| 0$ if YES, else $p \leftarrow p \| 1$. (By Step 1, $h^*(I_0)$ exists, so induction preserves $(I_0, p) \in Q_{\mathrm{pref}}$ and recovers $h^*(I_0)$.)
4. Computes $\tau_{h^*(I_0)}(S)$ in $\mathrm{poly}(L)$ time and accepts iff $C \cap A_L = \tau_{h^*(I_0)}(S)$.

Thus $\Pi_0^{\mathrm{TQBF}} \in \NPS^{\mathrm{TQBF}}$. Exactly as in Theorem 2A, mapping $I_0 \mapsto (I_0, w_0, B_L/2)$ with $\mathrm{id}_{L_N}$ (resp. $\mathrm{flip}$) establishes $\NPS^{\mathrm{TQBF}}$-completeness of $\Pi_{\Lambda^{\mathrm{TQBF}}}$ and $\Pi_{(\Lambda^{\mathrm{TQBF}})^D}$ via Claim 4.1. Finally, because $h^*(I_0)$ satisfies $\mathcal{G}(\mathcal{M}(I_0))$ for **every** $I_0 \in \I_{\mathrm{Univ}}$, Lemma 5(2) guarantees that every tight target $(I_0^*, w^*, t^*)$ of $\psi_m$ ($m \ge 1$) produces at most $4{,}608{,}000\, |I_0^*|^3$ distinct `Sat-L` projections, ruling out any polynomial-size TSE reduction from `0-Sat-L` to $\Lambda^{\mathrm{TQBF}}$ or $(\Lambda^{\mathrm{TQBF}})^D$. $\square$

---

## Section 5: Proof of Theorem 3 (Unconditional Bit-Scaling Turing Reduction)

For any $\Lambda = \Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0, \sigma)$ ($\sigma \in \{\min, \max\}$), define its **tight-decision promise problem** $(L_{\mathrm{tight}}, L_{\mathrm{no}})$ by
$$L_{\mathrm{tight}} := \{I = (I_0, w, t) : t \text{ is tight for } I\}, \qquad L_{\mathrm{no}} := \{I = (I_0, w, t) : \sol_t(I) = \emptyset\}.$$
Note $L_{\mathrm{tight}} \cap L_{\mathrm{no}} = \emptyset$. A language $C$ *solves* $(L_{\mathrm{tight}}, L_{\mathrm{no}})$ if $L_{\mathrm{tight}} \subseteq C$ and $L_{\mathrm{no}} \cap C = \emptyset$.

**Theorem 3.** *For every $\Pi_0 \in \NPS$ and $\sigma \in \{\min, \max\}$, the decision language $L_\Lambda := \{I : \sol_t(I) \neq \emptyset\}$ of $\Lambda = \Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0, \sigma)$ reduces via a deterministic polynomial-time Turing reduction to $(L_{\mathrm{tight}}, L_{\mathrm{no}})$: on input $(I_0, w, t)$ with $n := |\U(I_0)|$ and $W := \max_{u \in \U(I_0)} w(u)$ ($W := 0$ if $n = 0$), the reduction makes at most $1 + n (\lfloor \log_2 \max(W, 1) \rfloor + 1)$ queries, **every one of which strictly belongs to $L_{\mathrm{tight}} \cup L_{\mathrm{no}}$**. Consequently, whenever $L_\Lambda$ is $\NP$-hard:*
1. *No language in $\mathsf{P}$ solves $(L_{\mathrm{tight}}, L_{\mathrm{no}})$ unless $\mathsf{P} = \mathsf{NP}$;*
2. *No language in $\mathsf{NP} \cap \mathsf{coNP}$ solves $(L_{\mathrm{tight}}, L_{\mathrm{no}})$ unless $\mathsf{NP} = \mathsf{coNP}$.*

**Proof.**
**Case $\sigma = \min$:**
Given $(I_0, w, t)$:
1. If $t < 0$, return NO immediately (since $w \ge 0$).
2. **Feasibility check:** Query $q_0 := (I_0, \mathbf{0}, 0)$. If $\sol_0(I_0) = \emptyset$, then $q_0 \in L_{\mathrm{no}}$ and the oracle answers NO (return NO immediately). If $\sol_0(I_0) \neq \emptyset$, then $\min_{S \in \sol_0(I_0)} \mathbf{0}(S) = 0$, so $q_0 \in L_{\mathrm{tight}}$ and the oracle answers YES.
3. Now $\sol_0(I_0) \neq \emptyset$. If $W = 0$ (including $n = 0$), then $z^* := \min_{S \in \sol_0(I_0)} w(S) = 0 \le t$, so return YES.
4. Otherwise $W \ge 1$; set $K := \lfloor \log_2 W \rfloor + 1$, so $2^K > W$. For each $k \in \{0, 1, \dots, K\}$, define $w^{(k)}(u) := \lfloor w(u) / 2^k \rfloor \in \mathbb{Z}_{\ge 0}$ and $z_k := \min_{S \in \sol_0(I_0)} w^{(k)}(S)$.
   - Since $w^{(K)} \equiv 0$, we know $z_K = 0$.
   - For each $k = K - 1, K - 2, \dots, 0$: writing $w^{(k)}(u) = 2 w^{(k+1)}(u) + b_k(u)$ with $b_k(u) \in \{0, 1\}$, every $S \in \sol_0(I_0)$ satisfies
     $$2 w^{(k+1)}(S) \le w^{(k)}(S) = 2 w^{(k+1)}(S) + b_k(S) \le 2 w^{(k+1)}(S) + n.$$
     Taking $\min_{S \in \sol_0(I_0)}$ across both bounds gives $2 z_{k+1} \le z_k \le 2 z_{k+1} + n$.
   - Scan $r = 0, 1, \dots, n - 1$ in **strictly increasing order** and query $q_{k,r} := (I_0, w^{(k)}, 2 z_{k+1} + r)$:
     - While $2 z_{k+1} + r < z_k$, we have $q_{k,r} \in L_{\mathrm{no}}$ (returns NO).
     - At the first $r$ with $2 z_{k+1} + r = z_k$, we have $q_{k,r} \in L_{\mathrm{tight}}$ (returns YES); record $z_k := 2 z_{k+1} + r$ and **break immediately** (never querying any threshold $> z_k$).
     - If all $r \in \{0, \dots, n - 1\}$ return NO, then necessarily $z_k = 2 z_{k+1} + n$.
5. After $k = 0$, we have the exact optimum $z^* = z_0$; return YES iff $z^* \le t$.

Every query lies in $L_{\mathrm{tight}} \cup L_{\mathrm{no}}$; total queries $\le 1 + n K = 1 + n(\lfloor \log_2 W \rfloor + 1)$; and all weights $w^{(k)}$ lie in $\mathbb{Z}_{\ge 0}^{\U(I_0)}$.

**Case $\sigma = \max$:**
Apply the identical algorithm with three symmetric modifications: (i) if $t \le 0$, query $(I_0, \mathbf{0}, 0)$ and return its answer (since $w \ge 0$, $\sol_t \neq \emptyset \iff \sol_0 \neq \emptyset$); (ii) in Step 3 (now $t > 0$ and $\sol_0(I_0) \neq \emptyset$), if $W = 0$ (including $n = 0$), then $z^* = 0 < t$, so return NO (equivalently, return YES iff $z^* \ge t$); (iii) in Step 4, with $z_k := \max_{S \in \sol_0(I_0)} w^{(k)}(S)$, we STILL have $2 z_{k+1} \le z_k \le 2 z_{k+1} + n$, and scanning $r = n, n - 1, \dots, 1$ in **strictly decreasing order** queries $(I_0, w^{(k)}, 2 z_{k+1} + r) \in L_{\mathrm{no}}$ while $2 z_{k+1} + r > z_k$, halts at the first YES ($2 z_{k+1} + r = z_k \in L_{\mathrm{tight}}$), and sets $z_k := 2 z_{k+1}$ if all $n$ queries return NO. Finally return YES iff $z_0 \ge t$.

**Complexity consequences:** If a language $C \in \mathsf{P}$ solves $(L_{\mathrm{tight}}, L_{\mathrm{no}})$, then $L_\Lambda \in \mathsf{P}^C = \mathsf{P}$ (collapsing $\mathsf{P} = \mathsf{NP}$ when $L_\Lambda$ is $\NP$-hard). If $C \in \mathsf{NP} \cap \mathsf{coNP}$ solves $(L_{\mathrm{tight}}, L_{\mathrm{no}})$, then $L_\Lambda \in \mathsf{P}^{\mathsf{NP} \cap \mathsf{coNP}} = \mathsf{NP} \cap \mathsf{coNP}$ (since an $\NP$ machine can guess all oracle answers together with their $\NP$ or $\coNP$ certificates, and symmetrically for $\coNP$), collapsing $\mathsf{NP} = \mathsf{coNP}$ when $L_\Lambda$ is $\NP$-hard. $\square$

---

## Section 6: Proof of Theorem 4 (Exact Polyhedral & Algebraic Structural Thresholds)

**Theorem 4.**
*(a) (Exact Fixed-Instance Cardinality Dichotomy)*
1. *For every finite universe $\U$, feasible family $\sol_0 \subseteq 2^{\U}$, weight vector $w_0 \in \mathbb{Z}_{\ge 0}^{\U}$, and threshold $t_0 \in \mathbb{Z}$ such that $\mathcal{T} := \sol_{t_0}(\sol_0, w_0) = \{S \in \sol_0 : w_0(S) \le t_0\}$ has size $|\mathcal{T}| \in \{1, 2\}$, there **unconditionally exists** $w^* \in \mathbb{Z}_{\ge 0}^{\U}$ such that $\arg\min_{S \in \sol_0} w^*(S) = \mathcal{T}$.*
2. *At $|\mathcal{T}| = 3$, this fails unconditionally even for constant-cardinality 1-hot `Sat-L` assignments ($N = 2$): on $\U = \{\ell_1, \bar\ell_1, \ell_2, \bar\ell_2\}$ with $\sol_0 = \mathcal{A}_2$, $w_0(\ell_1) = w_0(\ell_2) = 1$, $w_0(\bar\ell_1) = w_0(\bar\ell_2) = 0$, and $t_0 = 1$, we have $\mathcal{T} = \{\{\bar\ell_1,\bar\ell_2\}, \{\bar\ell_1,\ell_2\}, \{\ell_1,\bar\ell_2\}\}$ ($|\mathcal{T}| = 3$), yet **no** real weight vector $w^* \in \mathbb{R}^4$ satisfies $\arg\min_{S \in \sol_0} w^*(S) = \mathcal{T}$.*

*(b) (1-Hot Symmetrization Theorem)*
*Let $\U = L_N \sqcup A$, $\sol_0 \subseteq 2^{\U}$, $w_0 \in \mathbb{Z}_{\ge 0}^{\U}$, and $t_0 \in \mathbb{Z}$. Suppose $\mathcal{T} := \{S \in \sol_0 : w_0(S) \le t_0\}$ is non-empty, satisfies $\mathcal{T} \subseteq \mathcal{A}_N$ (pure 1-hot assignments with empty $A$-part), and $t_0 \ge T_{\mathrm{sym}} := \sum_{k=1}^N \max(w_0(\ell_k), w_0(\bar\ell_k))$. Then the explicit non-negative integral weight vector*
$$w^*(\ell_k) = w^*(\bar\ell_k) := \max\bigl(w_0(\ell_k), w_0(\bar\ell_k)\bigr) \quad (1 \le k \le N), \qquad w^*(a) := w_0(a) \quad (a \in A)$$
*satisfies $\arg\min_{S \in \sol_0} w^*(S) = \mathcal{T}$.*

*(c) (Unconditional Total Balanced-Polymorphism Impossibility)*
*Let $k \ge 1, m \ge 1$, and let $\Phi_1, \dots, \Phi_m : \{0, 1\}^k \to \{0, 1\}$ be Boolean operations, **none** of which is a coordinate projection $b \mapsto b_i$, satisfying a linear balance identity*
$$\sum_{j=1}^m d_j \Phi_j(b) = \sum_{i=1}^k c_i b_i \qquad (\forall b \in \{0, 1\}^k)$$
*with positive reals $c_1, \dots, c_k > 0$, $d_1, \dots, d_m > 0$, and $\sum_{j=1}^m d_j = \sum_{i=1}^k c_i$ (examples: $(\land, \lor)$ with $c_1=c_2=d_1=d_2=1$; $(\mathrm{Maj}_3, \oplus_3)$ with $d_1=2, d_2=1, c_i=1$; or all sorted thresholds $(\mathrm{Th}_1^k, \dots, \mathrm{Th}_k^k)$ for $k \ge 2$ with $c_i=d_j=1$). If $\Pi_0 = (\I_0, \U, \sol_0) \in \NPS$ has the property that every $\sol_0(I_0)$ is closed coordinatewise under $\Phi_1, \dots, \Phi_m$, then for both $\sigma \in \{\min, \max\}$, the derived problem $\Pi_\Lambda$ of $\Lambda_{\mathbb{Z}_{\ge 0}}(\Pi_0, \sigma)$ is **unconditionally NOT $\NPS$-complete** (it admits no SE-reduction — not even an uncomputable one — from `Sat-L`).*

**Proof.**
**(a.1)** If $|\mathcal{T}| = 1$, say $\mathcal{T} = \{S_1\}$, then setting $w^*(u) := 0$ for $u \in S_1$ and $w^*(u) := 1$ for $u \notin S_1$ gives $w^*(S_1) = 0$; any $S' \in \sol_0 \setminus \{S_1\}$ satisfies $w_0(S') \ge t_0 + 1 > w_0(S_1)$ so $S' \not\subseteq S_1$ (as $w_0 \ge 0$), hence $w^*(S') \ge 1 > 0$.
Now suppose $\mathcal{T} = \{S_1, S_2\}$ ($S_1 \neq S_2$), with $w_0(S_1) \le w_0(S_2) \le t_0$ without loss of generality. We construct $w^* \in \mathbb{Z}_{\ge 0}^{\U}$ explicitly:
- *Case 1 ($S_1 \subsetneq S_2$ or $S_2 \subsetneq S_1$):* Let $S_{\max}$ be the larger of the two sets. Set $w^*(u) := 0$ for $u \in S_{\max}$ and $w^*(u) := 1$ for $u \notin S_{\max}$. Then $w^*(S_1) = w^*(S_2) = 0$. Every $S' \in \sol_0 \setminus \mathcal{T}$ satisfies $w_0(S') \ge t_0 + 1 > w_0(S_{\max})$, so $S' \not\subseteq S_{\max}$ (since $w_0 \ge 0$), hence $w^*(S') \ge 1 > 0$.
- *Case 2 ($S_1$ and $S_2$ are incomparable):* Choose any element $u_0 \in S_1 \setminus S_2$ and define $w^* := w_0 + (w_0(S_2) - w_0(S_1)) \cdot \mathbf{1}_{\{u_0\}} \in \mathbb{Z}_{\ge 0}^{\U}$. Then $w^*(S_1) = w_0(S_1) + (w_0(S_2) - w_0(S_1)) = w_0(S_2) = w^*(S_2) \le t_0$. Moreover, $w^* \ge w_0$ coordinatewise, so every $S' \in \sol_0 \setminus \mathcal{T}$ satisfies $w^*(S') \ge w_0(S') \ge t_0 + 1 > w^*(S_1)$.

In both cases, $\arg\min_{S \in \sol_0} w^*(S) = \{S_1, S_2\} = \mathcal{T}$.

**(a.2)** Set $S_1 := \{\bar\ell_1, \bar\ell_2\}$, $S_2 := \{\bar\ell_1, \ell_2\}$, $S_3 := \{\ell_1, \bar\ell_2\}$, and $S' := \{\ell_1, \ell_2\}$. Then $w_0(S_1) = 0, w_0(S_2) = w_0(S_3) = 1 \le t_0 < 2 = w_0(S')$, so $\sol_{t_0}(w_0) = \{S_1, S_2, S_3\}$. Yet $\mathbf{1}_{S_2} + \mathbf{1}_{S_3} - \mathbf{1}_{S_1} = \mathbf{1}_{S'}$ holds identically, so for any $w^* \in \mathbb{R}^4$, $w^*(S_1) = w^*(S_2) = w^*(S_3) = t^*$ forces $w^*(S') = t^* + t^* - t^* = t^*$.

**(b)** Note $w^* \ge w_0$ coordinatewise on $L_N \sqcup A$. For every $S \in \mathcal{T} \subseteq \mathcal{A}_N$, $S$ contains no element of $A$ and exactly one of $\{\ell_k, \bar\ell_k\}$ per $k$, so $w^*(S) = \sum_{k=1}^N \max(w_0(\ell_k), w_0(\bar\ell_k)) = T_{\mathrm{sym}}$. For every $S' \in \sol_0 \setminus \mathcal{T}$, we have $w^*(S') \ge w_0(S') \ge t_0 + 1 > T_{\mathrm{sym}}$. Hence $\arg\min_{S \in \sol_0} w^*(S) = \mathcal{T}$.

**(c)** Note that $k \ge 2$ (for $k = 1$, $c_1 b_1 = \sum d_j \Phi_j(b_1)$ with $c_1 = \sum d_j$ and $d_j > 0$ forces $\Phi_j(0) = 0$ and $\Phi_j(1) = 1$, i.e., $\Phi_j(b_1) = b_1$, a projection). Let $\varphi_k$ be the finite `Sat-L` CNF formula on $2^k$ variables $\{x_v : v \in \{0, 1\}^k\}$ whose satisfying assignments are precisely the $k$ coordinate-projection assignments $A^{(1)}, \dots, A^{(k)} \in \{0,1\}^{2^k}$ defined by $A^{(i)}_v := v_i$ (constructed explicitly by including one falsifying clause for each $B \in \{0,1\}^{2^k} \setminus \{A^{(1)}, \dots, A^{(k)}\}$).
Suppose for contradiction that $(g, f)$ is an SE-reduction from `Sat-L` to $\Pi_\Lambda$, and let $I = (I_0, w_0, t_0) := g(\varphi_k)$ with $f = f_{\varphi_k}$. For each $i \in \{1, \dots, k\}$, pick $S_i \in \sol_{t_0}(I)$ whose projection onto $\U_{\mathrm{emb}} = f(L(\varphi_k))$ equals $f(A^{(i)})$. By closure of $\sol_0(I_0)$, every $T_j := \Phi_j(S_1, \dots, S_k)$ ($1 \le j \le m$) lies in $\sol_0(I_0)$. On the positive embedded literals $\{f(x_v) : v \in \{0,1\}^k\}$, the indicator of $T_j$ at coordinate $f(x_v)$ is
$$\Phi_j\bigl((S_1)_{f(x_v)}, \dots, (S_k)_{f(x_v)}\bigr) = \Phi_j(v_1, \dots, v_k) = \Phi_j(v).$$
Because $\Phi_j$ is **not** any coordinate projection $v \mapsto v_i$, the restriction of $T_j$ to $\{f(x_v)\}$ differs from that of $f(A^{(i)})$ for every $i \in \{1, \dots, k\}$. Hence $T_j \cap \U_{\mathrm{emb}} \notin \{f(A^{(1)}), \dots, f(A^{(k)})\} = \{S \cap \U_{\mathrm{emb}} : S \in \sol_{t_0}(I)\}$, forcing $T_j \notin \sol_{t_0}(I)$ for **every** $j \in \{1, \dots, m\}$.
- If $\sigma = \min$: $w_0(S_i) \le t_0$ ($\forall i$) and $w_0(T_j) > t_0$ ($\forall j$). Summing the identity $\sum_j d_j \mathbf{1}_{T_j} = \sum_i c_i \mathbf{1}_{S_i}$ against $w_0$ gives
  $$\Bigl(\sum_{i=1}^k c_i\Bigr) t_0 \ge \sum_{i=1}^k c_i w_0(S_i) = \sum_{j=1}^m d_j w_0(T_j) > \Bigl(\sum_{j=1}^m d_j\Bigr) t_0 = \Bigl(\sum_{i=1}^k c_i\Bigr) t_0,$$
  a contradiction!
- If $\sigma = \max$: $w_0(S_i) \ge t_0$ ($\forall i$) and $w_0(T_j) < t_0$ ($\forall j$), giving the identical strict reverse contradiction $\sum c_i t_0 \le \sum c_i w_0(S_i) = \sum d_j w_0(T_j) < \sum d_j t_0$. $\square$

---

## Section 7: Exact Open Gap & Derandomization Barrier

Theorems 1 and 2 establish that the converse of `lem:LOP-complete-derived-NPS` for unrestricted non-negative integral weights is **false** in $\NPS/\mathrm{poly}$, **false** relative to a probability-$1$ random oracle $\mathcal{O}$ ($\mathsf{P}^{\mathcal{O}} \neq \mathsf{NP}^{\mathcal{O}}$), and **false** relative to $\mathrm{TQBF}$ ($\mathsf{P}^{\mathrm{TQBF}} = \mathsf{NP}^{\mathrm{TQBF}} = \mathsf{PSPACE}^{\mathrm{TQBF}}$).

What separates Theorem 1 from a **uniform, unrelativized** counterexample $\Pi_0 \in \NPS$?
To derandomize Theorem 1 without advice or an oracle, one requires an explicit deterministic polynomial-time tag map $\tau : \I_0 \times \mathcal{A}_N \to \binom{A_L}{\le B_L/2}$ (running in uniform time $O(L^c)$ for a fixed constant $c$) that simultaneously avoids exponentially large tight optimal clusters across **every** instance $I_0^*$ of length $L$ and **every** $(w^*, t^*) \in \mathbb{Z}_{\ge 0}^{D+1}$:
1. If $\tau$ depends only on $(N, S)$ (independent of $I_0$), or runs in time $o(L / \log L)$, then a uniform Cook–Levin Tseitin reduction can construct a CNF formula $\varphi^*$ of length $L$ encoding the constraint $\tau(S) = \emptyset$ alongside $m$ free variables — immediately producing $2^m$ optimal solutions at $w^* \equiv 0, t^* = 0$ (or $w^*|_{L_N} \equiv 0, w^*|_{A_L} \equiv 1, t^* = 0$).
2. For a general uniform $\mathsf{DTIME}(L^c)$ tag map $\tau(I_0, S)$ with $c > 1$, a CNF formula $\varphi^*$ of length $L$ cannot naively embed a size-$L^c$ circuit via Tseitin encoding, so derandomizing Lemma 5 uniformly reduces to constructing an explicit $\mathsf{DTIME}(L^c)$ pseudorandom tag family whose preimages on weight-hyperplane faces $E(w^*, t^*)$ (subject to $L(w^*, t^*) \cap \sol_0 = \emptyset$) cannot be hit exponentially often by any $\mathsf{NSIZE}(L)$ / CNF-definable set $\mathcal{M} \subseteq \mathcal{A}_N$. Establishing such a property unconditionally is closely linked to explicit pseudorandomness / circuit lower bounds against $\mathsf{NP}$-verifiable sets.
3. Conversely, any positive proof of the uniform unrelativized converse of `lem:LOP-complete-derived-NPS` must be **both strictly non-relativizing** (ruled out by Theorem 2A under $\mathsf{P}^{\mathcal{O}} \neq \mathsf{NP}^{\mathcal{O}}$ and Theorem 2B under $\mathsf{P}^{\mathrm{TQBF}} = \mathsf{PSPACE}^{\mathrm{TQBF}}$) **and strictly non-uniform-breaking** (ruled out by Theorem 1 in $\NPS/\mathrm{poly}$).

---

## Verification

All computational checks for Lemmas 1–5 and Theorems 1–4 are verified independently in exact integer and rational arithmetic (zero floating-point operations, AST-audited) by [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/grune-2611.11375-lop-converse/verify.py):

```bash
.venv/bin/python -u targets/grune-2611.11375-lop-converse/verify.py
```

The script verifies:
1. **Suite 1:** Exact $\mathbb{F}_2[x]$ Rabin irreducibility test for $P_r(x) = x^{2 \cdot 3^r} + x^{3^r} + 1$ ($r = 0, 1, 2$), exact LTE order $\mathrm{ord}_{3^{r+1}}(2) = 2 \cdot 3^r$ ($r = 0..10$), and $10 L \le B_L < 30 L$ ($L = 1..500$).
2. **Suite 2:** Exact exhaustive verification of $\mathcal{D}_B$, $\Pr[\tau \subseteq Z] < 2^{-B/2+2}$ for $|Z| \le B/2+1$, and Lemma 3 ($B \cdot \Pr[w^*(\tau) < d] \ge \Pr[w^*(\tau) = d]$) over adversarial weight vectors for $B = 4, 6, 8$.
3. **Suite 3:** Exact exhaustive verification of Lemma 2 (Spoiler Cap Lemma: Case 1 impossibility, Case 2a unique minimizer, Case 2b exact excess identity and $\le 2$ projection cap for $B = 4, 6, 8$) plus exact $\mathbb{F}_{2^6}$ Horner polynomial $K$-wise uniformity check.
4. **Suite 4:** Exact verification of Lemma 4(1) hyperplane recursion, Lemma 4(2) Column-Hadamard integer representative construction via exact `Fraction` vertex linear algebra (50 adversarial instances, $D = 4, 5$), exact $S_{\ge 2}(2r, s) \le \binom{2r}{s} s^{2r-s}$ ($r = 1..6$), and exact integer union-bound inequalities for $L = 1..50$.
5. **Suite 5:** Exact simulation of Theorem 3's Bit-Scaling Turing Reduction for both $\sigma = \min$ and $\sigma = \max$ (including empty $\sol_0$, $w \equiv 0$, negative $t$, and binary weights up to $2^{45}$), asserting every query strictly lies in $L_{\mathrm{tight}} \cup L_{\mathrm{no}}$ and recovers the exact optimum.
6. **Suite 6:** Exact verification of Theorem 4(a) (exhaustive constructive check for $|\mathcal{T}| = 2$ + exact $|\mathcal{T}| = 3$ 1-hot `Sat-L` counterexample), Theorem 4(b) (1-Hot Symmetrization on 100 adversarial instances), and Theorem 4(c) (exact truth-table balance identities and $\varphi_k$ contradictions for $(\land,\lor)$, $(\mathrm{Maj}_3,\oplus_3)$, and $(\mathrm{Th}_1^4,\dots,\mathrm{Th}_4^4)$).
