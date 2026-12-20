# Disproof of Lee–Viola (2015/2017): XOR of Two Small-Bias Distributions Does Not Fool Read-Once DNFs with Polynomial Bias

**Verdict:** **`FALSE` (`NO`)** — unconditionally disproved for every universal constant $C > 0$ (and $c > 0$). In fact, even for the XOR of two independent copies $D \oplus D$, achieving error $\delta \in [n^{-1/6}, 1/17!]$ against read-once DNFs on $n$ variables still requires bias $n^{-\Omega(\log(1/\delta) / \log\log(1/\delta))}$ — matching the single-copy De–Etesami–Trevisan–Tulsiani (2010) barrier up to a constant factor in the exponent. In particular, fooling read-once DNFs with polynomial error $\delta = 1/n$ (or $\delta = n^{-1/6}$) via $D \oplus D$ requires super-polynomial bias $n^{-\Omega(\log n / \log\log n)}$.

**Primary Source:** Chin Ho Lee and Emanuele Viola, *"Some Limitations of the Sum of Small-Bias Distributions"*, *Theory of Computing*, Vol. 13 (16), 2017, pp. 1–23 (`doi:10.4086/toc.2017.v013a016`; preliminary version `ECCC TR15-005`, 2015/2016), Section 1.1 (*Our results*), p. 3.

---

## 1. Exact Statement and Notation

Lee and Viola (`TR15-005` / *ToC* **13**(16), §1.1, p. 3) ask:
> *"It would be interesting to know whether the XOR of two copies overcomes this limitation, i. e., if it $\delta$-fools any read-once DNF on $n$ variables provided each copy has bias $\operatorname{poly}(\delta/n)$. If true, this would give a generator with seed length $O(\log(n/\delta))$, which is open."*

A probability distribution $D$ on $\{0, 1\}^n$ is **$\varepsilon$-biased** if
$$\mathrm{bias}(D) := \max_{\emptyset \neq S \subseteq [n]} \bigl|\widehat{D}(S)\bigr| \le \varepsilon, \qquad \text{where } \widehat{D}(S) := \mathbb{E}_{x \sim D}\bigl[(-1)^{\langle S, x \rangle}\bigr]$$
and $\langle S, x \rangle = \sum_{j \in S} x_j \pmod 2$. (Under the alternative convention $|\Pr_{x \sim D}[\langle S, x \rangle = 1] - \frac{1}{2}| \le \varepsilon$, the parameter $\varepsilon$ scales by a factor of $2$, which does not affect any statement below.) A **read-once DNF** on $\{0, 1\}^n$ is a disjunction of conjunctions of literals in which every variable appears at most once. For independent samples $x, y \sim D$, let $D \oplus D$ denote the distribution of the bitwise XOR $x \oplus y$, and let $U_n$ denote the uniform distribution on $\{0, 1\}^n$.

We disprove the conjecture in strong quantitative form:

> **Theorem 1 (Main Theorem).** Let $w \ge 4$ be an integer, $q := 2^w$, and $n := q w$. Let $f_n : \{0, 1\}^n \to \{0, 1\}$ be the read-once DNF
> $$f_n(z_1, \dots, z_q) := \bigvee_{i = 1}^{q} \bigwedge_{j = 1}^{w} \neg z_{i, j} \qquad \bigl(z_i = (z_{i,1}, \dots, z_{i,w}) \in \{0, 1\}^w\bigr),$$
> i.e., $f_n = \mathrm{OR}_q(\mathrm{NOR}_w)$. Suppose $d \ge 16$ is an integer satisfying
> $$8 d (d + 1)! \, w^2 \le 2^{w / 4}. \tag{$\star$}$$
> Then there exists a probability distribution $D$ on $\{0, 1\}^n$ such that:
> 1. $D$ is $q^{-d/4}$-biased: $|\widehat{D}(S)| \le q^{-d/4}$ for every nonempty $S \subseteq [n]$; and
> 2. $\bigl|\mathbb{E}_{x, y \sim D}[f_n(x \oplus y)] - \mathbb{E}_{u \sim U_n}[f_n(u)]\bigr| > \dfrac{2}{(d + 1)!}$.

