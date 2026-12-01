# Proof: Honest $\Sigma_k^p$-Hypersimple Sets Exist Relative to a Random Oracle

**Theorem (Resolution of `arXiv:cs/0407015v2`, Section 6, `L1438`).**
*With probability $1$ over a uniformly chosen random oracle $X \subseteq \{0,1\}^*$, simultaneously for every integer $k \ge 1$, there exists a language $S_k^X \subseteq \{0,1\}^*$ that is honestly $\Sigma_k^p(X)$-hypersimple; equivalently, $S_k^X \in \Sigma_k^p(X)$ and $\overline{S_k^X}$ is infinite and honestly $\Sigma_k^p(X)$-hyperimmune.*

---

## Proof Overview and Attribution

The proof combines three components cleanly:
1. **Circuit correlation & uniform constructibility:** Rossman, Servedio, and Tan's average-case depth hierarchy theorem (`arXiv:1504.03398`, Theorem `thm:alternationpattern`), together with Istrate's polynomial-time reparameterized Sipser family $G_{d,m}$ (`arXiv:2610.05315v1`, Section 8, `Lemma lem:effective-sipser`).
2. **Immunity via rare-or-wrong & conditional Borel–Cantelli:** Istrate's delayed-exposure interlaced filtration and rare-or-wrong argument (`arXiv:2610.05315v1`, Section 8.4), adapted from the support lengths $t_j = 2^{j!}$ to Yamakami and Suzuki's doubly-exponential tower $\hat{t}_j = \hat{2}_j \in \hat{T}$ (`arXiv:cs/0407015v2`, Section 4, `L939`).
3. **From $\Sigma_k^p(X)$-immunity on $\hat{T}$ to honest $\Sigma_k^p(X)$-hypersimplicity:** Yamakami and Suzuki's relativized `Lemma tower-selective` (`cs/0407015v2`, `L1412–1420`) and `Lemma lemma:selective` (`cs/0407015v2`, `L1295–1309`), with an explicit full-domain $\mathrm{FP}^X$ selector covering off-tower strings.

---

## Step 1: The Doubly-Exponential Tower Support $\hat{T}$

Define the tower sequence inductively by
$$\hat{2}_0 = 1, \qquad \hat{2}_{j+1} = 2^{2^{\hat{2}_j}} \quad (j \ge 0), \qquad \hat{T} = \{\hat{2}_j : j \ge 0\}.$$
Thus $\hat{2}_1 = 4$, $\hat{2}_2 = 65536$, $\hat{2}_3 = 2^{2^{65536}}$, and for every $j \ge 1$, $\hat{2}_{j-1} = \log_2 \log_2 \hat{2}_j$.

**Lemma 1 (Support decidability, spacing, and summability on $\hat{T}$).**
1. *(Polynomial-time decidability)* The unary language $U_{\hat{T}} = \{1^n : n \in \hat{T}\}$ belongs to $\mathrm{P}$.
2. *(Super-polynomial spacing)* For every polynomial $q$, there exists $j_0 \ge 1$ such that $q(\hat{2}_j) < \hat{2}_{j+1}$ for all $j \ge j_0$.
3. *(Summability)* For every constant $\eta > 0$, $\sum_{j \ge 0} 2^{-\eta \hat{2}_j} < \infty$.

*Proof.*
(1) Given input $x \in \{0,1\}^n$, first verify $x = 1^n$. If $n = 1$, accept. Otherwise set $u := 1$ and $B := \lfloor \log_2 \lfloor \log_2 n \rfloor \rfloor$ (computed by integer bit-length in $O(\log n)$ operations). While $u \le B$: compute $u' := 2^{2^u}$ by two binary shifts (`1 << (1 << u)`), which produces an integer $\le n$ because $u \le B \implies 2^u \le \lfloor \log_2 n \rfloor \implies 2^{2^u} \le n$; if $u' = n$, accept; otherwise set $u := u'$. If the loop exits with $u > B$, reject. Since $u$ grows doubly-exponentially ($1, 4, 65536, \dots$), there are $O(\log^* n)$ iterations, each manipulating integers of at most $n$ bits, so total deterministic time is $\mathrm{poly}(n)$.
(2) Choose $c \ge 1$ and $n_0$ with $q(n) \le n^c$ for $n \ge n_0$. Since $\hat{2}_j \to \infty$ and $2^{\hat{2}_j} > c \log_2 \hat{2}_j$ for large $j$, we have $\hat{2}_{j+1} = 2^{2^{\hat{2}_j}} > \hat{2}_j^c \ge q(\hat{2}_j)$.
(3) Since $\hat{2}_j \ge 2^j$ for all $j \ge 1$ (by induction: $\hat{2}_1 = 4 \ge 2$ and $\hat{2}_{j+1} = 2^{2^{\hat{2}_j}} \ge 2^{j+1}$), $2^{-\eta \hat{2}_j} \le (2^{-\eta})^{2^j}$, whose sum converges. $\square$

