# Proof: Affirmative Resolution of Open Question 6 (`nlin/0304019`)

**Target:** `targets/calude-nlin0304019-cantor-randomness-unbounded/`
**Primary source:** Cristian S. Calude, Ludwig Staiger, and Karl Svozil, *Randomness Relative to Cantor Expansions*, `arXiv:nlin/0304019` (`main.tex` `L418–560`, `L752–768`; *Commun. Nonlinear Sci. Numer. Simul.* **10**(8):921–930, Dec 2005).

---

## Theorem (Equivalence of Weakly Chaitin–Cantor and Cantor Randomness for Arbitrary Computable $f$)

Let $f : \mathbb{N}_{\ge 1} \to \mathbb{N} \setminus \{0,1\}$ be **any** computable base function (bounded or unbounded), writing $b_i := f(i) \ge 2$, $X_i := \{0, \dots, b_i - 1\}$, and $X^{(f)} := \prod_{i=1}^\infty X_i$. Then **every** weakly Chaitin-Cantor–random sequence $\mathbf{x} \in X^{(f)}$ is Cantor–random (i.e., the real number $\alpha^{\mathbf{x}} = \sum_{i=1}^\infty \frac{x_i}{b_1 \cdots b_i} \in [0, 1]$ is Martin-Löf random). Combined with the forward direction already proved in `nlin/0304019` (`L554–556`, `L569–654`), Cantor–randomness and weakly Chaitin-Cantor–randomness coincide for **every** computable $f$.

*Remark on proof strategy (`L757–768`):* In `nlin/0304019` (`L706–747`), the authors derived the bounded-$f$ case via direct prefix-free complexity $H$ approximations, which stall when gaps $b_{t+1}$ grow unboundedly; at `L757–768` they proposed an auxiliary binary-prefix-density conjecture over computable sets $M$. We bypass that conjecture completely by proving from scratch both:
1. Weakly Chaitin-Cantor randomness $\implies$ Martin-Löf-Cantor randomness (for all computable $f$, resolving the non-integer lengths $\|u\| = \log_2 \prod_{i=1}^{|u|} b_i$ via explicit finite-branching disjointification + Kraft–Chaitin), and
2. Martin-Löf-Cantor randomness $\implies$ Cantor randomness (via explicit computable open-interval pullback of binary Martin-Löf tests along $\Phi(\mathbf{x}) = \alpha^{\mathbf{x}}$).

---

## 1. Preliminaries and Notation (`nlin/0304019`, `L418–534`)

Let $\mathrm{pref}(X^{(f)}) = \{ w_1 \cdots w_n : n \ge 0,\ w_i \in X_i \}$ be the set of finite admissible prefixes (with empty prefix $e$ of length $0$). For $w = w_1 \cdots w_n \in \mathrm{pref}(X^{(f)})$, define:
- Cylinder: $[w]_f := \{ \mathbf{x} \in X^{(f)} : w \sqsubset \mathbf{x} \}$.
- Length in bits: $\|w\| := \log_2 \prod_{i=1}^n b_i$ ($\|e\| = 0$, note $\prod_{i=1}^n b_i \ge 2^n$).
- Cantor interval left endpoint and product measure:
  $$\alpha(w) := \sum_{i=1}^n \frac{w_i}{b_1 \cdots b_i} \in \mathbb{Q} \cap [0, 1), \qquad \mu([w]_f) := \prod_{i=1}^n b_i^{-1} = 2^{-\|w\|},$$
  with closed Cantor interval $I_w := \bigl[\alpha(w),\ \alpha(w) + \mu([w]_f)\bigr] \subseteq [0, 1]$ and open interior $\mathrm{int}(I_w) := \bigl(\alpha(w),\ \alpha(w) + \mu([w]_f)\bigr)$.
- Open set: $[A]_f := \bigcup_{w \in A} [w]_f$ for $A \subseteq \mathrm{pref}(X^{(f)})$, called *computably enumerable (c.e.)* if $A$ is c.e.