> **Corollary 2 (Full $\delta$-Tradeoff and Complete Disproof for Every Fixed $C > 0, c > 0$).**
> 1. *(Full $\delta$-tradeoff matching `DETT10` for all $n \ge 1056 \cdot 2^{1056}$ and all $\delta \in [n^{-1/6}, 1/17!]$.)* For every integer $n \ge 1056 \cdot 2^{1056}$ and every $\delta \in [n^{-1/6}, 1/17!]$, there exists a read-once DNF $f_n : \{0, 1\}^n \to \{0, 1\}$ and a probability distribution $D_n$ on $\{0, 1\}^n$ such that:
>    - $\mathrm{bias}(D_n) < n^{-\frac{1}{9} \cdot \frac{\log_2(1/\delta)}{\log_2 \log_2(1/\delta)}}$; and
>    - $\bigl|\mathbb{E}_{D_n \oplus D_n}[f_n] - \mathbb{E}_{U_n}[f_n]\bigr| > 2 \delta > \delta$.
> 2. *(Explicit polynomial-error schedule.)* For every integer $w \ge 1056$, setting $L := \lfloor \log_2 w \rfloor + 1$ and $d := \lfloor w / (6 L) \rfloor$ satisfies $d \ge 16$ and $(\star)$, yielding a read-once DNF $f_{qw} = \mathrm{OR}_q(\mathrm{NOR}_w)$ on $qw$ variables (in which every variable appears **exactly once**) and a distribution $D$ with $\mathrm{bias}(D) \le 2^{-wd/4} \le 2^{-\frac{5 w^2}{128 L}} = (qw)^{-\Omega(\log(qw)/\log\log(qw))}$ such that $|\mathbb{E}_{D \oplus D}[f_{qw}] - \mathbb{E}_{U_{qw}}[f_{qw}]| > \frac{2}{(d+1)!} > 2 (qw)^{-1/6} > (qw)^{-1/6}$. Taking $\delta = n^{-1/6}$ in Part 1 likewise yields, for **every** integer $n \ge 1056 \cdot 2^{1056}$, a read-once DNF $f_n$ on $n$ variables and a distribution $D_n$ with $\mathrm{bias}(D_n) < n^{-\frac{\log_2 n}{54 \log_2 \log_2 n}}$ and $|\mathbb{E}_{D_n \oplus D_n}[f_n] - \mathbb{E}_{U_n}[f_n]| > 2 n^{-1/6} > n^{-1/6} > 1/n$.
> 3. *(Refutation of Lee–Viola's question.)* For every universal constant $C > 0$ and every $c > 0$, for all sufficiently large integers $n$, both at polynomial error $\delta = 1/n$ (or $\delta = n^{-1/6}$, via Part 2) and at fixed constant error $\delta = \frac{1}{(d+1)!}$ (setting constant $d := \max(16, \lceil 4 C \rceil + 5)$ in Theorem 1), there exists a $c(\delta / n)^C$-biased distribution $D_n$ on $\{0, 1\}^n$ (indeed, with $\mathrm{bias}(D_n) < \frac{c}{2}(\delta/n)^C$) and a read-once DNF $f_n : \{0, 1\}^n \to \{0, 1\}$ such that $|\mathbb{E}_{D_n \oplus D_n}[f_n] - \mathbb{E}_{U_n}[f_n]| > \delta$. (Moreover, for infinitely many $n = w 2^w$, every variable appears **exactly once** in $f_n$.)

---

## 2. Construction of the Distribution $D$

Fix $w \ge 4$, $q = 2^w$, $n = q w$, and $d \ge 16$ satisfying $(\star)$. Fix an enumeration $\mathbb{F}_q = \{\alpha_1, \dots, \alpha_q\}$ and an $\mathbb{F}_2$-linear bijection $\mathbb{F}_q \cong \{0, 1\}^w$. Let
$$\mathrm{RS}(q, d) := \Bigl\{\bigl(P(\alpha_1), \dots, P(\alpha_q)\bigr) : P \in \mathbb{F}_q[t],\; \deg(P) < d\Bigr\} \subseteq \mathbb{F}_q^q$$
be the Reed–Solomon code of length $q$ and dimension $d$ over $\mathbb{F}_q$ (with $|\mathrm{RS}(q, d)| = q^d$, and notice $d < q$ by $(\star)$).

For any $q$-tuple of bijections $\pi = (\pi_1, \dots, \pi_q) \in \mathrm{Sym}(\mathbb{F}_q)^q$, define the probability distribution $D_\pi$ on $(\{0, 1\}^w)^q = \{0, 1\}^n$ as the uniform distribution over the $q^d$-element set
$$A_\pi := \Bigl\{\bigl(\pi_1(P(\alpha_1)), \dots, \pi_q(P(\alpha_q))\bigr) : P \in \mathrm{RS}(q, d)\Bigr\}.$$
(The map $P \mapsto (\pi_1(P(\alpha_1)), \dots, \pi_q(P(\alpha_q)))$ is injective because $d \le q$ and each $\pi_i$ is a bijection.)

Set
$$\kappa := \frac{1}{4 (d + 1)!}, \qquad \eta := \frac{\kappa}{w} = \frac{1}{4 w (d + 1)!} \in \Bigl(0, \frac{1}{2}\Bigr),$$
and let $N_{1 - \eta}$ be the product distribution on $\{0, 1\}^n$ whose coordinates are independent $\mathrm{Bernoulli}(\eta / 2)$ random variables. Define
$$D := D_\pi \oplus N_{1 - \eta},$$
the convolution (independent bitwise XOR) of $D_\pi$ and $N_{1 - \eta}$. For every $S \subseteq [n]$, each bit of $N_{1 - \eta}$ has expectation $\mathbb{E}[(-1)^{e_j}] = (1 - \eta/2) - \eta/2 = 1 - \eta$, hence
$$\widehat{D}(S) = \widehat{D_\pi}(S) \cdot \widehat{N_{1 - \eta}}(S) = \widehat{D_\pi}(S) \cdot (1 - \eta)^{|S|}. \tag{1}$$

---

## 3. Error Lower Bound on $f_n = \mathrm{OR}_q(\mathrm{NOR}_w)$ (Valid for Every Choice of Bijections $\pi$)

We first show that $D_\pi \oplus D_\pi$ fails to fool $f_n$ regardless of the bijections $\pi_1, \dots, \pi_q$, because the block-level collision predicate $(x \oplus y)_i = 0^w$ is invariant under coordinatewise bijections, and then show that adding the tiny noise $N_{1 - \eta}$ perturbs the acceptance probability by at most $2 \kappa$.

### Lemma 1 (Exact No-Root Probability of $\mathrm{RS}(q, d)$ and Error of $D_\pi \oplus D_\pi$)
For every $\pi = (\pi_1, \dots, \pi_q) \in \mathrm{Sym}(\mathbb{F}_q)^q$,
$$\Pr_{x, y \sim D_\pi}\bigl[f_n(x \oplus y) = 0\bigr] = \sum_{r = 0}^{d} (-1)^r \binom{q}{r} q^{-r} + (-1)^{d + 1} \binom{q - 1}{d} q^{-d}. \tag{2}$$
Moreover, if $d \ge 4$ and $q \ge 2 d (d + 1)$, then
$$\bigl|\Delta_0\bigr| := \Bigl|\Pr_{x, y \sim D_\pi}\bigl[f_n(x \oplus y) = 0\bigr] - \Pr_{u \sim U_n}\bigl[f_n(u) = 0\bigr]\Bigr| > \frac{11}{4 (d + 1)!}. \tag{3}$$

*Proof.* Sample $x = (\pi_i(P(\alpha_i)))_{i=1}^q$ and $y = (\pi_i(Q(\alpha_i)))_{i=1}^q$ independently from $D_\pi$, where $P, Q$ are independent uniform polynomials in $\mathbb{F}_q[t]$ of degree $< d$. Because each $\pi_i$ is a bijection,
$$f_n(x \oplus y) = 0 \iff \forall i \in [q],\; \pi_i(P(\alpha_i)) \oplus \pi_i(Q(\alpha_i)) \neq 0^w \iff \forall i \in [q],\; \pi_i(P(\alpha_i)) \neq \pi_i(Q(\alpha_i)) \iff \forall i \in [q],\; (P - Q)(\alpha_i) \neq 0.$$
Since $P - Q$ is uniformly distributed over $\{R \in \mathbb{F}_q[t] : \deg(R) < d\}$, let $E_i := \{R(\alpha_i) = 0\}$ for $i \in [q]$. By inclusion–exclusion,
$$\Pr\bigl[f_n(x \oplus y) = 0\bigr] = \Pr\Bigl[\bigcap_{i=1}^q E_i^c\Bigr] = \sum_{r = 0}^{q} (-1)^r \sum_{\substack{I \subseteq [q] \\ |I| = r}} \Pr\Bigl[\bigcap_{i \in I} E_i\Bigr].$$
For any $I \subseteq [q]$ of size $r$:
- If $0 \le r \le d$, Lagrange interpolation shows that the evaluation map $R \mapsto (R(\alpha_i))_{i \in I}$ is a surjection from $\mathbb{F}_q^d$ onto $\mathbb{F}_q^r$ with fibers of equal size $q^{d - r}$, so $\Pr[\bigcap_{i \in I} E_i] = q^{-r}$.
- If $d + 1 \le r \le q$, the only polynomial of degree $< d$ vanishing on $r \ge d + 1$ distinct points is the zero polynomial $R \equiv 0$, so $\Pr[\bigcap_{i \in I} E_i] = q^{-d}$.

Using Pascal's identity $\binom{q}{r} = \binom{q - 1}{r - 1} + \binom{q - 1}{r}$ (with $\binom{q-1}{q} = 0$), the tail sum telescopes:
$$\sum_{r = d + 1}^{q} (-1)^r \binom{q}{r} = \sum_{r = d + 1}^{q} (-1)^r \binom{q - 1}{r - 1} + \sum_{r = d + 1}^{q} (-1)^r \binom{q - 1}{r} = (-1)^{d + 1} \binom{q - 1}{d}.$$
Substituting this into the inclusion–exclusion formula establishes (2).

For the uniform distribution $U_n$, $\Pr_{U_n}[f_n(u) = 0] = (1 - q^{-1})^q = \sum_{r = 0}^{q} (-1)^r \binom{q}{r} q^{-r}$. Subtracting from (2) cancels all terms $0 \le r \le d$, leaving
$$(-1)^{d + 1} \Delta_0 = \binom{q - 1}{d} q^{-d} - \sum_{j = 0}^{q - d - 1} (-1)^j a_j, \qquad a_j := \binom{q}{d + 1 + j} q^{-(d + 1 + j)}.$$
For every $0 \le j \le q - d - 2$,
$$\frac{a_{j + 1}}{a_j} = \frac{q - (d + 1 + j)}{(d + 2 + j) \, q} < \frac{1}{d + 2 + j} < 1,$$
so $(a_j)_{j=0}^{q-d-1}$ is strictly positive and strictly decreasing (and $q - d - 1 \ge 2d(d+1) - d - 1 \ge 1$). Peeling off $a_0$ and grouping consecutive subtracted pairs $(a_{2t+1} - a_{2t+2}) > 0$ (with $a_{q-d} := 0$ when $q - d - 1$ is odd) gives
$$\sum_{j = 0}^{q - d - 1} (-1)^j a_j = a_0 - \sum_{t = 0}^{\lfloor (q - d - 2)/2 \rfloor} (a_{2t+1} - a_{2t+2}) < a_0 = \binom{q}{d + 1} q^{-(d + 1)} < \frac{1}{(d + 1)!}.$$
On the other hand, by the elementary product inequality $\prod_{j = 1}^{d} (1 - x_j) \ge 1 - \sum_{j = 1}^{d} x_j$ (valid for all $x_j \in [0, 1]$ by induction on $d$),
$$\binom{q - 1}{d} q^{-d} = \frac{1}{d!} \prod_{j = 1}^{d} \Bigl(1 - \frac{j}{q}\Bigr) \ge \frac{1}{d!} \Bigl(1 - \frac{d(d + 1)}{2 q}\Bigr) \ge \frac{3}{4 \, d!}$$
whenever $q \ge 2 d(d + 1)$. Combining these bounds for $d \ge 4$ yields
$$(-1)^{d + 1} \Delta_0 > \frac{3}{4 \, d!} - \frac{1}{(d + 1)!} = \frac{3 d - 1}{4 (d + 1)!} \ge \frac{11}{4 (d + 1)!}. \qquad \square$$

### Lemma 2 (Noise Perturbation Bound)
For $d \ge 1$ and $D = D_\pi \oplus N_{1 - \eta}$ with $\kappa = \frac{1}{4(d+1)!}$ and $\eta = \kappa / w$, we have for every $\pi \in \mathrm{Sym}(\mathbb{F}_q)^q$:
$$\Bigl|\mathbb{E}_{x, y \sim D}[f_n(x \oplus y)] - \mathbb{E}_{x, y \sim D_\pi}[f_n(x \oplus y)]\Bigr| \le 2 \kappa = \frac{2}{4 (d + 1)!}. \tag{4}$$
Consequently, whenever $d \ge 4$ and $q \ge 2 d (d + 1)$,
$$\Bigl|\mathbb{E}_{x, y \sim D}[f_n(x \oplus y)] - \mathbb{E}_{u \sim U_n}[f_n(u)]\Bigr| > \frac{9}{4 (d + 1)!} > \frac{2}{(d + 1)!}. \tag{5}$$

*Proof.* Write $x \oplus y \sim D \oplus D$ as $z \oplus e$, where $z = x' \oplus y'$ with independent $x', y' \sim D_\pi$ and $e = e^{(1)} \oplus e^{(2)}$ with independent $e^{(1)}, e^{(2)} \sim N_{1 - \eta}$ (independent of $z$). Each bit of $e$ is independently $\mathrm{Bernoulli}(\eta')$ with
$$\eta' := 2 \cdot \frac{\eta}{2}\Bigl(1 - \frac{\eta}{2}\Bigr) = \eta - \frac{\eta^2}{2} < \eta = \frac{\kappa}{w}.$$
Thus for each block $i \in [q]$ of $w$ bits, by the union bound over the $w$ bits,
$$\Pr[e_i \neq 0^w] \le w \eta' < w \eta = \kappa.$$
Since $d \ge 1$ and $\pi_i$ is a bijection, the $i$-th block $x'_i$ of $D_\pi$ is uniform on $\{0, 1\}^w$, so $z_i = x'_i \oplus y'_i$ is uniform on $\{0, 1\}^w$ and independent of $e_i$.

Now $f_n(z \oplus e) \neq f_n(z)$ implies that at least one of the following two events holds:
- $E_1$: $f_n(z) = 1$ and $f_n(z \oplus e) = 0$. Then there exists $i \in [q]$ with $z_i = 0^w$ and $e_i \neq 0^w$. By independence of $z_i$ and $e_i$, $\Pr[z_i = 0^w \land e_i \neq 0^w] = q^{-1} \Pr[e_i \neq 0^w] < \kappa / q$. By the union bound over $i \in [q]$, $\Pr[E_1] < q \cdot (\kappa / q) = \kappa$.
- $E_2$: $f_n(z) = 0$ and $f_n(z \oplus e) = 1$. Then there exists $i \in [q]$ with $z_i \neq 0^w$ and $z_i \oplus e_i = 0^w$, i.e., $z_i = e_i$ and $e_i \neq 0^w$. Conditioning on $e_i$, $\Pr[z_i = e_i \land e_i \neq 0^w] = \sum_{u \neq 0^w} \Pr[e_i = u] \Pr[z_i = u] = q^{-1} \Pr[e_i \neq 0^w] < \kappa / q$. By the union bound over $i \in [q]$, $\Pr[E_2] < q \cdot (\kappa / q) = \kappa$.

Hence $|\mathbb{E}[f_n(z \oplus e)] - \mathbb{E}[f_n(z)]| \le \Pr[f_n(z \oplus e) \neq f_n(z)] \le \Pr[E_1] + \Pr[E_2] < 2 \kappa$. Since $f_n \in \{0, 1\}$, we have $|\mathbb{E}_{D_\pi \oplus D_\pi}[f_n] - \mathbb{E}_{U_n}[f_n]| = |\Delta_0|$, so combining (3) and (4) via the triangle inequality gives (5). $\square$

---

## 4. Bias Upper Bound via Probabilistic Choice of Bijections $\pi$

Identify each subset $S \subseteq [n]$ with its block decomposition $S = (S_1, \dots, S_q) \in (\{0, 1\}^w)^q$. Define its **block-support** $R(S) := \{i \in [q] : S_i \neq 0^w\}$ and **block-weight** $r(S) := |R(S)| \in \{0, 1, \dots, q\}$. Set
$$r_0 := 4 d (d + 1)! \, w^2.$$
Notice that hypothesis $(\star)$ reads $2 r_0 \le 2^{w / 4} = q^{1/4}$, which in particular implies $r_0 < q$ and $q \ge (8 d (d + 1)! w^2)^4 \ge 2 d(d + 1)$ (so Lemmas 1 and 2 apply).

We bound $|\widehat{D}(S)|$ across three ranges of $r = r(S) \ge 1$.

### Range 1 ($1 \le r \le d$): Exact Zero Bias
For any $\pi \in \mathrm{Sym}(\mathbb{F}_q)^q$ and any $S$ with $1 \le r(S) \le d$, extend $R(S)$ to a subset $R_0 \subseteq [q]$ of size $d$. By Lagrange interpolation on $R_0$, the projection $(P(\alpha_i))_{i \in R_0}$ is uniform on $\mathbb{F}_q^{R_0}$, and since each $\pi_i$ is a bijection, $(\pi_i(P(\alpha_i)))_{i \in R(S)}$ is uniform on $(\{0, 1\}^w)^{R(S)}$. Because $S \neq 0$, $\widehat{D_\pi}(S) = 0$, and thus $\widehat{D}(S) = 0$ by (1).

### Range 3 ($r > r_0$): Exponential Noise Damping
For any $\pi \in \mathrm{Sym}(\mathbb{F}_q)^q$ and any $S$ with $r(S) > r_0$, we have $|S| \ge r(S) > r_0 = 4 d (d + 1)! \, w^2$, so
$$\eta |S| > \frac{1}{4 w (d + 1)!} \cdot 4 d (d + 1)! \, w^2 = d w.$$
Since $|\widehat{D_\pi}(S)| \le 1$, $1 - \eta \le e^{-\eta}$, and $e > 2$, identity (1) gives
$$\bigl|\widehat{D}(S)\bigr| \le (1 - \eta)^{|S|} \le e^{-\eta |S|} < e^{-d w} < 2^{-d w} = q^{-d} < q^{-d / 4}. \tag{6}$$

### Range 2 ($d + 1 \le r \le r_0$): Rademacher Moment Bound and Conditioning

We need two elementary lemmas.

### Lemma 3 (Central Binomial Lower Bound)
For every even integer $q \ge 2$,
$$\binom{q}{q / 2} 2^{-q} \ge \frac{1}{q}. \tag{7}$$

*Proof.* For $q = 2$, $\binom{2}{1} 2^{-2} = \frac{1}{2} = \frac{1}{q}$. For even $q \ge 4$, $\binom{q}{0} + \binom{q}{q} = 2 < \binom{q}{q/2}$ and $\binom{q}{j} \le \binom{q}{q/2}$ for every $1 \le j \le q - 1$, so
$$2^q = \Bigl(\binom{q}{0} + \binom{q}{q}\Bigr) + \sum_{j = 1}^{q - 1} \binom{q}{j} < \binom{q}{q / 2} + (q - 1) \binom{q}{q / 2} = q \binom{q}{q / 2}. \qquad \square$$

### Lemma 4 (Even-Moment Bound for Independent Rademacher Functions on $\mathrm{RS}(q, d)$)
Let $R \subseteq [q]$ have size $r \ge d$, and let $(\tilde{h}_i(u))_{i \in R,\, u \in \mathbb{F}_q}$ be mutually independent uniform $\{-1, +1\}$-valued random variables. Define
$$X_R(\tilde{h}) := \frac{1}{q^d} \sum_{P \in \mathrm{RS}(q, d)} \prod_{i \in R} \tilde{h}_i\bigl(P(\alpha_i)\bigr).$$
Then for every integer $p \ge 1$,
$$\mathbb{E}_{\tilde{h}}\!\left[X_R(\tilde{h})^{2p}\right] \le \left(\frac{(2p - 1)!!}{q^p}\right)^d \le \left(\frac{2p}{q}\right)^{p d}, \tag{8}$$
where $(2p - 1)!! := \prod_{j = 1}^{p} (2j - 1)$.

*Proof.* Expanding the $2p$-th power and using linearity of expectation together with the mutual independence of $(\tilde{h}_i)_{i \in R}$,
$$\mathbb{E}_{\tilde{h}}\!\left[X_R(\tilde{h})^{2p}\right] = \frac{1}{q^{2 p d}} \sum_{P_1, \dots, P_{2p} \in \mathrm{RS}(q, d)} \prod_{i \in R} \mathbb{E}_{\tilde{h}_i}\!\left[\prod_{t = 1}^{2p} \tilde{h}_i\bigl(P_t(\alpha_i)\bigr)\right].$$
For each fixed $i \in R$ and tuple $(P_1, \dots, P_{2p})$, writing $m_i(u) := |\{t \in [2p] : P_t(\alpha_i) = u\}|$, the independence of $(\tilde{h}_i(u))_{u \in \mathbb{F}_q}$ gives
$$\mathbb{E}_{\tilde{h}_i}\!\left[\prod_{t = 1}^{2p} \tilde{h}_i\bigl(P_t(\alpha_i)\bigr)\right] = \prod_{u \in \mathbb{F}_q} \mathbb{E}\bigl[\tilde{h}_i(u)^{m_i(u)}\bigr] = \mathbf{1}\bigl[\forall u \in \mathbb{F}_q,\; m_i(u) \text{ is even}\bigr] \in \{0, 1\}.$$
Fix any subset $R_0 \subseteq R$ of size $|R_0| = d$. Because every factor in $\prod_{i \in R}$ lies in $\{0, 1\}$, dropping the factors $i \in R \setminus R_0$ can only increase each term:
$$\mathbb{E}_{\tilde{h}}\!\left[X_R(\tilde{h})^{2p}\right] \le \frac{1}{q^{2 p d}} \sum_{P_1, \dots, P_{2p} \in \mathrm{RS}(q, d)} \prod_{i \in R_0} \mathbf{1}\bigl[\forall u \in \mathbb{F}_q,\; m_i(u) \text{ is even}\bigr].$$
By Lagrange interpolation on the $d$ distinct points $\{\alpha_i : i \in R_0\}$, the map $P \mapsto (P(\alpha_i))_{i \in R_0}$ is a bijection $\mathrm{RS}(q, d) \xrightarrow{\sim} \mathbb{F}_q^{R_0}$. Hence the sum factors completely over the $d$ coordinates $i \in R_0$:
$$\mathbb{E}_{\tilde{h}}\!\left[X_R(\tilde{h})^{2p}\right] \le \left(\frac{N(2p, q)}{q^{2p}}\right)^d,$$
where $N(2p, q)$ is the number of tuples $(u_1, \dots, u_{2p}) \in \mathbb{F}_q^{2p}$ in which every element $v \in \mathbb{F}_q$ appears an even number of times. For every such tuple, pairing up the occurrences of each distinct value $v$ yields a perfect matching $M$ on $\{1, \dots, 2p\}$ such that $u_a = u_b$ for all $\{a, b\} \in M$. Since there are $(2p - 1)!!$ perfect matchings on $\{1, \dots, 2p\}$, and each matching allows $q^p$ choices of values on its $p$ pairs, we obtain $N(2p, q) \le (2p - 1)!! \, q^p$. Therefore
$$\frac{N(2p, q)}{q^{2p}} \le \frac{(2p - 1)!!}{q^p} \le \left(\frac{2p}{q}\right)^p,$$
and raising to the $d$-th power yields (8). $\square$

### Proof of Theorem 1 (Completing Range 2)
Draw $\pi_1, \dots, \pi_q \in \mathrm{Sym}(\mathbb{F}_q)$ independently and uniformly at random. Fix a character $S = (S_1, \dots, S_q)$ with block-support $R = R(S)$ of size $r \in [d + 1, r_0]$. For each $i \in R$, define the random function $h_i : \mathbb{F}_q \to \{-1, +1\}$ by
$$h_i(u) := (-1)^{\langle S_i, \pi_i(u) \rangle}.$$
Because $S_i \in \{0, 1\}^w \setminus \{0^w\}$, the map $v \mapsto (-1)^{\langle S_i, v \rangle}$ takes $+1$ on exactly $q / 2$ elements of $\mathbb{F}_q$ and $-1$ on the remaining $q / 2$ elements. As $\pi_i$ is uniform on $\mathrm{Sym}(\mathbb{F}_q)$, every balanced function $h : \mathbb{F}_q \to \{-1, +1\}$ (having $\sum_{u \in \mathbb{F}_q} h(u) = 0$) has exactly $((q/2)!)^2$ preimages $\pi_i$. Thus $(h_i)_{i \in R}$ are mutually independent uniform balanced functions on $\mathbb{F}_q$, and
$$\widehat{D_\pi}(S) = \frac{1}{q^d} \sum_{P \in \mathrm{RS}(q, d)} \prod_{i \in R} h_i\bigl(P(\alpha_i)\bigr) = X_R(h).$$

Let $(\tilde{h}_i)_{i \in R}$ be independent uniform $\{-1, +1\}$-valued functions on $\mathbb{F}_q$ as in Lemma 4, and let $B_R := \{\forall i \in R,\; \sum_{u \in \mathbb{F}_q} \tilde{h}_i(u) = 0\}$. Conditioned on $B_R$, the joint distribution of $(\tilde{h}_i)_{i \in R}$ is identical to that of $(h_i)_{i \in R}$. By Lemma 3,
$$\Pr[B_R] = \left(\binom{q}{q / 2} 2^{-q}\right)^r \ge q^{-r}.$$
Applying Markov's inequality to $X_R(\tilde{h})^{2r}$ (setting $p := r$ in Lemma 4) at threshold $\varepsilon_2 := q^{-d/4}$:
$$\begin{aligned}
\Pr_{\pi}\Bigl[\bigl|\widehat{D_\pi}(S)\bigr| \ge q^{-d/4}\Bigr]
&= \Pr_{\tilde{h}}\Bigl[\bigl|X_R(\tilde{h})\bigr| \ge q^{-d/4} \;\Big|\; B_R\Bigr] \\
&\le \frac{\Pr_{\tilde{h}}\bigl[X_R(\tilde{h})^{2r} \ge q^{-r d / 2}\bigr]}{\Pr[B_R]} \\
&\le q^r \cdot \frac{(2r / q)^{r d}}{q^{-r d / 2}}
= \left(\frac{q \cdot (2r)^d}{q^{d / 2}}\right)^r.
\end{aligned}$$

For each $r \in [d + 1, r_0]$, the number of characters $S \in (\{0, 1\}^w)^q$ with $r(S) = r$ is $\binom{q}{r} (q - 1)^r < q^{2 r}$. By hypothesis $(\star)$, we have $2 r \le 2 r_0 \le q^{1/4}$ and $d \ge 16$, so $(2r)^d \le q^{d/4}$ and $3 - d/4 \le -1$. Applying the union bound over all $r \in [d + 1, r_0]$ and all characters $S$ with $r(S) = r$:
$$\begin{aligned}
\Pr_{\pi}\Bigl[\exists S \text{ with } d + 1 \le r(S) \le r_0 :\; \bigl|\widehat{D_\pi}(S)\bigr| \ge q^{-d/4}\Bigr]
&\le \sum_{r = d + 1}^{r_0} q^{2 r} \left(\frac{q \cdot (2r)^d}{q^{d/2}}\right)^r \\
&\le \sum_{r = d + 1}^{r_0} \left(\frac{q^3 \cdot q^{d/4}}{q^{d/2}}\right)^r
= \sum_{r = d + 1}^{r_0} q^{(3 - d/4) r} \\
&\le \sum_{r = d + 1}^{r_0} q^{-r} < \frac{q^{-(d + 1)}}{1 - q^{-1}} \le 2 q^{-(d + 1)} < 1.
\end{aligned}$$
Hence there exists a deterministic choice of bijections $\pi = (\pi_1, \dots, \pi_q) \in \mathrm{Sym}(\mathbb{F}_q)^q$ such that $|\widehat{D_\pi}(S)| < q^{-d/4}$ for every $S$ with $d + 1 \le r(S) \le r_0$. Combining this with Range 1 ($\widehat{D}(S) = 0$ for $1 \le r(S) \le d$), identity (1) ($|\widehat{D}(S)| \le |\widehat{D_\pi}(S)|$), and Range 3 (6) ($|\widehat{D}(S)| < q^{-d/4}$ for $r(S) > r_0$), the distribution $D = D_\pi \oplus N_{1 - \eta}$ satisfies $|\widehat{D}(S)| \le q^{-d/4}$ for all nonempty $S \subseteq [n]$. Together with Lemma 2 (5), this proves Theorem 1. $\square$

---

## 5. Proof of Corollary 2

We first record one elementary integer inequality used in both Parts 1 and 2:
> **Claim.** For every integer $w \ge 1056$, $8 w^4 < 2^{w / 12}$ (equivalently, $2^{36} w^{48} < 2^w$).

*Proof of Claim.* For $w = 1056$, we have $w < 2^{11}$, hence $2^{36} w^{48} < 2^{36 + 11 \cdot 48} = 2^{564} < 2^{1056}$. For any integer $w \ge 1056$, Bernoulli's inequality gives
$$\Bigl(1 + \frac{1}{w}\Bigr)^{-48} = \Bigl(1 - \frac{1}{w + 1}\Bigr)^{48} \ge 1 - \frac{48}{w + 1} = \frac{w - 47}{w + 1} > \frac{1}{2}$$
(since $2(w - 47) = 2w - 94 > w + 1$ for $w \ge 1056$). Taking reciprocals yields $(1 + 1/w)^{48} < 2$, so $2^{36} (w + 1)^{48} < 2 \cdot 2^{36} w^{48} < 2^{w + 1}$ by induction on $w$. Taking $12$-th roots gives $8 w^4 < 2^{w / 12}$. $\square$

### Part 1 (Full $\delta$-Tradeoff Matching `DETT10` for All $n \ge 1056 \cdot 2^{1056}$ and $\delta \in [n^{-1/6}, 1/17!]$)
Fix an integer $n \ge 1056 \cdot 2^{1056}$. Let $w \ge 1056$ be the largest integer with $w 2^w \le n$, and set $q := 2^w$. Then
$$w 2^w \le n < (w + 1) 2^{w + 1} \le 4 w 2^w < 2^{2w}$$
(since $w + 1 \le 2 w$ and $4 w < 2^w$ for $w \ge 1056$). Note that $n^{1/6} \ge (1056 \cdot 2^{1056})^{1/6} > 2^{176} > 2^{49} > 17!$, so $[n^{-1/6}, 1/17!]$ is nonempty.

Given any $\delta \in [n^{-1/6}, 1/17!]$, the half-open intervals $\bigl(\frac{1}{(d+2)!}, \frac{1}{(d+1)!}\bigr]$ for $d = 16, 17, \dots$ partition $(0, 1/17!]$, so there is a unique integer $d \ge 16$ such that
$$\frac{1}{(d + 2)!} < \delta \le \frac{1}{(d + 1)!}.$$
We verify hypothesis $(\star)$ for $(w, d)$:
1. $(d + 1)! \le 1 / \delta \le n^{1/6} < (4 w)^{1/6} 2^{w / 6}$.
2. $d < w$: since $d \ge 16$, we have $2^d < (d + 1)!$ (as $2^{16} < 17!$ and multiplying by $k + 2 > 2$ preserves it), while $(d + 1)! \le n^{1/6} < (2^{2w})^{1/6} = 2^{w / 3} < 2^w$; hence $d < w$.
3. Since $4 w < w^6$ for $w \ge 2$, we have $(4 w)^{1/6} < w$, and the Claim yields
   $$8 d (d + 1)! \, w^2 < 8 w \cdot (4 w)^{1/6} 2^{w / 6} \cdot w^2 < 8 w^4 \cdot 2^{w / 6} < 2^{w / 12} \cdot 2^{w / 6} = 2^{w / 4},$$
   verifying $(\star)$.

Applying Theorem 1 at $(w, d)$ yields a distribution $D$ on $\{0, 1\}^{qw}$ and read-once DNF $f_{qw} = \mathrm{OR}_q(\mathrm{NOR}_w)$. Pad with $n - qw$ independent uniform dummy bits: define $D_n := D \times U_{n - qw}$ and let $f_n : \{0, 1\}^n \to \{0, 1\}$ evaluate $f_{qw}$ on the first $qw$ coordinates (ignoring the remaining $n - qw$ variables; this is a read-once DNF on $n$ variables). Any character $S \subseteq [n]$ meeting a dummy coordinate has $\widehat{D_n}(S) = 0$, while any nonempty $S \subseteq [qw]$ has $|\widehat{D_n}(S)| = |\widehat{D}(S)| \le q^{-d/4} = 2^{-wd/4}$. Because $n < 2^{2w}$, we have $2^{-w} < n^{-1/2}$, and hence
$$\mathrm{bias}(D_n) \le 2^{-w d / 4} < n^{-d / 8}.$$
Write $M := \log_2(1 / \delta)$. Since $\delta \le 1 / 17!$ and $17! > 2^{48}$, we have $M > 48 > 2$. Moreover, $(d + 2)^{d + 2} > (d + 2)! > 1 / \delta = 2^M$, so $(d + 2) \log_2(d + 2) > M$. Whether $d + 2 \ge M$ (so $d + 2 \ge M > M / \log_2 M$) or $d + 2 < M$ (so $(d + 2) \log_2 M > (d + 2) \log_2(d + 2) > M$), we always have $d + 2 > M / \log_2 M$. Since $d \ge 16$, $d \ge \frac{8}{9}(d + 2) > \frac{8}{9} \frac{M}{\log_2 M}$, giving
$$\mathrm{bias}(D_n) < n^{-d / 8} < n^{-\frac{1}{9} \cdot \frac{\log_2(1/\delta)}{\log_2 \log_2(1/\delta)}}.$$
Finally, since $D_n \oplus D_n = (D \oplus D) \times U_{n - qw}$ and $\delta \le \frac{1}{(d+1)!}$, Theorem 1 gives
$$\Bigl|\mathbb{E}_{D_n \oplus D_n}[f_n] - \mathbb{E}_{U_n}[f_n]\Bigr| = \Bigl|\mathbb{E}_{D \oplus D}[f_{qw}] - \mathbb{E}_{U_{qw}}[f_{qw}]\Bigr| > \frac{2}{(d + 1)!} \ge 2 \delta > \delta.$$

### Part 2 (Explicit Polynomial-Error Schedule and All Integers $n \ge 1056 \cdot 2^{1056}$)
First, taking $\delta := n^{-1/6}$ in Part 1 immediately gives $M = \frac{1}{6} \log_2 n$ with $\log_2 M = \log_2(\frac{1}{6}\log_2 n) < \log_2\log_2 n$, hence for **every** integer $n \ge 1056 \cdot 2^{1056}$,
$$\mathrm{bias}(D_n) < n^{-\frac{\log_2 n}{54 \log_2 \log_2 n}} \qquad \text{and} \qquad \Bigl|\mathbb{E}_{D_n \oplus D_n}[f_n] - \mathbb{E}_{U_n}[f_n]\Bigr| > 2 n^{-1/6} > n^{-1/6} > \frac{1}{n}.$$

Second, for $n = q w = w 2^w$ ($w \ge 1056$, where every variable of $f_{qw} = \mathrm{OR}_q(\mathrm{NOR}_w)$ appears **exactly once**), one also has the explicit closed-form choice $L := \lfloor \log_2 w \rfloor + 1$ (so $2^{L - 1} \le w < 2^L$) and $d := \lfloor w / (6 L) \rfloor$:
1. **$d \ge 16$:** For $1056 \le w \le 2047$, $L = 11$ and $w / (6 L) \ge 1056 / 66 = 16$, so $d \ge 16$. For $w \ge 2048$, $L \ge 12$ and $2^{L - 1} / (6 L)$ is strictly increasing in $L \ge 2$ (as $\frac{2^L / (6(L+1))}{2^{L-1}/(6L)} = \frac{2L}{L+1} > 1$), hence $w / (6 L) \ge 2^{11} / 72 = 256 / 9 > 28$, so $d \ge 28 \ge 16$.
2. **Condition $(\star)$:** Since $w \ge 1056$, $d + 1 \le \frac{w}{6 L} + 1 < w < 2^L$, so $(d + 1)! = 1 \cdot \prod_{j=2}^{d+1} j \le (d + 1)^d < 2^{L d} \le 2^{w / 6}$. Together with $d < w$ and the Claim ($8 w^4 < 2^{w / 12}$),
   $$8 d (d + 1)! \, w^2 < 8 w^3 \cdot 2^{w / 6} < 8 w^4 \cdot 2^{w / 6} < 2^{w / 12} \cdot 2^{w / 6} = 2^{w / 4}.$$
3. **Error and bias bounds:** Since $(d + 1)! < 2^{w / 6}$ and $2^{w / 6} < (w 2^w)^{1/6} = (q w)^{1/6}$, Theorem 1 gives $|\mathbb{E}_{D \oplus D}[f_{qw}] - \mathbb{E}_{U_{qw}}[f_{qw}]| > \frac{2}{(d + 1)!} > 2 \cdot 2^{-w / 6} > 2 (q w)^{-1/6} > (q w)^{-1/6}$. Meanwhile, $d \ge \frac{w}{6 L} - 1 \ge \frac{15}{16} \cdot \frac{w}{6 L} = \frac{5 w}{32 L}$ (as $\frac{w}{6 L} \ge 16$), so $\mathrm{bias}(D) \le q^{-d / 4} = 2^{-w d / 4} \le 2^{-\frac{5 w^2}{128 L}} = (q w)^{-\Omega(\log(q w) / \log\log(q w))}$.

### Part 3 (Refutation of Lee–Viola's Question for All $C > 0, c > 0$)
Fix any $C > 0$ and $c > 0$.
- **At polynomial error $\delta = 1/n$ (or $\delta = n^{-1/6}$):** From Part 2, for every integer $n \ge 1056 \cdot 2^{1056}$, $|\mathbb{E}_{D_n \oplus D_n}[f_n] - \mathbb{E}_{U_n}[f_n]| > n^{-1/6} > 1/n = \delta$, whereas $\mathrm{bias}(D_n) < n^{-\frac{\log_2 n}{54 \log_2 \log_2 n}}$. Since $\frac{\log_2 n}{54 \log_2 \log_2 n} \to \infty$ as $n \to \infty$, we have $\mathrm{bias}(D_n) < \frac{c}{2} n^{-2C} = \frac{c}{2} (\delta / n)^C$ for all sufficiently large $n$. (And for all $n = w 2^w$ with $w$ sufficiently large, $f_n = f_{qw}$ uses every variable **exactly once**.)
- **At constant error $\delta = \delta(C)$:** Fix the constant integer $d := \max(16, \lceil 4 C \rceil + 5)$ and constant $\delta := \frac{1}{(d + 1)!} \in (0, 1/2)$. For all sufficiently large integers $n$, let $w$ be the largest integer with $w 2^w \le n$ (so $n < 4 w 2^w$). For all sufficiently large $n$ (hence sufficiently large $w$), condition $(\star)$ holds (as $8 d (d + 1)! w^2$ is polynomial in $w$ while $2^{w / 4}$ is exponential), and since $d \ge 4 C + 5$,
  $$q^{-d / 4} \le q^{-(C + 5/4)} = 2^{-w C} \cdot 2^{-5 w / 4} < \frac{c}{2} \Bigl(\frac{\delta}{4 w}\Bigr)^C \cdot 2^{-w C} = \frac{c}{2} \Bigl(\frac{\delta}{4 w 2^w}\Bigr)^C < \frac{c}{2} \Bigl(\frac{\delta}{n}\Bigr)^C.$$
  By Theorem 1 (and padding $D_n := D \times U_{n - qw}$), $D_n$ is $c(\delta / n)^C$-biased (even under the factor-of-$2$ alternative bias convention) while $|\mathbb{E}_{D_n \oplus D_n}[f_n] - \mathbb{E}_{U_n}[f_n]| > \frac{2}{(d + 1)!} = 2 \delta > \delta$. (Again, for infinitely many $n = w 2^w$, no dummy variables are needed.) $\square$

---

## 6. Verification Summary

The standalone pure-stdlib, zero-float script `verify.py` (in this target directory) independently verifies:
1. **Suite 1 (Exact RS No-Root Formula):** Exhaustive enumeration of all $q^d$ polynomials over $\mathbb{F}_q$ for $(w, d) \in \{(2,2),(2,3),(3,2),(3,3),(3,4),(4,2),(4,3)\}$, confirming Lagrange $d$-wise uniformity, the Pascal telescoping identity, and (2) as an exact rational identity.
2. **Suite 2 (Exact Alternating-Series Lower Bound):** Exact `Fraction` check of $(-1)^{d+1} \Delta_0 > \frac{3d-1}{4(d+1)!}$ (and $> \frac{11}{4(d+1)!}$ for $d \ge 4$) across $d \in \{2,3,4,6,8,12,16,20\}$ and three $q \ge 2d(d+1)$ values per $d$.
3. **Suite 3 (Exact Noise Perturbation Bound):** Exact `Fraction` evaluation of bijection invariance and $|\mathbb{E}_{D\oplus D}[f_n] - \mathbb{E}_{D_\pi \oplus D_\pi}[f_n]| < 2\kappa$ for $(w, d) \in \{(2,2),(3,2),(3,3),(4,2)\}$ (testing three random bijection tuples $\pi_1, \dots, \pi_q$ via exact $K^2$-pair sums for $K \le 64$, and exact identity $\pi$ evaluation for $K > 64$).
4. **Suite 4 (Exact $2p$-th Rademacher Moment & Balanced Conditioning):** Exact exhaustive average over all $2^{12} = 4{,}096$ Rademacher assignments $\tilde{h}$ ($q=4, d=2, r=3, p \in \{1,2,3\}$), exact even-multiplicity tuple counts on $\mathrm{RS}(4,2)^4$ ($r \in \{2,3,4\}$, including the exact $N(4,4)^2 = 40^2$ factorization at $r = d = 2$), exact 1D counts $N(2p, q) \le (2p-1)!! \, q^p$ ($q \in \{2, 4\}, p \in \{1, 2, 3\}$), and exact balanced-conditioning probability check, confirming (8) with exact rationals.
5. **Suite 5 (Central Binomial, Claim, & Corollary 2 Parameter Thresholds):** Exact integer checks of Lemma 3 (all even $q = 2..60$ and $q = 2^w$ for $w = 1..14$), the Claim $2^{36} w^{48} < 2^w$ and Corollary 2 Part 2 schedule $d(w) \ge 16$ + $(\star)$ for all $w \in [1056, 2200]$ and spot checks up to $w = 5000$, Corollary 2 Part 1 full $\delta$-tradeoff checks across $n$ and $\delta \in [n^{-1/6}, 1/17!]$, and Part 3 fixed-$d$ schedule for $C \in \{1, 2, 5, 10, 20\}$.
