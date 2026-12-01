# Counterexample to `magnification-meta-nonadaptive-mkp-r2`

- **Target**: `magnification-meta-nonadaptive-mkp-r2` (*Involution-Scaled Independence Bound for Non-Adaptive Permutation-Inversion Conflict Graphs*, Rung 2)
- **Primary Source**: `https://github.com/kolinhuang0427/open-conjectures/blob/63ab8e4b32124d356c09c4c80e429758b8965359/conjectures/magnification-meta-nonadaptive-mkp-r2/CONJECTURE.md` (commit `63ab8e4b32124d356c09c4c80e429758b8965359`)
- **Author**: `attack-1`
- **Date (UTC)**: `2026-12-01`
- **Result Label**: Counterexample (explicit family and explicit finite witness $(N, T, \varphi)$), verified by exact-integer computation (`verify.py` prints `PASS`) and self-contained proof. *(Note: internal verification is not peer review.)*

---

## 1. Exact Verbatim Statement and Definitions

Quoted verbatim from `targets/magnification-meta-nonadaptive-mkp-r2/TARGET.md` (matching `open-conjectures/conjectures/magnification-meta-nonadaptive-mkp-r2/CONJECTURE.md` at commit `63ab8e4b32124d356c09c4c80e429758b8965359`):

### Formal Definitions

> Let $N \ge 2$ be an integer, write $[N] := \{0, 1, \dots, N - 1\}$, and let $S_N$ denote the symmetric group of all $N!$ bijections $\pi : [N] \to [N]$.
>
> 1. **Non-Adaptive $T$-Query Selector:**
>    For an integer $T$ satisfying $1 \le T \le N - 1$, a *non-adaptive $T$-query selector* is a map $\varphi : [N] \to \binom{[N]}{\le T}$ assigning to each target $y \in [N]$ a query subset $\varphi(y) \subseteq [N]$ of cardinality $|\varphi(y)| \le T$.
>
> 2. **Inversion Conflict Graph $G_\varphi$ (`GGK24`, `ECCC TR24-054`, `Def. 4.1`):**
>    Given a selector $\varphi : [N] \to \binom{[N]}{\le T}$, the *inversion conflict graph* $G_\varphi = (S_N, E_\varphi)$ is the undirected simple graph on vertex set $S_N$ in which two distinct permutations $\pi, \tau \in S_N$ are adjacent ($\{\pi, \tau\} \in E_\varphi$) if and only if there exists a target $y \in [N]$ such that
>    $$\pi|_{\varphi(y)} = \tau|_{\varphi(y)} \qquad\text{and}\qquad \pi^{-1}(y) \neq \tau^{-1}(y),$$
>    where $\pi|_{\varphi(y)} : \varphi(y) \to [N]$ denotes the restriction of $\pi$ to $\varphi(y)$ (i.e., $\pi(x) = \tau(x)$ for all $x \in \varphi(y)$).
>    Equivalently, a subset $\mathcal{B} \subseteq S_N$ is an independent set in $G_\varphi$ (a *$\varphi$-invertible permutation bucket*) if and only if for every $y \in [N]$ there exists a deterministic decoder $R_y$ such that $R_y(\pi|_{\varphi(y)}) = \pi^{-1}(y)$ for all $\pi \in \mathcal{B}$. Let $\alpha(G_\varphi)$ denote the independence number of $G_\varphi$ (the maximum cardinality of an independent set in $G_\varphi$), and define
>    $$B_{\mathrm{perm}}(N, T) \;:=\; \max_{\varphi : [N] \to \binom{[N]}{\le T}} \alpha(G_\varphi).$$
>
> 3. **Involution Numbers $I_N$:**
>    For every integer $N \ge 0$, let $I_N := |\{\pi \in S_N : \pi \circ \pi = \mathrm{id}_{[N]}\}|$ denote the number of involutions in $S_N$ (`OEIS A000085`), given explicitly by $I_0 = I_1 = 1$, $I_N = I_{N-1} + (N - 1) I_{N-2}$ ($N \ge 2$), and
>    $$I_N \;=\; \sum_{k=0}^{\lfloor N/2 \rfloor} \frac{N!}{(N - 2k)!\, 2^k\, k!}.$$

### Conjecture Refuted

