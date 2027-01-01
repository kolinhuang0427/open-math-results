# Disproof of Open Problem 1 in Fischer–Goldhirsh–Lachish (`arXiv:1306.1360v1`)

## 1. Statement, Definitions, and Quantifier Scope

Recall the definitions from Fischer, Goldhirsh, and Lachish, *Some properties are not even partially testable* (`arXiv:1306.1360v1`, `advice.tex` lines 41–48 and 59–66; published as *Partial tests, universal tests and decomposability*, *ITCS 2014*, pp. 483–500, `doi:10.1145/2554797.2554841`; see [TARGET.md](TARGET.md)):

- For strings $x, y \in \{0,1\}^n$, let $d(x, y) := \frac{1}{n} |\{i \in [n] : x_i \ne y_i\}|$ be normalized Hamming distance, and for $P \subseteq \{0,1\}^n$, let $d(x, P) := \min_{z \in P} d(x, z)$.
- A property $P \subseteq \{0,1\}^n$ is *testable with $r$ queries* if there is a randomized algorithm $A$ taking proximity parameter $\varepsilon > 0$ and query access to $x \in \{0,1\}^n$ (making at most $r$ queries, possibly depending on $\varepsilon$ and $n$) such that:
  1. if $x \in P$, then $\Pr[A(x) = \mathrm{accept}] \ge 2/3$;
  2. if $d(x, P) > \varepsilon$, then $\Pr[A(x) = \mathrm{reject}] \ge 2/3$.
  It is *1-sided* if completeness holds with probability $1$, and *non-adaptive* if all query indices are chosen independently of previous answers.
- For a subset $P' \subseteq P$, $P$ is *$P'$-partially testable with $q$ queries* if a randomized $q$-query algorithm (2-sided and adaptive in general) accepts every $x \in P'$ with probability $\ge 2/3$ and rejects every $x \in \{0,1\}^n$ with $d(x, P) > \varepsilon$ with probability $\ge 2/3$.

**Open Problem 1 (`arXiv:1306.1360v1`, `advice.tex` lines 82–84; cited as *ITCS 2014* OP 1.5 — VoR numbering unverified since the ACM PDF was not read):**
> *"Let $P$ be a property testable with $r$ queries. Is it true that we can partition $P$ into subsets $P_1, \ldots, P_k$ such that $P$ is $P_i$-partially testable with $O(1)$ queries for every $1 \le i \le k$ and $k$ is bounded by some moderate function of $r$?"*

Because *"testable with $r$ queries"*, *"$O(1)$ queries"*, and *"moderate function of $r$"* admit three natural quantifier interpretations, we state the exact resolution under each:

| Reading | Meaning of $r$ and $O(1)$ | Answer | Witness ($P_n = C^t \times \{0,1\}^\rho$, $n = mt + \rho$) |
| :--- | :--- | :---: | :--- |
| **A** | Universal $q = q_0(\varepsilon)$ independent of $P, r, n$ (e.g., $q_0(\varepsilon) = O(1/\varepsilon)$) | **FALSE** (even for constant $r(\varepsilon)$!) | Constant $m = 2000 q_0 + 2000$ gives constant $r(\varepsilon) = m \lceil 2/\varepsilon \rceil$ independent of $n$, yet $k \ge 2^{(3/512000)\, n / q_0}$ for all $n \ge 16m$ at $\varepsilon = 1/10$. |
| **C** | Growing $r = r(n, \varepsilon) = \omega(1)$ with property-dependent constant $q = q_P(\varepsilon)$ (independent of $n$) | **FALSE** (exceeds *every* function of $r$!) | Any $m(n) = \omega(1)$ with $m(n) \le n/16$ (e.g., $m(n) = \lceil \log_2 n \rceil$ or $\lceil \log_2^* n \rceil$) gives $r(n, \varepsilon) = m(n) \lceil 2/\varepsilon \rceil$, yet $k \ge 2^{(3/512000)\, n / q_P}$ for all sufficiently large $n$. |
| **B** | Constant $r = r(\varepsilon)$ independent of $n$, and $q = q_P(\varepsilon)$ allowed to depend on $P$ (hence $r$) | **TRUE** (trivially) | Take $q_P = r$ and $k = 1$ ($P_1 = P$). |

Note that in the context of `advice.tex`, the abstract mentions $O(1/\varepsilon)$ queries, line 56 asks for queries depending only on $\varepsilon$, line 80 poses Open Problem 1 as a converse to Theorem `thm:mainthm`, and line 96 interprets $\ell = \log_2 k$ as a proof length sublinear in $n$. Thus Readings A and C capture the substantive content of Open Problem 1, and both are strongly refuted below. (See Section 4 for a secondary remark using `thm:mainthm` as a black box on a repeated code $P_{\mathrm{rep}} = \{w^t : w \in C\}$.)

---

## 2. Main Theorem

