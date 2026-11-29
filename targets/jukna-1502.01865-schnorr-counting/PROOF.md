# Proof: Settling Jukna's Problem 3 on Extending Schnorr's Criterion to Monotone Counting Circuits

We completely resolve Problem 3 of Stasys Jukna (*"Lower Bounds for Monotone Counting Circuits"*, `ECCC TR14-169` / `arXiv:1502.01865v1`, Section 10, `countcirc-arch.tex` L1299–1308; *Discrete Applied Mathematics* 213 (2016), pp. 139–152) by establishing a sharp dichotomy:

- **Theorem A (Affirmative Extension for Support-Separated / Multilinear Polynomials and Approximating $\{\cup, *\}$-Circuits):** Schnorr's union-gate lower bound extends unconditionally to counting circuits $\mathrm{C}_{0/1}(f)$—and in fact to the strictly weaker model of approximating $\{\cup, *\}$-circuits over $2^{[n]}$—whenever $\mathrm{sup}(f)$ is separated (in particular, for every **multilinear** separated polynomial $f$, such as $\mathrm{Clique}_{n,r}$). More generally, for every polynomial $f$ with nonnegative integer coefficients,
  $$\mathrm{C}_{0/1}(f) \ge \mathrm{C}_{0/1}^+(f) \ge \mathrm{sep}(\mathrm{sup}(f)).$$
- **Theorem B (Exponential Failure for General Non-Multilinear Separated Polynomials):** Without multilinearity (or support-separatedness), Schnorr's bound $\mathrm{C}(f) \ge |\mathrm{mon}(f)| - 1$ **fails exponentially** for $\mathrm{C}_{0/1}(f)$: there exist separated (and even homogeneous) polynomials $f$ on $n$ variables with $|\mathrm{mon}(f)| = 2^{\Omega(n)}$ and $\mathrm{C}_{0/1}(f) = O(n)$. An explicit Steiner triple system construction on $n = 13$ variables already gives homogeneous degree-$19$ separated $f$ with $|\mathrm{mon}(f)| = 26$ ($\mathrm{C}(f) \ge 25$) and $\mathrm{C}_{0/1}(f) \le 18$ ($12$ product gates and $6$ addition gates, with no constant inputs).

---

## 1. Preliminaries and Notation

Let $X = \{x_1, \dots, x_n\}$ and $[n] = \{1, \dots, n\}$. A polynomial $f(x_1,\dots,x_n) = \sum_{e \in \mathbb{N}^n} c_e \prod_{i=1}^n x_i^{e_i}$ with $c_e \in \mathbb{N} = \{0,1,2,\dots\}$ ($x_i^0 = 1$) has monomial set $\mathrm{mon}(f) = \{\prod_{i=1}^n x_i^{e_i} : c_e \neq 0\}$ and support family $\mathrm{sup}(f) = \{\{i \in [n] : e_i \ge 1\} : c_e \neq 0\} \subseteq 2^{[n]}$. A polynomial $f$ is *separated* if for every two distinct monomials $p \neq q$ in $\mathrm{mon}(f)$, their product $pq$ is not divisible by any third monomial $r \in \mathrm{mon}(f) \setminus \{p, q\}$. Analogously, a set family $\mathcal{F} \subseteq 2^{[n]}$ is *separated* (or *$2$-cover-free*) if for all distinct $A, B \in \mathcal{F}$ and $C \in \mathcal{F} \setminus \{A, B\}$, $C \not\subseteq A \cup B$. For a multilinear polynomial $f$, $f$ is separated as a polynomial if and only if $\mathrm{sup}(f)$ is separated as a set family, and $|\mathrm{sup}(f)| = |\mathrm{mon}(f)|$.

For a monotone ($\{+, \times\}$-) circuit $C$ over $x_1,\dots,x_n$ (even allowing nonnegative integer constant inputs $c \in \mathbb{N}$), let $\mathrm{C}_{0/1}^+(f)$ denote the minimum number of addition ($+$) gates in any $\{+, \times\}$-circuit counting $f$ (so $\mathrm{C}_{0/1}(f) \ge \mathrm{C}_{0/1}^+(f)$).

