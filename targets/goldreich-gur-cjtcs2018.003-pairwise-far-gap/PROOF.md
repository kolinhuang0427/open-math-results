# Proof: Separating General and Pairwise-Far Universal-LTCs

**Target:** Oded Goldreich and Tom Gur, *"Universal Locally Testable Codes"*, *Chicago Journal of Theoretical Computer Science* **2018**, Article 03, pp. 1–21 (`doi:10.4086/cjtcs.2018.003`; ECCC TR16-042), **Section 5, p. 13, "On the gap between 'pairwise far' and general families of functions"**.

## Verbatim Open Question

> **On the gap between "pairwise far" and general families of functions.** Recall that there is an additive difference of $\Omega(\log k)$ between the lower bound for general families of functions and the stronger lower bound for families of functions that are "pairwise far". We leave open the question of whether the lower bound for general families of functions can be improved to match the stronger lower bound for "pairwise far" functions, or whether there exists a universal-LTC for a family of functions, which are not "pairwise far", that matches the lower bound for general functions.

Here the two lower bounds in **Theorem 5.1** (p. 11) for any family $\mathcal{F} = \{f_i : \{0,1\}^k \to \{0,1\}\}_{i \in [M]}$ of distinct functions and any $q$-local universal-$\mathrm{LTC}_\varepsilon$ $C : \{0,1\}^k \to \{0,1\}^n$ with linear distance $\delta(C) = \Omega(1)$ and $\varepsilon < \delta(C)/2$ are:
1. **General lower bound:** $q \ge \log\log M - \log\log n - \log k - O(1)$ (logarithms base $2$, matching the proof of Theorem 5.1 on p. 12).
2. **Pairwise-far lower bound:** If $\exists \beta = \Omega(1)$ such that $\Pr_{x \in \{0,1\}^k}[f_i(x) \ne f_j(x)] > \beta$ for all $i \ne j$, then $q = \Omega(\log\log M - \log\log n)$.

(In the $q = O(1)$ regime, the introduction p. 1 writes the corresponding length lower bounds as $n = M^{1/O(k)}$ vs. $n = M^{\Omega(1)}$.)

## Summary of Result

We **refute** the first alternative (the general lower bound cannot be improved to match $\Omega(\log\log M - \log\log n)$) and construct explicit **one-sided-error, non-adaptive, $\mathcal{F}$-uniform** universal-LTCs for families $\mathcal{F}_s$ of $s$-point indicator functions that are **not pairwise far under any distribution $\mathcal{D}$ on $\{0,1\}^k$** (thus also ruling out the stronger hypothesis of Observation 2 on p. 13):

- **Regime A ($s = 1$, point functions):** $M = 2^k$, binary linear code $C : \{0,1\}^k \to \{0,1\}^{10k}$ of constant rate $1/10$ and relative distance $\delta(C) > 1/4$, and query complexity
  $$q(k, \varepsilon) = \left\lceil \frac{\ln 3}{\varepsilon} \right\rceil = O\!\left(\frac{1}{\varepsilon}\right)$$
  for every $\varepsilon \in (0, 1]$ (constant in $k$). By contrast, both the pairwise-far lower bound and Observation 1's deterministic lower bound demand $q = \Omega(\log k)$ (in fact, explicitly $q_{\mathrm{det}} \ge \log_2 k - \log_2\log_2(10k+2)$). In the constant-query length lens, $n = 10k = O(\log M)$ versus $M^{\Omega(1)} = 2^{\Omega(k)}$.
- **Regime B ($s = 2^{\lfloor \sqrt{\log_2 k} \rfloor}$, growing general lower bound):** Let $t = \lfloor \sqrt{\log_2 k} \rfloor$, $q_0 = t + 6$, $\gamma = 1/q_0$, $\eta = \gamma^2$, and $n = \lceil k q_0^4 \rceil = \Theta(k(\log k)^2)$. There exists a binary linear code $C : \{0,1\}^k \to \{0,1\}^n$ with relative distance $\delta(C) > \frac12 - \frac{1}{q_0^2} \ge \frac{17}{36}$ that is a one-sided-error, non-adaptive, $\mathcal{F}$-uniform universal-LTC for $\mathcal{F}_s$ ($M = \binom{2^k}{s}$) with query complexity
  $$q(k, \varepsilon) = \max\!\left(q_0,\; \left\lceil \frac{\ln(3 q_0^2)}{\varepsilon} \right\rceil\right)$$
  for every $\varepsilon \in (0, 1]$. For every **fixed** $\varepsilon \in (0, 1]$ and all sufficiently large $k$ (so that $\ln(3q_0^2) \le \varepsilon q_0$), this simplifies to
  $$q(k, \varepsilon) = t + 6 = \lfloor \sqrt{\log_2 k} \rfloor + 6,$$
  which is independent of $\varepsilon$ asymptotically and matches Theorem 5.1's general lower bound $\log_2\log_2 M - \log_2\log_2 n - \log_2 k - O(1) = t - \log_2\log_2 k - O(1)$ with leading constant $1$ (up to additive $\log_2\log_2 k + O(1)$, i.e., ratio $1 + o(1)$), while strictly below the pairwise-far / deterministic lower bound $\Omega(\log_2\log_2 M - \log_2\log_2 n) = \Omega(\log k)$ by a factor of $\Theta(\sqrt{\log k})$.
