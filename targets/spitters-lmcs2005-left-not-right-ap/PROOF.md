# Proof: Constructive Left Almost Periodicity Does Not Imply Right Almost Periodicity (Spitters 2005, §5)

**Source:** Bas Spitters, *"Almost periodic functions, constructively"*, *Logical Methods in Computer Science* **1**(3:3), 2005, pp. 1–7 (`lmcs:2263`, `doi:10.2168/LMCS-1(3:3)2005`, `arXiv:cs/0512009v3`), Section 5 (*Conclusions*), p. 7 (`almostperv2.tex` L521–529).

**Verdict:** **NO** — in Bishop-style constructive mathematics (`BISH`), and even in intuitionistic logic without choice (`IZF`/`CZF`/`MLTT`/`HA^omega`), one **cannot** prove that every left almost periodic function on a topological group is right almost periodic. In fact, even on a **single fixed** countable, discrete, complete, separable, Bishop-locally-compact metric group $G = F_\omega$, the implication forces the **Limited Principle of Omniscience (`LPO`)**, and is therefore **refuted** in Brouwerian intuitionism (`INT`), Russian constructive mathematics (`RUSS`), and Kleene realizability models where `¬LPO` holds.

---

## 1. Definitions and Logical Setting

We follow Spitters (2005), §3–§4 (`almostperv2.tex` L315–325, L432–438), verbatim:

- Let $\mathbb{F}$ be either $\mathbb{R}$ or $\mathbb{C}$. The space $C_b(G, \mathbb{F})$ carries the quasi-norm $\{\|\cdot\|_x : x \in G\}$ with $\|g\|_x := |g(x)|$.
- A subset $A \subseteq C_b(G, \mathbb{F})$ is **totally bounded** if for every $\varepsilon > 0$, there exists a finitely enumerable subset $\{f_1, \dots, f_n\} \subseteq A$ such that for every $f \in A$, there exists $i \in \{1, \dots, n\}$ with $\|f - f_i\|_x < \varepsilon$ for all $x \in G$. (In particular, if $A$ is inhabited, then $n \ge 1$.)
- For a topological group $G$ and $s \in G$, define $(T_s g)(x) := g(sx)$ and $(T^s g)(x) := g(xs)$.
  - $f \in C_b(G, \mathbb{F})$ is **left almost periodic** iff $S_f := \{T_s f : s \in G\}$ is totally bounded in $C_b(G, \mathbb{F})$.
  - $f \in C_b(G, \mathbb{F})$ is **right almost periodic** iff $S^f := \{T^s f : s \in G\}$ is totally bounded in $C_b(G, \mathbb{F})$.
- **Limited Principle of Omniscience (`LPO`):**
  $$\forall \alpha : \mathbb{N} \to \{0, 1\},\quad (\exists k \in \mathbb{N},\; \alpha(k) = 1) \;\lor\; (\forall k \in \mathbb{N},\; \alpha(k) = 0).$$

All arguments below are carried out purely constructively, using **no** Law of Excluded Middle, **no** Markov's principle, and **no** choice axioms (not even countable choice or dependent choice).

---

## 2. Construction of the Fixed Topological Group $G = F_\omega$

Let $G := F_\omega$ be the free group on countably infinitely many generators $\{x_0, x_1, x_2, \dots\}$:

