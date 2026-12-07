# Polynomial-Size Circuit PI Proofs Simulating Kayal–Saxena's Depth-3 PIT over Arbitrary Fields

## 1. Main Theorem and Honest Scope

### 1.1 Primary Problem Statement

In their foundational paper on equational proof complexity for polynomial identities, Hrubeš and Tzameret (*CCC 2009*, `DOI:10.1109/CCC.2009.9`, Section 3.4 and Appendix C.3; see also Hrubeš–Tzameret, *STOC 2012* / *SIAM J. Comput.* 44(2):340–383, 2015, `DOI:10.1137/130917788` / `arXiv:1112.6265`, and Pitassi–Tzameret, *ACM SIGLOG News* 3(3):21–43, 2016, `arXiv:1607.00443v1`) showed that the quasipolynomial-time deterministic PIT algorithm of Dvir and Shpilka (2005/2007) for depth-3 $\Sigma\Pi\Sigma(k)$ formulas of constant top fan-in $k$ can be simulated by quasipolynomial-size equational proofs (Theorem 3.4 / 3.9 of Hrubeš–Tzameret 2009), and explicitly posed the simulation of Kayal and Saxena's (2006/2007) polynomial-time PIT algorithm as an open problem:

> *"Theorem 3.4: For all identically zero depth-3 formulas over a ring $R$ with a constant top fan-in there are quasipolynomial-size $\mathbb{P}(R)$ proofs. (The proofs have bounded depth.) For the algorithm of Kayal and Saxena [KS07] the problem is open (see discussion in the appendix, Section C.3). The algorithm of Kayal and Saxena is an example of an elegant algorithm that cannot be prima facie formalized as an equational proof."* (Hrubeš–Tzameret, *CCC 2009*, Section 3.4)
>
> *"In an equational proof, we can check each of the conditions $f \bmod \ell = 0$. Apparently, if we want to use this information in an equational proof, we must actually divide $f$ by $\ell$, that is, to prove that $f = f' \cdot \ell$, for some $f'$. The formula $f'$ can be more complicated than $f$, which prevents the iteration of this procedure."* (Hrubeš–Tzameret, *CCC 2009*, Appendix C.3)

While subsequent rank bounds over fields of characteristic $0$ (Kayal–Saraf 2009; Saxena–Seshadhri 2010/2013, giving rank $O(k^2)$ independent of $d$) combine with Hrubeš–Tzameret's rank-based proof to yield polynomial-size $\mathbb{P}_f(\mathbb{F})$ proofs in characteristic $0$, **rank-based approaches inherently fail to yield polynomial size in positive characteristic**: Kayal and Saxena (*Comput. Complex.* 16(2), 2007, Theorem 1.4 / Lemmas 2.3–2.4) proved that over $\mathbb{F}_2$ there exist minimal, simple, identically zero $\Sigma\Pi\Sigma(3)$ formulas of degree $d = 2^{m-1}$ and rank $\log_2 d + 2$, and over any odd prime field $\mathbb{F}_p$ there exist minimal, simple, identically zero $\Sigma\Pi\Sigma(p)$ formulas of degree $d = p^{m-1}$ and rank $\log_p d + 2$. Consequently, any rank-based simulation can only produce quasipolynomial-size $d^{\Omega(\log d)}$ proofs over $\mathbb{F}_p$ (and in particular over the Boolean field $\mathbb{F}_2$).

### 1.2 Main Result

We constructively simulate Kayal and Saxena's local-ring Chinese Remaindering PIT algorithm inside the **circuit** polynomial-identity proof system $\mathbb{P}_c(\mathbb{F})$ (the algebraic analogue of Extended Frege introduced in Hrubeš–Tzameret 2012/2015) over **every field $\mathbb{F}$**, regardless of characteristic or cardinality.

> **Theorem 1 (Polynomial-Size $\mathbb{P}_c(\mathbb{F})$ Simulation of Kayal–Saxena over Arbitrary Fields).**
> Let $\mathbb{F}$ be an arbitrary field (finite or infinite, of characteristic $0$ or $p > 0$). Let
> $$C(x_1, \dots, x_n) \;=\; \sum_{i=1}^{k} \prod_{j=1}^{d_i} L_{i, j}(x_1, \dots, x_n)$$
> be an identically zero $\Sigma\Pi\Sigma(k)$ formula over $\mathbb{F}$, where $k \ge 1$, $d := \max_{1 \le i \le k} d_i \ge 1$, and each $L_{i, j}(x) = a_{i, j, 0} + \sum_{r=1}^{n} a_{i, j, r} x_r$ is an affine linear form over $\mathbb{F}$.
>
> 1. **(Polynomial-size $\mathbb{P}_c(\mathbb{F})$ proofs):** There exists a division-free $\mathbb{P}_c(\mathbb{F})$ proof of $C = 0$ of total proof size
>    $$\mathrm{size}(\Pi) \;\le\; (n + 1)^{O(k)} \cdot \bigl(k(d + 1)\bigr)^{O(k^2)}.$$
>    In particular, for every constant top fan-in $k$, every identically zero $\Sigma\Pi\Sigma(k)$ formula over **any** field $\mathbb{F}$ has a $\mathbb{P}_c(\mathbb{F})$ proof of size $\mathrm{poly}(n, d)$.
> 2. **(Low-depth $\mathbb{P}_c(\mathbb{F})$ proofs):** Combining (1) with Hrubeš–Tzameret's depth-reduction theorem (*SIAM J. Comput.* 2015, Theorem 2.2 / Corollary 2.3; `arXiv:1112.6265`, Theorem 5 / Theorem 21), $C = 0$ also admits a $\mathbb{P}_c(\mathbb{F})$ proof of size $(n + 1)^{O(k)} \cdot (k(d + 1))^{O(k^2)}$ and circuit depth
>    $$O\!\left(\log(n + 2) + \bigl(k \log(n + 2) + k^2 \log(k(d + 2))\bigr)\log(d + 2)\right)$$
>    (i.e., $O(\log^2(nd))$ for constant $k$ and $n, d \ge 2$).
> 3. **(Consequence for propositional proof complexity over $\mathbb{F}_2$):** For every constant $k$, every identically zero $\Sigma\Pi\Sigma(k)$ formula over $\mathbb{F}_2$ — including Kayal–Saxena's unbounded-rank $\Sigma\Pi\Sigma(3)$ family of Lemma 2.3 — admits polynomial-size $\mathrm{NC}^2$-Frege proofs (and polynomial-size Extended Frege proofs).

### 1.3 Key Idea: Breaking the Appendix C.3 Iterative-Division Barrier

Hrubeš and Tzameret's Appendix C.3 obstacle arose from assuming that $\ell$ modular divisibilities $p \equiv 0 \pmod{P_a}$ ($a = 1, \dots, \ell$) must be used by dividing $p$ by $P_1$, then dividing the resulting quotient $p/P_1$ by $P_2$, and so on — causing quotient complexity to compound across $\ell \le d$ sequential steps.

Our simulation eliminates sequential quotient division completely:

1. **Induction over Kayal–Saxena local-ring towers $R_t = \mathbb{F}'[z_1, \dots, z_t] / \langle S_1, \dots, S_t \rangle$:** Instead of reasoning abstractly over quotient rings, each congruence $p(x; z) \equiv 0 \pmod{\langle S_1, \dots, S_t \rangle}$ is witnessed in $\mathbb{P}_c(\mathbb{F}')$ by an explicit **division-free** identity $p(x; z) = \sum_{j=1}^t Q_j(x; z) \cdot S_j(z)$ with controlled $(x, z)$-syntactic degree and controlled quotient DAG size.
2. **One-shot combination via Binomial Bézout Partial Fractions (Lemma 4) + Explicit Nilpotency Lifting (Lemma 3):** After a single invertible linear change of variables making $T_1 = c \prod_{a=1}^\ell P_a$ monic in $x_1$ with pairwise distinct affine shifts $\alpha_1(x'), \dots, \alpha_\ell(x') \in \mathbb{F}'[x_2, \dots, x_n]$, the $\ell$ recursive calls at top fan-in $k - 1$ produce division-free witnesses $p = H_a P_a + \sum_{j=1}^t U_{a, j} S_j$. Rather than dividing sequentially, we construct explicit circuits $B_1, \dots, B_\ell$ using **only $x_1$-free, $z$-free linear division gates** $(\alpha_b(x') - \alpha_a(x'))^{-1}$ satisfying $\sum_{a=1}^\ell B_a \prod_{b \ne a} (x_1 - \alpha_b)^{e_b} = 1$, telescope $P_b - (x_1 - \alpha_b)^{e_b}$ into an explicit element $M \in (z_1, \dots, z_t)$, prove $M^{D_t} \in \langle S_1, \dots, S_t \rangle$ directly in $\mathbb{P}_c^{-1}(\mathbb{F}')$ (where $D_t = \dim_{\mathbb{F}'}(R_t) = \prod_{j=1}^t e_j$), and invert $1 + M$ via the finite geometric series $\sum_{r=0}^{D_t - 1} (-M)^r$. Multiplying by $p$ combines **all $\ell$ divisibilities in a single shot** into $p = T_1 \cdot Q + \sum_{j=1}^t V_j S_j$.
3. **Coefficient elimination and division elimination without blowing up degrees:** Because **no division gate depends on $x_1$**, zero-pruned $x_1$-homogenization (Lemma 5) applies directly to the proof of $p = T_1 Q + \sum V_j S_j$. Since $\mathrm{Coeff}_{x_1^d}(T_1) = c \in (\mathbb{F}')^\times$ and $\mathrm{Coeff}_{x_1^d}(p) = 0$ identically in $\mathbb{F}'[z]$, a descending linear recurrence over $r = \deg_{x_1}^{\mathrm{syn}}(Q), \dots, 0$ proves $Q \in \langle S_1, \dots, S_t \rangle$ using DAG sharing, yielding $p = \sum_{j=1}^t \widetilde{Q}_j S_j$. Shifting $x' \mapsto \mathbf{a} + w'$ avoids all $\binom{\ell}{2} < d^2$ linear hyperplanes $\alpha_b(x') - \alpha_a(x') = 0$; truncating the formal power series in $w'$ to degree $d$ (Lemma 6) eliminates **all** division gates at every recursion level (because $\deg_{w'}^{\mathrm{syn}}(p) \le d$ and $\deg_{w'}^{\mathrm{syn}}(S_j) = 0$).
4. **Non-recursive $r$-tuple extension elimination (Lemma 7):** If $|\mathbb{F}| \le \max(d, \binom{d}{2}) + 1$, we pass **once** at the top level to a finite extension $\mathbb{F}' = \mathbb{F}_{q^r}$ of degree $r = O(\log(d + 2))$ and then compile the final division-free $\mathbb{P}_c(\mathbb{F}')$ proof down to $\mathbb{P}_c(\mathbb{F})$ using an $r$-tuple structure-constant representation of $\mathbb{F}_{q^r} \cong \mathbb{F}_q[t]/(g(t))$, avoiding DAG-recursive commutativity proofs and incurring only an $O(r^9) = \mathrm{poly}(\log d)$ size overhead.

### 1.4 Honest Scope — What Remains Open (Explicitly Not Claimed)

To prevent any overstatement of scope, we explicitly separate what Theorem 1 proves from related problems that remain open:

1. **Proof-size lower bounds for unrestricted $\mathbb{P}_f(\mathbb{F})$ and $\mathbb{P}_c(\mathbb{F})$ remain open.** Theorem 1 is a **polynomial upper bound / simulation** for constant top fan-in depth-3 identities in $\mathbb{P}_c(\mathbb{F})$. Proving superpolynomial lower bounds for unrestricted $\mathbb{P}_f(\mathbb{F})$, unrestricted $\mathbb{P}_c(\mathbb{F})$, or general (non-analytic) depth-3 $\mathbb{P}_f(\mathbb{F})$ with unrestricted cancellation remains completely open (and as discussed in Section 7, Hrubeš–Tzameret's ring lower bound over $S = R^*/I$ cannot lift to a field by a pure ideal-generator-count argument).
2. **Polynomial-size *formula* PI proofs $\mathbb{P}_f(\mathbb{F}_p)$ in positive characteristic remain open.** Over characteristic $0$, constant rank bounds (Saxena–Seshadhri 2013) already yield polynomial-size $\mathbb{P}_f(\mathbb{F})$ proofs via Hrubeš–Tzameret (2009). Over positive characteristic $\mathbb{F}_p$ (in particular for Kayal–Saxena's rank-$\Omega(\log d)$ family over $\mathbb{F}_2$), Theorem 1 yields polynomial-size $\mathbb{P}_c(\mathbb{F}_p)$ proofs and $O(\log^2(nd))$-depth $\mathbb{P}_c(\mathbb{F}_p)$ proofs; unwinding depth-$O(\log^2(nd))$ circuits into formulas (Hrubeš–Tzameret 2015, Theorem 2.4; `arXiv:1112.6265`, Theorem 6) yields quasipolynomial-size $\mathbb{P}_f(\mathbb{F}_p)$ proofs. Our proof uses circuit DAG sharing in two essential places: gate-by-gate $x_1$-homogenization / $w'$-power-series truncation (Lemmas 5–6) and the descending triangular recurrence for $Q^{[r]}$. Removing DAG sharing in positive characteristic to obtain polynomial-size $\mathbb{P}_f(\mathbb{F}_p)$ proofs remains open.
3. **Dependence on $k$:** The bound $(n+1)^{O(k)} (k(d+1))^{O(k^2)}$ is polynomial in $n$ and $d$ for every constant $k$, with $O(k^2)$ in the exponent of $d$ rather than Kayal–Saxena's algorithmic $O(k)$ exponent, due to multiplying by polynomial factors in the syntactic degree $(kd)^{O(k)}$ across $k$ recursion levels.

---

## 2. Formal Definitions and Proof Complexity Conventions

We follow the exact definitions of Hrubeš and Tzameret (*SIAM J. Comput.* 44(2):340–383, 2015, Section 1.1 and Remark 1.3; `arXiv:1112.6265`, Section 1.1 and Remark 3).

### 2.1 Algebraic Circuits, DAG Size, and Syntactic Degree

An **algebraic circuit** $F$ over a field $\mathbb{F}$ in variables $X$ is a finite rooted directed acyclic graph (DAG) whose leaves (in-degree $0$) are labeled by variables $x \in X$ or field elements $a \in \mathbb{F}$, and whose internal nodes (in-degree $2$, with ordered left and right inputs) are labeled by $+$ or $\cdot$. A **circuit with division** additionally allows unary internal nodes labeled by $(\cdot)^{-1}$, subject to the semantic requirement that every node $v$ feeding an $(\cdot)^{-1}$ gate computes a nonzero rational function $\widehat{v} \neq 0$ in $\mathbb{F}(X)$ (such a circuit is called *defined*).

- The **DAG size** $|F|$ of a circuit $F$ is the number of nodes in $F$.
- Given a subset of variables $V \subseteq X$, the **$V$-syntactic degree** $\deg_V^{\mathrm{syn}}(F)$ of a circuit $F$ (assuming no $(\cdot)^{-1}$ gate depends on any variable in $V$) is defined inductively on the nodes of $F$:
  - $\deg_V^{\mathrm{syn}}(a) = 0$ for $a \in \mathbb{F}$; $\deg_V^{\mathrm{syn}}(x) = 1$ if $x \in V$ and $0$ if $x \in X \setminus V$;
  - $\deg_V^{\mathrm{syn}}(G + H) = \max(\deg_V^{\mathrm{syn}}(G), \deg_V^{\mathrm{syn}}(H))$;
  - $\deg_V^{\mathrm{syn}}(G \cdot H) = \deg_V^{\mathrm{syn}}(G) + \deg_V^{\mathrm{syn}}(H)$;
  - $\deg_V^{\mathrm{syn}}(G^{-1}) = 0$ (defined only when $\deg_V^{\mathrm{syn}}(G) = 0$).
- Two circuits $F, G$ are **similar** if their tree unfoldings $F^\bullet$ and $G^\bullet$ are identical.

### 2.2 The Proof Systems $\mathbb{P}_c(\mathbb{F})$ and $\mathbb{P}_c^{-1}(\mathbb{F})$

Lines of $\mathbb{P}_c(\mathbb{F})$ are equations $F = G$ between division-free circuits over $\mathbb{F}$. The axioms and inference rules are:

- **Equality and Ring Axioms:**
  - `A1`: $F = F$
  - `A2`: $F + G = G + F$, $\quad$ `A3`: $F + (G + H) = (F + G) + H$
  - `A4`: $F \cdot G = G \cdot F$, $\quad$ `A5`: $F \cdot (G \cdot H) = (F \cdot G) \cdot H$
  - `A6`: $F \cdot (G + H) = F \cdot G + F \cdot H$
  - `A7`: $F + 0 = F$, $\quad$ `A8`: $F \cdot 0 = 0$, $\quad$ `A9`: $F \cdot 1 = F$
  - `A10`: $a + b = c$ and $a \cdot b = c'$ whenever these equations hold in $\mathbb{F}$ ($a, b, c, c' \in \mathbb{F}$).
- **Circuit Sharing Axioms (`C1`, `C2`) / Similarity Axiom (`A1'`):**
  - `C1`: $F_1 \oplus F_2 = F_1 + F_2$, $\quad$ `C2`: $F_1 \otimes F_2 = F_1 \cdot F_2$ (where $\oplus, \otimes$ allow shared subcircuits between $F_1, F_2$, whereas $+, \cdot$ take disjoint copies).
  - By Hrubeš–Tzameret (2015, Remark 1.3; `arXiv:1112.6265`, Remark 3), replacing `A1, C1, C2` with `A1'` ($F = G$ whenever $F, G$ are similar, equivalently working in a hash-consed DAG arena where identical subtrees share a single node) is polynomially equivalent: every application of `A1'` between circuits of size $\le s$ is derivable from `A1, C1, C2` in $O(s)$ lines (total size $O(s^2)$).
- **Inference Rules:**
  - `R1` (Symmetry): $\dfrac{F = G}{G = F}$, $\quad$ `R2` (Transitivity): $\dfrac{F = G \quad G = H}{F = H}$,
  - `R3` (Add Congruence): $\dfrac{F_1 = G_1 \quad F_2 = G_2}{F_1 + F_2 = G_1 + G_2}$, $\quad$ `R4` (Mul Congruence): $\dfrac{F_1 = G_1 \quad F_2 = G_2}{F_1 \cdot F_2 = G_1 \cdot G_2}$.

The system $\mathbb{P}_c^{-1}(\mathbb{F})$ operates on defined circuits with division gates and adds the single division axiom:
- `D`: $F \cdot F^{-1} = 1$ (for any defined circuit $F$ computing a nonzero rational function $\widehat{F} \neq 0$).

The **total size** of a proof $\Pi = (F_1 = G_1, \dots, F_L = G_L)$ is
$$\mathrm{size}(\Pi) \;:=\; \sum_{i=1}^{L} \bigl(|F_i| + |G_i|\bigr).$$
Note that $L \le \mathrm{size}(\Pi)$ and $|F_i|, |G_i| \le \mathrm{size}(\Pi)$ for every line $i$. We write $\sum_{i=1}^m F_i$ and $\prod_{i=1}^m F_i$ for left-associated sums and products, $-F$ for $(-1) \cdot F$, and $F^m$ for the left-associated $m$-fold product ($F^0 := 1$, $F^1 := F$, $F^{m} := F^{m-1} \cdot F$).

### 2.3 Substitution Closure

**Fact 1 (Substitution Closure).** Let $\Pi$ be a $\mathbb{P}_c(\mathbb{F})$ (resp. $\mathbb{P}_c^{-1}(\mathbb{F})$) proof of $F = G$ of total size $S$, and let $\sigma$ map each variable $x_r$ to a circuit $H_r$ of size $\le h$ (such that every division gate in $\Pi$ remains nonzero under $\sigma$). Replacing every leaf $x_r$ by $H_r$ throughout $\Pi$ yields a valid $\mathbb{P}_c(\mathbb{F})$ (resp. $\mathbb{P}_c^{-1}(\mathbb{F})$) proof $\sigma(\Pi)$ of $\sigma(F) = \sigma(G)$ of total size at most $O(S \cdot h)$ (indeed, each circuit node is unchanged except leaves, which grow by at most $+ h$ each, so $|\sigma(F_i)| \le |F_i| \cdot h$).

---

## 3. Elementary $\mathbb{P}_c$ Calculus, Local-Ring Towers, and Nilpotency

### Lemma 1 (Elementary $\mathbb{P}_c$ Identities)

Over any field $\mathbb{F}$ (of arbitrary characteristic), the following hold in $\mathbb{P}_c(\mathbb{F})$ (and verbatim in $\mathbb{P}_c^{-1}(\mathbb{F})$ for defined circuits):

1. **Sums, products, permutations, and transposition:** For circuits $F_1, \dots, F_m$ of size $\le s$:
   - Distributing a circuit $A$ (size $\le s$) across $\sum_{i=1}^m F_i$ has a proof of size $O(m^2 s)$.
   - Permuting or grouping a left-associated sum $\sum_{i=1}^m F_i$ (or product $\prod_{i=1}^m F_i$) has a proof of size $O(m^4 s)$ via at most $\binom{m}{2} = O(m^2)$ adjacent transpositions (each emitting $O(m)$ congruence lines of size $O(m s)$).
   - Transposing a double sum $\sum_{i=1}^R \sum_{j=1}^C F_{i, j} = \sum_{j=1}^C \sum_{i=1}^R F_{i, j}$ has a proof of size $O(R^2 C^2 s)$ by induction on $R$ using zip-addition $\sum_j A_j + \sum_j B_j = \sum_j (A_j + B_j)$.
2. **Product telescoping:** For circuits $A_1, \dots, A_m, B_1, \dots, B_m$ of size $\le s$:
   $$\prod_{i=1}^{m} (A_i + B_i) \;=\; \prod_{i=1}^{m} A_i \;+\; \sum_{i=1}^{m} B_i \cdot \left(\prod_{j < i} (A_j + B_j)\right) \left(\prod_{j > i} A_j\right)$$
   (rearranged with $B_i$ on the left) has a proof of size $O(m^4 + m^3 s)$ (step $i$ emits $O(i)$ lines of size $O(i^2 + i s)$) and output circuit size $O(m^2 + m s)$ with shared prefix/suffix products.
3. **Binomial theorem (characteristic-free):** For any circuits $A, B$ of size $\le s$ and any integer $N \ge 0$, using shared powers $A^0, \dots, A^N$ and $B^0, \dots, B^N$:
   $$(A + B)^N \;=\; \sum_{r=0}^{N} \binom{N}{r}_{\!\mathbb{F}} \cdot \bigl(A^r \cdot B^{N - r}\bigr)$$
   (where $\binom{N}{r}_{\!\mathbb{F}} \in \mathbb{F}$ is the image of the integer $\binom{N}{r}$ in $\mathbb{F}$) has a $\mathbb{P}_c(\mathbb{F})$ proof of total size $O(N^3 (s + N))$ and syntactic degree $N \cdot \max(\deg^{\mathrm{syn}}(A), \deg^{\mathrm{syn}}(B))$.
4. **Finite geometric series:** For any circuit $M$ of size $\le s$ and any integer $N \ge 1$, using shared powers $(-M)^0, \dots, (-M)^N$:
   $$(1 + M) \cdot \sum_{r=0}^{N-1} (-M)^r \;=\; 1 + (-1) \cdot (-M)^N$$
   has a $\mathbb{P}_c(\mathbb{F})$ proof of total size $O(N^2 (s + N))$.

*Proof.* (1) Induction on $m$ using `A2`, `A3`, `A6`, `R1`–`R4`; zip-addition uses the 4-term identity $(w + x) + (y + z) = (w + y) + (x + z)$ proved in $O(1)$ lines from `A2`, `A3`. (2) Induction on $m$: expand $\bigl(\prod_{i<m}(A_i+B_i)\bigr)(A_m+B_m)$ by `A6`, apply the induction hypothesis to the first product, distribute $A_m$, and reassociate via `A5`. (3) Induction on $N$ via Pascal's identity $\binom{N-1}{r-1}_{\mathbb{F}} + \binom{N-1}{r}_{\mathbb{F}} = \binom{N}{r}_{\mathbb{F}}$ (which holds by `A10` in every characteristic): multiply $(A+B)^{N-1}$ by $(A+B)$, distribute, shift the two sums by one index using `A7` ($0 + \cdot$ and $\cdot + 0$), zip-add termwise, and apply `A6`, `A10`. At each step $n \le N$, the current sum circuit has DAG size $O(s + n)$ because $A^r, B^r$ are shared, and $O(n)$ congruence/reassociation steps are emitted, yielding $\sum_{n=1}^N O(n(s + n)) = O(N^2(s+N))$ lines and total proof size $O(N^3(s+N))$. (4) Distribute $(1+M)$ across $\sum_{r=0}^{N-1}(-M)^r$, prove $M \cdot (-M)^r = (-1) \cdot (-M)^{r+1}$ for each $r$ via `A4`, `A5`, `A10` ($(-1)\cdot(-1)=1$), pad with $0$ on opposite ends, zip-add, and cancel $(-M)^r + (-1)(-M)^r = 0$ via `A6`, `A10`, `A8`. $\square$

---

### 3.1 Kayal–Saxena Local-Ring Towers

**Definition 1 (Kayal–Saxena Tower).** Let $\mathbb{F}'$ be a field and $d \ge 1$. A *Kayal–Saxena tower* $\mathcal{T}$ of height $t \ge 0$ and degree bound $d$ over $\mathbb{F}'$ consists of:

- distinct indeterminates $z_1, \dots, z_t$ (disjoint from $x_1, \dots, x_n$),
- integers $e_1, \dots, e_t \in \{1, \dots, d\}$, with dimension $D_j := \prod_{i=1}^{j} e_i$ ($D_0 := 1$, $D_t \le d^t$),
- for each $j \in \{1, \dots, t\}$, the canonical monomial basis $\mathcal{B}_j := \{z_1^{\alpha_1} \cdots z_j^{\alpha_j} : 0 \le \alpha_i < e_i\}$ of size $D_j$, and monic generator
  $$S_j(z_1, \dots, z_j) \;:=\; \prod_{b=1}^{e_j} \bigl(z_j + r_{j, b}(z_1, \dots, z_{j-1})\bigr) \;\in\; \mathbb{F}'[z_1, \dots, z_j],$$
  where each $r_{j, b} \in \mathrm{span}_{\mathbb{F}'}(\mathcal{B}_{j-1} \setminus \{1\})$ is a canonical linear combination of non-constant basis monomials in $z_1, \dots, z_{j-1}$ (in particular $r_{1, b} = 0$, so $S_1(z_1) = z_1^{e_1}$).

Write $I_t := \langle S_1, \dots, S_t \rangle \subseteq \mathbb{F}'[z_1, \dots, z_t]$ and $R_t := \mathbb{F}'[z_1, \dots, z_t] / I_t$. Because each $S_j$ is monic of degree $e_j$ in $z_j$ over $\mathbb{F}'[z_1, \dots, z_{j-1}]$, $R_t$ is a free $\mathbb{F}'$-vector space with basis $\mathcal{B}_t$ of dimension $D_t$; hence every $f \in \mathbb{F}'[z_1, \dots, z_t]$ has a **unique canonical representative** $\bar{f} \in \mathrm{span}_{\mathbb{F}'}(\mathcal{B}_t)$ with $f \equiv \bar{f} \pmod{I_t}$. Furthermore, $R_t$ is a local ring with unique maximal ideal $M_t = (z_1, \dots, z_t) / I_t$ consisting of all nilpotent elements (Kayal–Saxena 2007, Lemma 5.4), and $\mathrm{span}_{\mathbb{F}'}(\mathcal{B}_t \setminus \{1\})$ is the set of canonical representatives of $M_t$.

For any $f \in \mathbb{F}'[z_1, \dots, z_t]$, let $\mathrm{canon}(f)$ denote its explicit canonical circuit $\sum_{\alpha \in \mathrm{supp}(f)} c_\alpha \cdot \prod_{j : \alpha_j > 0} z_j^{\alpha_j}$ (or $0$ if empty), which has DAG size $O(t d \cdot |\mathrm{supp}(f)|)$ and $z$-syntactic degree $\le \sum_{j=1}^t (e_j - 1) \le t d$ when $f \in \mathrm{span}_{\mathbb{F}'}(\mathcal{B}_t)$.

### Lemma 2 (Canonical Arithmetic and Modular Reduction in $R_t$)

Let $\mathcal{T}$ be a Kayal–Saxena tower of height $t \ge 0$ and dimension $D_t \le d^t$.

1. For any two canonical representatives $\bar{\alpha}, \bar{\beta} \in \mathrm{span}_{\mathbb{F}'}(\mathcal{B}_t)$, the exact unreduced product $\bar{\alpha} \cdot \bar{\beta} = \mathrm{canon}(\bar{\alpha}\bar{\beta})$ has a $\mathbb{P}_c(\mathbb{F}')$ proof of size $\mathrm{poly}(t, d, D_t)$.
2. For every $j \in \{1, \dots, t\}$, expanding $S_j = \prod_{b=1}^{e_j} (z_j + r_{j, b})$ sequentially in $z_j$ while reducing coefficients in $R_{j-1}$ yields a $\mathbb{P}_c(\mathbb{F}')$ proof of $S_j = z_j^{e_j} + \sum_{u=0}^{e_j - 1} \bar{\sigma}_{j, u}(z_1, \dots, z_{j-1}) z_j^u + \sum_{i=1}^{j-1} c_{j, i} S_i$ with $\bar{\sigma}_{j, u} \in \mathrm{span}_{\mathbb{F}'}(\mathcal{B}_{j-1} \setminus \{1\})$ of total size $\mathrm{poly}(j, (3 d^2)^j)$ and $\deg_z^{\mathrm{syn}}(c_{j, i}) \le j^2 d^2$.
3. For any two canonical representatives $\bar{\alpha}, \bar{\beta} \in \mathrm{span}_{\mathbb{F}'}(\mathcal{B}_t)$, letting $\overline{\alpha \beta} \in \mathrm{span}_{\mathbb{F}'}(\mathcal{B}_t)$ be the unique canonical representative of $\bar{\alpha}\bar{\beta} \bmod I_t$, there exist division-free circuits $u_1, \dots, u_t$ of $z$-syntactic degree at most $\frac{t(t+1)}{2}(d^2 + d) = O(t^2 d^2)$ and DAG size $\mathrm{poly}(t + 1, (3 d^2)^t)$, together with a $\mathbb{P}_c(\mathbb{F}')$ proof of
   $$\bar{\alpha} \cdot \bar{\beta} \;=\; \overline{\alpha \beta} \;+\; \sum_{j=1}^{t} u_j(z) \cdot S_j(z_1, \dots, z_j)$$
   of total size $\mathrm{poly}\bigl(t + 1,\, (3 d^2)^t\bigr)$.

*Proof.* By induction on $t$. For $t = 0$, $R_0 = \mathbb{F}'$ and this is axiom `A10` (with no quotients, $\delta_{\mathrm{mul}}(0) = 0$). For $t \ge 1$, write $\bar{\alpha} = \sum_{a=0}^{e_t - 1} \alpha_a z_t^a$ and $\bar{\beta} = \sum_{b=0}^{e_t - 1} \beta_b z_t^b$ with $\alpha_a, \beta_b \in \mathrm{span}_{\mathbb{F}'}(\mathcal{B}_{t-1})$. Multiply as polynomials in $z_t$ (using $e_t^2$ calls to the induction hypothesis in $R_{t-1}$) to get $\sum_{w=0}^{2e_t - 2} \gamma_w z_t^w$ modulo $I_{t-1}$ with $\gamma_w \in \mathrm{span}_{\mathbb{F}'}(\mathcal{B}_{t-1})$ and $I_{t-1}$-quotients of $z$-degree $\le \delta_{\mathrm{mul}}(t - 1) + 2 e_t - 2$. Next, expand $S_t = \prod_{b=1}^{e_t} (z_t + r_{t, b})$ one factor at a time using $O(e_t^2)$ multiplications in $R_{t-1}$ to prove $S_t = z_t^{e_t} + \sum_{u=0}^{e_t - 1} \bar{\sigma}_{t, u} z_t^u + \sum_{i=1}^{t-1} c_{t, i} S_i$: because each step $b \in \{1, \dots, e_t\}$ multiplies prior quotients by $(z_t + r_{t, b})$ (of $z$-degree $\le \max(1, (t - 1)d)$) and adds $R_{t-1}$-reduction quotients of $\bar{\sigma}_{t, u}^{(b-1)} \cdot r_{t, b}$ multiplied by $z_t^u$ ($u \le b - 1$), we have $\deg_z^{\mathrm{syn}}(c_{t, i}) \le \delta_{\mathrm{mul}}(t - 1) + (e_t - 1)(t - 1)d + e_t \le \delta_{\mathrm{mul}}(t - 1) + t d^2$. For $w = 2e_t - 2$ down to $e_t$, eliminate $\gamma_w z_t^w$ by replacing $z_t^{e_t}$ with $S_t - \sum_{u=0}^{e_t-1} \bar{\sigma}_{t, u} z_t^u - \sum_{i=1}^{t-1} c_{t, i} S_i$ (reusing the shared DAG circuits $c_{t, i}$ across all $w = e_t, \dots, 2e_t - 2$) and reducing each coefficient product $\gamma_w \cdot \bar{\sigma}_{t, u}$ in $R_{t-1}$ ($e_t(e_t - 1)$ calls to $R_{t-1}$), deferring combination of the $O(e_t^2)$ level-$t$ sub-quotients to a single transposition at the end of level $t$. Thus one multiplication in $R_t$ makes at most $3 e_t^2 \le 3 d^2$ calls to $R_{t-1}$: the quotient DAG size satisfies $U(t) \le 3 d^2 U(t - 1) + O(d^2 D_t) = \mathrm{poly}(t + 1, (3 d^2)^t)$, the proof size satisfies $M(t) \le 3 d^2 M(t - 1) + O(t d^3 U(t) + \mathrm{poly}(t, d, D_t)) = \mathrm{poly}(t + 1, (3 d^2)^t)$, and every quotient $u_j$ ($j < t$) has $z$-syntactic degree bounded by
$$\delta_{\mathrm{mul}}(t) \;\le\; \max\!\Bigl(\deg_z^{\mathrm{syn}}(\gamma_w z_t^{w - e_t} c_{t, j}),\, \delta_{\mathrm{mul}}(t - 1) + 2 e_t - 2\Bigr) \;\le\; \delta_{\mathrm{mul}}(t - 1) + t d^2 + t d,$$
while $\deg_z^{\mathrm{syn}}(u_t) \le (t - 1) d + e_t - 2 \le t d$. Summing over $j = 1, \dots, t$ yields $\delta_{\mathrm{mul}}(t) \le \sum_{j=1}^t (j d^2 + j d) = \frac{t(t+1)}{2}(d^2 + d) = O(t^2 d^2)$. (Notice that for $e_t = 1$, $S_t = z_t + r_{t, 1}$ and $z_t = S_t - r_{t, 1}$, handled identically.) $\square$

---

### Lemma 3 (Explicit Nilpotency in $\mathbb{P}_c^{-1}(\mathbb{F}')$)

Let $\mathcal{T}$ be a Kayal–Saxena tower of height $t \ge 1$ and dimension $D_t = e_1 \cdots e_t \le d^t$. Let $W_1, \dots, W_t$ be defined circuits in $\mathbb{P}_c^{-1}(\mathbb{F}')$ of DAG size $\le s$ and $(x_1, z)$-syntactic degree $\le \delta$ whose division gates do not depend on $x_1$ or $z_1, \dots, z_t$, and set $W := \sum_{i=1}^{t} z_i \cdot W_i$. Then there exist defined circuits $V_1, \dots, V_t$ (using only the division gates already present in $W_1, \dots, W_t$) and a $\mathbb{P}_c^{-1}(\mathbb{F}')$ proof of
$$W^{D_t} \;=\; \sum_{j=1}^{t} V_j \cdot S_j$$
of total size $O\bigl(t^2 D_t^4 (s + t d^2 D_t)\bigr)$, with $\deg_{\{x_1, z\}}^{\mathrm{syn}}(V_j) \le D_t (\delta + 2 t^2 d^2)$ for every $j \in \{1, \dots, t\}$.

*Proof.* By induction on $t \ge 1$.

- **Base case $t = 1$:** Here $D_1 = e_1$ and $S_1 = z_1^{e_1}$ (since $r_{1, b} = 0$). By `A4`, `A5`, $(z_1 W_1)^{e_1} = z_1^{e_1} W_1^{e_1} = W_1^{e_1} S_1$ in $O(e_1^2 s)$ total size, with $V_1 = W_1^{e_1}$ of $\{x_1, z\}$-degree $\le e_1 \delta$.
- **Inductive step $t - 1 \to t$ ($t \ge 2$):** Write $W = W' + z_t W_t$ where $W' := \sum_{i=1}^{t-1} z_i W_i$.
  1. *Raise $W$ to power $e_t$:* By the Binomial Theorem (Lemma 1(3)),
     $$W^{e_t} \;=\; (z_t W_t)^{e_t} + \sum_{r=1}^{e_t} \binom{e_t}{r}_{\!\mathbb{F}'} (W')^r (z_t W_t)^{e_t - r} \;=\; z_t^{e_t} W_t^{e_t} + W' \cdot U,$$
     where $U := \sum_{r=1}^{e_t} \binom{e_t}{r}_{\mathbb{F}'} (W')^{r-1} (z_t W_t)^{e_t - r}$ has DAG size $O(s + e_t)$ (sharing powers of $W'$ and $z_t W_t$) and $\{x_1, z\}$-degree $\le (e_t - 1)(\delta + 1)$. Proof size: $O(e_t^3 (s + e_t))$.
  2. *Telescope $S_t$:* Since every $r_{t, b} \in \mathrm{span}_{\mathbb{F}'}(\mathcal{B}_{t-1} \setminus \{1\})$ has zero constant term, every monomial in $r_{t, b}$ contains a smallest index $i \in \{1, \dots, t-1\}$ with positive exponent, so we factor $r_{t, b} = \sum_{i=1}^{t-1} z_i r_{t, b, i}(z_1, \dots, z_{t-1})$ directly in $O(t^2 D_{t-1}^2)$ steps. Applying product telescoping (Lemma 1(2)) to $S_t = \prod_{b=1}^{e_t} (z_t + r_{t, b})$ and transposing the sum over $(b, i)$ yields explicit division-free circuits $C_1, \dots, C_{t-1}$ of DAG size $O(e_t^2 D_{t-1})$ and $z$-degree $\le e_t (t d) \le t d^2$, and a proof of size $O(t e_t^3 D_{t-1}^2)$ of:
     $$z_t^{e_t} \;=\; S_t - \sum_{i=1}^{t-1} z_i \cdot C_i(z_1, \dots, z_t).$$
  3. *Substitute into Step 1:* Distributing $W_t^{e_t}$ and $U$ across the sums in $z_1, \dots, z_{t-1}$ gives
     $$W^{e_t} \;=\; S_t \cdot W_t^{e_t} \;+\; \widetilde{W}, \qquad \widetilde{W} \;:=\; \sum_{i=1}^{t-1} z_i \cdot \widetilde{W}_i, \qquad \widetilde{W}_i \;:=\; W_i \cdot U - C_i \cdot W_t^{e_t}.$$
     Each $\widetilde{W}_i$ uses the exact same division gates as $W_1, \dots, W_t$, has DAG size $s' \le s + O(e_t^2 D_{t-1})$, and has $\{x_1, z\}$-degree $\delta' \le e_t \delta + t d^2$ (since $\deg(W_i U) \le e_t \delta + e_t - 1 \le e_t \delta + t d^2$ and $\deg(C_i W_t^{e_t}) \le e_t \delta + t d^2$).
  4. *Raise both sides to power $D_{t-1}$:* Since $D_t = e_t D_{t-1}$, proving $W^{D_t} = (W^{e_t})^{D_{t-1}}$ by `A5` takes size $O(D_t^2 s)$. Applying the Binomial Theorem (Lemma 1(3)) to $(S_t W_t^{e_t} + \widetilde{W})^{D_{t-1}}$ and factoring $S_t$ out of all terms with $r \ge 1$ gives
     $$W^{D_t} \;=\; \widetilde{W}^{D_{t-1}} \;+\; V_t \cdot S_t,$$
     in total proof size $O(D_{t-1}^3 (s' + D_{t-1}))$, where $\deg_{\{x_1, z\}}^{\mathrm{syn}}(V_t) \le D_{t-1} \max(\deg(S_t W_t^{e_t}), \delta' + 1) \le D_t (\delta + 2 t^2 d^2)$.
  5. *Single inductive call:* Apply the induction hypothesis at height $t - 1$ to $\widetilde{W} = \sum_{i=1}^{t-1} z_i \widetilde{W}_i$ to prove $\widetilde{W}^{D_{t-1}} = \sum_{j=1}^{t-1} V_j S_j$.

Because each level makes **only one** recursive call (no branching), the $\{x_1, z\}$-degree unwinds as $\delta_{j-1} \le e_j \delta_j + j d^2 \implies \delta_1 \le D_t (\delta + 2 t^2 d^2)$, the circuit size at every stage is at most $s + O(t d^2 D_t)$, and the total proof size sums to $O\bigl(t^2 D_t^4 (s + t d^2 D_t)\bigr)$. $\square$

---

## 4. One-Shot Binomial Bézout Partial Fractions

### Lemma 4 (Binomial Bézout Partial Fractions in $\mathbb{P}_c^{-1}(\mathbb{F}')$)

Let $\alpha_1(x'), \dots, \alpha_\ell(x') \in \mathbb{F}'[x_2, \dots, x_n]$ ($\ell \ge 1$) be pairwise distinct affine linear forms in $x' = (x_2, \dots, x_n)$, and let $e_1, \dots, e_\ell \ge 1$ satisfy $\sum_{a=1}^\ell e_a = d$. Set $\bar{P}_a(x_1, x') := (x_1 - \alpha_a(x'))^{e_a}$. Then there exist defined circuits $B_1(x_1, x'), \dots, B_\ell(x_1, x')$ whose **only** division gates are $(\alpha_b(x') - \alpha_a(x'))^{-1}$ ($1 \le a < b \le \ell$), of DAG size $O(d^3 + d^2 n)$ and $x_1$-syntactic degree at most $d^2$, together with a $\mathbb{P}_c^{-1}(\mathbb{F}')$ proof of
$$\sum_{a=1}^{\ell} B_a(x_1, x') \cdot \prod_{b \neq a} \bar{P}_b(x_1, x') \;=\; 1$$
of total size $O(d^6 + d^5 n)$.

*Proof.* If $\ell = 1$, $B_1 := 1$ and $1 \cdot 1 = 1$ by `A9`. For $\ell \ge 2$:

1. **Pairwise Binomial Bézout:** Fix $1 \le a < b \le \ell$ and let $N := e_a + e_b - 1 < d$. Since $\alpha_a(x') \neq \alpha_b(x')$ as affine linear forms in $\mathbb{F}'[x']$, $\Delta_{a, b}(x') := \alpha_b(x') - \alpha_a(x')$ is a nonzero polynomial in $\mathbb{F}'[x']$, so $\Delta_{a, b}^{-1}$ is a valid division gate in $\mathbb{P}_c^{-1}(\mathbb{F}')$ (if $\Delta_{a, b} \in (\mathbb{F}')^\times$ is a nonzero constant — in particular whenever $n = 1$ — we may use the scalar constant $\Delta_{a, b}^{-1} \in \mathbb{F}'$ with no division gate). In $O(n^2)$ size we prove $(x_1 - \alpha_a) - (x_1 - \alpha_b) = \Delta_{a, b}$, whence by Axiom `D`:
   $$\bigl((x_1 - \alpha_a) - (x_1 - \alpha_b)\bigr) \cdot \Delta_{a, b}^{-1} \;=\; 1.$$
   Raising both sides to the $N$-th power and applying the Binomial Theorem (Lemma 1(3)) to $((x_1 - \alpha_a) + (-(x_1 - \alpha_b)))^N$ gives, in size $O(N^3 (n + N))$:
   $$1 \;=\; \sum_{r=0}^{N} \binom{N}{r}_{\!\mathbb{F}'} (x_1 - \alpha_a)^r \bigl(-(x_1 - \alpha_b)\bigr)^{N - r} \cdot \Delta_{a, b}^{-N}.$$
   Splitting the sum at $r = e_a$:
   - For $r \ge e_a$, write $(x_1 - \alpha_a)^r = (x_1 - \alpha_a)^{r - e_a} \cdot \bar{P}_a$; factoring out $\bar{P}_a$ yields $u_{a, b} \cdot \bar{P}_a$ with $\deg_{x_1}^{\mathrm{syn}}(u_{a, b}) \le N - e_a = e_b - 1$.
   - For $r \le e_a - 1$, we have $N - r \ge e_b$, so write $(-(x_1 - \alpha_b))^{N - r} = (-1)^{N - r} (x_1 - \alpha_b)^{N - r - e_b} \cdot \bar{P}_b$; factoring out $\bar{P}_b$ yields $v_{a, b} \cdot \bar{P}_b$ with $\deg_{x_1}^{\mathrm{syn}}(v_{a, b}) \le e_a - 1$.
   Thus $u_{a, b} \bar{P}_a + v_{a, b} \bar{P}_b = 1$ is proved in size $O(d^3 (n + d))$, with $|u_{a, b}|, |v_{a, b}| = O(d + n)$.

2. **Inductive combination for $r = 1, \dots, \ell$:** For $r = 1$, set $B_1^{(1)} := 1$. Given a proof of $\sum_{a=1}^r B_a^{(r)} \prod_{b \in [r] \setminus \{a\}} \bar{P}_b = 1$, multiply the $a$-th summand by $1 = u_{a, r+1} \bar{P}_a + v_{a, r+1} \bar{P}_{r+1}$ (from Step 1), distribute, and collect terms to obtain
   $$\sum_{a=1}^{r} \underbrace{\bigl(B_a^{(r)} \cdot v_{a, r+1}\bigr)}_{=: \, B_a^{(r+1)}} \prod_{b \in [r+1] \setminus \{a\}} \bar{P}_b \;+\; \underbrace{\left(\sum_{a=1}^{r} B_a^{(r)} \cdot u_{a, r+1}\right)}_{=: \, B_{r+1}^{(r+1)}} \prod_{b=1}^{r} \bar{P}_b \;=\; 1.$$
   **DAG size and syntactic degree:** At step $r \to r + 1$, sharing the previous circuit nodes $B_1^{(r)}, \dots, B_r^{(r)}$ adds only $O(r)$ new gates (plus the $O(r(d+n))$ gates of $u_{a, r+1}, v_{a, r+1}$), so across all $r = 1, \dots, \ell - 1$ the total DAG size of all $B_a := B_a^{(\ell)}$ is $O(\ell^2 (d + n)) \le O(d^3 + d^2 n)$. For the $x_1$-syntactic degree, let $M_r := \max_{1 \le a \le r} \deg_{x_1}^{\mathrm{syn}}(B_a^{(r)})$; then $M_1 = 0$ and $M_{r+1} \le M_r + \max_{a \le r+1} (e_a - 1) \le M_r + d$, whence $M_\ell \le (\ell - 1) d \le d^2$. Each step $r \to r + 1$ emits $O(r d)$ lines (plus $r$ pairwise Bézout proofs of size $O(d^3(n+d))$) on circuits of DAG size $O(d^3 + d^2 n)$, giving total proof size $O(\ell^2 d^3 (n + d)) \le O(d^6 + d^5 n)$. Finally, no division gate depends on $x_1$ or $z$. $\square$

---

## 5. Graded Homogenization, Linear-Denominator Division Elimination, and Field-Extension Simulation

### Lemma 5 (Zero-Pruned $x_1$-Homogenization of $\mathbb{P}_c^{-1}(\mathbb{F}')$ Proofs with $x_1$-Free Divisions)

Let $\Pi$ be a $\mathbb{P}_c^{-1}(\mathbb{F}')$ proof of $F = G$ of total size $S$ such that **no division gate in $\Pi$ depends on the variable $x_1$** (i.e., $\deg_{\{x_1\}}^{\mathrm{syn}}(u) = 0$ for every gate $u^{-1}$ occurring in $\Pi$). Write $\oplus_z, \otimes_z$ for syntactic zero-pruned addition and multiplication ($0 \oplus_z u := u$, $u \oplus_z 0 := u$, $0 \otimes_z u := 0$, $u \otimes_z 0 := 0$, and ordinary $+, \cdot$ otherwise, corresponding to the zero-pruned circuit $F^\sharp$ of Hrubeš–Tzameret 2015, Section 3). For every circuit $H$ in $\Pi$ and every integer $m \ge 0$, define the zero-pruned $m$-th $x_1$-coefficient circuit $H^{[m]}$ (containing no $x_1$, and using only the division gates of $H$) inductively on the DAG nodes of $H$:
- $a^{[0]} := a$ ($a \in \mathbb{F}'$), $a^{[m]} := 0$ ($m \ge 1$);
- $x_1^{[1]} := 1$, $x_1^{[m]} := 0$ ($m \neq 1$); and $y^{[0]} := y$, $y^{[m]} := 0$ ($m \ge 1$) for every variable $y \neq x_1$;
- $(u^{-1})^{[0]} := u^{-1}$, $(u^{-1})^{[m]} := 0$ ($m \ge 1$);
- $(H_1 + H_2)^{[m]} := H_1^{[m]} \oplus_z H_2^{[m]}$; $\quad (H_1 \cdot H_2)^{[m]} := \bigoplus_{i=0}^{m}{}_{\!z}\; \bigl(H_1^{[i]} \otimes_z H_2^{[m-i]}\bigr)$.

Under zero-pruning, every circuit $H$ satisfies: (i) $H^{[m]} \equiv 0$ syntactically for all $m > \deg_{\{x_1\}}^{\mathrm{syn}}(H)$ (in particular, every $x_1$-free circuit $u$ satisfies $u^{[0]} \equiv u$ and $u^{[m]} \equiv 0$ syntactically for all $m \ge 1$); (ii) for any variable set $V$ disjoint from $\{x_1\}$, $\deg_V^{\mathrm{syn}}(H^{[m]}) \le \deg_V^{\mathrm{syn}}(H)$; and (iii) the combined DAG containing $H^{[0]}, \dots, H^{[M]}$ has size at most $O(|H| \cdot (M + 1)^2)$.

Then for every integer $M \ge 0$:
1. For every $m \in \{0, \dots, M\}$, there is a $\mathbb{P}_c^{-1}(\mathbb{F}')$ proof of $F^{[m]} = G^{[m]}$ (using only the $x_1$-free division gates of $\Pi$) of total size $O(S \cdot (M + 1)^4)$, and all $M + 1$ equations together have a proof of total size $O(S \cdot (M + 1)^5)$.
2. For any circuit $H$ in $\Pi$ with $\deg_{\{x_1\}}^{\mathrm{syn}}(H) \le D$, we have $H^{[m]} \equiv 0$ syntactically for all $m > D$, and there is a $\mathbb{P}_c^{-1}(\mathbb{F}')$ proof of $H = \sum_{m=0}^{D} H^{[m]} \cdot x_1^m$ of total size $O(|H|^2 \cdot (D + 1)^4)$.

*Proof.* Identical to Hrubeš–Tzameret (2015, Lemma 3.2 and Proposition 2.5; `arXiv:1112.6265`, Lemma 16 and Proposition 7), grading solely by $\{x_1\}$ with syntactic zero-pruning $F^\sharp$. Because every $x_1$-free subcircuit $u$ feeding a division gate $u^{-1}$ satisfies $u^{[0]} \equiv u$ and $u^{[m]} \equiv 0$ ($m \ge 1$) syntactically, every Axiom `D` line $u \cdot u^{-1} = 1$ maps in $O(1)$ lines (independent of $|u|$) to $u \cdot u^{-1} = 1$ at $m = 0$ and to $0 = 0$ at $m \ge 1$. Each circuit node $v$ spawns $M + 1$ nodes $v^{[0]}, \dots, v^{[M]}$ with at most $O((M+1)^2)$ gates per multiplication node, so $|H^{[m]}| = O(|H| (m + 1)^2)$. For `A5` ($H_1(H_2 H_3) = (H_1 H_2) H_3$), the zero-pruned double-sum triangular identity $\bigoplus_{i=0}^m \bigoplus_{j=0}^{m-i} T_{i, j} = \bigoplus_{s=0}^m \bigoplus_{i=0}^s T_{i, s-i}$ ($T_{i, j} = (H_1^{[i]} \otimes_z H_2^{[j]}) \otimes_z H_3^{[m-i-j]}$) is proved in $O(m^2)$ lines by peeling off the outer diagonal $j = m - i$ via zero-pruned zip-addition and recursing on $m - 1$. Every other axiom and rule translates in $O(m^2)$ lines per $m$ (using $0 + w = w$ and $0 \cdot w = 0$ via `A7`, `A8` wherever zero-pruning fires). Multiplying $O(m^2)$ lines by circuit size $O((|F_i| + |G_i|)(m+1)^2)$ and summing over $m = 0, \dots, M$ gives $O(S \cdot (M + 1)^5)$. For Part (2), structural induction on the $|H|$ DAG nodes $v$ of $H$ proves $H_v = \sum_{m=0}^D H_v^{[m]} x_1^m$: each node $v$ emits at most $O(D^2)$ lines (grouping $i + j = m$ at multiplication nodes and dropping zero-pruned terms via `A7`, `A8`), and each line has circuit DAG size $O(|H_v| (D + 1)^2) \le O(|H| (D + 1)^2)$; summing over all $|H|$ nodes yields total proof size $O(|H|^2 \cdot (D + 1)^4)$. $\square$

---

### Lemma 6 ($w'$-Power-Series Division Elimination for Linear Denominators)

Let $w' = (w_2, \dots, w_n)$ be variables disjoint from $\{x_1, z_1, \dots, z_t\}$. Suppose $\Pi$ is a $\mathbb{P}_c^{-1}(\mathbb{F}')$ proof of total size $S$ of
$$p(x_1, w', z) \;=\; \sum_{j=1}^{t} \widetilde{Q}_j(x_1, w', z) \cdot S_j(z)$$
(or $p = 0$ when $t = 0$), where:
- $p(x_1, w', z)$ is division-free with $\deg_{w'}^{\mathrm{syn}}(p) \le d$;
- each $S_j(z)$ is division-free and does not contain any variable in $w'$;
- every division gate $G^{-1}$ in $\Pi$ has an affine-linear denominator circuit $G(w')$ containing no $x_1$ and no $z$ (and no nested division gates), with $w'$-degree $\le 1$ (so under zero-pruned $w'$-grading, $G^{(0)}_{w'}$ is a division-free constant circuit evaluating to a nonzero scalar $c = G(0) \in (\mathbb{F}')^\times$, $\delta(w') := G^{(1)}_{w'}$ is a possibly zero homogeneous linear circuit in $w'$, and $G^{(m)}_{w'} \equiv 0$ syntactically for all $m \ge 2$).

Then there exist **division-free** circuits $\overline{Q}_1(x_1, w', z), \dots, \overline{Q}_t(x_1, w', z)$ satisfying
$$\deg_{w'}^{\mathrm{syn}}(\overline{Q}_j) \;\le\; d, \qquad \deg_{\{x_1, z\}}^{\mathrm{syn}}(\overline{Q}_j) \;\le\; \deg_{\{x_1, z\}}^{\mathrm{syn}}(\widetilde{Q}_j), \qquad |\overline{Q}_j| \;\le\; O\bigl(|\widetilde{Q}_j| \cdot (d + 1)^2\bigr),$$
and a **division-free $\mathbb{P}_c(\mathbb{F}')$ proof** of
$$p(x_1, w', z) \;=\; \sum_{j=1}^{t} \overline{Q}_j(x_1, w', z) \cdot S_j(z)$$
(or $p = 0$ when $t = 0$) of total size $O\bigl(S \cdot (d + 1)^5 + |p|^2 (d + 1)^4\bigr)$ (noting that when $|p| \le S$, if $|p| = \mathrm{poly}(n, k, d, D_t)$ the reconstruction term $|p|^2 (d+1)^4$ is absorbed into the additive polynomial overhead).

*Proof.* Using the same zero-pruned operations $\oplus_z, \otimes_z$ as in Lemma 5, for every circuit $H$ in $\Pi$ and every $m \in \{0, \dots, d\}$, define the $m$-th $w'$-homogeneous division-free circuit $H^{(m)}_{w'}$ inductively on the DAG nodes of $H$:
- For $w_r \in w'$: $(w_r)^{(1)}_{w'} := w_r$ and $(w_r)^{(m)}_{w'} := 0$ ($m \neq 1$).
- For every leaf $u \notin w'$ (i.e., $a \in \mathbb{F}'$, $x_1$, or $z_j$): $u^{(0)}_{w'} := u$ and $u^{(m)}_{w'} := 0$ ($m \ge 1$).
- For $+, \cdot$: $(H_1 + H_2)^{(m)}_{w'} := H_1^{(m)} \oplus_z H_2^{(m)}$ and $(H_1 \cdot H_2)^{(m)}_{w'} := \bigoplus_{i=0}^{m}{}_{\!z}\; H_1^{(i)} \otimes_z H_2^{(m-i)}$.
- **For a division gate $H = G(w')^{-1}$:** Let $c := G(0) \in (\mathbb{F}')^\times$ and $\delta(w') := G^{(1)}_{w'}$. If $\delta(w') \equiv 0$, set $H^{(0)}_{w'} := c^{-1} \cdot 1$ and $H^{(m)}_{w'} := 0$ for all $1 \le m \le d$. Otherwise, set $\rho := (-c^{-1}) \cdot \delta(w')$ and define (with shared powers $\rho^0, \dots, \rho^d$):
  $$H^{(m)}_{w'} \;:=\; c^{-1} \cdot \rho^{m} \qquad (0 \le m \le d).$$

Notice that every $H^{(m)}_{w'}$ is **strictly division-free**, satisfies $\deg_{w'}^{\mathrm{syn}}(H^{(m)}_{w'}) \le m \le d$, preserves $\deg_{\{x_1, z\}}^{\mathrm{syn}}(H^{(m)}_{w'}) \le \deg_{\{x_1, z\}}^{\mathrm{syn}}(H)$ (because $c^{-1}$ and $\delta(w')$ contain neither $x_1$ nor $z$), and obeys $|\overline{Q}_j| \le O(|\widetilde{Q}_j| (d+1)^2)$ for $\overline{Q}_j := \bigoplus_{m=0}^d (\widetilde{Q}_j)^{(m)}_{w'}$.

We check Axiom `D` for $G(w')$ and $H = G^{-1}$: because $G^{(0)}_{w'}$ is a division-free constant subcircuit of size $\le |G|$ evaluating to $c \in (\mathbb{F}')^\times$, bottom-up gate evaluation via `A10` proves $G^{(0)}_{w'} = c$ in $O(|G|)$ lines of total size $O(|G|^2)$ (still inside $O(S \cdot (d+1)^5)$ since each `D` line contributes $|G|$ to $S$ and each constant denominator has $|G| = O(n)$ in our application; more generally $|G^{(0)}_{w'}| \le |G|$ and evaluating once per distinct division gate node in $\Pi$ takes at most $O(S)$ lines of size $O(|G|)$). Furthermore $G^{(m)}_{w'} \equiv 0$ syntactically for $m \ge 2$.
- At $m = 0$: $(G \cdot H)^{(0)}_{w'} = G^{(0)}_{w'} \cdot (c^{-1} \cdot 1) = c \cdot c^{-1} = 1 = 1^{(0)}_{w'}$ (using $G^{(0)}_{w'} = c$, `A9`, `A10`).
- At $m \ge 1$: if $\delta(w') \equiv 0$, then $(G \cdot H)^{(m)}_{w'} \equiv 0 = 1^{(m)}_{w'}$ syntactically; otherwise,
  $$(G \cdot H)^{(m)}_{w'} \;=\; G^{(0)}_{w'} \cdot (c^{-1} \rho^m) + \delta(w') \cdot (c^{-1} \rho^{m-1}) \;=\; c \cdot (c^{-1} \rho^m) + (-1) \cdot \rho^m \;=\; \rho^m + (-1) \cdot \rho^m \;=\; 0 \;=\; 1^{(m)}_{w'},$$
  using $G^{(0)}_{w'} = c$, `A4`, `A5`, `A10` ($c \cdot c^{-1} = 1$, $(-1) \cdot c^{-1} = -c^{-1}$), and $\rho^m + (-1)\rho^m = 0$.

Every other axiom `A1`–`A10` and rule `R1`–`R4` translates identically to Lemma 5 in total size $O(S \cdot (d + 1)^5)$, producing division-free $\mathbb{P}_c(\mathbb{F}')$ proofs of $p^{(m)}_{w'} = \bigl(\sum_{j=1}^t \widetilde{Q}_j S_j\bigr)^{(m)}_{w'}$ for all $m = 0, \dots, d$. Since $S_j(z)$ has no $w'$-variables, $(S_j)^{(0)}_{w'} \equiv S_j$ and $(S_j)^{(m)}_{w'} \equiv 0$ syntactically for $m \ge 1$, so $(\widetilde{Q}_j \cdot S_j)^{(m)}_{w'} \equiv (\widetilde{Q}_j)^{(m)}_{w'} \otimes_z S_j$. Summing over $m = 0, \dots, d$, transposing the sum over $(m, j)$, factoring $S_j$ out on the right to form $\overline{Q}_j := \bigoplus_{m=0}^d (\widetilde{Q}_j)^{(m)}_{w'}$, and using the division-free reconstruction $p = \sum_{m=0}^d p^{(m)}_{w'}$ (size $O(|p|^2 (d+1)^4)$ by Lemma 5(2), since $\deg_{w'}^{\mathrm{syn}}(p) \le d$) yields a division-free $\mathbb{P}_c(\mathbb{F}')$ proof of $p = \sum_{j=1}^t \overline{Q}_j \cdot S_j$ of total size $O(S \cdot (d + 1)^5 + |p|^2 (d + 1)^4)$. $\square$

---

### Lemma 7 (Non-Recursive Finite Field Extension Elimination $\mathbb{P}_c(\mathbb{F}_{q^r}) \to \mathbb{P}_c(\mathbb{F}_q)$)

Let $\mathbb{F}_q$ be a finite field, $r \ge 1$, and $\mathbb{F}_{q^r} \cong \mathbb{F}_q[t] / (g(t))$ a degree-$r$ extension (with $g \in \mathbb{F}_q[t]$ monic irreducible of degree $r$). Let $F, G$ be division-free circuits with coefficients in $\mathbb{F}_q$. If $F = G$ has a division-free $\mathbb{P}_c(\mathbb{F}_{q^r})$ proof $\Pi$ of total size $S$, then $F = G$ has a division-free $\mathbb{P}_c(\mathbb{F}_q)$ proof of total size $O(S \cdot r^9)$.

*Proof.* Let $\{e_0, e_1, \dots, e_{r-1}\}$ ($e_a := t^a \bmod g(t)$, $e_0 = 1$) be the power basis of $\mathbb{F}_{q^r}$ over $\mathbb{F}_q$, and let $\gamma_{a, b}^k \in \mathbb{F}_q$ ($0 \le a, b, k < r$) be the **structure constants** defined by $e_a e_b = \sum_{k=0}^{r-1} \gamma_{a, b}^k e_k$. Because $\mathbb{F}_{q^r}$ is a commutative, associative $\mathbb{F}_q$-algebra with identity $e_0$:
$$\gamma_{a, b}^k = \gamma_{b, a}^k, \qquad \sum_{s=0}^{r-1} \gamma_{a, s}^k \gamma_{b, c}^s = \sum_{s=0}^{r-1} \gamma_{a, b}^s \gamma_{s, c}^k, \qquad \gamma_{a, 0}^k = \delta_{a, k} \qquad (\forall\, a, b, c, k).$$

Using zero-pruned operations $\oplus_z, \otimes_z$ (and omitting the `1 *` scalar factor whenever $\gamma_{a, b}^k = 1$), associate to every circuit $H$ over $\mathbb{F}_{q^r}$ an $r$-tuple $\vec{H} = (H_0, \dots, H_{r-1})$ of division-free circuits over $\mathbb{F}_q$, defined inductively on the DAG nodes of $H$:
- Constant $c = \sum_{k=0}^{r-1} c_k e_k \in \mathbb{F}_{q^r}$ $\;\mapsto\;$ $(c_0, c_1, \dots, c_{r-1})$.
- Variable $x_i$ $\;\mapsto\;$ $(x_i, 0, \dots, 0)$.
- $H = U + V$ $\;\mapsto\;$ $(U_0 \oplus_z V_0, \dots, U_{r-1} \oplus_z V_{r-1})$.
- $H = U \cdot V$ $\;\mapsto\;$ $(W_0, \dots, W_{r-1})$, where $W_k := \bigoplus_{a=0}^{r-1} \bigoplus_{b=0}^{r-1}{}_{\!z}\; \gamma_{a, b}^k \odot_z (U_a \otimes_z V_b)$ (where $0 \odot_z w := 0$, $1 \odot_z w := w$, and $\gamma \odot_z w := \gamma \cdot w$ otherwise).

Each node of $H$ contributes at most $O(r^3)$ nodes to $\vec{H}$, so $\sum_{k=0}^{r-1} |H_k| = O(|H| \cdot r^3)$. We translate every line $U = V$ of $\Pi$ into $r$ proofs of $U_k = V_k$ ($0 \le k < r$) in $\mathbb{P}_c(\mathbb{F}_q)$:
- `A1`, `A2`, `A3`, `A7`, `A10+`, `R1`, `R2`, `R3`: immediate coordinatewise in $O(r)$ lines (using `A7` wherever zero-pruning fires).
- `A8`, `A9`: coordinatewise in $O(r^3)$ lines (using $\gamma_{a, 0}^k = \delta_{a, k}$, `A7`, `A8`, `A9` across the $O(r^2)$ product terms per coordinate $k$).
- `A4` ($\vec{U} \cdot \vec{V} = \vec{V} \cdot \vec{U}$): for each $k$, apply `A4` to every pair $U_a V_b = V_b U_a$, use $\gamma_{a, b}^k = \gamma_{b, a}^k$, and transpose the $r \times r$ sum — **$O(r^4)$ lines directly on the two $r$-tuples, with zero recursion into the subcircuits of $U$ and $V$** (improving the DAG-recursive commutativity proof of Hrubeš–Tzameret 2015, Lemma 6.2; `arXiv:1112.6265`, Lemma 29).
- `A5` ($\vec{U} \cdot (\vec{V} \cdot \vec{W}) = (\vec{U} \cdot \vec{V}) \cdot \vec{W}$): for each $k$, distribute both sides into linear combinations of the $r^3$ triples $(U_a V_b) W_c$, group by $(a, b, c)$, and combine field coefficients via `A10` using $\sum_s \gamma_{a, s}^k \gamma_{b, c}^s = \sum_s \gamma_{a, b}^s \gamma_{s, c}^k$ — $O(r^6)$ lines directly on the three $r$-tuples.
- `A6`, `A10*`, `R4`: coordinatewise distributivity, constant evaluation, and congruence in $O(r^3)$ lines.

Multiplying at most $O(r^6)$ lines per line of $\Pi$ by circuit size $O((|F_i| + |G_i|) r^3)$ yields total size $O(S \cdot r^9)$ for proving $\vec{F} = \vec{G}$. Finally, because $F$ and $G$ use only constants in $\mathbb{F}_q$ (whose $e_1, \dots, e_{r-1}$ coordinates are all $0$) and $\gamma_{0, 0}^0 = 1$, $\gamma_{0, 0}^k = 0$ ($k \ge 1$), our zero- and unit-pruned translation gives $F_0 \equiv F$, $G_0 \equiv G$, and $F_k \equiv G_k \equiv 0$ ($k \ge 1$) **syntactically** (so $F_0 = G_0$ is already literally $F = G$ with zero extra lines). $\square$

---

## 6. Proof of Theorem 1: Recursive Simulation of Kayal–Saxena

### 6.1 Setup and Field Extension

Let $C(x_1, \dots, x_n) = \sum_{i=1}^k \prod_{j=1}^{d_i} L_{i, j}(x)$ be an identically zero $\Sigma\Pi\Sigma(k)$ formula over $\mathbb{F}$ with $d = \max_i d_i \ge 1$. (If $d = 0$, $C = \sum_{i=1}^k c_i = 0$ is proved in $O(k)$ lines via `A10`.)

Let $N_0 := \max\!\bigl(d, \binom{d}{2}\bigr) + 1 \le d^2 + 1$.
- If $|\mathbb{F}| > N_0$ (in particular, if $\mathbb{F}$ is infinite), set $\mathbb{F}' := \mathbb{F}$ and $r := 1$.
- Otherwise $\mathbb{F} = \mathbb{F}_q$ is a finite field with $q \le N_0$; choose $r := \lfloor \log_q N_0 \rfloor + 1 = O(\log(d + 2))$ and set $\mathbb{F}' := \mathbb{F}_{q^r}$, so $|\mathbb{F}'| = q^r > N_0$.

Pull any constant linear factors $L_{i, j} \in \mathbb{F}'$ out of each product into a scalar coefficient $\beta_i \in \mathbb{F}'$ (if some $L_{i, j} = 0$, prove $\prod_j L_{i, j} = 0$ by `A8` and drop the term). Thus in $O(k d^2 n)$ size we reduce $C = 0$ to proving $p(x) = \sum_{i=1}^{k'} \beta_i T_i(x) = 0$ ($k' \le k$), where every factor of every $T_i$ has a nonzero linear $x$-part.

### 6.2 Main Inductive Proposition

> **Proposition 1 (Inductive Simulation over Kayal–Saxena Towers).**
> Let $\mathbb{F}'$ be a field with $|\mathbb{F}'| > \max(d_{\max}, \binom{d_{\max}}{2}) + 1$, where $d_{\max} \ge 1$ is fixed. Let $k_0 \ge 1$ be fixed, and consider any $k \in \{1, \dots, k_0\}$ and $t \ge 0$ with $k + t \le k_0$, any Kayal–Saxena tower $\mathcal{T}$ of height $t$ and degree bound $d_{\max}$ (dimension $D_t = \prod_{j=1}^t e_j \le d_{\max}^t$), variables $x = (x_1, \dots, x_n)$ ($n \ge 0$), and any $\Sigma\Pi\Sigma(k)$ polynomial over $R_t$:
> $$p(x; z) \;=\; \sum_{i=1}^{k} \beta_i(z) \cdot \prod_{j=1}^{d_i} \bigl(\lambda_{i, j}(x) + m_{i, j}(z)\bigr),$$
> where:
> - each $\beta_i(z) \in \mathrm{span}_{\mathbb{F}'}(\mathcal{B}_t)$ is a canonical representative in $R_t$,
> - $d_i \le d_{\max}$ for all $i$,
> - each $\lambda_{i, j}(x) = a_{i, j, 0} + \sum_{r=1}^n a_{i, j, r} x_r \in \mathbb{F}'[x]$ has $(a_{i, j, 1}, \dots, a_{i, j, n}) \neq \mathbf{0}$,
> - each $m_{i, j}(z) \in \mathrm{span}_{\mathbb{F}'}(\mathcal{B}_t \setminus \{1\})$ lies in the canonical maximal ideal of $R_t$.
>
> Suppose $p(x; z) \equiv 0 \pmod{I_t}$ in $\mathbb{F}'[x, z]$. Then there exist **division-free** circuits $Q_1(x; z), \dots, Q_t(x; z)$ over $\mathbb{F}'$ and a **division-free $\mathbb{P}_c(\mathbb{F}')$ proof** $\Pi$ of
> $$p(x; z) \;=\; \sum_{j=1}^{t} Q_j(x; z) \cdot S_j(z_1, \dots, z_j) \qquad \text{(or } p(x) = 0 \text{ when } t = 0\text{)}$$
> such that:
> 1. $\max_{1 \le j \le t} \deg_{\{x, z\}}^{\mathrm{syn}}(Q_j) \le \Delta(k, t)$, where $\Delta(1, t) = 0$ and $\Delta(k, t) \le \bigl(k_0 (d_{\max} + 2)\bigr)^{c_1 (k + t)} \le \bigl(k_0 (d_{\max} + 2)\bigr)^{c_1 k_0}$ for an absolute constant $c_1$;
> 2. $\max_{1 \le j \le t} |Q_j| \le C(k, t)$, where $C(1, t) \le 1$ and $C(k, t) \le (n + 1)^{c_2 k} \cdot \bigl(k_0 (d_{\max} + 2)\bigr)^{c_3 k k_0}$ for absolute constants $c_2, c_3$;
> 3. $\mathrm{size}(\Pi) \le S(k, t)$, where $S(k, t) \le (n + 1)^{c_4 k} \cdot \bigl(k_0 (d_{\max} + 2)\bigr)^{c_5 k k_0}$ for absolute constants $c_4, c_5$.

*Proof of Proposition 1.* By induction on $k \ge 1$.

**Trivial and Base Cases.**
First drop any term with $\beta_i = 0$ (using `A8`, `A7`). If no terms remain, $p = 0$ immediately (with $Q_j = 0$, $|Q_j| = 1$, $\Delta = 0$). Let $d := \max_i d_i \le d_{\max}$ over the remaining nonzero terms.
- If $d = 0$ (which includes $n = 0$), then $p(x; z) = \sum_i \beta_i(z) \cdot 1$ is a sum of canonical representatives in $\mathrm{span}_{\mathbb{F}'}(\mathcal{B}_t)$. Since $p \equiv 0 \pmod{I_t}$ and canonical representatives in $R_t$ are unique, $\sum_i \beta_i(z)$ is identically the zero polynomial in $\mathbb{F}'[z_1, \dots, z_t]$; collecting like monomials in $\mathcal{B}_t$ and applying `A10` proves $p = 0$ in size $O(k t d_{\max} D_t^2) = O(k_0^2 d_{\max}^{2 k_0 + 1})$, with $Q_j = 0$, $|Q_j| = 1$, and $\Delta = 0$.
- If $k = 1$ and $d \ge 1$: since every factor $\lambda_{1, j}(x)$ has nonzero homogeneous $x$-linear part and $\beta_1 \neq 0$ in $R_t$, pick $v \in (\mathbb{F}')^n$ with $\prod_{j=1}^d \lambda_{1, j}^{\mathrm{hom}}(v) = c \in (\mathbb{F}')^\times$; then the coefficient of $s^d$ in $p(s v; z)$ is $c \beta_1(z) \not\equiv 0 \pmod{I_t}$, contradicting $p \equiv 0 \pmod{I_t}$. Hence $k = 1$ only occurs with $d = 0$ (already handled above).

**Inductive Step ($k \ge 2$, $d \ge 1$, $n \ge 1$).**
Reorder the summands in size $O(k^2 \cdot \mathrm{size}(p))$ so that the first term has maximum degree $d_1 = d = \max_i d_i$.

**Step 1: Invertible linear change of variables $\tau$.**
For each $j \in \{1, \dots, d\}$, the homogeneous linear part $\lambda_{1, j}^{\mathrm{hom}}(x) \in \mathbb{F}'[x_1, \dots, x_n]$ is nonzero. Because $|\mathbb{F}'| > d$, we choose $v = (v_1, \dots, v_n) \in (\mathbb{F}')^n$ deterministically coordinate by coordinate (at coordinate $r$, each factor whose last nonzero coefficient is $x_r$ forbids at most one value of $v_r$, leaving at least $|\mathbb{F}'| - d \ge 1$ valid choices) so that $c_{1, j} := \lambda_{1, j}^{\mathrm{hom}}(v) \neq 0$ for all $j = 1, \dots, d$. Extend $v$ to an invertible $n \times n$ matrix $M \in \mathrm{GL}_n(\mathbb{F}')$ with first column $v$ and inverse $M^{-1}$.

Set $x = M u$ where $u = (u_1, u')$, $u' = (u_2, \dots, u_n)$, and let $p^\tau(u; z) := p(M u; z)$. Factoring $c_{1, j} \in (\mathbb{F}')^\times$ out of each factor of $T_1^\tau$ and grouping factors with identical affine $u'$-part gives a division-free $\mathbb{P}_c(\mathbb{F}')$ proof (of size $O(d^3 n + d^2 t D_t)$) of:
$$T_1^\tau(u_1, u'; z) \;=\; c \cdot \prod_{a=1}^{\ell} P_a(u_1, u', z), \qquad c := \prod_{j=1}^{d} c_{1, j} \in (\mathbb{F}')^\times,$$
where $\alpha_1(u'), \dots, \alpha_\ell(u') \in \mathbb{F}'[u']$ are **pairwise distinct** affine linear forms in $u'$, $e_a \ge 1$ satisfy $\sum_{a=1}^\ell e_a = d$, and
$$P_a(u_1, u', z) \;=\; \prod_{b=1}^{e_a} \bigl(u_1 - \alpha_a(u') + \tilde{m}_{a, b}(z)\bigr), \qquad \tilde{m}_{a, b} \in \mathrm{span}_{\mathbb{F}'}(\mathcal{B}_t \setminus \{1\}).$$

**Step 2: $\ell$ recursive calls at top fan-in $k - 1$ over $R_{t+1}^{(a)}$.**
Fix $a \in \{1, \dots, \ell\}$. Introduce a fresh indeterminate $z_{t+1}$, define
$$S_{t+1}^{(a)}(z_1, \dots, z_t, z_{t+1}) \;:=\; \prod_{b=1}^{e_a} \bigl(z_{t+1} + \tilde{m}_{a, b}(z_1, \dots, z_t)\bigr),$$
and extend $\mathcal{T}$ to the height-$(t+1)$ Kayal–Saxena tower $\mathcal{T}^{(a)}$ with $I_{t+1}^{(a)} = \langle S_1, \dots, S_t, S_{t+1}^{(a)} \rangle$ and dimension $D_{t+1}^{(a)} = e_a D_t \le d_{\max} D_t$.

Apply the affine substitution $u_1 \mapsto z_{t+1} + \alpha_a(u')$ to $p^\tau(u_1, u'; z)$:
- The first term $\beta_1 T_1^\tau(z_{t+1} + \alpha_a(u'), u'; z)$ becomes $\bigl(\beta_1 c \prod_{b \neq a} P_b(z_{t+1} + \alpha_a(u'), u', z)\bigr) \cdot S_{t+1}^{(a)}$, directly a multiple of $S_{t+1}^{(a)}$.
- For each remaining term $i \in \{2, \dots, k\}$ and each linear factor $L_{i, j}^\tau(u_1, u'; z) = \gamma_0 + \gamma_1 u_1 + \sum_{r=2}^n \gamma_r u_r + m(z)$, substituting $u_1 = z_{t+1} + \alpha_a(u')$ yields $\tilde{\lambda}(u') + \bigl(\gamma_1 z_{t+1} + m(z)\bigr)$:
  - *Case A ($\tilde{\lambda}(u') = \tilde{\lambda}_0 \in \mathbb{F}'$ has zero $u'$-part):* The factor lies in $\mathbb{F}'[z_1, \dots, z_{t+1}]$. If $e_a = 1$, first rewrite $\tilde{\lambda}_0 + \gamma_1 z_{t+1} + m(z) = \gamma_1 S_{t+1}^{(a)} + \bigl(\tilde{\lambda}_0 + m(z) - \gamma_1 \tilde{m}_{a, 1}(z)\bigr)$ and telescope out the $S_{t+1}^{(a)}$ multiples via Lemma 1(2) so every remaining factor lies in $\mathrm{span}_{\mathbb{F}'}(\mathcal{B}_{t+1}^{(a)})$ (for $e_a \ge 2$, $\tilde{\lambda}_0 + \gamma_1 z_{t+1} + m(z)$ already lies in $\mathrm{span}_{\mathbb{F}'}(\mathcal{B}_{t+1}^{(a)})$). Multiply all canonical Case-A factors into $\beta_i(z)$ sequentially and reduce modulo $I_{t+1}^{(a)}$ via Lemma 2(3) to obtain a canonical coefficient $\gamma_i \in \mathrm{span}_{\mathbb{F}'}(\mathcal{B}_{t+1}^{(a)})$ and explicit $I_{t+1}^{(a)}$-remainders.
  - *Case B ($\tilde{\lambda}(u')$ has nonzero $u'$-part):* If $e_a \ge 2$, then $\gamma_1 z_{t+1} + m(z)$ is already in $\mathrm{span}_{\mathbb{F}'}(\mathcal{B}_{t+1}^{(a)} \setminus \{1\})$. If $e_a = 1$, then $S_{t+1}^{(a)} = z_{t+1} + \tilde{m}_{a, 1}(z)$, so $\gamma_1 z_{t+1} + m(z) = \gamma_1 S_{t+1}^{(a)} + \bigl(m(z) - \gamma_1 \tilde{m}_{a, 1}(z)\bigr)$ with $m(z) - \gamma_1 \tilde{m}_{a, 1}(z) \in \mathrm{span}_{\mathbb{F}'}(\mathcal{B}_{t+1}^{(a)} \setminus \{1\})$; telescoping across the Case-B factors (Lemma 1(2)) isolates all $S_{t+1}^{(a)}$ multiples.

This produces a $\Sigma\Pi\Sigma(k-1)$ polynomial $p^{(a)}(u'; z_1, \dots, z_{t+1}) = \sum_{i=2}^k \gamma_i T_i'(u'; z, z_{t+1})$ over $R_{t+1}^{(a)}$ satisfying all hypotheses of Proposition 1 (in particular $p^{(a)} \equiv 0 \pmod{I_{t+1}^{(a)}}$ since $p^\tau \equiv 0 \pmod{I_t} \subseteq I_{t+1}^{(a)}$), together with a division-free $\mathbb{P}_c(\mathbb{F}')$ proof of size $\mathrm{poly}(n, k_0, (3 d_{\max}^2)^{t+1})$ of
$$p^\tau(z_{t+1} + \alpha_a(u'), u'; z) \;=\; p^{(a)}(u'; z, z_{t+1}) \;+\; A_a \cdot S_{t+1}^{(a)} \;+\; \sum_{j=1}^{t} B_{a, j} \cdot S_j,$$
where $|A_a|, |B_{a, j}| \le \mathrm{poly}(n, k_0, (3 d_{\max}^2)^{t+1})$ and $\deg_{\{u', z, z_{t+1}\}}^{\mathrm{syn}}(A_a), \deg_{\{u', z, z_{t+1}\}}^{\mathrm{syn}}(B_{a, j}) \le O(k_0^2 d_{\max}^2)$ (by Lemma 2(3), since each Case-A reduction quotient has $z$-degree $O((t+1)^2 d_{\max}^2)$ and multiplies at most $d_{\max}$ factors of degree $\le (t+1) d_{\max}$).

By the induction hypothesis at $(k - 1, t + 1)$, $p^{(a)} = Q'_{a, t+1} S_{t+1}^{(a)} + \sum_{j=1}^t Q'_{a, j} S_j$ has a division-free $\mathbb{P}_c(\mathbb{F}')$ proof of size $\le S(k - 1, t + 1)$ with $\deg_{\{u', z, z_{t+1}\}}^{\mathrm{syn}}(Q'_{a, j}) \le \Delta(k - 1, t + 1)$ and $|Q'_{a, j}| \le C(k - 1, t + 1)$. Substituting back $z_{t+1} \mapsto u_1 - \alpha_a(u')$ (Fact 1, size blowup $O(n)$) turns $S_{t+1}^{(a)}$ back into $P_a(u_1, u', z)$, leaves $S_1, \dots, S_t$ identically fixed, and preserves total $\{u, z\}$-syntactic degree (since $u_1 - \alpha_a(u')$ has degree $1$). Rewriting $(u_1 - \alpha_a(u')) + \alpha_a(u') = u_1$ throughout $p^\tau$ yields a **division-free $\mathbb{P}_c(\mathbb{F}')$ proof** of:
$$p^\tau(u_1, u'; z) \;=\; H_a(u_1, u', z) \cdot P_a(u_1, u', z) \;+\; \sum_{j=1}^{t} U_{a, j}(u_1, u', z) \cdot S_j(z) \qquad (1 \le a \le \ell), \tag{$\clubsuit_a$}$$
where every $H_a, U_{a, j}$ is division-free with
$$\deg_{\{u, z\}}^{\mathrm{syn}}(H_a),\; \deg_{\{u, z\}}^{\mathrm{syn}}(U_{a, j}) \;\le\; \Delta_{\mathrm{rec}} \;:=\; \Delta(k - 1, t + 1) + O(k_0^2 d_{\max}^2),$$
$$|H_a|,\; |U_{a, j}| \;\le\; O(n) \cdot C(k - 1, t + 1) + \mathrm{poly}\!\bigl(n, k_0, (3 d_{\max}^2)^{t+1}\bigr),$$
and each proof has size $O\bigl(n \cdot S(k - 1, t + 1) + \mathrm{poly}(n, k_0, (3 d_{\max}^2)^{t+1})\bigr)$.

**Step 3: One-shot combination via Partial Fractions (Lemma 4) and Nilpotency Lift (Lemma 3).**
Apply Lemma 4 to $\alpha_1(u'), \dots, \alpha_\ell(u')$ with multiplicities $e_1, \dots, e_\ell$ to obtain circuits $B_1(u_1, u'), \dots, B_\ell(u_1, u')$ (whose only division gates are $(\alpha_b(u') - \alpha_a(u'))^{-1}$) and a $\mathbb{P}_c^{-1}(\mathbb{F}')$ proof of size $O(d^6 + d^5 n)$ of
$$\sum_{a=1}^{\ell} B_a(u_1, u') \cdot \prod_{b \neq a} \bar{P}_b(u_1, u') \;=\; 1, \qquad \bar{P}_b := (u_1 - \alpha_b(u'))^{e_b}.$$

- If $t = 0$, then $P_b = \bar{P}_b$; set $\widetilde{B}_a := B_a$ and $W_j := 0$.
- If $t \ge 1$, for each $a \in \{1, \dots, \ell\}$ telescope $\prod_{b \neq a} P_b = \prod_{b \neq a} \prod_{r=1}^{e_b} \bigl((u_1 - \alpha_b) + \tilde{m}_{b, r}\bigr)$ around $\prod_{b \neq a} \bar{P}_b$ via Lemma 1(2) and factor the canonical zero-constant-term polynomials $\tilde{m}_{b, r}(z)$ by their first variable $z_j$ to write
  $$\sum_{a=1}^{\ell} B_a \cdot \prod_{b \neq a} P_b \;=\; 1 + M, \qquad M \;=\; \sum_{j=1}^{t} z_j \cdot M_j(u_1, u', z),$$
  where $|M_j| = O(d^4 n + d^3 D_t)$ and $\deg_{\{u_1, z\}}^{\mathrm{syn}}(M_j) \le O(d^2 + t d^2) = O(k_0 d_{\max}^2)$. Applying the finite geometric series (Lemma 1(4)) with $N = D_t$ and explicit nilpotency (Lemma 3) to $M^{D_t} = \sum_{j=1}^t V_j^{\mathrm{nil}} S_j$ yields, with $G := \sum_{r=0}^{D_t - 1} (-M)^r$, $\widetilde{B}_a := B_a \cdot G$, and $W_j := (-1)^{D_t + 1} V_j^{\mathrm{nil}}$, a $\mathbb{P}_c^{-1}(\mathbb{F}')$ proof of size $\mathrm{poly}(n, k_0, d_{\max}, D_t)$ of:
  $$\sum_{a=1}^{\ell} \widetilde{B}_a(u_1, u', z) \cdot \prod_{b \neq a} P_b(u_1, u', z) \;=\; 1 + \sum_{j=1}^{t} W_j(u_1, u', z) \cdot S_j(z). \tag{$\spadesuit_t$}$$
  Notice that $\deg_{\{u_1, z\}}^{\mathrm{syn}}(\widetilde{B}_a), \deg_{\{u_1, z\}}^{\mathrm{syn}}(W_j) \le O(k_0^2 d_{\max}^2 D_t)$ (and if no division gates appear in $B_a$, the same $O(k_0^2 d_{\max}^2 D_t)$ bound holds for total $\{u, z\}$-syntactic degree).

Multiplying $(\spadesuit_t)$ by $p^\tau$, substituting $(\clubsuit_a)$ into the $a$-th summand on the left, using $c \prod_{b=1}^\ell P_b = T_1^\tau$, and rearranging gives a $\mathbb{P}_c^{-1}(\mathbb{F}')$ proof $\Pi_\diamondsuit$ of:
$$p^\tau(u_1, u'; z) \;=\; T_1^\tau(u_1, u'; z) \cdot Q(u_1, u', z) \;+\; \sum_{j=1}^{t} V_j(u_1, u', z) \cdot S_j(z), \tag{$\diamondsuit$}$$
where $Q := c^{-1} \sum_{a=1}^\ell \widetilde{B}_a H_a$, $V_j := \sum_{a=1}^\ell \widetilde{B}_a U_{a, j} \prod_{b \neq a} P_b - p^\tau W_j$,
$$D_Q \;:=\; \deg_{\{u_1\}}^{\mathrm{syn}}(Q) \;\le\; \deg_{\{u_1, z\}}^{\mathrm{syn}}(Q) \;\le\; \Delta_{\mathrm{rec}} + O(k_0^2 d_{\max}^2 D_t),$$
$$|Q|,\; |V_j| \;\le\; O(d_{\max} n) \cdot C(k - 1, t + 1) + \mathrm{poly}\!\bigl(n, k_0, (3 d_{\max}^2)^{t+1}\bigr),$$
and $\mathrm{size}(\Pi_\diamondsuit) \le O\bigl(d n \cdot S(k - 1, t + 1) + \mathrm{poly}(n, k_0, (3 d_{\max}^2)^{t+1})\bigr)$. Crucially, because all subproofs $(\clubsuit_a)$ are division-free, **every division gate in $\Pi_\diamondsuit$ has the form $(\alpha_b(u') - \alpha_a(u'))^{-1}$ and contains neither $u_1$ nor $z$**.

**Step 4: Zero-Pruned $u_1$-Homogenization (Lemma 5) and Descending Coefficient Elimination.**
Set $M_{\mathrm{hom}} := d + D_Q$ and apply Lemma 5 (zero-pruned grading by $\{u_1\}$) to $\Pi_\diamondsuit$. This produces, in total size $O(\mathrm{size}(\Pi_\diamondsuit) \cdot (M_{\mathrm{hom}} + 1)^5)$, $\mathbb{P}_c^{-1}(\mathbb{F}')$ proofs of the $u_1^m$-coefficient identities for $m = d, d + 1, \dots, d + D_Q$:
$$(p^\tau)^{[m]} \;=\; \sum_{s=0}^{d} (T_1^\tau)^{[s]} \cdot Q^{[m - s]} \;+\; \sum_{j=1}^{t} V_j^{[m]} \cdot S_j(z)$$
(using $(T_1^\tau)^{[s]} \equiv 0$ for $s > d$, $Q^{[r]} \equiv 0$ for $r > D_Q$, and $S_j^{[0]} \equiv S_j$, $S_j^{[i]} \equiv 0$ for $i \ge 1$ syntactically under zero-pruning). Observe:
1. $(T_1^\tau)^{[d]} = c \in (\mathbb{F}')^\times$ (proved in $O(d^3)$ size by induction on the $d$ linear factors of $T_1^\tau$).
2. For $m > d$, $(p^\tau)^{[m]} \equiv 0$ (since $\deg_{\{u_1\}}^{\mathrm{syn}}(p^\tau) \le d$).
3. For $m = d$: every term $\beta_i T_i^\tau$ with $d_i < d$ has $(T_i^\tau)^{[d]} \equiv 0$, and every term with $d_i = d$ has $(T_i^\tau)^{[d]} = c_i \in \mathbb{F}'$, so $(p^\tau)^{[d]} = \sum_{i : d_i = d} c_i \beta_i(z) \in \mathrm{span}_{\mathbb{F}'}(\mathcal{B}_t)$. Since $p^\tau \equiv 0 \pmod{I_t}$, its $u_1^d$-coefficient vanishes modulo $I_t$; by uniqueness of canonical representatives in $R_t$, $\sum_{i : d_i = d} c_i \beta_i(z)$ is identically the zero polynomial in $\mathbb{F}'[z_1, \dots, z_t]$, proved equal to $0$ in size $O(k t d_{\max} D_t^2)$ by collecting basis monomials and applying `A10`.

Therefore, for $r = D_Q, D_Q - 1, \dots, 0$ (setting $m = d + r$), we derive by descending induction
$$Q^{[r]} \;=\; \sum_{j=1}^{t} \widehat{q}_{r, j}(u', z) \cdot S_j(z) \qquad \text{(or } Q^{[r]} = 0 \text{ when } t = 0\text{)},$$
where $\widehat{q}_{r, j}$ is defined by the shared-DAG linear recurrence:
$$\widehat{q}_{r, j} \;:=\; -c^{-1} \left(V_j^{[d + r]} \;+\; \sum_{s=0}^{d-1} (T_1^\tau)^{[s]} \cdot \widehat{q}_{d + r - s, j}\right) \qquad (\widehat{q}_{u, j} := 0 \text{ for } u > D_Q).$$
Because the circuits $V_j^{[0]}, \dots, V_j^{[M_{\mathrm{hom}}]}$ have combined DAG size $O(|V_j| (M_{\mathrm{hom}} + 1)^2)$ and each step $r$ adds $O(d)$ gates sharing all previously built $\widehat{q}_{u, j}$ ($u > r$) and $(T_1^\tau)^{[s]}$, the combined DAG containing all $\widehat{q}_{0, j}, \dots, \widehat{q}_{D_Q, j}$ has size at most $O(|V_j| (M_{\mathrm{hom}} + 1)^2 + d (M_{\mathrm{hom}} + 1) + d^3 (n + t D_t))$.

Check the $\{u_1, z\}$-syntactic degree of $\widehat{q}_{r, j}$: because zero-pruning eliminates every term whose $u_1$-degree exceeds $s$, each $(T_1^\tau)^{[s]}$ ($s < d$) is a sum of products of $d - s$ factors of $z$-degree $\le t d_{\max}$ (and $s$ scalar $u_1$-coefficients), hence has $\deg_z^{\mathrm{syn}}((T_1^\tau)^{[s]}) \le (d - s) t d_{\max}$ strictly (and $\deg_{\{u', z\}}^{\mathrm{syn}}((T_1^\tau)^{[s]}) \le (d - s)(t d_{\max} + 1)$). Shifting the index down from $d + r - s$ to $r$ decreases the index by $d - s$; by descending induction from $r = D_Q$ to $r = 0$,
$$\deg_{\{u_1, z\}}^{\mathrm{syn}}(\widehat{q}_{r, j}) \;\le\; \deg_{\{u_1, z\}}^{\mathrm{syn}}(V_j) + (D_Q - r) \cdot t d_{\max} \;\le\; (t d_{\max} + 1) D_Q + \Delta_{\mathrm{rec}} + O(k_0^2 d_{\max}^2 D_t).$$
Reconstructing $Q = \sum_{r=0}^{D_Q} Q^{[r]} u_1^r$ via Lemma 5(2) (which costs **$O(|Q|^2 (D_Q + 1)^4)$**, using the inductive circuit-DAG bound on $|Q|$ rather than squaring $S(k - 1, t + 1)$!), substituting $Q^{[r]} = \sum_j \widehat{q}_{r, j} S_j$, transposing over $(r, j)$, and plugging into $(\diamondsuit)$ produces a $\mathbb{P}_c^{-1}(\mathbb{F}')$ proof $\Pi_\heartsuit$ of
$$p^\tau(u_1, u'; z) \;=\; \sum_{j=1}^{t} \widetilde{Q}_j(u_1, u', z) \cdot S_j(z) \qquad \text{(or } p^\tau = 0 \text{ when } t = 0\text{)}, \tag{$\heartsuit$}$$
where $\widetilde{Q}_j := T_1^\tau \cdot \sum_{r=0}^{D_Q} \widehat{q}_{r, j} u_1^r + V_j$ satisfies
$$\deg_{\{u_1, z\}}^{\mathrm{syn}}(\widetilde{Q}_j) \;\le\; (t d_{\max} + 2) \Delta(k - 1, t + 1) + O(k_0^3 d_{\max}^3 D_t),$$
$$|\widetilde{Q}_j| \;\le\; O\bigl((M_{\mathrm{hom}} + 1)^2 \cdot |V_j| + d(M_{\mathrm{hom}} + 1) + d^3(n + t D_t)\bigr),$$
$$\mathrm{size}(\Pi_\heartsuit) \;\le\; O\Bigl(\mathrm{size}(\Pi_\diamondsuit) \cdot (M_{\mathrm{hom}} + 1)^5 \;+\; |Q|^2 \cdot (M_{\mathrm{hom}} + 1)^4 \;+\; (M_{\mathrm{hom}} + 1)^3 t^3 |\widetilde{Q}_j|\Bigr),$$
and **still the only division gates in $\Pi_\heartsuit$ are $(\alpha_b(u') - \alpha_a(u'))^{-1}$**.

**Step 5: $w'$-Power-Series Division Elimination (Lemma 6) and Inverse Linear Map $\tau^{-1}$.**
- *Division-free fast path:* If $\Pi_\heartsuit$ already contains no division gates (e.g., $\ell = 1$, $n = 1$, or all $\Delta_{a, b} \in (\mathbb{F}')^\times$ are nonzero scalar constants), skip the shift and set $\overline{Q}_j := \widetilde{Q}_j$. Since every circuit in Steps 2–4 is division-free in this branch, the exact same descending induction on $\{u, z\}$-syntactic degree using $\deg_{\{u', z\}}^{\mathrm{syn}}((T_1^\tau)^{[s]}) \le (d - s)(t d_{\max} + 1)$ yields $\deg_{\{u, z\}}^{\mathrm{syn}}(\overline{Q}_j) \le (t d_{\max} + 2) \Delta(k - 1, t + 1) + O(k_0^3 d_{\max}^3 D_t)$ directly, with $|\overline{Q}_j| = |\widetilde{Q}_j|$.
- *General division-elimination path:* Otherwise, there are $\binom{\ell}{2} \le \binom{d}{2} < |\mathbb{F}'|$ nonzero affine linear forms $\Delta_{a, b}(u') = \alpha_b(u') - \alpha_a(u') \in \mathbb{F}'[u']$ ($1 \le a < b \le \ell$). Choosing $\mathbf{a} \in (\mathbb{F}')^{n-1}$ coordinate by coordinate (avoiding at most $\binom{d}{2}$ forbidden values per coordinate, since $|\mathbb{F}'| > \binom{d}{2}$) ensures $\Delta_{a, b}(\mathbf{a}) \neq 0$ for all $a < b$.

  Substitute $u' \mapsto \mathbf{a} + w'$ into $\Pi_\heartsuit$ (Fact 1, size blowup $O(1)$): every division gate becomes $G_{a, b}(w')^{-1}$ where $G_{a, b}(w')$ is an affine-linear circuit in $w'$ whose constant subcircuit $G_{a, b}^{(0)}$ evaluates to $c_{a, b} = \Delta_{a, b}(\mathbf{a}) \in (\mathbb{F}')^\times$ and whose degree-$\ge 2$ components vanish syntactically. Apply Lemma 6 (zero-pruned truncation in $w'$ to degree $d$) to obtain a **division-free $\mathbb{P}_c(\mathbb{F}')$ proof** of
  $$p^\tau(u_1, \mathbf{a} + w'; z) \;=\; \sum_{j=1}^{t} \overline{Q}_j(u_1, w', z) \cdot S_j(z)$$
  of total size $O\bigl(\mathrm{size}(\Pi_\heartsuit) \cdot (d + 1)^5 + |p^\tau|^2 (d + 1)^4\bigr)$, with $\deg_{w'}^{\mathrm{syn}}(\overline{Q}_j) \le d$, $\deg_{\{u_1, z\}}^{\mathrm{syn}}(\overline{Q}_j) \le \deg_{\{u_1, z\}}^{\mathrm{syn}}(\widetilde{Q}_j)$ (hence total $\{u_1, w', z\}$-syntactic degree at most $\deg_{\{u_1, z\}}^{\mathrm{syn}}(\widetilde{Q}_j) + d$), and $|\overline{Q}_j| \le O(|\widetilde{Q}_j| \cdot (d + 1)^2)$.

In both branches, substitute back $w' \mapsto u' - \mathbf{a}$ (when shifted) and $u \mapsto M^{-1} x$ (Fact 1, multiplying circuit DAG size and proof size by $O(n)$, while preserving total $\{x, z\}$-syntactic degree since both substitutions are affine linear!), and prove $p(x; z) = p^\tau(M^{-1} x; z)$ in size $O(k d n^2)$ by expanding $M(M^{-1} x) = x$ in every linear factor. This yields the desired **division-free $\mathbb{P}_c(\mathbb{F}')$ proof** of $p(x; z) = \sum_{j=1}^t Q_j(x; z) S_j(z)$.

**Step 6: Solving the Syntactic Degree, Quotient DAG Size, and Proof-Size Recurrences.**
1. *Syntactic degree $\Delta(k, t)$ ($k + t \le k_0$):* From Steps 4–5 (both branches), with $D_t \le d_{\max}^t$ and $t \le k_0 - k$,
   $$\Delta(k, t) \;\le\; (k_0 d_{\max} + 2) \cdot \Delta(k - 1, t + 1) + C_0 k_0^3 d_{\max}^{t + 3}, \qquad \Delta(1, t) = 0.$$
   Unwinding $k - 1$ times along $(k, t) \to (k - 1, t + 1) \to \dots \to (1, k + t - 1)$ (where at step $i \in \{0, \dots, k - 2\}$ the tower height is $t + i \le k + t - 2 < k_0$) yields
   $$\Delta(k, t) \;\le\; \sum_{i=0}^{k-2} (k_0 d_{\max} + 2)^{i} \cdot C_0 k_0^3 d_{\max}^{t + i + 3} \;\le\; \bigl(k_0 (d_{\max} + 2)\bigr)^{2(k + t) + 6} \;\le\; \bigl(k_0 (d_{\max} + 2)\bigr)^{2 k_0 + 6},$$
   and consequently $M_{\mathrm{hom}} = d + D_Q \le \bigl(k_0(d_{\max} + 2)\bigr)^{O(k_0)}$.
2. *Quotient circuit DAG size $C(k, t)$ ($k + t \le k_0$):* Combining Steps 2–5 yields the strictly **linear** DAG-size recurrence
   $$C(k, t) \;\le\; C_1 \cdot (n + 1)^2 \cdot (d_{\max} + 1)^3 \cdot (M_{\mathrm{hom}} + 1)^2 \cdot C(k - 1, t + 1) \;+\; \mathrm{poly}\!\left(n,\, (k_0 (d_{\max} + 2))^{O(k_0)}\right),$$
   with $C(1, t) \le 1$. Since $(M_{\mathrm{hom}} + 1)^2 \le \bigl(k_0(d_{\max} + 2)\bigr)^{O(k_0)}$, iterating $k - 1$ times yields
   $$C(k, t) \;\le\; (n + 1)^{O(k)} \cdot \bigl(k_0 (d_{\max} + 2)\bigr)^{O(k k_0)}.$$
3. *Total proof size $S(k, t)$ ($k + t \le k_0$):* Combining Steps 2–5 — substituting our single-exponential bound on $C(k - 1, t + 1)$ into Lemma 5(2)'s quadratic term $O(|Q|^2 (M_{\mathrm{hom}} + 1)^4)$ — gives the strictly **linear** proof-size recurrence in $S$:
   $$S(k, t) \;\le\; C_2 \cdot (n + 1)^2 \cdot (d_{\max} + 1)^6 \cdot (M_{\mathrm{hom}} + 1)^5 \cdot S(k - 1, t + 1) \;+\; C_3 \cdot (n + 1)^3 \cdot (d_{\max} + 1)^7 \cdot (M_{\mathrm{hom}} + 1)^4 \cdot C(k - 1, t + 1)^2 \;+\; \mathrm{poly}\!\left(n,\, (k_0 (d_{\max} + 2))^{O(k_0)}\right).$$
   Because $C(k - 1, t + 1)^2 \le (n + 1)^{O(k)} \cdot \bigl(k_0(d_{\max} + 2)\bigr)^{O(k k_0)}$ is already single-exponential and $(M_{\mathrm{hom}} + 1)^5 \le \bigl(k_0(d_{\max} + 2)\bigr)^{O(k_0)}$, iterating $k - 1$ times from $S(1, t) = O(k_0^2 d_{\max}^{2 k_0 + 1})$ yields
   $$S(k, t) \;\le\; (n + 1)^{O(k)} \cdot \bigl(k_0 (d_{\max} + 2)\bigr)^{O(k k_0)}.$$
   This completes the proof of Proposition 1. $\square$

### 6.3 Proof of Theorem 1

1. Apply Proposition 1 with $k = k_0$, $t = 0$, and $d_{\max} = d$ to the normalized formula $p(x)$ over $\mathbb{F}'$. This gives a division-free $\mathbb{P}_c(\mathbb{F}')$ proof of $C(x) = 0$ of total size $S' \le (n + 1)^{O(k)} \cdot (k (d + 1))^{O(k^2)}$.
   - If $\mathbb{F}' = \mathbb{F}$, we are done.
   - If $\mathbb{F} = \mathbb{F}_q$ was extended to $\mathbb{F}' = \mathbb{F}_{q^r}$ with $r = O(\log(d + 2))$, apply Lemma 7 to obtain a division-free $\mathbb{P}_c(\mathbb{F}_q)$ proof of $C(x) = 0$ of total size $O(S' \cdot r^9) = (n + 1)^{O(k)} \cdot (k (d + 1))^{O(k^2)}$. This proves Theorem 1(1).
2. Reassociating §2.2's left-associated sums and products in $C(x)$ via `A3` and `A5` proves $C(x) = C_{\mathrm{bal}}(x)$ in size $O(|C|^2) = \mathrm{poly}(k, d, n)$, where $C_{\mathrm{bal}}(x)$ is an equivalent balanced binary-gate $\Sigma\Pi\Sigma(k)$ formula of syntactic degree $d$ and depth $t_0 = O(\log(k + 1) + \log(d + 1) + \log(n + 2))$. Applying Hrubeš–Tzameret's depth-reduction theorem (*SIAM J. Comput.* 2015, Theorem 2.2 / Corollary 2.3; `arXiv:1112.6265`, Theorem 5 / Theorem 21) to the $\mathbb{P}_c(\mathbb{F})$ proof of $C_{\mathrm{bal}}(x) = 0$ from (1) yields a $\mathbb{P}_c(\mathbb{F})$ proof of size $\mathrm{poly}(\mathrm{size}(\Pi), d) = (n + 1)^{O(k)} \cdot (k (d + 1))^{O(k^2)}$ and circuit depth
   $$O\!\left(t_0 + \log(\mathrm{size}(\Pi) + 1) \cdot \log(d + 2) + \log^2(d + 2)\right) \;=\; O\!\left(\log(n + 2) + \bigl(k \log(n + 2) + k^2 \log(k(d + 2))\bigr)\log(d + 2)\right).$$
   This proves Theorem 1(2).
3. Over $\mathbb{F}_2$, every $\mathbb{P}_c(\mathbb{F}_2)$ proof line is a propositional tautology with `$+$` interpreted as $\oplus$ and `$\cdot$` as $\land$ (Hrubeš–Tzameret 2015, Section 2.5 / Theorem 2.11; Pitassi–Tzameret 2016, Section 6.1). Because the circuits in Theorem 1(2) have size $\mathrm{poly}(n, d)$ and depth $O(\log^2(nd))$ for constant $k$, the proof translates directly into an $\mathrm{NC}^2$-Frege proof (and hence an Extended Frege proof) of polynomial size. This proves Theorem 1(3). $\square$

---

## 7. Remarks on Lower-Bound Barriers and Open Directions

1. **Why Hrubeš–Tzameret's ring lower bound (`CCC 2009`, Theorem 4.1) does not lift to fields by ideal-generator counting:** In Hrubeš–Tzameret (2009, Section 4.1), the exponential lower bound $2^n$ for $\prod_{i=1}^n (a_i x_i + b_i) = 0$ over the quotient ring $S = R^* / I$ ($I = \langle \Gamma_X : X \subseteq [n] \rangle$) relies on every generating set of $I$ having size $\ge 2^n$. Over any field $\mathbb{F}$ (or even any integral domain obtained by localizing at a prime $\mathfrak{p}$), the kernel of the evaluation map $\mathbb{Z}[a_1, \dots, a_M] \to \mathbb{F}$ is a prime ideal of the regular ring $\mathbb{Z}[a_1, \dots, a_M]$ (Krull dimension $M + 1$), hence has height at most $M + 1$ (at most $M$ in characteristic $0$), and its localization is generated by at most $M + 1$ elements; therefore no constant-table generator-counting argument can give superlinear lower bounds over a field.
2. **Remaining open problems:**
   - **$\mathbb{P}_f(\mathbb{F}_p)$ in positive characteristic:** Do all identically zero $\Sigma\Pi\Sigma(k)$ formulas of constant top fan-in $k$ over $\mathbb{F}_2$ (in particular, Kayal–Saxena's Lemma 2.3 family of degree $d = 2^{m-1}$ and rank $m + 1$) admit polynomial-size *formula* PI proofs $\mathbb{P}_f(\mathbb{F}_2)$ (and hence polynomial-size Frege proofs)?
   - **Exponent improvement in $\mathbb{P}_c(\mathbb{F})$:** Can the size bound $(n + 1)^{O(k)} (k(d+1))^{O(k^2)}$ in Theorem 1(1) be tightened to $\mathrm{poly}(n, d^{O(k)})$ matching Kayal–Saxena's time complexity?
   - **Lower bounds:** Proving superpolynomial lower bounds for unrestricted $\mathbb{P}_f(\mathbb{F})$, $\mathbb{P}_c(\mathbb{F})$, or general (non-analytic) depth-3 $\mathbb{P}_f(\mathbb{F})$ remains open.

---

## 8. Mechanical Verification Summary

The accompanying standalone pure-stdlib script [`verify.py`](./verify.py) implements our entire constructive Kayal–Saxena $\to \mathbb{P}_c(\mathbb{F})$ compiler (Lemmas 1–7 and Proposition 1) together with an **independent syntactic line-by-line $\mathbb{P}_c(\mathbb{F})$ verifier** that checks every axiom `A1`–`A10`, every rule `R1`–`R4`, strict absence of division gates in every final proof, and exact symbolic polynomial identity soundness. Executed via `.venv/bin/python -W error -u verify.py`, it verifies:

- **Suite 0:** Self-AST audit confirming zero `float`/`complex` literals, zero `ast.Div` (`/`), and pure Python stdlib imports.
- **Suite 1:** Unit syntactic verification of all 7 Lemmas (including height-2 tower $R_2$ canonical multiplication and explicit nilpotency $W^{D_2} \in \langle S_1, S_2 \rangle$ with nontrivial nilpotent root $r_{2, 1} = z_0$, $\ell = 3$ binomial Bézout partial fractions, graded homogenization, power-series division elimination, and $r$-tuple extension elimination $\mathbb{F}_{2^3} \to \mathbb{F}_2$ and $\mathbb{F}_{3^2} \to \mathbb{F}_3$).
- **Suite 2:** End-to-end compilation and independent line-by-line syntactic verification of division-free $\mathbb{P}_c(\mathbb{F})$ proofs across 11 concrete benchmark identities over $\mathbb{Q}$, $\mathbb{F}_2$, and $\mathbb{F}_3$, including:
  - Kayal–Saxena Example 1.1 over $\mathbb{Q}$ ($k=3, d=2, n=3$);
  - Kayal–Saxena Lemma 2.3 over $\mathbb{F}_2$ ($m=2, k=3, d=2, \mathrm{rank}=3$, compiled $\mathbb{F}_4 \to \mathbb{F}_2$);
  - Repeated-factor local-ring identities over $\mathbb{F}_2$ ($e_1 = 2$), $\mathbb{Q}$ ($e_1 = 2$), and $\mathbb{F}_3$ ($e_1 = 3$, compiled $\mathbb{F}_9 \to \mathbb{F}_3$);
  - Height-3 local-ring tower $R_3$ ($k=4, d=2, e_1 = e_2 = e_3 = 2, D_3 = 8$) identity $(x+y+z)^2 + x^2 + y^2 + z^2 = 0$ over $\mathbb{F}_2$;
  - Simple, minimal $k=4, d=2, n=3$ identity $(x+y)^2 + (x-y)(z+y) - (x+z)(x+y) - 2y(x-z) = 0$ exercising all 7 lemmas simultaneously (repeated factor $e_1 = 2$, $\ell = 2$ distinct factors with nonzero nilpotent shifts, geometric nilpotency lift, Bézout partial fractions, $u_1$-homogenization, $w'$-power-series division elimination, and $\mathbb{F}_9 \to \mathbb{F}_3$ extension elimination) over both $\mathbb{Q}$ and $\mathbb{F}_3$;
  - Generic **affine non-homogeneous** identities over $\mathbb{Q}$ exercising constant-denominator ($\delta = 0$) series elimination both directly and at recursion depth $n = 1$: $(x+1)(x+2) - x(x+3) - 2 = 0$, $(x+y+1)(x-y+2) - x(x+3) + y(y-1) - 2 = 0$, and parallel affine hyperplanes $(x+y)(x+y+1) - x(x+2y+1) - y(y+1) = 0$.
- **Suite 3:** Exact symbolic verification of Kayal–Saxena's unbounded-rank families (Lemma 2.3 over $\mathbb{F}_2$ for $m = 2, 3, 4$, confirming $\mathrm{rank} = \log_2 d + 2$, simplicity, and minimality; Lemma 2.4 over $\mathbb{F}_3$ for $m = 2, 3$, confirming $\mathrm{rank} = \log_3 d + 2$).
- **Suite 4:** Adversarial negative checks confirming the independent verifier rejects malformed axioms, illegal division gates, mismatched transitivity, unproved target equations, and forged `proof.proved` dictionaries with empty proof lines.