- **Corollary (Balanced functions + $C$ itself a one-sided-error LTC & relaxed-LDC):** Using Theorem 2.4 of [GG18] to obtain $C' : \{0,1\}^{k-1} \to \{0,1\}^m$ ($m = (k-1)^{1+\alpha}$) and setting $C(x_1, x') = (x_1^m, C'(x'))$, the family $\mathcal{G}_s = \{g_S : g_S(x) = (x_1 = 0) \vee (x \in S),\; S \subseteq \{1\}\times\{0,1\}^{k-1},\; |S|=s\}$ satisfies $\Pr_x[g_S(x) = 1] = \frac12 + \frac{s}{2^k}$, is not pairwise far under any distribution $\mathcal{D}$, makes $C$ itself a one-sided-error LTC and relaxed-LDC, and admits a one-sided-error, non-adaptive, $\mathcal{F}$-uniform universal-LTC with query complexity $O(\frac{\log s}{\varepsilon}) + \mathrm{poly}(1/\varepsilon)$ (constant in $k$ for $s=1$; $O_\varepsilon(\sqrt{\log k})$ for $s = 2^{\lfloor\sqrt{\log_2 k}\rfloor}$).

All constructions strictly respect **Observation 1** (p. 13) by using randomness to test $f_S(x)$ directly, not merely to test membership in $C$.

---

## Preliminaries and Notation

For $u, v \in \{0,1\}^n$, $\Delta(u, v) = |\{i \in [n] : u_i \ne v_i\}|$ denotes Hamming distance, $\delta(u, v) = \Delta(u, v)/n$ relative Hamming distance, and $\mathrm{wt}(u) = \Delta(u, 0^n)$. For a nonempty set $\Pi \subseteq \{0,1\}^n$, $\delta(u, \Pi) = \min_{v \in \Pi} \delta(u, v)$; $u$ is *$\varepsilon$-far* from $\Pi$ if $\delta(u, \Pi) > \varepsilon$ (note: our soundness proofs hold under the slightly stronger condition $\delta(u, \Pi) \ge \varepsilon$, hence also under $\delta(u, \Pi) > \varepsilon$). All logarithms $\log$ are base $2$; $\ln$ denotes natural logarithm.

Recall **Definition 3.1** (p. 6): $C : \{0,1\}^k \to \{0,1\}^n$ is a one-sided-error universal-LTC for $\mathcal{F} = \{f_i : \{0,1\}^k \to \{0,1\}\}_{i \in [M]}$ with query complexity $q = q(k, \varepsilon)$ if for every $i \in [M]$ and every $\varepsilon > 0$ there is a randomized algorithm $T_i$ making at most $q(k, \varepsilon)$ oracle queries to $w \in \{0,1\}^n$ such that:
1. *(Perfect completeness)* If $w \in \Pi_i := \{C(x) : f_i(x) = 1\}$, then $\Pr[T_i^w(\varepsilon) = 1] = 1$.
2. *(Soundness)* If $w$ is $\varepsilon$-far from $\Pi_i$, then $\Pr[T_i^w(\varepsilon) = 0] \ge 2/3$.

(For $\varepsilon > 1$, no string $w \in \{0,1\}^n$ is $\varepsilon$-far from a nonempty $\Pi_i$, so always accepting with $0$ queries trivially satisfies both conditions; below we assume $\varepsilon \in (0, 1]$.)

---

## Lemma 1 (Binary Linear Gilbert–Varshamov Bound)

*For every integer $k \ge 1$ and every real $\eta \in (0, 1/2)$, setting $n = \lceil k / \eta^2 \rceil$, there exists a binary linear code $C : \{0,1\}^k \to \{0,1\}^n$ with relative distance $\delta(C) > \frac12 - \eta$. Moreover, for $n = 10k$ and every $k \ge 1$, there exists a binary linear code $C : \{0,1\}^k \to \{0,1\}^{10k}$ with $\delta(C) > 1/4$.*

**Proof.** Let $d = \lfloor (\frac12 - \eta)n \rfloor + 1 > (\frac12 - \eta)n$, so $d - 1 \le (\frac12 - \eta)n$. For any $t > 0$, since $j \le d - 1 \le (\frac12 - \eta)n$ implies $e^{t((1/2 - \eta)n - j)} \ge 1$,
$$2^{-n} \sum_{j=0}^{d-1} \binom{n}{j} \le 2^{-n} \sum_{j=0}^{n} \binom{n}{j} e^{t((1/2 - \eta)n - j)} = e^{t(1/2-\eta)n} \left(\frac{1 + e^{-t}}{2}\right)^n = e^{-t\eta n} \bigl(\cosh(t/2)\bigr)^n.$$
For every integer $m \ge 0$, $(2m)! = \prod_{r=1}^m (2r-1)(2r) \ge \prod_{r=1}^m (2r) = 2^m m!$, hence
$$\cosh(t/2) = \sum_{m=0}^\infty \frac{(t/2)^{2m}}{(2m)!} \le \sum_{m=0}^\infty \frac{(t^2/8)^m}{m!} = e^{t^2/8}.$$
Setting $t = 4\eta > 0$ yields
$$2^{-n} \sum_{j=0}^{d-1} \binom{n}{j} \le e^{(-4\eta^2 + 2\eta^2)n} = e^{-2\eta^2 n}.$$