**Theorem 1.** *Let $H_2(p) := -p\log_2 p - (1-p)\log_2(1-p)$ denote binary entropy. For every integer $m \ge 500$, there exists a binary linear code $C \subseteq \{0,1\}^m$ of dimension $k_C = \lfloor m/64 \rfloor$ (so $|C| = 2^{k_C} \le 2^{m/64}$) and dual distance $\Gamma = \min\{\mathrm{wt}(v) : v \in C^\perp \setminus \{0\}\} > m/1000$.*

*For any integer $n \ge 16m$, write $n = mt + \rho$ with integers $t = \lfloor n/m \rfloor \ge 16$ and $0 \le \rho < m$, and define the padded product property*
$$P_n := C^t \times \{0,1\}^\rho \subseteq (\{0,1\}^m)^t \times \{0,1\}^\rho = \{0,1\}^n.$$
*Then:*
1. *(Upper bound on testability.) For every $\varepsilon \in (0, 1/2)$, $P_n$ is testable (1-sided, non-adaptively) with $r(n, \varepsilon) = m \lceil 2/\varepsilon \rceil$ queries.*
2. *(Lower bound on partial-testability partitions.) For every integer $q \ge 1$ satisfying $q < \Gamma/2$, and every nonempty subset $P' \subseteq P_n$ such that $P_n$ is $P'$-partially testable at proximity $\varepsilon = 1/10$ with $q$ queries (2-sided, adaptive),*
   $$|P'| \le |P_n| \cdot 2^{-\frac{t\Gamma}{160 q}}.$$
   *Consequently, every partition $P_n = P_1 \cup \dots \cup P_k$ into subsets for which $P_n$ is $P_i$-partially testable with $q$ queries at $\varepsilon = 1/10$ satisfies*
   $$k \ge 2^{\frac{t\Gamma}{160 q}} > 2^{\frac{3}{512000} \cdot \frac{n}{q}}.$$

*(Note: No uniformity of $C$ is required by Open Problem 1, and $C$ exists for every $m \ge 500$.)*

### Corollaries (Readings A and C)

- **Refutation under Reading A:** Fix $\varepsilon = 1/10$ and let $q_0 = q_0(1/10) \ge 1$ be any universal constant query bound independent of $P, r, n$. Set the **constant** $m := 2000 q_0 + 2000$ (note $m \ge 4000 \ge 500$; for the finitely many $n < 16m$, trivially set $P_n := \{0,1\}^n$, which is $0$-query testable). By Theorem 1, $\Gamma > m/1000 = 2q_0 + 2$, so $\Gamma/2 > q_0 + 1 > q_0$. Thus $P_n$ is testable with **constant** $r(\varepsilon) = m \lceil 2/\varepsilon \rceil$ queries ($r = 20m$ at $\varepsilon = 1/10$), yet for every $n \ge 16m$, any partition into $q_0$-query partially testable subsets requires $k > 2^{(3/512000)\, n / q_0}$.
- **Refutation under Reading C:** Let $m(n)$ be any integer-valued function satisfying $m(n) = \omega(1)$ and $m(n) \le n/16$ for all large $n$ (e.g., $m(n) = \lceil \log_2 n \rceil$ or $m(n) = \lceil \log_2^* n \rceil$; for the finitely many $n$ with $m(n) < 500$ or $n < 16 m(n)$, trivially set $P_n := \{0,1\}^n$, which is $0$-query testable). Then $P_n$ is testable with $r(n, \varepsilon) = m(n) \lceil 2/\varepsilon \rceil$ queries. For *any* property-dependent constant $q_P = q_P(1/10) \ge 1$ independent of $n$, we have $m(n) \ge \max(500, 2000 q_P + 2000)$ (hence $q_P < \Gamma/2$) for all sufficiently large $n$, forcing $k > 2^{(3/512000)\, n / q_P}$. In particular, for any *fixed* bounding function $f$ (independent of $P$), choosing $m(n) = \omega(1)$ slowly enough that $f(20 m(n)) \le 2^{\sqrt{n}}$ forces $k > f(r(n, 1/10))$ for all sufficiently large $n$ (so $k$ is not bounded by *any* function of $r$: polynomial, exponential, or iterated exponential).

---

## 3. Complete Proof of Theorem 1

### Lemma 1 (Dual-Distance Code Existence and Exact Fiber Sizes)

For every integer $m \ge 500$, set $k_C := \lfloor m/64 \rfloor$. Let $H \in \mathbb{F}_2^{(m - k_C) \times m}$ be chosen uniformly at random, and set $C := \ker(H) = \{x \in \mathbb{F}_2^m : H x^\top = 0\}$.