Recall the $\{\cup, *\}$-circuit ("approximating circuit") model from Jukna (`countcirc-arch.tex` Section 10, Table 1 & L1212–1217): inputs are singletons $\{i\}$ for $i \in [n]$ (optionally allowing constant families $\emptyset$ and $\{\emptyset\}$), and fanin-$2$ gates compute set-theoretic union $\mathcal{A} \cup \mathcal{B}$ and set-theoretic join
$$\mathcal{A} * \mathcal{B} := \{A \cup B : A \in \mathcal{A},\ B \in \mathcal{B}\}.$$
Clearly $\mathcal{S} = (2^{2^{[n]}}, \cup, *)$ is a commutative idempotent semiring with additive identity $\emptyset$ (empty family) and multiplicative identity $\{\emptyset\}$ (the singleton containing the empty subset).

**Definition 1 (Relative Separatedness).** For a family $\mathcal{F} \subseteq 2^{[n]}$, a subfamily $P \subseteq \mathcal{F}$ is *separated inside $\mathcal{F}$* if for every two distinct $X, Y \in P$ and every $Z \in \mathcal{F}$,
$$Z \subseteq X \cup Y \implies Z \in \{X, Y\}.$$
Define
$$\mathrm{sep}(\mathcal{F}) := \max\{|P| - 1 : P \subseteq \mathcal{F} \text{ is separated inside } \mathcal{F}\},$$
with the convention $\mathrm{sep}(\emptyset) = 0$. In particular, if $\mathcal{F} \neq \emptyset$ is itself separated ($2$-cover-free), then $P = \mathcal{F}$ is separated inside $\mathcal{F}$, so $\mathrm{sep}(\mathcal{F}) = |\mathcal{F}| - 1$.

---

## 2. Proof of Theorem A

**Theorem A.** *Every $\{\cup, *\}$-circuit (even with constant inputs $\emptyset$ and $\{\emptyset\}$) that produces a family $\mathcal{F} \subseteq 2^{[n]}$ has at least $\mathrm{sep}(\mathcal{F})$ union ($\cup$) gates. Consequently, for every polynomial $f \in \mathbb{N}[x_1,\dots,x_n]$,*
$$\mathrm{C}_{0/1}(f) \ge \mathrm{C}_{0/1}^+(f) \ge \mathrm{sep}(\mathrm{sup}(f)).$$
*In particular, if $\mathrm{sup}(f)$ is separated—which holds for every multilinear separated polynomial $f$, such as $\mathrm{Clique}_{n,r}$—then $\mathrm{C}_{0/1}(f) \ge \mathrm{C}_{0/1}^+(f) \ge |\mathrm{sup}(f)| - 1$ (and $= |\mathrm{mon}(f)| - 1$ when $f$ is multilinear).*

### Proof of the Circuit-to-Set Reduction

Suppose a $\{+, \times\}$-circuit $\Phi$ (possibly with constant inputs $c \in \mathbb{N}$) counts $f$, producing polynomial $F \in \mathbb{N}[x_1,\dots,x_n]$ at its output gate. By Lemma 5 of Jukna (`countcirc-arch.tex` `lem:monic`), $\overline{F} = \overline{f}$ (where $\overline{g}$ replaces every positive exponent $e_i \ge 1$ by $1$), and hence $\mathrm{sup}(F) = \mathrm{sup}(f)$.

Replace each variable input $x_i$ by $\{i\}$, constant $0$ by $\emptyset$, each positive constant $c \ge 1$ by $\{\emptyset\}$, each $+$ gate by $\cup$, and each $\times$ gate by $*$. Because all polynomial coefficients in $\Phi$ are nonnegative, no cancellations occur: inductively at every gate $g$ computing polynomial $G$, the corresponding $\{\cup, *\}$-gate computes $\mathrm{sup}(G) \subseteq 2^{[n]}$, since $\mathrm{sup}(G_1 + G_2) = \mathrm{sup}(G_1) \cup \mathrm{sup}(G_2)$ and $\mathrm{sup}(G_1 \cdot G_2) = \mathrm{sup}(G_1) * \mathrm{sup}(G_2)$. Thus we obtain a $\{\cup, *\}$-circuit $\Psi$ producing $\mathcal{F} = \mathrm{sup}(F) = \mathrm{sup}(f)$ with the exact same number of $\cup$-gates as $+$-gates in $\Phi$.