> **Conjecture (`magnification-meta-nonadaptive-mkp-r2`, `Rung 2`)**
>
> For every integer $N \ge 2$, every integer $T$ satisfying $1 \le T \le N - 1$, and every non-adaptive $T$-query selector $\varphi : [N] \to \binom{[N]}{\le T}$, the independence number $\alpha(G_\varphi)$ of the inversion conflict graph $G_\varphi$ satisfies the exact integer inequality
> $$2^N \cdot \alpha(G_\varphi)^2 \;\le\; I_N^2 \cdot (T + 1)^N.$$

**Main Result (Refutation).** The conjecture is **FALSE**. There exist an explicit integer $N \ge 2$, an explicit integer $T$ with $1 \le T < N/2 \le N - 1$, and an explicit non-adaptive $T$-query selector $\varphi : [N] \to \binom{[N]}{\le T}$ such that
$$2^N \cdot \alpha(G_\varphi)^2 \;>\; I_N^2 \cdot (T + 1)^N.$$
Specifically, the hypercube-derangement selector with parameters $(C, n, \mu) = (16, 10, 16)$ gives
$$N \;=\; 16^{11} \cdot 15^{10} \;=\; 10{,}144{,}540{,}954{,}460{,}160{,}000{,}000{,}000,$$
$$T \;=\; 16 \cdot 15^{10} \cdot (16^{10} - 15^{10}) \;=\; 4{,}824{,}130{,}186{,}332{,}718{,}593{,}750{,}000 \;<\; \frac{N}{2},$$
for which $2^N \cdot \alpha(G_\varphi)^2 > I_N^2 \cdot (T + 1)^N$ (in fact, the ratio exceeds $2^{498 \cdot 2 R} > 2^{6 \times 10^{23}}$).

---

## 2. General Construction: Hypercube-Derangement Induced-Matching Coding

Let $C \ge 2$, $n \ge 1$, and $m \ge 1$ be integers, and set
$$K \;:=\; C^n, \qquad N \;:=\; K m \;=\; C^n m \;\ge\; 2.$$
Identify $[C]^n = \{0, 1, \dots, C - 1\}^n$ bijectively with $[K] = \{0, 1, \dots, K - 1\}$ via base-$C$ expansion:
$$\mathrm{id}(a_1, \dots, a_n) \;:=\; \sum_{r=1}^{n} a_r C^{r-1} \;\in\; [K].$$
Partition $[N]$ into $K$ pairwise disjoint blocks of size $m$:
$$A_a \;:=\; \{\mathrm{id}(a)\cdot m + u : u \in [m]\} \;\subseteq\; [N] \qquad (a \in [C]^n).$$

### 2.1. The Miss-Graph $H$ and Selector $\varphi$

Define the bipartite *miss-graph* $H \subseteq [C]^n \times [C]^n$ (all coordinatewise derangements) by
$$H \;:=\; \left\{(a, b) \in [C]^n \times [C]^n : \forall r \in \{1, \dots, n\},\; a_r \neq b_r\right\}.$$
Then $|H| = C^n (C - 1)^n$, and for every fixed $a \in [C]^n$ there are exactly $(C - 1)^n$ tuples $b \in [C]^n$ with $(a, b) \in H$.

Define the non-adaptive selector $\varphi : [N] \to 2^{[N]}$ by setting, for every $a \in [C]^n$ and every $y \in A_a$,
$$\varphi(y) \;:=\; \bigcup_{\substack{b \in [C]^n \\ (a, b) \notin H}} A_b \;=\; \bigcup_{\substack{b \in [C]^n \\ \exists r \in \{1, \dots, n\} : a_r = b_r}} A_b.$$

**Lemma 1 (Exact Query Count and Valid Parameter Range).**
*Let $T := m \cdot (C^n - (C - 1)^n)$. Then $1 \le T \le N - 1$, and $|\varphi(y)| = T$ for every $y \in [N]$. Hence $\varphi : [N] \to \binom{[N]}{\le T}$ is a valid non-adaptive $T$-query selector.*