1. *Existence:* For each nonzero row vector $u \in \mathbb{F}_2^{m - k_C} \setminus \{0\}$, the vector $uH \in \mathbb{F}_2^m$ is uniformly random. Therefore,
   $$\Pr\!\left[\mathrm{wt}(uH) \le \lfloor m/1000 \rfloor\right] = 2^{-m} \sum_{w=0}^{\lfloor m/1000 \rfloor} \binom{m}{w} \le 2^{(H_2(1/1000) - 1) m},$$
   using the standard binomial entropy bound $\sum_{w=0}^{\lfloor p m \rfloor} \binom{m}{w} \le 2^{H_2(p) m}$ for $p \in (0, 1/2)$. Taking a union bound over all $2^{m - k_C} - 1$ nonzero vectors $u$:
   $$\Pr\!\left[\exists u \ne 0 : \mathrm{wt}(uH) \le \lfloor m/1000 \rfloor\right] < 2^{m - k_C} \cdot 2^{(H_2(1/1000) - 1) m} = 2^{(H_2(1/1000) - k_C/m) m}.$$
   Since $m \ge 500$, we have
   $$\frac{k_C}{m} = \frac{\lfloor m/64 \rfloor}{m} > \frac{1}{64} - \frac{1}{m} \ge 0.015625 - 0.002 = 0.013625 > 0.011408 > H_2(1/1000),$$
   so the failure probability is strictly less than $1$. Hence there exists $H$ such that $\mathrm{wt}(uH) > \lfloor m/1000 \rfloor$ for all $u \in \mathbb{F}_2^{m - k_C} \setminus \{0\}$. In particular, $uH \ne 0$ for all $u \ne 0$, so $\mathrm{rank}(H) = m - k_C$, $|C| = 2^{k_C} \le 2^{m/64}$, and the dual code $C^\perp = \mathrm{rowspan}(H)$ has minimum distance $\Gamma \ge \lfloor m/1000 \rfloor + 1 > m/1000$.
2. *Singleton upper bound on $\Gamma$:* Because $C^\perp$ is a linear code of length $m$ and dimension $m - k_C$, the Singleton bound gives $\Gamma \le m - (m - k_C) + 1 = k_C + 1 \le m/64 + 1$.
3. *Exact fiber sizes:* Let $G \in \mathbb{F}_2^{k_C \times m}$ be a generator matrix of $C$ (so $C = \{vG : v \in \mathbb{F}_2^{k_C}\}$). For any coordinate subset $R_0 \subseteq [m]$ with $|R_0| < \Gamma$, the columns of $G$ indexed by $R_0$ are linearly independent over $\mathbb{F}_2$: otherwise there would exist a nonzero vector $w \in \mathbb{F}_2^m$ supported on $R_0$ with $Gw^\top = 0$, meaning $w \in C^\perp \setminus \{0\}$ with $\mathrm{wt}(w) \le |R_0| < \Gamma$, a contradiction. Therefore, the restriction map $C \to \mathbb{F}_2^{|R_0|}$, $c \mapsto c|_{R_0}$, is a surjective linear map, and for every $z \in \mathbb{F}_2^{|R_0|}$,
   $$\bigl|\{c \in C : c|_{R_0} = z\}\bigr| = \frac{|C|}{2^{|R_0|}} = 2^{k_C - |R_0|}.$$
   (In particular, $k_C \ge \Gamma - 1$, so $k_C - |R_0| \ge 0$.) $\square$

### Proof of Theorem 1(1) (1-Sided Non-Adaptive Tester)

Write any input $x \in \{0,1\}^n$ as $x = (x_1, \dots, x_t, x_{\mathrm{pad}})$ with $x_j \in \{0,1\}^m$ for $j \in [t]$ and $x_{\mathrm{pad}} \in \{0,1\}^\rho$. Given $\varepsilon \in (0, 1/2)$, set $s := \lceil 2/\varepsilon \rceil$. The tester samples $s$ indices $j_1, \dots, j_s \in [t]$ independently and uniformly at random, reads all $m$ bits of each block $x_{j_\ell}$ (total $ms = m \lceil 2/\varepsilon \rceil$ queries, non-adaptive), and accepts iff $x_{j_\ell} \in C$ for all $\ell \in [s]$.

- **Completeness:** If $x \in P_n = C^t \times \{0,1\}^\rho$, then $x_j \in C$ for all $j \in [t]$, so the tester accepts with probability $1$.
- **Soundness:** If $d(x, P_n) > \varepsilon$, then since $x_{\mathrm{pad}}$ can always be matched at zero cost,
  $$\varepsilon < d(x, P_n) = \frac{1}{n} \sum_{j=1}^t |\{i \in [m] : (x_j)_i \ne c_{j,i}\}| \text{ (minimized over } c_j \in C\text{)} = \frac{m}{n} \sum_{j=1}^t d_m(x_j, C),$$
  where $d_m$ is normalized Hamming distance on $\{0,1\}^m$. Because $mt \le n$ and $d_m(x_j, C) \le 1$ for every $j$, we have $\frac{1}{t} \sum_{j=1}^t d_m(x_j, C) > \frac{n}{mt} \varepsilon \ge \varepsilon$, so strictly more than $\varepsilon t$ blocks satisfy $x_j \notin C$. The probability that all $s$ independent samples fall in $C$ is therefore strictly less than $(1 - \varepsilon)^s \le e^{-\varepsilon s} \le e^{-2} < 1/3$, so the tester rejects with probability $> 2/3$. *(The exact same argument holds for all $\varepsilon \in (0, 1)$, and for $\varepsilon \ge 1$ accepting with $0$ queries is valid because $0^n \in P_n$ implies $d(x, P_n) \le 1$ for every $x \in \{0,1\}^n$.)* $\square$

