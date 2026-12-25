# Proof: A Countable Subset of $\mathbb{R}$ That Is BSS-Incomparable with $\mathbf{H}$

## Target Conjecture

In Wesley Calvert, Ken Kramer, and Russell Miller, *Noncomputable functions in the Blum-Shub-Smale model*, *LMCS* **7**(2:15)2011, pp. 1–20 (`doi:10.2168/LMCS-7(2:15)2011`, `lmcs:1226`, `arXiv:1105.1380v2`), Section 6 ("Countable Oracle Sets", VoR p. 14, immediately before Theorem 6.1, `1105.1380v1.tex:1458–1461`):

> *"We conjecture that $\mathbf{H}$ is not an upper bound on the degree of a countable set, i.e. that such a set can still be BSS-incomparable with $\mathbf{H}$, but it certainly constitutes progress just to know that the upper cone of sets above $\mathbf{H}$ contains no countable sets."*

**Answer: YES.** We prove in ZFC that there exists a countable subset $C \subseteq \mathbb{R}$ such that $C \not\le_{\mathrm{BSS}} \mathbf{H}$ and $\mathbf{H} \not\le_{\mathrm{BSS}} C$ (in fact, even $\mathbb{R} \setminus C$ is not BSS-semidecidable relative to $\mathbf{H}$).

---

## Definitions

We follow Calvert–Kramer–Miller (2011) and Meer–Ziegler (2008) for BSS computation over $\mathbb{R}$:
- A BSS machine $M$ over $\mathbb{R}$ operates on $\mathbb{R}^\infty$ with finitely many real parameters $\vec{z} = (z_1, \dots, z_k) \in \mathbb{R}^k$, using the four field operations $(+, -, \times, \div)$, copy/shift (indirect addressing by nonnegative integer index values stored in registers), and branch tests ($= 0$, $> 0$, or $\ge 0$).
- Let $U$ be the universal (non-oracle) BSS machine defining the halting problem $\mathbf{H} \subseteq \mathbb{R}^\infty$:
  $$\mathbf{H} = \{ (p, \vec{y}) \in \mathbb{R}^\infty : U(p, \vec{y}) \text{ halts} \},$$
  where $p$ codes a BSS program (possibly including real parameters, which appear as coordinates of the finite tuple $(p, \vec{y})$) and $U$ itself has finitely many fixed real parameters $\vec{u} = (u_1, \dots, u_s) \in \mathbb{R}^s$ (typically $s = 0$, i.e. only rational constants).
- An oracle BSS machine $M^{\mathbf{H}}$ augments a BSS machine with oracle nodes that test whether a previously assembled finite tuple of register contents belongs to $\mathbf{H}$. (We write $C \le_{\mathrm{BSS}} \mathbf{H}$ if some $M^{\mathbf{H}}$ computes $\chi_C : \mathbb{R}^\infty \to \{0, 1\}$, or $\chi_C : \mathbb{R} \to \{0, 1\}$ for $C \subseteq \mathbb{R}$; restricting an $\mathbb{R}^\infty$-machine to 1-tuples covers both conventions simultaneously.)
- For any subfield $K \subseteq \mathbb{R}$, let $\overline{K} = \{ r \in \mathbb{R} : r \text{ is algebraic over } K \}$ denote its real algebraic closure in $\mathbb{R}$. If $K$ is countable, then $K[X]$ is countable and each nonzero polynomial has finitely many roots, so $\overline{K}$ is countable.

---

## Construction of $C$

Fix an enumeration $(I_n)_{n = 0}^\infty$ of all non-empty open intervals $(a, b) \subseteq \mathbb{R}$ with rational endpoints $a < b$. We inductively choose a sequence $(c_n)_{n = 0}^\infty$ of real numbers as follows:
- Given $c_0, \dots, c_{n-1}$, the field $K_n = \mathbb{Q}(c_0, \dots, c_{n-1})$ is countable, so $\overline{K_n}$ is countable.
- Since $I_n$ is uncountable, $I_n \setminus \overline{K_n} \neq \emptyset$; choose $c_n \in I_n \setminus \overline{K_n}$.

Let $C = \{ c_n : n \in \mathbb{N} \} \subseteq \mathbb{R}$. Then:
1. **$C$ is countably infinite** (all $c_n$ are distinct since $c_n \notin K_n \ni c_0, \dots, c_{n-1}$).
2. **$C$ is dense in $\mathbb{R}$** (every non-empty open interval $J \subseteq \mathbb{R}$ contains infinitely many distinct rational open intervals $I_n$, hence $C \cap J$ is infinite).
3. **$C$ is algebraically independent over $\mathbb{Q}$:** Suppose for contradiction that some nonzero polynomial $P \in \mathbb{Q}[X_0, \dots, X_m]$ satisfies $P(c_0, \dots, c_m) = 0$; choose $m$ minimal. Then $P$ has positive degree in $X_m$ (else $m$ is not minimal), and writing $P = \sum_{d=0}^D P_d(X_0, \dots, X_{m-1}) X_m^d$ with $P_D \not\equiv 0$, minimality of $m$ implies $P_D(c_0, \dots, c_{m-1}) \neq 0$. Thus $X_m \mapsto \sum_{d=0}^D P_d(c_0, \dots, c_{m-1}) X_m^d$ is a nonzero polynomial in $K_m[X_m]$ having $c_m$ as a root, contradicting $c_m \notin \overline{K_m}$.

