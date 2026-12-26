# Exact Adaptive Quantum Oracle Interrogation on Decision Trees

**Target:** Ashley Montanaro, *Almost all decision trees do not allow significant quantum speed-up*, *Chicago Journal of Theoretical Computer Science* **2012**, Article 8, pp. 1–7 (`doi:10.4086/cjtcs.2012.008`, `arXiv:1209.4781v1`, `zbl:1286.68160`, published 2012-10-31; CC BY 3.0), §3 (*Conclusions*), p. 6:

> *"It is known that, for all boolean functions $f : \{0,1\}^n \to \{0,1\}$, $Q_2(f) \le n/2 + O(\sqrt{n})$ [5]. Could it be the case that all decision trees of depth $d$ can be computed with bounded error using $d/2 + O(\sqrt{d})$ quantum queries?"*

**Answer: YES.** Every decision tree of depth $d \ge 0$ (Boolean or with arbitrary finite output set $\Sigma$, non-redundant or redundant) satisfies
$$Q_\varepsilon(f) \le \min\!\left(d,\ \left\lceil \frac{d}{2} + \frac{1}{2}\sqrt{\frac{d(1-\varepsilon)}{\varepsilon}} \right\rceil\right)$$
for every error bound $\varepsilon \in (0, 1/2)$. In particular, for $\varepsilon = 1/3$,
$$Q_2(f) \le \min\!\left(d,\ \left\lceil \frac{d}{2} + \sqrt{\frac{d}{2}} \right\rceil\right) = \frac{d}{2} + O(\sqrt{d}).$$

In fact, we prove a stronger exact result: for every $d \ge 1$ and every $t \in \{0, 1, \dots, d\}$, an explicit $t$-query real quantum algorithm on a $2^d$-dimensional tree-node space recovers the **entire** active root-to-leaf path $p(x) \in \{0,1\}^d$ with exact probability
$$2^{-d} \sum_{s=0}^{t} \binom{d}{s}$$
on **every** input $x \in \{0,1\}^n$, matching van Dam's (1998, ref. [5] of Montanaro 2012) optimal non-adaptive interrogation probability for $d$ independent bits — even though the tree may depend on up to $2^d - 1$ variables and queries are chosen adaptively along the path.

---

## 1. Model, Padding, and Oracle Implementation

Following Montanaro (2012, §1, p. 2) and Buhrman–de Wolf (2002, ref. [4] of Montanaro 2012), a decision tree $T$ of depth $d$ on variables $x = (x_1, \dots, x_n) \in \{0,1\}^n$ is a full rooted binary tree of depth $d$ in which each internal vertex $v$ is labeled by a variable index $i(v) \in \{1, \dots, n\}$, the edges from $v$ to its left and right children are labeled $0$ and $1$, and each leaf is labeled by an output value in $\{0,1\}$ (or more generally in any finite set $\Sigma$). The bounded-error quantum query complexity $Q_\varepsilon(f)$ is the minimum number of calls to the standard quantum oracle
$$O_x |i, b\rangle = |i, b \oplus x_i\rangle \qquad (i \in \{1, \dots, n\},\ b \in \{0, 1\})$$
required to output $f(x)$ with probability at least $1 - \varepsilon$ on every $x \in \{0,1\}^n$, with $Q_2(f) := Q_{1/3}(f)$. (If $d = 0$ or $n = 0$, $f$ is constant and $Q_\varepsilon(f) = 0$ trivially; assume $d \ge 1$ and $n \ge 1$ below.)

**Padding to a complete binary tree.** If any leaf $\ell$ of $T$ lies at depth $k < d$, replace $\ell$ by a complete binary tree of depth $d - k$ whose internal vertices are all labeled by $i(v) := 1$ and whose $2^{d-k}$ leaves all inherit the label of $\ell$. Call the resulting complete binary tree $T'$. Note that $T'$ may repeat variables along a path or across branches; our construction below does **not** assume non-redundancy.

Identify the internal vertices of $T'$ by binary strings:
$$L_m := \{0, 1\}^m \quad (0 \le m \le d - 1), \qquad V := \bigsqcup_{m=0}^{d-1} L_m, \qquad |V| = 2^d - 1.$$
The root is the empty string $\lambda \in L_0$, and the $0$- and $1$-children of $v \in L_m$ ($m \le d-2$) are $v0, v1 \in L_{m+1}$. For a string $w = (w_0, \dots, w_{m-1}) \in L_m$ and $0 \le a < m$, write $w_{<a} := (w_0, \dots, w_{a-1}) \in L_a$ (with $w_{<0} = \lambda$) and write $v \prec w$ if $v = w_{<b}$ for some $0 \le b < m$. For a leaf path $p = (p_0, \dots, p_{d-1}) \in \{0,1\}^d$, define $p_{<m} := (p_0, \dots, p_{m-1}) \in L_m$ for $0 \le m \le d - 1$. On any input $x \in \{0,1\}^n$, the unique active root-to-leaf path $p(x) \in \{0,1\}^d$ of $T'$ satisfies
$$p(x)_a = x_{i(p(x)_{<a})} \qquad \text{for all } a \in \{0, \dots, d - 1\},$$
and the leaf label at $p(x)$ equals $f(x)$.

