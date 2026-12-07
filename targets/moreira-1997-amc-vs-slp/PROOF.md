# Unconditional Unbounded Separation Between Addition-Multiplication Chains ($\tau_+$) and Division-Free SLPs ($\tau$) via a $2$-Adic Closure Obstruction

## Executive Summary & Scope Honesty

**Primary Source & Exact Open Problems.**
Following Shub–Smale (1995), de Melo–Svaiter (*Proc. AMS* 124(5):1377–1378, 1996), Moreira (*Proc. AMS* 125(2):347–353, 1997), and Bahig (*Discrete Math.* 308(4):611–616, 2008), Saranurak and Jindal (*"Subtraction makes computing integers faster"*, `arXiv:1212.2549v1`, `tools/.arxiv_cache/eprint/1212.2549/main.tex`) study the shortest division-free straight-line program length $\tau(n)$ (operations $\{+, -, \times\}$ from $1$) versus the shortest subtraction-free Addition-Multiplication Chain (AMC) length $\tau_+(n)$ (operations $\{+, \times\}$ from $1$). They prove $\tau_+(2^{2^n} - 1) - \tau(2^{2^n} - 1) \ge 1$ (§3) and pose two open problems verbatim:

1. **Main Question (`arXiv:1212.2549v1`, §1.2, lines 195–197 & §4, lines 814–815):**
   > *"Now, we ask whether for every number $n\in\mathbb{N}$, $\tau_{+}(n)\stackrel{?}{=}\tau(n)^{O(1)}$: is the length of the shortest AMC computing $n$ always polynomial in the length of the shortest SLP ?"*
   > *"It remains as an open problem to decide whether there exists $n$ such that $\tau_{+}(n)\notin\tau(n)^{O(1)}$."*
2. **Explicit Open Next Step (`arXiv:1212.2549v1`, §4, lines 815–817):**
   > *"The next step towards this problem is to find $n$ such that $\tau_{+}(n)-\tau(n)=f(n)$ where $f$ is some increasing function."*

**What Is Established Here (Unconditionally Settled).**
We **unconditionally resolve** Problem 2 (the explicit §4 Conclusion open problem of `arXiv:1212.2549v1`), strengthening Saranurak–Jindal's gap of $\ge 1$ on the exact same family $N_n = 2^{2^n} - 1$ (and on broad families $2^{2^n} - d$ and $b^{2^n} - d$) to an explicit unboundedly growing lower bound:

- **Theorem 1 (Pure-Integer Non-Squaring Budget):** Every irredundant AMC of length $L = n + c$ ($n \ge 2$) computing an integer $N \ge 2^{2^n - 1}$ satisfies $c \ge 1$ and uses at most $s \le 4c + 1$ non-squaring steps (steps with $x_i \neq x_{i-1}^2$).
- **Theorem 2 (2-Adic Closure & Effective Valuation Bound for $\mathcal{P}_s$):** Let $\mathcal{P}_s \subseteq \mathbb{Z}_{\ge 2}$ be the set of all integers $N \ge 2$ computable by an irredundant AMC of length $L \ge 1$ with at most $s$ non-squaring steps (of *arbitrary* total length $L \ge 1$; note every irredundant AMC of length $L \ge 1$ has $x_1 = 2 \neq 1^2$ and hence at least $1$ non-squaring step).
  - **(Topological form, Theorem 2B):** The $2$-adic closure of $\mathcal{P}_s$ in $\mathbb{Z}_2$ is contained in the nonnegative integers:
    $$\overline{\mathcal{P}_s}^{\,\mathbb{Z}_2} \subseteq \mathbb{Z}_{\ge 0}.$$
    Hence for every $\Lambda \in \mathbb{Z}_2 \setminus \mathbb{Z}_{\ge 0}$, there is a finite bound $V_\Lambda(s) < \infty$ with $v_2(N - \Lambda) \le V_\Lambda(s)$ for all $N \in \mathcal{P}_s$.
  - **(Effective form, Theorem 2A & Lemma 4.4):** For every $s \ge 1$, every $d \ge 1$, and every $N \in \mathcal{P}_s$ (represented via Lemma 3.1 by a length-$s'$ $\mathrm{P2E}$ program with $1 \le s' \le s$ and at most $q$ positive squaring-block exponents, $q \le 2s - 1$, and $q \le 2s - 2$ when $N$ is not a perfect square),
    $$v_2(N + d) \le V_d(s, q) < \tfrac{1}{2}\,\mathrm{tow}\!\left(q + \log^*(2s + 2d) + 1\right),$$
    where $\mathrm{tow}(0) = 1$, $\mathrm{tow}(k+1) = 2^{\mathrm{tow}(k)}$, and $\log^*(m) = \min\{k \ge 0 : \mathrm{tow}(k) \ge m\}$.
- **Theorem 3 (Unbounded Gap on $N_n = 2^{2^n} - 1$ and $2^{2^n} - 2$):** For every integer $n \ge 2$ and each $d \in \{1, 2\}$,
  $$\tau_+(2^{2^n} - d) - \tau(2^{2^n} - d) \ge \left\lceil \frac{\log^*(n) - 20}{9} \right\rceil \longrightarrow +\infty \quad (n \to \infty).$$
  In particular, letting $\lambda^*: [1, \infty) \to [0, \infty)$ be the strictly increasing continuous piecewise-linear interpolation of $\log^*$ ($\lambda^*(\mathrm{tow}(k)) = k$), the strictly increasing unbounded function $f(x) := \frac{\lambda^*(\log_2\log_2(x+1)) - 20}{9}$ satisfies $\tau_+(N_n) - \tau(N_n) \ge f(N_n)$ for all $n \ge 2$, and the explicit sequence $N_{n_k} = 2^{2^{\mathrm{tow}(9k+20)}} - 1$ ($k \ge 1$) satisfies $\tau_+(N_{n_k}) - \tau(N_{n_k}) \ge k$.
- **Theorem 4 (General Subtracted Families $2^{2^n} - d$ and $b^{2^n} - d$):** For every fixed $d \ge 1$ and all $n \ge 2$ with $2^{2^n - 1} \ge d$,
  $$\tau_+(2^{2^n} - d) - \tau(2^{2^n} - d) \ge \left\lceil \frac{\log^*(n) - 22 - \log^*(4d) - 9\tau(d)}{9} \right\rceil \longrightarrow +\infty,$$
  and for every fixed odd $b \ge 3$, every fixed $d \ge 2$, and all $n \ge 2$ with $b^{2^n} - d \ge 2^{2^n - 1}$,
  $$\tau_+(b^{2^n} - d) - \tau(b^{2^n} - d) \ge \left\lceil \frac{\log^*(n) - 14 - \log^*(4d) - 9(\tau(b) + \tau(d))}{9} \right\rceil \longrightarrow +\infty.$$
- **Theorem 5 (General $2$-Adic Obstruction Criterion):** Any sequence $(N_n)_{n \ge 1}$ of positive integers satisfying $N_n \ge 2^{2^n - 1}$ and $\tau(N_n) \le n + O(1)$ for all sufficiently large $n$ and converging in $\mathbb{Z}_2$ to any $\Lambda \in \mathbb{Z}_2 \setminus \mathbb{Z}_{\ge 0}$ satisfies $\lim_{n \to \infty} (\tau_+(N_n) - \tau(N_n)) = +\infty$.
- **Proposition 6 (Exact Small-$s$ Maxima via Finite-Ring Exhaustion):** Letting $\mathcal{E}_s \supseteq \mathcal{P}_s$ denote all outputs of length-$s$ $\mathrm{P2E}$ programs, exact exhaustive computation in $\mathbb{Z}/2^{12}\mathbb{Z}$ proves unconditionally (over all infinitely many exponent tuples) that $\max_{N \in \mathcal{E}_s} v_2(N + 1)$ equals $0, 2, 3, 9$ for $s = 1, 2, 3, 4$ (with exact $\mathcal{E}_4$ maximizer $390655 = 5^8 + (5 + 5^2)$), and $\max_{N \in \mathcal{P}_s} v_2(N + 1)$ equals $0, 2, 3$ for $s = 1, 2, 3$ and is at most $9$ for $s = 4$. Hence for every $n \ge 4$, no irredundant AMC with $s \le 4$ non-squaring steps (of any length) computes $2^{2^n} - 1$.

**What Remains Open (Explicitly NOT Claimed).**
Problem 1 ($\tau_+(n) \stackrel{?}{=} \tau(n)^{O(1)}$) remains **open**. Because $\tau_+(2^{2^n} - 1) \le 2n$ (`1212.2549v1`, §4, lines 810–812), the family $2^{2^n} - 1$ cannot separate $\tau_+$ superpolynomially from $\tau$, and any method relying on the non-squaring budget $s = O(\tau_+(N) - \log_2\log_2 N)$ is inherently limited to gaps $\le O(\tau(N))$. Improving our $\Omega(\log^* n)$ lower bound on $2^{2^n} - 1$ to $\Omega(\log n)$ or $\Omega(n)$ also remains open (see §7).