---

## Proof That $C$ Is BSS-Incomparable with $\mathbf{H}$

### Part 1: $\mathbf{H} \not\le_{\mathrm{BSS}} C$
Since $C \subseteq \mathbb{R} \subseteq \mathbb{R}^\infty$ has cardinality $|C| = \aleph_0 < 2^\omega$, Theorem 6.1 of Calvert–Kramer–Miller (2011) directly yields $\mathbf{H} \not\le_{\mathrm{BSS}} C$.

### Part 2: $C \not\le_{\mathrm{BSS}} \mathbf{H}$

Suppose for contradiction that some oracle BSS machine $M^{\mathbf{H}}$ with real parameters $\vec{z} = (z_1, \dots, z_k) \in \mathbb{R}^k$ computes $\chi_C$ on $\mathbb{R}$ (if $M^{\mathbf{H}}$ takes inputs in $\mathbb{R}^\infty$, restrict it to $\mathbb{R}^1$). Let
$$K = \mathbb{Q}(\vec{z}, \vec{u}) \subseteq \mathbb{R},$$
where $\vec{u} = (u_1, \dots, u_s) \in \mathbb{R}^s$ are the fixed real parameters of the universal machine $U$ defining $\mathbf{H}$. Then $K$ is countable and has transcendence degree
$$\mathrm{tr.deg}_{\mathbb{Q}}(\overline{K}) = \mathrm{tr.deg}_{\mathbb{Q}}(K) \le k + s.$$

#### Lemma (Structure of Single-Variable Slices of $\mathbf{H}$)
Let $m \ge 1$ and let $f = (f_1, \dots, f_m) \in K(X)^m$ be any finite tuple of univariate rational functions over $K$. Let $D_f \subseteq \mathbb{R}$ be the open (cofinite) set of all $x \in \mathbb{R}$ at which none of the denominators of $f_1, \dots, f_m$ vanishes. Then the set
$$S_f = \{ x \in D_f : f(x) \in \mathbf{H} \}$$
can be written as $S_f = V_f \cup E_f$, where $V_f \subseteq \mathbb{R}$ is **open** and $E_f \subseteq \overline{K}$.

*Proof.* Define a **syntactic halting path** $\delta$ of $U$ on arity $m$ to be a finite sequence specifying: (i) the control-flow instruction sequence ending at a halting state (including which branch is taken at every equality/order test, splitting $\ge 0$ into $> 0$ and $= 0$), and (ii) the specific nonnegative integer index value $n \in \mathbb{N}$ read whenever an indirect-addressing/shift instruction executes. Because $U$ has finitely many instructions, there are only **countably many** syntactic halting paths $\delta$ on arity $m$.

Along a fixed syntactic halting path $\delta$, by induction on the step count (using only $+, -, \times, \div$ and constants in $\mathbb{Q}(\vec{u}) \subseteq K$, starting from input coordinates $f_1(X), \dots, f_m(X) \in K(X)$), every register content is a fixed rational function $R_t(X) = P_t(X) / Q_t(X) \in K(X)$ (with $P_t, Q_t \in K[X]$, $Q_t \not\equiv 0$). An input $x \in D_f$ follows path $\delta$ (and avoids division by zero) if and only if it satisfies a finite conjunction of conditions of the three forms:
1. **Non-vanishing** (from denominators evaluated along $\delta$, or the $\neq 0$ branch of a test): $Q(x) \neq 0$, with $Q \in K[X] \setminus \{0\}$.
2. **Strict positivity** (from $> 0$ branches, rewriting $P(x)/Q(x) > 0$ as $P(x) Q(x) > 0$): $R(x) > 0$, with $R \in K[X]$. (If $R \equiv 0$, the path is empty.)
3. **Equality** (from $= 0$ branches, rewriting $P(x)/Q(x) = 0$ as $P(x) = 0$; and from indirect-addressing index assertions $P(x)/Q(x) = n$, rewriting as $P(x) - n Q(x) = 0$ with $n \in \mathbb{N} \subseteq K$): $A(x) = 0$, with $A \in K[X]$.

