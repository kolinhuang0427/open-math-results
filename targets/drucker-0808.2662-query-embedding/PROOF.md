# Proof of Drucker's Query-Model Embedding Conjecture and Universality of Communication Complexity for Economic Cost Functions

- **Target:** [`TARGET.md`](TARGET.md) — Andrew Drucker, *"Multitask Efficiencies in the Decision Tree Model"*, `arXiv:0808.2662v3` (2008 / *CCC* 2009; MIT PhD thesis 2012), Section 1 Conjecture (`main.tex`, lines 137–156, *"Query-Model Embedding Conjecture"*).
- **Main Result (Theorem 1):** Drucker's Query-Model Embedding Conjecture is **TRUE** for every integer $k \ge 1$ and every real $\delta \in (0, 1)$, witnessed by the explicit padded indexing gadget $f = \mathrm{IND}_n : \{0, 1\}^{2n} \to \{0, 1\}$ with $n = 2^b$ and $b = O\!\left(\frac{1}{\delta}\bigl(k + \log\frac{1}{\delta}\bigr)\right)$:
  $$(1 - \delta)\,\mathrm{cc}(f)\,D(g) \;\le\; \mathrm{cc}(g \circ f) \;\le\; \mathrm{cc}(f)\,D(g) \qquad \text{for every } g : \{0, 1\}^k \to \mathbb{N},$$
  with $\mathrm{cc}(f) = b + 1 > 0$.
- **Consequence (Corollary 2):** Combining Theorem 1 with Drucker's decision-tree universality theorem (`arXiv:0808.2662v3`, Theorem 1), the deterministic two-party communication model is **universal for economic cost functions**.

---

## 1. Exact Model, Definitions, and Explicit Gadget

We match `arXiv:0808.2662v3` (`main.tex`, lines 137–150) verbatim:

- For integers $n, k > 0$, a Boolean gadget $f : \{0, 1\}^{2n} \to \{0, 1\}$, and any $\mathbb{N}$-valued function $g : \{0, 1\}^k \to \mathbb{N}$, define $(g \circ f) : \{0, 1\}^{2nk} \to \mathbb{N}$ by
  $$(g \circ f)(x_1, y_1, \dots, x_k, y_k) \;:=\; g\bigl(f(x_1, y_1), \dots, f(x_k, y_k)\bigr),$$
  where Alice receives $x = (x_1, \dots, x_k) \in (\{0, 1\}^n)^k$ and Bob receives $y = (y_1, \dots, y_k) \in (\{0, 1\}^n)^k$.
- $\mathrm{cc}(h)$ denotes the deterministic, adaptive two-party communication complexity (worst-case total bits exchanged) of computing $h : \{0, 1\}^{2m} \to \mathbb{N}$ by a protocol in which Alice speaks first and both parties learn the output value. (Any deterministic protocol of cost $C$ is a binary tree of depth at most $C$ whose internal nodes partition either Alice's or Bob's current input set into two disjoint halves and whose leaves are monochromatic rectangles on which $h$ takes a single constant value in $\mathbb{N}$.)
- $D(g)$ denotes the deterministic adaptive decision-tree depth of computing $g : \{0, 1\}^k \to \mathbb{N}$.

### Definition of the Padded Indexing Gadget $f = \mathrm{IND}_n$

Fix any integer $k \ge 1$ and real $\delta \in (0, 1)$. Define the integer parameters:
$$U \;:=\; 4 k + 30 + 4 \lceil \log_2 k \rceil + 2 \left\lceil \log_2 \frac{1}{\delta} \right\rceil, \qquad b \;:=\; \left\lceil \frac{4 U}{\delta} \right\rceil, \qquad n \;:=\; 2^b, \qquad \tau \;:=\; \frac{\delta}{4} b.$$
Define $f : \{0, 1\}^n \times \{0, 1\}^n \to \{0, 1\}$ as follows: given $x, y \in \{0, 1\}^n$, interpret the first $b = \log_2 n$ bits of $x$ as an index $i(x) \in [n] := \{1, \dots, n\}$ (ignoring the remaining $n - b$ padding bits of $x$), and output
$$f(x, y) \;:=\; y_{i(x)} \in \{0, 1\}.$$
Restricting Alice's unused padding bits to $0^{n - b}$ identifies the effective input domain of $g \circ f$ with $[n]^k \times (\{0, 1\}^n)^k$, where for any subset $S \subseteq [k]$, $x_S \in [n]^S$, and $y_S \in (\{0, 1\}^n)^S$, we write $\mathrm{IND}_n^S(x_S, y_S) := \bigl(y_{j, x_j}\bigr)_{j \in S} \in \{0, 1\}^S$.

### Lemma 1 (Exact Communication Complexity of Padded Indexing)

For every integer $b \ge 1$ ($n = 2^b$), the padded indexing gadget $f : \{0, 1\}^{2n} \to \{0, 1\}$ satisfies
$$\mathrm{cc}(f) \;=\; b + 1 \;>\; 0.$$

