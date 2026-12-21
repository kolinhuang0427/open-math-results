# Complete Settlement of `qlms-0909.1428-1qfac-classical-states`

This proof completely settles:

1. **Qiu–Li–Mateus–Sernadas** (`arXiv:0909.1428v5`, *JCSS* 81(2):359–375, 2015, `doi:10.1016/j.jcss.2014.06.008`), **§6 Open Problem 1** (`main.tex` L1518):
   > *State complexity of 1QFAC: For any given regular language $L$, if the minimal number of states of the DFA accepting $L$ is $n$, then for any $n_1 < n$, whether or not there exists a 1QFAC accepting $L$ with $n_1$ classical states and some quantum basis states?*
2. **Xiao–Qiu** (`arXiv:2112.03746v2`, *JCSS* 154:103659, Dec. 2025, `doi:10.1016/j.jcss.2025.103659`), **§6 Open Problem 1** (`IC-1QFAC.tex` L618):
   > *We have given a lower bound of the classical state number of 1QFAC for recognizing any given regular language, but this bound is still not tight if the given language is infinite language, so a natural problem is what is the tight lower bound if the given language is infinite?*

---

## 0. Preliminaries and Model Definition

From `0909.1428/main.tex` Definition 1 (L486–516), Remark 2 (L543–549), and the acceptance convention (L284):

- A **1QFAC** language acceptor over finite input alphabet $\Sigma$ is a tuple
  $$\mathcal{A} = (S, Q_{\mathrm{qm}}, \Sigma, \{a, r\}, s_0, |\psi_0\rangle, \delta, \mathbb{U}, \mathcal{M})$$
  where $S$ is a finite set of classical states, $Q_{\mathrm{qm}}$ is a finite quantum basis (dimension $d := |Q_{\mathrm{qm}}| \ge 1$), $s_0 \in S$, $|\psi_0\rangle \in \mathcal{H}(Q_{\mathrm{qm}})$ is a unit vector, $\delta : S \times \Sigma \to S$ is a total transition map (extended to $\delta^* : S \times \Sigma^* \to S$), $\mathbb{U} = \{U_{s,\sigma}\}_{s \in S, \sigma \in \Sigma}$ are unitary operators on $\mathcal{H}(Q_{\mathrm{qm}})$, and $\mathcal{M} = \{\{P_{s,a}, P_{s,r}\}\}_{s \in S}$ assigns an orthogonal projective measurement to each $s \in S$ ($P_{s,a} + P_{s,r} = I$, $P_{s,a} P_{s,r} = O$, $P_{s,a}^2 = P_{s,a} = P_{s,a}^\dagger$).
  *(Note: if a general finite output alphabet $\Gamma$ is used with a designated accepting outcome $a \in \Gamma$, the operator $P_{s,a}$ is still an orthogonal projector with $\|P_{s,a}\|_{\mathrm{op}} \le 1$, so the necessity direction below holds verbatim; our sufficiency construction uses $\Gamma = \{a, r\}$.)*
- For any $s \in S$ and $w = \sigma_1 \cdots \sigma_\ell \in \Sigma^*$, define the unitary product
  $$U(s, \epsilon) := I, \qquad U(s, \sigma_1 \cdots \sigma_\ell) := U_{\delta^*(s, \sigma_1 \cdots \sigma_{\ell-1}), \sigma_\ell} \cdots U_{\delta^*(s, \sigma_1), \sigma_2} U_{s, \sigma_1}.$$
  After reading $x \in \Sigma^*$, the classical state is $s_x := \delta^*(s_0, x)$, the quantum state is $|\psi_x\rangle := U(s_0, x)|\psi_0\rangle$ (a unit vector), and the acceptance probability is
  $$p_{\mathcal{A}}(x, a) := \|P_{s_x, a} |\psi_x\rangle\|^2 \in [0, 1].$$
  By induction on $|w|$, for all $z, w \in \Sigma^*$, $\delta^*(s_0, zw) = \delta^*(s_z, w)$ and $|\psi_{zw}\rangle = U(s_z, w)|\psi_z\rangle$.
- $\mathcal{A}$ accepts $L \subseteq \Sigma^*$ with **bounded error** (isolated cutpoint) if there exist $\lambda \in \mathbb{R}$ (in `0909.1428` L284, $\lambda > 0$; in `2112.03746`, $\lambda \in (0, 1)$) and $\varepsilon > 0$ such that
  $$x \in L \implies p_{\mathcal{A}}(x, a) \ge \lambda + \varepsilon, \qquad x \notin L \implies p_{\mathcal{A}}(x, a) \le \lambda - \varepsilon.$$
  $\mathcal{A}$ accepts $L$ **exactly** (error $0$) if $x \in L \implies p_{\mathcal{A}}(x, a) = 1$ and $x \notin L \implies p_{\mathcal{A}}(x, a) = 0$ (which is bounded-error for any $\lambda \in (0, 1)$ and $\varepsilon = \min(\lambda, 1 - \lambda) > 0$, in particular $\lambda = \varepsilon = 1/2$).
- Let $\mathcal{M}_L = (Q, \Sigma, q_0, \delta_L, F)$ denote the **minimal complete DFA** recognizing a regular language $L \subseteq \Sigma^*$, with $n := |Q| \ge 1$. Two strings $x, x' \in \Sigma^*$ are Myhill–Nerode equivalent ($x \equiv_L x'$, i.e., $\forall y \in \Sigma^*,\ xy \in L \iff x'y \in L$) if and only if $\delta_L^*(q_0, x) = \delta_L^*(q_0, x')$.
- For any complete deterministic semi-automaton $\mathcal{D} = (S, \Sigma, s_0, \delta)$ and any state $s \in S$, define the **co-reachable DFA state set** at $s$ by
  $$Q_s := \{\delta_L^*(q_0, x) : x \in \Sigma^*,\ \delta^*(s_0, x) = s\} \subseteq Q.$$
  Note that $s \in S$ is reachable from $s_0$ in $\mathcal{D}$ iff $Q_s \neq \emptyset$. For every transition $s \xrightarrow{\sigma} s'$, we have $\delta_L(Q_s, \sigma) \subseteq Q_{s'}$.
- An edge $s \xrightarrow{\sigma} s'$ of $\mathcal{D}$ is called a **reachable intra-SCC edge** if $s$ is reachable from $s_0$ and $s, s'$ lie in the same strongly connected component (SCC) of $\mathcal{D}$ (equivalently, $s$ is reachable from $s_0$ and there exists $v \in \Sigma^*$ such that $\delta^*(s', v) = s$; self-loops $s \xrightarrow{\sigma} s$ are intra-SCC edges).
- Define the **minimum classical state complexity** $c_{\min}(L)$ as the least integer $k \ge 1$ such that some bounded-error `1QFAC` with $k$ classical states (and some finite quantum basis) accepts $L$. (Since $\mathcal{M}_L$ itself yields a `0`-error `1QFAC` with $n$ classical states and $d = 1$ basis state, $1 \le c_{\min}(L) \le n$ always.)

---

## 1. Theorem 2 — Exact Characterization, Zero-Error Collapse, and Tight Bound

*(We prove the full characterization first so that Theorem 1 and Corollaries 3–4 follow directly.)*

**Theorem 2.** Let $L \subseteq \Sigma^*$ be a regular language with minimal complete DFA $\mathcal{M}_L = (Q, \Sigma, q_0, \delta_L, F)$ ($n := |Q| \ge 1$), and let $k \ge 1$ be an integer. The following four statements are equivalent:

- **(a)** There exists a bounded-error `1QFAC` with $k$ classical states (and some finite quantum basis) accepting $L$ (with cutpoint $\lambda \in \mathbb{R}$ and isolation margin $\varepsilon > 0$; equivalently, with $\lambda \in (0, 1)$ and $\varepsilon > 0$).
- **(b)** There exists an **exact** (error $0$) `1QFAC` with $k$ classical states and at most $n(n+1)^{r-1}$ quantum basis states accepting $L$, where $r \in \{1, \dots, k\}$ is the number of reachable SCCs of the witness semi-automaton in (d) (in particular, at most $n(n+1)^{k-1}$ basis states, and exactly $n$ basis states when $r = 1$).
- **(c)** There exists a complete deterministic semi-automaton $\mathcal{D} = (S, \Sigma, s_0, \delta)$ with $|S| = k$ that is **loop-injective for $L$**: for every reachable $s \in S$ and every loop word $u \in \Sigma^*$ with $\delta^*(s, u) = s$, the map $\delta_L^*(\cdot, u)$ is injective on $Q_s$ (and hence a bijection $Q_s \to Q_s$).
- **(d)** There exists a complete deterministic semi-automaton $\mathcal{D} = (S, \Sigma, s_0, \delta)$ with $|S| = k$ such that for every reachable intra-SCC edge $s \xrightarrow{\sigma} s'$ of $\mathcal{D}$, the map $\delta_L(\cdot, \sigma)$ is injective on $Q_s$ (and hence a bijection $Q_s \to Q_{s'}$).