Let $T_\delta \subseteq D_f$ be the set of $x \in D_f$ satisfying all conditions of $\delta$.
- If **any** equality condition has $A \not\equiv 0$, then $T_\delta$ is finite and every $x \in T_\delta$ is a root of $A \in K[X] \setminus \{0\}$, so $T_\delta \subseteq \overline{K}$.
- If **every** equality condition has $A \equiv 0$ (and no non-vanishing condition has $Q \equiv 0$ and no strict positivity condition has $R \equiv 0$; otherwise $T_\delta = \emptyset$, which is trivially open), then $T_\delta$ is the intersection of the open set $D_f$ with finitely many sets $\{x \in \mathbb{R} : Q(x) \neq 0\}$ and $\{x \in \mathbb{R} : R(x) > 0\}$, each of which is open by continuity of real polynomials. Hence $T_\delta$ is **open** in $\mathbb{R}$.

Since $S_f = \bigcup_\delta T_\delta$, let $V_f$ be the union of all open $T_\delta$ and $E_f$ be the union of all finite $T_\delta$. Then $V_f$ is open, $E_f \subseteq \overline{K}$, and $S_f = V_f \cup E_f$. $\square$

*(Remark: The exact same argument applies to the branch tests and indirect-addressing index assertions along any fixed execution path of $M^{\mathbf{H}}$ itself, with coefficients in $\mathbb{Q}(\vec{z}) \subseteq K$.)*

#### Decomposition of Rejecting Paths of $M^{\mathbf{H}}$
Define a **syntactic rejecting path** $\gamma$ of $M^{\mathbf{H}}$ on $\mathbb{R}^1$ to be a finite sequence of instructions of $M$ ending with output $0$, specifying the outcome of every equality/order test, the yes/no answer of every oracle query, and the nonnegative integer index value read at every indirect-addressing/shift instruction. Again, there are only **countably many** syntactic rejecting paths $\gamma$.

Let $R_\gamma \subseteq \mathbb{R}$ be the set of inputs $x \in \mathbb{R}$ that follow $\gamma$. Since $M^{\mathbf{H}}$ computes $\chi_C$, we have $R_\gamma \subseteq \mathbb{R} \setminus C$ for every $\gamma$, and $\mathbb{R} \setminus C = \bigcup_\gamma R_\gamma$.

Along a fixed $\gamma$:
- By the remark after the Lemma (using only $+, -, \times, \div$, parameters $\vec{z}$, and input $x$), the non-oracle branch tests, non-zero denominator constraints, and index assertions cut out a set $T_\gamma$ which is either **open** (set $U_\gamma = T_\gamma$, $B_\gamma = \emptyset$) or **finite and contained in $\overline{K}$** (set $U_\gamma = \emptyset$, $B_\gamma = T_\gamma$).
- Every register content at every step along $\gamma$ is a fixed rational function in $K(X)$ (with domain contained in the non-zero denominator set already included in $T_\gamma$). Thus the finitely many oracle queries answered **yes** are tuples $g_1(X), \dots, g_a(X)$ over $K(X)$ (with $T_\gamma \subseteq D_{g_i}$), and the finitely many oracle queries answered **no** are tuples $h_1(X), \dots, h_b(X)$ over $K(X)$ (with $T_\gamma \subseteq D_{h_j}$). (Here $a \ge 0$, $b \ge 0$.)

Applying the Lemma to each $g_i$ and $h_j$ yields open sets $V_{g_i}, V_{h_j} \subseteq \mathbb{R}$ and subsets $E_{g_i}, E_{h_j} \subseteq \overline{K}$ such that
$$R_\gamma = (U_\gamma \cup B_\gamma) \cap \bigcap_{i=1}^a (V_{g_i} \cup E_{g_i}) \cap \bigcap_{j=1}^b \bigl(D_{h_j} \setminus (V_{h_j} \cup E_{h_j})\bigr).$$
(Empty intersections denote $\mathbb{R}$; empty unions denote $\emptyset$.) Define
$$W_\gamma = U_\gamma \cap \bigcap_{i=1}^a V_{g_i} \cap \bigcap_{j=1}^b D_{h_j} \quad\text{(open in $\mathbb{R}$)}, \qquad F_\gamma = W_\gamma \setminus \bigcup_{j=1}^b V_{h_j}.$$
We verify both inclusions:
1. **$R_\gamma \subseteq F_\gamma \cup \overline{K}$:** If $x \in R_\gamma \setminus \overline{K}$, then $x \notin B_\gamma$ and $x \notin E_{g_i}$, so $x \in U_\gamma$, $x \in V_{g_i}$ for all $i$, $x \in D_{h_j}$ for all $j$, and $x \notin V_{h_j}$ for all $j$; thus $x \in F_\gamma$.
2. **$F_\gamma \setminus \overline{K} \subseteq R_\gamma$:** If $x \in F_\gamma \setminus \overline{K}$, then $x \in W_\gamma$ gives $x \in U_\gamma \subseteq U_\gamma \cup B_\gamma$, $x \in V_{g_i} \subseteq V_{g_i} \cup E_{g_i}$ for all $i$, and $x \in D_{h_j}$ for all $j$; moreover $x \notin V_{h_j}$ and $x \notin \overline{K} \supseteq E_{h_j}$ give $x \notin V_{h_j} \cup E_{h_j}$ for all $j$; thus $x \in R_\gamma$.