*Proof.*
- **Upper bound ($\mathrm{cc}(f) \le b + 1$):** Alice speaks first and sends the first $b$ bits of $x$, specifying $i(x) \in [n]$. Bob replies with the single bit $y_{i(x)} \in \{0, 1\}$. Both Alice and Bob now know $f(x, y) = y_{i(x)}$, using $b + 1$ bits.
- **Lower bound ($\mathrm{cc}(f) \ge b + 1$):** Restrict Alice's input to the $n = 2^b$ distinct index encodings $x \in [n]$ (padding fixed to $0^{n-b}$), so the communication matrix $M_f$ has size $2^b \times 2^n$ (total entries $2^{b+n}$). Let $A \times B \subseteq [n] \times \{0, 1\}^n$ be any monochromatic rectangle of $f$ with $|A| = s \ge 1$. Because every $y \in B$ must take the same constant value on all $s$ coordinates in $A$, we have $|B| \le 2^{n - s}$, so
  $$|A \times B| \;\le\; s \cdot 2^{n - s} \;\le\; 2^{n - 1}$$
  (using $2^{s - 1} \ge s$ for all integers $s \ge 1$). Therefore, any monochromatic rectangle partition of $M_f$ contains at least $2^{b+n} / 2^{n-1} = 2^{b+1}$ leaves, forcing protocol depth $\mathrm{cc}(f) \ge \log_2(2^{b+1}) = b + 1$. $\square$

---

## 2. Elementary Parameter Bounds, Chernoff Lower Tail, and Cleanup Lemma

For any nonempty subset $X \subseteq [n]^J$ ($J \subseteq [k]$) and any nonempty $S \subseteq J$, write $X_S$ for the marginal distribution of $x_S$ when $x \sim \mathrm{Unif}(X)$, and define its min-entropy and deficiency by
$$H_\infty(X_S) \;:=\; \min_{a \in [n]^S} \log_2 \frac{1}{\Pr_{x \sim \mathrm{Unif}(X)}[x_S = a]}, \qquad D_\infty(X) \;:=\; |J|\,b - \log_2 |X| \;\ge\; 0.$$
Similarly, for any nonempty subset $Y \subseteq (\{0, 1\}^n)^k$, define its deficiency in $(\{0, 1\}^n)^k$ by
$$D_\infty(Y) \;:=\; k n - \log_2 |Y| \;\ge\; 0.$$

### Lemma 2 (Lower-Tail Chernoff Bound and Parameter Headroom)

1. **(Self-Contained Lower-Tail Chernoff Bound):** Let $Z_1, \dots, Z_R$ be independent $\mathrm{Bern}(p)$ random variables ($p \in (0, 1]$), and set $Z := \sum_{a=1}^R Z_a$. Then
   $$\Pr\!\left[Z \;\le\; \frac{3}{4} p R\right] \;\le\; \exp\!\left(-\frac{p R}{32}\right).$$
2. **(Parameter Inequalities):** With $U, b, n, \tau$ defined as in Section 1, let $u := \lfloor \tau \rfloor$, $\Delta := k b + 3 k$, and $R := \lfloor 2^{\tau - k - 2} / k \rfloor$. Then:
   - (a) $\bigl(1 - \frac{\delta}{4}\bigr) b - 1 \;\ge\; (1 - \delta)(b + 1)$;
   - (b) $2^{\tau - k - 2} / k \;\ge\; 2$, so $R \;\ge\; 2^{u - k - 3} / k$;
   - (c) $\frac{2^{-k} R}{32} \;>\; (\Delta + \log_2 3)\ln 2$, and hence $\exp\!\bigl(-2^{-k} R / 32\bigr) \;<\; \frac{1}{3} \cdot 2^{-\Delta}$.

*Proof.*
1. For every real $t \ge 0$, the function $h(t) := 1 - t + \frac{t^2}{2} - e^{-t}$ satisfies $h(0) = h'(0) = h''(0) = 0$ and $h'''(t) = e^{-t} > 0$, so $e^{-t} \le 1 - t + \frac{t^2}{2}$. Putting $\theta := \frac{1}{4}$ and using $1 + v \le e^v$ gives
   $$\mathbb{E}[e^{-\theta Z_a}] \;=\; 1 - p(1 - e^{-\theta}) \;\le\; 1 - p\!\left(\theta - \frac{\theta^2}{2}\right) \;\le\; \exp\!\left(-p\!\left(\theta - \frac{\theta^2}{2}\right)\right).$$
   By independence and Markov's inequality on $e^{-\theta Z}$,
   $$\Pr\!\left[Z \le \frac{3}{4} p R\right] \;\le\; e^{\frac{3}{4} \theta p R}\,\mathbb{E}[e^{-\theta Z}] \;\le\; \exp\!\left(-p R\!\left(\frac{\theta}{4} - \frac{\theta^2}{2}\right)\right) \;=\; \exp\!\left(-\frac{p R}{32}\right).$$