Construct vectors $v_1, \dots, v_k \in \{0,1\}^n$ inductively. At step $r \in [k]$, let $U_{r-1} = \mathrm{span}_{\mathbb{F}_2}(v_1, \dots, v_{r-1})$ (with $U_0 = \{0^n\}$), so $|U_{r-1}| \le 2^{r-1} \le 2^{k-1}$. The union of closed Hamming balls $B(u, d-1) = \{y \in \{0,1\}^n : \Delta(y, u) \le d-1\}$ over all $u \in U_{r-1}$ has cardinality at most
$$2^{k-1} \sum_{j=0}^{d-1} \binom{n}{j} \le 2^{k-1} \cdot 2^n e^{-2\eta^2 n}.$$
For $n = \lceil k / \eta^2 \rceil$, we have $2\eta^2 n \ge 2k$, and since $e^2 > 4 > 2$, $e^{-2\eta^2 n} \le e^{-2k} < 2^{-k} < 2^{-(k-1)}$.
For $\eta = 1/4$ and $n = 10k$, we have $2\eta^2 n = \frac{5}{4}k$, and since $e > 2$, $e^{-5k/4} < 2^{-5k/4} < 2^{-k} < 2^{-(k-1)}$.

In both cases the union covers strictly fewer than $2^n$ vectors, so there exists $v_r \in \{0,1\}^n$ satisfying $\Delta(v_r, u) \ge d$ for every $u \in U_{r-1}$. In particular $v_r \notin U_{r-1}$ (as $d \ge 1$), so $v_1, \dots, v_k$ are linearly independent over $\mathbb{F}_2$. Define the linear map $C(x) = \sum_{r=1}^k x_r v_r$. For any nonzero $x \in \{0,1\}^k$, letting $r = \max\{j : x_j = 1\}$, we have $C(x) = v_r + u$ with $u \in U_{r-1}$, so $\mathrm{wt}(C(x)) = \Delta(v_r, u) \ge d > (\frac12 - \eta)n$. By linearity, $\delta(C(x), C(y)) = \mathrm{wt}(C(x \oplus y))/n > \frac12 - \eta$ for all distinct $x, y \in \{0,1\}^k$. $\square$

*(Remark: for Regime A, explicit polynomial-time encodable binary linear codes of constant rate and constant relative distance also suffice in place of Lemma 1.)*

---

## Lemma 2 (Binary Johnson List-Size Bound)

*Let $C : \{0,1\}^k \to \{0,1\}^n$ be a binary code with relative distance $\delta(C) \ge \frac12 - \eta$, let $\gamma \in (0, 1/2)$ satisfy $\eta = \gamma^2$, and let $w \in \{0,1\}^n$. Then the set $S_{\mathrm{close}} := \{a \in \{0,1\}^k : \delta(w, C(a)) < \frac12 - \gamma\}$ satisfies*
$$|S_{\mathrm{close}}| < \frac{1}{2\gamma^2}.$$

**Proof.** Let $m = |S_{\mathrm{close}}|$. If $m = 0$, the claim is trivial; assume $m \ge 1$. For each $a \in S_{\mathrm{close}}$, define $v_a \in \{-1, +1\}^n$ by $v_a(i) = (-1)^{w_i \oplus C(a)_i}$. Then:
- $\sum_{i=1}^n v_a(i) = n - 2\Delta(w, C(a)) > 2\gamma n$ for every $a \in S_{\mathrm{close}}$;
- $\langle v_a, v_a \rangle = n$ for every $a \in S_{\mathrm{close}}$;
- $\langle v_a, v_b \rangle = n - 2\Delta(C(a), C(b)) \le 2\eta n$ for all distinct $a, b \in S_{\mathrm{close}}$.

By Cauchy–Schwarz,
$$(2\gamma n m)^2 < \left(\sum_{a \in S_{\mathrm{close}}} \sum_{i=1}^n v_a(i)\right)^2 = \left(\sum_{i=1}^n \sum_{a \in S_{\mathrm{close}}} v_a(i)\right)^2 \le n \sum_{i=1}^n \left(\sum_{a \in S_{\mathrm{close}}} v_a(i)\right)^2$$
$$= n \sum_{a, b \in S_{\mathrm{close}}} \langle v_a, v_b \rangle \le n\bigl(m n + m(m-1) \cdot 2\eta n\bigr) \le n^2 m (1 + 2\eta m).$$
Dividing by $n^2 m > 0$ gives $4\gamma^2 m < 1 + 2\eta m$. Substituting $\eta = \gamma^2$ yields $2\gamma^2 m < 1$, so $m < \frac{1}{2\gamma^2}$. $\square$

---

## Theorem 1 (Universal-LTC for $s$-Point Indicator Families)