---

## Step 2: Construction of $\hat{R}_k^X$ and $S_k^X$

Fix any integer $k \ge 1$ and set $d = k + 1 \ge 2$. Let $G_{d,m} : \{0,1\}^{N(d,m)} \to \{0,1\}$ be the uniform family of depth-$d$, OR-root alternating formulas from Istrate (`arXiv:2610.05315v1`, Section 8):
$$G_{d,m} = \begin{cases} \widehat{\mathrm{Sipser}}_{d,m}, & d \text{ even}, \\ 1 - \widehat{\mathrm{Sipser}}_{d,m}, & d \text{ odd}, \end{cases}$$
where $\widehat{\mathrm{Sipser}}_{d,m}$ preserves the exact depth $d$, read-once alternating tree structure, bottom fan-in $m$, and exact intermediate fan-in $w(m) = \lfloor m 2^m \ln 2 \rfloor$ of Rossman–Servedio–Tan's $\mathrm{Sipser}_{d,m}$, and replaces the top fan-in $w_0$ by a polynomial-time computable integer approximation $\widehat{w}_0(d, m)$ agreeing with $w_0$ up to relative error $2^{-\Omega_d(m)}$.

Let $m_*(d)$, $\alpha_d, \beta_d > 0$, and $\gamma_d > 0$ be the constants from `2610.05315` (`Lemma lem:effective-sipser` and `eq:Nj-range`). Choose
$$J_d := \min\left\{ j \ge 1 : \left\lfloor \frac{\hat{2}_j}{8d} \right\rfloor \ge m_*(d) \right\},$$
and for each $j \ge J_d$, set
$$m_j := \left\lfloor \frac{\hat{2}_j}{8d} \right\rfloor, \qquad N_j := N(d, m_j).$$
By `2610.05315` (`eq:Nj-range`), for every $j \ge J_d$,
$$2^{\gamma_d \hat{2}_j} \le N_j \le 2^{\hat{2}_j / 2} < 2^{\hat{2}_j}.$$
Map the $N_j$ leaves of $G_{d, m_j}$ lexicographically by their root-to-leaf child-index tuples to the first $N_j$ strings of $\{0,1\}^{\hat{2}_j}$, forming a subset $V_j \subseteq \{0,1\}^{\hat{2}_j}$ of size $|V_j| = N_j$ whose index-to-address map and valid-index predicate are computable in $\mathrm{poly}(\hat{2}_j)$ deterministic time (since $d$ is fixed and $\log_2 N_j = O(\hat{2}_j)$).

For any oracle $X \subseteq \{0,1\}^*$ and $j \ge J_d$, define
$$Y_j^X := G_{d, m_j}\bigl((X(z))_{z \in V_j}\bigr),$$
and define the language pair
$$\hat{R}_k^X := \left\{ 1^{\hat{2}_j} : j \ge J_d \text{ and } Y_j^X = 0 \right\}, \qquad S_k^X := \overline{\hat{R}_k^X}.$$

**Lemma 2 (Complexity-class membership).**
*For every oracle $X$, $\hat{R}_k^X \in \Pi_k^p(X) \subseteq \mathrm{DEXP}^X$ and $S_k^X \in \Sigma_k^p(X)$.*