**Tree phase oracle (1 query to $O_x$).** Let $\perp$ be a distinguished symbol not in $V$, and let
$$\mathcal{H} := \mathrm{span}\bigl(\{|\perp\rangle\} \cup \{|u\rangle : u \in V\}\bigr) \cong \mathbb{R}^{2^d}$$
with the standard orthonormal basis $\{|\perp\rangle\} \cup \{|u\rangle : u \in V\}$. For any input $x \in \{0,1\}^n$, set $z_u := (-1)^{x_{i(u)}} \in \{-1, +1\}$ for each $u \in V$, and define the real diagonal orthogonal operator $O_x^{\mathrm{tree}}$ on $\mathcal{H}$ by
$$O_x^{\mathrm{tree}} |\perp\rangle := |\perp\rangle, \qquad O_x^{\mathrm{tree}} |u\rangle := z_u |u\rangle \quad (u \in V).$$
To implement $O_x^{\mathrm{tree}}$ using a single query to $O_x$, adjoin the index-and-target register $\mathbb{C}^n \otimes \mathbb{C}^2$ initialized to $|1, +\rangle$, where $|\pm\rangle = \frac{|0\rangle \pm |1\rangle}{\sqrt{2}}$. Define the input-independent unitary $L$ on $\mathcal{H} \otimes \mathbb{C}^n \otimes \mathbb{C}^2$ by setting $L$ to the identity on $|\perp\rangle \otimes \mathbb{C}^n \otimes \mathbb{C}^2$, and on each $|u\rangle \otimes \mathbb{C}^n \otimes \mathbb{C}^2$ ($u \in V$) applying the involution that swaps $|1\rangle \leftrightarrow |i(u)\rangle$ (the identity if $i(u) = 1$) in the index register and applies the Pauli-$Z$ gate ($|+\rangle \leftrightarrow |-\rangle$) in the target register. Then $L^2 = I$, $L$ is unitary, and because $O_x |i, +\rangle = |i, +\rangle$ and $O_x |i, -\rangle = (-1)^{x_i} |i, -\rangle$, we have
$$(L O_x L)\bigl(|\perp\rangle |1, +\rangle\bigr) = |\perp\rangle |1, +\rangle, \qquad (L O_x L)\bigl(|u\rangle |1, +\rangle\bigr) = (-1)^{x_{i(u)}} |u\rangle |1, +\rangle = z_u |u\rangle |1, +\rangle.$$
Thus the ancilla $|1, +\rangle$ is restored unentangled after every call, and $t$ calls to $O_x^{\mathrm{tree}}$ use exactly $t$ queries to $O_x$. (Under the alternative phase-oracle convention $O_x^{\mathrm{ph}} |i\rangle = (-1)^{x_i} |i\rangle$ for $i \in \{0, 1, \dots, n\}$ with fixed $x_0 = 0$, the same reduction holds with a single index ancilla initialized to $|0\rangle$.)

---

## 2. Haar Wavelet Vectors and Path-Character States

For each level $m \in \{0, \dots, d - 1\}$, define the following vectors in $\mathrm{span}(\{|w\rangle : w \in L_m\}) \subset \mathcal{H}$:
- For $v = \perp$:
  $$|h_{\perp, m}\rangle := 2^{-m/2} \sum_{w \in L_m} |w\rangle.$$
- For $b \in \{0, \dots, m - 1\}$ and $v \in L_b$:
  $$|h_{v, m}\rangle := 2^{-(m-b)/2} \sum_{\substack{w \in L_m \\ v \prec w}} (-1)^{w_b} |w\rangle.$$

**Lemma 1 (Orthonormality).** *The collection $\mathcal{B}_{\mathrm{Haar}} := \{|\perp\rangle\} \cup \{|h_{\perp, m}\rangle : 0 \le m \le d - 1\} \cup \{|h_{v, m}\rangle : 0 \le b < m \le d - 1,\ v \in L_b\}$ is an orthonormal basis of $\mathcal{H}$.*