If $\mathcal{F} = \emptyset$, then $\mathrm{sep}(\mathcal{F}) = 0$ holds trivially. Otherwise $\mathcal{F} \neq \emptyset$. Any gate in $\Psi$ evaluating to $\emptyset$ can be propagated out using $\emptyset \cup \mathcal{B} = \mathcal{B}$ and $\emptyset * \mathcal{B} = \emptyset$: removing all $\emptyset$-valued gates/inputs yields a $\{\cup, *\}$-circuit $\Psi'$ producing $\mathcal{F}$ with no $\emptyset$-valued gates and no increase in the number of $\cup$-gates (every input is $\{i\}$ or $\{\emptyset\}$). It therefore suffices to prove the following lemma.

### Lemma A (Main Union-Gate Lower Bound)

*Let $\Psi$ be any $\{\cup, *\}$-circuit with nonempty inputs (every input is a singleton $\{S\}$, e.g. $\{i\}$ or $\{\emptyset\}$) having $a$ union ($\cup$) gates and producing $\mathcal{F} \subseteq 2^{[n]}$. Then $a \ge \mathrm{sep}(\mathcal{F})$.*

**Proof.** We proceed by induction on $a \ge 0$.

**Base case ($a = 0$).** Since $\Psi$ has no $\cup$-gates and every input is a singleton family, induction along topological order shows that every gate computes a singleton family $\{S\}$ (as $\{S_1\} * \{S_2\} = \{S_1 \cup S_2\}$). Hence $|\mathcal{F}| = 1$ and $\mathrm{sep}(\mathcal{F}) = 0 = a$.

**Inductive step ($a \ge 1$).** Choose a $\cup$-gate $u_0 = v_0 \cup w_0$ of $\Psi$ that is minimal in topological order among all $\cup$-gates (i.e., the subcircuits feeding $v_0$ and $w_0$ contain no $\cup$-gates). By the base case applied to $v_0$ and $w_0$, both $v_0$ and $w_0$ compute singleton families:
$$S_{v_0} = \{A_1\}, \qquad S_{w_0} = \{A_2\}, \qquad S_{u_0} = \{A_1, A_2\}$$
for some subsets $A_1, A_2 \subseteq [n]$.

Introduce a formal indeterminate $y$ representing the output of $u_0$, and rewire all outgoing edges of $u_0$ to read $y$. Evaluating the subcircuit above $u_0$ inside the polynomial semiring $\mathcal{S}[y]$ expresses the output family of $\Psi$ as
$$F(y) = R \cup \bigcup_{k=1}^{d} \left(y^k * H_k\right)$$
for some $d \ge 0$ and families $R, H_1, \dots, H_d \subseteq 2^{[n]}$ (with the $y$-sum empty if $d = 0$, i.e., if $u_0$ cannot reach the output gate). Since $\mathcal{S} = (2^{2^{[n]}}, \cup, *)$ is a commutative semiring, evaluation $y \mapsto \mathcal{Y}$ is a semiring homomorphism $\mathcal{S}[y] \to \mathcal{S}$, so $\mathcal{F} = F(\{A_1, A_2\})$.