### Proof of Theorem 1(2) (Adaptive Entropy Lower Bound)

Fix any integer $q \ge 1$ with $q < \Gamma/2$, and let $P' \subseteq P_n$ be nonempty such that $P_n$ is $P'$-partially testable at proximity $\varepsilon = 1/10$ by a randomized (possibly 2-sided, adaptive) $q$-query algorithm $A$.

**Eliminating the padding $\rho$:** For each $z \in \{0,1\}^\rho$, let $P'_z := \{w \in C^t : (w, z) \in P'\}$. Since $\sum_{z \in \{0,1\}^\rho} |P'_z| = |P'|$, choose $z^* \in \{0,1\}^\rho$ with $|P'_{z^*}| \ge |P'| / 2^\rho$ (in particular, $P'_{z^*} \ne \emptyset$). Define a randomized $q$-query algorithm $A'$ on inputs $w \in \{0,1\}^{mt}$ that simulates $A$ on $(w, z^*)$, answering any query to the last $\rho$ coordinates using the fixed bits of $z^*$ at zero query cost.
- For every $w \in P'_{z^*}$, we have $(w, z^*) \in P'$, so $\Pr[A'(w) = \mathrm{accept}] \ge 2/3$.
- For every $w \in \{0,1\}^{mt}$ with normalized Hamming distance $d_{mt}(w, C^t) > 1/8$, since $t \ge 16$ and $\rho < m$, we have $\frac{mt}{n} = \frac{mt}{mt+\rho} > \frac{t}{t+1} \ge \frac{16}{17} > \frac{15}{16}$, so
  $$d\bigl((w, z^*), P_n\bigr) = \frac{mt}{n} d_{mt}(w, C^t) > \frac{15}{16} \cdot \frac{1}{8} = \frac{15}{128} > \frac{1}{10} = \varepsilon.$$
  Hence $\Pr[A'(w) = \mathrm{reject}] \ge 2/3$.

To prove $|P'| \le |P_n| \cdot 2^{-t\Gamma/(160 q)}$, it therefore suffices to prove
$$|P'_{z^*}| \le |C|^t \cdot 2^{-\frac{t\Gamma}{160 q}},$$
since $|P'| \le 2^\rho |P'_{z^*}|$ and $|P_n| = |C|^t 2^\rho$.

**Block-graduating adaptive reader:** Let $X = (X_1, \dots, X_t) \sim \mathrm{Unif}(P'_{z^*})$ on $[mt] = \bigsqcup_{j=1}^t \mathrm{blk}(j)$, where $\mathrm{blk}(j)$ is the $j$-th block of $m$ coordinates. We construct a deterministic adaptive procedure (*reader*) that maintains:
- a set of already-revealed coordinates $R \subseteq [mt]$ and their observed values $y \in \{0,1\}^{|R|}$,
- a partition $[t] = S_{\mathrm{act}} \sqcup S_{\mathrm{full}}$ into *active* and *graduated* blocks (initially $S_{\mathrm{act}} = [t]$, $S_{\mathrm{full}} = \emptyset$, $R = \emptyset$),
- per-block revealed counts $r_j := |R \cap \mathrm{blk}(j)|$ and unread subsets $U_j := \mathrm{blk}(j) \setminus R$.

We denote the current state (history node) by $h = (R, y, S_{\mathrm{act}}, S_{\mathrm{full}})$ (only considering $y$ with $\Pr[X_R = y] > 0$), and write $U := [mt] \setminus R$. The reader preserves the invariant:
1. $r_j \le \Gamma/2$ for every $j \in S_{\mathrm{act}}$;
2. $\mathrm{blk}(j) \subseteq R$ (i.e., $U_j = \emptyset$) for every $j \in S_{\mathrm{full}}$, so $U = \bigsqcup_{j \in S_{\mathrm{act}}} U_j$.

The reader halts as soon as $|S_{\mathrm{full}}| \ge t/10$. While $|S_{\mathrm{full}}| < t/10$ at a valid history node $h$:

1. **No-distribution distance bound:** Let $x_{\mathrm{yes}}$ be distributed as $X \mid (X_R = y)$, and let $x_{\mathrm{no}} \in \{0,1\}^{mt}$ agree with $y$ on $R$ and have independent uniform random bits on $U = \bigsqcup_{j \in S_{\mathrm{act}}} U_j$.
   For every $j \in S_{\mathrm{act}}$, Lemma 1(2) and Invariant (1) give $r_j \le \Gamma/2 \le m/128 + 1/2$. Since $m \ge 500$,
   $$|U_j| = m - r_j \ge \frac{127}{128} m - \frac{1}{2} \ge 0.99 m.$$
   Write $u_j := |U_j|/m \in [0.99, 1]$. For any fixed codeword $c \in C$, the event $d_m(x_{\mathrm{no}, j}, c) \le 1/4$ implies that $x_{\mathrm{no}, j}|_{U_j}$ differs from $c|_{U_j}$ on at most $\lfloor m/4 \rfloor = \lfloor (0.25/u_j) |U_j| \rfloor$ coordinates (with $0.25/u_j \le 0.25/0.99 < 1/2$). Hence
   $$\Pr[d_m(x_{\mathrm{no}, j}, c) \le 1/4] \le 2^{-|U_j|} \sum_{w=0}^{\lfloor m/4 \rfloor} \binom{|U_j|}{w} \le 2^{u_j (H_2(0.25/u_j) - 1) m}.$$
   The function $\varphi(u) := u(H_2(0.25/u) - 1)$ satisfies
   $$\varphi'(u) = H_2(p) - 1 - p\log_2\!\left(\frac{1-p}{p}\right) = -\log_2(1 - p) - 1 < 0 \qquad (p = 0.25/u \in (0, 1/2)),$$
   so $\varphi$ is strictly decreasing on $[0.99, 1]$. Therefore $\varphi(u_j) \le \varphi(0.99) = 0.99 H_2(0.25/0.99) - 0.99 < -0.1828$. Union bounding over all $|C| \le 2^{m/64}$ codewords gives
   $$\Pr[d_m(x_{\mathrm{no}, j}, C) \le 1/4] \le 2^{(1/64 + \varphi(0.99)) m} < 2^{-0.167 m} \le \frac{1}{10}$$
   for all $m \ge 500$ (indeed $2^{-0.167 \cdot 500} < 10^{-25}$).

   Let $Z_j := \mathbf{1}[d_m(x_{\mathrm{no}, j}, C) > 1/4]$ for $j \in S_{\mathrm{act}}$. These indicator variables are mutually independent with $\mathbb{E}[Z_j] \ge 9/10$. Setting $a := |S_{\mathrm{act}}| > 0.9 t$, we have $\sum_{j \in S_{\mathrm{act}}} \mathbb{E}[Z_j] \ge 0.9 a$, and Hoeffding's inequality gives
   $$\Pr\!\left[\sum_{j \in S_{\mathrm{act}}} Z_j < 0.5 t\right] \le \exp\!\left(-\frac{2 (0.9 a - 0.5 t)^2}{a}\right).$$
   For $a \in (0.9 t, t]$, $\frac{d}{da}\bigl[\frac{(0.9 a - 0.5 t)^2}{a}\bigr] = 0.81 - 0.25 (t/a)^2 > 0$, so the exponent is minimized at $a = 0.9 t$, yielding
   $$\Pr\!\left[\sum_{j \in S_{\mathrm{act}}} Z_j < 0.5 t\right] \le \exp\!\left(-\frac{2(0.31)^2}{0.9}\, t\right) < e^{-0.21 t} \le \frac{1}{12}$$
   since $t \ge 16$ ($e^{-0.21 \cdot 16} < 0.035 < 1/12$). Whenever $\sum_{j \in S_{\mathrm{act}}} Z_j \ge 0.5 t$, we have
   $$d_{mt}(x_{\mathrm{no}}, C^t) \ge \frac{1}{t} \sum_{j \in S_{\mathrm{act}}} d_m(x_{\mathrm{no}, j}, C) > \frac{0.5 t}{t} \cdot \frac{1}{4} = \frac{1}{8}.$$
   Therefore $\Pr[d_{mt}(x_{\mathrm{no}}, C^t) \le 1/8] \le 1/12$.

2. **Extracting a distinguishing padded $q$-query decision tree:** Every $w$ in the support of $x_{\mathrm{yes}}$ lies in $P'_{z^*}$, so $\Pr_{\tau, x_{\mathrm{yes}}}[A'_\tau(x_{\mathrm{yes}}) = \mathrm{accept}] \ge 2/3$. Meanwhile, every fixed $w$ with $d_{mt}(w, C^t) > 1/8$ satisfies $\Pr_\tau[A'_\tau(w) = \mathrm{accept}] \le 1/3$, so $\Pr_{\tau, x_{\mathrm{no}}}[A'_\tau(x_{\mathrm{no}}) = \mathrm{accept}] \le 1/3 + 1/12 = 5/12$. By linearity of expectation over the random coins $\tau$ of $A'$,
   $$\mathbb{E}_\tau\!\left[\Pr[A'_\tau(x_{\mathrm{yes}}) = \mathrm{accept}] - \Pr[A'_\tau(x_{\mathrm{no}}) = \mathrm{accept}]\right] \ge \frac{2}{3} - \frac{5}{12} = \frac{1}{4}.$$
   Fix a deterministic random string $\tau^*$ (depending only on $h, P'_{z^*}, A'$) achieving gap at least $1/4$. Convert $A'_{\tau^*}$ into a deterministic binary decision tree on $U$ by hard-coding every query to an index in $R$ to the corresponding bit of $y$, and **deduplicating** any repeated query along a root-to-leaf path (reusing the previously read answer bit). Finally, pad every leaf of depth $d < q$ to depth exactly $q$ by querying $q - d$ arbitrary distinct unread indices from $U$ (possible since $|U| > 0.9 t \cdot 0.99 m > 0.89 \cdot 16 \cdot 500 > 7000$, and $q < \Gamma/2 \le m/128 + 1/2 < 0.01 m < |U|$). Call the resulting depth-$q$ deterministic decision tree $T_h$.

3. **Entropy drop via Pinsker's inequality:** Let $Y_h \in \{0,1\}^q$ be the sequence of $q$ answer bits obtained by running $T_h$ on $x_{\mathrm{yes}}$, and let $Y_{\mathrm{no}} \in \{0,1\}^q$ be obtained by running $T_h$ on $x_{\mathrm{no}}$. Because $T_h$ queries $q$ *distinct* indices in $U$ along every path and $x_{\mathrm{no}}|_U$ consists of i.i.d. uniform bits, every $y_0 \in \{0,1\}^q$ is reached with probability exactly $2^{-q}$, so $Y_{\mathrm{no}} \sim \mathrm{Unif}(\{0,1\}^q)$. Moreover, the accept/reject decision of $A'_{\tau^*}$ is a deterministic function of $Y \in \{0,1\}^q$ (let $\mathcal{A}_h \subseteq \{0,1\}^q$ be the accepting strings). Hence
   $$d_{\mathrm{TV}}\bigl(Y_h, \mathrm{Unif}(\{0,1\}^q)\bigr) \ge \Pr[Y_h \in \mathcal{A}_h] - \Pr[Y_{\mathrm{no}} \in \mathcal{A}_h] \ge \frac{1}{4}.$$
   By Pinsker's inequality in base 2 ($D_2(p \| p_u) = \frac{1}{\ln 2} D_{\mathrm{nats}}(p \| p_u) \ge \frac{2}{\ln 2} d_{\mathrm{TV}}(p, p_u)^2 \ge 2 d_{\mathrm{TV}}(p, p_u)^2$, where $H_2[Y_h] = q - D_2(Y_h \| p_u)$), we obtain
   $$H_2[Y_h \mid h] \le q - 2\left(\frac{1}{4}\right)^2 = q - \frac{1}{8}.$$

4. **Block graduation and state transition:** Because $T_h$ is deterministic, each realized answer string $y_0 \in \{0,1\}^q$ uniquely determines the set $Q(y_0) \subseteq U$ of $q$ queried indices. For each $j \in S_{\mathrm{act}}$, let $q_j(y_0) := |Q(y_0) \cap U_j|$, so $\sum_{j \in S_{\mathrm{act}}} q_j(y_0) = q$. Define the newly graduated blocks
   $$G(y_0) := \{j \in S_{\mathrm{act}} : r_j + q_j(y_0) > \Gamma/2\},$$
   the unqueried remainder of the newly graduated blocks
   $$W(y_0) := \bigsqcup_{j \in G(y_0)} \bigl(U_j \setminus Q(y_0)\bigr),$$
   and the remaining unread active coordinates
   $$U'(y_0) := \bigsqcup_{j \in S_{\mathrm{act}} \setminus G(y_0)} \bigl(U_j \setminus Q(y_0)\bigr).$$
   Observe that $Q(y_0)$, $W(y_0)$, and $U'(y_0)$ **partition $U$** cleanly: $U = Q(y_0) \sqcup W(y_0) \sqcup U'(y_0)$. After revealing $Y_h = y_0$ and $X_{W(y_0)} = w_0$, the reader transitions to the next history node $h' = (R', y', S'_{\mathrm{act}}, S'_{\mathrm{full}})$ where $R' = R \sqcup Q(y_0) \sqcup W(y_0)$, $y' = (y, y_0, w_0)$ (mapping $Q(y_0)$ to $y_0$ and $W(y_0)$ to $w_0$), $S'_{\mathrm{act}} = S_{\mathrm{act}} \setminus G(y_0)$, and $S'_{\mathrm{full}} = S_{\mathrm{full}} \sqcup G(y_0)$. Both invariants are preserved: for $j \in S'_{\mathrm{act}}$, $r'_j = r_j + q_j(y_0) \le \Gamma/2$; for $j \in G(y_0)$, $\mathrm{blk}(j) = (R \cap \mathrm{blk}(j)) \sqcup (Q(y_0) \cap U_j) \sqcup (U_j \setminus Q(y_0)) \subseteq R'$.

**Exact backward induction:** Every path strictly increases $|R|$ by at least $q \ge 1$ per step, so the reader tree is finite. For any valid history node $h$, let $s_{\mathrm{rem}}(h)$ be the number of further $T$-steps executed from $h$ before halting (a deterministic function of $X_U$ given $h$). We prove by backward induction on the reader tree that for every valid history node $h$,
$$H_2[X_U \mid h] \le \sum_{j \in S_{\mathrm{act}}} (k_C - r_j) - \frac{1}{8}\,\mathbb{E}\bigl[s_{\mathrm{rem}}(h) \mid h\bigr].$$

- **Base case ($|S_{\mathrm{full}}| \ge t/10$):** Here $s_{\mathrm{rem}}(h) = 0$. For every $j \in S_{\mathrm{act}}$, we have $r_j \le \Gamma/2 < \Gamma$. Since every $w \in P'_{z^*} \subseteq C^t$ satisfies $w_j \in C$, Lemma 1(3) implies that conditioned on $h$, each block $X_{U_j}$ takes at most $2^{k_C - r_j}$ values. Hence $X_U \mid h$ takes at most $\prod_{j \in S_{\mathrm{act}}} 2^{k_C - r_j}$ values, so
  $$H_2[X_U \mid h] \le \sum_{j \in S_{\mathrm{act}}} (k_C - r_j).$$

- **Inductive step ($|S_{\mathrm{full}}| < t/10$):** Given $h$, the tuple $(Y_h, X_{W(Y_h)}, X_{U'(Y_h)})$ is in bijection with $X_U$ (since $U = Q(Y_h) \sqcup W(Y_h) \sqcup U'(Y_h)$ and $Y_h$ determines $Q(Y_h), W(Y_h), U'(Y_h)$ and the values $X_{Q(Y_h)}$). By the chain rule for entropy,
  $$H_2[X_U \mid h] = H_2[Y_h \mid h] + \mathbb{E}_{y_0 \sim Y_h \mid h}\!\Bigl[H_2\bigl[X_{W(y_0)} \mid h, Y_h = y_0\bigr]\Bigr] + \mathbb{E}_{(y_0, w_0) \mid h}\!\Bigl[H_2\bigl[X_{U'(y_0)} \mid h'\bigr]\Bigr].$$
  We bound the three terms:
  1. From Step 3, $H_2[Y_h \mid h] \le q - 1/8$.
  2. For every $y_0 \in \{0,1\}^q$ and every $j \in S_{\mathrm{act}}$, we have $r_j \le \Gamma/2$ and $q_j(y_0) \le q < \Gamma/2$, so $r_j + q_j(y_0) < \Gamma$. In particular, for every $j \in G(y_0)$, conditioned on $(h, Y_h = y_0)$ (which fixes $r_j + q_j(y_0)$ bits of $X_j \in C$), Lemma 1(3) implies that $X_{U_j \setminus Q(y_0)}$ takes at most $2^{k_C - r_j - q_j(y_0)}$ values. Taking the product over $j \in G(y_0)$ yields
     $$H_2\bigl[X_{W(y_0)} \mid h, Y_h = y_0\bigr] \le \sum_{j \in G(y_0)} \bigl(k_C - r_j - q_j(y_0)\bigr).$$
     *(Note: graduation imposes no extra conditioning distortion on remaining active blocks, because the next term is handled strictly by the inductive hypothesis at the valid state $h' = (h, y_0, w_0)$.)*
  3. By the inductive hypothesis at each reachable $h' = (h, y_0, w_0)$,
     $$H_2\bigl[X_{U'(y_0)} \mid h'\bigr] \le \sum_{j \in S_{\mathrm{act}} \setminus G(y_0)} \bigl(k_C - r_j - q_j(y_0)\bigr) - \frac{1}{8}\,\mathbb{E}\bigl[s_{\mathrm{rem}}(h') \mid h'\bigr].$$

  Combining (1), (2), and (3), and using $\sum_{j \in S_{\mathrm{act}}} q_j(y_0) = q$ together with $s_{\mathrm{rem}}(h) = 1 + s_{\mathrm{rem}}(h')$:
  $$H_2[X_U \mid h] \le \Bigl(q - \frac{1}{8}\Bigr) + \mathbb{E}_{y_0 \mid h}\!\left[\sum_{j \in S_{\mathrm{act}}} (k_C - r_j) - q\right] - \frac{1}{8}\,\mathbb{E}\bigl[s_{\mathrm{rem}}(h') \mid h\bigr] = \sum_{j \in S_{\mathrm{act}}} (k_C - r_j) - \frac{1}{8}\,\mathbb{E}\bigl[s_{\mathrm{rem}}(h) \mid h\bigr].$$
  This closes the induction.

**Conclusion at the root:** At the root node $h_0 = (\emptyset, \emptyset, [t], \emptyset)$, we have $S_{\mathrm{act}} = [t]$, $r_j = 0$, $U = [mt]$, and $H_2[X_U \mid h_0] = H_2[X] = \log_2 |P'_{z^*}|$. On every terminating path of the reader, at least $t/10$ blocks graduated into $S_{\mathrm{full}}$; each graduated block received strictly more than $\Gamma/2$ queried bits during active $T$-steps before graduating (and never re-entered $S_{\mathrm{act}}$). Since every $T$-step adds exactly $q$ queried bits to active blocks, we have $q \cdot s_{\mathrm{rem}}(h_0) > (t/10)(\Gamma/2) = t\Gamma/20$ deterministically on every path. Hence
$$\log_2 |P'_{z^*}| \le t k_C - \frac{t\Gamma}{160 q} = \log_2 |C|^t - \frac{t\Gamma}{160 q},$$
which yields $|P'| \le 2^\rho |P'_{z^*}| \le |P_n| \cdot 2^{-t\Gamma/(160 q)}$. Finally, if $P_n = P_1 \cup \dots \cup P_k$ is a partition into $q$-query partially testable subsets (at $\varepsilon = 1/10$), then $|P_n| \le \sum_{i=1}^k |P_i| \le k \cdot |P_n| \cdot 2^{-t\Gamma/(160 q)}$, so
$$k \ge 2^{\frac{t\Gamma}{160 q}}.$$
Since $n \ge 16m$ implies $t = \lfloor n/m \rfloor > n/m - 1 \ge \frac{15}{16}\frac{n}{m}$ and $\Gamma > m/1000$, we obtain
$$\frac{t\Gamma}{160 q} > \frac{15}{16} \cdot \frac{n}{m} \cdot \frac{m}{1000} \cdot \frac{1}{160 q} = \frac{3}{512000} \cdot \frac{n}{q},$$
completing the proof. $\square$

---

## 4. Secondary Remark: Black-Box Corollaries from `thm:mainthm`

For a simpler construction that directly invokes Theorem `thm:mainthm` of `arXiv:1306.1360v1` as a black box (and suffices to refute any subexponential bound $k = 2^{o(r)}$ such as $\mathrm{poly}(r)$), let $n = mt$ and define the repeated code
$$P_{\mathrm{rep}} := \{w^t : w \in C\} \subseteq (\{0,1\}^m)^t = \{0,1\}^n,$$
where $C \subseteq \{0,1\}^m$ is a linear code with $|C| \le 2^{m/64}$ and dual distance $\Gamma = \Theta(m)$.
- **Tester:** Read block $1$ completely ($m$ queries), reject if $x_1 \notin C$, then sample $\lceil 2/\varepsilon \rceil$ random coordinates $(j, i) \in [t] \times [m]$ and check $x_{j,i} = (x_1)_i$. This is 1-sided, non-adaptive, and uses $r = m + \lceil 2/\varepsilon \rceil$ queries (since if $x_1 \in C$ and $d(x, P_{\mathrm{rep}}) > \varepsilon$, then $d(x, x_1^t) > \varepsilon$, so the miss probability is $< (1 - \varepsilon)^{\lceil 2/\varepsilon \rceil} \le e^{-2} < 1/3$).
- **Lower bound:** For sufficiently large $m$, fixed $\varepsilon < 1/8$, $q \ll \Gamma$, and $n = mt$, any $q$-query $P'$-partial tester for $P_{\mathrm{rep}}$ yields a $q$-query $C'$-partial tester for $C$ (where $C' = \{w \in C : w^t \in P'\}$) by answering any query $(j, i)$ with $w_i$, since $d(w^t, P_{\mathrm{rep}}) = d_m(w, C)$. By Theorem `thm:mainthm` of `arXiv:1306.1360v1`, $|P'| = |C'| \le |C| \cdot 2^{-\Theta(\Gamma/q)}$, forcing $k \ge 2^{\Omega(m/q)} = 2^{\Omega(r/q)}$.

Notice that $P_{\mathrm{rep}}$ only forces $k \ge 2^{\Omega(r/q)}$ (matching $|P_{\mathrm{rep}}| = 2^{\Theta(r)}$), whereas Theorem 1's product code $P_n = C^t \times \{0,1\}^\rho$ forces $k \ge 2^{\Omega(n/q)}$ even for constant $r(\varepsilon)$ (Reading A) or arbitrarily slowly growing $r(n, \varepsilon)$ (Reading C).

---

## 5. Verification, Non-Claims, and Scope Limits

- **Mechanical verification:** [verify.py](verify.py) (strict pure-integer arithmetic, zero floats, AST-audited) verifies all cross-multiplied GV entropy/binomial bounds ($m \ge 500$), tester/padding/Reading A constants, Step 2 derivative and tail bounds, Hoeffding/Pinsker Taylor sums, and exact `[8, 4, 4]` fiber sizes plus `[8, 4, 4]^2` ($q = 1$) backward induction.
- **Reading B:** If both $r = r(\varepsilon)$ is independent of $n$ and the partial-test query count $q = q_P(\varepsilon)$ is permitted to depend on $P$ (hence on $r$), then Open Problem 1 holds trivially with $q_P = r$ and $k = 1$; this proof does not refute Reading B.
- **Open Problem 2:** Open Problem 2 of `arXiv:1306.1360v1` (`advice.tex` lines 88–90, asking whether $|P'| \le |P| 2^{\Theta(q) - \Theta(n)}$ is achievable) remains open; Theorem 1 yields $2^{-\Omega(n/q)}$, not $2^{\Theta(q) - \Theta(n)}$.
- **Source verification:** Exact quotes and definitions were verified against `arXiv:1306.1360v1` (`advice.tex`); the ACM *ITCS 2014* VoR PDF (`doi:10.1145/2554797.2554841`) was not separately read, so the VoR problem number *"Open Problem 1.5"* is unverified.
- **Non-peer-review / formalization status:** This proof is not externally peer-reviewed and has not been formalized in Lean 4.