---

## 1. Definitions and Irredundancy Normalization

We follow the exact definitions of Saranurak–Jindal (`arXiv:1212.2549v1`, §1.1–§1.2, lines 99–109, 190–194):

- **Definition 1.1 (SLP and AMC).** A *division-free Straight-Line Program (SLP)* $P$ of length $\ell \ge 0$ is a sequence of assignments $\{(*_i, j_i, k_i)\}_{i=1}^\ell$ defining integer registers $(a_0, a_1, \dots, a_\ell)$ via $a_0 = 1$ and
  $$a_i = a_{j_i} *_i a_{k_i}, \qquad *_i \in \{+, -, \times\}, \qquad 0 \le j_i, k_i < i \quad (1 \le i \le \ell).$$
  The integer computed by $P$ is $c(P) := a_\ell$, and the length is $|P| := \ell$. For $n \in \mathbb{N} := \mathbb{Z}_{\ge 1}$, $\tau(n) := \min\{|P| : P \text{ is an SLP with } c(P) = n\}$.
  An *Addition-Multiplication Chain (AMC)* is an SLP whose operations are restricted to $*_i \in \{+, \times\}$, and $\tau_+(n) := \min\{|P| : P \text{ is an AMC with } c(P) = n\}$.

- **Definition 1.2 (Irredundant AMC and Non-Squaring Steps).** An AMC $P$ with register sequence $(x_0, x_1, \dots, x_L)$ is *irredundant* if $1 = x_0 < x_1 < \dots < x_L$ and every register $x_i$ ($0 \le i < L$) is used as an operand in at least one assignment. For an irredundant AMC $P$ of length $L \ge 1$, a step $i \in \{1, \dots, L\}$ is a *pure squaring step* if $x_i = x_{i-1}^2$, and a *non-squaring step* otherwise.

- **Definition 1.3 (Tower, Iterated Logarithm, and $2$-Adic Valuation).** Define the base-$2$ tower recursively by $\mathrm{tow}(0) := 1$ and $\mathrm{tow}(k+1) := 2^{\mathrm{tow}(k)}$ for $k \ge 0$ (so $\mathrm{tow}(1) = 2$, $\mathrm{tow}(2) = 4$, $\mathrm{tow}(3) = 16$, $\mathrm{tow}(4) = 65536$). For every integer $m \ge 1$, define
  $$\log^*(m) := \min\{k \ge 0 : \mathrm{tow}(k) \ge m\}.$$
  Note that $\log^*(m)$ is non-decreasing and unbounded, and if $m < \mathrm{tow}(K)$ (or even $m \le \mathrm{tow}(K)$) for an integer $K \ge 0$, then $\log^*(m) \le K$. For a nonzero integer $x \in \mathbb{Z} \setminus \{0\}$, $v_2(x) := \max\{e \ge 0 : 2^e \mid x\}$ denotes its $2$-adic valuation.

**Lemma 1.1 (Irredundancy of Shortest AMCs).**
*For every positive integer $N \ge 1$, there exists an irredundant AMC $P$ of length $L = \tau_+(N)$ computing $N$.*

*Proof.*
If $N = 1$, the empty AMC $(1)$ of length $0 = \tau_+(1)$ is vacuously irredundant. Suppose $N \ge 2$ and let $Q = (a_0, a_1, \dots, a_L)$ be any AMC of minimum length $L = \tau_+(N) \ge 1$ computing $N$.

1. *Positivity:* By induction on $i$, since $a_0 = 1$ and $+, \times$ preserve $\mathbb{Z}_{\ge 1}$, we have $a_i \ge 1$ for all $0 \le i \le L$.
2. *Pairwise distinctness:* Suppose $a_i = a_j$ for some $0 \le i < j \le L$. If $j = L$, truncating $Q$ to $(a_0, \dots, a_i)$ yields an AMC of length $i < L$ computing $N$, contradicting minimality. If $j < L$, replacing every reference to index $j$ in steps $r > j$ with index $i$ and deleting step $j$ (shifting indices $> j$ down by $1$) yields an AMC of length $L - 1$ computing $N$, again contradicting minimality.
3. *Strict monotonicity along dependencies:* For every $i \in \{1, \dots, L\}$, write $a_i = a_{j_i} *_i a_{k_i}$. If $*_i = +$, then $a_i = a_{j_i} + a_{k_i} \ge \max(a_{j_i}, a_{k_i}) + 1 > \max(a_{j_i}, a_{k_i})$. If $*_i = \times$, then $a_i = a_{j_i} a_{k_i} \ge \max(a_{j_i}, a_{k_i})$, and equality would force $a_i \in \{a_{j_i}, a_{k_i}\}$, contradicting (2). Thus $a_i > \max(a_{j_i}, a_{k_i})$ for all $i \ge 1$.
4. *Boundedness by $N$:* Let $U := \{i \in \{0, \dots, L\} : a_i > N\}$. By (3), no register with value $\le N$ can depend on any register in $U$. Hence deleting all steps in $U$ leaves a valid AMC computing $a_L = N$; by minimality of $L$, $U = \emptyset$, so $a_i < N$ for all $0 \le i < L$.
5. *Every non-output register is used:* If some $a_i$ ($1 \le i < L$) is never used as an operand in any later step, deleting step $i$ yields a valid AMC of length $L - 1$ computing $N$, contradicting minimality. Moreover, $a_0 = 1$ must be used: step $1$ has only $0$ available as predecessor index, so $a_1 = a_0 + a_0 = 2$ uses $a_0$.
6. *Sorting into strictly increasing order:* By (2), there is a unique permutation $\pi$ of $\{0, \dots, L\}$ such that $a_{\pi(0)} < a_{\pi(1)} < \dots < a_{\pi(L)}$. By (1) and (4), $\pi(0) = 0$ ($a_0 = 1$) and $\pi(L) = L$ ($a_L = N$). Define $x_r := a_{\pi(r)}$. For each $r \in \{1, \dots, L\}$, if $a_{\pi(r)} = a_j *_{\pi(r)} a_k$ in $Q$, then $a_j < a_{\pi(r)}$ and $a_k < a_{\pi(r)}$ by (3), so $\pi^{-1}(j) < r$ and $\pi^{-1}(k) < r$. Thus $(x_0, x_1, \dots, x_L)$ is a valid AMC of length $L$ computing $N$, with $1 = x_0 < x_1 < \dots < x_L = N$ and every $x_r$ ($0 \le r < L$) used by (5). $\blacksquare$

---

## 2. Pure-Integer Non-Squaring Budget

Every non-squaring step in an irredundant AMC incurs a strict multiplicative drop in the bit-length growth rate compared to pure squaring. We capture this with a pure-integer Fibonacci-like potential requiring no logarithms or real approximations.