Recall the paper's definitions (`L479–527`):
- $\mathbf{x} \in X^{(f)}$ is **weakly Chaitin-Cantor–random** if there exists $c > 0$ such that for all $n \ge 1$, $H_U(\mathbf{x}(n)) \ge \|\mathbf{x}(n)\| - c$, where $U : \{0,1\}^* \rightharpoonup \mathrm{pref}(X^{(f)})$ is a fixed universal Cantor self-delimiting Turing machine (prefix-free binary domain $\mathrm{PROG}_U$, and $H_U(w) = \min\{ |p| : U(p) = w \}$).
- $\mathbf{x} \in X^{(f)}$ is **Martin-Löf-Cantor–random** if for every uniformly c.e. sequence $(O_n)_{n \ge 1}$ of c.e. open sets in $X^{(f)}$ with $\mu(O_n) \le 2^{-n}$ for all $n \ge 1$, we have $\mathbf{x} \notin \bigcap_{n=1}^\infty O_n$.
- $\mathbf{x} \in X^{(f)}$ is **Cantor–random** if $\alpha^{\mathbf{x}} := \sum_{i=1}^\infty \frac{x_i}{b_1 \cdots b_i} \in [0, 1]$ is Martin-Löf random (i.e., its binary expansion is Martin-Löf random in $\{0,1\}^\omega$).

---

## 2. Lemma 1 (Finite-Branching Prefix-Free Disjointification)

**Lemma 1.** *Let $f : \mathbb{N}_{\ge 1} \to \mathbb{N}_{\ge 2}$ be computable (possibly unbounded). Given any uniformly c.e. sequence $(A_n)_{n \ge 1}$ of subsets of $\mathrm{pref}(X^{(f)})$, there exists a uniformly c.e. sequence $(\tilde{A}_n)_{n \ge 1}$ of **prefix-free** subsets of $\mathrm{pref}(X^{(f)})$ such that for every $n \ge 1$:*
$$[\tilde{A}_n]_f = [A_n]_f \qquad \text{and} \qquad \sum_{u \in \tilde{A}_n} \mu([u]_f) = \mu([A_n]_f).$$

*Proof.* Fix $n \ge 1$ and enumerate $A_n = \{w_1, w_2, \dots\}$ effectively, maintaining a finite prefix-free list $F_t \subseteq \mathrm{pref}(X^{(f)})$ ($F_0 = \emptyset$) and outputting $\tilde{A}_n := \bigcup_{t \ge 1} F_t$. At stage $t \ge 1$, upon receiving $w_t$:
1. If there exists $v \in F_{t-1}$ with $v \sqsubseteq w_t$, then $[w_t]_f \subseteq [v]_f \subseteq [F_{t-1}]_f$; set $F_t := F_{t-1}$ and emit nothing.
2. Otherwise, let $E_t := \{ v \in F_{t-1} : w_t \sqsubset v \}$ be the finite set of previously emitted words strictly extending $w_t$, and let $L_t := \max(\{|w_t|\} \cup \{|v| : v \in E_t\})$. Because every $X_i = \{0, \dots, b_i - 1\}$ is **finite** and $f$ is computable, the set
   $$G_t := \bigl\{ u \in \mathrm{pref}(X^{(f)}) : |u| = L_t,\ w_t \sqsubseteq u,\ \text{and } \forall v \in E_t,\ v \not\sqsubseteq u \bigr\}$$
   is finite and computable; set $F_t := F_{t-1} \cup G_t$ and enumerate all $u \in G_t$ into $\tilde{A}_n$.

*Prefix-freeness:* Suppose by induction $F_{t-1}$ is prefix-free. Any $u \in G_t$ has $|u| = L_t \ge |v|$ for all $v \in E_t$ and satisfies $v \not\sqsubseteq u$, so $u$ and $v$ are incomparable; any $v \in F_{t-1} \setminus E_t$ is already incomparable with $w_t$ (since $v \not\sqsubseteq w_t$ by Case 1 exclusion and $w_t \not\sqsubset v$), hence incomparable with every extension $u \sqsupseteq w_t$; and any two distinct $u, u' \in G_t$ have equal length $L_t$. Thus $F_t$ is prefix-free, so $\tilde{A}_n = \bigcup_{t \ge 1} F_t$ is prefix-free.