Observe that for $\mathcal{Y} = \{A_1, A_2\}$:
$$\mathcal{Y}^1 = \{A_1, A_2\}, \qquad \mathcal{Y}^2 = \{A_1, A_2, A_1 \cup A_2\},$$
and by induction on $k \ge 2$ (using idempotence $A_i \cup A_i = A_i$), $\mathcal{Y}^k = \{A_1, A_2, A_1 \cup A_2\}$ for **every** $k \ge 2$. Setting
$$H := \bigcup_{k=1}^{d} H_k, \qquad H_{\ge 2} := \bigcup_{k=2}^{d} H_k \quad (H_{\ge 2} = \emptyset \text{ if } d \le 1),$$
distributivity gives
$$\mathcal{F} = R \cup (\{A_1\} * H) \cup (\{A_2\} * H) \cup (\{A_1 \cup A_2\} * H_{\ge 2}).$$
Now form two circuits $\Psi_1, \Psi_2$ from $\Psi$ by bypassing gate $u_0$: in $\Psi_1$, replace every outgoing edge from $u_0$ by a wire from $v_0$; in $\Psi_2$, replace every outgoing edge from $u_0$ by a wire from $w_0$ (and delete $u_0$). Each of $\Psi_1, \Psi_2$ has at most $a - 1$ union gates. Since $\{A_i\}^k = \{A_i\}$ for every $k \ge 1$, the families $\mathcal{F}_1, \mathcal{F}_2$ produced by $\Psi_1, \Psi_2$ are
$$\mathcal{F}_1 = F(\{A_1\}) = R \cup (\{A_1\} * H) \subseteq \mathcal{F}, \qquad \mathcal{F}_2 = F(\{A_2\}) = R \cup (\{A_2\} * H) \subseteq \mathcal{F}.$$
Clearly $\mathcal{F} = \mathcal{F}_1 \cup \mathcal{F}_2 \cup (\{A_1 \cup A_2\} * H_{\ge 2})$. Define the loss sets
$$L_1 := \mathcal{F} \setminus \mathcal{F}_1, \qquad L_2 := \mathcal{F} \setminus \mathcal{F}_2,$$
and partition them using
$$L_{\mathrm{cross}} := (\{A_1 \cup A_2\} * H_{\ge 2}) \setminus (\mathcal{F}_1 \cup \mathcal{F}_2),$$
$$L_1^{\mathrm{pure}} := L_1 \setminus L_{\mathrm{cross}} = (\{A_2\} * H) \setminus \mathcal{F}_1 \subseteq \mathcal{F}_2 \setminus \mathcal{F}_1,$$
$$L_2^{\mathrm{pure}} := L_2 \setminus L_{\mathrm{cross}} = (\{A_1\} * H) \setminus \mathcal{F}_2 \subseteq \mathcal{F}_1 \setminus \mathcal{F}_2.$$
Note that $L_{\mathrm{cross}}, L_1^{\mathrm{pure}}, L_2^{\mathrm{pure}}$ are pairwise disjoint, $L_1 = L_1^{\mathrm{pure}} \sqcup L_{\mathrm{cross}}$, and $L_2 = L_2^{\mathrm{pure}} \sqcup L_{\mathrm{cross}}$.

Let $P \subseteq \mathcal{F}$ be separated inside $\mathcal{F}$ with $|P| - 1 = \mathrm{sep}(\mathcal{F})$. We claim that
$$\min\bigl(|P \cap L_1|,\ |P \cap L_2|\bigr) \le 1.$$

Suppose for contradiction that $|P \cap L_1| \ge 2$ and $|P \cap L_2| \ge 2$. We inspect three exhaustive cases for $|P \cap L_{\mathrm{cross}}|$:

- **Case 1: $|P \cap L_{\mathrm{cross}}| \ge 2$.**
  Choose two distinct sets $Z_1, Z_2 \in P \cap L_{\mathrm{cross}}$. Because $Z_1 \in \{A_1 \cup A_2\} * H_{\ge 2}$, there exists $C_1 \in H_{\ge 2} \subseteq H$ such that $Z_1 = A_1 \cup A_2 \cup C_1$. Consider the two sets
  $$U_1 := A_1 \cup C_1 \in \{A_1\} * H \subseteq \mathcal{F}_1 \subseteq \mathcal{F}, \qquad U_2 := A_2 \cup C_1 \in \{A_2\} * H \subseteq \mathcal{F}_2 \subseteq \mathcal{F}.$$
  Both $U_1$ and $U_2$ satisfy $U_j \subseteq Z_1 \subseteq Z_1 \cup Z_2$, and neither equals $Z_1$ because $Z_1 \notin \mathcal{F}_1 \cup \mathcal{F}_2$. Since $P$ is separated inside $\mathcal{F}$ and $Z_1, Z_2 \in P$ are distinct, any member of $\mathcal{F}$ contained in $Z_1 \cup Z_2$ must lie in $\{Z_1, Z_2\}$. Hence $U_1 = Z_2$ and $U_2 = Z_2$. Therefore
  $$Z_1 = A_1 \cup A_2 \cup C_1 = U_1 \cup U_2 = Z_2 \cup Z_2 = Z_2,$$
  contradicting $Z_1 \neq Z_2$.