- **Carrier:** finite **reduced words** $w = (\ell_1, \dots, \ell_r)$ over the signed alphabet $\mathbb{Z} \setminus \{0\}$ (where $+(j+1)$ denotes $x_j$ and $-(j+1)$ denotes $x_j^{-1}$ for $j \in \mathbb{N}$), containing no adjacent inverse pair $(\ell_i, \ell_{i+1})$ with $\ell_i = -\ell_{i+1}$. The empty word is denoted $e := ()$.
- **Equality:** componentwise equality of finite integer tuples, which is **decidable**.
- **Operations:** word reduction $\mathrm{red}(u)$ iteratively cancels adjacent pairs $(\ell, -\ell)$ (the unique normal form is standard and elementary by induction on length: pushing letters onto a stack and popping when the new letter equals the negative of the stack top produces the unique reduced word invariant under inserting/deleting adjacent $(\ell, -\ell)$ pairs). Define multiplication $u \cdot v := \mathrm{red}(uv)$ and inversion $(\ell_1, \dots, \ell_r)^{-1} := (-\ell_r, \dots, -\ell_1)$. Clearly $(F_\omega, \cdot, {}^{-1}, e)$ is a group (with $e$ inhabiting it).
- **Proper discrete metric and Bishop local compactness:** Let $c : \mathbb{Z} \setminus \{0\} \xrightarrow{\sim} \mathbb{N}_{\ge 1}$ be the bijection $c(\ell) = 2\ell - 1$ for $\ell > 0$ and $c(\ell) = -2\ell$ for $\ell < 0$. Map each reduced word $w = (\ell_1, \dots, \ell_r)$ to the positive integer $\mathrm{enc}(w) \in \mathbb{N}_{\ge 1}$ whose binary representation is
  $$1\,\underbrace{1\cdots 1}_{c(\ell_1)}\,0\,\underbrace{1\cdots 1}_{c(\ell_2)}\,0\,\cdots\,\underbrace{1\cdots 1}_{c(\ell_r)}\,0$$
  (so $\mathrm{enc}(e) = 1$). Because the leading $1$ precedes blocks $1^{c(\ell_i)}0$ with $c(\ell_i) \ge 1$, the map $\mathrm{enc} : F_\omega \to \mathbb{N}_{\ge 1}$ is **strictly injective** with a primitive-recursive partial decoder $\mathrm{dec} : \mathbb{N}_{\ge 1} \to F_\omega \cup \{\bot\}$ (read blocks of $1$s terminated by $0$ after the leading $1$, and check reducedness).

  Equip $F_\omega$ with the metric
  $$d(u, v) := |\mathrm{enc}(u) - \mathrm{enc}(v)|.$$
  We verify every topological-group property constructively:
  1. **Metric:** Non-negativity, symmetry, and triangle inequality follow from $|\cdot|$ on $\mathbb{Z}$; $d(u, v) = 0 \iff \mathrm{enc}(u) = \mathrm{enc}(v) \iff u = v$ by injectivity.
  2. **Discrete and Hausdorff:** For every $u \in F_\omega$, the open ball $\{v \in F_\omega : d(u, v) < 1\}$ equals $\{u\}$ since $d(u, v) \in \mathbb{N}$.
  3. **Complete:** If $(u_n)$ is Cauchy, pick $N$ such that $d(u_m, u_n) < 1$ for all $m, n \ge N$. Since $d(u_m, u_n) \in \mathbb{N}$, we get $u_m = u_N$ for all $m \ge N$, so $u_n \to u_N \in F_\omega$.
  4. **Bishop-locally-compact (every bounded subset lies in a compact subset):** For each $M \in \mathbb{N}_{\ge 1}$, let $K_M := \{w \in F_\omega : \mathrm{enc}(w) \le M\} = \{\mathrm{dec}(m) : 1 \le m \le M,\; \mathrm{dec}(m) \neq \bot\}$. Because $\mathrm{dec}$ is decidable and $1 \le \mathrm{enc}(e) = 1 \le M$, each $K_M$ is inhabited, finitely enumerable (hence totally bounded), and discrete (hence complete), therefore compact. If $B \subseteq F_\omega$ is bounded, say $d(u, e) \le R$ for all $u \in B$ ($R \in \mathbb{N}$), then $\mathrm{enc}(u) \le R + 1$, so $B \subseteq K_{R+1}$.
  5. **Countable and separable:** $F_\omega = \bigcup_{M=1}^\infty K_M$ is enumerated by $s(0) := e$ and $s(m) := \mathrm{dec}(m)$ if $\mathrm{dec}(m) \neq \bot$, else $e$ (for $m \ge 1$).
  6. **Continuous group operations:** Any compact subset $C \subseteq F_\omega$ is bounded, hence contained in some $K_M$. Choosing $\delta = 1/2$, $d(u, u') < \delta$ implies $u = u'$ (since $d(u, u') \in \mathbb{N}$), so inversion is uniformly continuous on $C$, and similarly multiplication is uniformly continuous on $C_1 \times C_2$ for any compact $C_1, C_2 \subseteq F_\omega$.
  7. **Haar integral:** Counting measure $I(\varphi) = \sum_{w \in K_M} \varphi(w)$ (for any compactly supported $\varphi$ vanishing outside $K_M$) is constructively well-defined, positive, linear, and both left- and right-invariant.

---

## 3. The Family of Functions $\{f_\alpha\}_{\alpha \in 2^{\mathbb{N}}}$

Let $S_3$ be the symmetric group on $\{0, 1, 2\}$ with composition $(pq)(i) := p(q(i))$, identity $\mathrm{id} = (0, 1, 2)$, 3-cycle $c = (1, 2, 0)$ (so $c(0)=1, c(1)=2, c(2)=0$, $c^2 = (2, 0, 1)$, $c^3 = \mathrm{id}$), and transposition $t = (1, 0, 2)$ (swapping $0 \leftrightarrow 1$ and fixing $2$, with $t^2 = \mathrm{id}$). Let $A_3 = \{\mathrm{id}, c, c^2\}$ be the even permutations and $S_3 \setminus A_3 = \{t, ct, c^2 t\}$ the odd permutations; the parity map $\mathrm{sgn} : S_3 \to \mathbb{Z}/2\mathbb{Z}$ is a homomorphism with kernel $A_3$.

Given any binary sequence $\alpha : \mathbb{N} \to \{0, 1\}$, define $\rho_\alpha$ on signed letters by
$$\rho_\alpha(+(1)) := c, \qquad \rho_\alpha(+(k+2)) := \begin{cases} t & \text{if } \alpha(k) = 1, \\ \mathrm{id} & \text{if } \alpha(k) = 0 \end{cases} \quad (k \in \mathbb{N}),$$
and $\rho_\alpha(-\ell) := \rho_\alpha(+\ell)^{-1}$. Extend $\rho_\alpha$ to all finite lists of nonzero integers by $\rho_\alpha(\ell_1, \dots, \ell_r) := \rho_\alpha(\ell_1) \cdots \rho_\alpha(\ell_r)$ (empty product $= \mathrm{id}$).

**Lemma 1 (Homomorphism).** *For every $\alpha \in 2^{\mathbb{N}}$, $\rho_\alpha : F_\omega \to S_3$ is a group homomorphism.*

*Proof.* By induction on the steps of stack-based reduction, canceling an adjacent pair $(\ell, -\ell)$ multiplies by $\rho_\alpha(\ell)\rho_\alpha(-\ell) = \rho_\alpha(\ell)\rho_\alpha(\ell)^{-1} = \mathrm{id}$, leaving the product in $S_3$ unchanged. Hence $\rho_\alpha(\mathrm{red}(u)) = \rho_\alpha(u)$ for every raw word $u$, and therefore
$$\rho_\alpha(u \cdot v) = \rho_\alpha(\mathrm{red}(uv)) = \rho_\alpha(uv) = \rho_\alpha(u)\rho_\alpha(v).$$
Moreover $\rho_\alpha(e) = \mathrm{id}$ and $\rho_\alpha(u^{-1}) = \rho_\alpha(u)^{-1}$. $\square$

Now define $f_\alpha : F_\omega \to \{0, 1, 2\} \subseteq \mathbb{R} \subseteq \mathbb{C}$ by
$$f_\alpha(w) := \rho_\alpha(w)^{-1}(2).$$
Because $0 \le f_\alpha(w) \le 2$ for all $w \in F_\omega$, $f_\alpha$ is bounded and normable with $\|f_\alpha\|_\infty = 2$ (attained at $w = e$, since $f_\alpha(e) = \mathrm{id}(2) = 2$). Because $F_\omega$ is discrete (and $\{e\}$ is an open neighborhood of the identity), $f_\alpha$ is continuous, uniformly continuous for $d$, and left- and right-uniformly continuous for the group uniformities. Hence $f_\alpha \in C_b(F_\omega, \mathbb{F})$ for both $\mathbb{F} = \mathbb{R}$ and $\mathbb{F} = \mathbb{C}$.

Fix the three group elements
$$a_0 := x_0^2 = (1, 1), \qquad a_1 := x_0 = (1), \qquad a_2 := e = ().$$
Direct computation gives:
$$\rho_\alpha(a_0)^{-1}(2) = (c^2)^{-1}(2) = c(2) = 0, \qquad \rho_\alpha(a_1)^{-1}(2) = c^{-1}(2) = c^2(2) = 1, \qquad \rho_\alpha(a_2)^{-1}(2) = \mathrm{id}(2) = 2,$$
i.e., $\rho_\alpha(a_j)^{-1}(2) = j$ for every $j \in \{0, 1, 2\}$ and every $\alpha \in 2^{\mathbb{N}}$.

---

## 4. Main Theorem

**Theorem 1.** *Let $G = F_\omega$ and $\{f_\alpha\}_{\alpha \in 2^{\mathbb{N}}} \subseteq C_b(F_\omega, \mathbb{F})$ ($\mathbb{F} \in \{\mathbb{R}, \mathbb{C}\}$) be defined as above. Then:*

1. *(Uniform left almost periodicity)* For every $\alpha \in 2^{\mathbb{N}}$, $f_\alpha$ is **left almost periodic** on $F_\omega$ (in fact, the fixed 3-element set $\{T_{a_0} f_\alpha, T_{a_1} f_\alpha, T_{a_2} f_\alpha\} \subseteq S_{f_\alpha}$ covers $S_{f_\alpha}$ with zero error for every $\varepsilon > 0$).
2. *(Exact equivalence with `LPO`)* The following are constructively equivalent:
   - (i) `LPO`;
   - (ii) for every $\alpha \in 2^{\mathbb{N}}$, $f_\alpha$ is **right almost periodic** on $F_\omega$;
   - (iii) for every $\alpha \in 2^{\mathbb{N}}$, the pseudometric space $(F_\omega, d_{f_\alpha})$ is totally bounded, where $d_{f_\alpha}(u, v) := \sup_{g \in S_{f_\alpha}} |g(u) - g(v)|$.

*Proof.*

**(1) Left almost periodicity.** Let $\alpha \in 2^{\mathbb{N}}$, $\varepsilon > 0$, and $s \in F_\omega$. Set $j := \rho_\alpha(s)^{-1}(2) \in \{0, 1, 2\}$. For every $w \in F_\omega$, using Lemma 1,
$$(T_s f_\alpha)(w) = f_\alpha(s \cdot w) = (\rho_\alpha(s)\rho_\alpha(w))^{-1}(2) = \rho_\alpha(w)^{-1}\bigl(\rho_\alpha(s)^{-1}(2)\bigr) = \rho_\alpha(w)^{-1}(j) = \rho_\alpha(w)^{-1}\bigl(\rho_\alpha(a_j)^{-1}(2)\bigr) = (T_{a_j} f_\alpha)(w).$$
Hence $\|T_s f_\alpha - T_{a_j} f_\alpha\|_w = 0 < \varepsilon$ for all $w \in F_\omega$. Since $T_{a_0} f_\alpha, T_{a_1} f_\alpha, T_{a_2} f_\alpha \in S_{f_\alpha}$, the set $S_{f_\alpha}$ is totally bounded in $C_b(F_\omega, \mathbb{F})$.

*(Additional properties:)* Define the set of left $\varepsilon$-almost periods $P^L_\varepsilon := \{p \in F_\omega : \forall w \in F_\omega,\; |(T_p f_\alpha)(w) - f_\alpha(w)| < \varepsilon\}$. For every $s \in F_\omega$, letting $r := \rho_\alpha(s)(2) \in \{0, 1, 2\}$ and setting $b_0 := x_0$, $b_1 := x_0^2$, $b_2 := e$ (so $\rho_\alpha(b_r)(2) = r$), the element $p := b_r^{-1} \cdot s$ satisfies $\rho_\alpha(p)(2) = 2$, hence $\rho_\alpha(p)^{-1}(2) = 2$ and $T_p f_\alpha = f_\alpha$; thus $p \in P^L_\varepsilon$ and $f_\alpha$ is also left Bohr-almost-periodic with $F_\omega = b_0 P^L_\varepsilon \cup b_1 P^L_\varepsilon \cup b_2 P^L_\varepsilon$ for every $\varepsilon > 0$. Moreover, evaluating $(T_{a_0} f_\alpha, T_{a_1} f_\alpha, T_{a_2} f_\alpha)$ on $(a_0, a_1, a_2)$ gives the matrix $\bigl(\begin{smallmatrix} 1 & 2 & 0 \\ 2 & 0 & 1 \\ 0 & 1 & 2 \end{smallmatrix}\bigr)$ of determinant $-9 \neq 0$, so $\mathrm{span}(S_{f_\alpha})$ is 3-dimensional (i.e., $f_\alpha$ is also left almost invariant).

**(2) (ii) $\implies$ (i).** Fix any $\alpha : \mathbb{N} \to \{0, 1\}$ and assume $S^{f_\alpha}$ is totally bounded in $C_b(F_\omega, \mathbb{F})$. Instantiate total boundedness with $\varepsilon = 1$: there exists a finitely enumerable list $T^{u_1} f_\alpha, \dots, T^{u_m} f_\alpha \in S^{f_\alpha}$ (with concrete words $u_1, \dots, u_m \in F_\omega$) such that for every $s \in F_\omega$, there exists $i \in \{1, \dots, m\}$ with
$$\bigl|(T^s f_\alpha)(w) - (T^{u_i} f_\alpha)(w)\bigr| < 1 \qquad \forall w \in F_\omega.$$
*(Note: $m \ge 1$ by taking $s = e \in F_\omega$.)* Because $f_\alpha$ takes values in $\{0, 1, 2\}$, two values satisfy $|y - z| < 1$ if and only if $y = z$ (if $y \neq z$ in $\{0, 1, 2\}$, then $|y - z| \ge 1$, contradicting $< 1$). Thus for every $s \in F_\omega$, there exists $i \in \{1, \dots, m\}$ with $(T^s f_\alpha)(w) = (T^{u_i} f_\alpha)(w)$ for all $w \in F_\omega$.

Now compute the finite natural number
$$K := \max\bigl(\{0\} \cup \{k + 1 : \pm(k+2) \text{ occurs as a letter in } u_i \text{ for some } 1 \le i \le m\}\bigr).$$
Since $K \in \mathbb{N}$ is finite and $\alpha(k) \in \{0, 1\}$ is decidable for each $k$, we decide constructively whether $\exists k < K,\, \alpha(k) = 1$ or $\forall k < K,\, \alpha(k) = 0$:

- **Case 1 ($\exists k < K,\, \alpha(k) = 1$):** Then $\exists k \in \mathbb{N},\, \alpha(k) = 1$ holds immediately.
- **Case 2 ($\forall k < K,\, \alpha(k) = 0$):** Every letter occurring in any $u_i$ is either $\pm 1$ (mapped by $\rho_\alpha$ to $c^{\pm 1} \in A_3$) or $\pm(k+2)$ with $k < K$, for which $\alpha(k) = 0$ (mapped by $\rho_\alpha$ to $\mathrm{id} \in A_3$). Since $A_3$ is a subgroup of $S_3$, we have $\rho_\alpha(u_i) \in A_3$ and hence $\rho_\alpha(u_i)^{-1} \in A_3$ for every $i \in \{1, \dots, m\}$.

  We prove $\forall k \in \mathbb{N},\, \alpha(k) = 0$. Fix an arbitrary $k \in \mathbb{N}$; since $\alpha(k) \in \{0, 1\}$, suppose for contradiction that $\alpha(k) = 1$. Consider $s := x_{k+1} = (k+2) \in F_\omega$, so $\rho_\alpha(s) = t$ and $\rho_\alpha(s)^{-1} = t \in S_3 \setminus A_3$. By the covering property, there exists $i \in \{1, \dots, m\}$ such that $(T^s f_\alpha)(w) = (T^{u_i} f_\alpha)(w)$ for all $w \in F_\omega$. For each $j \in \{0, 1, 2\}$, setting $w := a_j$ and using $\rho_\alpha(a_j)^{-1}(2) = j$ yields
  $$t(j) = \rho_\alpha(s)^{-1}\bigl(\rho_\alpha(a_j)^{-1}(2)\bigr) = (T^s f_\alpha)(a_j) = (T^{u_i} f_\alpha)(a_j) = \rho_\alpha(u_i)^{-1}\bigl(\rho_\alpha(a_j)^{-1}(2)\bigr) = \rho_\alpha(u_i)^{-1}(j).$$
  Thus $t = \rho_\alpha(u_i)^{-1}$ as permutations of $\{0, 1, 2\}$. This is impossible because $t \in S_3 \setminus A_3$ is odd whereas $\rho_\alpha(u_i)^{-1} \in A_3$ is even. Therefore $\alpha(k) \neq 1$, so $\alpha(k) = 0$. Since $k$ was arbitrary, $\forall k \in \mathbb{N},\, \alpha(k) = 0$.

In both cases $(\exists k,\, \alpha(k) = 1) \lor (\forall k,\, \alpha(k) = 0)$ holds. As $\alpha$ was arbitrary, `LPO` follows.

**(2) (i) $\implies$ (ii).** Assume `LPO`, and let $\alpha \in 2^{\mathbb{N}}$ and $\varepsilon > 0$.
- If $\forall k \in \mathbb{N},\, \alpha(k) = 0$, then $\rho_\alpha(s) \in A_3 = \{\rho_\alpha(a_0), \rho_\alpha(a_1), \rho_\alpha(a_2)\}$ for every $s \in F_\omega$. Hence $(T^s f_\alpha)(w) = \rho_\alpha(s)^{-1}(\rho_\alpha(w)^{-1}(2)) = (T^{a_j} f_\alpha)(w)$ for the matching $j$, so $\{T^{a_0} f_\alpha, T^{a_1} f_\alpha, T^{a_2} f_\alpha\} \subseteq S^{f_\alpha}$ covers $S^{f_\alpha}$ with error $0 < \varepsilon$.
- If $\exists k_0 \in \mathbb{N},\, \alpha(k_0) = 1$, pick such a $k_0$ (existential elimination into the proposition that $S^{f_\alpha}$ has a finite $\varepsilon$-net; no choice is needed). Then $\rho_\alpha(x_{k_0+1}) = t$, so the 6 elements $R := \{e, x_0, x_0^2, x_{k_0+1}, x_0 x_{k_0+1}, x_0^2 x_{k_0+1}\} \subseteq F_\omega$ map bijectively onto $S_3$ under $\rho_\alpha$. For any $s \in F_\omega$, choosing the unique $u \in R$ with $\rho_\alpha(u) = \rho_\alpha(s)$ gives $T^s f_\alpha = T^u f_\alpha$ pointwise (error $0 < \varepsilon$). Hence $\{T^u f_\alpha : u \in R\} \subseteq S^{f_\alpha}$ covers $S^{f_\alpha}$.

**(2) (ii) $\iff$ (iii).** For every $u, v \in F_\omega$, since $S_{f_\alpha} = \{T_{a_0} f_\alpha, T_{a_1} f_\alpha, T_{a_2} f_\alpha\}$ by (1),
$$d_{f_\alpha}(u, v) = \sup_{g \in S_{f_\alpha}} |g(u) - g(v)| = \max_{j \in \{0, 1, 2\}} |f_\alpha(a_j \cdot u) - f_\alpha(a_j \cdot v)| = \max_{j \in \{0, 1, 2\}} |\rho_\alpha(u)^{-1}(j) - \rho_\alpha(v)^{-1}(j)| = \|T^u f_\alpha - T^v f_\alpha\|_\infty.$$
(The last equality holds because for any $w \in F_\omega$, $\rho_\alpha(w)^{-1}(2) \in \{0, 1, 2\}$, and every $j \in \{0, 1, 2\}$ is attained by $w = a_j$.) Thus $u \mapsto T^u f_\alpha$ is a constructive **isometry** from $(F_\omega, d_{f_\alpha})$ onto $(S^{f_\alpha}, \|\cdot\|_\infty)$, and since $T^u f_\alpha$ takes values in $\{0, 1, 2\}$ with the supremum attained on $\{a_0, a_1, a_2\}$, total boundedness of $S^{f_\alpha}$ in the quasi-norm $\{\|\cdot\|_w : w \in F_\omega\}$ is equivalent to total boundedness of $S^{f_\alpha}$ in $\|\cdot\|_\infty$ (given any $\varepsilon > 0$, passing to $\varepsilon' := \min(\varepsilon, 1)$ reduces both conditions to exact equality on $\{a_0, a_1, a_2\}$; conversely, a $0$-error net covers for every $\varepsilon > 0$ in both topologies). Hence (ii) $\iff$ (iii). $\square$

---

## 5. Subgroup Corollary & Relation to Loomis's Lemma 41B

**Corollary 2 (Decidable subgroups of $S_3$).** *If one prefers groups of bounded cardinality (at most $6$) rather than $F_\omega$, restrict to sequences $\alpha : \mathbb{N} \to \{0, 1\}$ with at most one $1$ (to which general `LPO` reduces via $\tilde\alpha(n) := \beta(n)\prod_{j<n}(1-\beta(j))$), and define the decidable subset $G_\alpha := \{0, 1, 2\} \cup \{3k + 3 + r : k \in \mathbb{N},\, r \in \{0, 1, 2\},\, \alpha(k) = 1\} \subseteq \mathbb{N}$ with injective homomorphism $\pi : G_\alpha \to S_3$ sending $0, 1, 2 \mapsto \mathrm{id}, c, c^2$ and $3k+3+r \mapsto c^r t$. Then $G_\alpha$ is a discrete, countable, complete, Bishop-locally-compact metric group (with $d(u,v) = |u-v|$ and Haar counting measure), $f_\alpha(u) := \pi(u)^{-1}(2)$ is left almost periodic with net $\{T_2 f_\alpha, T_1 f_\alpha, T_0 f_\alpha\}$, and right almost periodicity of $f_\alpha$ for all such $\alpha$ implies `LPO`.*

*(Proof sketch: Since $\alpha$ has at most one $1$, $\pi$ is injective; products landing in $S_3 \setminus A_3$ have at least one factor $\ge 3$ supplying the unique witness $k$; left translates match $\{T_2 f_\alpha, T_1 f_\alpha, T_0 f_\alpha\}$ identically; and any $\varepsilon=1$ right net $\{T^{u_1} f_\alpha, \dots, T^{u_m} f_\alpha\}$ decides $\exists k,\, \alpha(k)=1$ by testing whether any $u_i \ge 3$.)*

**Remark (Exact match to Spitters's Lemma 41B obstruction).** For each $\alpha \in 2^{\mathbb{N}}$, the 6 functions $h_\sigma(w) := \sigma(\rho_\alpha(w)^{-1}(2))$ ($\sigma \in S_3$) all belong to $C_b(F_\omega, \mathbb{F})$ and cover $S^{f_\alpha}$ with error $0$ in the *ambient* space $C_b(F_\omega, \mathbb{F})$. The obstruction to constructively proving total boundedness of $S^{f_\alpha}$ is precisely deciding which of the 3 odd permutations $\sigma \in S_3 \setminus A_3$ actually arise as $\rho_\alpha(b)^{-1}$ for some $b \in F_\omega$ — literally the obstruction from Loomis's Lemma 41B that Spitters identified on p. 7 (isolating which maps $j : \underline{3} \to \underline{3}$ correspond to some $b \in G$ to form a finitely enumerable subset of $S^f$).

---

## 6. Scope Boundaries

1. **Ambient precompactness vs. Bishop total boundedness:** Our theorem refutes total boundedness of $S^f$ as defined in Spitters (2005, §3 p. 4), where the $\varepsilon$-net must lie inside $S^f$ (and equivalently refutes total boundedness of $(G, d_f)$, which Spitters invokes on p. 6 to form the Bohr compactification $G_f$). It does **not** decide the weaker variant that allows an $\varepsilon$-net consisting of arbitrary functions in $C_b(G)$ not required to belong to $S^f$.
2. **Group class:** Theorem 1 uses the single fixed non-amenable discrete group $F_\omega$ (and Corollary 2 uses decidable subgroups of $S_3$ varying with $\alpha$). Note that on *abelian* groups ($T_s = T^s$) and on *compact* groups (uniform continuity transfers total boundedness of $G$ to both $S_f$ and $S^f$), left almost periodicity implies right almost periodicity constructively. Whether the implication holds constructively for every *fixed* non-compact amenable or virtually abelian or connected Lie group is not settled by Theorem 1.
3. **Constructive status:** Theorem 1 shows that `BISH` does not prove `LAP ⇒ RAP` (since `LPO` is unprovable in `BISH`), and that `INT` and `RUSS` (as well as any realizability model validating `¬LPO`) outright *refute* `∀α ∈ 2^N, RAP(f_α)` (hence refute `LAP ⇒ RAP` on $F_\omega$).

---

## 7. Verification

The script [verify.py](verify.py) (exact integer/tuple arithmetic; zero floats, zero divisions; AST-audited `{'floats': [], 'divs': [], 'float_calls': []}`) was run via:

```sh
.venv/bin/python -B -W error -u targets/spitters-lmcs2005-left-not-right-ap/verify.py
```

and exited `0` (`2026-12-24T10:52:59Z`) with:

```text
S3_OK order=6 assoc_triples=216 even_odd_min_sep=1
FREE_GROUP_OK universe=471 ball_256=16 enc_e=1 enc_x0=6 enc_x0sq=26
ALPHA_FAMILY_OK cases=9 hom_pairs=129600 left_pairs=508680 iso_pairs=14400 det3_span=-9
ADVERSARY_AND_SUBGROUP_OK nets=6 subgroup_cases=3
ALL_OK
```

It exhaustively verifies all $6^3 = 216$ associativity triples and parity/separation properties of $S_3$, the free-group encoding/decoding and compact ball $K_{256}$ on $F_\omega$, the homomorphism / left-AP / left-Bohr / isometry / ambient-cover / converse-right-net / LPO-extraction properties across 9 sequences $\alpha$ ($129{,}600$ homomorphism pairs, $508{,}680$ left-translation equalities, $14{,}400$ isometry pairs, and $\det = -9$), 6 adversarial finite-prefix nets, and 3 cases of the subgroup corollary $G_\alpha \le S_3$.