2. Since $U \ge 34$ is an integer and $\delta \in (0, 1)$, we have $b = \lceil 4 U / \delta \rceil \ge 4 U / \delta \ge 136 / \delta > 3 / \delta$:
   - **(a):** $\bigl(1 - \frac{\delta}{4}\bigr) b - 1 - (1 - \delta)(b + 1) = \frac{3\delta}{4} b - (2 - \delta) > \frac{9}{4} - 2 > 0$.
   - **(b):** Since $\tau = \frac{\delta}{4} b \ge U$ and $U$ is an integer, $u = \lfloor \tau \rfloor \ge U = 4k + 30 + 4\lceil \log_2 k \rceil + 2\lceil \log_2(1/\delta) \rceil$. Hence $2^{\tau - k - 2} / k \ge 2^{u - k - 2} / k \ge 2^{3k + 28} / k \ge 2^{31} \ge 2$, and $\lfloor y \rfloor \ge y / 2$ for every $y \ge 2$ yields $R \ge 2^{u - k - 3} / k$.
   - **(c):** Note that $b < \frac{4 U}{\delta} + 1 < \frac{5 U}{\delta} \le \frac{5 u}{\delta}$ (since $U / \delta > 34 > 1$), and $(\Delta + \log_2 3)\ln 2 < (k b + 3 k + 2) \le 6 k b$ (since $k \ge 1, b \ge 136$, and $\ln 2 < 1$). Next, for every real $x \ge 3$, $2^x > 2 x$ (at $x = 3$, $8 > 6$, and $\frac{d}{dx}(2^x - 2x) = (\ln 2) 2^x - 2 > 0$); applying this at $x = u / 2 \ge 17 > 3$ yields $2^{u/2} > u$. Meanwhile,
     $$\frac{u}{2} - 2 k - 8 \;\ge\; 7 + 2\lceil \log_2 k \rceil + \left\lceil \log_2 \frac{1}{\delta} \right\rceil \quad\Longrightarrow\quad 2^{u/2 - 2k - 8} \;\ge\; \frac{128 k^2}{\delta}.$$
     Multiplying the two bounds gives
     $$\frac{2^{-k} R}{32} \;\ge\; \frac{2^{u - 2k - 8}}{k} \;=\; \frac{2^{u/2} \cdot 2^{u/2 - 2k - 8}}{k} \;>\; \frac{u}{k} \cdot \frac{128 k^2}{\delta} \;=\; \frac{128 k}{\delta} u \;>\; 25 k b \;>\; 6 k b \;>\; (\Delta + \log_2 3)\ln 2,$$
     so $\exp(-2^{-k} R / 32) < \exp(-(\Delta + \log_2 3)\ln 2) = \frac{1}{3} \cdot 2^{-\Delta}$. $\square$

---

### Lemma 3 (Greedy Disjoint-Tuple Cleanup Lemma)

Let $J \subseteq [k]$ be nonempty, let $Y \subseteq (\{0, 1\}^n)^k$ satisfy $D_\infty(Y) \le \Delta = k b + 3 k$, and let $X \subseteq [n]^J$ satisfy the blockwise min-entropy condition
$$\forall \emptyset \neq S \subseteq J: \qquad H_\infty(X_S) \;\ge\; |S|\,\tau.$$
Call a tuple $x_J \in [n]^J$ **$Y$-bad** (on $J$) if there exists $z_J \in \{0, 1\}^J$ such that
$$\Pr_{y \sim \mathrm{Unif}(Y)}\!\bigl[\mathrm{IND}_n^J(x_J, y_J) = z_J\bigr] \;<\; \frac{1}{2} \cdot 2^{-|J|},$$
and **$Y$-good** otherwise. Let $X_{\mathrm{bad}}(Y, J) \subseteq [n]^J$ be the set of all $Y$-bad tuples. Then
$$\bigl|X \cap X_{\mathrm{bad}}(Y, J)\bigr| \;<\; \frac{1}{4}\,|X|.$$

*Proof.* Suppose for contradiction that $|X \cap X_{\mathrm{bad}}(Y, J)| \ge \frac{1}{4}|X|$. By averaging over the $2^{|J|} \le 2^k$ vectors $z_J \in \{0, 1\}^J$, there exists a fixed $z^* \in \{0, 1\}^J$ such that the subset
$$X' \;:=\; \Bigl\{x_J \in X \;:\; \Pr_{y \sim \mathrm{Unif}(Y)}\bigl[\mathrm{IND}_n^J(x_J, y_J) = z^*\bigr] < \frac{1}{2}\cdot 2^{-|J|}\Bigr\}$$
has size $|X'| \ge \frac{1}{4 \cdot 2^k}|X| = 2^{-(k+2)}|X|$.