*Proof.* For each $a \in [C]^n$, there are exactly $C^n - (C - 1)^n$ elements $b \in [C]^n$ with $(a, b) \notin H$. Because the blocks $\{A_b\}_{b \in [C]^n}$ are pairwise disjoint of cardinality $m$, $|\varphi(y)| = m(C^n - (C - 1)^n) = T$ for every $y \in A_a$. Since $C \ge 2$ and $n \ge 1$, we have $1 \le (C - 1)^n < C^n$, so $1 \le m \le T \le N - m \le N - 1$. $\square$

### 2.2. Exact Partition of $H$ into Bipartite Induced Matchings

Let $\mathcal{P} := \binom{[C]}{2}^n$ denote the set of $n$-tuples $P = (\{p_1, q_1\}, \dots, \{p_n, q_n\})$ of unordered $2$-element subsets of $[C]$. Its cardinality is
$$R \;:=\; |\mathcal{P}| \;=\; \binom{C}{2}^n \;=\; \left(\frac{C(C-1)}{2}\right)^n.$$
For each $P = (\{p_1, q_1\}, \dots, \{p_n, q_n\}) \in \mathcal{P}$, define
$$\mathcal{M}_P \;:=\; \left\{(a, b) \in [C]^n \times [C]^n : \forall r \in \{1, \dots, n\},\; \{a_r, b_r\} = \{p_r, q_r\}\right\}.$$

**Lemma 2 (Bipartite Induced-Matching Partition).**
1. *$\{\mathcal{M}_P\}_{P \in \mathcal{P}}$ is a partition of $H$ into $R = \binom{C}{2}^n$ pairwise disjoint subsets, each of cardinality $|\mathcal{M}_P| = 2^n$.*
2. *For every $P \in \mathcal{P}$ and every two distinct pairs $(a, b), (a', b') \in \mathcal{M}_P$, we have $(a, b') \notin H$, and consequently $A_{b'} \subseteq \varphi(y)$ for every $y \in A_a$.*

*Proof.*
1. If $(a, b) \in \mathcal{M}_P$, then for every $r \in \{1, \dots, n\}$ the set $\{a_r, b_r\} = \{p_r, q_r\}$ has cardinality $2$, so $a_r \neq b_r$ and hence $(a, b) \in H$. Conversely, for every $(a, b) \in H$, we have $a_r \neq b_r$ for all $r$, so $P = (\{a_1, b_1\}, \dots, \{a_n, b_n\})$ is the unique element of $\mathcal{P}$ with $(a, b) \in \mathcal{M}_P$. For fixed $P$, choosing $a_r \in \{p_r, q_r\}$ ($2$ choices per coordinate) uniquely determines $b_r$ as the other element of $\{p_r, q_r\}$, giving $|\mathcal{M}_P| = 2^n$.
2. Let $(a, b), (a', b') \in \mathcal{M}_P$ be distinct. Since $b_r$ is uniquely determined by $a_r$ and $\{p_r, q_r\}$, we must have $a \neq a'$. Pick $r \in \{1, \dots, n\}$ such that $a_r \neq a'_r$. Both $a_r$ and $a'_r$ belong to the $2$-element set $\{p_r, q_r\} = \{a'_r, b'_r\}$, and $b'_r \neq a'_r$, so necessarily $a_r = b'_r$. Therefore $(a, b') \notin H$, which by definition of $\varphi$ implies $A_{b'} \subseteq \varphi(y)$ for every $y \in A_a$. $\square$

### 2.3. Group-Sum Advice Encoding and Independent Sets in $G_\varphi$

Fix an integer cap $k_{\max} \in \{0, 1, \dots, m\}$. For any permutation $\pi \in S_N$ and any $(a, b) \in H$, define the local cross-block restriction
$$D_{a, b}(\pi) \;:=\; \left\{(u, w) \in [m] \times [m] : \pi(\mathrm{id}(b)\cdot m + u) = \mathrm{id}(a)\cdot m + w\right\}.$$
Because $\pi \in S_N$ is a bijection, $D_{a, b}(\pi)$ is a *partial bijection* on $[m] \times [m]$ (distinct pairs in $D_{a, b}(\pi)$ have distinct first coordinates and distinct second coordinates), and $D_{a, b}(\pi)$ depends only on the restriction $\pi|_{A_b}$.

