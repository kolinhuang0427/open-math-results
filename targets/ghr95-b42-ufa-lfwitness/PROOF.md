# Proof: `LFWITNESS` for Unambiguous Finite Automata Is in Logspace-Uniform Deterministic $\mathsf{NC}^3$ (`GHR95 B.4.2`)

## 1. Problem Statement and Main Result

From Greenlaw, Hoover, and Ruzzo (*Limits to Parallel Computation: P-Completeness Theory*, Oxford University Press, 1995, Appendix B, Problem **B.4.2**, p. 228), citing Sang Cho and Dung T. Huynh (*Information and Computation* 97(1):1–22, 1992):

- **Input:** An unambiguous finite automaton (UFA) $M = (Q, \Sigma, \delta, s, F)$ (with a fixed total order $a_1 < a_2 < \dots < a_\sigma$ on $\Sigma$, $|Q| = q \ge 1$, $|\Sigma| = \sigma \ge 0$, where every string accepted by $M$ has a unique accepting computation) and an integer $n \ge 0$ encoded in unary ($1^n$).
- **Output (`LFWITNESS`):** The lexicographically first string $w^* \in \Sigma^{\le n} \setminus L(M)$ witnessing $L(M) \cap \Sigma^{\le n} \neq \Sigma^{\le n}$ (or `NONE` if $L(M) \cap \Sigma^{\le n} = \Sigma^{\le n}$).

Because the literature uses both *shortlex* (length-lexicographical: shorter strings precede longer strings, ties broken lexicographically) and *dictionary* (prefix-first: $\varepsilon < a_1 < a_1 a_1 < \dots < a_2$) orderings on $\Sigma^{\le n}$, we resolve **both** conventions unconditionally.

> **Theorem 1 (Main Theorem — Resolution of `GHR95 B.4.2`).**
> `LFWITNESS` for unambiguous finite automata is in **logspace-uniform deterministic $\mathsf{NC}^3$** (with circuit depth $O(\log(n+2)\cdot \log^2(q + \sigma + 2))$ and size $\operatorname{poly}(n, q, \sigma)$), under **both** shortlex and dictionary lexicographical orderings on $\Sigma^{\le n}$.

In particular, `LFWITNESS` is **not** $\mathsf{P}$-complete unless $\mathsf{P} = \mathsf{NC}^3$ (and together with Cho–Huynh's $\mathsf{NL}$-hardness for DFAs, its parallel complexity is pinned inside $\mathsf{NL} \subseteq \text{\texttt{LFWITNESS}} \subseteq \mathsf{NC}^3$).

As an immediate consequence of our contextual-minimality pruning lemmas (Lemmas 2–3), we also strengthen the deterministic $\mathsf{NC}^3$ minimum-length counterexample synthesis of the repository's prior result `targets/kiefer-2012-det-nc-counterexample` (`2026-12-04`, which resolved the existence of a deterministic $\mathsf{NC}$ counterexample for inequivalent $\mathbb{Q}$-weighted automata from Kiefer et al. 2012 / Kiefer `arXiv:2009.01217v1` §5 using spanning matrix bases) to compute the **lexicographically first** distinguishing word:

> **Corollary 1 (Lex-First Strengthening for UFA Equivalence and Rational Weighted Automata in $\mathsf{NC}^3$).**
> 1. Given two UFAs $M_1, M_2$ with $q_1, q_2$ states over $\Sigma$ and unary $n$, finding the lexicographically first string $w^* \in \Sigma^{\le n} \cap (L(M_1) \triangle L(M_2))$ under **both** shortlex and dictionary orderings (and, setting $n = q_1 + q_2 - 1$, outputting the **shortlex-first** distinguishing word when $L(M_1) \neq L(M_2)$) is in logspace-uniform deterministic $\mathsf{NC}^3$.
> 2. Given a rational weighted automaton $\mathcal{A} = (q, \Sigma, \{A_a\}_{a \in \Sigma}, \alpha, \eta)$ over $\mathbb{Q}$ (entries encoded as binary fractions) and unary $n$, finding the **lexicographically first** word $w^* \in \Sigma^{\le n}$ with $\llbracket \mathcal{A} \rrbracket(w^*) := \alpha^\top A_{w^*} \eta \neq 0$ under **both** shortlex and dictionary orderings is in logspace-uniform deterministic $\mathsf{NC}^3$. In particular, for two rational/probabilistic automata $\mathcal{A}_1, \mathcal{A}_2$ of sizes $q_1, q_2$, applying this to $\mathcal{A} := \mathcal{A}_1 - \mathcal{A}_2$ with $n = q_1 + q_2 - 1$ strengthens the minimum-length counterexample of `targets/kiefer-2012-det-nc-counterexample` to the unique **shortlex-first** counterexample.

---

## 2. Preliminaries and Trimming Lemma

Let $M = (Q, \Sigma, \delta, s, F)$ be a UFA with $|Q| = q$ and $|\Sigma| = \sigma$. If $n = 0$ or $\sigma = 0$, then $\Sigma^{\le n} = \{\varepsilon\}$, and we output $\varepsilon$ if $s \notin F$ and `NONE` otherwise in $O(1)$ depth. Assume henceforth $n \ge 1$ and $\sigma \ge 1$.

Let $Q_{\mathrm{reach}} \subseteq Q$ be the set of states reachable from $s$ in the underlying directed graph $G_M = (Q, E_M)$ (where $(p, r) \in E_M \iff \exists a \in \Sigma,\ r \in \delta(p, a)$), and let $Q_{\mathrm{coreach}} \subseteq Q$ be the set of states from which some state in $F$ is reachable in $G_M$. Both sets are computed via transitive closure of the $q \times q$ Boolean adjacency matrix $B_M$ by $\lceil \log_2 q \rceil$ repeated Boolean squarings of $I_q \lor B_M$, in logspace-uniform $\mathsf{NC}^2$ (depth $O(\log^2 q + \log \sigma)$).

Set $Q' := Q_{\mathrm{reach}} \cap Q_{\mathrm{coreach}}$, $q' := |Q'| \le q$, and $F' := F \cap Q'$.
- If $s \notin Q'$ (equivalently $F' = \emptyset$), then $L(M) = \emptyset$, so $\varepsilon \notin L(M)$ is the lex-first witness under both shortlex and dictionary order; output $\varepsilon$ immediately.
- Otherwise ($s \in Q'$ and $F' \neq \emptyset$), let $M' = (Q', \Sigma, \delta', s, F')$ be the induced **trim** UFA, where $\delta'(p, a) := \delta(p, a) \cap Q'$. Clearly $L(M') = L(M)$ and every accepting run of $M$ lies entirely in $Q'$, so $M'$ is unambiguous.

For each $a \in \Sigma$, let $A_a \in \{0, 1\}^{q' \times q'}$ be the transition matrix of $M'$ on letter $a$ (with $(A_a)[p, r] = 1 \iff r \in \delta'(p, a)$). Extend multiplicatively to $A_\varepsilon := I_{q'}$ and $A_{w_1 \cdots w_\ell} := A_{w_1} \cdots A_{w_\ell}$. Let $e_s \in \{0, 1\}^{q'}$ be the start indicator vector and $f' := \mathbf{1}_{F'} \in \{0, 1\}^{q'}$ be the accepting indicator vector.

**Lemma 1 ($0$-$1$ Monoid Property of Trim UFAs).**
*For every word $w \in \Sigma^*$, every entry of $A_w$ belongs to $\{0, 1\}$, and $e_s^\top A_w f' = \mathbf{1}[w \in L(M)]$.*

*Proof.* Entry $(A_w)[p, r]$ counts the number of directed paths in $M'$ from $p$ to $r$ labeled $w$. Suppose for contradiction that $(A_w)[p, r] \ge 2$ for some $p, r \in Q'$. Because $M'$ is trim, there exist a path in $M'$ from $s$ to $p$ labeled some $u \in \Sigma^*$ and a path in $M'$ from $r$ to some $f \in F'$ labeled some $v \in \Sigma^*$. Concatenating $u$, the $\ge 2$ distinct paths on $w$ from $p$ to $r$, and $v$ produces at least two distinct accepting runs of $M'$ (hence of $M$) on $uwv$, contradicting unambiguity of $M$. Thus $A_w \in \{0, 1\}^{q' \times q'}$. Finally, $e_s^\top A_w f'$ counts the accepting runs of $M'$ on $w$, which equals $1$ if $w \in L(M') = L(M)$ and $0$ otherwise. $\square$