*Proof.* First, the cardinality is $1 + \sum_{m=0}^{d-1} \bigl(1 + \sum_{b=0}^{m-1} 2^b\bigr) = 1 + \sum_{m=0}^{d-1} 2^m = 2^d = \dim(\mathcal{H})$. Vectors belonging to distinct blocks among $\{\perp\}$ and $L_0, \dots, L_{d-1}$ have disjoint supports and are therefore orthogonal. Fix $m \in \{0, \dots, d - 1\}$.
- *Unit norms:* $\langle h_{\perp, m} | h_{\perp, m} \rangle = 2^{-m} |L_m| = 2^{-m} \cdot 2^m = 1$. For $v \in L_b$ ($0 \le b < m$), there are exactly $2^{m-b}$ strings $w \in L_m$ with $v \prec w$ (namely $w = v\sigma$ for $\sigma \in \{0,1\}^{m-b}$), so $\langle h_{v, m} | h_{v, m} \rangle = 2^{-(m-b)} \cdot 2^{m-b} = 1$.
- *Orthogonality with $|h_{\perp, m}\rangle$:* For $v \in L_b$ ($0 \le b < m$),
  $$\langle h_{\perp, m} | h_{v, m} \rangle = 2^{-m + b/2} \sum_{\substack{w \in L_m \\ v \prec w}} (-1)^{w_b} = 0,$$
  because $m - b \ge 1$ implies that the bit $w_b \in \{0, 1\}$ equals $0$ on half of the $2^{m-b}$ extensions $w = v\sigma$ and $1$ on the other half.
- *Orthogonality between $|h_{v, m}\rangle$ and $|h_{v', m}\rangle$ ($v \in L_b$, $v' \in L_{b'}$, $v \neq v'$):* Assume without loss of generality that $b \le b' < m$. If $b = b'$, then distinct strings of the same length share no common extension, so the supports are disjoint and $\langle h_{v, m} | h_{v', m} \rangle = 0$. If $b < b'$ and $v \not\prec v'$, then again no $w \in L_m$ has both $v$ and $v'$ as prefixes, so the inner product is $0$. Finally, if $b < b'$ and $v \prec v'$, then every $w \in L_m$ with $v' \prec w$ also satisfies $v \prec w$ and has constant $w_b = v'_b$; hence
  $$\langle h_{v, m} | h_{v', m} \rangle = 2^{-m + (b+b')/2} (-1)^{v'_b} \sum_{\substack{w \in L_m \\ v' \prec w}} (-1)^{w_{b'}} = 0,$$
  since $m - b' \ge 1$ splits $w_{b'} \in \{0, 1\}$ evenly. $\square$

For each $0 \le b < m \le d - 1$, define the linear transition map $T_{b \to m} : \mathrm{span}(\{|v\rangle : v \in L_b\}) \to \mathrm{span}(\{|w\rangle : w \in L_m\})$ by $T_{b \to m} |v\rangle := |h_{v, m}\rangle$ for all $v \in L_b$.

Now fix an input $x \in \{0,1\}^n$ (with $z_u = (-1)^{x_{i(u)}}$). For every nonempty subset $S \subseteq \{0, \dots, d - 1\}$, letting $m := \max(S)$, define the path-character state
$$|\varphi_S(x)\rangle := 2^{-m/2} \sum_{w \in L_m} \left(\prod_{a \in S \setminus \{m\}} (-1)^{w_a} z_{w_{<a}}\right) z_w \, |w\rangle \in \mathrm{span}(\{|w\rangle : w \in L_m\}),$$
with the standard convention that the empty product equals $1$, so $|\varphi_{\{m\}}(x)\rangle = 2^{-m/2} \sum_{w \in L_m} z_w |w\rangle = O_x^{\mathrm{tree}} |h_{\perp, m}\rangle$.

**Lemma 2 (Recursive generation).** *For every nonempty $S' \subseteq \{0, \dots, d - 1\}$ with $b := \max(S')$ and every $m \in \{b + 1, \dots, d - 1\}$,*
$$O_x^{\mathrm{tree}} T_{b \to m} |\varphi_{S'}(x)\rangle = |\varphi_{S' \cup \{m\}}(x)\rangle.$$

*Proof.* By linearity and the definition of $T_{b \to m}$,
$$T_{b \to m} |\varphi_{S'}(x)\rangle = 2^{-b/2} \sum_{v \in L_b} \left(\prod_{a \in S' \setminus \{b\}} (-1)^{v_a} z_{v_{<a}}\right) z_v \cdot 2^{-(m-b)/2} \sum_{\substack{w \in L_m \\ v \prec w}} (-1)^{w_b} |w\rangle.$$
Each $w \in L_m$ has a unique prefix $v = w_{<b} \in L_b$. For every $a \in S' \setminus \{b\}$ we have $a < b$, so $v_a = w_a$ and $v_{<a} = w_{<a}$, while $z_v = z_{w_{<b}}$. Together with the factor $(-1)^{w_b}$ and $2^{-b/2} \cdot 2^{-(m-b)/2} = 2^{-m/2}$, we obtain
$$T_{b \to m} |\varphi_{S'}(x)\rangle = 2^{-m/2} \sum_{w \in L_m} \left(\prod_{a \in S'} (-1)^{w_a} z_{w_{<a}}\right) |w\rangle.$$
Since $S' = (S' \cup \{m\}) \setminus \{m\}$ and $\max(S' \cup \{m\}) = m$, applying $O_x^{\mathrm{tree}}$ multiplies each $|w\rangle$ by $z_w$ and gives $|\varphi_{S' \cup \{m\}}(x)\rangle$. $\square$

---

## 3. Exact $t$-Query Algorithm and Proof of Main Theorem