- **Case 2: $|P \cap L_{\mathrm{cross}}| = 1$.**
  Write $P \cap L_{\mathrm{cross}} = \{Z\}$ with $Z = A_1 \cup A_2 \cup C_0$ for some $C_0 \in H_{\ge 2} \subseteq H$. Since $|P \cap L_1| \ge 2$ and $|P \cap L_2| \ge 2$, we can pick $Y \in P \cap L_1^{\mathrm{pure}} \subseteq \mathcal{F}_2 \setminus \mathcal{F}_1$ and $X \in P \cap L_2^{\mathrm{pure}} \subseteq \mathcal{F}_1 \setminus \mathcal{F}_2$. Because $Z \notin \mathcal{F}_1 \cup \mathcal{F}_2$, the three sets $X, Y, Z \in P$ are pairwise distinct.
  Now $A_2 \cup C_0 \in \{A_2\} * H \subseteq \mathcal{F}_2 \subseteq \mathcal{F}$ satisfies $A_2 \cup C_0 \subseteq Z \subseteq Z \cup Y$ and $A_2 \cup C_0 \neq Z$ (since $Z \notin \mathcal{F}_2$), so separatedness of $P$ inside $\mathcal{F}$ forces $A_2 \cup C_0 = Y$. Symmetrically, $A_1 \cup C_0 \in \{A_1\} * H \subseteq \mathcal{F}_1 \subseteq \mathcal{F}$ satisfies $A_1 \cup C_0 \subseteq Z \subseteq Z \cup X$ and $A_1 \cup C_0 \neq Z$, forcing $A_1 \cup C_0 = X$. Thus
  $$X \cup Y = (A_1 \cup C_0) \cup (A_2 \cup C_0) = A_1 \cup A_2 \cup C_0 = Z \in \mathcal{F} \setminus \{X, Y\},$$
  contradicting separatedness of $P$ inside $\mathcal{F}$.

- **Case 3: $|P \cap L_{\mathrm{cross}}| = 0$.**
  Then $|P \cap L_1^{\mathrm{pure}}| \ge 2$ and $|P \cap L_2^{\mathrm{pure}}| \ge 2$. Pick one element $Y \in P \cap L_1^{\mathrm{pure}}$ and two distinct elements $X_1, X_2 \in P \cap L_2^{\mathrm{pure}}$. Since $Y \in \{A_2\} * H$, there exists $C \in H$ with $Y = A_2 \cup C$, and $Y \notin \mathcal{F}_1$; meanwhile $X_1, X_2 \in L_2^{\mathrm{pure}} \subseteq \{A_1\} * H$ satisfy $X_j = A_1 \cup D_j$ for some $D_j \in H$, and $X_1, X_2 \in \mathcal{F}_1$ so $Y \notin \{X_1, X_2\}$.
  Consider $U := A_1 \cup C \in \{A_1\} * H \subseteq \mathcal{F}_1 \subseteq \mathcal{F}$. Because $A_1 \subseteq X_j$ and $C \subseteq Y$, we have $U \subseteq X_j \cup Y$ for both $j \in \{1, 2\}$. Moreover $U \neq Y$ since $U \in \mathcal{F}_1$ while $Y \notin \mathcal{F}_1$. Separatedness of $P$ inside $\mathcal{F}$ therefore forces $U = X_j$ for both $j = 1$ and $j = 2$, yielding $X_1 = U = X_2$, contradicting $X_1 \neq X_2$.

This proves $\min(|P \cap L_1|, |P \cap L_2|) \le 1$. Choose $i \in \{1, 2\}$ with $|P \cap L_i| \le 1$, and set $P_i := P \cap \mathcal{F}_i = P \setminus (P \cap L_i)$. Then $|P_i| \ge |P| - 1$, and because $\mathcal{F}_i \subseteq \mathcal{F}$, $P_i$ is separated inside $\mathcal{F}_i$. Applying the induction hypothesis to $\Psi_i$ gives
$$a - 1 \ge \mathrm{sep}(\mathcal{F}_i) \ge |P_i| - 1 \ge |P| - 2 = \mathrm{sep}(\mathcal{F}) - 1,$$
so $a \ge \mathrm{sep}(\mathcal{F})$, completing the induction and the proof of Theorem A. $\square$