---

## 3. Fixed-Length Lex-First Witness via Linear-Basis Pruning

We first solve the fixed-length problem: given a trim UFA $M' = (Q', \Sigma, \delta', s, F')$ ($q' \ge 1, \sigma \ge 1$) and unary $\ell \ge 1$, compute $w^*_\ell := \min_{\mathrm{lex}}(\Sigma^\ell \setminus L(M'))$ (or `NONE` if $\Sigma^\ell \subseteq L(M')$).

### 3.1 The Canonical Substring Family $S_m$

For every integer $m \ge 1$, define the set of all *contextually lex-first missing factors* of length $m$:
$$S_m \;:=\; \Big\{ \min_{\mathrm{lex}}\{ x \in \Sigma^m : u x v \notin L(M') \} \;\Big|\; u, v \in \Sigma^* \text{ such that } \exists x \in \Sigma^m,\ u x v \notin L(M') \Big\} \subseteq \Sigma^m.$$

**Lemma 2 (Closure Under Concatenation Splitting).**
*For all integers $m_1, m_2 \ge 1$, $S_{m_1 + m_2} \subseteq S_{m_1} \cdot S_{m_2} := \{ xy : x \in S_{m_1},\ y \in S_{m_2} \}$.*

*Proof.* Let $z \in S_{m_1 + m_2}$, witnessed by $u, v \in \Sigma^*$: that is, $u z v \notin L(M')$ and $u z' v \in L(M')$ for all $z' \in \Sigma^{m_1 + m_2}$ with $z' <_{\mathrm{lex}} z$. Factor $z = x y$ with $|x| = m_1$ and $|y| = m_2$.
1. For prefix $u$ and suffix $y v$: we have $u x (y v) = u z v \notin L(M')$. For any $x' \in \Sigma^{m_1}$ with $x' <_{\mathrm{lex}} x$, we have $x' y <_{\mathrm{lex}} x y = z$ (since $|x'| = |x| = m_1$), so $u x' (y v) \in L(M')$. Hence $x = \min_{\mathrm{lex}}\{ x' \in \Sigma^{m_1} : u x' (y v) \notin L(M') \} \in S_{m_1}$.
2. For prefix $u x$ and suffix $v$: we have $(u x) y v = u z v \notin L(M')$. For any $y' \in \Sigma^{m_2}$ with $y' <_{\mathrm{lex}} y$, we have $x y' <_{\mathrm{lex}} x y = z$, so $(u x) y' v \in L(M')$. Hence $y = \min_{\mathrm{lex}}\{ y' \in \Sigma^{m_2} : (u x) y' v \notin L(M') \} \in S_{m_2}$.

Therefore $z = x y \in S_{m_1} \cdot S_{m_2}$. $\square$

### 3.2 Linear-Basis Pruning

Set $d := q'^2 + 1$. For every word $z \in \Sigma^*$, define the $\{0, 1\}$-vector
$$\Phi(z) \;:=\; \begin{pmatrix} \operatorname{vec}(A_z) \\ 1 \end{pmatrix} \in \{0, 1\}^d \subset \mathbb{Q}^d,$$
where $\operatorname{vec}(A_z) \in \{0, 1\}^{q'^2}$ lists the $q'^2$ entries of $A_z$ in row-major order.

Given any finite list $P = (z_1, z_2, \dots, z_m)$ of words of equal length in **strict lexicographical order** ($z_1 <_{\mathrm{lex}} z_2 <_{\mathrm{lex}} \dots <_{\mathrm{lex}} z_m$), define the *lex-first linear basis* of $P$ over $\mathbb{Q}$ to be the sublist
$$\operatorname{Prune}(P) \;:=\; \Big( z_a \;\Big|\; 1 \le a \le m,\ \Phi(z_a) \notin \operatorname{span}_{\mathbb{Q}}\{\Phi(z_1), \dots, \Phi(z_{a-1})\} \Big),$$
ordered in increasing order of $a$ (hence still strictly lexicographically sorted).

**Lemma 3 (Size Bound and Exact Preservation of $S_m$).**
*Let $P = (z_1 <_{\mathrm{lex}} \dots <_{\mathrm{lex}} z_m) \subseteq \Sigma^\ell$ be any strictly lex-sorted list of length-$\ell$ words satisfying $S_\ell \subseteq P$. Then:*
1. $|\operatorname{Prune}(P)| \le d = q'^2 + 1$, *and*
2. $S_\ell \subseteq \operatorname{Prune}(P)$.

*(In particular, $|S_\ell| \le q'^2 + 1$ for every $\ell \ge 1$.)*

*Proof.*
1. The vectors $\{\Phi(z) : z \in \operatorname{Prune}(P)\}$ are linearly independent in $\mathbb{Q}^d$, so $|\operatorname{Prune}(P)| \le \dim(\mathbb{Q}^d) = d = q'^2 + 1$.
2. Let $z \in S_\ell$, witnessed by $u, v \in \Sigma^*$. Since $S_\ell \subseteq P$, we have $z = z_a$ for a unique index $a \in \{1, \dots, m\}$. Define the linear functional $L_{u, v} : \mathbb{Q}^d \to \mathbb{Q}$ by
   $$L_{u, v}\!\begin{pmatrix} \operatorname{vec}(X) \\ c \end{pmatrix} \;:=\; c - e_s^\top A_u X A_v f' \qquad (X \in \mathbb{Q}^{q' \times q'},\ c \in \mathbb{Q}).$$
   By Lemma 1 (unambiguity on all of $\Sigma^*$), for every word $w \in \Sigma^\ell$,
   $$L_{u, v}(\Phi(w)) \;=\; 1 - e_s^\top A_u A_w A_v f' \;=\; 1 - e_s^\top A_{uwv} f' \;=\; \mathbf{1}[uwv \notin L(M')].$$
   Now evaluate $L_{u, v}$ on $\Phi(z_1), \dots, \Phi(z_a)$:
   - For every $1 \le b < a$: $z_b <_{\mathrm{lex}} z_a = \min_{\mathrm{lex}}\{x \in \Sigma^\ell : uxv \notin L(M')\}$, so $u z_b v \in L(M')$, whence $L_{u, v}(\Phi(z_b)) = 0$.
   - For $b = a$: $u z_a v \notin L(M')$, so $L_{u, v}(\Phi(z_a)) = 1$.

   If $\Phi(z_a) = \sum_{b=1}^{a-1} \lambda_b \Phi(z_b)$ for some $\lambda_b \in \mathbb{Q}$, applying $L_{u, v}$ yields $1 = \sum_{b=1}^{a-1} \lambda_b \cdot 0 = 0$, a contradiction. Thus $\Phi(z_a) \notin \operatorname{span}_{\mathbb{Q}}\{\Phi(z_1), \dots, \Phi(z_{a-1})\}$, so $z_a \in \operatorname{Prune}(P)$. $\square$

*(Remark: Notice precisely where unambiguity enters Lemma 3. For an ambiguous NFA, $e_s^\top A_{u z_b v} f'$ can take values $\ge 2$ on accepted strings $u z_b v \in L(M)$, so $1 - e_s^\top A_{u z_b v} f'$ need not vanish for $b < a$.)*

### 3.3 Repeated Squaring and Length Composition

Define a sequence of strictly lex-sorted lists of pairs $(w, A_w)$ (where each $w \in \Sigma^\ell$ is stored explicitly together with its $0$-$1$ matrix $A_w \in \{0, 1\}^{q' \times q'}$):
1. **Base ($m = 1$):** Set $P_1 := ((a_1, A_{a_1}), \dots, (a_\sigma, A_{a_\sigma}))$ and $\widehat{S}_1 := \operatorname{Prune}(P_1)$.
2. **Doubling ($k = 0, 1, \dots, k_{\max} - 1$, where $k_{\max} := \lfloor \log_2 n \rfloor$):**
   Form the row-major product
   $$P_{2^{k+1}} \;:=\; \big((xy,\ A_x A_y) \;:\; (x, A_x) \in \widehat{S}_{2^k},\ (y, A_y) \in \widehat{S}_{2^k}\big)$$
   (iterating over $(x, A_x)$ in outer loop and $(y, A_y)$ in inner loop), and set $\widehat{S}_{2^{k+1}} := \operatorname{Prune}(P_{2^{k+1}})$.
3. **Composition for any $\ell \in \{1, \dots, n\}$:** Write $\ell = 2^{b_1} + 2^{b_2} + \dots + 2^{b_t}$ with $0 \le b_1 < b_2 < \dots < b_t \le k_{\max}$ ($1 \le t \le k_{\max} + 1$). Combine $\widehat{S}_{2^{b_1}}, \dots, \widehat{S}_{2^{b_t}}$ via a balanced binary merge tree of depth $\lceil \log_2 t \rceil$, where each internal node merges left list $L$ and right list $R$ by forming the row-major product $L \cdot R = ((xy, A_x A_y))$ and applying $\operatorname{Prune}(L \cdot R)$, obtaining $\widehat{S}_\ell$.
4. **Fixed-length readout:** Evaluate $e_s^\top A_w f' \in \{0, 1\}$ for every $(w, A_w) \in \widehat{S}_\ell$ in parallel. If every $w \in \widehat{S}_\ell$ gives $1$, output `NONE`; otherwise output the first (smallest-index) $w \in \widehat{S}_\ell$ giving $0$.

**Proposition 1 (Correctness for Fixed Length $\ell$).**
*For every $\ell \in \{1, \dots, n\}$, $\widehat{S}_\ell$ is strictly lex-sorted with $|\widehat{S}_\ell| \le q'^2 + 1$ and $S_\ell \subseteq \widehat{S}_\ell$. Consequently, Step 4 outputs $w^*_\ell = \min_{\mathrm{lex}}(\Sigma^\ell \setminus L(M'))$ if $\Sigma^\ell \setminus L(M') \neq \emptyset$, and `NONE` otherwise.*

*Proof.* First note that if $L \subseteq \Sigma^{m_1}$ and $R \subseteq \Sigma^{m_2}$ are strictly lex-sorted lists of equal-length strings, then their row-major product $L \cdot R \subseteq \Sigma^{m_1 + m_2}$ is strictly lex-sorted with no duplicates (for $(x, y) \neq (x', y')$, either $x <_{\mathrm{lex}} x' \implies xy <_{\mathrm{lex}} x'y'$, or $x = x'$ and $y <_{\mathrm{lex}} y' \implies xy <_{\mathrm{lex}} x'y'$). Moreover, if $S_{m_1} \subseteq L$ and $S_{m_2} \subseteq R$, then $S_{m_1 + m_2} \subseteq S_{m_1} \cdot S_{m_2} \subseteq L \cdot R$ by Lemma 2, so Lemma 3 yields $|\operatorname{Prune}(L \cdot R)| \le q'^2 + 1$ and $S_{m_1 + m_2} \subseteq \operatorname{Prune}(L \cdot R)$.

Since $S_1 \subseteq \Sigma = P_1$, Lemma 3 gives $S_1 \subseteq \widehat{S}_1$ and $|\widehat{S}_1| \le q'^2 + 1$. By induction on $k$, $S_{2^k} \subseteq \widehat{S}_{2^k}$ and $|\widehat{S}_{2^k}| \le q'^2 + 1$ for all $0 \le k \le k_{\max}$, and by induction up the merge tree for $\ell$, $S_\ell \subseteq \widehat{S}_\ell$ and $|\widehat{S}_\ell| \le q'^2 + 1$.

For readout: if $\Sigma^\ell \subseteq L(M')$, then every $w \in \widehat{S}_\ell$ satisfies $e_s^\top A_w f' = 1$, so Step 4 outputs `NONE`. If $\Sigma^\ell \setminus L(M') \neq \emptyset$, then taking $u = v = \varepsilon$ in the definition of $S_\ell$ gives $w^*_\ell \in S_\ell \subseteq \widehat{S}_\ell$. Every $w \in \widehat{S}_\ell$ preceding $w^*_\ell$ satisfies $w <_{\mathrm{lex}} w^*_\ell$, hence $w \in L(M')$ and $e_s^\top A_w f' = 1$, whereas $w^*_\ell$ satisfies $e_s^\top A_{w^*_\ell} f' = 0$. Thus Step 4 outputs $w^*_\ell$. $\square$

---

## 4. Implementing $\operatorname{Prune}$ in Logspace-Uniform Deterministic $\mathsf{NC}^2$

We give an explicit, division-free, logspace-uniform $\mathsf{NC}^2$ implementation of $\operatorname{Prune}(P)$ on $m$ candidates ($m \le \max(\sigma, d^2)$, $d = q'^2 + 1$) with $\{0, 1\}$-matrix column matrix $H = [\Phi(z_1) \cdots \Phi(z_m)] \in \{0, 1\}^{d \times m}$.

For each $a \in \{1, \dots, m\}$ in parallel, let $H_a := H[:, 1..a] \in \{0, 1\}^{d \times a}$. Then $z_a \in \operatorname{Prune}(P)$ if and only if $\operatorname{rank}_{\mathbb{Q}}(H_a) > \operatorname{rank}_{\mathbb{Q}}(H_{a-1})$ (with $\operatorname{rank}_{\mathbb{Q}}(H_0) := 0$).

**Lemma 4 (Gram Characteristic Polynomial Rank Identity).**
*Let $G_a := H_a H_a^\top \in \{0, 1, \dots, m\}^{d \times d}$ and $p_a(\lambda) := \det(\lambda I_d - G_a) = \sum_{j=0}^d c_{a, j} \lambda^j \in \mathbb{Z}[\lambda]$. Then:*
1. $\operatorname{rank}_{\mathbb{Q}}(H_a) = d - \min\{ j \in \{0, \dots, d\} : c_{a, j} \neq 0 \}$.
2. *Every coefficient satisfies $|c_{a, j}| \le (2 d m)^d$.*

*Proof.*
1. For any $x \in \mathbb{R}^d$, $G_a x = 0 \implies \|H_a^\top x\|_2^2 = x^\top H_a H_a^\top x = x^\top G_a x = 0 \implies H_a^\top x = 0$, and conversely $H_a^\top x = 0 \implies G_a x = 0$. Thus $\ker(G_a) = \ker(H_a^\top)$, so $\operatorname{rank}_{\mathbb{Q}}(G_a) = d - \dim\ker(G_a) = d - \dim\ker(H_a^\top) = \operatorname{rank}_{\mathbb{Q}}(H_a)$. Since $G_a$ is real symmetric, it is orthogonally diagonalizable over $\mathbb{R}$, so the algebraic multiplicity of eigenvalue $0$ in $p_a(\lambda)$ equals $\dim\ker(G_a) = d - \operatorname{rank}_{\mathbb{Q}}(H_a)$, which is precisely $\min\{j : c_{a, j} \neq 0\}$.
2. Expanding $\det(\lambda I_d - G_a)$ gives $c_{a, j} = (-1)^{d - j} \sum_{S \subseteq [d],\, |S|=j} \det(G_a[\bar{S}, \bar{S}])$. Every entry of $G_a$ lies in $[0, m]$, so every column of the $(d-j) \times (d-j)$ principal submatrix $G_a[\bar{S}, \bar{S}]$ has Euclidean norm $\le \sqrt{d-j}\, m \le \sqrt{d}\, m$. By Hadamard's inequality, $|\det(G_a[\bar{S}, \bar{S}])| \le (\sqrt{d}\, m)^{d-j} \le (\sqrt{d}\, m)^d$ (as $d, m \ge 1$). Summing over $\binom{d}{j} \le 2^d$ subsets yields $|c_{a, j}| \le 2^d d^{d/2} m^d \le (2 d m)^d$. $\square$

**Lemma 5 (Self-Contained Modular Zero Test via $\operatorname{lcm}$).**
*For every integer $T \ge 2$, $\operatorname{lcm}(1, 2, \dots, T) > 2^{T - 2}$. In particular, setting $B := \lceil \log_2(2 d m + 1) \rceil$ and $T := d B + 3$, any integer $c \in \mathbb{Z}$ with $|c| \le (2 d m)^d$ satisfies*
$$c = 0 \quad \Longleftrightarrow \quad \forall M \in \{2, 3, \dots, T\},\ \ c \equiv 0 \pmod{M}.$$

*Proof.* For any integer $r \ge 1$, consider $I_r := \int_0^1 x^r (1 - x)^r\, dx$. Since $0 \le x(1-x) \le \frac{1}{4}$ on $[0, 1]$ with strict inequality except at $x = \frac{1}{2}$, we have $0 < I_r < 4^{-r} = 2^{-2r}$. On the other hand, expanding $x^r(1-x)^r = \sum_{k=0}^r (-1)^k \binom{r}{k} x^{r+k}$ and integrating term by term gives $I_r = \sum_{k=0}^r (-1)^k \binom{r}{k} \frac{1}{r + k + 1}$. Multiplying by $L_{2r+1} := \operatorname{lcm}(1, 2, \dots, 2r+1)$ clears all denominators, so $L_{2r+1} \cdot I_r$ is a positive integer, hence $L_{2r+1} \ge 1/I_r > 2^{2r}$. For any $T \ge 2$: if $T = 2$ then $\operatorname{lcm}(1, 2) = 2 > 1 = 2^0$; if $T \ge 3$ let $r := \lfloor (T-1)/2 \rfloor \ge 1$, so $2r + 1 \le T$ and $2r \ge T - 2$, giving $\operatorname{lcm}(1, \dots, T) \ge L_{2r+1} > 2^{2r} \ge 2^{T - 2}$.

For $T = dB + 3 \ge 4$, we have $\operatorname{lcm}(1, \dots, T) > 2^{T - 2} = 2 \cdot 2^{dB} > 2(2dm)^d > |c|$. Hence $M \mid c$ for all $M \in \{2, \dots, T\}$ iff $\operatorname{lcm}(1, \dots, T) \mid c$, which holds iff $c = 0$. $\square$

**Parallel Complexity of $\operatorname{Prune}(P)$.**
Let $M_0 := q + \sigma + 2$ (independent of $n$). Then $d = q'^2 + 1 = O(q^2)$, $m \le \max(\sigma, d^2) = O(\sigma + q^4)$, and $T = dB + 3 = O(q^2 \log(q + \sigma + 2)) = \operatorname{poly}(M_0)$. Every modulus $M \in \{2, \dots, T\}$ has bit-length $b = O(\log T) = O(\log M_0)$.

For every $a \in \{1, \dots, m\}$ and every modulus $M \in \{2, \dots, T\}$ **in parallel**:
1. Compute $G_a \bmod M$: each entry $(G_a)[u, v] = \sum_{r=1}^a H[u, r] H[v, r] \in [0, m]$ is a sum of $a \le m$ bits (depth $O(\log m) = O(\log M_0)$), reduced modulo the $b$-bit integer $M$ (integer division/remainder is in logspace-uniform $\mathsf{TC}^0 \subseteq \mathsf{NC}^1$, depth $O(\log M_0)$).
2. Compute $(c_{a, d}, c_{a, d-1}, \dots, c_{a, 0})^\top \bmod M$ via **Berkowitz's division-free algorithm** (Berkowitz 1984) over the commutative ring $\mathbb{Z}/M\mathbb{Z}$:
   For each $r \in \{1, \dots, d\}$, write the trailing principal submatrix $G_a[r..d, r..d] = \bigl(\begin{smallmatrix} a_r & R_r \\ S_r & M_r \end{smallmatrix}\bigr)$ ($M_r$ of size $(d-r) \times (d-r)$) and form the $(d-r+2) \times (d-r+1)$ lower-triangular Toeplitz matrix $C_r$ over $\mathbb{Z}/M\mathbb{Z}$ with first column
   $$\big(1,\ -a_r,\ -R_r S_r,\ -R_r M_r S_r,\ \dots,\ -R_r M_r^{d-r-1} S_r\big)^\top \pmod{M}.$$
   Then $(c_{a, d}, c_{a, d-1}, \dots, c_{a, 0})^\top \equiv C_1 C_2 \cdots C_d \pmod{M}$.
   - All powers $M_r^k \bmod M$ ($0 \le k \le d - 2$, $1 \le r \le d - 1$) are computed in parallel by $\lceil \log_2 d \rceil$ repeated squarings and binary-bit composition over $\mathbb{Z}/M\mathbb{Z}$; each matrix multiplication sums $d$ products of $b$-bit integers and reduces modulo $M$ in depth $O(\log d + \log b) = O(\log M_0)$, giving depth $O(\log d \cdot \log M_0) = O(\log^2 M_0)$.
   - The product $C_1 C_2 \cdots C_d \bmod M$ is evaluated in a balanced binary tree of depth $\lceil \log_2 d \rceil$ of $(d+1) \times (d+1)$ matrix multiplications over $\mathbb{Z}/M\mathbb{Z}$, also in depth $O(\log d \cdot \log M_0) = O(\log^2 M_0)$.
3. For each $(a, j)$ in parallel, test $c_{a, j} = 0 \iff \bigwedge_{M=2}^T (c_{a, j} \bmod M = 0)$ in depth $O(\log T) = O(\log M_0)$, and read off $\operatorname{rank}_{\mathbb{Q}}(H_a) = d - \min\{j : c_{a, j} \neq 0\}$ in depth $O(\log d) = O(\log M_0)$.
4. Set $\mathrm{keep}[a] := \mathbf{1}[\operatorname{rank}_{\mathbb{Q}}(H_a) > \operatorname{rank}_{\mathbb{Q}}(H_{a-1})]$, compute prefix sums $\mathrm{pos}[a] := \sum_{r=1}^a \mathrm{keep}[r]$ in depth $O(\log m) = O(\log M_0)$, and write each kept $(z_a, A_{z_a})$ to output slot $\mathrm{pos}[a]$ in depth $O(\log m) = O(\log M_0)$ (word-copying of length-$\le n$ strings adds $O(1)$ gate depth and $O(m n \log(\sigma+2))$ size).

Every index and gate wiring is determined by $O(\log(n + M_0))$-bit arithmetic, so $\operatorname{Prune}$ is in **logspace-uniform deterministic $\mathsf{NC}^2$** with depth $O(\log^2(q + \sigma + 2))$ and size $\operatorname{poly}(n, q, \sigma)$.

---

## 5. Both Lexicographical Conventions on $\Sigma^{\le n}$ and Proof of Theorem 1

### 5.1 Shortlex Order on $\Sigma^{\le n}$

1. Trim $M$ to $M'$ (Section 2; if $s \notin Q'$, output $\varepsilon$).
2. Check $\ell = 0$: if $s \notin F'$, output $\varepsilon$.
3. Otherwise ($s \in F'$), run Step 1 and Step 2 of Section 3.3 once to precompute $\widehat{S}_{2^0}, \widehat{S}_{2^1}, \dots, \widehat{S}_{2^{k_{\max}}}$ in $k_{\max} = \lfloor \log_2 n \rfloor$ sequential calls to $\operatorname{Prune}$ (depth $O(\log(n+2) \cdot \log^2 M_0)$).
4. For all $\ell \in \{1, \dots, n\}$ **in parallel**, compute $\widehat{S}_\ell$ via the balanced binary merge tree of depth $\lceil \log_2(\lfloor \log_2 n \rfloor + 1) \rceil$ (depth $O(\log\log(n+2) \cdot \log^2 M_0)$) and run Step 4 readout to get $w^*_\ell \in \Sigma^\ell \cup \{\mathrm{NONE}\}$.
5. Output $w^*_{\ell^*}$ for the minimum $\ell^* \in \{1, \dots, n\}$ with $w^*_{\ell^*} \neq \mathrm{NONE}$ (or `NONE` if none exists), in depth $O(\log n)$.

By Proposition 1, this outputs the exact shortlex-first witness in $\Sigma^{\le n} \setminus L(M)$ in logspace-uniform deterministic $\mathsf{NC}^3$.

### 5.2 Dictionary Order on $\Sigma^{\le n}$

Under dictionary order ($\varepsilon < a_1 < a_1 a_1 < \dots < a_2$), if $s \notin Q'$ or $s \notin F'$, then $\varepsilon \notin L(M)$ is immediately the dictionary-first witness. Assume now $s \in F' \subseteq Q'$, $n \ge 1$, and $\sigma \ge 1$.

Introduce a fresh padding symbol $\perp \notin \Sigma$ ordered strictly before all letters of $\Sigma$ ($\perp < a_1 < a_2 < \dots < a_\sigma$), and set $\Sigma' := \Sigma \cup \{\perp\}$. Construct a finite automaton $M_{\mathrm{dict}} = (Q_{\mathrm{dict}}, \Sigma', \delta_{\mathrm{dict}}, s_{\mathrm{dict}}, F_{\mathrm{dict}})$ with $q' + 5$ states
$$Q_{\mathrm{dict}} \;:=\; \{s_{\mathrm{dict}}\} \;\sqcup\; Q' \;\sqcup\; \{q_{\mathrm{pad}}, d_0, d_1, d_2\}, \qquad F_{\mathrm{dict}} \;:=\; F' \cup \{q_{\mathrm{pad}}, d_2\},$$
where $s_{\mathrm{dict}}$ is a **fresh** start state with no incoming transitions (keeping $s_{\mathrm{dict}}$ distinct from $s \in Q'$ prevents any cycle returning to $s$ in $M'$ from re-entering the $d_0/d_1$ component), and transitions $\delta_{\mathrm{dict}}$ are defined by:
- From $s_{\mathrm{dict}}$:
  - on every $a \in \Sigma$: transitions to $\delta'(s, a) \cup \{d_0\}$;
  - on $\perp$: transitions to $\{q_{\mathrm{pad}}, d_1\}$ (since $s \in F'$).
- On $Q'$ (copy of $M'$):
  - for $p \in Q'$ and $a \in \Sigma$: transitions to $\delta'(p, a)$;
  - for $p \in F'$: transition $p \xrightarrow{\perp} q_{\mathrm{pad}}$ (and no $\perp$-transition from $p \in Q' \setminus F'$).
- On $q_{\mathrm{pad}}$: self-loop $q_{\mathrm{pad}} \xrightarrow{\perp} q_{\mathrm{pad}}$ (no transitions on $\Sigma$).
- On $\{d_0, d_1, d_2\}$ (total DFA $D_{\mathrm{bad}}$ recognizing $(\Sigma')^* \perp \Sigma (\Sigma')^*$):
  - $d_0 \xrightarrow{a} d_0$ ($a \in \Sigma$), $d_0 \xrightarrow{\perp} d_1$;
  - $d_1 \xrightarrow{\perp} d_1$, $d_1 \xrightarrow{a} d_2$ ($a \in \Sigma$);
  - $d_2 \xrightarrow{x} d_2$ ($x \in \Sigma'$).

**Lemma 6 (Unambiguity and Order-Preserving Bijection of $M_{\mathrm{dict}}$).**
1. *$M_{\mathrm{dict}}$ is unambiguous on all of $(\Sigma')^*$ (every nonempty string $z \in (\Sigma')^+$ has at most one accepting run, and $\varepsilon$ is rejected since $s_{\mathrm{dict}} \notin F_{\mathrm{dict}}$).*
2. *The padding map $\operatorname{pad} : \Sigma^{\le n} \to (\Sigma')^n$, $\operatorname{pad}(w) := w \perp^{n - |w|}$, is a strictly order-preserving bijection from $(\Sigma^{\le n}, <_{\mathrm{dict}})$ onto $((\Sigma')^n \setminus L(D_{\mathrm{bad}}), <_{\mathrm{lex}})$.*
3. *For every $w \in \Sigma^{\le n}$, $\operatorname{pad}(w) \in L(M_{\mathrm{dict}}) \iff w \in L(M)$, whereas every $z \in (\Sigma')^n \cap L(D_{\mathrm{bad}})$ lies in $L(M_{\mathrm{dict}})$.*

*Proof.*
1. Let $z \in (\Sigma')^+$. Since $s_{\mathrm{dict}}$ has no incoming transitions, every run on $z$ stays either in $Q' \cup \{q_{\mathrm{pad}}\}$ (the "$M_{\mathrm{pad}}$ branch") or in $\{d_0, d_1, d_2\}$ (the "$D_{\mathrm{bad}}$ branch") after its first step.
   - If $z$ contains $\perp$ followed somewhere later by some $a \in \Sigma$ (i.e. $z \in (\Sigma')^* \perp \Sigma (\Sigma')^*$): no run in $M_{\mathrm{pad}}$ can survive past $a$ because $\perp$ leads exclusively to $q_{\mathrm{pad}}$, which has no outgoing transitions on $\Sigma$; meanwhile $D_{\mathrm{bad}}$ is a total DFA with a unique run on $z$, ending in $d_2 \in F_{\mathrm{dict}}$. Thus $z$ has exactly $1$ accepting run.
   - If $z \in \Sigma^* \perp^*$: the unique run in $D_{\mathrm{bad}}$ stays in $\{d_0, d_1\}$ and rejects. Write $z = w \perp^r$ uniquely with $w \in \Sigma^*$ and $r \ge 0$ ($|w| + r \ge 1$).
     - If $w = \varepsilon$ ($z = \perp^r$, $r \ge 1$): the unique accepting run is $s_{\mathrm{dict}} \xrightarrow{\perp} q_{\mathrm{pad}} \xrightarrow{\perp^{r-1}} q_{\mathrm{pad}}$ (and $\varepsilon \in L(M)$ since $s \in F'$).
     - If $|w| \ge 1$ and $r = 0$: accepting runs in $M_{\mathrm{pad}}$ biject with accepting runs of $M'$ on $w$ (replacing the first step $s \xrightarrow{w_1} p_1$ by $s_{\mathrm{dict}} \xrightarrow{w_1} p_1$), so there is $1$ if $w \in L(M')$ and $0$ otherwise.
     - If $|w| \ge 1$ and $r \ge 1$: any accepting run in $M_{\mathrm{pad}}$ must read $w$ to some state $p \in F'$ (via a run of $M'$ on $w$) and then deterministically follow $p \xrightarrow{\perp} q_{\mathrm{pad}} \xrightarrow{\perp^{r-1}} q_{\mathrm{pad}}$; again these biject with accepting runs of $M'$ on $w$, giving $1$ if $w \in L(M')$ and $0$ otherwise.
2. $(\Sigma')^n \setminus L(D_{\mathrm{bad}}) = (\Sigma^* \perp^*) \cap (\Sigma')^n = \{\operatorname{pad}(w) : w \in \Sigma^{\le n}\}$. For distinct $u, v \in \Sigma^{\le n}$: if $u$ and $v$ differ at some index $i \le \min(|u|, |v|)$, the first such index orders $u, v$ identically in $<_{\mathrm{dict}}$ and in $<_{\mathrm{lex}}$ on $\operatorname{pad}(u), \operatorname{pad}(v)$; if $u$ is a proper prefix of $v$, then $u <_{\mathrm{dict}} v$ and at index $|u|+1$ we have $\operatorname{pad}(u)_{|u|+1} = \perp < v_{|u|+1} = \operatorname{pad}(v)_{|u|+1}$, so $\operatorname{pad}(u) <_{\mathrm{lex}} \operatorname{pad}(v)$.
3. Immediate from the two cases in (1). $\square$

Constructing $M_{\mathrm{dict}}$ takes $O(1)$ depth in logspace. Trimming $M_{\mathrm{dict}}$ (Section 2, $\le q' + 5$ states), running our fixed-length $\mathsf{NC}^3$ algorithm at $\ell = n$ (Section 3.3–4), and stripping trailing $\perp$ symbols from the returned word $z^* \in (\Sigma')^n$ (or outputting `NONE`) yields the exact dictionary-first witness in $\Sigma^{\le n} \setminus L(M)$ in logspace-uniform deterministic $\mathsf{NC}^3$. This completes the proof of **Theorem 1**. $\square$

---

## 6. Proof of Corollary 1 (UFA Equivalence and Rational Weighted Automata)

1. **UFA equivalence witness (shortlex and dictionary order):** Handle $\ell = 0$ directly: if $\mathbf{1}[s_1 \in F_1] \neq \mathbf{1}[s_2 \in F_2]$, output $\varepsilon$ (valid under both shortlex and dictionary order); if $n = 0$ or $\sigma = 0$, output `NONE`. Otherwise ($n \ge 1, \sigma \ge 1$), trim $M_1, M_2$ to $M'_1, M'_2$ with $q'_1, q'_2$ states and $0$-$1$ transition matrices $A^{(1)}_a, A^{(2)}_a$ (taking $q'_i := 0$ and the empty vector when $L(M_i) = \emptyset$; if $q'_1 = q'_2 = 0$, then $L(M_1) = L(M_2) = \emptyset$, so output `NONE`). Set $d := q_1'^2 + q_2'^2 \ge 1$ and embed each word $z \in \Sigma^*$ as $\Phi(z) := (\operatorname{vec}(A^{(1)}_z), \operatorname{vec}(A^{(2)}_z)) \in \{0, 1\}^d$. For every $u, v \in \Sigma^*$, the linear functional
   $$L_{u, v}(\operatorname{vec}(X), \operatorname{vec}(Y)) := e_{s_1}^\top A^{(1)}_u X A^{(1)}_v f'_1 - e_{s_2}^\top A^{(2)}_u Y A^{(2)}_v f'_2$$
   (omitting any term with $q'_i = 0$) evaluates on $\Phi(z)$ to $\mathbf{1}[uzv \in L(M_1)] - \mathbf{1}[uzv \in L(M_2)] \in \{-1, 0, +1\}$, which is $0$ iff $uzv \notin L(M_1) \triangle L(M_2)$ and nonzero iff $uzv \in L(M_1) \triangle L(M_2)$. Lemmas 2–5 and Proposition 1 carry through verbatim with $d = q_1'^2 + q_2'^2$ (fixed-length readout checks $e_{s_1}^\top A^{(1)}_w f'_1 \neq e_{s_2}^\top A^{(2)}_w f'_2$).
   - *Shortlex order:* Run fixed-length readout in parallel for $\ell = 1, \dots, n$ and take the smallest $\ell$ with a distinguishing word. By Schützenberger's theorem (Stearns–Hunt 1985; Tzeng 1992; Kiefer 2020 Thm. 2.3), $L(M_1) \neq L(M_2)$ implies a witness of length $\le q_1 + q_2 - 1$, so setting $n = q_1 + q_2 - 1$ decides equivalence and outputs the unique shortlex-first counterexample in logspace-uniform deterministic $\mathsf{NC}^3$.
   - *Dictionary order:* Extend $\Sigma' := \Sigma \cup \{\perp\}$ ($\perp < a_1 < \dots < a_\sigma$). For each $i \in \{1, 2\}$ with $q'_i > 0$, form $M_{i, \mathrm{pad}}$ ($q'_i + 1$ states) by adding a fresh accepting state $q_{\mathrm{pad}, i}$ with transitions $p \xrightarrow{\perp} q_{\mathrm{pad}, i}$ for every $p \in F'_i$ and self-loop $q_{\mathrm{pad}, i} \xrightarrow{\perp} q_{\mathrm{pad}, i}$ (no outgoing transitions on $\Sigma$); if $q'_i = 0$, keep $M_{i, \mathrm{pad}}$ empty. Because $M'_i$ is unambiguous and $q_{\mathrm{pad}, i}$ has no transitions on $\Sigma$, each $M_{i, \mathrm{pad}}$ is unambiguous on all of $(\Sigma')^*$. Every $z \in (\Sigma')^n \setminus \Sigma^* \perp^*$ is rejected by **both** $M_{1, \mathrm{pad}}$ and $M_{2, \mathrm{pad}}$ (no $D_{\mathrm{bad}}$ component is needed), while for $z = \operatorname{pad}(w) = w \perp^{n - |w|}$ ($w \in \Sigma^{\le n}$), $z \in L(M_{i, \mathrm{pad}}) \iff w \in L(M_i)$. Running the fixed-length $\ell = n$ procedure on $(M_{1, \mathrm{pad}}, M_{2, \mathrm{pad}})$ (after trimming) and stripping trailing $\perp$s outputs the exact dictionary-first witness in $\Sigma^{\le n} \cap (L(M_1) \triangle L(M_2))$.

2. **General rational weighted automata (shortlex and dictionary order):** Let $\mathcal{A} = (q, \Sigma, \{A_a\}_{a \in \Sigma}, \alpha, \eta)$ over $\mathbb{Q}$ have rational entries with $b$-bit integer numerators and denominators, and let $n$ be in unary. Handle $\ell = 0$ directly: if $\alpha^\top \eta \neq 0$, output $\varepsilon$ (and if $n = 0$ or $\sigma = 0$, output `NONE`). Assume $n \ge 1, \sigma \ge 1, q \ge 1$. Clear denominators by multiplying every $A_a$ by $D := \prod_{a, i, j} \operatorname{denom}(A_a[i, j]) > 0$ (and $\alpha, \eta$ by $D_\alpha := \prod_i \operatorname{denom}(\alpha[i]) > 0$, $D_\eta := \prod_j \operatorname{denom}(\eta[j]) > 0$), computable via iterated integer multiplication in logspace-uniform $\mathsf{TC}^0 \subseteq \mathsf{NC}^1$ (Chiu–Davida–Litow 2001; Hesse–Allender–Barrington 2002). Writing $\tilde{A}_a := D A_a \in \mathbb{Z}^{q \times q}$, $\tilde{\alpha} := D_\alpha \alpha \in \mathbb{Z}^q$, $\tilde{\eta} := D_\eta \eta \in \mathbb{Z}^q$, every entry of $\tilde{A}_a$ and $\tilde{\eta}$ has magnitude $< 2^{B_0}$ where $B_0 := (q^2 \sigma + 1) b \ge (q + 1) b$, and for every word $z$ of length $\ell \le n$, every entry of $\tilde{A}_z$ has magnitude $< q^{\ell - 1} 2^{\ell B_0} \le 2^{B_n}$ where $B_n := n (B_0 + \lceil \log_2(q+1) \rceil) = \operatorname{poly}(n, q, \sigma, b)$.

   Embed $\Phi(z) := \operatorname{vec}(\tilde{A}_z) \in \mathbb{Z}^{q^2}$ ($d := q^2$). Since $\tilde{\alpha}^\top \tilde{A}_{uzv} \tilde{\eta} = D_\alpha D_\eta D^{|uzv|} \llbracket \mathcal{A} \rrbracket(uzv)$ with $D_\alpha D_\eta D^{|uzv|} > 0$, the linear functional $L_{u, v}(\operatorname{vec}(X)) := \tilde{\alpha}^\top \tilde{A}_u X \tilde{A}_v \tilde{\eta}$ vanishes on $\Phi(z)$ iff $\llbracket \mathcal{A} \rrbracket(uzv) = 0$. In $\operatorname{Prune}(P)$ on $m \le \max(\sigma, q^4)$ candidates of length $\le n$, the Gram matrix $G_a = H_a H_a^\top$ has integer entries of magnitude $\le m \cdot 2^{2 B_n}$, so by Lemma 4(2) every characteristic polynomial coefficient satisfies $|c_{a, j}| \le (2 d m \cdot 2^{2 B_n})^d$. Hence taking $T := d(\lceil \log_2(2 d m + 1) \rceil + 2 B_n) + 3 = \operatorname{poly}(n, q, \sigma, b)$, Lemma 5 gives $c_{a, j} = 0 \iff \forall M \in \{2, \dots, T\},\ c_{a, j} \equiv 0 \pmod M$, with each modulus $M$ having $O(\log(n q \sigma b))$ bits. Reducing the $B_n$-bit integer entries of $\tilde{A}_z$ modulo $M$ and running Berkowitz over $\mathbb{Z}/M\mathbb{Z}$ takes depth $O(\log^2(n q \sigma b))$ in logspace-uniform $\mathsf{NC}^2$, and $O(\log(n+2))$ doubling/composition rounds keep total depth $O(\log(n+2) \cdot \log^2(n q \sigma b)) \subseteq \mathsf{NC}^3$.
   - *Shortlex order:* Evaluate fixed-length readout in parallel for $\ell = 1, \dots, n$ and pick the smallest $\ell$ with a nonzero witness. For two rational/probabilistic automata $\mathcal{A}_1, \mathcal{A}_2$ of sizes $q_1, q_2$, applying this to $\mathcal{A} := \mathcal{A}_1 - \mathcal{A}_2$ with $n = q_1 + q_2 - 1$ (Kiefer 2020 Thm. 2.3) outputs the unique shortlex-first counterexample in logspace-uniform deterministic $\mathsf{NC}^3$.
   - *Dictionary order:* Over $\Sigma' := \Sigma \cup \{\perp\}$ ($\perp < a_1 < \dots < a_\sigma$), form the $(q + 1)$-state integer automaton $\tilde{\mathcal{A}}_{\mathrm{pad}}$ with $\tilde{A}_{\mathrm{pad}, a} := \bigl(\begin{smallmatrix} \tilde{A}_a & 0 \\ 0 & 0 \end{smallmatrix}\bigr)$ ($a \in \Sigma$), $\tilde{A}_{\mathrm{pad}, \perp} := \bigl(\begin{smallmatrix} 0 & \tilde{\eta} \\ 0 & 1 \end{smallmatrix}\bigr)$, $\tilde{\alpha}_{\mathrm{pad}} := (\tilde{\alpha}^\top, 0)^\top$, and $\tilde{\eta}_{\mathrm{pad}} := (\tilde{\eta}^\top, 1)^\top$. Notice $\tilde{A}_{\mathrm{pad}, \perp} \tilde{A}_{\mathrm{pad}, a} = 0$ for all $a \in \Sigma$, so $\tilde{\alpha}_{\mathrm{pad}}^\top \tilde{A}_{\mathrm{pad}, z} \tilde{\eta}_{\mathrm{pad}} = 0$ for every $z \in (\Sigma')^n \setminus \Sigma^* \perp^*$. On $z = \operatorname{pad}(w) = w \perp^r$ ($w \in \Sigma^{\le n}, r = n - |w| \ge 0$), since $\tilde{A}_{\mathrm{pad}, \perp} \tilde{\eta}_{\mathrm{pad}} = \tilde{\eta}_{\mathrm{pad}}$, we have $\tilde{\alpha}_{\mathrm{pad}}^\top \tilde{A}_{\mathrm{pad}, w \perp^r} \tilde{\eta}_{\mathrm{pad}} = \tilde{\alpha}^\top \tilde{A}_w \tilde{\eta} = D_\alpha D_\eta D^{|w|} \llbracket \mathcal{A} \rrbracket(w)$, which vanishes iff $\llbracket \mathcal{A} \rrbracket(w) = 0$. Every entry of $\tilde{A}_{\mathrm{pad}, x}$ ($x \in \Sigma'$) still has magnitude $< 2^{B_0}$ (so replacing $q$ by $q + 1$ keeps all bit-length bounds polynomial). Running the fixed-length $\ell = n$ procedure on $\tilde{\mathcal{A}}_{\mathrm{pad}}$ and stripping trailing $\perp$s yields the exact dictionary-first word $w^* \in \Sigma^{\le n}$ with $\llbracket \mathcal{A} \rrbracket(w^*) \neq 0$ in logspace-uniform deterministic $\mathsf{NC}^3$. $\square$

---

## 7. Remarks on Extensions and Scope

- **Multiple initial states and $\varepsilon$-transitions:** If a UFA is specified with a set of initial states $I \subseteq Q$, replace $e_s^\top$ by $\mathbf{1}_I^\top$ throughout (Lemma 1 and all subsequent lemmas hold identically; in $M_{\mathrm{dict}}$, $s_{\mathrm{dict}}$ transitions to $\bigcup_{s \in I} \delta'(s, a) \cup \{d_0\}$ on $a \in \Sigma$, and to $\{q_{\mathrm{pad}}, d_1\}$ on $\perp$ iff $I \cap F' \neq \emptyset$). If $\varepsilon$-transitions are allowed in a trim UFA $M'$, unambiguity forbids $\varepsilon$-cycles and parallel $\varepsilon$-paths on $Q'$, so $A_\varepsilon$ is nilpotent on $Q'$ and its $\varepsilon$-closure $E^* := \sum_{k=0}^{q'-1} A_\varepsilon^k = (I_{q'} - A_\varepsilon)^{-1} \in \{0, 1\}^{q' \times q'}$ equals the Boolean transitive closure of $A_\varepsilon$ (computable in $\mathsf{NL} \subseteq \mathsf{NC}^2$). Replacing $A_a$ by $A'_a := A_a E^*$ and $e_s^\top$ by $v_0^\top := e_s^\top E^*$ (leaving $f'$ unchanged) preserves the exact run count $v_0^\top A'_{w_1} \cdots A'_{w_\ell} f' = e_s^\top E^* A_{w_1} E^* \cdots A_{w_\ell} E^* f' \in \{0, 1\}$ for every $w \in \Sigma^*$ (removing $\varepsilon$-transitions without double-counting intermediate $\varepsilon$-paths).
- **Role of unary $n$:** Unary encoding of $n$ is essential both to output the explicit length-$\le n$ witness in polynomial size and to ensure $\log n$ doubling rounds are polylogarithmic in the input size.
- **Exact mechanical verification:** `verify.py` verifies every lemma and algorithm end-to-end using exact integer / `Fraction` arithmetic (zero floats), including explicit modular Berkowitz over $\mathbb{Z}/M\mathbb{Z}$ ($M = 2, \dots, T$), Lemma 5's $\operatorname{lcm}$ inequality, shortlex and dictionary order (`M_dict` unambiguity check), all boundary edge cases, exponential-$K$ branching UFAs, 100 random trim UFAs, UFA inequivalence (shortlex and dictionary), rational weighted automata with negative/fractional entries (shortlex and dictionary), and $\varepsilon$-transition elimination via $A_a E^*, e_s^\top E^*$.