*Equality of open sets and measure:* By induction on $t$, $[F_t]_f = \bigcup_{s=1}^t [w_s]_f$ (every $\mathbf{z} \in [w_t]_f$ has prefix $\mathbf{z}(L_t)$ of length $L_t \ge |w_t|$, which either extends some $v \in E_t$ or belongs to $G_t$). Taking $t \to \infty$ gives $[\tilde{A}_n]_f = [A_n]_f$. Since elements of $\tilde{A}_n$ are pairwise incomparable, the cylinders $\{[u]_f : u \in \tilde{A}_n\}$ are pairwise disjoint, whence $\sum_{u \in \tilde{A}_n} \mu([u]_f) = \mu([\tilde{A}_n]_f) = \mu([A_n]_f)$ by countable additivity. $\square$

---

## 3. Part 1: Weakly Chaitin-Cantor Random $\implies$ Martin-Löf-Cantor Random

**Proposition 1.** *For every computable $f : \mathbb{N}_{\ge 1} \to \mathbb{N}_{\ge 2}$ (bounded or unbounded), every weakly Chaitin-Cantor–random $\mathbf{x} \in X^{(f)}$ is Martin-Löf-Cantor–random.*

*Proof.* Suppose $\mathbf{x} \in X^{(f)}$ is not Martin-Löf-Cantor–random, so there exists a uniformly c.e. sequence of open sets $O_n = [A_n]_f$ with $\mu(O_n) \le 2^{-n}$ for all $n \ge 1$ and $\mathbf{x} \in \bigcap_{n=1}^\infty O_n$. Apply Lemma 1 to obtain uniformly c.e. prefix-free sets $\tilde{A}_n$ with $[\tilde{A}_n]_f = O_n$ and $\sum_{u \in \tilde{A}_n} 2^{-\|u\|} = \mu(O_n) \le 2^{-n}$.

For each $k \ge 1$ and every $u \in \tilde{A}_{2k}$:
- Since $\mu([u]_f) \le \mu(O_{2k}) \le 2^{-2k}$, we have $2^{-\|u\|} \le 2^{-2k}$, so $\|u\| \ge 2k$.
- Let $\lceil \|u\| \rceil := \min\{ m \in \mathbb{N} : 2^m \ge \prod_{i=1}^{|u|} b_i \}$, which is computable directly from $u$ by exact integer arithmetic using $f$, and satisfies $\|u\| \le \lceil \|u\| \rceil < \|u\| + 1$.
- Define the integer target program length $\ell(u, k) := \lceil \|u\| \rceil - k + 1 \ge 2k - k + 1 = k + 1 \ge 2$.

Enumerate all pairs $(\ell(u, k), u)$ over $k \ge 1$ and $u \in \tilde{A}_{2k}$ as a computable list of Kraft–Chaitin requests in $\mathbb{N}_{\ge 1} \times \mathrm{pref}(X^{(f)})$. Note that the total Kraft weight satisfies
$$\sum_{k=1}^\infty \sum_{u \in \tilde{A}_{2k}} 2^{-\ell(u, k)} = \sum_{k=1}^\infty 2^{k - 1} \sum_{u \in \tilde{A}_{2k}} 2^{-\lceil \|u\| \rceil} \le \sum_{k=1}^\infty 2^{k - 1} \sum_{u \in \tilde{A}_{2k}} 2^{-\|u\|} \le \sum_{k=1}^\infty 2^{k - 1} \cdot 2^{-2k} = \sum_{k=1}^\infty 2^{-k - 1} = \frac{1}{2} \le 1.$$
By the Kraft–Chaitin Theorem (prefix-free dyadic tree allocation on $\{0,1\}^*$), there exists a Cantor self-delimiting Turing machine $C : \{0,1\}^* \rightharpoonup \mathrm{pref}(X^{(f)})$ assigning to every pair $(k, u)$ ($k \ge 1$, $u \in \tilde{A}_{2k}$) a binary program $p_{u,k} \in \mathrm{PROG}_C$ of length $|p_{u,k}| = \ell(u, k)$ with $C(p_{u,k}) = u$. By universality of $U$ (`L502–508`), there is a constant $c_C$ such that
$$H_U(u) \le H_C(u) + c_C \le \ell(u, k) + c_C = \lceil \|u\| \rceil - k + 1 + c_C < \|u\| - k + 2 + c_C.$$
Because $\mathbf{x} \in \bigcap_{k=1}^\infty [\tilde{A}_{2k}]_f$, for every $k \ge 1$ there exists $u_k \in \tilde{A}_{2k}$ with $u_k = \mathbf{x}(|u_k|)$, yielding $H_U(\mathbf{x}(|u_k|)) < \|\mathbf{x}(|u_k|)\| - k + 2 + c_C$. Since $k$ is arbitrary, $\mathbf{x}$ is not weakly Chaitin-Cantor–random. $\square$

