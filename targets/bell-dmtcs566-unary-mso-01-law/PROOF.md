# Proof: Every Adequate MSO-Class of Unary Functions of Radius 1 Has a MSO 0–1 Law

**Target:** Bell, Burris, and Yeats, *Monadic Second-Order Classes of Forests with a Monadic Second-Order 0–1 Law*, *Discrete Mathematics & Theoretical Computer Science* **14:1** (2012), pp. 87–108, Section 5, p. 106:

> **Problem.** Does every adequate MSO-class $\mathcal{U}$ of unary functions (with finitely many unary predicates) of radius $1$ have a MSO 0–1 law?

**Theorem 1.** *The answer is **YES**: every adequate MSO-class $\mathcal{U}$ of finite unlabelled unary functions (with finitely many unary predicates, viewed as functional digraphs) whose ordinary generating function has radius of convergence $1$ has a monadic second-order $0\text{–}1$ law.*

---

## 1. Preliminaries and Notation

We follow the definitions and notation of Bell–Burris–Yeats (2012). All structures are finite and unlabelled. Fix an integer $r \ge 0$ and consider the signature $\tau_r = \{f, P_1, \dots, P_r\}$, where $f$ is a unary function symbol (viewed as a functional digraph with edge relation $y = f(x)$) and $P_1, \dots, P_r$ are unary predicates. Each vertex $v$ carries a color $c(v) \in \Sigma := \{0, 1\}^r$ recording which predicates $P_1, \dots, P_r$ hold at $v$.

An **adequate** class $\mathcal{U}$ of finite $\tau_r$-structures is a nonempty class closed under disjoint union and extraction of connected components; equivalently, $\mathcal{U} = (\ge 1)\mathcal{K}$ where $\mathcal{K}$ is the class of connected components of members of $\mathcal{U}$. Let
$$K(x) = \sum_{n \ge 1} k(n) x^n, \qquad U(x) = \sum_{n \ge 1} u(n) x^n$$
be the ordinary generating functions of $\mathcal{K}$ and $\mathcal{U}$, respectively, counting structures up to $\tau_r$-isomorphism. Thus $U(x) = E_{(\ge 1)}(K(x))$ (and if the empty structure were included, $1 + U(x) = E(K(x))$, which does not change $u(n)$ for $n \ge 1$).

Recall the classes from Sections 4.1 and 4.3 of Bell–Burris–Yeats (2012):
- $\mathcal{RT}_1 := \{R(x) \in \mathbb{R}[[x]] : r(n) \succ 0 \text{ and } \lim_{n \to \infty} r(n-1)/r(n) = 1\}$,
- $\mathcal{RTN}_1 := \mathcal{RT}_1 \cap \mathbb{N}[[x]]$,
- $\mathcal{RT}_1[d] := \{R(x^d) : R(x) \in \mathcal{RT}_1\}$ for $d \ge 1$, and $\mathcal{RT}_1^\star := \bigcup_{d \ge 1} \mathcal{RT}_1[d]$,
- $\mathcal{S}$ is the set of nonzero series $P(x) \in x \cdot \mathbb{N}[[x]]$ of the form
  $$p_0(x) + \sum_{i=1}^s p_i(x) R_i(x^{d_i})$$
  with $p_i(x) \in \mathbb{N}[x]$, $R_i(x) \in \mathcal{RTN}_1$, and $d_i \ge 1$,
- $\mathcal{G}$ is the closure of $\{x\} \cup \{x/(1 - x^m) : m \ge 1\}$ under $+, \times, E_m, E_{(\ge m)}$ for $m \ge 1$.

Here $r(n) \succ 0$ means $r(n) > 0$ for all sufficiently large $n$. Notice that $\mathcal{S}$ is closed under addition, multiplication by positive integers, and Cauchy product (Lemma 4.7(c)), and $E_{(\ge 1)}(\mathcal{S}) \subseteq \mathcal{RT}_1^\star$ (Proposition 4.14(c)).

**Remark (Cauchy product of nonnegative $\mathcal{RT}_1$ series).** For completeness, if $A, B \in \mathbb{R}_{\ge 0}[[x]]$ lie in $\mathcal{RT}_1$, then their Cauchy product $C = AB$ lies in $\mathcal{RT}_1$: clearly $c(n) \succ 0$. Given $\varepsilon > 0$, first pick an integer $L \ge 1$ with $1/L < \varepsilon$, and set $\eta := \min(\varepsilon, 1/(4L))$. Then choose $M \ge 1$ such that $a(k), b(k) > 0$, $|a(k) - a(k-1)| \le \varepsilon a(k)$, and $|b(k) - b(k-1)| \le \eta b(k)$ for all $k \ge M$. For $n \ge 2M + L$,
$$c(n) - c(n-1) = \sum_{j=0}^{n-M-1} a(j)\bigl(b(n-j) - b(n-1-j)\bigr) + \sum_{i=0}^{M-1} \bigl(a(n-i) - a(n-1-i)\bigr) b(i) + a(n-M) b(M).$$
The first two sums are each bounded in absolute value by $\varepsilon c(n)$ (since $\eta \le \varepsilon$ and $a, b \ge 0$). For all $k \ge M$, $|b(k) - b(k-1)| \le \eta b(k)$ implies $b(k-1) \le (1 + \eta) b(k)$ and hence $b(k) \ge (1 - \eta) b(k-1)$; by induction and Bernoulli's inequality, $b(M+t) \ge (1 - t\eta) b(M) \ge \frac{3}{4} b(M)$ for all $0 \le t < L$. Since $\lim_{n \to \infty} a(n-M-t)/a(n-M) = 1$ for each fixed $t \in \{0, \dots, L-1\}$, for all sufficiently large $n$ we have $a(n-M-t) \ge \frac{2}{3} a(n-M)$ for every $0 \le t < L$, and therefore
$$c(n) \ge \sum_{t=0}^{L-1} a(n-M-t) b(M+t) \ge \sum_{t=0}^{L-1} \frac{2}{3} a(n-M) \cdot \frac{3}{4} b(M) = \frac{L}{2} a(n-M) b(M).$$
Hence $a(n-M) b(M) \le \frac{2}{L} c(n) < 2\varepsilon c(n)$, so $|c(n) - c(n-1)| \le 4\varepsilon c(n)$ for all sufficiently large $n$.

**Remark (Closure of $\mathcal{U}$ implies $\mathcal{K}$ is MSO-definable and $\rho_{\mathcal{K}} \ge 1$).** If $\mathcal{U}$ is defined by an MSO-sentence $\varphi_0$, then $\mathcal{K}$ is defined by $\varphi := \varphi_0 \land \mathrm{conn}$, where $\mathrm{conn}$ asserts
$$\neg \exists S \;\Bigl(\exists x \, (x \in S) \land \exists y \, (y \notin S) \land \forall x \, \bigl(x \in S \leftrightarrow f(x) \in S\bigr)\Bigr).$$
Since $k(n) \le u(n)$ for all $n \ge 1$ and $\rho_{\mathcal{U}} = 1$, we have $\rho_{\mathcal{K}} \ge 1$. Moreover, since $\mathcal{U}$ is nonempty, $\mathcal{K}$ is nonempty, so $K(x) \in x \cdot \mathbb{N}[[x]] \setminus \{0\}$.

---

## 2. Structural Decomposition and Cycle-Gluing Composition