Consequently:
1. **Exact tight bound for all regular languages (finite and infinite):**
   $$c_{\min}(L) = \min\bigl\{|S| : \mathcal{D} = (S, \Sigma, s_0, \delta) \text{ satisfies (d) for } \mathcal{M}_L\bigr\}.$$
2. **Exactness collapse:** Every bounded-error `1QFAC` accepting $L$ with $k$ classical states can be replaced by an **exact `0`-error** `1QFAC` accepting $L$ with the **same** $k$ classical states (at the cost of enlarging the finite quantum basis to at most $n(n+1)^{r-1}$).
3. **$\mathsf{NP}$ decidability:** Given any complete DFA $\mathcal{M}$ recognizing $L$ and an integer $k \ge 1$, deciding whether $c_{\min}(L) \le k$ lies in $\mathsf{NP}$.

### Proof

**(b) $\Rightarrow$ (a).** Immediate: an exact `0`-error `1QFAC` accepts $L$ with bounded error using $\lambda = 1/2$ and $\varepsilon = 1/2$ (both $> 0$, with $\lambda \in (0, 1)$).

**(a) $\Rightarrow$ (c).** Let $\mathcal{A} = (S, Q_{\mathrm{qm}}, \Sigma, \Gamma, s_0, |\psi_0\rangle, \delta, \mathbb{U}, \mathcal{M})$ accept $L$ with $|S| = k$, $d := |Q_{\mathrm{qm}}| \ge 1$, cutpoint $\lambda \in \mathbb{R}$, and isolation margin $\varepsilon > 0$. We show that $\mathcal{D} := (S, \Sigma, s_0, \delta)$ is loop-injective for $L$.

First, we prove by elementary pigeonhole that for any unitary operator $V$ on $\mathbb{C}^d$ and any $\eta > 0$, there exists an integer $m \ge 1$ such that $\|V^m - I\|_{\mathrm{op}} < \eta$, where $\|A\|_{\mathrm{op}} := \sup_{\||\phi\rangle\| = 1} \|A|\phi\rangle\|$. By the spectral theorem for unitary matrices, $V = W \operatorname{diag}(e^{i\theta_1}, \dots, e^{i\theta_d}) W^\dagger$ for some unitary $W$ and real angles $\theta_1, \dots, \theta_d \in \mathbb{R}$, so $\|V^m - I\|_{\mathrm{op}} = \max_{1 \le j \le d} |e^{im\theta_j} - 1|$ for every integer $m$. Choose an integer $N > 2\pi / \eta$ ($N \ge 1$), and partition $[0, 1)^d$ into $N^d$ half-open axis-aligned cubes of side length $1/N$. Consider the $N^d + 1$ points
$$v_t := \bigl(\{t\theta_1 / (2\pi)\}, \dots, \{t\theta_d / (2\pi)\}\bigr) \in [0, 1)^d, \qquad t = 0, 1, \dots, N^d,$$
where $\{x\} := x - \lfloor x \rfloor \in [0, 1)$. By the pigeonhole principle, there exist $0 \le t_1 < t_2 \le N^d$ such that $v_{t_1}$ and $v_{t_2}$ lie in the same cube. Set $m := t_2 - t_1 \ge 1$. For each $j \in \{1, \dots, d\}$, since $|\{t_2\theta_j/(2\pi)\} - \{t_1\theta_j/(2\pi)\}| < 1/N$, there exists $c_j \in \mathbb{Z}$ with $|m\theta_j - 2\pi c_j| < 2\pi / N < \eta$. Using $|e^{i\alpha} - 1| = 2|\sin(\alpha/2)| \le |\alpha|$ for all $\alpha \in \mathbb{R}$, we get
$$|e^{im\theta_j} - 1| = |e^{i(m\theta_j - 2\pi c_j)} - 1| \le |m\theta_j - 2\pi c_j| < \eta$$
for every $j$, hence $\|V^m - I\|_{\mathrm{op}} < \eta$.

Now let $s \in S$ be reachable and let $u \in \Sigma^*$ satisfy $\delta^*(s, u) = s$. Apply the claim to $V := U(s, u)$ and $\eta := \varepsilon$ to obtain $m \ge 1$ with $\|V^m - I\|_{\mathrm{op}} < \varepsilon$. By induction on $m$, $\delta^*(s, u^m) = s$ and $U(s, u^m) = V^m$. For any string $z \in \Sigma^*$ with $\delta^*(s_0, z) = s$ and any suffix $y \in \Sigma^*$, setting $t := \delta^*(s, y)$, we have $\delta^*(s_0, z u^m y) = t = \delta^*(s_0, z y)$, $|\psi_{z u^m y}\rangle = U(s, y) V^m |\psi_z\rangle$, and $|\psi_{z y}\rangle = U(s, y) |\psi_z\rangle$. Since both vectors are unit vectors, $P_{t,a}$ is an orthogonal projector ($\|P_{t,a}\|_{\mathrm{op}} \le 1$), and $U(s, y)$ is unitary:
$$\begin{aligned}
\bigl|p_{\mathcal{A}}(z u^m y, a) - p_{\mathcal{A}}(z y, a)\bigr|
&= \bigl|\|P_{t,a}|\psi_{z u^m y}\rangle\| - \|P_{t,a}|\psi_{z y}\rangle\|\bigr| \cdot \bigl(\|P_{t,a}|\psi_{z u^m y}\rangle\| + \|P_{t,a}|\psi_{z y}\rangle\|\bigr) \\
&\le 2 \|P_{t,a}(|\psi_{z u^m y}\rangle - |\psi_{z y}\rangle)\| \\
&\le 2 \|U(s, y)(V^m - I)|\psi_z\rangle\| = 2 \|(V^m - I)|\psi_z\rangle\| \le 2 \|V^m - I\|_{\mathrm{op}} < 2\varepsilon.
\end{aligned}$$
Because any accepting string has probability $\ge \lambda + \varepsilon$ and any rejecting string has probability $\le \lambda - \varepsilon$ (a gap of $2\varepsilon$), it is impossible for one of $z u^m y, z y$ to lie in $L$ and the other not to lie in $L$. Thus $z y \in L \iff z u^m y \in L$ for all $y \in \Sigma^*$.