Adopt the standard convention that for integers $r \ge 0$ and $q \in \mathbb{Z}$, $\binom{r}{q} := 0$ whenever $q < 0$ or $q > r$, and define the partial binomial sum
$$W(r, q) := \sum_{j=0}^{q} \binom{r}{j} \qquad (r \ge 0,\ q \ge 0).$$
By the hockey-stick identity, for all integers $r \ge 0$ and $q \ge 1$,
$$\sum_{u=0}^{r-1} \binom{u}{q - 1} = \binom{r}{q}.$$
Indeed, if $r < q$ both sides are $0$ (including the empty sum at $r = 0$); if $r \ge q \ge 1$, Pascal's identity gives the telescoping sum $\sum_{u=q-1}^{r-1} \bigl[\binom{u+1}{q} - \binom{u}{q}\bigr] = \binom{r}{q} - \binom{q-1}{q} = \binom{r}{q}$. Substituting $u = d - 1 - m$ yields two immediate identities for any $q \ge 1$:
$$\sum_{m=b+1}^{d-1} \binom{d - 1 - m}{q - 1} = \sum_{u=0}^{d-2-b} \binom{u}{q - 1} = \binom{d - 1 - b}{q} \qquad (0 \le b \le d - 1), \tag{1}$$
$$W(d, q - 1) + \sum_{m=0}^{d-1} \binom{d - 1 - m}{q - 1} = W(d, q - 1) + \binom{d}{q} = W(d, q). \tag{2}$$

