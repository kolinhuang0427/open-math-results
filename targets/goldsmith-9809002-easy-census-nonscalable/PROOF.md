# Proof of Statement `(S)` in Goldsmith–Ogihara–Rothe (`arXiv:cs/9809002v1`)

> **Verification status:** Written proof (not peer review); all finite combinatorial lemmas, binary-search reductions, oracle encoding bounds, and stage counting inequalities are independently verified in exact integer/rational arithmetic by `verify.py`.

## Main Theorem (Statement `(S)`)

**Primary Source:** Judy Goldsmith, Mitsunori Ogihara, and Jörg Rothe, *"Tally NP Sets and Easy Census Functions"*, `arXiv:cs/9809002v1` (MFCS 1998, LNCS 1450:483–492; *Information and Computation* 158(1):29–52, 2000), Section 5 (*Oracle Results*), `main.tex` ll. 2276–2295:

> **Theorem (Statement `(S)`).** *There exists an oracle $E \subseteq \{0,1\}^*$ such that all sets in $\mathrm{P}^E$ have a census function computable in $\mathrm{FP}^E$, but $E \in \mathrm{P}^E$ is not $E$-scalable.*

Moreover, the constructed oracle $E$ is unconditionally nonsparse (matching the authors' remark at `main.tex` ll. 2293–2295) and satisfies $\#\mathrm{P}_1^E \subseteq \mathrm{FP}^E$.

---

## 1. Definitions and Machine Conventions

We adhere verbatim to the definitions in `arXiv:cs/9809002v1` (`main.tex` ll. 960–1214):

1. **Alphabet and ordering (`ll. 960–1003`).** Fix $\Sigma = \{0, 1\}$. Let $\epsilon$ denote the empty string, $|x|$ the length of $x \in \Sigma^*$, $\Sigma^n = \{0,1\}^n$, $\Sigma^{\le n} = \bigcup_{k=0}^n \Sigma^k$, $L^{=n} = L \cap \Sigma^n$, and $L^{\le n} = L \cap \Sigma^{\le n}$. Let $\le$ denote the standard (length-lexicographic / shortlex) order on $\Sigma^*$:
   $$u \le v \iff |u| < |v| \quad \text{or} \quad \big(|u| = |v| \text{ and } u \text{ precedes or equals } v \text{ lexicographically}\big).$$
   Under $\le$, $(\Sigma^*, \le)$ has order type $\omega$, and for every $L \ge 0$, $\{y \in \Sigma^* : y \le 1^L\} = \Sigma^{\le L}$ has size $2^{L+1} - 1$.

2. **Join (`l. 2056`).** For sets $A, T \subseteq \Sigma^*$, define
   $$A \oplus T := \{0x \mid x \in A\} \cup \{1y \mid y \in T\}.$$

3. **Census function (`ll. 977–988`).** For any $L \subseteq \Sigma^*$, the census function $\mathrm{census}_L : \{1\}^* \to \mathbb{N}$ is defined by $\mathrm{census}_L(1^n) := |L^{=n}|$ for all $n \ge 0$ (where $1^0 = \epsilon$). Note that if $\mathrm{census}_L \in \mathrm{FP}^E$, then the cumulative variant $1^n \mapsto |L^{\le n}| = \sum_{r=0}^n |L^{=r}|$ is also in $\mathrm{FP}^E$ (and conversely via subtraction).

4. **$\mathrm{P}^E$-isomorphism, $\mathrm{FP}^E$-rankability, and $E$-scalability (`ll. 1169–1214`).**
   - A bijection $\phi : \Sigma^* \to \Sigma^*$ is a **$\mathrm{P}^E$-isomorphism** if both $\phi$ and $\phi^{-1}$ are computable in $\mathrm{FP}^E$. Two sets $L_1, L_2 \subseteq \Sigma^*$ are $\mathrm{P}^E$-isomorphic if there exists a $\mathrm{P}^E$-isomorphism $\phi$ with $\phi(L_1) = L_2$.
   - The **ranking function** of a language $R \subseteq \Sigma^*$ is $r_R : \Sigma^* \to \mathbb{N}$ defined for every $y \in \Sigma^*$ by
     $$r_R(y) := |\{z \in R \mid z \le y\}|.$$
     A set $R$ is **rankable in $\mathrm{FP}^E$** if $r_R \in \mathrm{FP}^E$ (with natural numbers written in standard binary notation over $\Sigma = \{0,1\}$).
   - A set $L \subseteq \Sigma^*$ is **$E$-scalable** if it is $\mathrm{P}^E$-isomorphic to some set $R$ that is rankable in $\mathrm{FP}^E$.

5. **Oracle Turing machines and polynomial clocks.** Deterministic oracle transducers and decision machines have a dedicated write-only oracle query tape and (for transducers) a write-only output tape, both initially empty, writing at most one symbol per computation step. Consequently, if a deterministic oracle machine $T^E(z)$ runs for at most $t$ steps on input $z$, then:
   - every oracle query $q$ asked during the computation satisfies $|q| \le t$,
   - the output string satisfies $|T^E(z)| \le t$, and
   - at most $t$ oracle queries are made in total.

**Lemma 1 (Common Strictly Increasing Polynomial Clock).** *For any three polynomials $p_1, p_2, p_3 : \mathbb{N} \to \mathbb{N}$, there exists an integer $c \ge 1$ such that the polynomial $p(n) := n^c + c$ satisfies:*
1. *$p(n) \ge \max(p_1(n), p_2(n), p_3(n))$ for all $n \ge 0$,*
2. *$p(n) \ge n + 1$ for all $n \ge 0$, and*
3. *$p$ is strictly increasing on $\mathbb{N}$.*

*Proof.* Write each $p_r(n) = \sum_{\ell=0}^{d_r} a_{r,\ell} n^\ell$ with $a_{r,\ell} \in \mathbb{N}$. Let $d := \max(d_1, d_2, d_3)$, $S := \max_{r \in \{1,2,3\}} \sum_{\ell=0}^{d_r} a_{r,\ell}$, and $c := \max(d + S, 1)$. For $n = 0$, $p_r(0) \le S \le c = 0^c + c$. For $n = 1$, $p_r(1) \le S \le c < 1^c + c$. For $n \ge 2$, using $S \le 2^S \le n^S$, we have
$$p_r(n) \le S \cdot n^d \le n^S \cdot n^d = n^{d + S} \le n^c < n^c + c.$$
Properties (2) and (3) hold immediately for every $c \ge 1$. $\square$

---

## 2. The Sparse Census-Encoding Oracle $T(A)$

Following the architecture of Theorem 5.1 (`thm:easy-rank`, `main.tex` ll. 2019–2112), we define a deterministic operator $A \mapsto T(A)$ purely over $\Sigma = \{0,1\}$ (avoiding any auxiliary delimiter symbols) that forces every $\mathrm{P}^{E(A)}$ set to have an $\mathrm{FP}^{E(A)}$-computable census function (and $\#\mathrm{P}_1^{E(A)} \subseteq \mathrm{FP}^{E(A)}$) for **every** choice of $A \subseteq \Sigma^*$.

### 2.1 Explicit 4-Tuple Bijection

Let $\mathbb{N}_+ = \{1, 2, 3, \dots\}$ and define the Cantor pairing function $\pi_2 : \mathbb{N}_+^2 \to \mathbb{N}_+$ by
$$\pi_2(a, b) := \frac{(a + b - 2)(a + b - 1)}{2} + a.$$
Then $\pi_2$ is a polynomial-time computable and invertible bijection satisfying $\pi_2(a, b) \ge \max(a, b)$ for all $a, b \ge 1$: indeed, writing $s = a + b \ge 2$, we have $\pi_2(1,1) = 1$, $\pi_2(1,2) = 2$, $\pi_2(2,1) = 3$, and for $s \ge 4$, $\frac{(s-2)(s-1)}{2} \ge s - 1 \ge \max(a,b)$ since $(s-2)(s-1) - 2(s-1) = (s-4)(s-1) \ge 0$.

Define $\pi_4 : \mathbb{N}_+^4 \to \mathbb{N}_+$ by
$$\langle i, r, q, j \rangle := \pi_4(i, r, q, j) := \pi_2\big(\pi_2(\pi_2(i, r), q),\, j\big).$$
Then $\pi_4$ is a polynomial-time computable and invertible bijection satisfying:
- $\langle i, r, q, j \rangle \ge \max(i, r, q, j) \ge j$ for all $i, r, q, j \ge 1$, and
- for any fixed $i \ge 1$ and polynomials $q(n), j(n)$, $\langle i, n + 1, q(n), j(n) \rangle$ is bounded by a polynomial in $n$.

### 2.2 Inductive Construction of $T(A)$

Fix a standard effective enumeration $M_1^{(\cdot)}, M_2^{(\cdot)}, \dots$ of all deterministic oracle Turing machines taking a pair of binary strings $(u, y) \in \Sigma^* \times \Sigma^*$ on two read-only input tapes. For any integer $v \ge 0$, let $\mathrm{bin}(v) \in \{0,1\}^*$ denote its canonical binary representation (with $\mathrm{bin}(0) = \text{"0"}$ of length $1$, and no leading zeros for $v \ge 1$).

Given any base set $A \subseteq \Sigma^*$, we define $T(A) \subseteq \Sigma^*$ and $E(A) := A \oplus T(A)$ inductively by length $L \ge 0$:
- $T(A)^{= 0} := \emptyset$ and $T(A)^{= 1} := \emptyset$.
- For each integer $m \ge 1$ (determining length $L = m + 1 \ge 2$), let $(i, r, q, j) := \pi_4^{-1}(m) \in \mathbb{N}_+^4$ and $n := r - 1 \ge 0$.
  - If $q \ge j$, set $T(A)^{= m + 1} := \emptyset$.
  - If $1 \le q < j$, define
    $$v_m(A) := \big|\big\{ y \in \{0, 1\}^q \;\big|\; M_i^{E(A)}(1^n, y) \text{ halts and accepts within } j - 1 \text{ steps} \big\}\big|.$$
    Let $L_m := |\mathrm{bin}(v_m(A))|$ and set
    $$T(A)^{= m + 1} := \big\{ 1^k 0^{m - k} b \;\big|\; 1 \le k \le L_m \text{ and the } k\text{-th bit of } \mathrm{bin}(v_m(A)) \text{ is } b \big\}.$$

**Lemma 2 (Well-Definedness and Prefix Dependence).** *For every $A \subseteq \Sigma^*$, $T(A)$ is uniquely well-defined. Moreover, for every $L \ge 1$, $T(A)^{\le L}$ depends only on $A^{\le L - 3}$ (with $A^{\le k} := \emptyset$ for $k < 0$).*

*Proof.* We induct on $L \ge 0$. For $L \in \{0, 1\}$, $T(A)^{=L} = \emptyset$. For $L = m + 1 \ge 2$ with $(i, r, q, j) = \pi_4^{-1}(m)$ and $1 \le q < j$: every computation of $M_i^{E(A)}(1^n, y)$ simulated for at most $j - 1$ steps can only ask oracle queries $u \in \Sigma^*$ of length $|u| \le j - 1 \le m - 1$ (since $j \le \pi_4(i, r, q, j) = m$). For $E(A) = A \oplus T(A)$:
- $\epsilon \notin E(A)$;
- a query $u = 0x$ with $|u| \le m - 1$ inspects $x \in A$ with $|x| = |u| - 1 \le m - 2 = L - 3$;
- a query $u = 1y$ with $|u| \le m - 1$ inspects $y \in T(A)$ with $|y| = |u| - 1 \le m - 2 = L - 3$.

Hence $v_m(A)$ depends solely on $A^{\le L - 3}$ and $T(A)^{\le L - 3}$. Furthermore, $0 \le v_m(A) \le 2^q$, so $1 \le L_m \le q + 1 \le j \le m$, which ensures $m - k \ge 0$ for all $1 \le k \le L_m$ and $|1^k 0^{m-k} b| = k + (m - k) + 1 = m + 1 = L$. Note also that $(k, b) \mapsto 1^k 0^{m-k} b$ is injective on $\{1, \dots, m\} \times \{0, 1\}$ (the last bit determines $b$, and the count of leading `1`s in the remaining $m$-bit prefix $1^k 0^{m-k}$ determines $k$). By strong induction on $L$, $T(A)^{\le L}$ is uniquely determined by $A^{\le L - 3}$. $\square$

**Lemma 3 (Sparsity and Configuration Count).** *For every $A \subseteq \Sigma^*$ and every $L \ge 1$:*
1. $|T(A)^{\le L}| \le \frac{L(L-1)}{2}$, *so $T(A)$ is sparse.*
2. *As $A$ ranges over all subsets of $\Sigma^*$, the prefix $T(A)^{\le L}$ takes at most $2^{L(L-1)/2}$ distinct values.*

*Proof.* For $L = 1$, $T(A)^{\le 1} = \emptyset$, giving size $0$ and $1 = 2^0$ value. For $L \ge 2$ and each $m \in \{1, \dots, L-1\}$:
- Since $L_m \le m$, we have $|T(A)^{= m+1}| \le m$, hence $|T(A)^{\le L}| = \sum_{m=1}^{L-1} |T(A)^{= m+1}| \le \sum_{m=1}^{L-1} m = \frac{L(L-1)}{2}$.
- Let $(i, r, q, j) = \pi_4^{-1}(m)$. If $q \ge j$, $T(A)^{= m+1} = \emptyset$ has $1 \le 2^m$ possibility. If $1 \le q < j$, then $m \ge j \ge q + 1 \ge 2$ and $q \le m - 1$, so $v_m(A) \in \{0, 1, \dots, 2^q\}$ takes at most $2^q + 1 \le 2^{m-1} + 1 \le 2^m$ values, and $T(A)^{= m+1}$ is completely determined by $v_m(A)$.

Taking the product over $m = 1, \dots, L-1$, the number of distinct prefixes $T(A)^{\le L}$ is at most $\prod_{m=1}^{L-1} 2^m = 2^{L(L-1)/2}$. $\square$

**Lemma 4 (Easy Census Functions for Every $A$).** *For every $A \subseteq \Sigma^*$, letting $E := E(A) = A \oplus T(A)$:*
1. $E \in \mathrm{P}^E$.
2. *Every language $L \in \mathrm{P}^E$ has $\mathrm{census}_L \in \mathrm{FP}^E$ (and in fact $\#\mathrm{P}_1^E \subseteq \mathrm{FP}^E$).*

*Proof.* (1) Given $x \in \Sigma^*$, a deterministic oracle machine queries $x \in E$ and outputs the answer in linear time.

(2) Let $L \in \mathrm{P}^E$ be decided by a deterministic oracle Turing machine $M^E$ running in time at most $p(|y|) = |y|^c + c$ (using Lemma 1, so $p(n) \ge n + 1$ for all $n \ge 0$). Let $M_i^{(\cdot)}$ be the machine in our enumeration that ignores its first input tape $u$ and simulates $M^{(\cdot)}$ step-for-step on its second input tape $y$. For any $n \ge 1$ and $y \in \{0, 1\}^n$, $M_i^E(1^n, y)$ halts within $p(n)$ steps and accepts iff $y \in L$.

Consider the deterministic oracle transducer $C^E$ that on input $1^n$:
- If $n = 0$ (input $\epsilon$): simulate $M^E(\epsilon)$ directly in $O(1)$ steps and output `"1"` if it accepts, `"0"` otherwise. This equals $|L^{=0}| = \mathrm{census}_L(\epsilon)$.
- If $n \ge 1$: compute $q := n \ge 1$, $j := p(n) + 1 > q$, and $m := \langle i, n + 1, q, j \rangle$ in $\mathrm{poly}(n)$ time. By definition of $T(A)^{= m+1}$,
  $$v_m(A) = \big|\big\{ y \in \{0, 1\}^n \;\big|\; M_i^E(1^n, y) \text{ accepts within } p(n) \text{ steps} \big\}\big| = |L^{=n}| = \mathrm{census}_L(1^n).$$
  For $k = 1, 2, \dots, n + 1$, $C^E$ queries both $1 \cdot 1^k 0^{m-k} 0 \in E$ and $1 \cdot 1^k 0^{m-k} 1 \in E$ (each of length $m + 2 = \mathrm{poly}(n)$). By injectivity of $(k, b) \mapsto 1^k 0^{m-k} b$ and $1 \le L_m \le n + 1$, for each $1 \le k \le L_m$ exactly one of the two strings lies in $E$ (revealing the $k$-th bit of $\mathrm{bin}(v_m(A))$), and for $L_m < k \le n + 1$ neither lies in $E$. Thus $C^E(1^n)$ reconstructs and outputs $\mathrm{bin}(\mathrm{census}_L(1^n))$ in polynomial time.

(By the relativized Theorem 3.4 (`thm:equ1`) of `cs/9809002v1`, `main.tex` ll. 1400–1466, having $\mathrm{census}_L \in \mathrm{FP}^E$ for every $L \in \mathrm{P}^E$ is equivalent to $\#\mathrm{P}_1^E \subseteq \mathrm{FP}^E$; alternatively, any $\#\mathrm{P}_1^E$ function $f(1^n) = |\{y \in \{0,1\}^{q(n)} : M_i^E(1^n, y) \text{ accepts}\}|$ is computed directly by simulating $M_i^E(1^n, \epsilon)$ when $q(n) = 0$ and retrieved identically at $m = \langle i, n+1, q(n), t(n)+1 \rangle$ whenever $q(n) \ge 1$ and $t(n) \ge q(n)$ bounds the runtime.) $\square$

---

## 3. Decision-Tree Lower Bound for Exact Set Enumeration

We now prove the purely combinatorial core theorem that rules out low-depth decision trees enumerating an unknown $W$-element subset of $[N] = \{1, \dots, N\}$ on a dense family of inputs.

For $X \in \{0, 1\}^N$ and $u \in [N]$, we write $X_u \in \{0, 1\}$ for the $u$-th bit of $X$, $|X| := \sum_{u=1}^N X_u$, $\mathrm{supp}(X) := \{u \in [N] : X_u = 1\}$, and $X^{\oplus u} \in \{0, 1\}^N$ for the vector obtained from $X$ by flipping coordinate $u$. For a subset $V \subseteq [N]$, we write $X = (X_V, X_{\mathrm{out}})$ where $X_V \in \{0,1\}^V$ and $X_{\mathrm{out}} \in \{0,1\}^{[N] \setminus V}$.

For a deterministic decision tree $g : \{0, 1\}^N \to [N]$ of depth at most $D$ (each internal node queries one coordinate $u \in [N]$ and branches on $X_u \in \{0, 1\}$; each root-to-leaf path has at most $D$ queries), let $Q_g(X) \subseteq [N]$ denote the set of distinct coordinates queried along the root-to-leaf path of $g$ on input $X$, so $|Q_g(X)| \le D$. Given $V \subseteq [N]$ and an outside assignment $X_{\mathrm{out}} \in \{0, 1\}^{[N] \setminus V}$, let $g|_{X_{\mathrm{out}}} : \{0, 1\}^V \to [N]$ denote the restricted decision tree obtained from $g$ by hard-wiring all queries outside $V$ according to $X_{\mathrm{out}}$ (contracting every internal node querying $u \notin V$ to its $X_u$-child).

**Theorem 5 (Decision-Tree Enumeration Lower Bound).** *Let $N \ge 2$, $1 \le W \le N$, and $D \ge 1$. Let $g_1, \dots, g_W : \{0, 1\}^N \to [N]$ be deterministic decision trees, each of depth at most $D$. Define*
$$\mathcal{G} := \Big\{ X \in \{0, 1\}^N \;\Big|\; |X| = W \text{ and } \{g_1(X), \dots, g_W(X)\} = \mathrm{supp}(X) \Big\}.$$
*Then for $m := \lfloor \sqrt{N} / (3D) \rfloor$, whenever $m \ge 1$ we have*
$$|\mathcal{G}| \;\le\; \frac{3}{2} \cdot 2^{N - m} \;<\; 2^{N - m + 1}.$$

*Proof.* First, without loss of generality, simplify each decision tree $g_k$ by eliminating repeated queries along every root-to-leaf path: whenever a node queries a coordinate $u \in [N]$ that has already been queried along the path from the root with outcome $b \in \{0, 1\}$, replace that node by its $b$-child. Repeating this top-down produces a decision tree computing the exact same function $g_k : \{0, 1\}^N \to [N]$ (leaving $\mathcal{G}$ unchanged), never increases depth (remaining $\le D$), and guarantees that no root-to-leaf path of $g_k$—and consequently no root-to-leaf path of any restriction $g_k|_{X_{\mathrm{out}}}$—ever queries the same coordinate twice. In particular, every syntactic root-to-leaf path of $g_k|_{X_{\mathrm{out}}}$ is realized by a consistent assignment $X_V \in \{0, 1\}^V$.

Notice that since $D \ge 1$ and $N \ge 2$, we have $1 \le m \le \sqrt{N}/3 < N$. For each $X \in \mathcal{G}$, the map $k \mapsto g_k(X)$ is a bijection from $[W]$ onto $\mathrm{supp}(X)$; for every $z \in \mathrm{supp}(X)$, let $k_X(z) \in [W]$ denote the unique index with $g_{k_X(z)}(X) = z$. For brevity, write $Q_k(X) := Q_{g_k}(X)$.

For any $X \in \mathcal{G}$ and $V \in \binom{[N]}{m}$ (writing $X = (X_V, X_{\mathrm{out}})$), consider three events:

- **$E_1(X_{\mathrm{out}}, V)$:** For every $k \in [W]$, every root-to-leaf path of the restricted decision tree $g_k|_{X_{\mathrm{out}}} : \{0,1\}^V \to [N]$ queries at most one coordinate in $V$.
  - Whenever $E_1(X_{\mathrm{out}}, V)$ holds, the first (if any) coordinate of $V$ queried by $g_k|_{X_{\mathrm{out}}}$ is determined solely by $(X_{\mathrm{out}}, V)$, yielding a partition
    $$[W] = K_0 \sqcup \bigsqcup_{v \in V} K_v,$$
    where $K_0 := \{k \in [W] : g_k|_{X_{\mathrm{out}}} \text{ queries no coordinate in } V\}$ and $K_v := \{k \in [W] : g_k|_{X_{\mathrm{out}}} \text{ queries only } v \text{ in } V\}$.
    Define the sets (all determined purely by $(X_{\mathrm{out}}, V)$):
    $$O_0 := \{g_k|_{X_{\mathrm{out}}} : k \in K_0\}, \qquad S_v(b) := \{g_k|_{X_{\mathrm{out}}}(X_v = b) : k \in K_v\} \quad (v \in V,\; b \in \{0, 1\}).$$
    Notice also that when $E_1(X_{\mathrm{out}}, V)$ holds, for every $k \in K_v$ we have $v \in Q_k(X)$ (because starting at the root of $g_k$, the tree follows queries outside $V$ using $X_{\mathrm{out}}$ until it first encounters $v$, which is identical to its execution on $X$), and $g_k|_{X_{\mathrm{out}}}(X_v = 1 - X_v) = g_k(X^{\oplus v})$ (because after branching on $1 - X_v$, no other coordinate of $V$ is queried, so all subsequent queries match $X^{\oplus v}$).

- **$E_2(X_{\mathrm{out}}, V)$:** $E_1(X_{\mathrm{out}}, V)$ holds, and for every $v \in V$ and every $k \in K_v$, both $g_k|_{X_{\mathrm{out}}}(X_v = 0)$ and $g_k|_{X_{\mathrm{out}}}(X_v = 1)$ lie in $([N] \setminus V) \cup \{v\}$. Equivalently, $S_v(0) \cup S_v(1) \subseteq ([N] \setminus V) \cup \{v\}$ for every $v \in V$.

- **$E_3(X, V)$:** $E_1(X_{\mathrm{out}}, V)$ holds, and there do **not** exist distinct $v, u \in V$ with $X_v = 0$ such that $S_v(0) \cap S_u(1 - X_u) \ne \emptyset$.

Call a pair $(X, V) \in \mathcal{G} \times \binom{[N]}{m}$ **isolated** if $E_1(X_{\mathrm{out}}, V) \land E_2(X_{\mathrm{out}}, V) \land E_3(X, V)$ holds.

We establish two claims: (A) for every fixed $X \in \mathcal{G}$, at least a $\frac{2}{3}$-fraction of subsets $V \in \binom{[N]}{m}$ make $(X, V)$ isolated; and (B) for every fixed $V \in \binom{[N]}{m}$ and $X_{\mathrm{out}} \in \{0,1\}^{[N] \setminus V}$, at most one $X_V \in \{0,1\}^V$ makes $(X_V, X_{\mathrm{out}}) \in \mathcal{G}$ isolated.

#### Claim A (Isolation Probability Lower Bound)

Fix any $X \in \mathcal{G}$ and draw $V \in \binom{[N]}{m}$ uniformly at random. For any fixed pair of distinct coordinates $\{a, b\} \subseteq [N]$,
$$\Pr_V[\{a, b\} \subseteq V] = \frac{m(m-1)}{N(N-1)}.$$

1. **Bounding $\Pr_V[\neg E_1(X_{\mathrm{out}}, V)]$.** Fix $k \in [W]$. We check when $g_k|_{X_{\mathrm{out}}}$ fails to satisfy $E_1$:
   - If $Q_k(X) \cap V = \emptyset$, then $g_k|_{X_{\mathrm{out}}}$ follows the exact path of $g_k$ on $X$ without querying $V$, so $E_1$ holds for $k$.
   - If $|Q_k(X) \cap V| = 1$, say $Q_k(X) \cap V = \{v\}$, then starting from the root of $g_k$, following $X_{\mathrm{out}}$ reaches the unique query to $v$ along the path of $X$. Along the $X_v$-branch, all remaining queries lie in $Q_k(X) \setminus \{v\} \subseteq [N] \setminus V$, so no second coordinate of $V$ is queried. Along the $(1 - X_v)$-branch, because no root-to-leaf path of $g_k$ repeats a query, $v$ is never queried again; if a second coordinate of $V$ is ever queried along this branch, let $u \in V \setminus \{v\}$ be the **first** coordinate of $V \setminus \{v\}$ encountered. Because all prior queries on the path from the root to this node (other than $v$ itself, which took branch $1 - X_v$) lie in $[N] \setminus V$ and match $X_{\mathrm{out}} = (X^{\oplus v})_{\mathrm{out}}$, this coordinate $u$ must belong to $Q_k(X^{\oplus v}) \setminus \{v\}$. Moreover, because all queries before $v$ along $Q_k(X)$ are distinct from $v$, $X^{\oplus v}$ agrees with $X$ on that prefix and therefore also queries $v$; hence $v \in Q_k(X^{\oplus v})$, so $|Q_k(X^{\oplus v}) \setminus \{v\}| \le D - 1$.
   - Otherwise $|Q_k(X) \cap V| \ge 2$, so some unordered pair $\{v, u\} \subseteq Q_k(X)$ lies in $V$.

   There are at most $\binom{|Q_k(X)|}{2} \le \frac{D(D-1)}{2}$ unordered pairs in $Q_k(X)$, and at most $|Q_k(X)| \cdot (D - 1) \le D(D-1)$ ordered pairs $(v, u)$ with $v \in Q_k(X)$ and $u \in Q_k(X^{\oplus v}) \setminus \{v\}$. By a union bound over all $k \in [W]$,
   $$\Pr_V[\neg E_1(X_{\mathrm{out}}, V)] \;\le\; W \cdot \left(\frac{D(D-1)}{2} + D(D-1)\right) \frac{m(m-1)}{N(N-1)} \;=\; \frac{3}{2} W D(D-1) \frac{m(m-1)}{N(N-1)}.$$

2. **Bounding $\Pr_V[E_1(X_{\mathrm{out}}, V) \land \neg E_2(X_{\mathrm{out}}, V)]$.** If $E_1$ holds and $E_2$ fails, then there exist $v \in V$ and $k \in K_v$ such that either $g_k(X) \in V \setminus \{v\}$ or $g_k(X^{\oplus v}) \in V \setminus \{v\}$. As noted above, $k \in K_v$ implies $v \in Q_k(X)$. Thus there exist $k \in [W]$ and $v \in Q_k(X)$ such that $\{v, u\} \subseteq V$ for some $u \in \{g_k(X), g_k(X^{\oplus v})\} \setminus \{v\}$. There are at most $W \cdot D$ pairs $(k, v)$ and at most $2$ choices of $u$ per pair, so
   $$\Pr_V[E_1(X_{\mathrm{out}}, V) \land \neg E_2(X_{\mathrm{out}}, V)] \;\le\; 2 W D \frac{m(m-1)}{N(N-1)}.$$

3. **Bounding $\Pr_V[E_1(X_{\mathrm{out}}, V) \land \neg E_3(X, V)]$.** If $E_1$ holds and $E_3$ fails, then there exist distinct $v, u \in V$ with $X_v = 0$ and an element $z \in S_v(0) \cap S_u(1 - X_u)$.
   - Since $X_v = 0$ and $z \in S_v(0) = S_v(X_v)$, there exists $k \in K_v$ with $g_k(X) = z$. Because $X \in \mathcal{G}$, we have $z \in \mathrm{supp}(X)$, $k = k_X(z)$ is uniquely determined by $z$, and $v \in Q_{k_X(z)}(X)$.
   - Since $z \in S_u(1 - X_u)$, there exists $k' \in K_u$ with $g_{k'}(X^{\oplus u}) = z$, and $u \in Q_{k'}(X)$.

   Count the total number of triples $(k', u, v)$ with $k' \in [W]$, $u \in Q_{k'}(X)$, $z := g_{k'}(X^{\oplus u}) \in \mathrm{supp}(X)$, and $v \in Q_{k_X(z)}(X) \setminus \{u\}$: there are at most $W$ choices for $k'$, at most $|Q_{k'}(X)| \le D$ choices for $u$ (which uniquely fixes $z = g_{k'}(X^{\oplus u})$ and hence $k_X(z)$), and at most $|Q_{k_X(z)}(X)| \le D$ choices for $v$. Thus at most $W D^2$ triples arise, each forcing $\{v, u\} \subseteq V$, giving
   $$\Pr_V[E_1(X_{\mathrm{out}}, V) \land \neg E_3(X, V)] \;\le\; W D^2 \frac{m(m-1)}{N(N-1)}.$$

Summing the three failure probabilities and using $W \le N$, $D \ge 1$, and $\frac{m(m-1)}{N-1} \le \frac{m^2}{N}$ (which holds since $m \le N \iff m(m-1)N \le m^2(N-1)$), we obtain:
$$\begin{aligned}
\Pr_V\big[\neg(E_1 \land E_2 \land E_3)(X, V)\big]
&\le \left(\frac{3}{2} D(D-1) + 2D + D^2\right) W \frac{m(m-1)}{N(N-1)} \\
&= \left(\frac{5}{2} D^2 + \frac{1}{2} D\right) W \frac{m(m-1)}{N(N-1)} \\
&\le 3 D^2 \cdot \frac{m^2}{N} \;\le\; 3 D^2 \cdot \frac{N / (9 D^2)}{N} \;=\; \frac{1}{3}.
\end{aligned}$$
Hence $\Pr_V[(X, V) \text{ is isolated}] \ge \frac{2}{3}$ for every $X \in \mathcal{G}$.

#### Claim B (Isolation Uniqueness)

Fix any $V \in \binom{[N]}{m}$ and any outside assignment $X_{\mathrm{out}} \in \{0, 1\}^{[N] \setminus V}$. We prove that if $X = (X_V, X_{\mathrm{out}}) \in \mathcal{G}$ makes $(X, V)$ isolated, then there is **no** other $X' = (X'_V, X_{\mathrm{out}}) \in \mathcal{G}$ with $X'_V \ne X_V$.

Suppose for contradiction that such $X' = (X'_V, X_{\mathrm{out}}) \in \mathcal{G}$ exists with $X'_V \ne X_V$. Since $X, X' \in \mathcal{G}$ have the same total weight $|X| = |X'| = W$ and identical outside bits $X_{\mathrm{out}}$, we have $\sum_{v \in V} X_v = \sum_{v \in V} X'_v$. Because $X_V \ne X'_V$, there exists at least one coordinate $v \in V$ with
$$X_v = 0 \qquad \text{and} \qquad X'_v = 1.$$

Because $(X, V)$ is isolated, $E_1(X_{\mathrm{out}}, V)$ and $E_2(X_{\mathrm{out}}, V)$ hold. Crucially, both $E_1$ and $E_2$, as well as the partition $[W] = K_0 \sqcup \bigsqcup_{u \in V} K_u$ and the sets $O_0, S_u(0), S_u(1)$, depend **only** on $(X_{\mathrm{out}}, V)$, and therefore govern both $X$ and $X'$. Write $R_{\mathrm{out}} := \mathrm{supp}(X_{\mathrm{out}}) \subseteq [N] \setminus V$.

Since $k \mapsto g_k(X)$ is a bijection $[W] \to \mathrm{supp}(X)$ and $k \mapsto g_k(X')$ is a bijection $[W] \to \mathrm{supp}(X')$, we have two exact disjoint-union decompositions:
$$O_0 \;\sqcup\; \bigsqcup_{u \in V} S_u(X_u) \;=\; R_{\mathrm{out}} \;\sqcup\; \{u \in V : X_u = 1\}, \tag{1}$$
$$O_0 \;\sqcup\; \bigsqcup_{u \in V} S_u(X'_u) \;=\; R_{\mathrm{out}} \;\sqcup\; \{u \in V : X'_u = 1\}, \tag{2}$$
with $|S_u(X_u)| = |K_u|$ and $|S_u(X'_u)| = |K_u|$ for every $u \in V$.

Now inspect our chosen coordinate $v \in V$ (where $X_v = 0$ and $X'_v = 1$):
1. From (1) and $X_v = 0$, we have $v \notin \mathrm{supp}(X)$, so $v \notin O_0$ and $v \notin S_v(0)$. By $E_2(X_{\mathrm{out}}, V)$, $S_v(0) \subseteq ([N] \setminus V) \cup \{v\}$, so in fact $S_v(0) \subseteq R_{\mathrm{out}} \setminus O_0$, with $|S_v(0)| = |K_v|$.
2. From (2) and $X'_v = 1$, we have $v \in \mathrm{supp}(X')$. Since $v \notin O_0$, and by $E_2(X_{\mathrm{out}}, V)$ we have $v \notin S_u(X'_u)$ for every $u \in V \setminus \{v\}$, equation (2) forces $v \in S_v(X'_v) = S_v(1)$. (In particular, $K_v \ne \emptyset$.)
3. By $E_2(X_{\mathrm{out}}, V)$, $S_v(1) \subseteq ([N] \setminus V) \cup \{v\}$. Since $v \in S_v(1)$ and $|S_v(1)| = |K_v|$, we obtain
   $$|S_v(1) \cap R_{\mathrm{out}}| = |S_v(1) \setminus \{v\}| = |K_v| - 1 < |K_v| = |S_v(0)|.$$
4. Therefore, $S_v(0) \setminus (S_v(1) \cap R_{\mathrm{out}})$ is nonempty; fix any element $z \in S_v(0) \setminus (S_v(1) \cap R_{\mathrm{out}})$. Since $z \in S_v(0) \subseteq R_{\mathrm{out}} \setminus O_0$, equation (2) yields a unique $u \in V$ such that $z \in S_u(X'_u)$.
5. Since $z \notin S_v(1) \cap R_{\mathrm{out}}$ and $X'_v = 1$, we must have $u \ne v$.
6. Since $z \in S_v(0) = S_v(X_v)$ and $u \ne v$, disjointness in (1) implies $z \notin S_u(X_u)$.
7. Combining $z \in S_u(X'_u)$ with $z \notin S_u(X_u)$ forces $X'_u = 1 - X_u$, hence $z \in S_v(0) \cap S_u(1 - X_u)$.

This directly contradicts $E_3(X, V)$, proving Claim B.

#### Finishing the Counting Bound

By Claim A,
$$\frac{1}{\binom{N}{m}} \sum_{V \in \binom{[N]}{m}} \big|\{X \in \mathcal{G} : (X, V) \text{ is isolated}\}\big| = \sum_{X \in \mathcal{G}} \Pr_V[(X, V) \text{ is isolated}] \ge \frac{2}{3} |\mathcal{G}|.$$
Hence there exists a fixed subset $V^* \in \binom{[N]}{m}$ such that
$$\big|\{X \in \mathcal{G} : (X, V^*) \text{ is isolated}\}\big| \ge \frac{2}{3} |\mathcal{G}|.$$
By Claim B, for each of the $2^{N - m}$ choices of $X_{\mathrm{out}} \in \{0, 1\}^{[N] \setminus V^*}$, at most one $X_V \in \{0, 1\}^{V^*}$ satisfies $(X_V, X_{\mathrm{out}}) \in \mathcal{G}$ with $((X_V, X_{\mathrm{out}}), V^*)$ isolated. Therefore
$$\frac{2}{3} |\mathcal{G}| \le 2^{N - m} \implies |\mathcal{G}| \le \frac{3}{2} \cdot 2^{N - m} < 2^{N - m + 1}. \quad \square$$

---

## 4. Stage-by-Stage Construction of $A$ and $E = A \oplus T(A)$

Fix an effective enumeration $T_1^{(\cdot)}, T_2^{(\cdot)}, \dots$ of all deterministic oracle transducers (following the machine conventions of Section 1). Using our bijection $\pi_4$, enumerate all quadruples $(i, j, k, c) \in \mathbb{N}_+^4$ in stages $s = 1, 2, 3, \dots$, where stage $s$ handles $(i_s, j_s, k_s, c_s) := \pi_4^{-1}(s)$ with common polynomial clock
$$p_s(n) := n^{c_s} + c_s.$$
For any oracle $E$, transducer $T_r$, and input $z \in \Sigma^*$, write $\widehat{T}_r^E(z)$ for the output string produced by simulating $T_r^E(z)$ for at most $p_s(|z|)$ steps (stopping at step $p_s(|z|)$ if it has not yet halted).

We construct $A \subseteq \Sigma^*$ in stages $s = 1, 2, \dots$, maintaining an increasing sequence of thresholds $1 = \ell_0 < \ell_1 < \ell_2 < \dots$ such that at the start of stage $s$, $A^{< \ell_{s-1}}$ is permanently fixed and $A^{\ge \ell_{s-1}}$ is undecided.

### 4.1 Stage $s$ Setup

At stage $s$, let $(i, j, k, c) = (i_s, j_s, k_s, c_s)$, $p(n) := n^c + c$, and $n_0 := \ell_{s-1} \ge 1$. Given any integer $n_s \ge n_0$, define:
$$N := 2^{n_s}, \qquad L_1 := p(n_s + 1), \qquad B_s := p(L_1), \qquad B'_s := p(B_s).$$
Since $p(n) \ge n + 1$ and $p$ is strictly increasing (Lemma 1), we have
$$1 \le n_0 \le n_s < n_s + 1 < L_1 < B_s < B'_s.$$
Define the depth bound and counting threshold:
$$D := (2^{n_0} + B_s^2) B'_s + (L_1 + 2) B_s, \qquad m := \left\lfloor \frac{\sqrt{N}}{3 D} \right\rfloor = \left\lfloor \frac{2^{n_s / 2}}{3 D} \right\rfloor.$$

**Lemma 6 (Existence of Stage Length $n_s$).** *There exists an integer $n_s \ge n_0$ such that $1 \le m < N$ and*
$$m \;\ge\; \frac{B'_s(B'_s - 1)}{2} + n_s + 3.$$

*Proof.* For $n \ge 1$, $p(n) = n^c + c \le (c + 1) n^c$ and $n + 1 \le 2n$. Therefore $L_1 \le (c+1) 2^c n_s^c$, $B_s \le (c+1) L_1^c$, and $B'_s \le (c+1) B_s^c$ are bounded by polynomials in $n_s$ of degrees $c, c^2, c^3$ respectively (with constants depending only on $c$). Hence $D$ and $R(n_s) := \frac{B'_s(B'_s - 1)}{2} + n_s + 3$ are bounded by polynomials in $n_s$ (with constants depending only on $n_0$ and $c$), so $3 D \cdot (R(n_s) + 1)$ grows polynomially in $n_s$, whereas $2^{n_s / 2}$ grows exponentially in $n_s$. Choosing $n_s \ge n_0$ large enough that $2^{n_s / 2} \ge 3 D \cdot (R(n_s) + 1)$, we obtain
$$m = \left\lfloor \frac{2^{n_s / 2}}{3 D} \right\rfloor > \frac{2^{n_s / 2}}{3 D} - 1 \ge R(n_s) \ge 3,$$
and since $D \ge 1$ and $N \ge 2$, $m \le \sqrt{N}/3 < N$. $\square$

Fix the least $n_s \ge n_0$ satisfying Lemma 6. Identify each binary vector $X \in \{0, 1\}^{\Sigma^{n_s}}$ with the subset $\{x \in \Sigma^{n_s} : X_x = 1\} \subseteq \Sigma^{n_s}$, and define the stage-$s$ candidate oracle base $A_X \subseteq \Sigma^{\le B'_s}$ by:
- $A_X^{< n_0} := A^{< n_0}$ (fixed from stages $< s$),
- $A_X^{= n_s} := \{x \in \Sigma^{n_s} : X_x = 1\}$,
- $A_X^{= r} := \emptyset$ for all $r \in \{n_0, \dots, B'_s\} \setminus \{n_s\}$,
- $A_X^{> B'_s} := \emptyset$.

Write $E_X := E(A_X) = A_X \oplus T(A_X)$. By Lemma 2, for **any** future extension $A \subseteq \Sigma^*$ satisfying $A^{\le B'_s} = A_X^{\le B'_s}$, we have $T(A)^{\le B'_s} = T(A_X)^{\le B'_s}$ and hence $E(A)^{\le B'_s} = E_X^{\le B'_s}$.

### 4.2 Reduction from $E$-Scalability to Decision-Tree Set Enumeration

Say that $X \in \{0, 1\}^{\Sigma^{n_s}}$ is **extendably scalable for $(i, j, k, c)$** if there exists a set $A \subseteq \Sigma^*$ with $A^{\le B'_s} = A_X^{\le B'_s}$ such that for $E := E(A)$, the machines $T_i^E, T_j^E, T_k^E$ each halt within $p(|z|)$ steps on every input $z \in \Sigma^*$, $T_i^E$ and $T_j^E$ compute a bijection $\phi : \Sigma^* \to \Sigma^*$ and its inverse $\phi^{-1}$, and $T_k^E$ computes the ranking function $r_{\phi(E)}$ of $\phi(E)$.

Let $\mathcal{S} \subseteq \{0, 1\}^{\Sigma^{n_s}}$ be the set of all $X$ that are extendably scalable for $(i, j, k, c)$. Partition $\mathcal{S}$ by the finite prefix $T_0 := T(A_X)^{\le B'_s}$ and weight $W := |X| \in \{0, 1, \dots, N\}$:
$$\mathcal{S} = \bigsqcup_{T_0, W} \mathcal{S}_{T_0, W}, \qquad \mathcal{S}_{T_0, W} := \{X \in \mathcal{S} : T(A_X)^{\le B'_s} = T_0 \text{ and } |X| = W\}.$$

**Lemma 7 (Binary-Search Reduction to Theorem 5).** *For every fixed configuration $T_0$ (realizable as $T(A_X)^{\le B'_s}$) and every $W \in \{1, \dots, N\}$, there exist $W$ deterministic decision trees $g_1, \dots, g_W : \{0, 1\}^{\Sigma^{n_s}} \to \Sigma^{n_s}$ of depth at most $D$ such that every $X \in \mathcal{S}_{T_0, W}$ satisfies $\{g_1(X), \dots, g_W(X)\} = \mathrm{supp}(X)$.*

*Proof.* Fix $T_0$ and $W \in \{1, \dots, N\}$. Set
$$F_0 := \{0u : u \in A^{< n_0}\} \cup \{1v : v \in T_0^{\le B_s - 1}\} \subseteq \Sigma^{\le B_s}.$$
By Lemma 3(1), $|T_0^{\le B_s - 1}| \le \frac{(B_s - 1)(B_s - 2)}{2} \le B_s^2$, and $|A^{< n_0}| \le \sum_{r=0}^{n_0 - 1} 2^r = 2^{n_0} - 1 < 2^{n_0}$, so
$$|F_0| \le 2^{n_0} + B_s^2.$$
Also, for any $X \in \{0,1\}^{\Sigma^{n_s}}$ with $T(A_X)^{\le B'_s} = T_0$, since $n_s \le B_s - 1 < B'_s$ and $A_X^{= r} = \emptyset$ on $\{n_0, \dots, B'_s\} \setminus \{n_s\}$, we have $A_X^{\le B_s - 1} = A^{< n_0} \sqcup \mathrm{supp}(X)$, and therefore
$$E_X^{\le B_s} = F_0 \sqcup \{0x : x \in \mathrm{supp}(X)\}.$$

Define a virtual oracle $\mathcal{O}_{T_0}(X)$ for queries $q \in \Sigma^{\le B'_s}$:
- $q = \epsilon \mapsto 0$;
- $q = 1v$ (so $|v| \le B'_s - 1$) $\mapsto \chi_{T_0}(v)$ (0 queries to $X$);
- $q = 0u$ with $|u| < n_0 \mapsto \chi_{A^{< n_0}}(u)$ (0 queries to $X$);
- $q = 0u$ with $|u| \in \{n_0, \dots, B'_s - 1\} \setminus \{n_s\} \mapsto 0$ (0 queries to $X$);
- $q = 0x$ with $|x| = n_s \mapsto X_x$ (1 query to coordinate $x$ of $X$).

Whenever $T(A_X)^{\le B'_s} = T_0$ and $A^{\le B'_s} = A_X^{\le B'_s}$, the virtual oracle $\mathcal{O}_{T_0}(X)$ agrees identically with $E(A)$ on all queries of length $\le B'_s$.

Let $Y := \Sigma^{\le L_1}$, ordered in standard length-lexicographic order as $Y[0] < Y[1] < \dots < Y[|Y| - 1]$, where $|Y| = 2^{L_1 + 1} - 1$. For each $t \in \{1, \dots, W\}$, define the decision tree $g_t : \{0, 1\}^{\Sigma^{n_s}} \to \Sigma^{n_s}$ by the following deterministic query algorithm on input $X$:

1. **Phase 1 (Images of $F_0$).** For every $w \in F_0$ (in a fixed order), simulate $\widehat{T}_i^{\mathcal{O}_{T_0}(X)}(w)$ for at most $p(|w|) \le p(B_s) = B'_s$ steps, obtaining string $z_w \in \Sigma^*$.
   *Query cost:* at most $|F_0| \cdot B'_s \le (2^{n_0} + B_s^2) B'_s$ queries to $X$ (all oracle queries have length $\le B'_s$).

2. **Phase 2 (Binary search on $Y$).** Initialize $\mathrm{lo} := 0$ and $\mathrm{hi} := |Y| - 1 = 2^{L_1 + 1} - 2$. While $\mathrm{lo} < \mathrm{hi}$:
   - Set $\mathrm{mid} := \lfloor (\mathrm{lo} + \mathrm{hi}) / 2 \rfloor$ and $y := Y[\mathrm{mid}]$.
   - Simulate $\widehat{T}_k^{\mathcal{O}_{T_0}(X)}(y)$ for at most $p(|y|) \le p(L_1) = B_s$ steps. Parse the output as a nonnegative integer $\hat{r}(y) \in \mathbb{N}$ (setting $\hat{r}(y) := 0$ if the output is not a valid canonical binary numeral).
   - Compute the adjusted rank $\tilde{r}(y) := \hat{r}(y) - |\{w \in F_0 : z_w \le y\}|$.
   - If $\tilde{r}(y) \ge t$, set $\mathrm{hi} := \mathrm{mid}$; otherwise set $\mathrm{lo} := \mathrm{mid} + 1$.

   Let $y_t := Y[\mathrm{lo}]$.
   *Iteration count and query cost:* Writing $\Delta := \mathrm{hi} - \mathrm{lo} + 1$, initially $\Delta = 2^{L_1 + 1} - 1 < 2^{L_1 + 1}$. In each iteration with $\Delta \ge 2$, the new interval length is either $\lfloor (\Delta + 1)/2 \rfloor$ or $\lfloor \Delta / 2 \rfloor$, both at most $\lceil \Delta / 2 \rceil$. Hence if $\Delta \le 2^r$, one step reduces it to $\le 2^{r-1}$. Therefore the loop executes at most $L_1 + 1$ iterations, making at most $(L_1 + 1) B_s$ queries to $X$ (all oracle queries have length $\le B_s < B'_s$).

3. **Phase 3 (Inversion).** Simulate $\widehat{T}_j^{\mathcal{O}_{T_0}(X)}(y_t)$ for at most $p(|y_t|) \le p(L_1) = B_s$ steps. If the output has the form $0x$ with $x \in \Sigma^{n_s}$, output $x$; otherwise output $0^{n_s}$.
   *Query cost:* at most $B_s$ queries to $X$ (all oracle queries have length $\le B_s < B'_s$).

The total depth of each $g_t$ is at most $(2^{n_0} + B_s^2) B'_s + (L_1 + 2) B_s = D$.

Now verify correctness for every $X \in \mathcal{S}_{T_0, W}$. Let $A \supseteq A_X^{\le B'_s}$ and $E = E(A)$ witness $X \in \mathcal{S}_{T_0, W}$, with $\phi = T_i^E$, $\phi^{-1} = T_j^E$, $R = \phi(E)$, and $r_R = T_k^E$, all running within clock $p$. Because $\mathcal{O}_{T_0}(X)$ agrees identically with $E$ on $\Sigma^{\le B'_s}$ and all queries in Phases 1–3 have length $\le B'_s$, every simulated call equals its true oracle value:
- In Phase 1, $z_w = \phi(w)$ for every $w \in F_0$.
- For every $x \in \mathrm{supp}(X)$, $|0x| = n_s + 1$, so $|\phi(0x)| = |T_i^E(0x)| \le p(n_s + 1) = L_1$; thus $\phi(0x) \in Y$. Since $\phi$ is injective, the $W$ strings $\{\phi(0x) : x \in \mathrm{supp}(X)\}$ are pairwise distinct elements $u_1 < u_2 < \dots < u_W$ of $Y$, disjoint from $\{\phi(w) : w \in F_0\}$.
- For any $y \in Y$ and any $z \in R = \phi(E)$ with $z \le y$: by length-lexicographic order, $|z| \le |y| \le L_1$, so $|\phi^{-1}(z)| = |T_j^E(z)| \le p(|z|) \le p(L_1) = B_s$. Hence $\phi^{-1}(z) \in E^{\le B_s} = F_0 \sqcup \{0x : x \in \mathrm{supp}(X)\}$. Because $\phi$ is a bijection,
  $$r_R(y) = |\{z \in R : z \le y\}| = |\{w \in F_0 : \phi(w) \le y\}| + |\{x \in \mathrm{supp}(X) : \phi(0x) \le y\}|.$$
  Therefore, at every step of Phase 2, $\tilde{r}(y) = |\{r \in \{1, \dots, W\} : u_r \le y\}|$.
- Consequently, $\tilde{r}(Y[\mathrm{idx}]) \ge t \iff Y[\mathrm{idx}] \ge u_t$. Writing $u_t = Y[a_t]$, binary search maintains $a_t \in [\mathrm{lo}, \mathrm{hi}]$ and terminates with $\mathrm{lo} = a_t$, hence $y_t = u_t$.
- In Phase 3, $\widehat{T}_j^{\mathcal{O}_{T_0}(X)}(u_t) = \phi^{-1}(u_t) = 0 x_t$, where $x_t \in \mathrm{supp}(X)$ is the unique element with $\phi(0 x_t) = u_t$.

Thus $g_t(X) = x_t$ for each $t \in \{1, \dots, W\}$, so $\{g_1(X), \dots, g_W(X)\} = \mathrm{supp}(X)$. $\square$

### 4.3 Completing Stage $s$ and Proving Statement `(S)`

By Lemma 7 and Theorem 5, for every realizable configuration $T_0$ and every $W \in \{1, \dots, N\}$,
$$|\mathcal{S}_{T_0, W}| \le \frac{3}{2} \cdot 2^{N - m} < 2^{N - m + 1}.$$
For $W = 0$, $\mathcal{S}_{T_0, 0} \subseteq \{0^{\Sigma^{n_s}}\}$ has size $|\mathcal{S}_{T_0, 0}| \le 1 < 2^{N - m + 1}$ (since $m < N$).

By Lemma 3(2), there are at most $2^{B'_s(B'_s - 1)/2}$ realizable configurations $T_0 = T(A_X)^{\le B'_s}$, and there are $N + 1 = 2^{n_s} + 1 < 2^{n_s + 1}$ possible weights $W \in \{0, 1, \dots, N\}$. Summing over all $(T_0, W)$ and applying Lemma 6 ($m \ge \frac{B'_s(B'_s - 1)}{2} + n_s + 3$), we obtain:
$$|\mathcal{S}| = \sum_{T_0, W} |\mathcal{S}_{T_0, W}| < 2^{n_s + 1} \cdot 2^{B'_s(B'_s - 1)/2} \cdot 2^{N - m + 1} = 2^{N - m + B'_s(B'_s - 1)/2 + n_s + 2} \le 2^{N - 1}.$$

On the other hand, the involution $X \mapsto \mathbf{1} - X$ on $\{0, 1\}^{\Sigma^{n_s}}$ pairs every vector of weight $< N/2$ with a vector of weight $> N/2$, so
$$\big|\big\{ X \in \{0, 1\}^{\Sigma^{n_s}} : |X| \ge 2^{n_s - 1} \big\}\big| \ge 2^{N - 1} > |\mathcal{S}|.$$
Therefore, there exists a vector $X^* \in \{0, 1\}^{\Sigma^{n_s}} \setminus \mathcal{S}$ satisfying $|X^*| \ge 2^{n_s - 1}$.

At stage $s$, we permanently set:
- $A^{= n_s} := \mathrm{supp}(X^*)$,
- $A^{= r} := \emptyset$ for all $r \in \{n_0, \dots, B'_s\} \setminus \{n_s\}$, and
- $\ell_s := B'_s + 1$.

Finally, define $A := \bigcup_{s=1}^\infty A^{< \ell_s}$ and $E := E(A) = A \oplus T(A)$.

**Proof of Main Theorem (Statement `(S)`).**
1. **Membership and easy census functions:** By Lemma 4, $E \in \mathrm{P}^E$ and every set $L \in \mathrm{P}^E$ has $\mathrm{census}_L \in \mathrm{FP}^E$ (and $\#\mathrm{P}_1^E \subseteq \mathrm{FP}^E$).
2. **Non-sparsity of $E$:** At every stage $s \ge 1$, $|E^{= n_s + 1}| \ge |A^{= n_s}| = |X^*| \ge 2^{n_s - 1}$, with $n_1 < n_2 < \dots$, so $E$ is unconditionally nonsparse.
3. **Non-$E$-scalability of $E$:** Suppose for contradiction that $E$ is $E$-scalable. Then there exist deterministic oracle transducers $T_i, T_j, T_k$ and polynomials $p_1, p_2, p_3$ such that $T_i^E$ computes a bijection $\phi : \Sigma^* \to \Sigma^*$ in time $\le p_1(|z|)$, $T_j^E$ computes $\phi^{-1}$ in time $\le p_2(|z|)$, and $T_k^E$ computes the ranking function $r_{\phi(E)}$ in time $\le p_3(|z|)$. By Lemma 1, there exists $c \ge 1$ such that $p(n) = n^c + c$ dominates $p_1, p_2, p_3$. Let $s := \pi_4(i, j, k, c)$. By construction, $A^{\le B'_s} = A_{X^*}^{\le B'_s}$ where $X^*$ was chosen at stage $s$. Hence $A$ witnesses that $X^*$ is extendably scalable for $(i, j, k, c)$, i.e., $X^* \in \mathcal{S}$, contradicting $X^* \notin \mathcal{S}$.

Therefore $E$ is not $E$-scalable, establishing Statement `(S)`. $\square$

---

## 5. Exact Computational Verification

The standalone exact-arithmetic script `verify.py` (using only Python `int` and `fractions.Fraction`, verified by AST scan to contain zero float literals, zero `/` division operators, and zero `float()` calls; runs in ~7.5 s and prints `PASS`) verifies all four finite components of the proof:
1. **Suite 1 (Lemma 1, Section 2.1, Lemmas 2–4):** Exact clock domination of $p(n) = n^c + c$ across polynomial triples; bijectivity and $\ge \max$ bounds for $\pi_2$ (on $[1,50]^2$ and $m \le 2500$) and $\pi_4$ (on $[1,5]^4$ and $m \le 2500$); injectivity and length $m+1$ of $(k,b) \mapsto 1^k 0^{m-k} b$ ($m \le 20$); exact inductive $T(A)$ simulation over all $2^7 = 128$ prefixes $A^{\le 2}$ verifying prefix invariance (Lemma 2), sparsity $|T(A)^{\le L}| \le L(L-1)/2$ and configuration count $\le 2^{L(L-1)/2}$ for $L \le 16$ (Lemma 3), and exact $\mathrm{census}_A(1^n)$ recovery from $E(A)$ at $m_{n=1} = 13$ and $m_{n=2} = 150$ (Lemma 4).
2. **Suite 2 (Theorem 5, Claims A & B):** Exact enumeration over all $X \in \mathcal{G}$ and $V \in \binom{[N]}{m}$ across 19 instances (block-sorting, `toy_check.py`-derived, adversarial cross-querying trees triggering all three failure events: `~E1`: 2280, `E1&~E2`: 384, `E1&~E3`: 81, and edge cases $W \in \{0,1,N\}$, $D=0$), confirming exact `Fraction` bounds on $\Pr[\neg E_1]$, $\Pr[E_1 \land \neg E_2]$, $\Pr[E_1 \land \neg E_3]$, $\Pr[\text{fail}] \le 3 D^2 m^2 / N$ (with $N=36, W=4, D=1, m_{\mathrm{thm}}=2$ giving $\max \Pr[\text{fail}] = 2/315 \le 1/3$), exact Claim B Isolation Uniqueness on every $(V, X_{\mathrm{out}})$ fiber, and $|\mathcal{G}| \le \frac{3}{2} 2^{N - m} < 2^{N - m + 1}$.
3. **Suite 3 (Lemma 7):** End-to-end exact binary-search reductions from concrete scalability triples $(\phi, \phi^{-1}, r_R)$ with nonempty $F_0$ (`lemma7_N4_W2_F0_2`: $D=22$, raw depths `[10, 10]`, clean `[4, 4]`; `lemma7_N8_W4_F0_3`: $D=21$, raw depths `[14, 14, 14, 14]`, clean `[4, 4, 4, 4]`), confirming exact rank adjustment, exact recovery $\{g_1(X),\dots,g_W(X)\} = \mathrm{supp}(X)$, and Theorem 5 on the resulting trees.
4. **Suite 4 (Lemma 6 & Section 4.3):** Exact integer verification of $1 \le m < N$ and $m \ge B'_s(B'_s - 1)/2 + n_s + 3$ for $c \in \{1, 2, 3\}$ and $n_0 \in \{1, 2\}$ (minimal $n_s = 62, 591, 2200$), plus direct un-simplified bigint check $(N+1)\cdot 2^{B'_s(B'_s - 1)/2 + 2} < 2^m$ at $c = 1$.