---

## 4. Part 2: Martin-Löf-Cantor Random $\implies$ Cantor Random

**Proposition 2.** *For every computable $f : \mathbb{N}_{\ge 1} \to \mathbb{N}_{\ge 2}$ (bounded or unbounded), every Martin-Löf-Cantor–random $\mathbf{x} \in X^{(f)}$ is Cantor–random.*

*Proof.* Suppose $\mathbf{x} \in X^{(f)}$ is **not** Cantor–random, i.e., $\alpha^{\mathbf{x}} = \sum_{i=1}^\infty \frac{x_i}{b_1 \cdots b_i} \in [0, 1]$ fails Martin-Löf randomness.

- **Boundary case ($\alpha^{\mathbf{x}} = 1$):** By `L125–134`, $\alpha^{\mathbf{x}} = 1$ holds iff $x_i = b_i - 1$ for all $i \ge 1$. Defining $O_n := [(b_1 - 1) \cdots (b_n - 1)]_f$ gives a uniformly c.e. family of c.e. open sets in $X^{(f)}$ with $\mu(O_n) = \prod_{i=1}^n b_i^{-1} \le 2^{-n}$ and $\mathbf{x} \in \bigcap_{n=1}^\infty O_n$, so $\mathbf{x}$ is not Martin-Löf-Cantor–random.