*(Remark on Jukna's Remark 3 obstruction:)* In `countcirc-arch.tex` Remark 3 (L500–506), Jukna notes that $|\mathrm{sup}(f \cdot g)| < |\mathrm{sup}(f)|$ can occur due to $x^2 = x$, breaking size-monotonicity measures. Theorem A avoids monotonicity of $|\mathrm{sup}(\cdot)|$ entirely by inducting directly on $\mathrm{sep}(\mathcal{F})$ via a topologically lowest union gate $u_0$, where substitution $u_0 \mapsto v_0$ or $w_0$ acts on singletons $\{A_1\}, \{A_2\}$ inside a global expansion of $\mathcal{F}$.

---

## 3. Proof of Theorem B

We now show that if the polynomial $f$ is *not* assumed multilinear (or support-separated), Schnorr's bound $\mathrm{C}(f) \ge |\mathrm{mon}(f)| - 1$ for separated polynomials **fails exponentially** in $\mathrm{C}_{0/1}(f)$.

**Proposition 1 (Lifting Cover-Free Families to Non-Multilinear Separated Polynomials).** *Let $\mathcal{A} \subseteq 2^{[n]}$ be any nonempty separated ($2$-cover-free) family of subsets of $[n]$. Define*
$$f_{\mathcal{A}}(x_1,\dots,x_n) := \sum_{S \in \mathcal{A}} m_S(x), \qquad m_S(x) := \left(\prod_{i \in S} x_i^3\right)\left(\prod_{j \in [n] \setminus S} x_j\right).$$
*Then:*
1. *All $|\mathcal{A}|$ monomials $m_S$ ($S \in \mathcal{A}$) are distinct, and $f_{\mathcal{A}}$ is **separated** (hence $\mathrm{C}(f_{\mathcal{A}}) \ge |\mathrm{mon}(f_{\mathcal{A}})| - 1 = |\mathcal{A}| - 1$ by Schnorr's theorem).*
2. *If every set in $\mathcal{A}$ has the same cardinality $k$ ($k$-uniform), then $f_{\mathcal{A}}$ is **homogeneous** of degree $n + 2k$.*
3. *On $\{0,1\}^n$, $f_{\mathcal{A}}(a) = |\mathcal{A}| \prod_{i=1}^n a_i$, and there exists a constant-free $\{+, \times\}$-circuit counting $f_{\mathcal{A}}$ with at most $n - 1$ multiplication gates and at most $2\lfloor\log_2 |\mathcal{A}|\rfloor$ addition gates; in particular,*
$$\mathrm{C}_{0/1}(f_{\mathcal{A}}) \le n - 1 + \lfloor\log_2 |\mathcal{A}|\rfloor + \mathrm{wt}(|\mathcal{A}|) - 1 \le n - 1 + 2\lfloor\log_2 |\mathcal{A}|\rfloor,$$
*where $\mathrm{wt}(M)$ is the Hamming weight of the binary expansion of $M = |\mathcal{A}|$.*

**Proof.**
1. The exponent vector of $m_S$ has $3$ at coordinates in $S$ and $1$ at coordinates in $[n] \setminus S$, so $S \mapsto m_S$ is injective and $|\mathrm{mon}(f_{\mathcal{A}})| = |\mathcal{A}|$. Take any two distinct $S_1, S_2 \in \mathcal{A}$ and any $S_3 \in \mathcal{A} \setminus \{S_1, S_2\}$. Because $\mathcal{A}$ is separated ($2$-cover-free), there exists an element $k \in S_3 \setminus (S_1 \cup S_2)$. In $m_{S_1} m_{S_2}$, variable $x_k$ has exponent $1 + 1 = 2$, whereas in $m_{S_3}$ variable $x_k$ has exponent $3 > 2$. Hence $m_{S_3} \nmid m_{S_1} m_{S_2}$, so $f_{\mathcal{A}}$ is separated and $\mathrm{C}(f_{\mathcal{A}}) \ge |\mathcal{A}| - 1$.
2. For each $S \in \mathcal{A}$ with $|S| = k$, $\deg(m_S) = 3k + (n - k) = n + 2k$.
3. On any $a \in \{0,1\}^n$, each $m_S(a)$ equals $\prod_{i=1}^n a_i$, so $f_{\mathcal{A}}(a) = |\mathcal{A}| \prod_{i=1}^n a_i$. Using only variable inputs $x_1,\dots,x_n$, compute $P = \prod_{i=1}^n x_i$ in $n - 1$ multiplication gates ($0$ for $n=1$). Compute $M \cdot P$ ($M = |\mathcal{A}| \ge 1$) by standard binary double-and-add addition chain: starting from $P_0 = P$, form $P_j = P_{j-1} + P_{j-1} = 2^j P$ for $j = 1,\dots,\lfloor \log_2 M \rfloor$ ($\lfloor \log_2 M \rfloor$ addition gates) and sum the $\mathrm{wt}(M)$ powers $2^j P$ corresponding to the $1$-bits of $M$ ($\mathrm{wt}(M) - 1$ addition gates). The total gate count is $(n - 1) + \lfloor \log_2 |\mathcal{A}| \rfloor + \mathrm{wt}(|\mathcal{A}|) - 1 \le n - 1 + 2\lfloor \log_2 |\mathcal{A}| \rfloor$, with zero constant inputs. $\square$

### Concrete Witness ($n = 13$) and Asymptotic Exponential Separation

**Corollary B1 (Explicit Small Counterexample at $n = 13$).**
Let $\mathcal{A}$ be the $2$-$(13,3,1)$ Steiner triple system $S(2,3,13)$ on $[13] = \{0,1,\dots,12\}$ generated cyclically modulo $13$ from the two base triples $\{0,1,4\}$ and $\{0,2,7\}$:
$$\mathcal{A} = \bigl\{\{i, i+1, i+4\} \bmod 13 : i \in \mathbb{Z}_{13}\bigr\} \cup \bigl\{\{i, i+2, i+7\} \bmod 13 : i \in \mathbb{Z}_{13}\bigr\}.$$
This family consists of $26$ distinct $3$-subsets in which every unordered pair of distinct elements of $\mathbb{Z}_{13}$ belongs to a **unique** triple in $\mathcal{A}$. For any distinct triples $S_1, S_2 \in \mathcal{A}$, $|S_1 \cap S_2| \le 1$, so any third triple $S_3 \in \mathcal{A} \setminus \{S_1, S_2\}$ shares at most one element with $S_1$ and at most one element with $S_2$; since $|S_3| = 3 > 1 + 1$, $S_3 \not\subseteq S_1 \cup S_2$. Thus $\mathcal{A}$ is separated ($2$-cover-free).

By Proposition 1, $f_{\mathcal{A}}(x_0,\dots,x_{12})$ is a **homogeneous degree-$19$ separated polynomial** with $|\mathrm{mon}(f_{\mathcal{A}})| = 26$, satisfying $\mathrm{C}(f_{\mathcal{A}}) \ge 25$. Since $26 = 2^4 + 2^3 + 2^1$ ($\lfloor \log_2 26 \rfloor = 4$, $\mathrm{wt}(26) = 3$), the binary addition chain requires $12$ multiplications (for $P = \prod_{i=0}^{12} x_i$) plus $4 + 2 = 6$ additions:
- $D_1 = P + P = 2P$, $D_2 = D_1 + D_1 = 4P$, $D_3 = D_2 + D_2 = 8P$, $D_4 = D_3 + D_3 = 16P$ ($4$ additions);
- $T_1 = D_4 + D_3 = 24P$, $T_2 = T_1 + D_1 = 26P$ ($2$ additions).

Hence
$$\mathrm{C}_{0/1}(f_{\mathcal{A}}) \le 12 + 6 = 18 < 25 = |\mathrm{mon}(f_{\mathcal{A}})| - 1.$$

**Corollary B2 (Asymptotic $2^{\Omega(n)}$ vs $O(n)$ Separation).**
1. *Uniform explicit $2^{\Omega(\sqrt{n})}$ separation:* Taking $\mathcal{A} = \mathrm{Clique}_{2m, m}$ on $n = \binom{2m}{2}$ edge variables ($|\mathcal{A}| = \binom{2m}{m} = 2^{\Theta(\sqrt{n})}$, uniform of size $\binom{m}{2}$), Proposition 1 yields a homogeneous separated polynomial $f_{\mathcal{A}}$ with $|\mathrm{mon}(f_{\mathcal{A}})| = 2^{\Omega(\sqrt{n})}$ and $\mathrm{C}_{0/1}(f_{\mathcal{A}}) = O(n)$.
2. *Exponential $2^{\Omega(n)}$ separation:* For every $n \ge 25$, there exists a separated ($2$-cover-free) family $\mathcal{A} \subseteq 2^{[n]}$ of size $|\mathcal{A}| \ge \frac{1}{2}(27/23)^{n/2} = 2^{\Omega(n)}$: pick $N = \lfloor (27/23)^{n/2} \rfloor$ independent random subsets $S_1,\dots,S_N \subseteq [n]$ where each element is included independently with probability $1/3$. For any distinct $a, b, c \in [N]$ ($a < b$), $\Pr[S_c \subseteq S_a \cup S_b] = (1 - \frac{1}{3}(\frac{2}{3})^2)^n = (23/27)^n$, so the expected number of triples $(a,b,c)$ ($a<b$, $c \notin \{a,b\}$) with $S_c \subseteq S_a \cup S_b$ is at most $\frac{N^3}{2}(23/27)^n \le N/2$. Deleting $S_c$ for each bad triple (which also removes any duplicate sets as long as $\ge 3$ sets remain, guaranteed for $n \ge 25$ since $\lceil N/2 \rceil \ge 4$) leaves at least $\lceil N/2 \rceil = 2^{\Omega(n)}$ distinct sets forming a separated family $\mathcal{A}$. By Proposition 1, $f_{\mathcal{A}}$ is separated with
$$|\mathrm{mon}(f_{\mathcal{A}})| = 2^{\Omega(n)}, \qquad \mathrm{C}(f_{\mathcal{A}}) = 2^{\Omega(n)}, \qquad \mathrm{C}_{0/1}(f_{\mathcal{A}}) \le n - 1 + 2\lfloor\log_2 |\mathcal{A}|\rfloor = O(n).$$

*(Remark contrasting Remark 2 of Jukna `1502.01865`:)* Jukna's Remark 2 observes that $h = \sum_{i=1}^n x_i^d$ separates $\mathrm{C}(h) = \Omega(n \log d)$ from $\mathrm{C}_{0/1}(h) = n - 1$ trivially because raising to powers is redundant over $\{0,1\}$; however, $h$ itself STILL satisfies $\mathrm{C}_{0/1}(h) = n - 1 = |\mathrm{mon}(h)| - 1$. Theorem B demonstrates a genuinely structural phenomenon: non-multilinearity enables *combining* $2^{\Omega(n)}$ separated monomials into a single support $\{1,\dots,n\}$ on $\{0,1\}^n$, breaking Schnorr's $|\mathrm{mon}(f)| - 1$ lower bound exponentially even for homogeneous counting circuits.

---

## 4. Conclusion

Jukna's Problem 3 (*"Can Schnorr's argument for $\mathrm{C}(f)$ be extended to $\mathrm{C}_{0/1}(f)$?"*) is resolved completely:
- **YES** (Theorem A) when separatedness is taken on the support $\mathrm{sup}(f)$—in particular, for every **multilinear** separated polynomial $f$ (such as $\mathrm{Clique}_{n,r}$) and even for the strictly weaker $\{\cup, *\}$-approximating circuits: $\mathrm{C}_{0/1}(f) \ge \mathrm{C}_{0/1}^+(f) \ge \mathrm{sep}(\mathrm{sup}(f))$.
- **NO** (Theorem B) under the literal hypothesis on non-multilinear polynomials, where $|\mathrm{mon}(f)| = 2^{\Omega(n)}$ can coincide with $\mathrm{C}_{0/1}(f) = O(n)$ (and explicitly $26$ vs $18$ at $n = 13$).