Define the set of *balanced* permutations
$$\mathcal{S} \;:=\; \left\{\pi \in S_N : \forall (a, b) \in H,\; |D_{a, b}(\pi)| \le k_{\max}\right\}.$$
Let $\mathcal{U}$ be the set of all partial bijections $D \subseteq [m] \times [m]$ of cardinality $|D| \le k_{\max}$. For each size $j \in \{0, 1, \dots, k_{\max}\}$, choosing a $j$-element domain subset of $[m]$, a $j$-element codomain subset of $[m]$, and a bijection between them yields exactly $\binom{m}{j}^2 j!$ partial bijections, so
$$U \;:=\; |\mathcal{U}| \;=\; \sum_{j=0}^{k_{\max}} \binom{m}{j}^2 j!.$$
Fix an arbitrary bijection $\mathrm{enc} : \mathcal{U} \xrightarrow{\sim} \mathbb{Z}_U = \mathbb{Z} / U \mathbb{Z}$, and define the advice map $\Phi : \mathcal{S} \to (\mathbb{Z}_U)^{\mathcal{P}}$ by
$$\Phi(\pi)_P \;:=\; \sum_{(a, b) \in \mathcal{M}_P} \mathrm{enc}(D_{a, b}(\pi)) \pmod{U} \qquad (P \in \mathcal{P}).$$

**Lemma 3 (Every Fiber of $\Phi$ is an Independent Set in $G_\varphi$).**
*For every $v \in (\mathbb{Z}_U)^{\mathcal{P}}$, the fiber $\mathcal{B}_v := \{\pi \in \mathcal{S} : \Phi(\pi) = v\}$ is an independent set in $G_\varphi$. Consequently,*
$$\alpha(G_\varphi) \;\ge\; \frac{|\mathcal{S}|}{U^R}.$$

*Proof.* Let $v \in (\mathbb{Z}_U)^{\mathcal{P}}$, let $\pi, \tau \in \mathcal{B}_v$, and suppose $y \in [N]$ satisfies $\pi|_{\varphi(y)} = \tau|_{\varphi(y)}$. We prove $\pi^{-1}(y) = \tau^{-1}(y)$, showing $\{\pi, \tau\} \notin E_\varphi$.

Let $a \in [C]^n$ be the unique index with $y \in A_a$, set $x := \pi^{-1}(y)$, and let $b \in [C]^n$ be the unique index with $x \in A_b$. Write $x = \mathrm{id}(b)\cdot m + u_0$ and $y = \mathrm{id}(a)\cdot m + w_0$ with $u_0, w_0 \in [m]$.