1. **Per-coordinate min-entropy of $X'$:** Applying the hypothesis to each singleton $S = \{j\}$ ($j \in J$) gives $\Pr_{x \sim \mathrm{Unif}(X)}[x_j = v] \le 2^{-\tau}$ for every $v \in [n]$. Hence for every $j \in J$ and $v \in [n]$,
   $$\Pr_{x \sim \mathrm{Unif}(X')}[x_j = v] \;\le\; \frac{|X|}{|X'|}\,\Pr_{x \sim \mathrm{Unif}(X)}[x_j = v] \;\le\; 2^{k + 2 - \tau}.$$

2. **Greedy extraction of $R = \lfloor 2^{\tau - k - 2} / k \rfloor$ pairwise completely disjoint tuples:** We iteratively choose $x^{(1)}, \dots, x^{(R)} \in X'$ such that $x^{(a)}_j \neq x^{(a')}_j$ for all $1 \le a < a' \le R$ and all $j \in J$. Suppose $x^{(1)}, \dots, x^{(r)}$ ($0 \le r < R$) have been chosen. By a union bound over all $j \in J$ ($|J| \le k$) and all $a \in \{1, \dots, r\}$,
   $$\Pr_{x \sim \mathrm{Unif}(X')}\!\bigl[\exists j \in J,\; \exists a \in [r],\; x_j = x^{(a)}_j\bigr] \;\le\; k \cdot r \cdot 2^{k + 2 - \tau} \;<\; k \cdot R \cdot 2^{k + 2 - \tau} \;\le\; 1.$$
   Thus there exists $x^{(r+1)} \in X'$ colliding with none of $x^{(1)}, \dots, x^{(r)}$ in any coordinate $j \in J$. Repeating $R$ times produces $x^{(1)}, \dots, x^{(R)} \in X'$.

3. **Contradiction via Chernoff vs Markov:** Set $p := 2^{-|J|} \ge 2^{-k}$, and for every $y \in (\{0, 1\}^n)^k$ define
   $$N(y) \;:=\; \sum_{a=1}^R \mathbf{1}\bigl[\mathrm{IND}_n^J(x^{(a)}, y_J) = z^*\bigr], \qquad E_{\mathrm{low}} \;:=\; \Bigl\{y \in (\{0, 1\}^n)^k \;:\; N(y) \le \frac{3}{4} p R\Bigr\}.$$
   - *Lower bound on $\Pr_{\mathrm{Unif}}[E_{\mathrm{low}}]$:* Since each $x^{(a)} \in X'$ satisfies $\Pr_{y \sim \mathrm{Unif}(Y)}[\mathrm{IND}_n^J(x^{(a)}, y_J) = z^*] < \frac{1}{2} p$, linearity of expectation gives $\mathbb{E}_{y \sim \mathrm{Unif}(Y)}[N(y)] < \frac{1}{2} p R$. By Markov's inequality on $N(y) \ge 0$, $\Pr_{y \sim \mathrm{Unif}(Y)}[N(y) > \frac{3}{4} p R] < \frac{2}{3}$, so $\Pr_{y \sim \mathrm{Unif}(Y)}[y \in E_{\mathrm{low}}] > \frac{1}{3}$. Consequently,
     $$\Pr_{y \sim \mathrm{Unif}((\{0,1\}^n)^k)}[y \in E_{\mathrm{low}}] \;\ge\; \frac{|Y|}{2^{k n}}\,\Pr_{y \sim \mathrm{Unif}(Y)}[y \in E_{\mathrm{low}}] \;>\; \frac{1}{3} \cdot 2^{-D_\infty(Y)} \;\ge\; \frac{1}{3} \cdot 2^{-\Delta}.$$
   - *Upper bound on $\Pr_{\mathrm{Unif}}[E_{\mathrm{low}}]$:* Because $x^{(1)}, \dots, x^{(R)}$ are pairwise disjoint in every coordinate $j \in J$, the $R$ sets of bit-positions $\{(j, x^{(a)}_j) : j \in J\}$ ($a = 1, \dots, R$) are pairwise disjoint subsets of $[k] \times [n]$. Under $y \sim \mathrm{Unif}((\{0, 1\}^n)^k)$, the indicators $\mathbf{1}[\mathrm{IND}_n^J(x^{(a)}, y_J) = z^*]$ are therefore $R$ mutually independent $\mathrm{Bern}(p)$ random variables. By Lemma 2(1) and Lemma 2(2c),
     $$\Pr_{y \sim \mathrm{Unif}((\{0,1\}^n)^k)}[y \in E_{\mathrm{low}}] \;\le\; \exp\!\left(-\frac{p R}{32}\right) \;\le\; \exp\!\left(-\frac{2^{-k} R}{32}\right) \;<\; \frac{1}{3} \cdot 2^{-\Delta},$$
   a contradiction. $\square$

---

### Lemma 4 (Maximal Density Restoration)

Let $J \subseteq [k]$ be nonempty and let $X \subseteq [n]^J$ be nonempty. Suppose $X$ violates the blockwise min-entropy condition ($\exists \emptyset \neq S_0 \subseteq J$ with $H_\infty(X_{S_0}) < |S_0|\,\tau$). Let $S \subseteq J$ be a **maximal** (under set inclusion) nonempty subset for which there exists $x_S^* \in [n]^S$ with $\Pr_{x \sim \mathrm{Unif}(X)}[x_S = x_S^*] > 2^{-|S|\,\tau}$, and define $X^{\mathrm{new}} := \{x \in X : x_S = x_S^*\}$, viewed via projection as a subset of $[n]^{J'}$ where $J' := J \setminus S$. Then:
1. $X^{\mathrm{new}}$ is nonempty and $D_\infty(X^{\mathrm{new}}) < D_\infty(X) - |S|(b - \tau)$;
2. If $J' \neq \emptyset$, then $H_\infty(X^{\mathrm{new}}_T) > |T|\,\tau$ for every nonempty subset $T \subseteq J'$.

*Proof.*
1. By choice of $x_S^*$, $|X^{\mathrm{new}}| = |X|\cdot\Pr_{x \in X}[x_S = x_S^*] > 2^{-|S|\tau}|X| > 0$. Taking $\log_2$ gives
   $$D_\infty(X^{\mathrm{new}}) \;=\; (|J| - |S|)b - \log_2 |X^{\mathrm{new}}| \;<\; |J|b - |S|b - (\log_2 |X| - |S|\tau) \;=\; D_\infty(X) - |S|(b - \tau).$$
2. Suppose $J' \neq \emptyset$, and take any nonempty $T \subseteq J'$ and any $x_T^* \in [n]^T$. Since $S \cup T \subseteq J$ strictly contains $S$, maximality of $S$ yields $\Pr_{x \in X}[x_S = x_S^* \land x_T = x_T^*] \le 2^{-(|S| + |T|)\tau}$. Dividing by $\Pr_{x \in X}[x_S = x_S^*] > 2^{-|S|\tau}$ gives
   $$\Pr_{x \in X^{\mathrm{new}}}[x_T = x_T^*] \;=\; \frac{\Pr_{x \in X}[x_S = x_S^* \land x_T = x_T^*]}{\Pr_{x \in X}[x_S = x_S^*]} \;<\; 2^{-|T|\tau},$$
   whence $H_\infty(X^{\mathrm{new}}_T) > |T|\,\tau$. $\square$

---

## 3. Main Theorem: Sharp Lifting Simulation and Query-Model Embedding

### Theorem 1 (Proof of Drucker's Query-Model Embedding Conjecture)

For every integer $k \ge 1$ and every real $\delta \in (0, 1)$, let $b, n = 2^b$, and $f = \mathrm{IND}_n : \{0, 1\}^{2n} \to \{0, 1\}$ be as defined in Section 1. Then $\mathrm{cc}(f) = b + 1 > 0$, and for **every** function $g : \{0, 1\}^k \to \mathbb{N}$,
$$(1 - \delta)\,\mathrm{cc}(f)\,D(g) \;\le\; \mathrm{cc}(g \circ f) \;\le\; \mathrm{cc}(f)\,D(g).$$

*Proof.* The upper bound $\mathrm{cc}(g \circ f) \le \mathrm{cc}(f)\,D(g)$ is immediate (as noted in `arXiv:0808.2662v3`, lines 147–150): Alice and Bob simulate an optimal decision tree of depth $D(g)$ on $(f(x_1, y_1), \dots, f(x_k, y_k))$, evaluating each queried bit $f(x_j, y_j)$ via the optimal $(b+1)$-bit protocol for $f$ so both parties learn the bit and the next query.

For the lower bound, fix any $g : \{0, 1\}^k \to \mathbb{N}$ and an optimal deterministic protocol $\Pi$ for $g \circ f$ of worst-case cost $C := \mathrm{cc}(g \circ f)$.
- If $D(g) = 0$, the lower bound $C \ge 0$ is trivial.
- If $C \ge k(b + 1)$, then since $D(g) \le k$ and $\mathrm{cc}(f) = b + 1$ (Lemma 1), we immediately have $C \ge k(b + 1) \ge \mathrm{cc}(f) D(g) \ge (1 - \delta)\mathrm{cc}(f) D(g)$.

Assume therefore that $D(g) \ge 1$ and $C < k(b + 1)$. Restrict Alice's unused padding bits to $0^{n-b}$ so $\Pi$ computes $g \circ \mathrm{IND}_n^k$ on $[n]^k \times (\{0, 1\}^n)^k$ in depth at most $C$. We construct a deterministic adaptive decision tree $\mathcal{T}$ that computes $g(z)$ for every $z \in \{0, 1\}^k$ by maintaining a state $(v, I, z_I, x_I^*, X, Y)$ and step counters $(a_{\mathrm{steps}}, b_{\mathrm{steps}})$ (with $J := [k] \setminus I$ and $q := |I|$), preserving five invariants at the start of every protocol step:
- **(I1 — Subrectangle):** $X \times Y \subseteq R_v$ (the rectangle at node $v$ of $\Pi$), with $X \neq \emptyset$ and $Y \neq \emptyset$.
- **(I2 — Consistency on $I$):** Every $x \in X$ has $x_I = x_I^*$, and every $y \in Y$ satisfies $\mathrm{IND}_n^I(x_I^*, y_I) = z_I$. (In particular, projection $x \mapsto x_J$ is a bijection between $X$ and $X_J \subseteq [n]^J$, so $|X| = |X_J|$.)
- **(I3 — Blockwise min-entropy on $J$):** If $J \neq \emptyset$, then $H_\infty(X_S) \ge |S|\,\tau$ for every nonempty $S \subseteq J$.
- **(I4 — $Y$-goodness on $J$):** Every $x \in X$ has $x_J$ $Y$-good on $J$, i.e., $\Pr_{y \sim \mathrm{Unif}(Y)}[\mathrm{IND}_n^J(x_J, y_J) = z_J] \ge \frac{1}{2} \cdot 2^{-|J|}$ for all $z_J \in \{0, 1\}^J$.
- **(I5 — Exact potential inequalities):**
  $$D_\infty(Y) \;\le\; b_{\mathrm{steps}} + 2 q, \qquad\text{and}\qquad D_\infty(X_J) \;\le\; a_{\mathrm{steps}} + b_{\mathrm{steps}} - q\,(b - \tau - 1).$$

Notice that since $b_{\mathrm{steps}} \le C < k(b + 1)$ and $q \le k$, the first inequality of (I5) guarantees $D_\infty(Y) < k(b + 1) + 2k = k b + 3k = \Delta$ throughout the simulation.

#### Initialization
At the root $v_0$ of $\Pi$, set $I := \emptyset$, $J := [k]$, $X := [n]^k$, $Y := (\{0, 1\}^n)^k$, $a_{\mathrm{steps}} := 0$, $b_{\mathrm{steps}} := 0$, $q := 0$. Then (I1)–(I2) are immediate, $H_\infty(X_S) = |S| b \ge |S|\tau$ gives (I3), $\Pr_{y \in Y}[\mathrm{IND}_n^k(x, y) = z] = 2^{-k} \ge \frac{1}{2} \cdot 2^{-k}$ gives (I4), and $D_\infty(Y) = D_\infty(X_J) = 0$ gives (I5).

#### Helper Procedure `Restore`
Called whenever (I1), (I2), (I4), and (I5) hold (while (I3) may be violated):
1. While $J \neq \emptyset$ and (I3) fails on $X_J$:
   - Let $S \subseteq J$ be a maximal nonempty subset violating (I3) (say the lexicographically first among all inclusion-maximal violating subsets, so the tree is deterministic), and let $x_S^* \in [n]^S$ be the lexicographically first tuple with $\Pr_{x \in X}[x_S = x_S^*] > 2^{-|S|\tau}$.
   - Query the $|S|$ coordinates $i \in S$ one by one to the oracle for $z$, obtaining $z_S \in \{0, 1\}^S$.
   - Set $I' := I \cup S$, $J' := J \setminus S$, $q' := q + |S|$, $x_{I'}^* := (x_I^*, x_S^*)$, $z_{I'} := (z_I, z_S)$,
     $$X^{\mathrm{new}} := \{x \in X : x_S = x_S^*\}, \qquad Y^{\mathrm{new}} := \{y \in Y : \mathrm{IND}_n^S(x_S^*, y_S) = z_S\}.$$
   - *Checking $Y^{\mathrm{new}}$:* Pick any $x \in X^{\mathrm{new}} \subseteq X$ (nonempty by Lemma 4(1)). Because (I4) held before the query, summing $\Pr_{y \in Y}[\mathrm{IND}_n^J(x_J, y_J) = (z_S, z_{J'})] \ge \frac{1}{2} \cdot 2^{-|J|}$ over all $2^{|J'|}$ vectors $z_{J'} \in \{0, 1\}^{J'}$ gives
     $$\Pr_{y \sim \mathrm{Unif}(Y)}\bigl[\mathrm{IND}_n^S(x_S^*, y_S) = z_S\bigr] \;\ge\; 2^{|J'|} \cdot \frac{1}{2} \cdot 2^{-|J|} \;=\; 2^{-(|S| + 1)} \;\ge\; 2^{-2|S|}.$$
     Hence $Y^{\mathrm{new}} \neq \emptyset$ and $D_\infty(Y^{\mathrm{new}}) \le D_\infty(Y) + 2|S| \le b_{\mathrm{steps}} + 2 q' < \Delta$.
   - *Checking $X^{\mathrm{new}}$:* By Lemma 4(1), $D_\infty(X^{\mathrm{new}}_{J'}) < D_\infty(X_J) - |S|(b - \tau)$.
   - If $J' = \emptyset$: all $k$ bits of $z$ are now known! Note that $0 = D_\infty(X^{\mathrm{new}}_\emptyset) < D_\infty(X_J) - |S|(b - \tau) < a_{\mathrm{steps}} + b_{\mathrm{steps}} - q'(b - \tau - 1)$, so (I5) holds strictly; **output $g(z)$ and HALT**.
   - Otherwise ($J' \neq \emptyset$): by Lemma 4(2), $X^{\mathrm{new}}_{J'}$ satisfies (I3). Apply Lemma 3 (Cleanup) to $(X^{\mathrm{new}}_{J'}, Y^{\mathrm{new}})$: removing all $Y^{\mathrm{new}}$-bad tuples produces $X^{\mathrm{clean}} := \{x \in X^{\mathrm{new}} : x_{J'} \notin X_{\mathrm{bad}}(Y^{\mathrm{new}}, J')\}$ with $|X^{\mathrm{clean}}| > \frac{3}{4}|X^{\mathrm{new}}| > \frac{1}{2}|X^{\mathrm{new}}|$. Thus $X^{\mathrm{clean}} \neq \emptyset$, (I4) holds on $(X^{\mathrm{clean}}, Y^{\mathrm{new}})$, and
     $$D_\infty(X^{\mathrm{clean}}_{J'}) \;<\; D_\infty(X^{\mathrm{new}}_{J'}) + 1 \;<\; D_\infty(X_J) - |S|(b - \tau) + 1 \;\le\; D_\infty(X_J) - |S|(b - \tau - 1),$$
     preserving (I5). Update $(I, J, q, x_I^*, z_I, X, Y) \leftarrow (I', J', q', x_{I'}^*, z_{I'}, X^{\mathrm{clean}}, Y^{\mathrm{new}})$ and continue the `while` loop.
2. Since $|J|$ strictly decreases by $|S| \ge 1$ on every iteration, `Restore` terminates in at most $k$ iterations, restoring all of (I1)–(I5) (unless it halts with $J' = \emptyset$).

#### Protocol Step Simulation Loop
While $v$ is not a leaf of $\Pi$:
- **Case 1 (Alice speaks at $v$, partitioning $X = X_0 \sqcup X_1$):** Choose $c \in \{0, 1\}$ with $|X_c| \ge |X| / 2$ (breaking ties deterministically by $c = 0$), advance $v$ to child $c$, increment $a_{\mathrm{steps}} \leftarrow a_{\mathrm{steps}} + 1$, and set $X \leftarrow X_c$. Then $D_\infty(X_J)$ increases by at most $1$ (preserving (I5)), $Y$ is unchanged and $X_c \subseteq X$ so (I4) still holds, and calling `Restore` restores (I1)–(I5).
- **Case 2 (Bob speaks at $v$, partitioning $Y = Y_0 \sqcup Y_1$):** Choose $c \in \{0, 1\}$ with $|Y_c| \ge |Y| / 2$ (ties broken by $c = 0$), advance $v$ to child $c$, increment $b_{\mathrm{steps}} \leftarrow b_{\mathrm{steps}} + 1$, and set $Y \leftarrow Y_c$. Then $D_\infty(Y)$ increases by at most $1$ (preserving $D_\infty(Y) \le b_{\mathrm{steps}} + 2q < \Delta$), while $X$ is unchanged so (I3) still holds. Apply Lemma 3 (Cleanup) to $(X_J, Y_c)$: set $X' := \{x \in X : x_J \notin X_{\mathrm{bad}}(Y_c, J)\}$. Then $|X'| > \frac{3}{4}|X| > \frac{1}{2}|X|$, so $X' \neq \emptyset$, (I4) holds on $(X', Y_c)$, and $D_\infty(X'_J) < D_\infty(X_J) + 1$ (preserving (I5) because $b_{\mathrm{steps}}$ incremented by $1$). Set $X \leftarrow X'$ and call `Restore` to restore (I1)–(I5).

#### Correctness at a Leaf and Depth Bound
Suppose the loop reaches a leaf $v$ of $\Pi$ (without having halted with $J' = \emptyset$). Because $\Pi$ computes $g \circ f$, there is a unique value $v^* \in \mathbb{N}$ such that $(g \circ \mathrm{IND}_n^k)(x, y) = v^*$ for all $(x, y) \in R_v$, hence for all $(x, y) \in X \times Y$ by (I1). Fix any $x \in X$ (nonempty by (I1)). For **every** completion $z_J \in \{0, 1\}^J$, Invariant (I4) guarantees $\Pr_{y \sim \mathrm{Unif}(Y)}[\mathrm{IND}_n^J(x_J, y_J) = z_J] \ge \frac{1}{2} \cdot 2^{-|J|} > 0$, so there exists $y \in Y$ with $\mathrm{IND}_n^J(x_J, y_J) = z_J$. By (I2), we also have $\mathrm{IND}_n^I(x_I^*, y_I) = z_I$, and hence
$$g(z_I, z_J) \;=\; (g \circ \mathrm{IND}_n^k)(x, y) \;=\; v^*.$$
In particular, $g(z) = v^*$, so $\mathcal{T}$ outputs $v^*$ and halts correctly.

Because all choices of $v$-children, subsets $S$, tuples $x_S^*$, and sets $X, Y$ depend only on $\Pi$ and the previously observed oracle answers $z_I$, $\mathcal{T}$ is a valid deterministic adaptive decision tree computing $g(z)$ for every $z \in \{0, 1\}^k$. Therefore, its depth $\max_{z \in \{0, 1\}^k} q(z)$ is at least $D(g)$. Choose $z^* \in \{0, 1\}^k$ attaining $q^* := q(z^*) \ge D(g)$. At termination along the path for $z^*$, Invariant (I5), non-negativity of $D_\infty(X_J)$, $a_{\mathrm{steps}} + b_{\mathrm{steps}} \le C$, Lemma 2(2a), and Lemma 1 yield
$$0 \;\le\; D_\infty(X_J) \;\le\; a_{\mathrm{steps}} + b_{\mathrm{steps}} - q^*\,(b - \tau - 1) \;\le\; C - D(g)\!\left(\left(1 - \frac{\delta}{4}\right)b - 1\right),$$
and consequently
$$\mathrm{cc}(g \circ f) \;=\; C \;\ge\; D(g)\!\left(\left(1 - \frac{\delta}{4}\right)b - 1\right) \;\ge\; (1 - \delta)(b + 1)\,D(g) \;=\; (1 - \delta)\,\mathrm{cc}(f)\,D(g). \qquad \square$$

---

## 4. Corollary: Universality of Communication Complexity for Economic Cost Functions

### Corollary 2 (Affirmative Resolution of Drucker `arXiv:0808.2662v3`, Section 1, p. 4)

The deterministic two-party communication model (Alice speaks first, both parties learn the output) is **universal for economic cost functions**:
1. For any finite collection $\widetilde{F} = \{\tilde{f}_1, \dots, \tilde{f}_\ell\}$ of nonconstant two-party Boolean functions on $\{0, 1\}^{2m}$, its multitask communication cost function $C_{\widetilde{F}}(X) := \mathrm{cc}(\{\tilde{f}_i : X_i = 1\})$ is an economic cost function (nonnegative, $C_{\widetilde{F}}(X) = 0 \iff X = \mathbf{0}$, monotone, and subadditive).
2. Conversely, for every economic cost function $C : \{0, 1\}^\ell \to \mathbb{Z}_{\ge 0}$ and every $\varepsilon \in (0, 1)$, there exist integers $m, T' > 0$ and a collection $\widetilde{F} = \{\tilde{f}_1, \dots, \tilde{f}_\ell\}$ of total Boolean functions on $\{0, 1\}^{2m}$ such that for all $X \in \{0, 1\}^\ell$,
   $$(1 - \varepsilon)\,T'\,C(X) \;\le\; C_{\widetilde{F}}(X) \;\le\; (1 + \varepsilon)\,T'\,C(X).$$

*Proof.* Part 1 is immediate: nonconstant functions require at least $1$ bit, ignoring extra output coordinates gives monotonicity, and executing optimal protocols for $S_X$ and $S_Y$ sequentially (Alice speaks first and both learn all outputs of $S_X$ before starting $S_Y$) gives subadditivity $C_{\widetilde{F}}(X \vee Y) \le C_{\widetilde{F}}(X) + C_{\widetilde{F}}(Y)$.

For Part 2, apply Drucker's Theorem 1 (`arXiv:0808.2662v3`, Theorem `main`) with parameter $\varepsilon' := \varepsilon / 3$ to obtain integers $k, T > 0$ and total Boolean functions $F = \{h_1, \dots, h_\ell\}$ on $\{0, 1\}^k$ such that for all $X \in \{0, 1\}^\ell$,
$$(1 - \varepsilon')\,T\,C(X) \;\le\; D(g_X) \;\le\; (1 + \varepsilon')\,T\,C(X),$$
where $g_X : \{0, 1\}^k \to \mathbb{N}$ encodes the tuple $(h_i(z))_{X_i = 1}$ as a natural number. Apply Theorem 1 above with $(k, \delta := \varepsilon / 3)$ to obtain $n = 2^b$ and $f = \mathrm{IND}_n : \{0, 1\}^{2n} \to \{0, 1\}$ with $\mathrm{cc}(f) = b + 1 > 0$. Setting $m := n k$, $T' := \mathrm{cc}(f)\,T > 0$, and $\tilde{f}_i := h_i \circ f$ ($i = 1, \dots, \ell$), we have $C_{\widetilde{F}}(X) = \mathrm{cc}(g_X \circ f)$ for all $X \in \{0, 1\}^\ell$, and Theorem 1 gives
$$(1 - \varepsilon)\,T'\,C(X) \;<\; \left(1 - \frac{\varepsilon}{3}\right)^2 T'\,C(X) \;\le\; C_{\widetilde{F}}(X) \;\le\; \left(1 + \frac{\varepsilon}{3}\right) T'\,C(X) \;<\; (1 + \varepsilon)\,T'\,C(X). \qquad \square$$