**Lemma 2.1 (Integer Potential Bound).**
*Let $P = (x_0, x_1, \dots, x_L)$ be an irredundant AMC of length $L \ge 2$, and for $2 \le i \le L$ define the positive integer*
$$\Phi_i := x_i^3 x_{i-1}^2 \in \mathbb{Z}_{\ge 1}.$$
*Let $s'$ be the number of non-squaring steps among $i \in \{3, \dots, L\}$, and let $m' := (L - 2) - s'$ be the number of pure squaring steps among $i \in \{3, \dots, L\}$. Then:*
$$\Phi_2 \le 2^8 \qquad \text{and} \qquad \Phi_L^{3^{s'}} \le \Phi_2^{2^{m'} 5^{s'}} \le 2^{2^{L + 1 - s'} \cdot 5^{s'}}.$$

*Proof.*
Since $P$ is irredundant, $1 = x_0 < x_1 < \dots < x_L$. Step $1$ must compute $x_1 = x_0 + x_0 = 2$ (as $1 \cdot 1 = 1 \not> 1$). Step $2$ computes $x_2 \in \{1+2, 2+2, 2 \cdot 2\} = \{3, 4\}$, so $x_2 \le 4$ and
$$\Phi_2 = x_2^3 x_1^2 \le 4^3 \cdot 2^2 = 256 = 2^8.$$
Now fix any $i \in \{3, \dots, L\}$. Since $i - 2 \ge 1$, we have $x_{i-2} \ge x_1 = 2$. At step $i - 1$, $x_{i-1}$ is either $x_j + x_k \le 2 x_{i-2} \le x_{i-2}^2$ or $x_j x_k \le x_{i-2}^2$ (for some $0 \le j, k \le i - 2$); hence in all cases
$$x_{i-1} \le x_{i-2}^2.$$
We analyze the transition from $\Phi_{i-1}$ to $\Phi_i$:

- *Case 1 (pure squaring step, $x_i = x_{i-1}^2$):* Using $x_{i-1} \le x_{i-2}^2$,
  $$\Phi_i = x_i^3 x_{i-1}^2 = x_{i-1}^6 \cdot x_{i-1}^2 \le x_{i-1}^6 \cdot (x_{i-2}^2)^2 = (x_{i-1}^3 x_{i-2}^2)^2 = \Phi_{i-1}^2.$$
- *Case 2 (non-squaring step, $x_i \neq x_{i-1}^2$):* Write $x_i = x_j *_i x_k$ with $0 \le j \le k \le i - 1$.
  - If $*_i = \times$, then $(j, k) \neq (i - 1, i - 1)$ (since $x_i \neq x_{i-1}^2$), so $j \le i - 2$ and $k \le i - 1$, giving $x_i = x_j x_k \le x_{i-2} x_{i-1}$.
  - If $*_i = +$, then $x_i = x_j + x_k \le 2 x_{i-1} \le x_{i-2} x_{i-1}$ (since $x_{i-2} \ge 2$).

  Thus $x_i \le x_{i-2} x_{i-1}$ in both subcases. Cubing $\Phi_i$ and using $x_{i-2} \ge 2 \ge 1$ gives
  $$\Phi_i^3 = x_i^9 x_{i-1}^6 \le (x_{i-2} x_{i-1})^9 x_{i-1}^6 = x_{i-2}^9 x_{i-1}^{15} \le x_{i-2}^{10} x_{i-1}^{15} = (x_{i-1}^3 x_{i-2}^2)^5 = \Phi_{i-1}^5.$$

For $2 \le k \le L$, let $s'(k)$ and $m'(k)$ be the numbers of non-squaring and pure squaring steps in $\{3, \dots, k\}$. We prove $\Phi_k^{3^{s'(k)}} \le \Phi_2^{2^{m'(k)} 5^{s'(k)}}$ by induction on $k$. For $k = 2$, $s'(2) = m'(2) = 0$ and $\Phi_2 \le \Phi_2$. For $k \ge 3$:
- If step $k$ is a pure squaring step, $s'(k) = s'(k-1)$, $m'(k) = m'(k-1) + 1$, and $\Phi_k \le \Phi_{k-1}^2$, so
  $$\Phi_k^{3^{s'(k)}} \le \left(\Phi_{k-1}^{3^{s'(k-1)}}\right)^2 \le \left(\Phi_2^{2^{m'(k-1)} 5^{s'(k-1)}}\right)^2 = \Phi_2^{2^{m'(k)} 5^{s'(k)}}.$$
- If step $k$ is a non-squaring step, $s'(k) = s'(k-1) + 1$, $m'(k) = m'(k-1)$, and $\Phi_k^3 \le \Phi_{k-1}^5$, so
  $$\Phi_k^{3^{s'(k)}} = \left(\Phi_k^3\right)^{3^{s'(k-1)}} \le \left(\Phi_{k-1}^{3^{s'(k-1)}}\right)^5 \le \left(\Phi_2^{2^{m'(k-1)} 5^{s'(k-1)}}\right)^5 = \Phi_2^{2^{m'(k)} 5^{s'(k)}}.$$

At $k = L$, substituting $\Phi_2 \le 2^8 = 2^{2^3}$ and $m' = L - 2 - s'$ yields
$$\Phi_L^{3^{s'}} \le \left(2^8\right)^{2^{L - 2 - s'} 5^{s'}} = 2^{2^{L + 1 - s'} \cdot 5^{s'}}. \qquad \blacksquare$$

**Theorem 1 (Non-Squaring Budget for Near-Maximal AMCs).**
*Let $n \ge 2$ be an integer, and let $P = (x_0, x_1, \dots, x_L)$ be an irredundant AMC of length $L = n + c$ (where $c \in \mathbb{Z}$) computing an integer $N \ge 2^{2^n - 1}$. Then $c \ge 1$, the number $s'$ of non-squaring steps in $\{3, \dots, L\}$ satisfies $s' \le 4c - 1$, and the total number $s$ of non-squaring steps in $\{1, \dots, L\}$ satisfies*
$$s \le 4c + 1.$$

*Proof.*
Since $n \ge 2$, $N \ge 2^{2^2 - 1} = 8 > 4$. Any irredundant AMC of length $\le 2$ computes at most $4$, so $L \ge 3$ and Lemma 2.1 applies. Since $x_{L-1} \ge 1$, we have $x_L^3 \le x_L^3 x_{L-1}^2 = \Phi_L$. Because $n \ge 2$, we have $2^n \ge 4 > 3$, so $3(2^n - 1) = 3 \cdot 2^n - 3 > 2 \cdot 2^n = 2^{n+1}$, whence
$$2^{2^{n+1}} < 2^{3(2^n - 1)} \le N^3 = x_L^3 \le \Phi_L.$$
Raising both sides to the $3^{s'}$-th power and combining with Lemma 2.1 gives
$$2^{2^{n+1} \cdot 3^{s'}} < \Phi_L^{3^{s'}} \le 2^{2^{L + 1 - s'} \cdot 5^{s'}}.$$
Note that $L + 1 - s' = m' + 3 \ge 3$, so both exponents of $2$ are positive integers. Since $t \mapsto 2^t$ is strictly increasing,
$$2^{n+1} \cdot 3^{s'} < 2^{L + 1 - s'} \cdot 5^{s'}.$$
Multiplying both sides by $2^{s'}$ and substituting $L = n + c$ yields
$$2^{n+1} \cdot 6^{s'} < 2^{n + c + 1} \cdot 5^{s'}.$$
If $c \le 0$, then $2^{n + c + 1} \le 2^{n + 1}$, which forces $6^{s'} < 5^{s'}$, impossible since $s' \ge 0$. Hence $c \ge 1$. Dividing both sides by $2^{n+1}$ gives
$$6^{s'} < 2^c \cdot 5^{s'}.$$
Now suppose for contradiction that $s' \ge 4c$. Using $6^4 = 1296 > 1250 = 2 \cdot 5^4$, $c \ge 1$, and $6^{s' - 4c} \ge 5^{s' - 4c}$, we obtain
$$6^{s'} = 1296^c \cdot 6^{s' - 4c} > (2 \cdot 5^4)^c \cdot 5^{s' - 4c} = 2^c \cdot 5^{s'},$$
a contradiction. Thus $s' \le 4c - 1$. Finally, among steps $\{1, 2\}$, step $1$ ($x_1 = 2 \neq 1^2$) is always non-squaring and step $2$ may be non-squaring ($x_2 = 3$) or squaring ($x_2 = 4$), so $s \le s' + 2 \le 4c + 1$. $\blacksquare$

---

## 3. Power-of-$2$-Exponent ($\mathrm{P2E}$) Compression

Compressing runs of consecutive pure squarings turns any irredundant AMC with $s$ non-squaring steps into a short program whose length depends *only* on $s$ (and not on $L$).

**Definition 3.1 ($\mathrm{P2E}$ Program and $\mathcal{P}_s$).**
A *power-of-$2$-exponent ($\mathrm{P2E}$) program* of length $s \ge 1$ consists of:
- a skeleton $\mathcal{T} = ((u_r, v_r, *_r))_{r=2}^s$ with $0 \le u_r, v_r < r$ and $*_r \in \{+, \times\}$, and
- an exponent tuple $\vec{e} = (a_2, b_2, \dots, a_s, b_s, d_s) \in \mathbb{Z}_{\ge 0}^{2s - 1}$,

defining registers $y_0 = 1$, $y_1 = 2$,
$$y_r = y_{u_r}^{2^{a_r}} *_r y_{v_r}^{2^{b_r}} \qquad (2 \le r \le s),$$
and final output $Y := y_s^{2^{d_s}}$. Let $\mathcal{E}_s \subseteq \mathbb{Z}_{\ge 1}$ denote the set of all integers computable by a $\mathrm{P2E}$ program of length $s$, and let $\mathcal{P}_s \subseteq \mathbb{Z}_{\ge 2}$ denote the set of all integers $N \ge 2$ computable by an irredundant AMC of length $L \ge 1$ with at most $s$ non-squaring steps (note that every irredundant AMC of length $L \ge 1$ starts with $x_1 = x_0 + x_0 = 2 \neq 1^2$ and therefore has at least $1$ non-squaring step). Note that $\mathcal{E}_1 \subseteq \mathcal{E}_2 \subseteq \dots$ (appending the dummy step $y_s = y_{s-1}^{2^0} \cdot y_0^{2^0} = y_{s-1}$ with $d_s = d_{s-1}$ preserves the output).

**Lemma 3.1 (Compression of Squaring Blocks).**
*Let $P = (x_0, x_1, \dots, x_L)$ be an irredundant AMC of length $L \ge 1$ with $s \ge 1$ non-squaring steps computing $N = x_L \ge 2$. Then $N \in \mathcal{E}_s$ (hence $\mathcal{P}_s \subseteq \mathcal{E}_s$ for every $s \ge 1$, since $\mathcal{E}_{s'} \subseteq \mathcal{E}_s$ for all $1 \le s' \le s$). In particular, this length-$s$ $\mathrm{P2E}$ representation has at most $2s - 1$ positive exponents; moreover, if $N$ is not a perfect square, then $d_s = 0$ and the program has at most $2s - 2$ positive exponents.*

*Proof.*
Let $1 = t_1 < t_2 < \dots < t_s \le L$ be all indices $i \in \{1, \dots, L\}$ such that step $i$ is a non-squaring step (note $t_1 = 1$ since $x_1 = 2 \neq x_0^2 = 1$). Set $y_0 := x_0 = 1$ and $y_r := x_{t_r}$ for $1 \le r \le s$, so $y_1 = x_1 = 2$.

For every $i \in \{0, 1, \dots, L\}$, we claim that $x_i = y_u^{2^a}$ for some $u \in \{0, \dots, s\}$ and $a \in \mathbb{Z}_{\ge 0}$, with $u < r$ whenever $i < t_r$:
- If $i = 0$, take $u = 0, a = 0$ ($x_0 = 1 = y_0^{2^0}$).
- If $i \ge 1$, let $u \in \{1, \dots, s\}$ be the largest index with $t_u \le i$. Every step $k \in \{t_u + 1, \dots, i\}$ is a pure squaring step $x_k = x_{k-1}^2$, so by induction $x_i = x_{t_u}^{2^{i - t_u}} = y_u^{2^{i - t_u}}$. If $i < t_r$, then $t_u \le i < t_r$, hence $u < r$.

For each $r \in \{2, \dots, s\}$, step $t_r$ computes $y_r = x_{t_r} = x_{j_r} *_r x_{k_r}$ with $0 \le j_r, k_r < t_r$ and $*_r \in \{+, \times\}$. Applying the claim to $j_r$ and $k_r$ gives $0 \le u_r, v_r < r$ and $a_r, b_r \in \mathbb{Z}_{\ge 0}$ such that $y_r = y_{u_r}^{2^{a_r}} *_r y_{v_r}^{2^{b_r}}$. Applying the claim to $i = L$ gives $N = x_L = y_s^{2^{d_s}}$ with $d_s = L - t_s \ge 0$.

There are $2(s - 1) + 1 = 2s - 1$ exponent entries in $(a_2, b_2, \dots, a_s, b_s, d_s)$. If $N$ is not a perfect square, then $N = y_s^{2^{d_s}}$ forces $d_s = 0$ (since $d_s \ge 1$ makes $N = (y_s^{2^{d_s - 1}})^2$ a square), leaving at most $2s - 2$ positive exponents. $\blacksquare$

---

## 4. The $2$-Adic Closure and Effective Valuation Bound

The key phenomenon is that repeated squaring $y \mapsto y^{2^a}$ acts contractively on $\mathbb{Z}_2$, collapsing every even residue to $0$ and every odd residue to $1$, while $\{+, \times\}$ preserves $\mathbb{Z}_{\ge 0}$. To make this completely elementary and effective, we allow symbolic exponent $\infty$ inside extended $\mathrm{P2E}$ programs.

**Definition 4.1 (Extended $\mathrm{P2E}$ Program).**
Define $\operatorname{pow}_2: \mathbb{Z}_{\ge 0} \times (\mathbb{Z}_{\ge 0} \cup \{\infty\}) \to \mathbb{Z}_{\ge 0}$ by
$$\operatorname{pow}_2(y, a) := \begin{cases} y^{2^a} & \text{if } a \in \mathbb{Z}_{\ge 0}, \\ 0 & \text{if } a = \infty \text{ and } y \text{ is even}, \\ 1 & \text{if } a = \infty \text{ and } y \text{ is odd}. \end{cases}$$
(Note $0^{2^a} = 0$ for all $a \in \mathbb{Z}_{\ge 0}$ since $2^a \ge 1$.) An *extended $\mathrm{P2E}$ program* of length $s \ge 1$ has the same skeleton $\mathcal{T} = ((u_r, v_r, *_r))_{r=2}^s$ as in Definition 3.1, with exponents $\vec{e} = (a_2, b_2, \dots, a_s, b_s, d_s) \in (\mathbb{Z}_{\ge 0} \cup \{\infty\})^{2s - 1}$, defining $y_0 = 1$, $y_1 = 2$,
$$y_r := \operatorname{pow}_2(y_{u_r}, a_r) *_r \operatorname{pow}_2(y_{v_r}, b_r) \qquad (2 \le r \le s),$$
and output $Y := \operatorname{pow}_2(y_s, d_s) \in \mathbb{Z}_{\ge 0}$. The *active exponent count* $q(\vec{e})$ is the number of entries of $\vec{e}$ lying in $\mathbb{Z}_{\ge 1}$ (i.e., finite and strictly positive).

**Lemma 4.1 ($2$-Adic Lifting Lemma).**
*For every odd integer $y$ and every integer $a \ge 1$, $y^{2^a} \equiv 1 \pmod{2^{a+2}}$.*

*Proof.*
We induct on $a \ge 1$. For $a = 1$, write $y = 2k + 1$; then $y^2 = 4k(k+1) + 1 \equiv 1 \pmod 8 = 2^{1+2}$ since $k(k+1)$ is even. For the inductive step, if $y^{2^a} = 1 + 2^{a+2} m$ with $m \in \mathbb{Z}$, then
$$y^{2^{a+1}} = (1 + 2^{a+2} m)^2 = 1 + 2^{a+3} m + 2^{2a + 4} m^2 \equiv 1 \pmod{2^{a+3}},$$
since $2a + 4 \ge a + 3$. $\blacksquare$

**Lemma 4.2 (Congruence Preservation under Exponent Collapse).**
*Let $H \ge 1$ be an integer, and let $y, \tilde{y} \in \mathbb{Z}_{\ge 0}$ satisfy $y \equiv \tilde{y} \pmod{2^H}$.*
1. *For every $a \in \mathbb{Z}_{\ge 0}$, $\operatorname{pow}_2(y, a) \equiv \operatorname{pow}_2(\tilde{y}, a) \pmod{2^H}$.*
2. *For every $a \in \mathbb{Z}_{\ge 0}$ with $a \ge H$, $\operatorname{pow}_2(y, a) \equiv \operatorname{pow}_2(\tilde{y}, \infty) \pmod{2^H}$.*
3. *$\operatorname{pow}_2(y, \infty) = \operatorname{pow}_2(\tilde{y}, \infty)$.*

*Proof.*
(1) Raising a congruence modulo $2^H$ to the positive integer power $2^a$ preserves it: $y^{2^a} \equiv \tilde{y}^{2^a} \pmod{2^H}$.
(3) Since $H \ge 1$ and $y \equiv \tilde{y} \pmod{2^H}$, $y$ and $\tilde{y}$ have the same parity, so $\operatorname{pow}_2(y, \infty) = \operatorname{pow}_2(\tilde{y}, \infty)$.
(2) Again $y$ and $\tilde{y}$ have the same parity.
- If $\tilde{y}$ is even, then $2 \mid y$, so $2^{2^a} \mid y^{2^a}$. Since $2^a > a \ge H$ (as $2^a \ge a + 1$ for all $a \ge 0$), $2^H \mid y^{2^a}$, so $\operatorname{pow}_2(y, a) = y^{2^a} \equiv 0 = \operatorname{pow}_2(\tilde{y}, \infty) \pmod{2^H}$.
- If $\tilde{y}$ is odd, then $y$ is odd and $a \ge H \ge 1$. By Lemma 4.1, $y^{2^a} \equiv 1 \pmod{2^{a+2}}$. Since $a + 2 > a \ge H$, $\operatorname{pow}_2(y, a) = y^{2^a} \equiv 1 = \operatorname{pow}_2(\tilde{y}, \infty) \pmod{2^H}$. $\blacksquare$

**Lemma 4.3 (Size Bound for Bounded-Exponent Extended $\mathrm{P2E}$ Programs).**
*Let $P$ be an extended $\mathrm{P2E}$ program of length $s \ge 1$ whose finite exponents all lie in $\{0, 1, \dots, B\}$ (for some $B \in \mathbb{Z}_{\ge 0}$), with registers $y_0, \dots, y_s$ and output $Y = \operatorname{pow}_2(y_s, d_s)$. Then:*
$$y_r \le 2^{2^{(r - 1)(B + 1)}} \quad (1 \le r \le s), \qquad Y \le 2^{2^{s(B + 1)}}.$$
*Moreover, if $d_s \in \{0, \infty\}$, then $Y \le 2^{2^{(s - 1)(B + 1)}}$.*

*Proof.*
Define $M_r := \max(2, y_0, y_1, \dots, y_r)$ for $1 \le r \le s$. We prove $M_r \le 2^{2^{(r-1)(B+1)}}$ by induction on $r$. For $r = 1$, $y_0 = 1, y_1 = 2$, so $M_1 = 2 = 2^{2^0}$. For $2 \le r \le s$, each operand $\operatorname{pow}_2(y_j, a)$ (with $j < r$) satisfies:
- if $a = \infty$, $\operatorname{pow}_2(y_j, \infty) \in \{0, 1\} \le M_{r-1}^{2^B}$;
- if $a \in \{0, \dots, B\}$, $\operatorname{pow}_2(y_j, a) = y_j^{2^a} \le M_{r-1}^{2^B}$.

Since $M_{r-1} \ge 2$ and $2^B + 1 \le 2 \cdot 2^B = 2^{B+1}$ for every $B \ge 0$, combining two operands bounded by $M_{r-1}^{2^B}$ yields:
- under $+$: $y_r \le 2 M_{r-1}^{2^B} \le M_{r-1}^{2^B + 1} \le M_{r-1}^{2^{B+1}}$;
- under $\times$: $y_r \le M_{r-1}^{2^B} \cdot M_{r-1}^{2^B} = M_{r-1}^{2^{B+1}}$.

Since $M_{r-1} \le M_{r-1}^{2^{B+1}}$, we obtain $M_r \le M_{r-1}^{2^{B+1}}$, and induction gives $M_r \le 2^{(2^{B+1})^{r-1}} = 2^{2^{(r-1)(B+1)}}$.
Finally, for $Y = \operatorname{pow}_2(y_s, d_s)$:
- if $d_s = \infty$, then $Y \le 1 < 2^{2^{(s-1)(B+1)}} \le 2^{2^{s(B+1)}}$;
- if $d_s = 0$, then $Y = y_s \le M_s \le 2^{2^{(s-1)(B+1)}}$;
- if $d_s \in \{0, \dots, B\}$, then $Y = y_s^{2^{d_s}} \le M_s^{2^B} \le 2^{2^{(s-1)(B+1) + B}} < 2^{2^{s(B+1)}}$. $\blacksquare$

**Theorem 2A (Effective $2$-Adic Valuation Bound).**
*For integers $s \ge 1$, $d \ge 1$, and $q \ge 0$, define $V_d(s, q) \in \mathbb{Z}_{\ge 1}$ recursively by*
$$V_d(s, 0) := 2^{s - 1} + d - 1, \qquad V_d(s, q) := 2^{s\,(V_d(s, q - 1) + 1)} + d - 1 \quad (q \ge 1).$$
*Then for every extended $\mathrm{P2E}$ program $P$ of length $s$ with active exponent count $q(P) \le q$ and output $Y \in \mathbb{Z}_{\ge 0}$,*
$$v_2(Y + d) \le V_d(s, q).$$

*Proof.*
First note two elementary integer facts:
- **(F1)** For all integers $A \ge 1$ and $d \ge 1$, $2^A + d < 2^{A + d}$. Indeed, $2^d \ge d + 1$, so $2^{A + d} - 2^A = 2^A (2^d - 1) \ge 2(2^d - 1) \ge 2d > d$. Consequently, any integer $Z$ with $1 \le Z \le 2^A + d$ satisfies $Z < 2^{A + d}$, hence $v_2(Z) \le A + d - 1$.
- **(F2)** For fixed $s \ge 1, d \ge 1$, the sequence $q \mapsto V_d(s, q)$ is strictly increasing: for $q \ge 1$, $V_d(s, q) = 2^{s(V_d(s, q-1) + 1)} + d - 1 \ge 2^{V_d(s, q-1) + 1} > V_d(s, q-1) + 1 > V_d(s, q-1)$ (using $2^x > x$ for all $x \ge 0$).

We prove the theorem by induction on $q \ge 0$. Note $Y \ge 0$ and $d \ge 1$ imply $Y + d \ge 1$, so $v_2(Y + d)$ is well-defined.

- *Base case ($q = 0$):* Every finite exponent of $P$ is $0$, so $d_s \in \{0, \infty\}$ and Lemma 4.3 with $B = 0$ yields $Y \le 2^{2^{s - 1}}$. Applying (F1) with $A = 2^{s-1} \ge 1$ to $Z = Y + d \in [1, 2^A + d]$ gives $v_2(Y + d) \le 2^{s - 1} + d - 1 = V_d(s, 0)$.

- *Inductive step ($q - 1 \to q$, $q \ge 1$):* If $q(P) \le q - 1$, then $v_2(Y + d) \le V_d(s, q - 1) < V_d(s, q)$ by the induction hypothesis and (F2). Assume now $q(P) = q \ge 1$, and let $e_{\max} \ge 1$ be the maximum of the $q$ finite positive exponents in $P$.
  - *Subcase 1 ($e_{\max} > V_d(s, q - 1)$):* Form an extended $\mathrm{P2E}$ program $\tilde{P}$ of length $s$ with the same skeleton by replacing every occurrence of $e_{\max}$ in $\vec{e}$ with $\infty$ and keeping all other entries unchanged. Since at least one finite positive entry is replaced, $q(\tilde{P}) \le q - 1$. Let $\tilde{y}_0, \dots, \tilde{y}_s, \tilde{Y} \in \mathbb{Z}_{\ge 0}$ be the registers and output of $\tilde{P}$. Setting $H := e_{\max} \ge 1$, we verify by induction on $r \in \{0, \dots, s\}$ that $y_r \equiv \tilde{y}_r \pmod{2^H}$:
    - $y_0 = \tilde{y}_0 = 1$ and $y_1 = \tilde{y}_1 = 2$.
    - For $2 \le r \le s$, each operand in $P$ either keeps its exponent $a \in \mathbb{Z}_{\ge 0}$ (Lemma 4.2(1)), keeps $\infty$ (Lemma 4.2(3)), or replaces $a = e_{\max} = H$ by $\infty$ (Lemma 4.2(2)); since $+, \times$ preserve congruence modulo $2^H$, $y_r \equiv \tilde{y}_r \pmod{2^H}$.

    The same argument at the output step gives $Y \equiv \tilde{Y} \pmod{2^H}$, hence $Y + d \equiv \tilde{Y} + d \pmod{2^H}$. By the induction hypothesis applied to $\tilde{P}$,
    $$v_2(\tilde{Y} + d) \le V_d(s, q - 1) < e_{\max} = H.$$
    Since $Y + d \equiv \tilde{Y} + d \pmod{2^H}$ and $v_2(\tilde{Y} + d) < H$, we conclude $v_2(Y + d) = v_2(\tilde{Y} + d) \le V_d(s, q - 1) < V_d(s, q)$.
  - *Subcase 2 ($e_{\max} \le V_d(s, q - 1)$):* Set $B := V_d(s, q - 1) \ge 0$. Every finite exponent of $P$ lies in $\{0, \dots, B\}$, so Lemma 4.3 yields $Y \le 2^{2^{s(B + 1)}}$. Applying (F1) with $A = 2^{s(B+1)} \ge 1$ gives
    $$v_2(Y + d) \le 2^{s(B + 1)} + d - 1 = V_d(s, q). \qquad \blacksquare$$

**Lemma 4.4 (Explicit Tower Majorization of $V_d(s, q)$).**
*For all integers $s \ge 1$, $d \ge 1$, and $q \ge 0$,*
$$V_d(s, q) < \frac{1}{2}\,\mathrm{tow}\!\left(q + \log^*(2s + 2d) + 1\right).$$

*Proof.*
Define $C_q := s\,(V_d(s, q) + 1)$ for $q \ge 0$. Since $s \ge 1$, $V_d(s, q) < V_d(s, q) + 1 \le C_q$. Note that $C_0 = s(2^{s-1} + d)$ and for every $q \ge 1$,
$$C_q = s\left(2^{C_{q-1}} + d\right).$$
Let $k := \log^*(2s + 2d)$ and $m := k + 1$. Since $2s + 2d \ge 4 > 2 = \mathrm{tow}(1)$, we have $k \ge 2$ and $m \ge 3$. Thus $T_0 := \mathrm{tow}(m) = 2^{\mathrm{tow}(k)} \ge 2^{2s + 2d} \ge 16$, and $\mathrm{tow}(m + r)$ is even for all $r \ge 0$. We prove $C_q \le \frac{1}{2}\mathrm{tow}(m + q)$ by induction on $q \ge 0$:

- *Base case ($q = 0$):* For every integer $x \ge 1$, we have $x \le 2^{x - 1}$ (checked at $x = 1$, and $2^x = 2 \cdot 2^{x-1} \ge 2x \ge x + 1$). Applying this to $s$ and $d$, and noting $2^a + 2^b \le 2 \cdot 2^{a+b} = 2^{a+b+1}$ for all $a, b \ge 0$, we obtain
  $$C_0 = s(2^{s-1} + d) \le 2^{s-1}(2^{s-1} + 2^{d-1}) \le 2^{s-1} \cdot 2^{s + d - 1} = 2^{2s + d - 2} < 2^{2s + 2d - 1} = \frac{1}{2} \cdot 2^{2s + 2d} \le \frac{1}{2}\mathrm{tow}(m).$$
- *Inductive step ($q - 1 \to q$, $q \ge 1$):* Write $T := \mathrm{tow}(m + q - 1) \ge T_0 \ge 2^{2s + 2d}$ (so $T$ is even). Because $2^{x - 1} \ge x$ for all $x \ge 4$ (base $2^3 = 8 \ge 4$; step $2^x \ge 2x \ge x + 1$) and $2s + 2d \ge 4$, we have
  $$\frac{T}{2} \ge 2^{2s + 2d - 1} \ge 2s + 2d.$$
  Hence $2^{T/2} \ge 2^{2s + 2d} = 4^s \cdot 4^d \ge \max(d, 4s)$ (as $4^x \ge 4x$ for all $x \ge 1$). Using the induction hypothesis $C_{q-1} \le T/2$, we deduce
  $$C_q = s\left(2^{C_{q-1}} + d\right) \le s\left(2^{T/2} + 2^{T/2}\right) = 2s \cdot 2^{T/2} \le \left(\frac{1}{2} \cdot 2^{T/2}\right) 2^{T/2} = \frac{1}{2} \cdot 2^T = \frac{1}{2}\mathrm{tow}(m + q).$$

Therefore $V_d(s, q) < C_q \le \frac{1}{2}\mathrm{tow}(q + \log^*(2s + 2d) + 1)$. $\blacksquare$

**Theorem 2B (Topological $2$-Adic Closure Theorem for $\mathcal{P}_s$).**
*For every integer $s \ge 1$, the closure $\overline{\mathcal{P}_s}^{\,\mathbb{Z}_2}$ of $\mathcal{P}_s$ in the $2$-adic integers $\mathbb{Z}_2$ satisfies*
$$\overline{\mathcal{P}_s}^{\,\mathbb{Z}_2} \subseteq \mathbb{Z}_{\ge 0}.$$
*Consequently, for every $\Lambda \in \mathbb{Z}_2 \setminus \mathbb{Z}_{\ge 0}$, there exists a finite constant $V_\Lambda(s) < \infty$ such that $v_2(N - \Lambda) \le V_\Lambda(s)$ for all $N \in \mathcal{P}_s$.*

*Proof.*
Let $\Lambda \in \overline{\mathcal{P}_s}^{\,\mathbb{Z}_2}$, and choose a sequence $(N_m)_{m \ge 1}$ in $\mathcal{P}_s$ converging to $\Lambda$ in $\mathbb{Z}_2$. By Lemma 3.1, each $N_m$ is computed by a $\mathrm{P2E}$ program of some length $s_m \in \{1, \dots, s\}$, skeleton $\mathcal{T}_m$, and exponent tuple $\vec{e}_m \in \mathbb{Z}_{\ge 0}^{2 s_m - 1}$.

Because there are only finitely many pairs $(s', \mathcal{T})$ with $1 \le s' \le s$, the pigeonhole principle yields an infinite subsequence on which $s_m = s_*$ and $\mathcal{T}_m = \mathcal{T}_*$ are constant. Since any sequence in $\mathbb{Z}_{\ge 0}$ has a subsequence that is either constant or diverges to $+\infty$, applying this inductively across the $2 s_* - 1$ coordinates of $\vec{e}_m$ yields an infinite subsequence $(m_t)_{t \ge 1}$ along which each exponent coordinate is either constant (equal to some $e \in \mathbb{Z}_{\ge 0}$) or diverges to $+\infty$.

Define an extended $\mathrm{P2E}$ program $\tilde{P}$ of length $s_*$ and skeleton $\mathcal{T}_*$ by keeping each constant exponent and setting each diverging exponent to $\infty$; let $\tilde{y}_0, \dots, \tilde{y}_{s_*}, \tilde{Y} \in \mathbb{Z}_{\ge 0}$ be its registers and output. Given any integer $M \ge 1$, choose $t_0(M)$ such that every diverging exponent coordinate satisfies $e(m_t) \ge M$ for all $t \ge t_0(M)$. For every $t \ge t_0(M)$, applying Lemma 4.2 with $H = M$ inductively on $r = 0, 1, \dots, s_*$ and at the output step shows $N_{m_t} \equiv \tilde{Y} \pmod{2^M}$. Thus $N_{m_t} \to \tilde{Y}$ in $\mathbb{Z}_2$. By uniqueness of limits in $\mathbb{Z}_2$, $\Lambda = \tilde{Y} \in \mathbb{Z}_{\ge 0}$.

Finally, if $\Lambda \in \mathbb{Z}_2 \setminus \mathbb{Z}_{\ge 0}$, then $\Lambda \notin \overline{\mathcal{P}_s}^{\,\mathbb{Z}_2}$, so $\inf_{N \in \mathcal{P}_s} 2^{-v_2(N - \Lambda)} > 0$, meaning $\sup_{N \in \mathcal{P}_s} v_2(N - \Lambda) < \infty$. $\blacksquare$

---

## 5. Main Separation Theorems

Combining Theorem 1, Lemma 3.1, Theorem 2A/2B, and Lemma 4.4 settles `arXiv:1212.2549v1` §4 unconditionally.

**Theorem 3 (Unconditional Unbounded Gap on $2^{2^n} - 1$ and $2^{2^n} - 2$).**
*For every integer $n \ge 2$ and each $d \in \{1, 2\}$,*
$$\tau(2^{2^n} - d) \le n + 2 \qquad \text{and} \qquad \tau_+(2^{2^n} - d) - \tau(2^{2^n} - d) \ge \left\lceil \frac{\log^*(n) - 20}{9} \right\rceil.$$
*In particular, $\lim_{n \to \infty} \big(\tau_+(2^{2^n} - d) - \tau(2^{2^n} - d)\big) = +\infty$. Moreover:*
1. *Defining the strictly increasing continuous function $\lambda^*: [1, \infty) \to [0, \infty)$ by $\lambda^*(\mathrm{tow}(k)) = k$ ($k \ge 0$) with linear interpolation on each interval $[\mathrm{tow}(k), \mathrm{tow}(k+1)]$, the strictly increasing continuous unbounded function $f: [3, \infty) \to \mathbb{R}$, $f(x) := \frac{\lambda^*(\log_2 \log_2(x + 1)) - 20}{9}$, satisfies $\tau_+(N_n) - \tau(N_n) \ge f(N_n)$ for all $n \ge 2$ where $N_n = 2^{2^n} - 1$. (Extracting a strictly increasing subsequence $(N_{n_j})_{j \ge 1}$ along which the integer gap $g_j := \tau_+(N_{n_j}) - \tau(N_{n_j})$ is strictly increasing and interpolating linearly between $(N_{n_j}, g_j)$ also yields a strictly increasing unbounded function $\tilde{f}$ satisfying literal equality $\tau_+(N_{n_j}) - \tau(N_{n_j}) = \tilde{f}(N_{n_j})$ for all $j \ge 1$.)*
2. *For every integer $k \ge 1$, setting $n_k := \mathrm{tow}(9k + 20)$, the explicit integer $N_{n_k} = 2^{2^{n_k}} - 1$ satisfies $\tau_+(N_{n_k}) - \tau(N_{n_k}) \ge k$.*

*Proof.*
Let $n \ge 2$, $d \in \{1, 2\}$, and $N := 2^{2^n} - d$.
- *SLP upper bound:* The SLP $a_0 = 1$, $a_1 = a_0 + a_0 = 2$, $a_{i+1} = a_i \cdot a_i = 2^{2^i}$ ($1 \le i \le n$), and $a_{n+2} = a_{n+1} - a_{d - 1} = 2^{2^n} - d$ has length $n + 2$, so $\tau(N) \le n + 2$.
- *Non-squareness and size:* Since $n \ge 2$, $2^n \ge 4$, so $N \ge 2^{2^n} - 2 \ge 2^{2^n - 1}$ (as $2^{2^n - 1} \ge 8 \ge 2$). Moreover, $2^{2^n} - 1 \equiv 3 \pmod 4$ and $v_2(2^{2^n} - 2) = 1$, so in neither case is $N$ a perfect square.
- *AMC lower bound:* By Lemma 1.1, let $P$ be an irredundant AMC of length $L = \tau_+(N)$ computing $N$, and write $L = n + c$. By Theorem 1, $c \ge 1$ and the number $s$ of non-squaring steps of $P$ satisfies $s \le 4c + 1$. By Lemma 3.1 (since $N$ is not a square), $N$ is computed by a $\mathrm{P2E}$ program of length $s$ with active exponent count $q \le 2s - 2$. Since $v_2(N + d) = v_2(2^{2^n}) = 2^n$, Theorem 2A and Lemma 4.4 give
  $$2^n = v_2(N + d) \le V_d(s, 2s - 2) < \frac{1}{2}\,\mathrm{tow}\!\left(2s - 1 + \log^*(2s + 2d)\right) < \mathrm{tow}\!\left(2s - 1 + \log^*(2s + 2d)\right).$$
  Writing $K := 2s - 1 + \log^*(2s + 2d) \ge 2$, the inequality $2^n < \mathrm{tow}(K) = 2^{\mathrm{tow}(K - 1)}$ implies $n < \mathrm{tow}(K - 1)$, whence by definition of $\log^*$,
  $$\log^*(n) \le K - 1 = 2s - 2 + \log^*(2s + 2d).$$
  Since $s \le 4c + 1$ and $d \le 2$, we have $2s - 2 \le 8c$ and $2s + 2d \le 8c + 6$. We claim $\mathrm{tow}(c + 2) \ge 8c + 6$ for every integer $c \ge 1$:
  - $c = 1$: $\mathrm{tow}(3) = 16 \ge 14$;
  - $c = 2$: $\mathrm{tow}(4) = 65536 \ge 22$;
  - $c \ge 2 \implies c + 1$: $\mathrm{tow}(c + 3) = 2^{\mathrm{tow}(c+2)} \ge 2^{8c + 6} > 8(c+1) + 6$ (since $2^x > x + 8$ for all $x \ge 4$).

  Therefore $\log^*(8c + 6) \le c + 2$, and hence
  $$\log^*(n) \le 8c + (c + 2) = 9c + 2.$$
  Since $\tau(N) \le n + 2$, the integer gap $g := \tau_+(N) - \tau(N) \ge (n + c) - (n + 2) = c - 2$ satisfies
  $$9g \ge 9c - 18 \ge \log^*(n) - 20 \implies g \ge \left\lceil \frac{\log^*(n) - 20}{9} \right\rceil.$$
- *Consequences (1) and (2):* For every integer $x \ge 1$, if $x = 1$ then $\lambda^*(1) = 0 = \log^*(1)$, and if $x \in (\mathrm{tow}(k), \mathrm{tow}(k+1)]$ ($k \ge 0$) then $\log^*(x) = k + 1$ while $\lambda^*(x) \in (k, k + 1]$, so $\lambda^*(x) \le \log^*(x)$ for every integer $x \ge 1$. Since $\log_2\log_2(N_n + 1) = n \in \mathbb{Z}_{\ge 2}$, we get $\tau_+(N_n) - \tau(N_n) \ge \frac{\log^*(n) - 20}{9} \ge \frac{\lambda^*(n) - 20}{9} = f(N_n)$. Finally, at $n_k = \mathrm{tow}(9k + 20)$, $\log^*(n_k) = 9k + 20$, giving $\tau_+(N_{n_k}) - \tau(N_{n_k}) \ge k$. $\blacksquare$

**Theorem 4 (General Families $2^{2^n} - d$ and $b^{2^n} - d$).**
1. *For every fixed integer $d \ge 1$ and every integer $n \ge 2$ such that $2^{2^n - 1} \ge d$,*
   $$\tau_+(2^{2^n} - d) - \tau(2^{2^n} - d) \ge \left\lceil \frac{\log^*(n) - 22 - \log^*(4d) - 9\tau(d)}{9} \right\rceil \longrightarrow +\infty \quad (n \to \infty).$$
2. *For every fixed odd integer $b \ge 3$, every fixed integer $d \ge 2$, and every integer $n \ge 2$ such that $b^{2^n} - d \ge 2^{2^n - 1}$,*
   $$\tau_+(b^{2^n} - d) - \tau(b^{2^n} - d) \ge \left\lceil \frac{\log^*(n) - 14 - \log^*(4d) - 9(\tau(b) + \tau(d))}{9} \right\rceil \longrightarrow +\infty \quad (n \to \infty).$$

*Proof.*
First we prove the helper inequality $\log^*(8c + 2 + 2d) \le c + 3 + \log^*(4d)$ for all integers $c \ge 1, d \ge 1$.
- If $8c + 2 \ge 2d$, then $8c + 2 + 2d \le 16c + 4$. We verify $\mathrm{tow}(c + 3) \ge 16c + 4$ for all $c \ge 1$: at $c = 1$, $\mathrm{tow}(4) = 65536 \ge 20$; inductively for $c \ge 1$, $\mathrm{tow}(c + 4) = 2^{\mathrm{tow}(c + 3)} \ge 2^{16c + 4} > 16(c + 1) + 4$ (as $2^x > x + 16$ for all $x \ge 20$). Thus $\log^*(8c + 2 + 2d) \le \log^*(16c + 4) \le c + 3 \le c + 3 + \log^*(4d)$.
- If $2d > 8c + 2$, then $8c + 2 + 2d < 4d$, so $\log^*(8c + 2 + 2d) \le \log^*(4d) \le c + 3 + \log^*(4d)$.

Now we prove both parts:
1. Let $N = 2^{2^n} - d \ge 2^{2^n - 1}$. Computing $2^{2^n}$ ($n+1$ steps), $d$ ($\tau(d)$ steps), and subtracting ($1$ step) gives $\tau(N) \le n + \tau(d) + 2$. Let $L = \tau_+(N) = n + c$. By Lemma 1.1 and Theorem 1, $c \ge 1$ and $s \le 4c + 1$. By Lemma 3.1 (with $q \le 2s - 1$), Theorem 2A, and Lemma 4.4,
   $$2^n = v_2(N + d) \le V_d(s, 2s - 1) < \mathrm{tow}\!\left(2s + \log^*(2s + 2d)\right).$$
   Thus $n < \mathrm{tow}(2s - 1 + \log^*(2s + 2d))$, giving
   $$\log^*(n) \le 2s - 1 + \log^*(2s + 2d) \le 8c + 1 + \log^*(8c + 2 + 2d) \le 9c + 4 + \log^*(4d).$$
   Since $\tau_+(N) - \tau(N) \ge c - (\tau(d) + 2)$, multiplying by $9$ gives $9(\tau_+(N) - \tau(N)) \ge \log^*(n) - 4 - \log^*(4d) - 9(\tau(d) + 2) = \log^*(n) - 22 - \log^*(4d) - 9\tau(d)$.
2. Let $N = b^{2^n} - d \ge 2^{2^n - 1}$, and set $d' := d - 1 \ge 1$. Computing $b$ ($\tau(b)$ steps), squaring $n$ times ($n$ steps), computing $d$ ($\tau(d)$ steps), and subtracting ($1$ step) gives $\tau(N) \le n + \tau(b) + \tau(d) + 1$. By Lemma 4.1 (since $b$ is odd and $n \ge 2$), $b^{2^n} \equiv 1 \pmod{2^{n+2}}$, so $v_2(N + d') = v_2(b^{2^n} - 1) \ge n + 2$. Writing $\tau_+(N) = n + c$, Theorem 1 gives $c \ge 1$ and $s \le 4c + 1$, and Theorem 2A + Lemma 4.4 give
   $$n < n + 2 \le v_2(N + d') \le V_{d'}(s, 2s - 1) < \mathrm{tow}\!\left(2s + \log^*(2s + 2d')\right).$$
   Hence
   $$\log^*(n) \le 2s + \log^*(2s + 2d') \le 8c + 2 + \log^*(8c + 2 + 2d) \le 9c + 5 + \log^*(4d).$$
   Since $\tau_+(N) - \tau(N) \ge c - (\tau(b) + \tau(d) + 1)$, multiplying by $9$ yields $9(\tau_+(N) - \tau(N)) \ge \log^*(n) - 5 - \log^*(4d) - 9(\tau(b) + \tau(d) + 1) = \log^*(n) - 14 - \log^*(4d) - 9(\tau(b) + \tau(d))$. $\blacksquare$

**Theorem 5 (General $2$-Adic Obstruction Criterion).**
*Let $(N_n)_{n \ge 1}$ be a sequence of positive integers such that there exist integer constants $n_0 \ge 2$ and $C \in \mathbb{Z}_{\ge 0}$ with $N_n \ge 2^{2^n - 1}$ and $\tau(N_n) \le n + C$ for all $n \ge n_0$. If $(N_n)$ converges in $\mathbb{Z}_2$ to some $\Lambda \in \mathbb{Z}_2 \setminus \mathbb{Z}_{\ge 0}$, then*
$$\lim_{n \to \infty} \big(\tau_+(N_n) - \tau(N_n)\big) = +\infty.$$

*Proof.*
Suppose for contradiction that there exist $M \in \mathbb{Z}_{\ge 0}$ and an infinite subset $I \subseteq \{n \ge n_0\}$ such that $\tau_+(N_n) - \tau(N_n) \le M$ for all $n \in I$. Then for every $n \in I$, $\tau_+(N_n) \le n + (C + M)$ with $C + M \in \mathbb{Z}_{\ge 0}$. By Lemma 1.1 and Theorem 1, setting $S := 4(C + M) + 1 \in \mathbb{Z}_{\ge 1}$, we have $N_n \in \mathcal{P}_S$ for all $n \in I$. Since $(N_n)_{n \in I}$ converges to $\Lambda$ in $\mathbb{Z}_2$, we obtain $\Lambda \in \overline{\mathcal{P}_S}^{\,\mathbb{Z}_2} \subseteq \mathbb{Z}_{\ge 0}$ by Theorem 2B, contradicting $\Lambda \notin \mathbb{Z}_{\ge 0}$. $\blacksquare$

---

## 6. Exact Small-$s$ Valuation Maxima via Finite-Ring Exhaustion

Because $\operatorname{pow}_2(x, a) \bmod 2^M$ stabilizes to $0$ (for even $x$, once $2^a \ge M$) or $1$ (for odd $x$, for $M \ge 3$, once $a \ge M - 2$), the projection $\mathcal{E}_s \bmod 2^M$ is **exactly** determined by a finite enumeration inside the ring $\mathbb{Z}/2^M \mathbb{Z}$ over all $a \in \mathbb{Z}_{\ge 0}$ simultaneously — missing no arbitrarily large exponent.

**Proposition 6 (Exact Values of $\max_{N \in \mathcal{E}_s} v_2(N + 1)$ for $s \le 4$).**
*Let $V_1^{\mathrm{P2E}}(s) := \max_{N \in \mathcal{E}_s} v_2(N + 1)$ and $V_1^*(s) := \max_{N \in \mathcal{P}_s} v_2(N + 1)$ (so $V_1^*(s) \le V_1^{\mathrm{P2E}}(s)$ by Lemma 3.1). Then:*
$$V_1^{\mathrm{P2E}}(1) = 0, \qquad V_1^{\mathrm{P2E}}(2) = 2, \qquad V_1^{\mathrm{P2E}}(3) = 3, \qquad V_1^{\mathrm{P2E}}(4) = 9,$$
*achieved in $\mathcal{E}_1, \mathcal{E}_2, \mathcal{E}_3, \mathcal{E}_4$ respectively by $2$ ($v_2(3) = 0$), $3 = 2 + 1$ ($v_2(4) = 2$), $7 = 3 + 2^2$ ($v_2(8) = 3$), and $390655 = 5^8 + (5 + 5^2)$ ($390656 = 2^9 \cdot 763$, $v_2 = 9$). Moreover, $V_1^*(1) = 0$, $V_1^*(2) = 2$, $V_1^*(3) = 3$ (achieved by the irredundant AMCs $(1, 2)$, $(1, 2, 3)$, and $(1, 2, 4, 5, 7)$ having $s = 1, 2, 3$ non-squaring steps respectively), and $V_1^*(4) \le 9$. Consequently, for every $n \ge 4$, no irredundant AMC with $s \le 4$ non-squaring steps (of any length) computes $2^{2^n} - 1$.*

*Proof.*
For any integer $y$ and any $d_s \ge 1$, $y^{2^{d_s}}$ is either even ($v_2(y^{2^{d_s}} + 1) = 0$) or $\equiv 1 \pmod 8$ ($v_2(y^{2^{d_s}} + 1) = 1$), so for $s \ge 2$ the maximum over $N = y_s^{2^{d_s}}$ is attained at $d_s = 0$ (and for $s = 1$, every $N = 2^{2^{d_1}}$ is even, so $v_2(N + 1) = 0$). Let $M = 12$. For any $x \in \mathbb{Z}/2^{12}\mathbb{Z}$, repeated squaring $x \mapsto x^2 \bmod 2^{12}$ reaches its fixed point within at most $10$ squarings ($0$ within $4$ squarings if $x$ is even since $2^{16} \equiv 0 \pmod{2^{12}}$, and $1$ within $10$ squarings if $x$ is odd by Lemma 4.1 with $a = 10$), producing the exact image $\{x^{2^a} \bmod 2^{12} : a \in \mathbb{Z}_{\ge 0}\}$. Since $\{+, \times\}$ commute with reduction modulo $2^{12}$, exhaustive enumeration of all length-$s$ $\mathrm{P2E}$ programs in $\mathbb{Z}/2^{12}\mathbb{Z}$ (executed deterministically in `verify.py`, Suite 5) computes the exact set of residues modulo $2^{12}$ of all outputs $y_s \in \mathcal{E}_s$ across all infinite exponent tuples, establishing $\max_{N \in \mathcal{E}_s} v_2(N + 1) \in \{0, 2, 3, 9\} < 12$ for $s = 1, 2, 3, 4$, matched by the explicit integer $\mathrm{P2E}$ witnesses above. The irredundant AMCs $(1, 2)$ ($s=1$), $(1, 2, 3)$ ($s=2$), and $(1, 2, 4, 5, 7)$ (where $4 = 2^2$ is a pure squaring and $2, 5 = 4 + 1, 7 = 5 + 2$ are the $s = 3$ non-squaring steps) show $V_1^*(s) = V_1^{\mathrm{P2E}}(s)$ for $s \in \{1, 2, 3\}$, while $V_1^*(4) \le V_1^{\mathrm{P2E}}(4) = 9$. For $n \ge 4$, $v_2((2^{2^n} - 1) + 1) = 2^n \ge 16 > 9 \ge V_1^*(4)$, so $2^{2^n} - 1 \notin \mathcal{E}_4 \supseteq \mathcal{P}_4$. $\blacksquare$

---

## 7. Scope Boundaries and Open Directions

1. **Tightening $\Omega(\log^* n)$ on $2^{2^n} - 1$:** While Proposition 6 and the Fermat doubling recursion $y_{2k} = y_{2k-2}(y_{2k-2} + 2)$ suggest that the true growth rate of $V_1^*(s)$ may be single-exponential $2^{\Theta(s)}$ (which would immediately yield $\tau_+(2^{2^n} - 1) - \tau(2^{2^n} - 1) = \Omega(n)$), beating the tower recurrence $V_1(s, q) \le 2^{s(V_1(s, q-1) + 1)}$ requires ruling out high-order $2$-adic coincidences $v_2(y_{s-1} \cdot b^{2^a} + 1) \gg \log y_{s-1}$ where $\log y_{s-1}$ is already exponentially large in $a$ — beyond standard $2$-adic Baker/Yu linear forms in logarithms.
2. **Main Question $\tau_+(n) \stackrel{?}{=} \tau(n)^{O(1)}$ (`arXiv:1212.2549v1`, §1.2):** Remains open. Any AMC of length $\ge 2\log_2\log_2 N$ need not execute pure squaring steps at all ($s = L$), so separating $\tau_+$ superpolynomially from $\tau$ requires a monotone lower-bound technique that does not rely on the size-versus-length squaring budget.

---

## 8. Mechanical Verification

Every pure-integer inequality, structural lemma, compression identity, $2$-adic collapse property, tower majorization, exact finite-ring exhaustion ($V_1^{\mathrm{P2E}}(1..4)$, $V_1^*(1..3)$, $V_1^*(4) \le 9$, and $V_2^{\mathrm{P2E}}(1..3)$), and adversarial negative test is verified in `verify.py` (pure Python standard library, zero floating-point / complex / `/` division operations, `-W error`-clean, with AST self-audit):

```bash
.venv/bin/python -W error -u targets/moreira-1997-amc-vs-slp/verify.py
```

*Label:* Written proof, internally verified on all exact algebraic/combinatorial lemmas and finite-ring small-$s$ obstructions (not external peer review).