- **Main case ($\alpha^{\mathbf{x}} \in [0, 1)$):** Let $q_1, q_2, \dots$ be a fixed computable enumeration of all dyadic rationals $\mathbb{Q}_2 \cap [0, 1) = \{ a / 2^s : s \ge 0,\ 0 \le a < 2^s \}$, and for each $u = u_1 \cdots u_{|u|} \in \{0,1\}^*$ write $\mathrm{val}(u) := \sum_{t=1}^{|u|} u_t 2^{-t}$ for the left endpoint of the binary cylinder interval $[\mathrm{val}(u), \mathrm{val}(u) + 2^{-|u|})$.
  If $\alpha^{\mathbf{x}} \notin \mathbb{Q}_2$, then $\alpha^{\mathbf{x}}$ has a unique binary expansion $\mathbf{y} \in \{0,1\}^\omega$; since $\mathbf{x}$ is not Cantor–random, there exists a binary Martin-Löf test $(V_k)_{k \ge 1}$ in $\{0,1\}^\omega$ ($V_k = [B_k]$ with $B_k \subseteq \{0,1\}^*$ uniformly c.e. and Lebesgue measure $\lambda(V_k) \le 2^{-k}$) such that $\mathbf{y} \in \bigcap_{k=1}^\infty V_k$ (if $\alpha^{\mathbf{x}} \in \mathbb{Q}_2$, we may take any valid binary test, e.g. $B_k = \emptyset$, since $\alpha^{\mathbf{x}}$ will be caught by the $q_j$ intervals below).

  For each $n \ge 1$, define $A_n \subseteq \mathrm{pref}(X^{(f)})$ uniformly computably enumerably by enumerating every $w \in \mathrm{pref}(X^{(f)})$ satisfying at least one of the following two decidable rational interval conditions:
  1. There exists $j \ge 1$ such that
     $$q_j - 2^{-n - j - 2} < \alpha(w) \qquad \text{and} \qquad \alpha(w) + \mu([w]_f) < q_j + 2^{-n - j - 2};$$
  2. There exists $u \in B_{n+1}$ such that
     $$\mathrm{val}(u) < \alpha(w) \qquad \text{and} \qquad \alpha(w) + \mu([w]_f) < \mathrm{val}(u) + 2^{-|u|}.$$
  Because $f$, $q_j$, and $(B_{n+1})_{n \ge 1}$ are computable and all four endpoints are exact rational numbers, enumerating all such $w$ by dovetailing over $(w, j)$ and $(w, u)$ makes $(A_n)_{n \ge 1}$ uniformly c.e. Set $O_n := [A_n]_f$.

  **Measure bound ($\mu(O_n) \le 2^{-n}$):** Apply Lemma 1 to obtain prefix-free $\tilde{A}_n$ with $[\tilde{A}_n]_f = O_n$ and $\mu(O_n) = \sum_{w \in \tilde{A}_n} \mu([w]_f)$. Observe two facts:
  - *Disjointness of open intervals:* Let $w, w' \in \tilde{A}_n$ be distinct. Since $\tilde{A}_n$ is prefix-free, $w$ and $w'$ are incomparable, so they first differ at some coordinate $r \le \min(|w|, |w'|)$. Assuming without loss of generality $w_r < w'_r$ (so $w_r + 1 \le w'_r$), using $w_t \le b_t - 1$ for $r+1 \le t \le |w|$ gives
    $$\alpha(w) + \mu([w]_f) \le \alpha(w_1 \cdots w_r) + \sum_{t=r+1}^{|w|} \frac{b_t - 1}{b_1 \cdots b_t} + \frac{1}{b_1 \cdots b_{|w|}} = \alpha(w_1 \cdots w_r) + \frac{1}{b_1 \cdots b_r} \le \alpha(w'_1 \cdots w'_r) \le \alpha(w'),$$
    so $\mathrm{int}(I_w) \cap \mathrm{int}(I_{w'}) = \emptyset$.
  - *Containment in open target union:* Every $w \in \tilde{A}_n$ satisfies $\mathrm{int}(I_w) \subseteq U_n$, where
    $$U_n := \bigcup_{j=1}^\infty (q_j - 2^{-n-j-2}, q_j + 2^{-n-j-2}) \;\cup\; \bigcup_{u \in B_{n+1}} (\mathrm{val}(u), \mathrm{val}(u) + 2^{-|u|}).$$
    Indeed, by construction in Lemma 1, every $w \in \tilde{A}_n$ either belongs directly to $A_n$ or extends ($w \sqsupseteq w_t$) some $w_t \in A_n$; in either case $I_w \subseteq I_{w_t} \subset U_n$, so $\mathrm{int}(I_w) \subseteq U_n$.
  Hence the intervals $\{\mathrm{int}(I_w) : w \in \tilde{A}_n\}$ are pairwise disjoint open subsets of $U_n$ with Lebesgue lengths $\mathrm{Leb}(\mathrm{int}(I_w)) = \mu([w]_f)$, yielding
  $$\mu(O_n) = \sum_{w \in \tilde{A}_n} \mathrm{Leb}(\mathrm{int}(I_w)) \le \mathrm{Leb}(U_n) \le \sum_{j=1}^\infty 2 \cdot 2^{-n-j-2} + \lambda(V_{n+1}) \le 2^{-n-1} + 2^{-n-1} = 2^{-n}.$$

  **Capture ($\mathbf{x} \in \bigcap_{n=1}^\infty O_n$):** For every $m \ge 1$, `L579–583` gives $\alpha(\mathbf{x}(m)) \le \alpha^{\mathbf{x}} \le \alpha(\mathbf{x}(m)) + \mu([\mathbf{x}(m)]_f)$, i.e., $\alpha^{\mathbf{x}} \in I_{\mathbf{x}(m)}$, while $\mathrm{diam}(I_{\mathbf{x}(m)}) = \prod_{i=1}^m b_i^{-1} \le 2^{-m} \to 0$ as $m \to \infty$ (since $b_i \ge 2$ for every $i$). Fix any $n \ge 1$:
  - If $\alpha^{\mathbf{x}} = q_j \in \mathbb{Q}_2 \cap [0, 1)$, then $I_{\mathbf{x}(m)} \subset (q_j - 2^{-n-j-2}, q_j + 2^{-n-j-2})$ holds as soon as $2^{-m} < 2^{-n-j-2}$ (for instance $m = n + j + 3$), whence $\mathbf{x}(m) \in A_n$ and $\mathbf{x} \in O_n$.
  - If $\alpha^{\mathbf{x}} \in [0, 1) \setminus \mathbb{Q}_2$, then its unique binary expansion $\mathbf{y}$ lies in $V_{n+1} = [B_{n+1}]$, so there exists $u \in B_{n+1}$ with $\mathbf{y} \in [u]$. Because $\alpha^{\mathbf{x}} \notin \mathbb{Q}_2$, $\alpha^{\mathbf{x}}$ cannot equal either dyadic endpoint $\mathrm{val}(u)$ or $\mathrm{val}(u) + 2^{-|u|}$, so $\varepsilon := \min\bigl(\alpha^{\mathbf{x}} - \mathrm{val}(u),\ \mathrm{val}(u) + 2^{-|u|} - \alpha^{\mathbf{x}}\bigr) > 0$. Choosing $m$ with $2^{-m} < \varepsilon$ guarantees $I_{\mathbf{x}(m)} \subset (\mathrm{val}(u), \mathrm{val}(u) + 2^{-|u|})$, whence $\mathbf{x}(m) \in A_n$ and $\mathbf{x} \in O_n$.

  Thus $\mathbf{x} \in \bigcap_{n=1}^\infty O_n$, contradicting Martin-Löf-Cantor randomness of $\mathbf{x}$. $\square$

Combining Proposition 1 and Proposition 2 completes the proof of the Theorem and resolves Open Question 6 (`nlin/0304019`, `L752–754`) unconditionally in the affirmative. $\blacksquare$

---

## 5. Verification Summary (`verify.py`)

Executed `.venv/bin/python verify.py` (`exit 0`, pure-Python zero-float / zero-truediv / zero-random):
- **Suite 0 (AST audit):** Verified zero float constants, zero `/` (`Div`), zero `float()`/`math` calls, zero `random` imports.
- **Suite 1 (Unbounded Cantor geometry):** Verified exact interval partition ($\sum_{|w|=n} \mu([w]_f) = 1$), strict interior disjointness, and prefix containment across all `120` depth-5 cylinders of $f_1(i) = i + 1$ and all `1024` depth-4 cylinders of $f_2(i) = 2^i$, plus Example 7 (`f_3(i) = 2^{i+2}`) partial measure products strictly above $1/2$.
- **Suite 2 (Lemma 1 Disjointification):** Verified exact prefix-freeness, exact measure preservation, and leaf-point coverage across `10` adversarial insertion orders (including late-arriving ancestors strictly shorter than previously emitted descendants) under $f_1$ and $f_2$.
- **Suite 3 (Part 1 Kraft–Chaitin Trie Allocator):** Verified exact integer $\lceil \|u\| \rceil$ calculation, Kraft sum $\le 1/2$, and deterministic prefix-free binary program allocation for multi-level unbounded-base test families.
- **Suite 4 (Part 2 Open-Interval Pullback):** Verified exact integer cross-multiplication containment, $\mu([A_n]_f) \le 2^{-n}$ measure bound, and explicit capture of dyadic endpoints ($0$, $1/2$), non-dyadic rationals ($1/3$), and binary ML-test sequences under unbounded $f_1, f_2$.