**Construction of the input-independent unitaries $U_0, \dots, U_{t-1}$.** Fix $d \ge 1$ and $t \in \{0, 1, \dots, d\}$. For each $k \in \{0, 1, \dots, t - 1\}$, set $q := t - k \in \{1, \dots, t\}$. Define the active vertex set
$$A_0 := \{\perp\}, \qquad A_k := \{\perp\} \cup \bigcup_{b=0}^{d - 1 - q} L_b \quad (1 \le k \le t - 1),$$
where the union is empty if $q = d$. For every $0 \le b \le d - 1 - q$ we have $d - 1 - b \ge q \ge 1$, so $\binom{d-1-b}{q} \ge 1$; also $W(d, q) \ge \binom{d}{0} = 1$. Define vectors $|u_v^{(k)}\rangle \in \mathcal{H}$ for $v \in A_k$ by
$$|u_\perp^{(k)}\rangle := \frac{1}{\sqrt{W(d, q)}} \left(\sqrt{W(d, q - 1)} \, |\perp\rangle + \sum_{m=0}^{d-1} \sqrt{\binom{d - 1 - m}{q - 1}} \, |h_{\perp, m}\rangle\right),$$
$$|u_v^{(k)}\rangle := \frac{1}{\sqrt{\binom{d - 1 - b}{q}}} \sum_{m=b+1}^{d-1} \sqrt{\binom{d - 1 - m}{q - 1}} \, |h_{v, m}\rangle \qquad (v \in L_b,\ 0 \le b \le d - 1 - q,\ k \ge 1).$$
By Lemma 1, the expansions of $|u_v^{(k)}\rangle$ for distinct $v \in A_k$ are supported on pairwise disjoint subsets of the orthonormal basis $\mathcal{B}_{\mathrm{Haar}}$, so $\langle u_v^{(k)} | u_{v'}^{(k)} \rangle = 0$ whenever $v \neq v'$. By (2), $\langle u_\perp^{(k)} | u_\perp^{(k)} \rangle = 1$, and by (1), $\langle u_v^{(k)} | u_v^{(k)} \rangle = 1$ for every $v \in A_k \setminus \{\perp\}$. Since $|A_k| \le 2^d = \dim(\mathcal{H})$, extending the orthonormal set $\{|u_v^{(k)}\rangle : v \in A_k\}$ to an orthonormal basis of $\mathbb{R}^{2^d}$ defines a real orthogonal operator $U_k \in O(2^d)$ (independent of $x$) satisfying $U_k |v\rangle = |u_v^{(k)}\rangle$ for all $v \in A_k$.

**Final measurement basis.** For each path $p \in \{0, 1\}^d$, define
$$|\Phi_p\rangle := 2^{-d/2} |\perp\rangle + \sum_{m=0}^{d-1} 2^{-(d-m)/2} (-1)^{p_m} |p_{<m}\rangle \in \mathcal{H}.$$

**Lemma 3 (Orthonormality of the path basis).** *$\{|\Phi_p\rangle : p \in \{0,1\}^d\}$ is an orthonormal basis of $\mathcal{H}$.*

*Proof.* There are $2^d = \dim(\mathcal{H})$ vectors. For each $p \in \{0,1\}^d$,
$$\langle \Phi_p | \Phi_p \rangle = 2^{-d} + \sum_{m=0}^{d-1} 2^{-(d-m)} = 2^{-d} + (1 - 2^{-d}) = 1.$$
For distinct $p, p' \in \{0,1\}^d$, let $j := \min\{m \in \{0, \dots, d - 1\} : p_m \neq p'_m\}$. Then $p_{<m} = p'_{<m}$ for all $m \le j$, with $p_m = p'_m$ for $m < j$ and $(-1)^{p_j}(-1)^{p'_j} = -1$, whereas $p_{<m} \neq p'_{<m}$ for all $m > j$ because $p$ and $p'$ already differ at position $j$. Hence
$$\langle \Phi_p | \Phi_{p'} \rangle = 2^{-d} + \sum_{m=0}^{j-1} 2^{-(d-m)} - 2^{-(d-j)} = 2^{-(d-j)} - 2^{-(d-j)} = 0. \qquad \square$$

**Theorem 1 (Exact $t$-query path recovery).** *Let $T'$ be any complete binary decision tree of depth $d \ge 1$ on $n \ge 1$ Boolean variables (possibly with repeated variables), and let $t \in \{0, 1, \dots, d\}$. Starting from $|\psi_0\rangle := |\perp\rangle$, applying*
$$|\psi_{k+1}(x)\rangle := O_x^{\mathrm{tree}} U_k |\psi_k(x)\rangle \qquad (k = 0, 1, \dots, t - 1),$$
*and measuring $|\psi_t(x)\rangle$ in the orthonormal basis $\{|\Phi_p\rangle : p \in \{0,1\}^d\}$ uses exactly $t$ queries to $O_x$ and outputs the unique active root-to-leaf path $p(x)$ with exact probability*
$$|\langle \Phi_{p(x)} | \psi_t(x) \rangle|^2 = 2^{-d} \sum_{s=0}^{t} \binom{d}{s}$$
*on every input $x \in \{0,1\}^n$.*

*Proof.* We prove by induction on $k \in \{0, 1, \dots, t\}$ that for every $x \in \{0,1\}^n$,
$$|\psi_k(x)\rangle = \frac{1}{\sqrt{W(d, t)}} \left(\sqrt{W(d, t - k)} \, |\perp\rangle + \sum_{m=0}^{d-1} \sqrt{\binom{d - 1 - m}{t - k}} \sum_{\substack{S \subseteq \{0,\dots,m\} \\ m \in S,\ |S| \le k}} |\varphi_S(x)\rangle\right). \tag{3}$$

*Base case ($k = 0$):* Every set $S$ with $m \in S$ has $|S| \ge 1$, so the inner sum is empty and the right-hand side equals $\frac{\sqrt{W(d,t)}}{\sqrt{W(d,t)}} |\perp\rangle = |\perp\rangle = |\psi_0\rangle$.

*Inductive step ($k \to k + 1$, for $0 \le k \le t - 1$):* Write $q := t - k \ge 1$. Note that $|\psi_k(x)\rangle$ is supported strictly inside $\mathrm{span}(\{|v\rangle : v \in A_k\})$: for $k = 0$ there are no $S$-terms; for $k \ge 1$, a level $b \in \{0, \dots, d - 1\}$ contributes only when $\binom{d-1-b}{q} > 0$, i.e., $b \le d - 1 - q$, so $L_b \subseteq A_k$. Using $U_k |v\rangle = |u_v^{(k)}\rangle$ and rewriting $|h_{v, m}\rangle = T_{b \to m} |v\rangle$ for $v \in L_b$ ($b < m$), the factors $\sqrt{\binom{d-1-b}{q}}$ cancel and give
$$\sqrt{W(d, t)} \, U_k |\psi_k(x)\rangle = \sqrt{W(d, q - 1)} \, |\perp\rangle + \sum_{m=0}^{d-1} \sqrt{\binom{d - 1 - m}{q - 1}} \, |h_{\perp, m}\rangle + \sum_{b=0}^{d-1-q} \sum_{m=b+1}^{d-1} \sqrt{\binom{d - 1 - m}{q - 1}} \sum_{\substack{S' \subseteq \{0,\dots,b\} \\ b \in S',\ |S'| \le k}} T_{b \to m} |\varphi_{S'}(x)\rangle.$$
(When $k = 0$, the inner sum over $S'$ is empty and the triple sum vanishes.) For every $m \in \{0, \dots, d - 1\}$ with $\binom{d-1-m}{q-1} > 0$, we have $d - 1 - m \ge q - 1$, i.e., $m \le d - q$, so **every** $b \in \{0, \dots, m - 1\}$ satisfies $b \le m - 1 \le d - 1 - q$. Exchanging the order of summation over $b$ and $m$ therefore yields
$$\sqrt{W(d, t)} \, U_k |\psi_k(x)\rangle = \sqrt{W(d, q - 1)} \, |\perp\rangle + \sum_{m=0}^{d-1} \sqrt{\binom{d - 1 - m}{q - 1}} \left(|h_{\perp, m}\rangle + \sum_{b=0}^{m-1} \sum_{\substack{S' \subseteq \{0,\dots,b\} \\ b \in S',\ |S'| \le k}} T_{b \to m} |\varphi_{S'}(x)\rangle\right).$$
Applying $O_x^{\mathrm{tree}}$ and using $O_x^{\mathrm{tree}} |\perp\rangle = |\perp\rangle$, $O_x^{\mathrm{tree}} |h_{\perp, m}\rangle = |\varphi_{\{m\}}(x)\rangle$, and Lemma 2 gives
$$\sqrt{W(d, t)} \, |\psi_{k+1}(x)\rangle = \sqrt{W(d, q - 1)} \, |\perp\rangle + \sum_{m=0}^{d-1} \sqrt{\binom{d - 1 - m}{q - 1}} \left(|\varphi_{\{m\}}(x)\rangle + \sum_{b=0}^{m-1} \sum_{\substack{S' \subseteq \{0,\dots,b\} \\ b \in S',\ |S'| \le k}} |\varphi_{S' \cup \{m\}}(x)\rangle\right).$$
Every subset $S \subseteq \{0, \dots, m\}$ with $m \in S$ and $|S| \le k + 1$ is either $\{m\}$ (when $|S| = 1$) or uniquely of the form $S' \cup \{m\}$ with $b = \max(S') \in \{0, \dots, m - 1\}$ and $S' \subseteq \{0, \dots, b\}$, $b \in S'$, $1 \le |S'| \le k$ (when $2 \le |S| \le k + 1$). Since $q - 1 = t - (k + 1)$, this establishes (3) for $k + 1$.

Setting $k = t$ in (3), we have $W(d, 0) = 1$ and $\binom{d-1-m}{0} = 1$ for all $m \in \{0, \dots, d - 1\}$, so
$$|\psi_t(x)\rangle = \frac{1}{\sqrt{W(d, t)}} \left(|\perp\rangle + \sum_{m=0}^{d-1} \sum_{\substack{S \subseteq \{0,\dots,m\} \\ m \in S,\ |S| \le t}} |\varphi_S(x)\rangle\right).$$
Fix any $x \in \{0,1\}^n$ and let $p := p(x) \in \{0,1\}^d$. Since $p_a = x_{i(p_{<a})}$ for every $a \in \{0, \dots, d - 1\}$, we have $z_{p_{<a}} = (-1)^{p_a}$ and hence $(-1)^{p_a} z_{p_{<a}} = 1$ for all $a \in \{0, \dots, d - 1\}$. Therefore, for every $m \in \{0, \dots, d - 1\}$ and every $S \subseteq \{0, \dots, m\}$ with $m \in S$,
$$\langle p_{<m} | \varphi_S(x) \rangle = 2^{-m/2} \left(\prod_{a \in S \setminus \{m\}} (-1)^{p_a} z_{p_{<a}}\right) z_{p_{<m}} = 2^{-m/2} (-1)^{p_m}.$$
Taking the inner product with $|\Phi_p\rangle$ (noting $|\varphi_S(x)\rangle \in \mathrm{span}(\{|w\rangle : w \in L_m\})$ is orthogonal to $|\perp\rangle$ and to $|p_{<m'}\rangle$ for $m' \neq m$), we get
$$\langle \Phi_p | \psi_t(x) \rangle = \frac{1}{\sqrt{W(d, t)}} \left(2^{-d/2} + \sum_{m=0}^{d-1} 2^{-(d-m)/2} (-1)^{p_m} \cdot 2^{-m/2} (-1)^{p_m} \sum_{\substack{S \subseteq \{0,\dots,m\} \\ m \in S,\ |S| \le t}} 1\right).$$
Since $2^{-(d-m)/2} \cdot 2^{-m/2} = 2^{-d/2}$ and $((-1)^{p_m})^2 = 1$, and every nonempty subset $S \subseteq \{0, \dots, d - 1\}$ with $|S| \le t$ has a unique maximum $m = \max(S) \in \{0, \dots, d - 1\}$, the total count is
$$1 + \sum_{m=0}^{d-1} \bigl|\{S \subseteq \{0, \dots, m\} : m \in S,\ |S| \le t\}\bigr| = 1 + \sum_{s=1}^{t} \binom{d}{s} = W(d, t).$$
Thus $\langle \Phi_p | \psi_t(x) \rangle = 2^{-d/2} \sqrt{W(d, t)}$, and squaring yields
$$|\langle \Phi_{p(x)} | \psi_t(x) \rangle|^2 = \frac{W(d, t)}{2^d} = 2^{-d} \sum_{s=0}^{t} \binom{d}{s}. \qquad \square$$

---

## 4. Corollary: $Q_2(f) \le d/2 + O(\sqrt{d})$ (and Tightness of Path Recovery)

**Corollary 1.** *Let $f : \{0,1\}^n \to \Sigma$ be any function (in particular any Boolean function $f : \{0,1\}^n \to \{0,1\}$) computed by a decision tree $T$ of depth $d \ge 0$. Then for every $\varepsilon \in (0, 1/2)$,*
$$Q_\varepsilon(f) \le \min\!\left(d,\ \left\lceil \frac{d}{2} + \frac{1}{2}\sqrt{\frac{d(1 - \varepsilon)}{\varepsilon}} \right\rceil\right).$$
*In particular, setting $\varepsilon = 1/3$ gives*
$$Q_2(f) \le \min\!\left(d,\ \left\lceil \frac{d}{2} + \sqrt{\frac{d}{2}} \right\rceil\right) = \frac{d}{2} + O(\sqrt{d}).$$

*Proof.* If $d = 0$ or $n = 0$, $f$ is constant and $Q_\varepsilon(f) = 0$. Assume $d \ge 1$ and $n \ge 1$, pad $T$ to a complete binary tree $T'$ of depth $d$, and set
$$t := \min\!\left(d,\ \left\lceil \frac{d}{2} + a \right\rceil\right), \qquad a := \frac{1}{2}\sqrt{\frac{d(1 - \varepsilon)}{\varepsilon}} > 0.$$
Run the $t$-query algorithm of Theorem 1 to obtain a path $\hat{p} \in \{0,1\}^d$, and output the label of leaf $\hat{p}$ in $T'$. On every input $x \in \{0,1\}^n$, whenever $\hat{p} = p(x)$ the algorithm outputs $f(x)$, so the success probability is at least $2^{-d} W(d, t) = \Pr[X \le t]$ where $X \sim \mathrm{Bin}(d, 1/2)$.

If $t = d$, then $\Pr[X \le d] = 1 \ge 1 - \varepsilon$. Otherwise $t = \lceil d/2 + a \rceil < d$, so $t - d/2 \ge a$. Using $\mathbb{E}[X - d/2] = 0$, $\mathbb{E}[(X - d/2)^2] = d/4$, and Markov's inequality on the nonnegative random variable $(X - d/2 + c)^2$ with $c := d/(4a) > 0$ (Cantelli's one-sided inequality),
$$\Pr[X > t] \le \Pr[X - d/2 \ge a] \le \Pr[X - d/2 + c \ge a + c] \le \frac{\mathbb{E}[(X - d/2 + c)^2]}{(a + c)^2} = \frac{d/4 + c^2}{(a + c)^2} = \frac{d/4}{d/4 + a^2}.$$
Since $a^2 = \frac{d(1-\varepsilon)}{4\varepsilon}$, we have $\frac{d/4}{d/4 + a^2} = \frac{1}{1 + (1-\varepsilon)/\varepsilon} = \varepsilon$, so $\Pr[X \le t] = 1 - \Pr[X > t] \ge 1 - \varepsilon$. For $\varepsilon = 1/3$, $(1-\varepsilon)/\varepsilon = 2$ and $a = \sqrt{d/2}$. $\square$

*(Remark on exact path-recovery optimality.)* Theorem 1's path-recovery probability $2^{-d} W(d, t)$ is strictly optimal for every $d \ge 1$ and $0 \le t \le d$, both on the level-constant $d$-variable tree and on the complete tree of $2^d - 1$ distinct variables (since restricting the $(2^d - 1)$-variable tree to level-constant inputs $x_u := x_{|u|+1}$ turns any $t$-query algorithm for distinct variables into a $t$-query algorithm for the level-constant $d$-variable tree). Indeed, on the level-constant tree, label every vertex of $L_m$ with $x_{m+1}$ ($m = 0, \dots, d - 1$); then $p(x) = x$ for every $x \in \{0,1\}^d$. Any $t$-query quantum algorithm (with arbitrary workspace and final POVM $\{M_y\}_{y \in \{0,1\}^d}$, $M_y = B_y^\dagger B_y \succeq 0$, $\sum_y M_y = I$) outputs a state $|\psi(x)\rangle = \sum_{|S| \le t} \chi_S(x) |v_S\rangle$ where $\chi_S(x) = \prod_{m \in S} (-1)^{x_{m+1}}$ and $|v_S\rangle$ are independent of $x$ (since each call to $O_x$ multiplies the state by a linear combination of $1$ and $(-1)^{x_i}$, increasing the Fourier degree by at most $1$). By orthogonality of $\{\chi_S\}$, $\sum_{|S|\le t} \|v_S\|^2 = 2^{-d} \sum_x \|\psi(x)\|^2 = 1$. By Cauchy–Schwarz,
$$\min_{x \in \{0,1\}^d} \langle \psi(x) | M_x | \psi(x) \rangle \le 2^{-d} \sum_{y \in \{0,1\}^d} \Bigl\|\sum_{|S|\le t} \chi_S(y) B_y |v_S\rangle\Bigr\|^2 \le 2^{-d} W(d, t) \sum_{|S|\le t} \sum_{y \in \{0,1\}^d} \langle v_S | M_y | v_S \rangle = 2^{-d} W(d, t).$$

*(Note on small $d$ and tighter constants.)* Because $\Pr[X > t] = \Pr[X \ge t + 1]$, one actually achieves error $\le 1/3$ at the smallest integer $t$ with $2^{-d} W(d, t) \ge 2/3$, e.g. $t = 1$ for $d = 2$ ($3/4$), $t = 2$ for $d = 3$ ($7/8$), $t = 2$ for $d = 4$ ($11/16$), and $t = 3$ for $d = 5$ ($13/16$). Moreover, for small error $\varepsilon \to 0$, Hoeffding's inequality replaces the Cantelli additive term by $\sqrt{(d/2)\ln(1/\varepsilon)}$.

---

## 5. Computational Verification

An independent exact-integer script `verify.py` (using only `+`, `-`, `*`, zero floats, zero divisions, zero exponentiation operators, verified by its own AST self-audit) checks:
- **Lemma 1 (Haar orthonormality):** Exact integer Gram orthogonality and norm $2^{m-b}$ for all pairs in $\mathcal{B}_{\mathrm{Haar}}$ for $d = 1, 2, 3, 4, 5$.
- **Identities (1)–(2) and $U_k$ column count:** Exact hockey-stick identities and $|A_k| \le 2^d$ for all $1 \le d \le 8$, $0 \le t \le d$, $0 \le k < t$.
- **Lemma 3 (Path basis orthonormality):** Exact scaled Gram matrix $2^d \langle \Phi_p | \Phi_{p'} \rangle = 2^d \delta_{p, p'}$ for $d = 1, 2, 3, 4, 5$.
- **Theorem 1 (Exact $t$-query state evolution & success probability):** Direct scaled-integer recurrence $s_{k+1}[w] = z_w \bigl(s_k[\perp] + \sum_{b=0}^{m-1} (-1)^{w_b} s_k[w_{<b}]\bigr)$ verifying:
  - exact match against the closed-form path-character sum $\sum_{S \subseteq \{0,\dots,m\},\, m \in S,\, |S| \le k} \prod_{a \in S \setminus \{m\}} (-1)^{w_a} z_{w_{<a}} \cdot z_w$ on all inputs for $d = 1, 2, 3$ and all $t \in \{0, \dots, d\}$, and on deterministic test inputs (all-$0$, all-$1$, alternating, redundant repeated-variable trees, padded non-complete trees, and a deterministic integer LCG vector) for $d = 4$;
  - exact state norm $2^{d-1} W(d, t)$ at every step $k = 0, \dots, t$, and exact measurement probability numerator $2^{d/2} \sqrt{W(d,t)} \langle \Phi_{p(x)} | \psi_t(x) \rangle = W(d, t)$ (so squared overlap equals $W(d,t)/2^d$) on **all** $2, 8, 128$ inputs for $d = 1, 2, 3$ and all $0 \le t \le d$, and on all $7$ deterministic/redundant/padded test inputs for $d = 4, 5, 6$ and all $0 \le t \le d$.
- **Corollary 1 (Binomial tail $\ge 2/3$):** Exact integer verification $3 \cdot W(d, t) \ge 2 \cdot 2^d$ at $t = \min(d, \lceil d/2 + \sqrt{d/2} \rceil)$ for all $1 \le d \le 60$.
- **Auxiliary checks:** Exact Fourier orthogonality $\sum_y c_y c_y^T = 2^d I_W$ and positive-semidefiniteness certificate $Q_y = W I_W - c_y c_y^T$ ($Q_y^T = Q_y$, $Q_y^2 = W Q_y$, $Q_y c_y = 0$, $\mathrm{tr}(Q_y) = W(W-1)$) underlying the Fourier-degree Cauchy–Schwarz optimality bound for all $1 \le d \le 4$ and $0 \le t \le d$, the exact $1$-query Boolean optimum $\frac{1}{2} + \frac{1}{2\sqrt{2}}$ for $P_2 = \mathrm{MUX}$ on all $8$ inputs, and Montanaro's Fact 2.1 recurrence $N_d = N_{d-1}^2 + 1$.

---

## Scope and Non-Claims

- This proof resolves Montanaro's (2012, §3, p. 6) question in the affirmative for **query complexity** $Q_2(f)$ (and $Q_\varepsilon(f)$ for all $\varepsilon \in (0, 1/2)$) of arbitrary decision trees of depth $d$, and establishes exact optimality of the $t$-query path-recovery probability $2^{-d} \sum_{s=0}^t \binom{d}{s}$.
- **No claim is made** regarding: (a) gate/time complexity or circuit depth of implementing the input-independent unitaries $U_k$ and the measurement basis $\{|\Phi_p\rangle\}$ (in general they act on a $2^d$-dimensional space, corresponding to $\mathrm{poly}(2^d)$ gates, or $d$ qubits); (b) whether the additive $O(\sqrt{d})$ term in $Q_2(f)$ for **Boolean** output $f$ (as opposed to full path recovery $p(x)$) can be tightened to $o(\sqrt{d})$ (e.g., $\Theta(d^{1/3})$ or $O(1)$); or (c) improving the lower bound in Montanaro's Theorem 1 beyond $\Omega(d)$ for almost all random decision trees.
- This proof has **not been externally peer-reviewed** and has **not been formalized in Lean 4**.