For integers $k \ge 1$ and $1 \le s \le 2^k$, define
$$\mathcal{F}_{k, s} := \bigl\{f_S : \{0,1\}^k \to \{0,1\} \;\big|\; S \subseteq \{0,1\}^k,\; |S| = s\bigr\}, \qquad f_S(x) := \begin{cases} 1 & \text{if } x \in S, \\ 0 & \text{otherwise.} \end{cases}$$
Clearly $|\mathcal{F}_{k,s}| = M = \binom{2^k}{s}$, and all functions in $\mathcal{F}_{k,s}$ are pairwise distinct (if $S \ne S'$, any $x \in S \triangle S'$ satisfies $f_S(x) \ne f_{S'}(x)$).

### Non-Pairwise-Far Property (Ruling Out Both Uniform and Arbitrary $\mathcal{D}$)

1. *(Uniform distribution)* For any distinct $S, S'$, $|S \triangle S'| \le 2s$, so $\Pr_{x \in \{0,1\}^k}[f_S(x) \ne f_{S'}(x)] \le \frac{2s}{2^k}$. Whenever $s = o(2^k)$, $\mathcal{F}_{k,s}$ is not pairwise far under the uniform distribution.
2. *(Arbitrary distribution — refuting Observation 2's hypothesis as well)* Let $\beta > 0$ and let $\mathcal{D}$ be **any** probability distribution on $\{0,1\}^k$. Since $\sum_{x \in \{0,1\}^k} \mathcal{D}(x) = 1$, at most $\lfloor 2/\beta \rfloor$ elements $x \in \{0,1\}^k$ satisfy $\mathcal{D}(x) \ge \beta/2$. Whenever $2^k \ge \lfloor 2/\beta \rfloor + s + 1$, there exist two distinct elements $a, b \in \{0,1\}^k$ with $\mathcal{D}(a) < \beta/2$ and $\mathcal{D}(b) < \beta/2$, and an $(s-1)$-element subset $R \subseteq \{0,1\}^k \setminus \{a, b\}$. Setting $S = R \cup \{a\}$ and $S' = R \cup \{b\}$ gives distinct $f_S, f_{S'} \in \mathcal{F}_{k,s}$ with
   $$\Pr_{x \sim \mathcal{D}}[f_S(x) \ne f_{S'}(x)] = \mathcal{D}(a) + \mathcal{D}(b) < \beta.$$
   (In particular, for any fixed constant $\beta > 0$ and any $s \le 2^{k/2}$, this holds for all sufficiently large $k$.)

### Tester $T_S$

Fix any binary code $C : \{0,1\}^k \to \{0,1\}^n$ and any integer $q \ge 1$. On oracle input $w \in \{0,1\}^n$, tester $T_S$ samples $i_1, \dots, i_q \in [n]$ independently and uniformly at random, queries $w_{i_1}, \dots, w_{i_q}$, and **accepts if and only if there exists $a \in S$ such that $w_{i_\ell} = C(a)_{i_\ell}$ for all $\ell \in [q]$**.

- $T_S$ is **non-adaptive**, makes exactly **$q$ queries**, is **$\mathcal{F}$-uniform** (given $S$ explicitly, it runs in time $O(s q k)$ if $C$ is linear with generator matrix stored or polynomial-time encodable, and polynomial in $s, q, k, n$ in general).
- **Perfect completeness (one-sided error):** If $w \in \Pi_S := \{C(a) : a \in S\}$, then $w = C(a^*)$ for some $a^* \in S$, so $a^*$ matches all $q$ queried bits with probability $1$.

### Part A: Simple Constant-Rate Construction ($s = 1$ and General $s$)

Let $C : \{0,1\}^k \to \{0,1\}^{10k}$ be the binary linear code from Lemma 1 with $\delta(C) > 1/4$. For any $s \in [1, 2^k]$ and any $\varepsilon \in (0, 1]$, set $q = \lceil \ln(3s)/\varepsilon \rceil$.

**Soundness.** Suppose $w \in \{0,1\}^n$ satisfies $\delta(w, \Pi_S) \ge \varepsilon$, so $\delta(w, C(a)) \ge \varepsilon$ for every $a \in S$. For each fixed $a \in S$, the probability that $w$ agrees with $C(a)$ on all $q$ independent uniform coordinates is $(1 - \delta(w, C(a)))^q \le (1 - \varepsilon)^q \le e^{-\varepsilon q} \le \frac{1}{3s}$ (using $1 - x \le e^{-x}$ for all $x \in \mathbb{R}$). By the union bound over $a \in S$,
$$\Pr[T_S^w(\varepsilon) = 1] \le \sum_{a \in S} \frac{1}{3s} = \frac{1}{3},$$
so $\Pr[T_S^w(\varepsilon) = 0] \ge 2/3$.

**Regime A ($s = 1$, point functions).** We have $M = 2^k$, $n = 10k$, $\delta(C) > 1/4$, and
$$q(k, \varepsilon) = \left\lceil \frac{\ln 3}{\varepsilon} \right\rceil = O\!\left(\frac{1}{\varepsilon}\right).$$
Comparison with Theorem 5.1 and Observation 1 (for any $\varepsilon \in (0, 1/8) \subseteq (0, \delta(C)/2)$):
- $\log\log M = \log k$ and $\log\log n = \log\log(10k)$.
- General LB (Theorem 5.1): $\log k - \log\log(10k) - \log k - O(1) = -\log\log(10k) - O(1)$.
- Pairwise-far LB (Theorem 5.1, furthermore): $\Omega(\log\log M - \log\log n) = \Omega(\log k)$.
- Deterministic LB (Observation 1, explicit counting): any deterministic $q$-query tester distinguishing distinct $f_{\{a\}}$ on valid codewords yields a distinct binary depth-$q$ decision tree over $n$ variables; since there are at most $(n+2)^{2^q}$ such trees (p. 12 of [GG18]), $2^k \le (n+2)^{2^q}$, so $q_{\mathrm{det}} \ge \log k - \log\log(10k+2)$.
- Constant-query length comparison: $n = 10k = O(\log M)$ versus $M^{\Omega(1)} = 2^{\Omega(k)}$.

### Part B: Sharp-Constant Construction ($s = 2^{\lfloor \sqrt{\log k} \rfloor}$)

For $k \ge 16$, set $t = \lfloor \sqrt{\log k} \rfloor \ge 2$, $s = 2^t$, $q_0 = t + 6 \ge 8$, $\gamma = 1/q_0 \in (0, 1/8]$, $\eta = \gamma^2 = 1/q_0^2 \le 1/64$, and $n = \lceil k q_0^4 \rceil$. By Lemma 1, there exists a binary linear code $C : \{0,1\}^k \to \{0,1\}^n$ with relative distance
$$\delta(C) > \frac12 - \frac{1}{q_0^2} \ge \frac{31}{64} > \frac{17}{36}.$$
Note that $C$ does **not** depend on $\varepsilon$. For every $\varepsilon \in (0, 1]$, set
$$q = q(k, \varepsilon) := \max\!\left(q_0,\; \left\lceil \frac{\ln(3 q_0^2)}{\varepsilon} \right\rceil\right).$$

**Soundness.** Suppose $w \in \{0,1\}^n$ satisfies $\delta(w, \Pi_S) \ge \varepsilon$. Partition $S = S_{\mathrm{close}} \sqcup S_{\mathrm{far}}$, where $S_{\mathrm{close}} = \{a \in S : \delta(w, C(a)) < \frac12 - \gamma\}$ and $S_{\mathrm{far}} = S \setminus S_{\mathrm{close}}$.
1. *Contribution of $S_{\mathrm{close}}$.* By Lemma 2, $|S_{\mathrm{close}}| < \frac{1}{2\gamma^2} = \frac{q_0^2}{2}$. For each $a \in S_{\mathrm{close}}$, $\delta(w, C(a)) \ge \varepsilon$, so the probability of agreeing on all $q$ independent uniform coordinates is at most $(1 - \varepsilon)^q \le e^{-\varepsilon q} \le \frac{1}{3 q_0^2}$. By the union bound,
   $$\Pr\bigl[\exists a \in S_{\mathrm{close}} : \forall \ell \in [q],\; w_{i_\ell} = C(a)_{i_\ell}\bigr] \le \frac{q_0^2}{2} \cdot \frac{1}{3 q_0^2} = \frac{1}{6}.$$
2. *Contribution of $S_{\mathrm{far}}$.* For each $a \in S_{\mathrm{far}}$, $\delta(w, C(a)) \ge \frac12 - \gamma$. Since $q \ge q_0$ and $0 < \frac12 + \gamma < 1$,
   $$\left(\frac12 + \gamma\right)^q \le \left(\frac12 + \gamma\right)^{q_0} = 2^{-q_0} \left(1 + \frac{2}{q_0}\right)^{q_0} \le 2^{-t-6} e^2 = \frac{e^2}{64 s}.$$
   Since $e = \sum_{m=0}^\infty \frac{1}{m!} < \sum_{m=0}^6 \frac{1}{m!} + \frac{1}{7!}\sum_{j=0}^\infty \frac{1}{7^j} = \frac{1957}{720} + \frac{1}{4320} = \frac{11743}{4320} < \frac{11}{4}$ (as $11743 \cdot 4 = 46972 < 47520 = 11 \cdot 4320$), we have $e^2 < 121/16$ and $6 e^2 < 726/16 < 46 < 64$. Thus $\frac{e^2}{64 s} < \frac{1}{6 s}$. By the union bound over $|S_{\mathrm{far}}| \le s$,
   $$\Pr\bigl[\exists a \in S_{\mathrm{far}} : \forall \ell \in [q],\; w_{i_\ell} = C(a)_{i_\ell}\bigr] \le s \cdot \frac{1}{6s} = \frac{1}{6}.$$

Combining the two events, $\Pr[T_S^w(\varepsilon) = 1] \le \frac16 + \frac16 = \frac13$, so $\Pr[T_S^w(\varepsilon) = 0] \ge 2/3$.

**Parameter bounds and comparison with Theorem 5.1.**
1. *Bounds on $M = \binom{2^k}{s}$.* For all $k \ge 16$, $t = \lfloor \sqrt{\log k} \rfloor \le k/2$ (since $\sqrt{\log k} \le k/2 \iff k \le 2^{k^2/4}$, evident for $k \ge 2$), so $s = 2^t \le 2^{k/2}$. For every $0 \le j < s < 2^k$, $j(2^k - s) \ge 0 \implies \frac{2^k - j}{s - j} \ge \frac{2^k}{s} \ge 2^{k/2}$. Therefore
   $$2^{ks/2} \le \left(\frac{2^k}{s}\right)^s \le \binom{2^k}{s} = \prod_{j=0}^{s-1} \frac{2^k - j}{s - j} \le (2^k)^s = 2^{ks}.$$
   Taking $\log$ twice yields
   $$\log k + t - 1 \le \log\log M \le \log k + t.$$
2. *Bounds on $n = \lceil k q_0^4 \rceil$.* Since $q_0 = t + 6 \le \sqrt{\log k} + 6 = o(k^{1/4})$, for all sufficiently large $k$ we have $2 q_0^4 \le k$ and hence $k \le n \le 2 k q_0^4 \le k^2$, giving
   $$\log\log k \le \log\log n \le \log\log k + 1.$$
   (More precisely, $\log n = \log k + 4\log q_0 + O(1)$, so $\log\log n = \log\log k + o(1)$.)
3. *Comparison.*
   - **General LB (Theorem 5.1):** $\log\log M - \log\log n - \log k - O(1) = t - \log\log k - O(1) = \Theta(\sqrt{\log k}) \to \infty$ (strictly positive and growing!).
   - **Pairwise-far LB (Theorem 5.1, furthermore):** $\Omega(\log\log M - \log\log n) = \Omega(\log k + t - \log\log k) = \Omega(\log k)$.
   - **Deterministic LB (Observation 1, counting):** $q_{\mathrm{det}} \ge \log\log M - \log\log(n+2) \ge \log k + t - 1 - \log\log(k^2+2) = (1 - o(1))\log k$.
   - **Our one-sided-error universal-LTC:** Since $\frac{\ln(3q_0^2)}{q_0} \to 0$ as $k \to \infty$, for every **fixed** $\varepsilon \in (0, 1]$ and all sufficiently large $k$, $\left\lceil \frac{\ln(3q_0^2)}{\varepsilon} \right\rceil \le q_0$, so
     $$q(k, \varepsilon) = q_0 = \lfloor \sqrt{\log k} \rfloor + 6 = \bigl(1 + o(1)\bigr)\bigl(\log\log M - \log\log n - \log k - O(1)\bigr) = o(\log k)!$$
     This strictly refutes improving Theorem 5.1's general lower bound to $\Omega(\log\log M - \log\log n)$ even on families where the general lower bound diverges as $\Theta(\sqrt{\log k})$, and matches the general lower bound asymptotically with leading constant $1$ (up to additive $\log\log k + O(1)$), independent of $\varepsilon$ asymptotically.

*(Note: even if $s = 2^t$ is checked against a uniformly random string $w \in \{0,1\}^n$ — which is $\ge 1/4$-far from every codeword of $C$ with high probability since $s \ll 2^{cn}$ — any one-sided-error non-adaptive tester fixing a $q$-tuple $I$ must accept on all $\approx s$ projections $C(a)|_I$ ($a \in S$), so $s / 2^q \le 1/3$ requires $q \ge \log s + \log 3$. Thus $q_0 = \log s + 6$ is optimal for $\mathcal{F}_{k,s}$ up to additive $5$.)*

---

## Corollary 2 (Balanced Functions and Code-Testable Base Code $C$)

Theorem 5.1 does not require $C$ itself to be locally testable, nor the functions in $\mathcal{F}$ to be balanced. Nevertheless, the same separation persists even when **both** conditions are imposed (and $C$ is additionally a relaxed-LDC):

Let $k \ge 2$, fix any constant $\alpha > 0$, and let $C' : \{0,1\}^{k-1} \to \{0,1\}^m$ with $m = (k-1)^{1+\alpha}$ be the linear code from **Theorem 2.4** of [GG18] (p. 6): linear distance $\delta' = \delta(C') = \Omega(1)$, relaxed-LDC, and one-sided-error LTC with $\varepsilon$-tester $T_{C'}$ making $q_{C'}(\varepsilon) = \mathrm{poly}(1/\varepsilon)$ queries. Define $C : \{0,1\}^k \to \{0,1\}^{2m}$ by
$$C(x_1, x') := (x_1^m,\; C'(x')), \qquad x_1 \in \{0,1\},\; x' \in \{0,1\}^{k-1}.$$
Then $C$ is linear with block length $n = 2m = 2(k-1)^{1+\alpha}$ and linear distance $\delta(C) \ge \min(\frac12, \frac{\delta'}{2}) = \Omega(1)$ (distinct $(x_1, x') \ne (y_1, y')$ differ on $m = n/2$ coordinates if $x_1 \ne y_1$, and on $\ge \delta' m = (\delta'/2)n$ coordinates if $x_1 = y_1$).

For $1 \le s \le 2^{k-1}$, define
$$\mathcal{G}_{k,s} := \bigl\{g_S : \{0,1\}^k \to \{0,1\} \;\big|\; S \subseteq \{1\} \times \{0,1\}^{k-1},\; |S| = s\bigr\}, \qquad g_S(x) := \mathbf{1}[x_1 = 0 \text{ or } x \in S].$$
- $|\mathcal{G}_{k,s}| = M = \binom{2^{k-1}}{s}$, all functions are distinct, and every $g_S$ is **balanced**: $\Pr_{x \in \{0,1\}^k}[g_S(x) = 1] = \frac12 + \frac{s}{2^k}$.
- **Not pairwise far:** $\Pr_x[g_S(x) \ne g_{S'}(x)] \le \frac{2s}{2^k}$; and by the same pigeonhole argument as in Theorem 1 (restricted to $\{1\}\times\{0,1\}^{k-1}$), for any $\beta > 0$ and any distribution $\mathcal{D}$ on $\{0,1\}^k$, whenever $2^{k-1} \ge \lfloor 2/\beta \rfloor + s + 1$, there exist distinct $g_S, g_{S'} \in \mathcal{G}_{k,s}$ with $\Pr_{x \sim \mathcal{D}}[g_S(x) \ne g_{S'}(x)] < \beta$.

**Tester $\widetilde{T}_S$ for $\Pi_{g_S} = \{C(x) : x_1 = 0 \text{ or } x \in S\}$.** Given oracle access to $w = (u, v) \in \{0,1\}^m \times \{0,1\}^m$ and $\varepsilon \in (0, 1]$, set $q_1 = \lceil 8/\varepsilon \rceil$ and $q_2 = \lceil \ln(6s)/\varepsilon \rceil$. Sample $q_1$ i.i.d. uniform coordinates of $u$:
1. If both $0$ and $1$ appear, **reject**.
2. If all $q_1$ bits are $0$, run two independent copies of $T_{C'}^v(\varepsilon)$ and **accept iff both accept**.
3. If all $q_1$ bits are $1$, sample $q_2$ i.i.d. uniform coordinates $j_1, \dots, j_{q_2} \in [m]$ and **accept iff $\exists (1, a') \in S$ such that $v_{j_\ell} = C'(a')_{j_\ell}$ for all $\ell \in [q_2]$**.

- **Queries:** At most $q_1 + \max(2 q_{C'}(\varepsilon), q_2) = O(\frac{\log s}{\varepsilon}) + \mathrm{poly}(1/\varepsilon)$ (non-adaptive variant: run all three checks in parallel and apply the same decision rule).
- **Perfect completeness (one-sided error):** If $w = C(0, x')$, then $u = 0^m$ and $v = C'(x') \in C'$, so step 2 runs and both copies of the one-sided-error tester $T_{C'}$ accept with probability $1$. If $w = C(1, a')$ with $(1, a') \in S$, then $u = 1^m$ and step 3 runs, where $(1, a')$ matches all $q_2$ coordinates with probability $1$.
- **Soundness:** Suppose $\delta(w, \Pi_{g_S}) \ge \varepsilon$, i.e., $\Delta(w, C(x)) \ge 2\varepsilon m$ for every $x$ with $g_S(x) = 1$. Let $\rho = \mathrm{wt}(u)/m \in [0, 1]$.
  - *Case 1: $\rho \in [\varepsilon/4, 1 - \varepsilon/4]$.* By convexity of $\rho \mapsto \rho^{q_1} + (1-\rho)^{q_1}$ on $[0, 1]$ and $\varepsilon/4 \le 1/4 < 1 - \varepsilon/4$,
    $$\Pr[\widetilde{T}_S^w(\varepsilon) = 1] \le \rho^{q_1} + (1-\rho)^{q_1} \le \left(\frac{\varepsilon}{4}\right)^{q_1} + \left(1 - \frac{\varepsilon}{4}\right)^{q_1} \le 2\left(1 - \frac{\varepsilon}{4}\right)^{q_1} \le 2 e^{-2} < \frac{1}{3},$$
    since $e > 5/2 \implies e^2 > 25/4 > 6 \implies 2/e^2 < 1/3$.
  - *Case 2: $\rho < \varepsilon/4$.* Then $\Delta(u, 0^m) = \rho m < \frac{\varepsilon}{4} m$, so for every $x' \in \{0,1\}^{k-1}$, $\Delta(v, C'(x')) = \Delta(w, C(0, x')) - \Delta(u, 0^m) > \frac{7}{4}\varepsilon m > \varepsilon m$, meaning $v$ is $\varepsilon$-far from $C'$. Thus step 2 accepts with probability at most $(1/3)^2 = 1/9$. Meanwhile $\Pr[\text{step 3 runs}] = \rho^{q_1} < (\varepsilon/4)^{q_1} \le 4^{-8} < 1/6$. Hence $\Pr[\widetilde{T}_S^w(\varepsilon) = 1] \le \frac19 + \frac16 = \frac{5}{18} < \frac{1}{3}$.
  - *Case 3: $\rho > 1 - \varepsilon/4$.* Then $\Delta(u, 1^m) = (1 - \rho)m < \frac{\varepsilon}{4} m$, so for every $(1, a') \in S$, $\Delta(v, C'(a')) = \Delta(w, C(1, a')) - \Delta(u, 1^m) > \frac{7}{4}\varepsilon m > \varepsilon m$, i.e., $\delta(v, C'(a')) > \varepsilon$. By independence and the union bound, step 3 accepts with probability at most $s(1 - \varepsilon)^{q_2} \le s e^{-\varepsilon q_2} \le \frac16$. Meanwhile $\Pr[\text{step 2 runs}] = (1 - \rho)^{q_1} < (\varepsilon/4)^{q_1} \le 4^{-8} < 1/6$. Hence $\Pr[\widetilde{T}_S^w(\varepsilon) = 1] \le \frac16 + \frac16 = \frac{1}{3}$.

- **$C$ is itself a one-sided-error LTC and relaxed-LDC:** Testing $C$ runs step 1, and if all $q_1$ bits of $u$ are equal (either all $0$ or all $1$), runs two independent copies of $T_{C'}^v(\varepsilon)$. By the exact same Cases 1–3 (with step 3 replaced by two copies of $T_{C'}^v(\varepsilon)$), $C$ is a one-sided-error LTC with query complexity $q_1 + 2 q_{C'}(\varepsilon) = \mathrm{poly}(1/\varepsilon)$. Moreover, $C$ is a relaxed-LDC (Definition 2.3) with $\delta_{\mathrm{radius}} = \min(\frac{1}{16}, \frac{\delta_{\mathrm{radius}}'}{2})$: to decode $x_1$, query $3$ i.i.d. uniform bits of $u$, returning that bit if all $3$ agree and $\perp$ otherwise (perfect completeness; if $\Delta(w, C(x)) \le \delta_{\mathrm{radius}} \cdot 2m \le m/8$, then $\Pr[D^w(1) = x_1] \ge (7/8)^3 = 343/512 > 2/3$ and $\Pr[D^w(1) = 1 - x_1] \le (1/8)^3 = 1/512 < 1/3$); to decode $x'_i$, run $C'$'s relaxed-LDC decoder on $v$ (since $\Delta(v, C'(x')) \le 2\delta_{\mathrm{radius}} m \le \delta_{\mathrm{radius}}' m$).
- **Separation:** Since $n = 2(k-1)^{1+\alpha}$ gives $\log\log n = \log\log k + O(1)$, for $s = 1$ we obtain $q = \mathrm{poly}(1/\varepsilon)$ (constant in $k$) versus pairwise-far / deterministic LB $\Omega(\log k)$; for $s = 2^{\lfloor \sqrt{\log k} \rfloor}$ we obtain $q = O_\varepsilon(\sqrt{\log k})$ versus general LB $\Theta(\sqrt{\log k})$ and pairwise-far / deterministic LB $\Omega(\log k)$. $\square$

---

## Explicit Non-Claims and Scope Notes

1. **Additive $\log\log k$ slack vs. Theorem 5.1's general LB:** In Regime B, our upper bound is $q(k, \varepsilon) = \lfloor \sqrt{\log k} \rfloor + 6$, whereas Theorem 5.1's general lower bound evaluates to $\lfloor \sqrt{\log k} \rfloor - \log\log k - O(1)$. We match the general lower bound asymptotically with leading constant $1$ (ratio $1 + o(1)$, independent of fixed $\varepsilon$ asymptotically), **not** to within additive $O(1)$.
2. **Non-fixed $\varepsilon$:** In Regime B, $q(k, \varepsilon) = \max(q_0, \lceil \ln(3q_0^2)/\varepsilon \rceil)$ works for every $\varepsilon \in (0, 1]$ and equals $q_0$ for every fixed constant $\varepsilon$ and sufficiently large $k$ (matching the paper's §1.2 convention of fixing $\varepsilon$ to a small constant). For subconstant $\varepsilon = o((\log\log k)/\sqrt{\log k})$, the $1/\varepsilon$ term dominates.
3. **One-sided error for $\mathcal{F}_{k,s}$ vs. universal-LDC ($\mathcal{F} \cup (1-\mathcal{F})$):** We prove one-sided-error universal-LTCs for $\mathcal{F}_{k,s}$ and $\mathcal{G}_{k,s}$ directly, matching Definition 3.1 and Theorem 5.1; we do not claim one-sided-error testers for $1 - \mathcal{F}_{k,s}$ (testing non-membership in $\{C(a) : a \in S\}$ is naturally two-sided).
4. **Explicitness of $C$ in Regime B:** Lemma 1 establishes existence via the linear Gilbert–Varshamov bound, which suffices for Definition 3.1 and Theorem 5.1 (which impose no encoding-time requirement). We do not claim a polynomial-time encodable code achieving $\delta(C) = \frac12 - 1/q_0^2$ at length $O(k q_0^4)$ (standard explicit constant-rate constant-distance codes yield $q = O_\varepsilon(\log s)$ in Part A).
5. **Age of the open question:** *CJTCS* 2018.003 (ECCC TR16-042, 2016; published Aug 7, 2018) is ~8.4–10.7 years old.