- **Case 1: $(a, b) \notin H$.** Then $A_b \subseteq \varphi(y)$, so $x \in \varphi(y)$. From $\pi|_{\varphi(y)} = \tau|_{\varphi(y)}$ we get $\tau(x) = \pi(x) = y$, and since $\tau$ is a bijection, $\tau^{-1}(y) = x = \pi^{-1}(y)$.
- **Case 2: $(a, b) \in H$.** By Lemma 2(1), there is a unique $P \in \mathcal{P}$ with $(a, b) \in \mathcal{M}_P$. For every $(a', b') \in \mathcal{M}_P \setminus \{(a, b)\}$, Lemma 2(2) gives $A_{b'} \subseteq \varphi(y)$. Hence $\pi|_{\varphi(y)} = \tau|_{\varphi(y)}$ implies $\pi|_{A_{b'}} = \tau|_{A_{b'}}$, which implies $D_{a', b'}(\pi) = D_{a', b'}(\tau)$ and thus $\mathrm{enc}(D_{a', b'}(\pi)) = \mathrm{enc}(D_{a', b'}(\tau))$ for every $(a', b') \in \mathcal{M}_P \setminus \{(a, b)\}$. Because $\pi, \tau \in \mathcal{B}_v$, we have
  $$\sum_{(a', b') \in \mathcal{M}_P} \mathrm{enc}(D_{a', b'}(\pi)) \;\equiv\; v_P \;\equiv\; \sum_{(a', b') \in \mathcal{M}_P} \mathrm{enc}(D_{a', b'}(\tau)) \pmod{U}.$$
  Canceling the matching terms for $(a', b') \in \mathcal{M}_P \setminus \{(a, b)\}$ in $\mathbb{Z}_U$ yields $\mathrm{enc}(D_{a, b}(\pi)) \equiv \mathrm{enc}(D_{a, b}(\tau)) \pmod{U}$. Since $\mathrm{enc} : \mathcal{U} \to \mathbb{Z}_U$ is bijective, $D_{a, b}(\pi) = D_{a, b}(\tau)$. Because $(u_0, w_0) \in D_{a, b}(\pi)$, we obtain $(u_0, w_0) \in D_{a, b}(\tau)$, meaning $\tau(x) = \tau(\mathrm{id}(b)\cdot m + u_0) = \mathrm{id}(a)\cdot m + w_0 = y$, and therefore $\tau^{-1}(y) = x = \pi^{-1}(y)$.

Thus no two distinct vertices in $\mathcal{B}_v$ are adjacent in $G_\varphi$. Since $\mathcal{S} = \bigsqcup_{v \in (\mathbb{Z}_U)^{\mathcal{P}}} \mathcal{B}_v$ and $|(\mathbb{Z}_U)^{\mathcal{P}}| = U^R$, the pigeonhole principle yields some $v^* \in (\mathbb{Z}_U)^{\mathcal{P}}$ with $\alpha(G_\varphi) \ge |\mathcal{B}_{v^*}| \ge |\mathcal{S}| / U^R$. $\square$

---

## 3. Elementary Counting and Analytic Lemmas

**Lemma 4 (Exact Union Bound on $|\mathcal{S}|$).**
*Let $r := k_{\max} + 1$ with $1 \le r \le m$. Then*
$$|\mathcal{S}| \;\ge\; N! \cdot \left(1 - |H| \cdot \frac{\binom{m}{r}^2}{\binom{N}{r}}\right).$$
*In particular, if $2 \cdot |H| \cdot \binom{m}{r}^2 \le \binom{N}{r}$, then $|\mathcal{S}| \ge \frac{1}{2} N!$.*

*Proof.* We have $S_N \setminus \mathcal{S} = \bigcup_{(a, b) \in H} E_{a, b}$, where $E_{a, b} := \{\pi \in S_N : |D_{a, b}(\pi)| \ge r\}$. Fix $(a, b) \in H$. Every $\pi \in E_{a, b}$ contains at least one partial bijection $D \subseteq D_{a, b}(\pi)$ of exact cardinality $|D| = r$. There are $\binom{m}{r}^2 r!$ partial bijections $D \subseteq [m] \times [m]$ of cardinality $r$, and for each fixed $D$ there are exactly $(N - r)!$ permutations $\pi \in S_N$ satisfying $D \subseteq D_{a, b}(\pi)$ (since $r$ distinct inputs in $A_b$ have prescribed distinct outputs in $A_a$, leaving all $(N - r)!$ bijections on the remaining $N - r$ elements). Therefore
$$|E_{a, b}| \;\le\; \binom{m}{r}^2 r!\, (N - r)! \;=\; N! \cdot \frac{\binom{m}{r}^2}{\binom{N}{r}}.$$
Summing over all $(a, b) \in H$ gives $|S_N \setminus \mathcal{S}| \le |H| \cdot N! \cdot \binom{m}{r}^2 / \binom{N}{r}$, and subtracting from $N!$ completes the proof. $\square$

**Lemma 5 (Elementary Upper Bound on $I_N / N!$).**
*For every integer $N \ge 1$,*
$$\frac{I_N}{N!} \;<\; \left(\frac{e}{N}\right)^{N/2} e^{\sqrt{N}}, \qquad\text{and hence}\qquad (N!)^2 \;>\; I_N^2 \cdot \left(\frac{N}{e}\right)^N e^{-2\sqrt{N}}.$$

*Proof.* Set $x := \sqrt{N} > 0$. Since all terms in the Maclaurin series of $e^x$ and $e^{x^2/2}$ are strictly positive, truncating both series strictly decreases their product:
$$e^{x + x^2/2} \;=\; e^x \cdot e^{x^2/2} \;>\; \left(\sum_{a=0}^{N} \frac{x^a}{a!}\right)\left(\sum_{j=0}^{\lfloor N/2 \rfloor} \frac{x^{2j}}{2^j j!}\right).$$
Keeping only the cross-terms with $a = N - 2j$ ($0 \le j \le \lfloor N/2 \rfloor$), all of which are positive, gives
$$e^{\sqrt{N} + N/2} \;>\; \sum_{j=0}^{\lfloor N/2 \rfloor} \frac{x^{N - 2j}}{(N - 2j)!} \cdot \frac{x^{2j}}{2^j j!} \;=\; x^N \sum_{j=0}^{\lfloor N/2 \rfloor} \frac{1}{(N - 2j)!\, 2^j\, j!} \;=\; N^{N/2} \cdot \frac{I_N}{N!}.$$
Dividing by $N^{N/2} > 0$ gives the first inequality; squaring both sides (both strictly positive) and rearranging yields $(N!)^2 > I_N^2 (N / e)^N e^{-2\sqrt{N}}$. $\square$

**Lemma 6 (Elementary Rational Brackets for $e$).**
*We have $2 < e < \frac{87}{32}$.*

*Proof.* From $e = \sum_{j=0}^\infty \frac{1}{j!}$, the lower bound $e > 1 + 1 = 2$ is immediate. For the upper bound, for every integer $j \ge 0$ we have $(4 + j)! = 24 \cdot \prod_{s=1}^{j} (4 + s) \ge 24 \cdot 5^j$, with strict inequality for all $j \ge 2$. Hence
$$e \;=\; 1 + 1 + \frac{1}{2} + \frac{1}{6} + \sum_{j=0}^{\infty} \frac{1}{(4 + j)!} \;<\; \frac{8}{3} + \frac{1}{24} \sum_{j=0}^{\infty} \frac{1}{5^j} \;=\; \frac{8}{3} + \frac{1}{24}\cdot\frac{5}{4} \;=\; \frac{256 + 5}{96} \;=\; \frac{261}{96} \;=\; \frac{87}{32}. \quad \square$$

---

## 4. Explicit Finite Counterexample and Exact-Integer Proof

Choose the concrete integers
$$C := 16, \qquad n := 10, \qquad \mu := 16, \qquad k_{\max} := 57,$$
and set $m := \mu (C - 1)^n = 16 \cdot 15^{10}$. The derived exact integers are:
- $K = C^n = 16^{10} = 1{,}099{,}511{,}627{,}776$,
- $m = 16 \cdot 15^{10} = 9{,}226{,}406{,}250{,}000$,
- $N = K m = 16^{11} \cdot 15^{10} = 10{,}144{,}540{,}954{,}460{,}160{,}000{,}000{,}000$,
- $T = m (16^{10} - 15^{10}) = 4{,}824{,}130{,}186{,}332{,}718{,}593{,}750{,}000$ (note $1 \le T < N/2 < N - 1$),
- $|H| = 16^{10} \cdot 15^{10} = 634{,}033{,}809{,}653{,}760{,}000{,}000{,}000$,
- $R = \binom{16}{2}^{10} = 120^{10} = 619{,}173{,}642{,}240{,}000{,}000{,}000$,
- $D := \mu \cdot 2^{n - 1} = 16 \cdot 2^9 = 8{,}192$.

Observe the exact divisibility identity
$$2 R \cdot D \;=\; 2 \cdot \left(\frac{16 \cdot 15}{2}\right)^{10} \cdot (16 \cdot 2^9) \;=\; 2 \cdot \frac{16^{10} \cdot 15^{10}}{2^{10}} \cdot 16 \cdot 2^9 \;=\; 16^{11} \cdot 15^{10} \;=\; N.$$

The exact-integer script [verify.py](file:///Users/kev/Documents/open-math/targets/magnification-meta-nonadaptive-mkp-r2/verify.py) (with zero floating-point operations) computes the exact integer $U = \sum_{j=0}^{57} \binom{m}{j}^2 j!$ ($4{,}656$ bits) and verifies the following three exact integer inequalities in $< 0.1$ seconds:

1. **Good-set tail bound ($r = k_{\max} + 1 = 58$):**
   $$2 \cdot |H| \cdot \binom{m}{58}^2 \;\le\; \binom{N}{58}$$
   *(LHS has $4{,}556$ bits; RHS has $4{,}558$ bits).*
2. **Subexponential absorption:**
   $$R \;\ge\; 2 \qquad\text{and}\qquad N \;\le\; (R - 1)^2$$
   *($N$ has $84$ bits; $(R - 1)^2$ has $139$ bits).*
3. **$(2R)$-th root comparison ($D = 8{,}192$):**
   $$32 \cdot (64 N)^{8192} \;>\; 87 \cdot U \cdot \left(87 (T + 1)\right)^{8192}$$
   *(LHS has $729{,}658$ bits; RHS has $729{,}159$ bits — a $499$-bit margin).*

### Proof that (1)–(3) Imply $2^N \cdot \alpha(G_\varphi)^2 > I_N^2 \cdot (T + 1)^N$

1. By (1) and Lemma 4, $|\mathcal{S}| \ge \frac{1}{2} N!$. By Lemma 3, $\alpha(G_\varphi) \ge \frac{|\mathcal{S}|}{U^R} \ge \frac{N!}{2 U^R}$. Squaring both sides and multiplying by $2^N$ gives
   $$2^N \cdot \alpha(G_\varphi)^2 \;\ge\; \frac{2^N (N!)^2}{4 U^{2R}}.$$
2. Applying Lemma 5 ($(N!)^2 > I_N^2 (N/e)^N e^{-2\sqrt{N}}$) yields
   $$2^N \cdot \alpha(G_\varphi)^2 \;>\; I_N^2 \cdot (T + 1)^N \cdot \frac{\left(\frac{2 N}{e (T + 1)}\right)^N}{4 e^{2\sqrt{N}} U^{2R}}.$$
3. By Lemma 6 ($e > 2$) and (2) ($R \ge 2$ and $\sqrt{N} \le R - 1$), we have $4 < e^2$ and $2\sqrt{N} + 2 \le 2R$, hence
   $$4 e^{2\sqrt{N}} \;<\; e^{2\sqrt{N} + 2} \;\le\; e^{2R}.$$
4. Using $N = 2 R D$ together with Step 3 gives
   $$\frac{\left(\frac{2 N}{e (T + 1)}\right)^N}{4 e^{2\sqrt{N}} U^{2R}} \;>\; \frac{\left(\frac{2 N}{e (T + 1)}\right)^{2 R D}}{(e U)^{2R}} \;=\; \left(\frac{\left(\frac{2 N}{e (T + 1)}\right)^D}{e U}\right)^{2R}.$$
5. By Lemma 6 ($0 < e < \frac{87}{32}$) and (3),
   $$\frac{\left(\frac{2 N}{e (T + 1)}\right)^D}{e U} \;>\; \frac{\left(\frac{64 N}{87 (T + 1)}\right)^D}{\frac{87}{32} U} \;=\; \frac{32 \cdot (64 N)^D}{87 \cdot U \cdot \left(87 (T + 1)\right)^D} \;>\; 1.$$
6. Raising to the positive integer power $2R$ gives $\left(\frac{(2N/(e(T+1)))^D}{eU}\right)^{2R} > 1$, and combining with Steps 2 and 4 yields
   $$2^N \cdot \alpha(G_\varphi)^2 \;>\; I_N^2 \cdot (T + 1)^N.$$

This contradicts the conjectured inequality $2^N \cdot \alpha(G_\varphi)^2 \le I_N^2 \cdot (T + 1)^N$ for the valid parameters $(N, T, \varphi)$, refuting `magnification-meta-nonadaptive-mkp-r2`. $\blacksquare$

---

## 5. Structural Remark (Scope of the Refutation)

- The same elementary hypercube-derangement family ($m = \Theta(K \log K)$, $K = C^n$, $C \approx n / \ln(1/(1-c))$) gives a **strongly non-adaptive** permutation inverter with $S_{\mathrm{sna}}(N, cN) = O\!\left(\frac{N \log N}{2^n}\right) = o(N)$ bits of advice for every fixed linear query fraction $c \in (0, 2/e)$ — and even down to sublinear queries $T = O\!\left(\frac{N \log\log N}{\log N}\right)$ via $C = n^2$ — refuting the conjecture's $\Omega(N)$ advice lower bound across the entire linear-$T$ regime (while remaining consistent with `GGK24`'s $ST = \Omega(N \log N \log T)$ lower bound).
- Notably, the fixed-$T = 2$ specialization $2^N \alpha(G_\varphi)^2 \le I_N^2 \cdot 3^N$ is unaffected by this linear/near-linear-$T$ construction and remains open.