Every finite connected unary function (functional digraph) $K$ has a unique directed cycle $C = (v_0, v_1, \dots, v_{m-1})$ of length $m \ge 1$ with $f(v_i) = v_{i+1 \bmod m}$ (for $m = 1$, $f(v_0) = v_0$ is a fixed point). Deleting the cycle edges $\{(v_i, f(v_i)) : 0 \le i < m\}$ leaves $m$ pairwise disjoint $\Sigma$-colored rooted trees $T_0, \dots, T_{m-1}$, where $T_i$ is rooted at $v_i$ and equipped with the unary function
$$\mathrm{par}_i(v) := \begin{cases} f(v) & \text{if } v \ne v_i, \\ v_i & \text{if } v = v_i, \end{cases}$$
together with the color predicates $P_1, \dots, P_r$. (The root $v_i$ is the unique fixed point of $\mathrm{par}_i$, and the tree partial order $x \le y$ is MSO-definable from $\mathrm{par}_i$ and vice versa.) Write $K = \operatorname{Cyc}(T_0, \dots, T_{m-1})$. Two connected unary functions $\operatorname{Cyc}(T_0, \dots, T_{m-1})$ and $\operatorname{Cyc}(T'_0, \dots, T'_{m'-1})$ are $\tau_r$-isomorphic if and only if $m = m'$ and there exists $s \in \mathbb{Z}/m\mathbb{Z}$ such that $T_i \cong T'_{i+s \bmod m}$ (as $\Sigma$-colored rooted trees) for all $0 \le i < m$.

For any $k, a, b \ge 0$, let $\equiv_{k,a,b}$ denote equivalence up to all $\mathrm{MSO}$-formulas of quantifier depth at most $k$ (counting both first-order and monadic second-order quantifiers) in the signature $\tau^{\mathrm{tree}}_r = \{\mathrm{par}, P_1, \dots, P_r\}$ with $a$ free first-order variables and $b$ free monadic second-order variables. It is standard (by induction on $k$) that the quotient by $\equiv_{k,a,b}$ is finite; denote its set of classes ($\mathrm{MSO}_k$-types) by $\Sigma_{k,a,b}$. When an individual variable $x_j$ is not assigned inside a tree $T_i$, we encode its absence by a dedicated dummy marker $\bot$, so each tree $T_i$ with partial assignment $\bar{x}|_{T_i}$ and restricted sets $\bar{X}|_{T_i}$ has a well-defined type $\mathrm{tp}_k(T_i; \bar{x}|_{T_i}, \bar{X}|_{T_i}) \in \Sigma_{k,a,b}$ (where types specify which subset $I \subseteq \{1, \dots, a\}$ of individual variables lie in $T_i$, and restrict the formulas to variables in $I$).

**Lemma 1 (Cycle-Gluing MSO Composition).** *Let $\psi(x_1, \dots, x_a, X_1, \dots, X_b)$ be an $\mathrm{MSO}$-formula of quantifier depth at most $k$ over $\tau_r$. Then there exists an $\mathrm{MSO}$-formula $\Theta_\psi(y_1, \dots, y_a, (Q_\sigma)_{\sigma \in \Sigma_{k,a,b}})$ over the signature of finite colored directed cycles $\{\mathrm{succ}, (Q_\sigma)_{\sigma \in \Sigma_{k,a,b}}\}$ such that for every connected unary function $K = \operatorname{Cyc}(T_0, \dots, T_{m-1})$, every tuple $\bar{x} \in K^a$, and every tuple $\bar{X} \in \mathcal{P}(K)^b$, letting $y_j \in C_m$ be the unique root such that $x_j \in T_{y_j}$ and $Q_\sigma := \{i \in C_m : \mathrm{tp}_k(T_i; \bar{x}|_{T_i}, \bar{X}|_{T_i}) = \sigma\}$, we have*
$$K \models \psi(\bar{x}, \bar{X}) \iff (C_m, \mathrm{succ}, (Q_\sigma)_{\sigma \in \Sigma_{k,a,b}}) \models \Theta_\psi(\bar{y}).$$

*Proof.* We induct on the structure of $\psi$. Note first that for any $k' \ge k$, the $\mathrm{MSO}_{k'}$-type determines the $\mathrm{MSO}_k$-type via a finite map $\pi : \Sigma_{k',a,b} \to \Sigma_{k,a,b}$, so we may replace $Q_\sigma$ by $\bigvee_{\pi(\sigma') = \sigma} Q_{\sigma'}$ whenever needed to pass to a higher depth.

- *Atomic formulas.*
  - $x_j = x_\ell$: expressed by $(y_j = y_\ell) \land \bigvee_{\sigma \in A_{j,\ell}} Q_\sigma(y_j)$, where $A_{j,\ell}$ consists of all types containing both $x_j, x_\ell$ and satisfying $x_j = x_\ell$.
  - $P_c(x_j)$ and $x_j \in X_\ell$: expressed by $\bigvee_{\sigma \in A} Q_\sigma(y_j)$, where $A$ collects the types containing $x_j$ and satisfying the corresponding atomic formula.
  - $f(x_j) = x_\ell$: holds if and only if either (i) $y_j = y_\ell$ and $\mathrm{tp}_k(T_{y_j})$ satisfies $\mathrm{par}(x_j) \ne x_j \land \mathrm{par}(x_j) = x_\ell$ (note that the root is the unique fixed point of $\mathrm{par}$), or (ii) $\mathrm{succ}(y_j) = y_\ell$, $\mathrm{tp}_k(T_{y_j})$ satisfies $\mathrm{par}(x_j) = x_j$, and $\mathrm{tp}_k(T_{y_\ell})$ satisfies $\mathrm{par}(x_\ell) = x_\ell$. (When $m = 1$, $\mathrm{succ}(y_j) = y_j$, and both clauses agree when $x_j = x_\ell$ is the fixed-point root!) Both clauses are expressed by finite disjunctions of $\mathrm{succ}(y_j) = y_\ell$, $y_j = y_\ell$, and $Q_\sigma(y_j), Q_{\sigma'}(y_\ell)$.
- *Boolean connectives.* Immediate from the induction hypothesis (lifting quantifier depths of subformulas if needed).
- *Existential set quantifier $\psi = \exists X_{b+1} \, \chi(\bar{x}, \bar{X}, X_{b+1})$.* Here $\chi$ has depth at most $k - 1$. Choosing $X_{b+1} \subseteq K$ is equivalent to choosing a subset $X_{b+1, i} \subseteq T_i$ independently for every $i \in C_m$. Let $R_{\mathrm{set}} \subseteq \Sigma_{k,a,b} \times \Sigma_{k-1,a,b+1}$ be the relation holding for $(\sigma, \tau)$ iff a structure of type $\sigma$ admits a subset $X_{b+1,i}$ extending it to type $\tau$ (this is well-defined because "there exists $X_{b+1,i}$ satisfying the $\mathrm{MSO}_{k-1}$-type $\tau$" is an $\mathrm{MSO}_k$-sentence!). Then $\Theta_\psi(\bar{y})$ states: there exist pairwise disjoint sets $(Z_\tau)_{\tau \in \Sigma_{k-1,a,b+1}}$ partitioning $C_m$ such that for all $i \in C_m$, $\bigvee_{(\sigma,\tau) \in R_{\mathrm{set}}} (Q_\sigma(i) \land Z_\tau(i))$, and $\Theta_\chi(\bar{y}, (Z_\tau))$ holds.
- *Existential element quantifier $\psi = \exists x_{a+1} \, \chi(\bar{x}, x_{a+1}, \bar{X})$.* Here $\chi$ has depth at most $k - 1$. Choosing $x_{a+1} \in K$ is equivalent to picking a root $y_{a+1} \in C_m$ and choosing $x_{a+1} \in T_{y_{a+1}}$. For each $\sigma \in \Sigma_{k,a,b}$, let $\sigma^0 \in \Sigma_{k-1,a+1,b}$ be the reduct type with $x_{a+1}$ absent ($\bot$), and let $R_{\mathrm{pt}}(\sigma, \tau)$ hold iff a structure of type $\sigma$ has an element $x_{a+1}$ yielding type $\tau \in \Sigma_{k-1,a+1,b}$ (again an $\mathrm{MSO}_k$-condition). Then $\Theta_\psi(\bar{y})$ states: there exists $y_{a+1} \in C_m$ and $\tau \in \Sigma_{k-1,a+1,b}$ such that $Q_\sigma(y_{a+1})$ holds for some $\sigma$ with $R_{\mathrm{pt}}(\sigma, \tau)$, and $\Theta_\chi(\bar{y}, y_{a+1}, (Z_{\tau'}))$ holds, where $Z_{\tau'}(i)$ is defined by $(i = y_{a+1} \land \tau' = \tau) \lor (i \ne y_{a+1} \land \bigvee_{\sigma : \sigma^0 = \tau'} Q_\sigma(i))$.

This completes the induction. $\square$

Apply Lemma 1 to the sentence $\varphi$ defining $\mathcal{K}$, of quantifier depth $q$ ($a = b = 0$). Set $\Gamma := \Sigma_{q,0,0}$, and for each $a \in \Gamma$, let $\mathcal{T}_a$ be the class of all finite unlabelled $\Sigma$-colored rooted trees of $\mathrm{MSO}_q$-type $a$. Note that $\{\mathcal{T}_a : a \in \Gamma\}$ is a finite partition of all finite $\Sigma$-colored rooted trees into pairwise disjoint MSO-classes, and each $\mathcal{T}_a$ is nonempty (by definition of $\Sigma_{q,0,0}$ as realized types).

Define the word language
$$L := \bigl\{a_0 a_1 \cdots a_{m-1} \in \Gamma^+ : (C_m, \mathrm{succ}, (Q_a)_{a \in \Gamma}) \models \Theta_\varphi\bigr\},$$
where $Q_a := \{i \in \{0, \dots, m-1\} : a_i = a\}$.

- **Cyclic closure.** Since $(C_m, \mathrm{succ}, (Q_a))$ is invariant under cyclic rotation of the word $a_0 \cdots a_{m-1}$, $L$ is closed under cyclic rotation.
- **Exact membership.** A connected unary function $K = \operatorname{Cyc}(T_0, \dots, T_{m-1})$ belongs to $\mathcal{K}$ if and only if $a_0 \cdots a_{m-1} \in L$, where $a_i$ is the unique element of $\Gamma$ with $T_i \in \mathcal{T}_{a_i}$.
- **Regularity.** $L$ is regular: a finite linear word $([0, m-1], <, (Q_a))$ satisfies the MSO sentence $\Theta'_\varphi$ obtained from $\Theta_\varphi$ by replacing each atom $\mathrm{succ}(u) = v$ with $\mathrm{lin\_succ}(u, v) \lor (\mathrm{last}(u) \land \mathrm{first}(v))$ (all definable in MSO from $<$) if and only if the word lies in $L$. By Büchi's theorem, $L$ is regular.

Restrict $\Gamma$ to the subalphabet $\Gamma_1 \subseteq \Gamma$ of letters that actually occur in at least one word of $L$. Then $L \subseteq \Gamma_1^+$.

---

## 3. Tree Radius and Structure of the Minimal DFA for $L$

**Lemma 2 (Colored-Tree Generating Functions).** *For every $a \in \Gamma_1$, the tree class $\mathcal{T}_a$ has radius $\rho_{\mathcal{T}_a} \ge 1$, and its ordinary generating function $T_a(x)$ belongs to $\mathcal{G} \subseteq \mathcal{S}$.*

*Proof.* Fix $a \in \Gamma_1$ and pick a word $w = a b_1 \cdots b_{m-1} \in L$ (using cyclic closure of $L$ to place $a$ first). For each $j = 1, \dots, m-1$, fix a tree $S_j \in \mathcal{T}_{b_j}$, and let $c := \sum_{j=1}^{m-1} |S_j|$. For every tree $T \in \mathcal{T}_a$, the connected unary function $\operatorname{Cyc}(T, S_1, \dots, S_{m-1})$ lies in $\mathcal{K}$ and has size $|T| + c$. Since there are only $m$ cyclic shifts of an $m$-tuple, at most $m$ pairwise non-isomorphic trees $T \in \mathcal{T}_a$ can yield isomorphic components. Thus $t_a(n) \le m \, k(n + c)$ for all $n \ge 1$. Since $\rho_{\mathcal{K}} \ge 1$, it follows that $\rho_{\mathcal{T}_a} \ge 1$.

Now $\mathcal{T}_a$ is an MSO-class of finite $\Sigma$-colored rooted trees of radius $\ge 1$. By Remark 5.2 of Bell–Burris–Yeats (2012) (the colored version of Corollary 3.5(a)), $T_a(x) \in \mathcal{G} \subseteq \mathcal{S}$. For complete self-containment, we confirm the colored analogue of Lemma 3.2(a) and Proposition 3.3:
- The minimal $\mathrm{MSO}_q$-classes of $\Sigma$-colored rooted trees satisfy Compton equations identical to Proposition 3.1, except that the single base class $\mathcal{T}_0 = \{\bullet\}$ is replaced by the $|\Sigma|$ singleton classes $\{\bullet_\sigma\}$ ($\sigma \in \Sigma$, each with generating function $x \in \mathcal{G}$), and each rule $\mathcal{T}_i$ carries a fixed root color $\sigma(i) \in \Sigma$.
- Colored pointed trees (modules) $(T, \lambda)$ (where the designated leaf $\lambda$ is an uncolored placeholder replaced by the root of $T_2$ under $M \circ T_2$) form a free monoid under stack $\circ$, freely generated by indecomposable modules (where $\lambda$ is a child of the root).
- Each module $N$ induces a deterministic type transition $\tau(N)$ on the finite set of minimal $\mathrm{MSO}_q$-classes of colored rooted trees (since adding a context $N$ preserves $\mathrm{MSO}_q$-equivalence by the same EF-game composition).
- In Lemma 3.2(a), suppose $M_{ii} = \{M : M \circ \mathcal{T}_i \subseteq \mathcal{T}_i\}$ had two distinct non-identity minimal (indecomposable in $M_{ii} \setminus \{1_M\}$) elements $M_1, M_2 \in M_{ii} \setminus \{1_M\}$ when $\rho_i = 1$.
  - If $M_1 \circ M_2 = M_2 \circ M_1$, then in the free monoid of modules there exist a primitive module $N$ and integers $a, b \ge 1$ with $M_1 = N^a, M_2 = N^b$. Let $g = \gcd(a, b)$. Since $\tau(N)^a(i) = i$ and $\tau(N)^b(i) = i$, the state $i$ lies on a cycle of $\tau(N)$ whose length divides both $a$ and $b$, hence divides $g$. Thus $\tau(N)^g(i) = i$, so $N^g \in M_{ii}$. Since $M_1, M_2$ are minimal in $M_{ii} \setminus \{1_M\}$, we get $a = b = g$ and $M_1 = M_2$, a contradiction.
  - Otherwise $M_1 \circ M_2 \ne M_2 \circ M_1$. Set $U_0 := M_1 \circ M_2$ and $U_1 := M_2 \circ M_1$. Both have the exact same spine length $h = h_1 + h_2 \ge 2$ (where $h_1, h_2 \ge 1$ are the spine lengths of $M_1, M_2$) and the exact same size $s = |M_1| + |M_2| \ge 2$. Let $D \ge 1$ be the maximum depth of any node in $M_1$ or $M_2$ (measured from the root). Choose an integer $R > D$ and fix $T \in \mathcal{T}_i$; set $T' := U_0^R \circ T \in \mathcal{T}_i$, which has height $\mathrm{ht}(T') \ge Rh$. For every $k \ge 1$ and every bitstring $\varepsilon \in \{0, 1\}^k$, the tree $W(\varepsilon) := U_{\varepsilon_1} \circ \dots \circ U_{\varepsilon_k} \circ T'$ lies in $\mathcal{T}_i$ and has size $ks + |T'|$. Every node of $W(\varepsilon)$ outside the bottom copy of $T'$ belongs to one of the two factors $M_1, M_2$ of some $U_{\varepsilon_j}$ ($1 \le j \le k$), whose root sits at depth at most $(j - 1)h + \max(h_1, h_2) \le kh - 1$; hence every such node has depth at most $kh - 1 + D < kh + Rh \le kh + \mathrm{ht}(T')$ (as $R > D \ge 1$ and $h \ge 2$). Since the root of $T'$ sits at depth $kh$, every deepest leaf of $W(\varepsilon)$ lies inside $T'$ at depth $kh + \mathrm{ht}(T')$. Tracing $\mathrm{ht}(T')$ steps upward from any deepest leaf uniquely recovers the root of $T'$, and the path from the root of $W(\varepsilon)$ to the root of $T'$ uniquely recovers the entire sequence of indecomposable modules along the spine, hence uniquely determines $\varepsilon$ (since $U_0 \ne U_1$ have equal spine length $h$). Thus $t_i(ks + |T'|) \ge 2^k$ for all $k \ge 1$, giving $\rho_i \le 2^{-1/s} < 1$, a contradiction.
- The rest of Lemma 3.2(b)–(c), Proposition 3.3, and Corollary 3.5(a) follow verbatim, placing every $T_a(x)$ ($a \in \Gamma_1$) in $\mathcal{G}$. Finally $\mathcal{G} \subseteq \mathcal{S}$ by Lemma 4.7(c) and Propositions 4.10 and 4.13 of Bell–Burris–Yeats (2012). (For full rigor on Proposition 4.10: if $M \cdot F(x) \in \mathcal{S}$ for an integer $M \ge 1$ and $F(x) \in x \cdot \mathbb{N}[[x]]$, Lemma 4.6 writes $M \cdot F(x) = p_0(x) + \sum_{c=0}^{D-1} x^c S_c(x^D)$ with $S_c \in \mathcal{RTN}_1 \cup \{0\}$. Splitting off all terms of $F(x)$ with degree $\le \deg(p_0)$ into a polynomial $q_0(x) \in x \cdot \mathbb{N}[x]$, each remaining residue-class series $H_c(x) \in \mathbb{N}[[x]]$ with $S_c \ne 0$ satisfies $h_c(n) = s_c(n)/M$ for all large $n$, hence $H_c \in \mathcal{RTN}_1$, so $F(x) \in \mathcal{S}$.) $\square$

Let $\mathcal{M} = (Q, \Gamma_1, \delta, q_0, F)$ be the **trim** minimal deterministic finite automaton (DFA) recognizing $L$ (obtained from the minimal DFA by removing the dead sink state, if any). Thus every state $q \in Q$ is reachable from $q_0$ and can reach $F$. Let $G_{\mathcal{M}}$ be the underlying labeled directed transition multigraph on $Q$ (so parallel transitions with distinct labels count as distinct outgoing edges). Recall that a strongly connected component (SCC) $C \subseteq Q$ is *nontrivial* if $G_{\mathcal{M}}[C]$ contains at least one directed edge (including a self-loop).

**Lemma 3 (Every Nontrivial SCC is a Simple Cycle).** *Every nontrivial SCC $C$ of $G_{\mathcal{M}}$ induces a single elementary directed cycle (possibly a self-loop of length $1$).*

*Proof.* Since $C$ is strongly connected and contains at least one edge, every state in $C$ has out-degree at least $1$ in $G_{\mathcal{M}}[C]$. If every state in $C$ has out-degree exactly $1$ in $G_{\mathcal{M}}[C]$, then $G_{\mathcal{M}}[C]$ is a single elementary directed cycle.

Suppose for contradiction that some state $s \in C$ has two distinct outgoing edges $s \xrightarrow{a} s_1$ and $s \xrightarrow{b} s_2$ in $G_{\mathcal{M}}[C]$. Because $\mathcal{M}$ is deterministic, $a \ne b$. By strong connectivity of $C$, there exist walks $s_1 \xrightarrow{u'} s$ and $s_2 \xrightarrow{v'} s$ in $G_{\mathcal{M}}[C]$. Set $u := a u'$ and $v := b v'$, and then set $x := uv$ and $y := vu$. Both $x$ and $y$ are nonempty words of the same length $\ell := |u| + |v| \ge 2$ mapping $s \mapsto s$ in $\mathcal{M}$, and $x \ne y$ because $x$ starts with $a$ while $y$ starts with $b \ne a$.

Since $\mathcal{M}$ is trim, pick words $p, r \in \Gamma_1^*$ with $\delta(q_0, p) = s$ and $\delta(s, r) \in F$. For each $a \in \Gamma_1$, fix a single tree $T_a^* \in \mathcal{T}_a$, and let $s_{\max} := \max_{a \in \Gamma_1} |T_a^*| \ge 1$. For every $m \ge 1$, the set $p \{x, y\}^m r$ is contained in $L$ and consists of $2^m$ distinct words of identical length $N_m := |p| + |r| + m\ell$ (distinctness follows immediately from $|x| = |y|$ and $x \ne y$). Replacing each letter $c$ by $T_c^*$ maps each word $w \in p \{x, y\}^m r$ to a connected unary function in $\mathcal{K}$ of size at most $s_{\max} N_m$. Because the classes $\{\mathcal{T}_c : c \in \Gamma_1\}$ are pairwise disjoint, two words in $p \{x, y\}^m r$ yield isomorphic connected unary functions only if one is a cyclic rotation of the other, so at most $N_m$ words share each isomorphism class. Hence
$$\sum_{n=1}^{s_{\max} N_m} k(n) \ge \frac{2^m}{N_m} \qquad \text{for all } m \ge 1.$$
Taking $m$-th roots as $m \to \infty$ gives $\limsup_{n \to \infty} k(n)^{1/n} \ge 2^{1/(s_{\max}\ell)} > 1$, so $\rho_{\mathcal{K}} \le 2^{-1/(s_{\max}\ell)} < 1$, contradicting $\rho_{\mathcal{K}} \ge 1$. $\square$

**Lemma 4 (All Cycle Letters Have Singleton Tree Classes).** *If a transition $s \xrightarrow{a} s'$ lies inside a nontrivial SCC of $G_{\mathcal{M}}$, then $|\mathcal{T}_a| = 1$.*

*Proof.* Suppose for contradiction that $|\mathcal{T}_a| \ge 2$, and pick two non-isomorphic trees $T_0, T_1 \in \mathcal{T}_a$. By Lemma 3, $s \xrightarrow{a} s'$ lies on an elementary cycle $s \xrightarrow{a} s' \xrightarrow{u'} s$; set $u := a u'$ (length $\ell := |u| \ge 1$). Fix words $p, r \in \Gamma_1^*$ with $\delta(q_0, p) = s$ and $\delta(s, r) \in F$, and fix a tree $T_c^* \in \mathcal{T}_c$ for each $c \in \Gamma_1$. Set $s_{\max} := \max\bigl(\{|T_0|, |T_1|\} \cup \{|T_c^*| : c \in \Gamma_1\}\bigr)$.

For every $m \ge 1$ and every bitstring $\varepsilon \in \{0, 1\}^m$, consider the word $w := p u^m r \in L$ of length $N_m := |p| + |r| + m\ell$, and construct a connected unary function $K(\varepsilon) \in \mathcal{K}$ by placing $T_{\varepsilon_j}$ at the first letter $a$ of the $j$-th copy of $u$ ($1 \le j \le m$) and placing $T_c^*$ at every other position carrying letter $c$. Then $|K(\varepsilon)| \le s_{\max} N_m$. Two bitstrings $\varepsilon, \varepsilon' \in \{0, 1\}^m$ yield isomorphic structures $K(\varepsilon) \cong K(\varepsilon')$ only if the $N_m$-tuple of trees for $\varepsilon'$ is one of the $N_m$ cyclic rotations of the $N_m$-tuple for $\varepsilon$. Since $T_0 \not\cong T_1$, each fixed cyclic rotation determines $\varepsilon'$ uniquely from $\varepsilon$, so at most $N_m$ bitstrings share an isomorphism class. Therefore
$$\sum_{n=1}^{s_{\max} N_m} k(n) \ge \frac{2^m}{N_m} \qquad \text{for all } m \ge 1,$$
forcing $\rho_{\mathcal{K}} \le 2^{-1/(s_{\max}\ell)} < 1$, a contradiction. $\square$

For every singleton-class letter $a$ (with $|\mathcal{T}_a| = 1$), let $\mathrm{wt}(a) \ge 1$ be the size of the unique tree in $\mathcal{T}_a$, and extend $\mathrm{wt}$ additively to words over singleton-class letters: $\mathrm{wt}(a_1 \cdots a_d) = \sum_{j=1}^d \mathrm{wt}(a_j)$.

---

## 4. Cycle-Orbit Closure of $\mathcal{S}$

Before decomposing $L$ cyclically, we establish that $\mathcal{S}$ is closed under cyclic-group Burnside sums whose outputs have nonnegative integer coefficients.

**Lemma 5 (Cycle-Orbit Closure of $\mathcal{S}$).** *Let $A(x) \in \mathcal{S}$ and let $m \ge 1$ be an integer. Define*
$$B(x) := \frac{1}{m} \sum_{s \mid m} \varphi(s) \, A(x^s)^{m/s},$$
*where $\varphi$ is Euler's totient function. If $B(x) \in x \cdot \mathbb{N}[[x]]$, then $B(x) \in \mathcal{S}$.*

*Proof.* First observe a basic domination inequality: for any $R(x) \in \mathcal{RTN}_1$ and any integer $s \ge 2$, we have
$$r(k) = o\bigl([x^{sk}] R(x)^s\bigr) \qquad \text{as } k \to \infty. \tag{1}$$
Indeed, choose $k_0$ so that $r(j) \ge 1$ for all $j \ge k_0$. Given any $\varepsilon > 0$, pick an integer $L \ge 1$ such that $4/(2L + 1) < \varepsilon$. Because $\lim_{j \to \infty} r(j-1)/r(j) = 1$, for each fixed $t \in \{-L, \dots, L\}$ we have $\lim_{k \to \infty} r(k+t)/r(k) = 1$, so there exists $K \ge k_0 + L$ such that $r(k+t) \ge \frac{1}{2} r(k)$ for all $k \ge K$ and all $|t| \le L$. For all $k \ge K$, the $2L + 1$ tuples $(k+t, k-t, k, \dots, k) \in \mathbb{N}^s$ ($t = -L, \dots, L$) are distinct and sum to $sk$, so
$$[x^{sk}] R(x)^s \ge \sum_{t=-L}^{L} r(k+t) r(k-t) r(k)^{s-2} \ge (2L + 1) \cdot \frac{1}{4} r(k)^s \ge \frac{2L + 1}{4} r(k),$$
using $r(k) \ge 1$ and $s \ge 2$. Hence $0 \le r(k)/[x^{sk}] R(x)^s \le 4/(2L+1) < \varepsilon$, proving (1).

Now apply Lemma 4.6 of Bell–Burris–Yeats (2012) to $A(x) \in \mathcal{S}$: for a common positive integer $D$, we may write
$$A(x) = p_0(x) + \sum_{c \in I} x^c R_c(x^D),$$
where $p_0(x) \in x \cdot \mathbb{N}[x]$, $I \subseteq \{0, \dots, D-1\}$ is a finite set (possibly empty), and each $R_c(x) \in \mathcal{RTN}_1$ (absorbing any term $x^{c_i} R_i(x^D)$ with $c_i \ge D$ into residue $c_i \bmod D$ by pulling $x^{D\lfloor c_i/D\rfloor}$ into $R_c$, so $0 \le c < D$ and $R_0(0) = 0$ if $0 \in I$). If $I = \emptyset$, then $A(x) = p_0(x)$ is a polynomial, so $B(x) \in x \cdot \mathbb{N}[x] \subseteq \mathcal{S}$ by Lemma 4.7(a).

Assume now that $I \ne \emptyset$. Write $p_0(x) = \sum_{a \in J} \alpha_a x^a$ with $J \subset \mathbb{N}_{>0}$ finite and $\alpha_a \ge 1$, and write $A(x) = \sum_{u \in I \cup J} T_u(x)$ where $T_a(x) := \alpha_a x^a$ for $a \in J$ and $T_c(x) := x^c R_c(x^D)$ for $c \in I$ (treating $I$ and $J$ as disjoint index sets). Let $B_{\mathrm{poly}}(x) := \frac{1}{m} \sum_{s \mid m} \varphi(s) p_0(x^s)^{m/s} \in x \cdot \mathbb{Q}[x]$, and set
$$B_{\mathrm{inf}}(x) := B(x) - B_{\mathrm{poly}}(x) = \frac{1}{m} \sum_{s \mid m} \varphi(s) \, F_s(x), \qquad F_s(x) := A(x^s)^{m/s} - p_0(x^s)^{m/s}.$$
For each $s \mid m$, expanding $F_s(x)$ gives a sum over tuples $\mathbf{u} = (u_1, \dots, u_{m/s}) \in (I \cup J)^{m/s}$ containing at least one index from $I$, of the terms
$$M_{s, \mathbf{u}}(x) := \prod_{\ell=1}^{m/s} T_{u_\ell}(x^s).$$
Write $e(\mathbf{u}) := \sum_{\ell=1}^{m/s} \mathrm{shift}(u_\ell)$ (where $\mathrm{shift}(a) = a$ for $a \in J$ and $\mathrm{shift}(c) = c$ for $c \in I$), $C(\mathbf{u}) := \prod_{\ell : u_\ell \in J} \alpha_{u_\ell} \ge 1$, and $R_{\mathbf{u}}(x) := \prod_{\ell : u_\ell \in I} R_{u_\ell}(x)$. Since $\mathbf{u}$ contains at least one index from $I$, and $\mathcal{RTN}_1$ is closed under Cauchy product, we have $R_{\mathbf{u}}(x) \in \mathcal{RTN}_1$. Thus
$$M_{s, \mathbf{u}}(x) = C(\mathbf{u}) \, x^{s e(\mathbf{u})} R_{\mathbf{u}}(x^{sD}).$$
For each $s \mid m$ with $s \ge 2$ and each such tuple $\mathbf{u}$, let $\mathbf{u}^{(s)} \in (I \cup J)^m$ be the $m$-tuple formed by repeating $\mathbf{u}$ exactly $s$ times. Then $\mathbf{u}^{(s)}$ appears in the expansion of $F_1(x)$ with term
$$M_{1, \mathbf{u}^{(s)}}(x) = C(\mathbf{u})^s \, x^{s e(\mathbf{u})} R_{\mathbf{u}}(x^D)^s.$$
Both $M_{s, \mathbf{u}}$ and $M_{1, \mathbf{u}^{(s)}}$ are supported solely on the residue class $r_0 := s e(\mathbf{u}) \bmod D$. Writing $s e(\mathbf{u}) = r_0 + q_0 D$ ($q_0 \ge 0$), for every integer $n \ge q_0$ let $v := n - q_0$:
- $[x^{r_0 + Dn}] M_{1, \mathbf{u}^{(s)}}(x) = C(\mathbf{u})^s \, [x^v] R_{\mathbf{u}}(x)^s$,
- $[x^{r_0 + Dn}] M_{s, \mathbf{u}}(x) = C(\mathbf{u}) \, [x^{v/s}] R_{\mathbf{u}}(x)$ if $s \mid v$, and $0$ otherwise.

By (1) applied to $R_{\mathbf{u}} \in \mathcal{RTN}_1$, we obtain
$$[x^{r_0 + Dn}] M_{s, \mathbf{u}}(x) = o\bigl([x^{r_0 + Dn}] M_{1, \mathbf{u}^{(s)}}(x)\bigr) \qquad \text{as } n \to \infty. \tag{2}$$

Now partition $F_1(x)$ by residue class modulo $D$: $F_1(x) = \sum_{r=0}^{D-1} x^r G_r(x^D)$, where each nonzero $G_r(x)$ is a finite sum of shifted $\mathcal{RTN}_1$ series (hence $G_r \in \mathcal{RTN}_1$ by Lemma 4.1(a), since $\mathcal{RT}_1$ is closed under addition and $xG \in \mathcal{RT}_1 \iff G \in \mathcal{RT}_1$). For each $r \in \{0, \dots, D-1\}$:
- If $G_r = 0$, then no tuple $\mathbf{u}$ in any $F_s$ ($s \mid m$) has $s e(\mathbf{u}) \equiv r \pmod D$ (otherwise $\mathbf{u}^{(s)}$ would contribute a nonzero term to $x^r G_r(x^D)$). Hence $[x^{r + Dn}] B_{\mathrm{inf}}(x) = 0$ for all $n \ge 0$.
- If $G_r \ne 0$, then every term $M_{s, \mathbf{u}}$ ($s \ge 2$) contributing to residue class $r \pmod D$ is nonnegatively bounded above by the corresponding term $M_{1, \mathbf{u}^{(s)}}$ in $F_1$, so by (2) we have
  $$[x^{r + Dn}] F_s(x) = o\bigl(g_r(n)\bigr) \qquad \text{as } n \to \infty$$
  for every proper divisor $s \mid m$ with $s \ge 2$. Consequently,
  $$[x^{r + Dn}] B_{\mathrm{inf}}(x) = \frac{1}{m} g_r(n) \bigl(1 + o(1)\bigr) \qquad \text{as } n \to \infty.$$

Finally, choose $N_1 \ge \max\bigl(\{0\} \cup \{m \cdot \deg(p_0)\}\bigr)$ (with convention $\deg(0) = 0$) large enough that for every $r$ with $G_r \ne 0$ and every $n$ with $r + Dn > N_1$, we have $[x^{r + Dn}] B_{\mathrm{inf}}(x) > 0$. Since $B_{\mathrm{poly}}(x)$ has degree at most $m \cdot \deg(p_0) \le N_1$, for all $k > N_1$ we have $b(k) = [x^k] B_{\mathrm{inf}}(x) \in \mathbb{N}$. Write
$$q_0(x) := \sum_{k=1}^{N_1} b(k) x^k \in x \cdot \mathbb{N}[x], \qquad H_r(x) := \sum_{\substack{n \ge 0 \\ r + Dn > N_1}} b(r + Dn) x^n \in \mathbb{N}[[x]]$$
for each $r$ with $G_r \ne 0$. Then $H_r(x)$ has coefficients $h_r(n) \sim \frac{1}{m} g_r(n)$, so $H_r \in \mathcal{RTN}_1$ by Lemma 4.1(a) (and for $r = 0$, $N_1 \ge 0$ guarantees $h_0(0) = 0$). Therefore
$$B(x) = q_0(x) + \sum_{r : G_r \ne 0} x^r H_r(x^D) \in \mathcal{S}. \qquad \square$$

---

## 5. Canonical Fine–Wilf Cyclic Decomposition of $L$ and Completion of the Proof

We now prove that $K(x) \in \mathcal{S}$ by decomposing the cyclic words of $L$ canonically and disjointly.

### 5.1 Bounded Covering of $L$

Consider the DAG of SCCs of the trim minimal DFA $\mathcal{M} = (Q, \Gamma_1, \delta, q_0, F)$. Every accepting run of $\mathcal{M}$ traverses a simple path of SCCs $C_0 \to C_1 \to \dots \to C_h$ (with $q_0 \in C_0$ and $C_h \cap F \ne \emptyset$), entering each $C_j$ at some state $e_j$, exiting at some state $f_j$, and taking a single inter-SCC transition $f_j \xrightarrow{a_j} e_{j+1}$. By Lemma 3, each nontrivial $C_j$ is a single elementary cycle, so any walk from $e_j$ to $f_j$ inside $C_j$ has the form $z_j^{n_j} w_j$, where $z_j \in \Gamma_1^+$ is the cycle word starting at $e_j$, $w_j$ is the unique simple path from $e_j$ to $f_j$ in $C_j$ ($0 \le |w_j| < |z_j|$), and $n_j \ge 0$. (For trivial singleton SCCs, the walk is $\varepsilon$.)

Since there are only finitely many choices of SCC paths and entry/exit states, $L$ is a finite union of bounded languages
$$L = \bigcup_{\beta \in \mathcal{B}} u_{\beta, 0} \, z_{\beta, 1}^* \, u_{\beta, 1} \cdots z_{\beta, k_\beta}^* \, u_{\beta, k_\beta}, \tag{3}$$
where each $z_{\beta, j} \in \Gamma_1^+$ is nonempty and (by Lemma 4) consists exclusively of singleton-class letters ($|\mathcal{T}_a| = 1$), and each $u_{\beta, j} \in \Gamma_1^*$. Define the finite constants
$$P_0 := \max\bigl(\{1\} \cup \{|z_{\beta, j}| : \beta \in \mathcal{B}, \, 1 \le j \le k_\beta\}\bigr),$$
$$M_0 := 1 + \max_{\beta \in \mathcal{B}} \left(k_\beta + \sum_{j=0}^{k_\beta} |u_{\beta, j}|\right),$$
$$N_0 := 4 P_0 M_0 + M_0 + 2.$$

Note that for any word $w \in \Gamma_1^N$ of length $N \ge N_0$, we view its positions as elements of $\mathbb{Z}/N\mathbb{Z}$. For any $i \in \mathbb{Z}/N\mathbb{Z}$ and integer $\ell \ge 1$, write $w[i, i + \ell - 1] := w_i w_{i+1 \bmod N} \cdots w_{i+\ell-1 \bmod N}$. Recall that a finite word $v = v_0 \cdots v_{\ell-1}$ has period $p \ge 1$ if $v_t = v_{t+p}$ for all $0 \le t < \ell - p$; its *minimal period* is the smallest such $p$. Recall the **Fine–Wilf Periodicity Lemma**: if a word $v$ of length at least $p + q - \gcd(p, q)$ (in particular, length at least $p + q$) has both period $p$ and period $q$, then $v$ also has period $\gcd(p, q)$.

### 5.2 Marking Periodic Positions on Long Cyclic Words

For every cyclic word $[w]$ of length $N \ge N_0$ (a word $w \in L \cap \Gamma_1^N$ modulo cyclic rotation), define its **periodic index set**
$$S(w) := \bigl\{i \in \mathbb{Z}/N\mathbb{Z} : w[i, i + 2P_0] \text{ has minimal period } \le P_0\bigr\},$$
and its **non-periodic gap set** $U(w) := (\mathbb{Z}/N\mathbb{Z}) \setminus S(w)$. Note that $w[i, i + 2P_0]$ has length $2P_0 + 1 < N_0 \le N$, and $S(w)$ commutes with cyclic rotation of $w$.

**Claim A (Uniform period on contiguous runs).** *If $i \in S(w)$ and $i + 1 \in S(w)$ (modulo $N$), then $w[i, i + 2P_0]$ and $w[i + 1, i + 2P_0 + 1]$ have the exact same minimal period $p \le P_0$, and their union $w[i, i + 2P_0 + 1]$ has minimal period $p$.*

*Proof.* Let $p \le P_0$ and $q \le P_0$ be the minimal periods of $u := w[i, i + 2P_0]$ and $v := w[i + 1, i + 2P_0 + 1]$, respectively. Their overlap $o := w[i + 1, i + 2P_0]$ has length $2P_0 \ge p + q$ and has both period $p$ and period $q$. By Fine–Wilf, $o$ has period $g := \gcd(p, q)$. We verify that $u$ also has period $g$: if $g = p$ this is immediate; if $g < p$, then since $p \le P_0 < 2P_0 = |o|$ we have $u_0 = u_p = o_{p-1} = o_{g-1} = u_g$ (as $g \mid p$ and $0 \le g - 1 < p - 1 < |o|$), while for every $1 \le t \le 2P_0 - g$ we have $u_t = o_{t-1} = o_{t-1+g} = u_{t+g}$. Hence $u$ has period $g \le p$. By minimality of $p$, $p = g$. Symmetrically, $v$ has period $g$ (checking the last index $v_{2P_0} = v_{2P_0 - q} = o_{2P_0 - q} = o_{2P_0 - g} = v_{2P_0 - g}$), so by minimality of $q$, $q = g = p$. Thus $u \cup v = w[i, i + 2P_0 + 1]$ has period $p$, and its minimal period cannot be strictly smaller than $p$ since it contains $u$. $\square$

**Claim B (Bounded gap size).** *For every $w \in L$ of length $N \ge N_0$, we have $|U(w)| \le M_0 (2P_0 + 1)$.*

*Proof.* By (3), $w = u_0 z_1^{n_1} u_1 \cdots z_k^{n_k} u_k$ with $k \le M_0 - 1$, $\sum |u_j| \le M_0 - 1$, and $|z_j| \le P_0$. For any position $i$ inside a factor $z_j^{n_j}$ at distance at least $2P_0$ before the end of that factor $z_j^{n_j}$, the entire window $w[i, i + 2P_0]$ lies inside $z_j^{n_j}$, so it has period $|z_j| \le P_0$, hence minimal period $\le P_0$, so $i \in S(w)$. Therefore $U(w)$ can contain only positions in the $u_j$'s (at most $M_0 - 1$ positions) and the last at most $2P_0$ positions of each factor $z_j^{n_j}$ (at most $k \cdot 2P_0$ positions). Thus $|U(w)| \le (M_0 - 1) + 2P_0 (M_0 - 1) < M_0(2P_0 + 1)$. $\square$

We now partition $\mathcal{K}$ into **three pairwise disjoint subclasses** according to the canonical cyclic word $[w] \in L/\!\sim$ realized by each connected unary function $K$:
$$K(x) = K_{\mathrm{short}}(x) + K_A(x) + K_B(x).$$

### 5.3 Short Cyclic Words ($N < N_0$)

There are only finitely many cyclic words $[w]$ of length $N < N_0$ in $L/\!\sim$. Fix one such cyclic word $[w]$, and write $w = v^r$, where $v \in \Gamma_1^d$ is primitive (not a proper power of any shorter word) and $r \ge 1$ ($rd = N$). Set $A_v(x) := \prod_{j=0}^{d-1} T_{v_j}(x)$. By Lemma 2 and Lemma 4.7(c), $A_v(x) \in \mathcal{S}$.

Every connected unary function realizing $[w]$ arises from a tuple $(T_0, \dots, T_{N-1}) \in \prod_{j=0}^{N-1} \mathcal{T}_{w_j}$ modulo the action of the subgroup of cyclic rotations preserving the word $w$. Since $v$ is primitive, this stabilizer is precisely the cyclic group $H \cong \mathbb{Z}/r\mathbb{Z}$ generated by rotation by $d$ positions! Moreover, since the classes $\mathcal{T}_a$ are pairwise disjoint, two tuples realizing $[w]$ yield isomorphic components if and only if they lie in the same $H$-orbit. By Burnside's lemma (Pólya cycle index for $\mathbb{Z}/r\mathbb{Z}$), the exact ordinary generating function of components realizing $[w]$ is
$$K_{[w]}(x) = \frac{1}{r} \sum_{s \mid r} \varphi(s) \, A_v(x^s)^{r/s} \in x \cdot \mathbb{N}[[x]].$$
By Lemma 5, $K_{[w]}(x) \in \mathcal{S}$. Summing over the finitely many short cyclic words $[w]$ yields $K_{\mathrm{short}}(x) \in \mathcal{S}$ (or $0$ if empty).

### 5.4 Case A: Globally Periodic Long Cyclic Words ($N \ge N_0$ and $U(w) = \emptyset$)

Suppose $w \in L$ has length $N \ge N_0$ and $S(w) = \mathbb{Z}/N\mathbb{Z}$. By Claim A applied inductively around the entire cyclic group $\mathbb{Z}/N\mathbb{Z}$, there is a single integer $p \le P_0$ such that every window $w[i, i + 2P_0]$ has minimal period $p$. In particular, $w_{i+p \bmod N} = w_i$ for all $i \in \mathbb{Z}/N\mathbb{Z}$. Let $p' := \gcd(p, N) \le p$; then $w$ has period $p'$ globally, so $w[0, 2P_0]$ has period $p'$, forcing $p' = p$ by minimality of $p$. Hence $p \mid N$ and $w = z^m$ where $z := w[0, p-1]$ is primitive of length $p \le P_0$ and $m = N/p \ge 1$.

We verify that every letter of $z$ is a singleton-class letter ($|\mathcal{T}_a| = 1$). By (3), $w = u_0 z_1^{n_1} u_1 \cdots z_k^{n_k} u_k$ with $\sum |u_j| \le M_0 - 1$ and $k \le M_0 - 1$. Since $N \ge N_0 = 4 P_0 M_0 + M_0 + 2$, we have $\sum_{j=1}^k n_j |z_j| \ge 4 P_0 M_0 + 3$, so $k \ge 1$ and by pigeonhole some factor $z_j^{n_j}$ has length $n_j |z_j| \ge 4 P_0 \ge 2P_0 \ge p + |z_j|$. This factor has both period $p$ (from $w = z^m$) and period $|z_j|$ (from $z_j^{n_j}$). By Fine–Wilf, it has period $g := \gcd(p, |z_j|)$. Since its length is at least $p$, it contains a cyclic shift $z'$ of $z$, which therefore also has period $g \mid p$; by primitivity of $z$, we get $g = p$, so every letter of $z$ occurs in $z_j$. By Lemma 4, every letter of $z$ has $|\mathcal{T}_a| = 1$.

Pick one canonical representative $z$ from each cyclic-shift equivalence class of primitive words of length $\le P_0$ whose letters are all singleton-class letters (finitely many choices). Because $z$ is primitive and every letter has a unique tree in $\mathcal{T}_a$, distinct values of $m \ge \lceil N_0 / |z| \rceil$ yield distinct, non-isomorphic connected unary functions, each of size $m \cdot \mathrm{wt}(z)$ (with $\mathrm{wt}(z) \ge 1$). The set $I_z := \{m \ge \lceil N_0 / |z| \rceil : z^m \in L\}$ is recognized by simulating the finite automaton $\mathcal{M}$ on $z$-blocks, so $I_z$ is ultimately periodic: a finite set plus a finite disjoint union of infinite arithmetic progressions $\{a + b t : t \ge 0\}$ ($a \ge 1, b \ge 1$). Therefore
$$K_{A, z}(x) = \sum_{m \in I_z} x^{m \, \mathrm{wt}(z)}$$
is either $0$ or a finite sum of monomials $x^c$ ($c \ge 1$) and series $x^{a \, \mathrm{wt}(z)} / (1 - x^{b \, \mathrm{wt}(z)}) = x^{a \, \mathrm{wt}(z) - 1} \cdot \frac{x}{1 - x^{b \, \mathrm{wt}(z)}} \in \mathcal{S}$. Summing over the finitely many choices of $z$ gives $K_A(x) \in \mathcal{S}$ (or $0$ if empty).

### 5.5 Case B: Non-Globally-Periodic Long Cyclic Words ($N \ge N_0$ and $U(w) \ne \emptyset$)

For any $w \in L$ of length $N \ge N_0$ with $U(w) \ne \emptyset$, Claim B ensures $|U(w)| \le M_0(2P_0 + 1) < 4P_0 M_0 + M_0 + 2 = N_0 \le N$, so $S(w)$ is nonempty. Therefore $S(w)$ decomposes uniquely into $t \ge 1$ maximal contiguous cyclic intervals (runs) $R_1, \dots, R_t$ alternating cyclically with $t$ maximal contiguous nonempty cyclic intervals (gaps) $G_1, \dots, G_t$ partitioning $U(w)$.

By Claim B, $1 \le t \le |U(w)| \le M_0(2P_0 + 1)$ and $\sum_{j=1}^t |w[G_j]| = |U(w)| \le M_0(2P_0 + 1)$. By Claim A, each run $R_j$ has a unique minimal period $\ell_j \le P_0$ shared by all windows $w[i, i + 2P_0]$ with $i \in R_j$. Let $p_j \in \Gamma_1^{\ell_j}$ be the word of length $\ell_j$ formed by the first $\ell_j$ letters starting at the initial position of $R_j$ (taken periodically from $w[i, i + 2P_0]$ if $|R_j| < \ell_j$; note that since $R_j \ne \emptyset$, the initial index $i_0$ of $R_j$ satisfies $i_0 \in S(w)$, so $p_j := w[i_0, i_0 + \ell_j - 1]$ is well-defined and primitive, because if $p_j$ had a smaller period $d \mid \ell_j$, then $w[i_0, i_0 + 2P_0]$ would also have period $d < \ell_j$, contradicting minimality of $\ell_j$!). Write
$$|R_j| = q_j |p_j| + r_j \qquad \text{with } q_j \ge 0 \text{ and } 0 \le r_j < |p_j|,$$
and set $g_j := w[G_j] \in \Gamma_1^+$ and $v_j := \mathrm{pref}(p_j, r_j) \cdot g_j \in \Gamma_1^+$ (where $\mathrm{pref}(p_j, r_j)$ is the prefix of $p_j$ of length $r_j$). Then, up to cyclic rotation,
$$w = W_\pi(q_1, \dots, q_t) := p_1^{q_1} v_1 \, p_2^{q_2} v_2 \cdots p_t^{q_t} v_t,$$
where $\pi := \bigl((p_1, r_1, g_1), \dots, (p_t, r_t, g_t)\bigr)$ is the **pattern** of $[w]$.

Key uniqueness properties:
1. **Finite pattern set.** Because $t \le M_0(2P_0 + 1)$, $\sum |g_j| \le M_0(2P_0 + 1)$, $|p_j| \le P_0$, and $0 \le r_j < |p_j|$, there are only finitely many patterns $\pi$ (up to cyclic shift of $\{1, \dots, t\}$).
2. **Exact cyclic bijection.** For a fixed pattern $\pi$ (chosen once per cyclic-shift equivalence class of patterns), let $H_\pi \le \mathbb{Z}/t\mathbb{Z}$ be the subgroup of cyclic shifts of $\{1, \dots, t\}$ that preserve $\pi$. Because the runs $R_j$ and gaps $G_j$ are canonically defined from $S(w)$, two valid tuples $\mathbf{q} = (q_1, \dots, q_t)$ and $\mathbf{q}' = (q'_1, \dots, q'_t)$ yield the same cyclic word $[W_\pi(\mathbf{q})] = [W_\pi(\mathbf{q}')]$ if and only if $\mathbf{q}'$ is a cyclic shift of $\mathbf{q}$ by an element of $H_\pi$.
3. **Tree-level isomorphism.** Similarly, because $\mathcal{T}_a \cap \mathcal{T}_b = \emptyset$ for $a \ne b$, two tree realizations of $W_\pi(\mathbf{q})$ and $W_\pi(\mathbf{q}')$ (where each letter $a$ is replaced by a tree in $\mathcal{T}_a$) are isomorphic as connected unary functions if and only if one is obtained from the other by a cyclic shift of the $t$ blocks belonging to $H_\pi$!

Fix one pattern class $\pi = \bigl((p_1, r_1, g_1), \dots, (p_t, r_t, g_t)\bigr)$ (where each $p_j \in \Gamma_1^+$ is primitive of length $\le P_0$, $0 \le r_j < |p_j|$, $g_j \in \Gamma_1^+$, $1 \le t \le M_0(2P_0 + 1)$, and $\sum_{j=1}^t |g_j| \le M_0(2P_0 + 1)$). For any $\mathbf{q} = (q_1, \dots, q_t) \in \mathbb{N}^t$, write $w := W_\pi(\mathbf{q}) = p_1^{q_1} v_1 \cdots p_t^{q_t} v_t$ (with $v_j = \mathrm{pref}(p_j, r_j) g_j$), let $R_j \subseteq \mathbb{Z}/|w|\mathbb{Z}$ be the index interval occupied by the factor $p_j^{q_j} \mathrm{pref}(p_j, r_j)$ (empty if $q_j |p_j| + r_j = 0$), and let $G_j \subseteq \mathbb{Z}/|w|\mathbb{Z}$ be the nonempty index interval occupied by $g_j$. Let $\mathcal{Q}_\pi \subseteq \mathbb{N}^t$ be the set of tuples $\mathbf{q} = (q_1, \dots, q_t)$ such that:
1. $|W_\pi(\mathbf{q})| \ge N_0$,
2. $W_\pi(\mathbf{q}) \in L$, and
3. the canonical decomposition of $W_\pi(\mathbf{q})$ equals $\pi$ aligned with the $t$ blocks, i.e., all three of the following hold:
   - **(3a) Nonempty runs:** $q_j |p_j| + r_j \ge 1$ for every $1 \le j \le t$ (equivalently, $q_j \ge 1$ whenever $r_j = 0$),
   - **(3b) Exact periodic set:** $S(W_\pi(\mathbf{q})) = \bigcup_{j=1}^t R_j$, and
   - **(3c) Exact canonical period words:** for every $1 \le j \le t$, letting $i_{0,j}$ be the starting index of $R_j$ in $w = W_\pi(\mathbf{q})$, the initial window $w[i_{0,j}, i_{0,j} + 2P_0]$ has minimal period exactly $|p_j|$ and prefix $w[i_{0,j}, i_{0,j} + |p_j| - 1] = p_j$.

By Claim A and the definitions of §5.5, (3a)–(3c) are both necessary and sufficient for the canonical runs and gaps of $W_\pi(\mathbf{q})$ to be precisely $R_1, \dots, R_t$ and $G_1, \dots, G_t$ with canonical period words $p_1, \dots, p_t$, remainders $r_1, \dots, r_t$, quotients $q_1, \dots, q_t$, and gap words $g_1, \dots, g_t$. Hence the sets $\{[W_\pi(\mathbf{q})] : \mathbf{q} \in \mathcal{Q}_\pi\}$ are pairwise disjoint across distinct pattern classes $\pi$, and each $\mathcal{Q}_\pi$ is invariant under the exact stabilizer $H_\pi$.

We express $\mathcal{Q}_\pi$ as a finite disjoint union of $H_\pi$-symmetric product boxes:

- **DFA condition (2).** For each sequence of states $\mathbf{s} = (s_0, s_1, \dots, s_{2t}) \in Q^{2t+1}$ with $s_0 = q_0$, $s_{2t} \in F$, and $\delta(s_{2j-1}, v_j) = s_{2j}$ for all $1 \le j \le t$, the set of $\mathbf{q} \in \mathbb{N}^t$ such that $\delta(s_{2j-2}, p_j^{q_j}) = s_{2j-1}$ for all $j$ is a Cartesian product $I_{\mathbf{s}, 1} \times \dots \times I_{\mathbf{s}, t}$, where each $I_{\mathbf{s}, j} = \{q \in \mathbb{N} : \delta(s_{2j-2}, p_j^q) = s_{2j-1}\}$ is an ultimately periodic subset of $\mathbb{N}$ (since iterating the word $p_j$ on the finite state set $Q$ is eventually periodic). Moreover, if $I_{\mathbf{s}, j}$ is **infinite**, then the walk from $s_{2j-2}$ reading $p_j^q$ must revisit some state inside a nontrivial SCC, so every letter of $p_j$ lies on a cycle of $G_{\mathcal{M}}$ and hence (by Lemma 4) is a **singleton-class letter** ($|\mathcal{T}_a| = 1$).
- **Common refinement and local window conditions (1) and (3).** Let $L_\pi := \bigcup_{\mathbf{s}} \prod_j I_{\mathbf{s}, j}$ be the finite union over all valid state sequences $\mathbf{s}$. There exist a single threshold $T \ge N_0$ (larger than all preperiods of all $I_{\mathbf{s}, j}$ and at least $N_0$) and a single period $b \ge 1$ (the lcm of all periods of all infinite $I_{\mathbf{s}, j}$) such that every $I_{\mathbf{s}, j}$ is a union of atoms from the finite partition $\mathcal{A}$ of $\mathbb{N}$ consisting of:
  - the singletons $\{0\}, \{1\}, \dots, \{T - 1\}$, and
  - the infinite arithmetic progressions $P_c := \{q \in \mathbb{N} : q \ge T \text{ and } q \equiv c \pmod b\}$ for $0 \le c < b$.

  Hence $L_\pi$ is a **disjoint** union of elementary boxes $\mathbf{E} = E_1 \times \dots \times E_t \in \mathcal{A}^t$. For each elementary box $\mathbf{E} \in \mathcal{A}^t$ contained in $L_\pi$:
  - *Condition (1):* If at least one $E_j$ is infinite ($q_j \ge T \ge N_0$), then $|W_\pi(\mathbf{q})| \ge N_0$ holds for ALL $\mathbf{q} \in \mathbf{E}$. If all $E_j$ are singletons, $\mathbf{E}$ is a single tuple whose length is either $\ge N_0$ (keep) or $< N_0$ (discard).
  - *Condition (3):* We claim that (3a)–(3c) jointly hold for **all** $\mathbf{q} \in \mathbf{E}$ or for **none**!
    - *(3a):* Because the only atom in $\mathcal{A}$ containing $0$ is the singleton $\{0\}$ (every infinite atom has $q_j \ge T \ge N_0 \ge 1$), whether $q_j |p_j| + r_j \ge 1$ holds for every $j$ is constant on $\mathbf{E}$. (Discard $\mathbf{E}$ if (3a) fails; otherwise every $R_j$ is nonempty and $i_{0,j}$ is well-defined for all $\mathbf{q} \in \mathbf{E}$.)
    - *(3b):* For every infinite coordinate $E_\ell = P_c$, the run $R_\ell$ has length $q_\ell |p_\ell| + r_\ell \ge T \ge N_0 > 2P_0 + 1$, so no cyclic window of length $2P_0 + 1$ can traverse completely across $R_\ell$. For any index $i \in R_\ell$ at distance at least $2P_0$ before the end of $R_\ell$, the window $w[i, i + 2P_0]$ lies wholly inside $p_\ell^{q_\ell} \mathrm{pref}(p_\ell, r_\ell)$ and therefore has period $|p_\ell| \le P_0$, so $i \in S(w)$ regardless of $q_\ell \in P_c$. For every remaining index $i$ (in any gap $G_\ell$, any finite singleton run $R_\ell$, or the last $2P_0$ positions of an infinite run $R_\ell$), note that for every $1 \le s \le 2P_0$, the last $s$ letters of $p_\ell^{q_\ell} \mathrm{pref}(p_\ell, r_\ell)$ are $p_\ell[(r_\ell - s + u) \bmod |p_\ell|]$ ($0 \le u < s$, representative in $\{0, \dots, |p_\ell| - 1\}$) and its first $s$ letters are $p_\ell[u \bmod |p_\ell|]$ ($0 \le u < s$), both completely independent of $q_\ell \in P_c$. Hence the exact window string $w[i, i + 2P_0]$ is identical across all $\mathbf{q} \in \mathbf{E}$, so (3b) holds for all $\mathbf{q} \in \mathbf{E}$ or for none.
    - *(3c):* Fix $1 \le j \le t$. If $E_j = P_c$ is infinite, then $|R_j| \ge T \ge N_0 > 2P_0 + 1$, so $w[i_{0,j}, i_{0,j} + 2P_0]$ lies wholly inside $p_j^{q_j} \mathrm{pref}(p_j, r_j)$ starting at offset $0$. Its prefix of length $|p_j|$ is $p_j$, and it has period $|p_j|$; moreover, if it had a strictly smaller period $d < |p_j|$, then since $2P_0 + 1 > |p_j| + d$, Fine–Wilf would give period $g = \gcd(|p_j|, d) < |p_j|$ dividing $|p_j|$, forcing the prefix $p_j$ to have proper period $g$ and contradicting primitivity of $p_j$. Thus (3c) holds at block $j$ for all $q_j \in P_c$. If $E_j = \{c_j\}$ is a finite singleton, then by the same boundary-window independence established in (3b) (no window of length $2P_0 + 1$ crosses any infinite run), the exact string $w[i_{0,j}, i_{0,j} + 2P_0]$ is identical across all $\mathbf{q} \in \mathbf{E}$, so (3c) holds at block $j$ for all $\mathbf{q} \in \mathbf{E}$ or for none.

  Thus $\mathcal{Q}_\pi$ is a finite **disjoint** union of elementary boxes $\mathbf{E} \in \mathcal{A}^t$, which is closed under the action of $H_\pi$ (since $\mathcal{A}$ is the same partition in every coordinate and $\mathcal{Q}_\pi$ is $H_\pi$-invariant!).

Partition the elementary boxes inside $\mathcal{Q}_\pi$ into $H_\pi$-orbits. Take one orbit $\mathcal{O}$ with representative box $\mathbf{E} = E_1 \times \dots \times E_t$, and let $H' \le H_\pi$ be the stabilizer of $\mathbf{E}$. Since $H' \le \mathbb{Z}/t\mathbb{Z}$ is cyclic, let $m := |H'| \ge 1$ and $d := t/m$. Then $H'$ is generated by cyclic shift by $d$ blocks, so the sequence $\bigl((p_j, r_j, g_j, E_j)\bigr)_{j=1}^t$ is periodic with period $d$ (consisting of $m$ identical copies of its first $d$ blocks).

For each $1 \le j \le d$, define the single-block generating function $B_j(x) := Z_j(x) V_j(x)$, where:
- $V_j(x) := \prod_{k=1}^{|v_j|} T_{v_j[k]}(x) \in \mathcal{S}$ (note $v_j$ is nonempty since $g_j \in \Gamma_1^+$, so $V_j(0) = 0$; each $T_a(x) \in \mathcal{S}$ by Lemma 2, and $\mathcal{S}$ is closed under Cauchy product by Lemma 4.7(c));
- If $E_j = \{c_j\}$ is a singleton ($c_j \ge 0$), then $Z_j(x) := \bigl(\prod_{k=1}^{|p_j|} T_{p_j[k]}(x)\bigr)^{c_j}$ (with $Z_j(x) := 1$ if $c_j = 0$). Here $B_j(x) = Z_j(x) V_j(x) \in \mathcal{S}$ (even if some letter of $p_j$ is not a singleton-class letter!).
- If $E_j = P_c = \{q \ge T : q \equiv c \pmod b\}$ is infinite, let $a_j \in [T, T + b - 1]$ be the smallest element of $P_c$ (so $a_j \ge T \ge 1$). As established above, every letter of $p_j$ is a singleton-class letter, so $\mathrm{wt}(p_j) \ge 1$ is constant, and
  $$Z_j(x) := \sum_{q \in P_c} x^{q \, \mathrm{wt}(p_j)} = \frac{x^{a_j \, \mathrm{wt}(p_j)}}{1 - x^{b \, \mathrm{wt}(p_j)}} = x^{a_j \, \mathrm{wt}(p_j) - 1} \cdot \frac{x}{1 - x^{b \, \mathrm{wt}(p_j)}} \in \mathcal{S}.$$
  Hence $B_j(x) = Z_j(x) V_j(x) \in \mathcal{S}$.

Set $A_{\mathcal{O}}(x) := \prod_{j=1}^d B_j(x) \in \mathcal{S}$. Two realizations of boxes in the $H_\pi$-orbit $\mathcal{O}$ yield isomorphic connected unary functions iff (after rotating both into the canonical representative box $\mathbf{E}$, which is unique up to $H'$) they differ by a cyclic shift of blocks in $H' \cong \mathbb{Z}/m\mathbb{Z}$. Notice that for every non-identity element $h \in H'$ of order $s \mid m$ ($s \ge 2$), $h$ permutes the $m$ identical $d$-block segments into $m/s$ orbits of size $s$; a tree realization of $\mathbf{E}$ is fixed by $h$ if and only if all $s$ segments in each orbit choose the exact same block indices $q_j$ and the exact same trees $T \in \mathcal{T}_a$ at corresponding positions, giving generating function $A_{\mathcal{O}}(x^s)^{m/s}$. Since $\mathbb{Z}/m\mathbb{Z}$ has $\varphi(s)$ elements of order $s$, Burnside's lemma yields the exact generating function of connected unary functions belonging to the orbit $\mathcal{O}$:
$$K_{\mathcal{O}}(x) = \frac{1}{m} \sum_{s \mid m} \varphi(s) \, A_{\mathcal{O}}(x^s)^{m/s} \in x \cdot \mathbb{N}[[x]].$$
By Lemma 5, $K_{\mathcal{O}}(x) \in \mathcal{S}$. Summing over the finitely many pattern classes $\pi$ and finitely many $H_\pi$-orbits $\mathcal{O}$ gives $K_B(x) \in \mathcal{S}$ (or $0$ if empty).

### 5.6 Conclusion

Since $\mathcal{U}$ has radius $\rho_{\mathcal{U}} = 1 < \infty$, the class $\mathcal{K}$ is nonempty, so at least one of $K_{\mathrm{short}}(x)$, $K_A(x)$, $K_B(x)$ is nonzero. Since $\mathcal{S}$ is closed under addition (Lemma 4.7(c) of Bell–Burris–Yeats 2012),
$$K(x) = K_{\mathrm{short}}(x) + K_A(x) + K_B(x) \in \mathcal{S}.$$
By Proposition 4.14(c) of Bell–Burris–Yeats (2012), $U(x) = E_{(\ge 1)}(K(x)) \in \mathcal{RT}_1^\star$. Finally, since $\mathcal{U}$ is an adequate class of finite relational structures with radius $\rho_{\mathcal{U}} = 1 > 0$, Compton's Theorem 1.1(b) implies that $\mathcal{U}$ has a monadic second-order $0\text{–}1$ law. $\blacksquare$

---

## Remark (Partial Unary Functions)

If partial unary functions (with finitely many unary predicates) are considered instead of total ones, every connected component is either a connected total unary function (whose total OGF lies in $\mathcal{S}$ by Sections 2–5) or a finite $\Sigma$-colored rooted tree (rooted at the unique element where $f$ is undefined; its OGF lies in $\mathcal{G} \subseteq \mathcal{S}$ by Lemma 2). Summing the two keeps $K(x) \in \mathcal{S}$, so the same positive conclusion holds.

## Scope and Non-Claims

- This proof candidate has **not** been externally peer-reviewed and has **not** been formalized in Lean 4 or any other proof assistant.
- It proves the affirmative answer to the open problem stated on p. 106 of Bell–Burris–Yeats (*DMTCS* **14:1**, 2012) for adequate MSO-classes of finite unlabelled unary functions (with finitely many unary predicates) of radius $1$. It makes no claims for signatures with two or more unary functions, labelled classes, non-MSO classes, or classes of radius strictly less than $1$.
- Computational checks in `verify.py` provide finite sanity verification of the Burnside formulas, Fine–Wilf canonical cyclic decomposition, Cycle-Orbit Closure lemma, cycle-gluing MSO composition, and $E_{(\ge 1)}$ ratio convergence; they do not substitute for the proof above.