Finally, let $q, q' \in Q_s$ satisfy $\delta_L^*(q, u) = \delta_L^*(q', u)$. Pick $x, x' \in \Sigma^*$ with $\delta^*(s_0, x) = \delta^*(s_0, x') = s$, $\delta_L^*(q_0, x) = q$, and $\delta_L^*(q_0, x') = q'$. Then $\delta_L^*(q_0, x u) = \delta_L^*(q, u) = \delta_L^*(q', u) = \delta_L^*(q_0, x' u)$. Since $m - 1 \ge 0$, applying $u^{m-1}$ yields $\delta_L^*(q_0, x u^m) = \delta_L^*(q_0, x' u^m)$, so $x u^m y \in L \iff x' u^m y \in L$ for all $y \in \Sigma^*$. Combining with the equivalence above (for $z = x$ and $z = x'$) gives
$$x y \in L \iff x u^m y \in L \iff x' u^m y \in L \iff x' y \in L \qquad \forall y \in \Sigma^*.$$
Hence $x \equiv_L x'$. By minimality of $\mathcal{M}_L$, $q = \delta_L^*(q_0, x) = \delta_L^*(q_0, x') = q'$. Therefore $\delta_L^*(\cdot, u)$ is injective on $Q_s$. Moreover, since $\delta^*(s, u) = s$, we have $\delta_L^*(Q_s, u) \subseteq Q_s$; as $Q_s$ is finite, any injective map $Q_s \to Q_s$ is a bijection.

**(c) $\Rightarrow$ (d).** Let $s \xrightarrow{\sigma} s'$ be any reachable intra-SCC edge of $\mathcal{D}$. Since $s$ and $s'$ belong to the same SCC, there exists $v \in \Sigma^*$ with $\delta^*(s', v) = s$. Then $u := \sigma v$ satisfies $\delta^*(s, u) = s$. By (c), $\delta_L^*(\cdot, \sigma v) = \delta_L^*(\cdot, v) \circ \delta_L(\cdot, \sigma)$ is injective on $Q_s$, so its first factor $\delta_L(\cdot, \sigma)$ must also be injective on $Q_s$. Since $\delta_L(Q_s, \sigma) \subseteq Q_{s'}$, this gives $|Q_s| \le |Q_{s'}|$. Symmetrically, walking along any path from $s'$ back to $s$ stays within the same SCC, so applying the same injectivity along each edge yields $|Q_{s'}| \le |Q_s|$. Hence $|Q_s| = |Q_{s'}|$ and $\delta_L(\cdot, \sigma) : Q_s \to Q_{s'}$ is a bijection.

**(d) $\Rightarrow$ (c).** Let $s \in S$ be reachable and let $u = \sigma_1 \cdots \sigma_\ell \in \Sigma^*$ satisfy $\delta^*(s, u) = s$. If $\ell = 0$, $\delta_L^*(\cdot, \epsilon) = \mathrm{id}_{Q_s}$ is injective. If $\ell \ge 1$, put $s^{(0)} := s$ and $s^{(t)} := \delta(s^{(t-1)}, \sigma_t)$ for $1 \le t \le \ell$, so $s^{(\ell)} = s$. Each $s^{(t)}$ is reachable from $s_0$ (via $s$) and mutually reachable with $s$ (forward via $\sigma_1 \cdots \sigma_t$, backward via $\sigma_{t+1} \cdots \sigma_\ell$), so every edge $s^{(t-1)} \xrightarrow{\sigma_t} s^{(t)}$ is a reachable intra-SCC edge. For every $q \in Q_s$, induction on $t$ gives $\delta_L^*(q, \sigma_1 \cdots \sigma_t) \in Q_{s^{(t)}}$. Since each map $\delta_L(\cdot, \sigma_t) : Q_{s^{(t-1)}} \to Q_{s^{(t)}}$ is injective by (d), their composition $\delta_L^*(\cdot, u)$ is injective on $Q_s$ (and hence a bijection $Q_s \to Q_s$).

**(d) $\Rightarrow$ (b).** Let $\mathcal{D} = (S, \Sigma, s_0, \delta)$ with $|S| = k$ satisfy (d). Consider the reachable subgraph of $\mathcal{D}$ from $s_0$, and let $C_1, \dots, C_r$ ($1 \le r \le k$) be its SCCs in a topological ordering: every reachable edge $s \xrightarrow{\sigma} s'$ with $s \in C_i, s' \in C_j$ satisfies $i \le j$. Since every SCC is reachable from $s_0$, the initial state satisfies $s_0 \in C_1$.

Introduce a fresh symbol $\bot \notin Q$ and define the quantum basis set
$$B := Q \times (Q \cup \{\bot\})^{r-1},$$
so $|B| = n(n+1)^{r-1} \le n(n+1)^{k-1}$ (when $r = 1$, $(Q \cup \{\bot\})^0$ is a singleton, so $B$ identifies with $Q$ and $|B| = n$). Write basis states as $|q, h_2, \dots, h_r\rangle$ with $q \in Q$ and $h_j \in Q \cup \{\bot\}$. Define a `1QFAC` $\mathcal{A} = (S, B, \Sigma, \{a, r\}, s_0, |\psi_0\rangle, \delta, \mathbb{U}, \mathcal{M})$ as follows:

- Initial quantum state: $|\psi_0\rangle := |q_0, \bot, \dots, \bot\rangle$.
- Unitary transitions $U_{s,\sigma}$ (in fact, every $U_{s,\sigma}$ is a permutation matrix on $B$):
  1. *Unreachable $s \in S$:* $U_{s,\sigma} := I$.
  2. *Reachable intra-SCC edge $s \xrightarrow{\sigma} s'$ ($s, s' \in C_i$):* By (d) (and the mutual-reachability size argument in (c) $\Rightarrow$ (d)), $\delta_L(\cdot, \sigma) : Q_s \to Q_{s'}$ is a bijection between subsets of the finite set $Q$ of equal cardinality, so $|Q \setminus Q_s| = |Q \setminus Q_{s'}|$. Choose any permutation $\pi_{s,\sigma} \in \mathrm{Sym}(Q)$ extending $\delta_L(\cdot, \sigma)|_{Q_s}$, and define $U_{s,\sigma}$ on basis vectors by
     $$U_{s,\sigma}|q, h_2, \dots, h_r\rangle := |\pi_{s,\sigma}(q), h_2, \dots, h_r\rangle.$$
  3. *Reachable cross-SCC edge $s \xrightarrow{\sigma} s'$ ($s \in C_i, s' \in C_j$ with $1 \le i < j \le r$):* Define a permutation (in fact, an involution) $\Pi_{s,\sigma}$ of $Q \times (Q \cup \{\bot\})$ as follows. The sets $A := Q \times \{\bot\}$, $D := \{(\delta_L(q, \sigma), q) : q \in Q\} \subseteq Q \times Q$, and $E := (Q \times Q) \setminus D$ partition $Q \times (Q \cup \{\bot\})$ (since $\bot \notin Q$), and the map $q \mapsto (\delta_L(q, \sigma), q)$ is a bijection $A \to D$ (with inverse $(q', q) \mapsto (q, \bot)$). Set
     $$\Pi_{s,\sigma}(q, \bot) := (\delta_L(q, \sigma), q), \qquad \Pi_{s,\sigma}(\delta_L(q, \sigma), q) := (q, \bot), \qquad \Pi_{s,\sigma}(q', q) := (q', q) \text{ for } (q', q) \in E.$$
     Then $\Pi_{s,\sigma}^2 = \mathrm{id}$, so $\Pi_{s,\sigma}$ is a bijection (hence unitary). Define $U_{s,\sigma}$ to apply $\Pi_{s,\sigma}$ to coordinates $(q, h_j)$ and act as the identity on all other coordinates $h_\ell$ ($\ell \neq j$).
- Projective measurements: for every $s \in S$, set
  $$P_{s,a} := \left(\sum_{q \in F} |q\rangle\langle q|\right) \otimes I_{(Q \cup \{\bot\})^{r-1}}, \qquad P_{s,r} := I - P_{s,a}.$$
  Clearly $P_{s,a}^2 = P_{s,a} = P_{s,a}^\dagger$, $P_{s,r}^2 = P_{s,r} = P_{s,r}^\dagger$, $P_{s,a} + P_{s,r} = I$, and $P_{s,a} P_{s,r} = O$.

*Correctness invariant.* We prove by induction on $|x|$ that after reading any $x \in \Sigma^*$, writing $s = \delta^*(s_0, x) \in C_i$, the quantum state $|\psi_x\rangle$ is a basis vector $|q, h_2, \dots, h_r\rangle$ satisfying:
1. $q = \delta_L^*(q_0, x) \in Q_s$; and
2. $h_\ell = \bot$ for all $\ell \in \{i + 1, \dots, r\}$.

- *Base case ($x = \epsilon$):* $s = s_0 \in C_1$ and $|\psi_\epsilon\rangle = |q_0, \bot, \dots, \bot\rangle$, so $q = q_0 = \delta_L^*(q_0, \epsilon) \in Q_{s_0}$ and $h_\ell = \bot$ for all $\ell \ge 2$.
- *Inductive step ($x \sigma$, $\sigma \in \Sigma$):* Assume the invariant holds for $x$ with $s = \delta^*(s_0, x) \in C_i$ and $|\psi_x\rangle = |q, h_2, \dots, h_r\rangle$. Let $s' = \delta(s, \sigma) \in C_j$ ($i \le j$).
  - If $j = i$ (intra-SCC): since $q \in Q_s$, $\pi_{s,\sigma}(q) = \delta_L(q, \sigma) = \delta_L^*(q_0, x\sigma) \in Q_{s'}$, and all $h_\ell$ are unchanged, so $h_\ell = \bot$ for all $\ell > i = j$.
  - If $j > i$ (cross-SCC): by inductive hypothesis (2), $h_j = \bot$ prior to reading $\sigma$. Hence $\Pi_{s,\sigma}(q, h_j) = \Pi_{s,\sigma}(q, \bot) = (\delta_L(q, \sigma), q)$, so the new main coordinate is $\delta_L(q, \sigma) = \delta_L^*(q_0, x\sigma) \in Q_{s'}$, and for every $\ell > j$, since $\ell \neq j$ and $\ell > j > i$, $h_\ell$ is untouched and remains $\bot$.

Therefore, for every $x \in \Sigma^*$,
$$p_{\mathcal{A}}(x, a) = \|P_{s_x, a} |\psi_x\rangle\|^2 = \begin{cases} 1 & \text{if } \delta_L^*(q_0, x) \in F \text{ (i.e., } x \in L\text{)}, \\ 0 & \text{if } \delta_L^*(q_0, x) \notin F \text{ (i.e., } x \notin L\text{)}. \end{cases}$$
Thus $\mathcal{A}$ accepts $L$ exactly (error $0$) with $k$ classical states and $n(n+1)^{r-1}$ quantum basis states.

**$\mathsf{NP}$ decidability.** Given any complete DFA $\mathcal{M}$ recognizing $L$ and an integer $k \ge 1$: first minimize $\mathcal{M}$ to $\mathcal{M}_L$ ($n = |Q|$ states) in $O(|\mathcal{M}|\,|\Sigma|\log|\mathcal{M}|)$ time via Hopcroft's algorithm. If $k \ge n$, accept immediately (taking $\mathcal{D} = (Q, \Sigma, q_0, \delta_L)$ satisfies (d) since $|Q_q| = 1$ for all $q \in Q$). Otherwise $1 \le k < n$; nondeterministically guess a transition table $\delta : \{0, \dots, k-1\} \times \Sigma \to \{0, \dots, k-1\}$ (with $s_0 = 0$), which has size $O(k |\Sigma| \log k) = O(n |\Sigma| \log n)$ bits. In deterministic polynomial time:
1. Find the reachable states $R \subseteq \{0, \dots, k-1\}$ and the SCCs of the induced digraph on $R$ via Tarjan's/Kosaraju's algorithm ($O(k |\Sigma|)$ time), identifying all reachable intra-SCC edges $(s, \sigma, s')$.
2. Compute every $Q_s$ ($s \in R$) exactly via BFS from $(0, q_0)$ in the product automaton $\mathcal{D} \times \mathcal{M}_L$ ($O(k n |\Sigma|) = O(n^2 |\Sigma|)$ time), since $q \in Q_s \iff (s, q)$ is reachable from $(0, q_0)$.
3. For each reachable intra-SCC edge $(s, \sigma, s')$, check $|\{\delta_L(q, \sigma) : q \in Q_s\}| = |Q_s|$ ($O(k n |\Sigma|)$ time total).

Total verification time is $O(n^2 |\Sigma|)$, proving membership in $\mathsf{NP}$. $\square$

*(Remark 1: The $k = 1$ special case — `MO-1QFA` accepting exactly the group languages, i.e., permutation DFAs, with `0`-error collapse — is classical via Brodsky–Pippenger (2002), `quant-ph/9903014`, *SIAM J. Comput.* 31(5):1456–1478. Note also that our self-contained Dirichlet pigeonhole lemma plays the same role as `2112.03746` Lemma `\ref{approximation_of_U}`, here strengthened to operator-norm proximity $\|V^m - I\|_{\mathrm{op}} < \varepsilon$ uniformly over all $|\psi_z\rangle$. Whether deciding $c_{\min}(L) \le k$ is in $\mathsf{P}$ or is $\mathsf{NP}$-complete remains an interesting follow-up question.)*

---

## 2. Theorem 1 — Direct `NO` to `0909.1428` Open Problem 1 (Universal Form)

*(Prior-art attribution: This universal-`NO` finite-language case was already proved by Xiao & Qiu, `arXiv:2112.03746v2` / *JCSS* 154:103659, 2025, Corollary following Theorem `\ref{finite_RL}`, `IC-1QFAC.tex` L392–394, showing $c_{\min}(L) = n$ for every finite regular language with $|\Sigma| = 1$ or $|L| = 1$. We include Theorem 1 as an immediate self-contained corollary of Theorem 2 for completeness; our **new** results settling both the full instance-by-instance `0909.1428` OP1 and `2112.03746` OP1 are Theorem 2, Corollary 4, and Proposition 5.)*

**Theorem 1.** For every integer $n \ge 2$ and every integer $1 \le n_1 < n$, the unary regular language $L_n := \{a^{n-2}\}$ over $\Sigma = \{a\}$ has minimal complete DFA size exactly $n$, yet no bounded-error `1QFAC` with $n_1$ classical states (and any finite number of quantum basis states) accepts $L_n$.

### Proof

The complete DFA $\mathcal{M}_n = (\{q_0, \dots, q_{n-1}\}, \{a\}, q_0, \delta_L, \{q_{n-2}\})$ with $\delta_L(q_i, a) = q_{i+1}$ for $0 \le i \le n - 2$ and $\delta_L(q_{n-1}, a) = q_{n-1}$ clearly accepts $L_n$. Every state $q_i = \delta_L^*(q_0, a^i)$ is reachable. For any $0 \le i < j \le n - 1$, we have $i \le n - 2$, so reading $a^{n-2-i}$ maps $q_i \mapsto q_{n-2} \in F$ while mapping $q_j \mapsto q_{\min(n-2+j-i, n-1)} = q_{n-1} \notin F$. Hence all $n$ states are pairwise distinguishable, so the minimal complete DFA size of $L_n$ is exactly $n$.

Suppose for contradiction that a bounded-error `1QFAC` with $n_1 < n$ classical states accepts $L_n$. By Theorem 2 `(a) => (c)`, there exists a complete deterministic semi-automaton $\mathcal{D} = (S, \{a\}, s_0, \delta)$ with $|S| = n_1 < n$ that is loop-injective for $L_n$. Consider the $n$ states $s_t := \delta^*(s_0, a^t)$ for $t = 0, 1, \dots, n - 1$. By the pigeonhole principle, there exist $0 \le i < j \le n - 1$ with $s_i = s_j$. Put $s := s_i$ and $u := a^{j-i}$ ($j - i \ge 1$), so $\delta^*(s, u) = s$. Since $i < j \le n - 1$, let $t \ge 1$ be the least integer such that $i + t(j - i) \ge n - 1$. Then $k_1 := i + (t - 1)(j - i) \le n - 2$ and $k_2 := i + t(j - i) \ge n - 1$. Both $q_{k_1} = \delta_L^*(q_0, a^{k_1})$ and $q_{n-1} = \delta_L^*(q_0, a^{k_2})$ lie in $Q_s$ (as $\delta^*(s_0, a^{i + r(j-i)}) = s$ for all $r \ge 0$), and $q_{k_1} \neq q_{n-1}$. Yet $\delta_L^*(q_{k_1}, u) = q_{n-1} = \delta_L^*(q_{n-1}, u)$, contradicting injectivity of $\delta_L^*(\cdot, u)$ on $Q_s$. $\square$

---

## 3. Corollary 3 — Recovery of Xiao–Qiu's `C_L(x)` Bound and Finite-Language Exactness

Recall from `2112.03746/IC-1QFAC.tex` L427 & L436: $z \in \Sigma^*$ is *$L$ self-reachable* if there exists $w \in \Sigma^+$ with $z \equiv_L zw$ (equivalently, $\delta_L^*(q_0, zw) = \delta_L^*(q_0, z)$). For $x = x_1 \cdots x_\ell \in \Sigma^+$ (with $x_{[0,0]} := \epsilon$, $x_{[0,j]} := x_1 \cdots x_j$, $x_{[i+1,j]} := x_{i+1} \cdots x_j$), partition $\{x_{[0,0]}, \dots, x_{[0,\ell]}\}$ into $m$ maximal contiguous runs according to whether each prefix is $L$ self-reachable; letting $A_1, \dots, A_r$ be the non-$L$-self-reachable runs, define $C_L(x) := \sum_{j=1}^r |A_j| + (m - r)$.

**Corollary 3.** Let $L \subseteq \Sigma^*$ be a regular language.
1. (*Recovery of `2112.03746` Thm. `\ref{infinite_RL}`*) For every $x \in \Sigma^+$, $c_{\min}(L) \ge C_L(x)$.
2. (*Recovery of `2112.03746` Thms. `\ref{finite_RL}` & `\ref{exactly_recognize}`*) If $L$ is finite, then $c_{\min}(\emptyset) = 1$, $c_{\min}(\{\epsilon\}) = 1$ when $\Sigma = \emptyset$, and $c_{\min}(L) = \max_{x \in L} |x| + 2$ whenever $L \neq \emptyset$ and $|\Sigma| \ge 1$.

### Proof

1. Splitting each $A_j$ into singletons yields $C_L(x)$ pairwise disjoint sets $\mathcal{P}_1, \dots, \mathcal{P}_{C_L(x)}$ partitioning $\{x_{[0,0]}, \dots, x_{[0,\ell]}\}$. Suppose $\mathcal{D} = (S, \Sigma, s_0, \delta)$ satisfies Theorem 2(c) with $|S| < C_L(x)$. By the pigeonhole principle, there exist $0 \le i < j \le \ell$ such that $x_{[0,i]}, x_{[0,j]}$ lie in distinct sets $\mathcal{P}_\alpha \neq \mathcal{P}_\beta$ and $\delta^*(s_0, x_{[0,i]}) = \delta^*(s_0, x_{[0,j]})$. Since two distinct sets cannot both lie in the same $L$-self-reachable run, some index $t$ with $i \le t \le j$ has $z := x_{[0,t]}$ *not* $L$ self-reachable. Set $s := \delta^*(s_0, z)$ and $u := x_{[t+1,j]} x_{[i+1,t]} \in \Sigma^+$ ($|u| = j - i \ge 1$). Then
   $$\delta^*(s, u) = \delta^*\bigl(\delta^*(s_0, x_{[0,j]}), x_{[i+1,t]}\bigr) = \delta^*\bigl(\delta^*(s_0, x_{[0,i]}), x_{[i+1,t]}\bigr) = \delta^*(s_0, x_{[0,t]}) = s.$$
   By Theorem 2(c), $\delta_L^*(\cdot, u)$ is a bijection (permutation) of the finite set $Q_s$, so it has some finite order $M \ge 1$. Since $q_z := \delta_L^*(q_0, z) \in Q_s$, we get $\delta_L^*(q_0, z u^M) = \delta_L^*(q_z, u^M) = q_z = \delta_L^*(q_0, z)$, hence $z \equiv_L z u^M$ with $u^M \in \Sigma^+$, contradicting that $z$ is not $L$ self-reachable.
2. If $L = \emptyset$, or $L = \{\epsilon\}$ with $\Sigma = \emptyset$, then $n = 1$ and $c_{\min}(L) = 1$. Now assume $L \neq \emptyset$ is finite with $\ell := \max_{x \in L} |x|$ and $|\Sigma| \ge 1$. Pick $x \in L$ with $|x| = \ell$ and any $\sigma \in \Sigma$. For each $0 \le j \le \ell$ and any $w \in \Sigma^+$, taking $y := x_{[j+1,\ell]}$ gives $x_{[0,j]} y = x \in L$ while $|x_{[0,j]} w y| = \ell + |w| > \ell$ so $x_{[0,j]} w y \notin L$; hence $x_{[0,j]}$ is not $L$ self-reachable. Meanwhile $x\sigma$ reaches the unique dead state $q_{\mathrm{dead}}$ (since every word of length $> \ell$ is outside $L$), which satisfies $\delta_L(q_{\mathrm{dead}}, \sigma) = q_{\mathrm{dead}}$, so $x\sigma$ is $L$ self-reachable. Thus $C_L(x\sigma) = (\ell + 1) + 1 = \ell + 2$, giving $c_{\min}(L) \ge \ell + 2$ by (1). Conversely, the $(\ell + 2)$-state counter semi-automaton $S = \{s_0, \dots, s_{\ell+1}\}$ with $\delta(s_i, \tau) = s_{\min(i+1, \ell+1)}$ for all $\tau \in \Sigma$ has only self-loops at $s_{\ell+1}$ as reachable intra-SCC edges, and $Q_{s_{\ell+1}} = \{q_{\mathrm{dead}}\}$ has size $1$, so (d) holds trivially and $c_{\min}(L) \le \ell + 2$. $\square$

---

## 4. Corollary 4 — Exact Classical State Complexity of Xiao–Qiu's Infinite Family $L(h, p)$

For integers $h \ge 1$ and $p \ge 1$ (in particular, all $h \in \mathbb{Z}^+$ and all primes $p \ge 2$ as in `2112.03746` §5, `IC-1QFAC.tex` L457–477), define $L(h, p) := L(\mathcal{D}_2)$, where $\mathcal{D}_1 = (\{q_0, \dots, q_{h+1}, q_r\}, \{0, 1\}, q_0, \delta_1, \{q_0\})$ is the $(h+3)$-state DFA (`DFA1.png`) recognizing $(1 \cup 0 0^* 1 0^h)^* = (1^* 0 0^* 1 0^h)^* 1^*$:
- $\delta_1(q_0, 0) = q_1$, $\delta_1(q_0, 1) = q_0$;
- $\delta_1(q_1, 0) = q_1$, $\delta_1(q_1, 1) = q_2$;
- for $2 \le i \le h$: $\delta_1(q_i, 0) = q_{i+1}$, $\delta_1(q_i, 1) = q_r$;
- $\delta_1(q_{h+1}, 0) = q_0$, $\delta_1(q_{h+1}, 1) = q_r$;
- $\delta_1(q_r, 0) = \delta_1(q_r, 1) = q_r$.

And the $((h+2)p + 1)$-state product DFA $\mathcal{D}_2 = (Q', \{0, 1\}, q_{0,0}, \delta_2, \{q_{0,0}\})$ (`IC-1QFAC.tex` L468–477) has $Q' = \{q_r\} \cup \{q_{i, j} : 0 \le i \le h + 1,\ 0 \le j \le p - 1\}$, $\delta_2(q_r, \sigma) = q_r$, and for $\sigma \in \{0, 1\}$:
$$\delta_2(q_{i, j}, \sigma) = \begin{cases} q_r & \text{if } \delta_1(q_i, \sigma) = q_r, \\ q_{i', (j + 1) \bmod p} & \text{if } \delta_1(q_i, \sigma) = q_{i'} \neq q_r. \end{cases}$$
Thus
$$L(h, p) = L(\mathcal{D}_2) = (1 \cup 0 0^* 1 0^h)^* \cap \{w \in \{0, 1\}^* : |w| \equiv 0 \pmod p\} = (1^* 0 0^* 1 0^h)^* 1^* \cap \{w \in \{0, 1\}^* : |w| \equiv 0 \pmod p\}.$$
*(Source-typo note: `2112.03746/IC-1QFAC.tex` L457 writes $(1^* 0 0^* 1 0^h)^*$ omitting the trailing $1^*$; however, its own `DFA1.png`, $\mathcal{D}_2$ at L468–477, and Proposition `\ref{succinct_1QFAC}` proof at L501 using $y = 1 0^h 1^l$ all define and use $L(\mathcal{D}_1) = (1 \cup 0 0^* 1 0^h)^* = (1^* 0 0^* 1 0^h)^* 1^*$, e.g., accepting `11` for $h = 1, p = 2$.)*

**Corollary 4.** For all integers $h \ge 1$ and $p \ge 1$ (hence for all $h \in \mathbb{Z}^+$ and all primes $p \ge 2$):
1. $\mathcal{D}_2$ is the minimal complete DFA of $L(h, p)$ (of size $(h+2)p + 1$).
2. $c_{\min}(L(h, p)) = h + 3$, achieved **exactly** (error $0$) by $\mathcal{D}_1$ via Theorem 2. *(By contrast, every state of $\mathcal{D}_2$ is $L(h, p)$-self-reachable, so Xiao–Qiu's bound satisfies $C_{L(h,p)}(x) = 1$ for all $x \in \{0, 1\}^+$, exhibiting an unbounded additive gap $h + 2$.)*

### Proof

**1. Minimality of $\mathcal{D}_2$.** (Self-contained check of `2112.03746` Lemma `\ref{minimal_DFA}`, also for composite $p$.)
- *Reachability:* Set $w_0 := \epsilon$, $w_1 := 0$, and $w_i := 0 1 0^{i-2}$ for $2 \le i \le h + 1$; then $\delta_1^*(q_0, w_i) = q_i$. For any $j \in \{0, \dots, p-1\}$, choosing $r \in \{0, \dots, p-1\}$ with $r + |w_i| \equiv j \pmod p$ yields $\delta_2^*(q_{0,0}, 1^r w_i) = q_{i, j}$. Moreover $\delta_2^*(q_{0,0}, 0 1 1) = q_r$.
- *Distinguishability:* Let $s_0 := 0 1 0^h$, $s_1 := 1 0^h$, and $s_i := 0^{h+2-i}$ for $2 \le i \le h + 1$; then $\delta_1^*(q_i, s_i) = q_0$. Thus each $q_{i,j}$ accepts $s_i 1^r$ where $r \in \{0, \dots, p-1\}$ satisfies $j + |s_i| + r \equiv 0 \pmod p$, whereas $q_r$ accepts $\emptyset$. For distinct $q_{i,j}, q_{i',j'}$:
  - If $j \neq j'$: $s_i 1^r$ (with $j + |s_i| + r \equiv 0 \pmod p$) maps $q_{i,j} \mapsto q_{0,0} \in F'$, while $\delta_2^*(q_{i',j'}, s_i 1^r)$ is either $q_r \notin F'$ or has second index $j' + |s_i| + r \equiv j' - j \not\equiv 0 \pmod p$, hence $\notin F'$.
  - If $j = j'$ and WLOG $i < i'$:
    - $i = 0, i' = 1$: if $j = 0$, $\epsilon$ distinguishes them; if $j \ge 1$, pick $r \in \{1, \dots, p-1\}$ with $j + r \equiv 0 \pmod p$, then $1^r$ maps $q_{0,j} \mapsto q_{0,0} \in F'$ and $q_{1,j}$ to either $q_{2,0}$ ($r = 1$) or $q_r$ ($r \ge 2$), both $\notin F'$.
    - $i = 0, i' \ge 2$: pick $r \in \{1, \dots, p\}$ with $j + r \equiv 0 \pmod p$; $1^r$ maps $q_{0,j} \mapsto q_{0,0} \in F'$ and $q_{i',j} \mapsto q_r \notin F'$.
    - $i = 1, i' \ge 2$: pick $r \in \{0, \dots, p-1\}$ with $j + h + 1 + r \equiv 0 \pmod p$; $1 0^h 1^r$ maps $q_{1,j} \mapsto q_{0,0} \in F'$ and $q_{i',j} \mapsto q_r \notin F'$.
    - $2 \le i < i' \le h + 1$: pick $r \in \{1, \dots, p\}$ with $j + h + 2 - i + r \equiv 0 \pmod p$; $0^{h+2-i} 1^r$ maps $q_{i,j} \mapsto q_{0,0} \in F'$, while $q_{i',j}$ reaches $q_0$ after $h + 2 - i' < h + 2 - i$ zeros, then enters and remains in $q_1$ for the remaining $i' - i \ge 1$ zeros, and finally under $1^r$ ($r \ge 1$) ends at either $q_{2,0}$ ($r = 1$) or $q_r$ ($r \ge 2$), both $\notin F'$.

Thus $\mathcal{D}_2$ is minimal. Also every state is self-reachable: $q_{0,j} \xrightarrow{1^p} q_{0,j}$, $q_{1,j} \xrightarrow{0^p} q_{1,j}$, $q_r \xrightarrow{0} q_r$, and for $2 \le i \le h + 1$, $q_{i,j} \xrightarrow{(0^{h+2-i} 0 1 0^{i-2})^p} q_{i,j}$, so $C_{L(h,p)}(x) = 1$ for all $x \in \{0, 1\}^+$.

**2. Upper bound $c_{\min}(L(h, p)) \le h + 3$.** Take $\mathcal{D} := \mathcal{D}_1$ ($|S| = h + 3$). By the reachability argument above, $Q_{q_i} = \{q_{i,j} : 0 \le j \le p - 1\}$ for $0 \le i \le h + 1$ and $Q_{q_r} = \{q_r\}$. Every reachable intra-SCC edge is either $q_r \xrightarrow{\sigma} q_r$ (where $|Q_{q_r}| = 1$, trivially injective) or of the form $q_i \xrightarrow{\sigma} q_{i'}$ with $i, i' \in \{0, \dots, h+1\}$, on which $\delta_2(q_{i,j}, \sigma) = q_{i', (j+1) \bmod p}$ is manifestly injective on $Q_{q_i}$. Thus $\mathcal{D}_1$ satisfies Theorem 2(d), giving $c_{\min}(L(h, p)) \le h + 3$ (with exact `0`-error acceptance via Theorem 2(b)).

**3. Lower bound $c_{\min}(L(h, p)) \ge h + 3$.** Suppose for contradiction that a complete deterministic semi-automaton $\mathcal{D} = (S, \{0, 1\}, s_0, \delta)$ with $|S| \le h + 2$ satisfies Theorem 2(c) (and hence (d)) for $L(h, p)$. Consider the word $w := 0 1 0^{h-1} 1$ of length $h + 2$ and its $h + 3$ prefixes $w_0, w_1, \dots, w_{h+2}$. Put $s_t := \delta^*(s_0, w_t)$ and $q^{(t)} := \delta_2^*(q_{0,0}, w_t) \in Q_{s_t}$ for $0 \le t \le h + 2$. Explicitly:
$$q^{(0)} = q_{0,0}, \qquad q^{(t)} = q_{t,\, t \bmod p} \quad (1 \le t \le h + 1), \qquad q^{(h+2)} = q_r.$$
Since $|S| \le h + 2 < h + 3$, by the pigeonhole principle there exist $0 \le i < j \le h + 2$ such that $s_i = s_j$. Put $s := s_i$ and $u := w_{[i+1,j]} \in \{0, 1\}^+$, so $\delta^*(s, u) = s$, $q^{(i)}, q^{(j)} \in Q_s$, and $\delta_2^*(q^{(i)}, u) = q^{(j)}$. We refute all possible pairs $(i, j)$:

- **Case 1 ($j = h + 2$, any $0 \le i \le h + 1$):** Here $q^{(i)} \neq q_r$ and $q^{(j)} = q_r$ both lie in $Q_s$, yet $\delta_2^*(q^{(i)}, u) = q_r = \delta_2^*(q_r, u)$, contradicting injectivity of $\delta_2^*(\cdot, u)$ on $Q_s$.
- **Case 2 ($i = 0, j = 1$):** Here $u = 0$ and $q_{0,0} \in Q_s$. Since $\delta^*(s, 0^p) = s$ and $p \ge 1$, we have $q_{1,0} = \delta_2^*(q_{0,0}, 0^p) \in Q_s$. Then $q_{0,0} \neq q_{1,0}$ yet $\delta_2^*(q_{0,0}, 0) = q_{1, 1 \bmod p} = \delta_2^*(q_{1,0}, 0)$, contradicting (c).
- **Case 3 ($i = 0, 2 \le j \le h$; occurs when $h \ge 2$):** Here $u = 0 1 0^{j-2}$ and $q^{(j)} = q_{j, j \bmod p} \in Q_s$. Since $3 \le j + 1 \le h + 1$, reading the first two symbols `01` of $u$ maps $q_j \xrightarrow{0} q_{j+1} \xrightarrow{1} q_r$, so $q_r = \delta_2^*(q^{(j)}, u) \in Q_s$. Then $q^{(j)} \neq q_r$ yet $\delta_2^*(q^{(j)}, u) = q_r = \delta_2^*(q_r, u)$, contradicting (c).
- **Case 4a ($i = 0, j = h + 1$, with $h \ge 2$):** Here $u = 0 1 0^{h-1}$ with $h - 1 \ge 1$. Direct tracing in $\mathcal{D}_1$ gives:
  - $q_0 \xrightarrow{0} q_1 \xrightarrow{1} q_2 \xrightarrow{0^{h-1}} q_{h+1}$, so $\delta_2^*(q_{0, r}, u) = q_{h+1, (r + h + 1) \bmod p}$;
  - $q_{h+1} \xrightarrow{0} q_0 \xrightarrow{1} q_0 \xrightarrow{0} q_1 \xrightarrow{0^{h-2}} q_1$, so $\delta_2^*(q_{h+1, r}, u) = q_{1, (r + h + 1) \bmod p}$;
  - $q_1 \xrightarrow{0} q_1 \xrightarrow{1} q_2 \xrightarrow{0^{h-1}} q_{h+1}$, so $\delta_2^*(q_{1, r}, u) = q_{h+1, (r + h + 1) \bmod p}$.
  Since $q^{(h+1)} = q_{h+1, (h+1) \bmod p} \in Q_s$ and $\delta^*(s, u^{2p-1}) = s$ ($2p - 1 \ge 1$), applying $u^{2p-1} = u \circ (u^2)^{p-1}$ to $q^{(h+1)}$ yields $q_{1, 2p(h+1) \bmod p} = q_{1, 0} \in Q_s$. Together with $q_{0,0} \in Q_s$, we have $q_{0,0} \neq q_{1,0}$ yet $\delta_2^*(q_{0,0}, u) = q_{h+1, (h+1) \bmod p} = \delta_2^*(q_{1,0}, u)$, contradicting (c).
- **Case 5 ($i = 1, 2 \le j \le h + 1$):** Here $u = 1 0^{j-2}$ starts with `1`, and $q^{(j)} = q_{j, j \bmod p} \in Q_s$ satisfies $\delta_1(q_j, 1) = q_r$, so $q_r = \delta_2^*(q^{(j)}, u) \in Q_s$. Then $q^{(j)} \neq q_r$ yet $\delta_2^*(q^{(j)}, u) = q_r = \delta_2^*(q_r, u)$, contradicting (c).
- **Case 6 ($2 \le i < j \le h + 1$; occurs when $h \ge 2$):** Here $u = 0^d$ where $d := j - i \ge 1$. Note that in $\mathcal{D}_1$, reading $0^m$ from $q_i$ reaches $q_{i+m}$ for $0 \le m \le h + 1 - i$, $q_0$ for $m = h + 2 - i$, and $q_1$ for all $m \ge h + 3 - i$. Let $t \ge 0$ be the largest integer such that $k := i + t d \le h + 2$. Then $k \in \{2, \dots, h + 2\}$ and $k + d \ge h + 3$. Set $q' := \delta_2^*(q^{(i)}, u^t) \in Q_s$, so $q' = q_{i', k \bmod p}$ where $i' = k$ if $k \le h + 1$ and $i' = 0$ if $k = h + 2$ (in either case, $i' \neq 1$). Since $k + d - i \ge h + 3 - i$, we have $\delta_2^*(q', u) = q_{1, (k + d) \bmod p}$, and since $p \ge 1$, $q'' := \delta_2^*(q', u^p) = q_{1, (k + pd) \bmod p} = q_{1, k \bmod p} \in Q_s$. Then $q' \neq q''$ (since $i' \neq 1$), yet $\delta_2^*(q', u) = q_{1, (k + d) \bmod p} = \delta_2^*(q_{1, k \bmod p}, 0^d) = \delta_2^*(q'', u)$, contradicting (c).
- **Case 4b ($h = 1$, $i = 0, j = 2$, and no other pair among $\{0, 1, 2, 3\}$ collides):** Here $w = 0 1 1$, $|S| \le 3$, and $s_0, s_1, s_3$ are pairwise distinct with $s_2 = s_0$, so $S = \{s_0, s_1, s_3\}$. We know $\delta(s_0, 0) = s_1$, $\delta(s_1, 1) = s_0$, and $\delta(s_0, 1) = \delta(s_2, 1) = s_3$. In particular, $s_0 \xrightarrow{0} s_1 \xrightarrow{1} s_0$ is a cycle, so $s_0 \xrightarrow{0} s_1$ is a reachable intra-SCC edge. Also $q_{0,0} \in Q_{s_0}$ (via $\epsilon$), $q_{1, 1 \bmod p} \in Q_{s_1}$ (via $0$), and both $q_{0, 1 \bmod p}, q_r \in Q_{s_3}$ (via $1$ and $0 1 1$). Consider the three possibilities for $\delta(s_3, 0) \in \{s_0, s_1, s_3\}$:
  - *$\delta(s_3, 0) = s_3$:* Loop $u = 0$ at $s_3$. Then $q_{0, 1 \bmod p} \in Q_{s_3}$ and $\delta_2^*(q_{0, 1 \bmod p}, 0^p) = q_{1, 1 \bmod p} \in Q_{s_3}$ are distinct, yet both map under `0` to $q_{1, 2 \bmod p}$, contradicting (c).
  - *$\delta(s_3, 0) = s_1$:* Loop $u = 0 1 1$ at $s_3$ ($s_3 \xrightarrow{0} s_1 \xrightarrow{1} s_0 \xrightarrow{1} s_3$). Then $q_{0, 1 \bmod p}, q_r \in Q_{s_3}$ are distinct, yet $\delta_2^*(q_{0, 1 \bmod p}, 0 1 1) = q_r = \delta_2^*(q_r, 0 1 1)$ (as $q_0 \xrightarrow{0} q_1 \xrightarrow{1} q_2 \xrightarrow{1} q_r$), contradicting (c).
  - *$\delta(s_3, 0) = s_0$:* Consider the three possibilities for $\delta(s_3, 1) \in \{s_0, s_1, s_3\}$:
    1. *$\delta(s_3, 1) = s_0$:* From $q_{0,0} \in Q_{s_0}$, $\delta^*(s_0, 11) = s_0$ gives $q_{0, 2 \bmod p} \in Q_{s_0}$, and $\delta^*(s_0, 10) = s_0$ gives $q_{1, 2 \bmod p} \in Q_{s_0}$. These are distinct, yet on the intra-SCC edge $s_0 \xrightarrow{0} s_1$, $\delta_2(q_{0, 2 \bmod p}, 0) = q_{1, 3 \bmod p} = \delta_2(q_{1, 2 \bmod p}, 0)$, contradicting (d).
    2. *$\delta(s_3, 1) = s_1$:* Loop $u = 1 1 1$ at $s_1$ ($s_1 \xrightarrow{1} s_0 \xrightarrow{1} s_3 \xrightarrow{1} s_1$). We have $q_{1, 1 \bmod p} \in Q_{s_1}$ and $q_r = \delta_2(q_r, 1) \in Q_{s_1}$ (from $s_3 \xrightarrow{1} s_1$). These are distinct, yet $\delta_2^*(q_{1, 1 \bmod p}, 1 1 1) = q_r = \delta_2^*(q_r, 1 1 1)$ (as $q_1 \xrightarrow{1} q_2 \xrightarrow{1} q_r \xrightarrow{1} q_r$), contradicting (c).
    3. *$\delta(s_3, 1) = s_3$:* Since $q_{0, 1 \bmod p} \in Q_{s_3}$ and $2p - 2 \ge 0$ (as $p \ge 1$), $\delta^*(s_3, 1^{2p-2} 0) = s_0$ yields $\delta_2^*(q_{0, 1 \bmod p}, 1^{2p-2} 0) = q_{1, 2p \bmod p} = q_{1, 0} \in Q_{s_0}$. Together with $q_{0,0} \in Q_{s_0}$, these are distinct, yet on the intra-SCC edge $s_0 \xrightarrow{0} s_1$, $\delta_2(q_{0,0}, 0) = q_{1, 1 \bmod p} = \delta_2(q_{1,0}, 0)$, contradicting (d).

Every case yields a contradiction. Hence $c_{\min}(L(h, p)) = h + 3$. $\square$

---

## 5. Proposition 5 — Strict Separation from Congruence-Quotient Bounds

Theorem 2 allows the co-reachable sets $\{Q_s\}_{s \in S}$ to **overlap** rather than partition $Q$. The next proposition shows this overlap is strictly necessary: a naive minimization over loop-injective congruence quotients of $\mathcal{M}_L$ does *not* recover $c_{\min}(L)$.

**Proposition 5.** Let $\mathcal{M}_L = (\{0, 1, 2, 3\}, \{0, 1\}, 0, \delta_L, \{0\})$ be the 4-state DFA defined by
$$\delta_L(\cdot, 0) : (0, 1, 2, 3) \mapsto (3, 2, 1, 0), \qquad \delta_L(\cdot, 1) : (0, 1, 2, 3) \mapsto (1, 0, 1, 2).$$
Then:
1. $\mathcal{M}_L$ is minimal ($n = 4$).
2. No proper congruence quotient $\mathcal{M}_L / {\sim}$ (i.e., with fewer than $4$ blocks) is loop-injective for $L$, so $k_{\mathrm{quot}}(L) = 4$.
3. The 3-state complete deterministic semi-automaton $\mathcal{D} = (\{s_0, s_1, s_2\}, \{0, 1\}, s_0, \delta)$ defined by
   $$\delta(\cdot, 0) : (s_0, s_1, s_2) \mapsto (s_1, s_0, s_2), \qquad \delta(\cdot, 1) : (s_0, s_1, s_2) \mapsto (s_0, s_2, s_0)$$
   has strictly overlapping co-reachable sets $Q_{s_0} = \{0, 1\}$, $Q_{s_1} = \{2, 3\}$, $Q_{s_2} = \{1, 2\}$, satisfies Theorem 2(d), and yields an explicit **exact `0`-error** `1QFAC` with **$k = 3$ classical states and $d = 2$ quantum basis states** (a single qubit using only $\{I, X\}$ gates). Thus $c_{\min}(L) = 3 < 4 = k_{\mathrm{quot}}(L)$ (as verified in `verify.py`, no $2$-state semi-automaton satisfies Theorem 2(d)).

### Proof

1. *Minimality:* From $0$: $\epsilon \mapsto 0$, $1 \mapsto 1$, $01 \mapsto 2$, and $0 \mapsto 3$, so all $4$ states are reachable. Distinguishing witnesses: $0 \in F$ while $1, 2, 3 \notin F$; reading $1$ maps $1 \mapsto 0 \in F$ while $2 \mapsto 1, 3 \mapsto 2 \notin F$; reading $0$ maps $3 \mapsto 0 \in F$ while $2 \mapsto 1 \notin F$.
2. *No proper loop-injective congruence quotient:* Let $\sim$ be any equivalence relation on $\{0, 1, 2, 3\}$ preserved by $\delta_L(\cdot, 0)$ and $\delta_L(\cdot, 1)$ such that the quotient $\mathcal{M}_L / {\sim}$ satisfies Theorem 2(c) (for a congruence quotient, $Q_{[q]} = [q]$). Since $\sim$ is proper, at least two distinct states lie in a single equivalence class $B$. Notice that $\mathcal{M}_L$ is strongly connected ($0 \xrightarrow{0} 3 \xrightarrow{1} 2 \xrightarrow{1} 1 \xrightarrow{1} 0$), so its quotient $\mathcal{M}_L / {\sim}$ is also strongly connected; hence every edge is intra-SCC, and by Theorem 2(d) the map $\delta_L(\cdot, 1)$ must be injective on every class. In particular, no class contains $\{0, 2\}$ (since $\delta_L(0, 1) = 1 = \delta_L(2, 1)$). Checking the remaining five pairs:
   - $\{1, 2\} \subseteq B$: applying `1` yields $0 \sim 1$, so by transitivity $\{0, 1, 2\} \subseteq B$, containing $\{0, 2\}$ — contradiction.
   - $\{0, 3\} \subseteq B$: applying `1` yields $1 \sim 2$, reducing to the previous case — contradiction.
   - $\{1, 3\} \subseteq B$: applying `1` yields $0 \sim 2$ — contradiction.
   - $\{0, 1\} \subseteq B$: applying `0` yields $3 \sim 2$, then applying `1` yields $2 \sim 1$, reducing to $\{1, 2\}$ — contradiction.
   - $\{2, 3\} \subseteq B$: applying `0` yields $1 \sim 0$, reducing to $\{0, 1\}$ — contradiction.
   All $\binom{4}{2} = 6$ pairs yield a contradiction (and `verify.py` additionally checks all $14$ proper partitions directly).
3. *Explicit $(k = 3, d = 2)$ exact `1QFAC`:* In $\mathcal{D}$, all three states are reachable and form a single SCC ($r = 1$). Checking closure from $(s_0, 0)$:
   - $(s_0, 0) \xrightarrow{0} (s_1, 3) \xrightarrow{0} (s_0, 0)$, $(s_0, 0) \xrightarrow{1} (s_0, 1) \xrightarrow{0} (s_1, 2) \xrightarrow{0} (s_0, 1)$,
   - $(s_1, 2) \xrightarrow{1} (s_2, 1) \xrightarrow{0} (s_2, 2) \xrightarrow{1} (s_0, 1)$, $(s_1, 3) \xrightarrow{1} (s_2, 2) \xrightarrow{0} (s_2, 1) \xrightarrow{1} (s_0, 0)$.
   Thus $Q_{s_0} = \{0, 1\}$, $Q_{s_1} = \{2, 3\}$, and $Q_{s_2} = \{1, 2\}$. Identify each $Q_s$ with $\{|0\rangle, |1\rangle\}$ via:
   $$s_0:\ (0, 1) \leftrightarrow (|0\rangle, |1\rangle), \qquad s_1:\ (2, 3) \leftrightarrow (|0\rangle, |1\rangle), \qquad s_2:\ (1, 2) \leftrightarrow (|0\rangle, |1\rangle).$$
   Under this encoding, the six transitions induce the exact Pauli unitaries ($I = \bigl[\begin{smallmatrix}1&0\\0&1\end{smallmatrix}\bigr]$, $X = \bigl[\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\bigr]$):
   $$U_{s_0, 0} = X, \quad U_{s_0, 1} = X, \quad U_{s_1, 0} = X, \quad U_{s_1, 1} = I, \quad U_{s_2, 0} = X, \quad U_{s_2, 1} = I.$$
   With initial state $(s_0, |0\rangle)$ and accepting projectors $P_{s_0, a} = |0\rangle\langle 0|$, $P_{s_1, a} = P_{s_2, a} = O$ (since $F = \{0\}$), induction on $|x|$ shows that after reading any $x \in \{0, 1\}^*$, the machine holds the exact basis state representing $\delta_L^*(0, x) \in Q_{\delta^*(s_0, x)}$, and hence accepts $L$ with probability $1$ for $x \in L$ and $0$ for $x \notin L$. $\square$

*(Exhaustive check of all $1$-state and $2$-state semi-automata in `verify.py` confirms $c_{\min}(L) = 3 < 4 = k_{\mathrm{quot}}(L)$.)*