#### Baire Category and Transcendence-Degree Contradiction
Since every open set $W_\gamma \subseteq \mathbb{R}$ is a countable union of closed intervals with rational endpoints,
$$W_\gamma = \bigcup_{\substack{p, q \in \mathbb{Q},\ p < q \\ [p, q] \subseteq W_\gamma}} [p, q],$$
each $F_\gamma$ is a countable union of **closed** sets:
$$F_\gamma = \bigcup_{\substack{p, q \in \mathbb{Q},\ p < q \\ [p, q] \subseteq W_\gamma}} \Bigl([p, q] \setminus \bigcup_{j=1}^b V_{h_j}\Bigr),$$
since $\mathbb{R} \setminus \bigcup_{j=1}^b V_{h_j}$ is closed. Combining $\mathbb{R} = C \cup \bigcup_\gamma R_\gamma$ with $R_\gamma \subseteq F_\gamma \cup \overline{K}$ yields a countable cover of $\mathbb{R}$ by closed sets:
$$\mathbb{R} = \bigcup_{c \in C} \{c\} \;\cup\; \bigcup_{r \in \overline{K}} \{r\} \;\cup\; \bigcup_{\gamma \text{ rej}} \bigcup_{\substack{p, q \in \mathbb{Q},\ p < q \\ [p, q] \subseteq W_\gamma}} \Bigl([p, q] \setminus \bigcup_{j=1}^b V_{h_j}\Bigr).$$
(Note $C$ and $\overline{K}$ are both countable, and singletons are closed.)

By the **Baire Category Theorem** applied to the complete metric space $\mathbb{R}$, at least one closed set in this countable union has **non-empty interior**. Singletons have empty interior, so there exist a syntactic rejecting path $\gamma$ and a rational closed interval $[p, q] \subseteq W_\gamma$ such that $[p, q] \setminus \bigcup_{j=1}^b V_{h_j}$ contains a non-empty open interval $J \subseteq F_\gamma$.

By inclusion (2) above,
$$J \setminus \overline{K} \subseteq F_\gamma \setminus \overline{K} \subseteq R_\gamma \subseteq \mathbb{R} \setminus C,$$
and therefore
$$C \cap J \subseteq \overline{K}.$$
Because $C$ is dense in $\mathbb{R}$ and $J$ is a non-empty open interval, $C \cap J$ is infinite. Pick $k + s + 1$ distinct elements $c_{i_1}, \dots, c_{i_{k+s+1}} \in C \cap J$. Since $C$ is algebraically independent over $\mathbb{Q}$, these elements satisfy
$$k + s + 1 = \mathrm{tr.deg}_{\mathbb{Q}}(\mathbb{Q}(c_{i_1}, \dots, c_{i_{k+s+1}})) \le \mathrm{tr.deg}_{\mathbb{Q}}(\overline{K}) = \mathrm{tr.deg}_{\mathbb{Q}}(K) \le k + s,$$
a contradiction.

Thus $C \not\le_{\mathrm{BSS}} \mathbf{H}$ and $\mathbf{H} \not\le_{\mathrm{BSS}} C$, proving that $C$ is countable and BSS-incomparable with $\mathbf{H}$. $\square$

---

## Remark (Sharpness)
The exact same proof shows that $\mathbb{R} \setminus C$ is not even BSS-semidecidable relative to $\mathbf{H}$ (we only used the rejecting paths). By contrast, $C$ itself *is* BSS-semidecidable relative to $\mathbf{H}$: a single real parameter $w \in \mathbb{R}$ can encode the integer parts and binary expansions of all $c_n$ (each $c_n$ is non-dyadic, hence has a unique binary expansion); on input $x$, an $\mathbf{H}$-oracle machine iterates $n = 0, 1, 2, \dots$ and queries whether the program $Q(x, w, n)$ — which checks $m = 1, 2, \dots$ and halts iff $x$ lies outside the unique open dyadic interval $(k_{n,m} 2^{-m}, (k_{n,m}+1)2^{-m})$ containing $c_n$ — fails to halt, accepting as soon as it finds such an $n$. Thus $C$ separates $\Sigma_1^{\mathbf{H}}$ from $\Delta_1^{\mathbf{H}}$ in the real BSS model.