*Proof.* On input $x$ of length $n$: first test in deterministic $\mathrm{poly}(n)$ time whether $x \in U_{\hat{T}}$ (Lemma 1(1)) and $n \ge \hat{2}_{J_d}$. If not, reject ($x \notin \hat{R}_k^X$). Otherwise $x = 1^{\hat{2}_j}$ for $j \ge J_d$. The target predicate $Y_j^X = 0$ is computed by the depth-$d = k + 1$ alternating formula $1 - G_{d, m_j}$ with an $\mathrm{AND}$ root. A $\Pi_k^p(X)$ alternating machine computes $m_j$, $w(m_j)$, and $\widehat{w}_0(d, m_j)$ deterministically in $\mathrm{poly}(\hat{2}_j)$ time (`2610.05315`, Lemmas `lem:compute-w` and `lem:compute-w0-hat`), guesses $k$ child-index tuples alternating $\forall, \exists, \dots, Q_k$ (each of length $O(\hat{2}_j)$, rejecting on invalid indices at $\exists$-levels and accepting on invalid indices at $\forall$-levels), and at the bottom layer evaluates the $m_j = O(\hat{2}_j)$ oracle bits $X(z)$ of the addressed leaf block deterministically in $\mathrm{poly}(\hat{2}_j)$ time. Hence $\hat{R}_k^X \in \Pi_k^p(X) \subseteq \mathrm{DEXP}^X$, and its complement $S_k^X$ is in $\Sigma_k^p(X)$. $\square$

---

## Step 3: Almost-Sure Infiniteness and $\Sigma_k^p(X)$-Immunity of $\hat{R}_k^X$

**Lemma 3 (Hardness and rare-or-wrong immunity on $\hat{T}$).**
*With probability $1$ over a uniformly random oracle $X$, $\hat{R}_k^X$ is infinite and $\Sigma_k^p(X)$-immune.*

*Proof.*
1. **Infiniteness:** Because the blocks $V_j \subseteq \{0,1\}^{\hat{2}_j}$ lie on distinct string lengths, they are pairwise disjoint, so the random variables $(Y_j^X)_{j \ge J_d}$ are mutually independent. By `2610.05315` (`eq:sipser-balance`), $\bigl|\Pr_X[Y_j^X = 0] - \frac{1}{2}\bigr| \le \varepsilon_j := N_j^{-\beta_d}$, so $\Pr_X[Y_j^X = 0] \ge \frac{1}{3}$ for all sufficiently large $j$. By the second Borel–Cantelli lemma, $Y_j^X = 0$ occurs infinitely often with probability $1$, so $\hat{R}_k^X$ is almost surely infinite.
2. **Circuit representation & delayed exposure:** Fix any syntactically clocked $\Sigma_k^p$ oracle machine $M$. As in `2610.05315` (`eq:PH-circuit-depth`–`eq:PH-query-length`, `L966–1030`), there is a polynomial $q_M$ such that for every input $x$, the predicate $M^X(x) = 1$ is represented as a Boolean function of the oracle by a normal-form layered alternating circuit $C_{M,x}$ of depth $d = k + 1$, $\mathrm{OR}$ root, size $\le 2^{q_M(|x|)}$, and query lengths $\le q_M(|x|)$ (obtained by expanding the final deterministic adaptive oracle computation into an oracle decision tree expressed as CNF or DNF matching the last quantifier). By Lemma 1(2) and $N_j \ge 2^{\gamma_d \hat{2}_j}$, there exists $J = J(M, d) \ge J_d$ such that for all $j \ge J$,
   $$q_M(\hat{2}_j) < \hat{2}_{j+1} \qquad \text{and} \qquad 2^{q_M(\hat{2}_j)} \le 2^{N_j^{\alpha_d}}.$$
   Define the $\sigma$-algebras
   $$\mathcal{F}_j = \sigma\bigl(X(z) : |z| < \hat{2}_{j+1}\bigr), \qquad \mathcal{G}_j = \sigma\bigl(X(z) : |z| < \hat{2}_{j+1},\ z \notin V_j\bigr),$$
   yielding the interlaced filtration $\mathcal{F}_{j-1} \subseteq \mathcal{G}_j \subseteq \mathcal{F}_j \subseteq \mathcal{G}_{j+1}$. Conditioned on any atom of $\mathcal{G}_j$, the oracle bits $(X(z))_{z \in V_j}$ remain i.i.d. uniform, while syntactic restriction of $C_{M, 1^{\hat{2}_j}}$ preserves depth $d$, normal form, size $\le 2^{N_j^{\alpha_d}}$, and the $\mathrm{OR}$ root.
3. **Correlation & rare-or-wrong dichotomy:** Set $E_j := \{M^X(1^{\hat{2}_j}) = 1\} \in \mathcal{F}_j$, $P_j := \Pr[E_j \mid \mathcal{G}_j]$, $B_j := E_j \cap \{Y_j^X = 1\}$ (false positives where $1^{\hat{2}_j} \in L(M^X) \setminus \hat{R}_k^X$), and $Q_j := \Pr[B_j \mid \mathcal{G}_j]$. By the dual part of `2610.05315` (`Lemma lem:effective-sipser`) for $1 - G_{d, m_j}$ against OR-root circuits (which transfers Rossman–Servedio–Tan's `thm:alternationpattern` correlation bound via root-subtree coupling),
   $$\Pr\bigl[\mathbf{1}_{E_j} = \mathbf{1}_{\{Y_j^X = 0\}} \;\big|\; \mathcal{G}_j\bigr] \le \frac{1}{2} + \varepsilon_j, \qquad \left|\Pr[Y_j^X = 0 \mid \mathcal{G}_j] - \frac{1}{2}\right| \le \varepsilon_j.$$
   By the rare-or-wrong inequality (`2610.05315`, `Lemma lem:rare-or-wrong`):
   $$Q_j = \Pr[E_j \cap \{Y_j^X = 1\} \mid \mathcal{G}_j] = P_j - \Pr[E_j \cap \{Y_j^X = 0\} \mid \mathcal{G}_j] \ge \frac{1}{2}P_j - \varepsilon_j$$
   (since $\Pr[E_j = \mathbf{1}_{\{Y_j^X = 0\}}] = \Pr[E_j \cap \{Y_j^X=0\}] + 1 - P_j - \Pr[Y_j^X=0] + \Pr[E_j \cap \{Y_j^X=0\}]$ gives $2\Pr[E_j \cap \{Y_j^X=0\}] \le P_j + \Pr[Y_j^X=0] - \frac{1}{2} + \varepsilon_j \le P_j + 2\varepsilon_j$).
   Note $\sum_{j \ge J} \varepsilon_j \le \sum_{j \ge J} 2^{-\beta_d \gamma_d \hat{2}_j} < \infty$ by Lemma 1(3).
   Applying Lévy's conditional Borel–Cantelli lemma on $\mathcal{H}_{2j-2}=\mathcal{F}_{j-1}, \mathcal{H}_{2j-1}=\mathcal{G}_j, \mathcal{H}_{2j}=\mathcal{F}_j$:
   - On the event $\{\sum_{j \ge J} P_j < \infty\}$, only finitely many $E_j$ occur a.s., so if $L(M^X) \subseteq \hat{R}_k^X \subseteq \{1^{\hat{2}_j} : j \ge J_d\}$ then $L(M^X)$ is finite.
   - On the event $\{\sum_{j \ge J} P_j = \infty\}$, we have $\sum_{j \ge J} Q_j \ge \frac{1}{2}\sum_{j \ge J} P_j - \sum_{j \ge J} \varepsilon_j = \infty$, so $B_j$ occurs infinitely often a.s., meaning $L(M^X) \not\subseteq \hat{R}_k^X$.
   Hence $\Pr_X[L(M^X) \subseteq \hat{R}_k^X \implies L(M^X) \text{ is finite}] = 1$. Intersecting over the countably many clocked $\Sigma_k^p$ oracle machines $M$ yields $\Pr_X[\hat{R}_k^X \text{ is }\Sigma_k^p(X)\text{-immune}] = 1$. $\square$

---

## Step 4: Selectivity and Honest $\Sigma_k^p(X)$-Hypersimplicity

**Lemma 4 (Relativized $\mathrm{P}^X$-selectivity on $\hat{T}$).**
*For every oracle $X$, $\hat{R}_k^X$ is $\mathrm{P}^X$-selective (hence $\Sigma_k^p(X)\mathrm{SV}_t$-selective).*

*Proof.* By Lemma 2, $\hat{R}_k^X \in \mathrm{DEXP}^X$, so there is a deterministic oracle Turing machine $D$ and constant $c \ge 1$ deciding $\hat{R}_k^X$ in at most $2^{n^c + c}$ steps on inputs of length $n$. Define the total selector $f^X : \Sigma^* \times \Sigma^* \to \Sigma^*$ as follows. Given $(x, y)$:
1. Check whether $x \in U_{\hat{T}}$ and $y \in U_{\hat{T}}$ (Lemma 1(1), polynomial time in $|x| + |y|$).
2. If $x \notin U_{\hat{T}}$, output $y$ (since $x \notin \hat{R}_k^X$, $\{x, y\} \cap \hat{R}_k^X \neq \emptyset \implies y \in \hat{R}_k^X$).
3. Otherwise if $y \notin U_{\hat{T}}$, output $x$.
4. Otherwise $x = 1^{\hat{2}_i}$ and $y = 1^{\hat{2}_j}$. If $i = j$, output $x$.
5. If $j < i$, then $|y| = \hat{2}_j \le \hat{2}_{i-1} = \log_2 \log_2 |x|$. Simulate $D^X(y)$ directly in at most $2^{|y|^c + c} \le 2^{(\log_2 \log_2 |x|)^c + c}$ steps. Since $(\log_2 \log_2 n)^c = o(\log_2 n)$ as $n \to \infty$, there is a threshold $N_c$ such that $2^{(\log_2 \log_2 n)^c + c} \le n$ for all $n \ge N_c$, so the simulation runs in time polynomial in $|x| + |y|$ (with finitely many $|y| < N_c$ handled in $O(1)$ time). Output $y$ if $D^X(y) = 1$, and $x$ otherwise.
6. Symmetrically, if $i < j$, simulate $D^X(x)$ in time $\mathrm{poly}(|y|)$, outputting $x$ if $D^X(x) = 1$ and $y$ otherwise.

In every case $f^X(x, y) \in \{x, y\}$, $f^X \in \mathrm{FP}^X \subseteq \Sigma_k^p(X)\mathrm{SV}_t$, and if $\{x, y\} \cap \hat{R}_k^X \neq \emptyset$ then $f^X(x, y) \in \hat{R}_k^X$. $\square$

**Proposition 5 (Honest $\Sigma_k^p(X)$-hyperimmunity and hypersimplicity).**
*With probability $1$ over $X$, simultaneously for every $k \ge 1$, $\hat{R}_k^X$ is honestly $\Sigma_k^p(X)$-hyperimmune and $S_k^X = \overline{\hat{R}_k^X}$ is honestly $\Sigma_k^p(X)$-hypersimple.*

*Proof.* By Lemmas 3 and 4, for a fixed $k \ge 1$, with probability $1$ over $X$, $\hat{R}_k^X$ is simultaneously infinite, $\Sigma_k^p(X)$-immune, and $\Sigma_k^p(X)\mathrm{SV}_t$-selective. By the relativization of Yamakami and Suzuki's `Lemma lemma:selective` (`cs/0407015v2`, `L1295–1309`), any $\Sigma_k^p(X)$-immune and $\Sigma_k^p(X)\mathrm{SV}_t$-selective set is honestly $\Sigma_k^p(X)$-hyperimmune. Explicitly, if an honest eventually-disjoint $\Sigma_k^p(X)$-array $\mathcal{D} = \{D_s\}_{s \in \Sigma^*}$ via $g \in \Sigma_k^p(X)\mathrm{SV}$ intersected $\hat{R}_k^X$, iteratively folding the $\mathrm{FP}^X$ selector $f^X$ along each $D_s = \{x_1 < \dots < x_r\}$ gives an honest function $h(s) = f^X(\dots f^X(x_1, x_2), \dots, x_r) \in D_s \cap \hat{R}_k^X$ whose graph is in $\Sigma_k^p(X)$; honesty ($|s| \le p(|x|)$ for all $x \in D_s$) and eventual disjointness imply $B := \{x : \exists s \in \Sigma^{\le p(|x|)}\, (s \in \mathrm{dom}(h) \wedge h(s) = x)\}$ is an infinite $\Sigma_k^p(X)$ subset of $\hat{R}_k^X$, contradicting $\Sigma_k^p(X)$-immunity.

Since $S_k^X = \overline{\hat{R}_k^X} \in \Sigma_k^p(X)$ (Lemma 2) and $\overline{S_k^X} = \hat{R}_k^X$ is honestly $\Sigma_k^p(X)$-hyperimmune, $S_k^X$ is honestly $\Sigma_k^p(X)$-hypersimple for almost all $X$. Intersecting these probability-$1$ events over all countably many $k \ge 1$ shows that with probability $1$ over $X$, an honest $\Sigma_k^p(X)$-hypersimple set exists at every level $k \ge 1$ of the polynomial hierarchy. $\square$
