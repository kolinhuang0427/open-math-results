# Optimal Lower Bound on the Zero-Error Quantum Query Complexity of Balanced $\mathsf{NAND}$ Formulas and $\mathsf{OR}_M \circ \mathsf{AND}_N$

**Target:** `targets/ambainis-0903.1291-nand-zero-error`  
**Status Label:** Written proof, internally audited (blind Pro audit `audit-119` Pass 2 PASS in `AUDIT.md`; independent Gate 1 exact verifier `check-79` PASS in `notes/check-79-verify.py`; Gate 5 coordinator-verified; not externally peer reviewed).  
**Primary Sources:**
- Andris Ambainis, Andrew M. Childs, François Le Gall, and Seiichiro Tani, *"The quantum query complexity of certification"*, `arXiv:0903.1291` (`main.tex`, §Open questions L281–293), published in *Quantum Information & Computation* **10**(3–4):181–188, 2010 (`DOI:10.26421/qic10.3-4-1`).
- Harry Buhrman, Richard Cleve, Ronald de Wolf, and Christof Zalka, *"Bounds for small-error and zero-error quantum algorithms"*, `arXiv:cs/9904019` (`focs99.tex` L717–724), *Proc. 40th IEEE Symposium on Foundations of Computer Science (FOCS 1999)*, pp. 358–368 (`DOI:10.1109/sffcs.1999.814607`).

---

## 1. Problem Statement, Main Results, and Scope

### 1.1 Verbatim Open Problems

In Ambainis, Childs, Le Gall, and Tani (`arXiv:0903.1291` / *QIC* 2010, §Open questions, `main.tex` L289), the authors prove that finding a minimal $0$-certificate (resp. $1$-certificate) for a $d$-regular, $k$-level balanced $\mathsf{NAND}$ formula $F_{d,k}$ on $n = d^k$ variables has quantum query complexity $\tilde\Theta(d^{(k+1)/2})$ (resp. $\tilde\Theta(d^{k/2})$), and pose the following open question:

> *"Since a certificate can be used to verify the value of a formula with zero error in only $O(\sqrt n)$ queries, our result shows in particular that the zero-error quantum query complexity of evaluating a $d$-regular, $k$-level balanced $\mathsf{NAND}$ formula is $O(k^2 d^{(k+1)/2})$. However, the best known lower bound is $\Omega(d^{k/2})$, from the bounded-error case. Is there a faster quantum algorithm for evaluating a formula with zero error that does not work by producing a certificate? (More generally, the relationship between bounded- and zero-error quantum query complexity is poorly understood.)"*

For depth $k = 2$, $F_{d,2} = \mathsf{OR}_d \circ \mathsf{AND}_d$ on $N = d^2$ variables is the balanced two-level $\mathsf{AND}$-$\mathsf{OR}$ tree already left open ten years earlier by Buhrman, Cleve, de Wolf, and Zalka (`cs/9904019` / *FOCS 1999*, `focs99.tex` L717–724):

> *"If we consider a tree with $\sqrt{N}$ subtrees of $\sqrt{N}$ variables each, we would get $Q_0(f)\in O(N^{3/4})$ and $R_2(f)\in\Omega(N)$. The best lower bound we can prove here is $Q_0(f)\in\Omega(\sqrt{N})$. However, if we also require the quantum algorithm to output a certificate for $f$, we can prove a tight quantum lower bound of $\Omega(N^{3/4})$."*

### 1.2 Main Theorems

For integers $M, N \ge 1$, define $f_{M,N} := \mathsf{OR}_M \circ \mathsf{AND}_N : \{0,1\}^{M \times N} \to \{0,1\}$ by
$$f_{M,N}(x) := \bigvee_{i=1}^M \bigwedge_{j=1}^N x_{i,j},$$
and its De Morgan dual $g_{M,N} := \mathsf{AND}_M \circ \mathsf{OR}_N : \{0,1\}^{M \times N} \to \{0,1\}$ by $g_{M,N}(y) := \bigwedge_{i=1}^M \bigvee_{j=1}^N y_{i,j} = \neg f_{M,N}(\neg y)$. For integers $d \ge 2$ and $k \ge 0$, let $F_{d,k} : \{0,1\}^{d^k} \to \{0,1\}$ denote the $d$-regular, $k$-level balanced $\mathsf{NAND}$ formula on $n = d^k$ distinct Boolean variables: $F_{d,0}(x) = x$, and for $k \ge 1$,
$$F_{d,k}(x^{(1)}, \dots, x^{(d)}) := \mathsf{NAND}_d\big(F_{d,k-1}(x^{(1)}), \dots, F_{d,k-1}(x^{(d)})\big) = \neg\bigwedge_{i=1}^d F_{d,k-1}(x^{(i)}).$$

We establish four results answering both open questions in the negative: no zero-error quantum algorithm for $F_{d,k}$ can polynomially outperform certificate-finding, and for every constant depth $k \ge 1$ (including $k = 2$) the zero-error quantum query complexity is tightly $\Theta(d^{(k+1)/2})$.

---

**Theorem 1 (One-Sided Bounded Polynomial Degree of $\mathsf{OR}_M \circ \mathsf{AND}_N$).**  
*Let $M, N \ge 1$ be integers, let $0 < \epsilon \le \beta$, and set $\tilde\epsilon := \epsilon / \beta \in (0, 1]$. Suppose $p : \{0,1\}^{M \times N} \to \mathbb{R}$ is a real multilinear polynomial of total degree $D$ satisfying:*
1. *$p(x) = 0$ for all $x \in f_{M,N}^{-1}(1)$, and*
2. *$\epsilon \le p(x) \le \beta$ for all $x \in f_{M,N}^{-1}(0)$.*

*Then $D \ge M$, and for every $\delta \in (0, 1)$,*
$$\cosh^2\!\left(\frac{D - M}{2}\ln\frac{1 + \sqrt{\delta}}{1 - \sqrt{\delta}}\right) \;\ge\; \tilde\epsilon\left(\frac{N\delta}{1 - (1-\delta)^N}\right)^M. \tag{1}$$
*Consequently:*
1. *(Universal explicit bound, all $M, N \ge 1$ and $\tilde\epsilon \in (0, 1]$):*
   $$D \;>\; \frac{1}{4}\,\tilde\epsilon^{1/(2M)}\, M\sqrt{N}. \tag{2}$$
2. *(Sharp universal constant for $\tilde\epsilon = 1/2$, all $M, N \ge 1$):*
   $$D \;>\; \frac{1}{4}\, M\sqrt{N}. \tag{3}$$
3. *(Quantitative asymptotic bound, all $N \ge 8$):*
   - *For $\tilde\epsilon = 1/2$ and all $M \ge 1$, $N \ge 8$:*
     $$D \;>\; M + \left(1 - \frac{e^2}{N}\right)\frac{1}{e}\, M\sqrt{N}. \tag{4}$$
   - *For any $\tilde\epsilon \in (0, 1]$, all $N \ge 8$, and all $M > \frac{1}{2}\ln(1/\tilde\epsilon)$:*
     $$D \;>\; M + \left(1 - \frac{e^2}{N}\right)\left(1 - \frac{\ln(1/\tilde\epsilon)}{2M}\right)\frac{1}{e}\, M\sqrt{N}. \tag{5}$$

---

**Corollary 2 (Exact Zero-Error and One-Sided-Error Quantum Query Complexity of $\mathsf{OR}_M \circ \mathsf{AND}_N$).**  
*Let $Q_0(f)$ denote worst-case three-outcome zero-error quantum query complexity ($\Pr[\text{output }\bot] \le 1/2$, zero error), let $Q_0^{\mathrm{exp}}(f)$ denote expected-query zero-error quantum query complexity, let $Q_{1,\epsilon}(g)$ denote one-sided-error quantum query complexity with zero false positives and acceptance probability $\ge \epsilon$ on every $1$-input, and let $\widehat{\mathrm{osdeg}}_\varepsilon(f)$ denote the one-sided-error $\varepsilon$-approximate bounded-polynomial degree of Kayal–Laplante–Larroque–Prūsis–Vihrovs (`arXiv:2609.26757`). Then for all integers $M, N \ge 1$:*
1. *(One-sided-error lower bound and strong direct product for $\mathsf{AND}_M \circ \mathsf{OR}_N$):*
   $$Q_{1,\epsilon}(\mathsf{AND}_M \circ \mathsf{OR}_N) \;>\; \frac{1}{8}\,\epsilon^{1/(2M)}\, M\sqrt{N}.$$
   *Equivalently, every $T$-query zero-false-positive quantum algorithm for $\mathsf{AND}_M \circ \mathsf{OR}_N$ with $T \le \alpha M\sqrt{N}$ ($\alpha \in (0, 1/8)$) has worst-case acceptance probability on $1$-inputs strictly less than $(8\alpha)^{2M} = 2^{-\Omega(M)}$. For $\epsilon = 1/2$, $Q_{1,1/2}(\mathsf{AND}_M \circ \mathsf{OR}_N) = \Theta(M\sqrt{N})$.*
2. *(Exact zero-error quantum query complexity):*
   $$\max\!\left(\frac{1}{8} M\sqrt{N},\; N\right) \;\le\; Q_0(\mathsf{OR}_M \circ \mathsf{AND}_N) \;=\; \Theta\big(M\sqrt{N} + N\big),$$
   $$\max\!\left(\frac{1}{16} M\sqrt{N},\; N\right) \;\le\; Q_0^{\mathrm{exp}}(\mathsf{OR}_M \circ \mathsf{AND}_N) \;=\; \Theta\big(M\sqrt{N} + N\big).$$
   *The identical $\Theta(M\sqrt{N} + N)$ bounds hold for $\mathsf{AND}_M \circ \mathsf{OR}_N$ by duality.*
3. *(Exact one-sided-error approximate bounded-polynomial degree):* *For every $\varepsilon \in (0, 1)$,*
   $$\max\!\left(\frac{1}{4}(1-\varepsilon)^{1/(2M)} M\sqrt{N},\; N\right) \;\le\; \widehat{\mathrm{osdeg}}_\varepsilon(\mathsf{OR}_M \circ \mathsf{AND}_N) \;\le\; O\!\left(\log\!\left(\frac{2}{\varepsilon}\right)\big(M\sqrt{N} + N\big)\right).$$

---

**Theorem 3 (Zero-Error Quantum Query Complexity of Balanced $\mathsf{NAND}$ Formulas $F_{d,k}$).**  
*For all integers $d \ge 2$ and $k \ge 1$:*
1. *(Odd depth $k = 2r + 1$, $r \ge 0$):* *$F_{d,k}$ contains $\mathsf{NAND}_{d^{(k+1)/2}}$ as a variable restriction, whence*
   $$Q_0(F_{d,k}) \;\ge\; d^{(k+1)/2} \qquad\text{and}\qquad Q_0^{\mathrm{exp}}(F_{d,k}) \;\ge\; d^{(k+1)/2}.$$
2. *(Even depth $k = 2r$, $r \ge 1$):* *$F_{d,k}$ contains $\mathsf{OR}_{d^{k/2}} \circ \mathsf{AND}_d$ as a variable restriction, whence*
   $$Q_0(F_{d,k}) \;>\; \frac{1}{8}\, d^{(k+1)/2} \qquad\text{and}\qquad Q_0^{\mathrm{exp}}(F_{d,k}) \;>\; \frac{1}{16}\, d^{(k+1)/2}.$$
   *Moreover, as $d \to \infty$ (uniformly over all even $k \ge 2$),*
   $$Q_0(F_{d,k}) \;\ge\; \left(\frac{1}{2e} - o(1)\right) d^{(k+1)/2} \qquad\text{and}\qquad Q_0^{\mathrm{exp}}(F_{d,k}) \;\ge\; \left(\frac{1}{2e} - o(1)\right) d^{(k+1)/2}.$$

*Combined with the certification upper bound of Ambainis–Childs–Le Gall–Tani (`arXiv:0903.1291` / *QIC* 2010, Theorem 1 & Lemma 2), for all $d \ge 2$ and $k \ge 1$,*
$$\Omega\!\left(d^{(k+1)/2}\right) \;\le\; Q_0(F_{d,k}) \;\le\; O\!\left(k\left(1 + k\frac{\log d}{\sqrt{d}}\right) d^{(k+1)/2}\right) \;\subseteq\; O\!\left(k^2 d^{(k+1)/2}\right).$$
*In particular:*
- *For $k = 2$ ($F_{d,2} = \mathsf{OR}_d \circ \mathsf{AND}_d$, $n = d^2$): $Q_0(F_{d,2}) = \Theta(d^{3/2}) = \Theta(n^{3/4})$.*
- *For every constant depth $k \ge 1$: $Q_0(F_{d,k}) = \Theta(d^{(k+1)/2}) = \Theta(n^{(k+1)/(2k)})$.*

---

**Corollary 4 (Simultaneous Polynomial Separation of $Q_0$ and $\widehat{\mathrm{osdeg}}$ from $Q$, $\mathrm{rdeg}$, and Operational Certification).**  
*On $F_{d,2} = \mathsf{OR}_d \circ \mathsf{AND}_d$ ($n = d^2$ variables),*
$$Q(F_{d,2}) = \Theta(d), \quad \widetilde{\deg}(F_{d,2}) = \Theta(d), \quad \mathrm{rdeg}(F_{d,2}) = d, \quad Q_0^{\mathrm{cert}}(F_{d,2}) = Q_E^{\mathrm{cert}}(F_{d,2}) = \Theta(d),$$
*whereas*
$$\widehat{\mathrm{osdeg}}_{1/2}(F_{d,2}) = \Theta(d^{3/2}) \qquad\text{and}\qquad Q_0(F_{d,2}) = \Theta(d^{3/2}).$$

---

### 1.3 Scope Boundary and Relationship to Prior Work

- **Explicit Scope Boundary:** Theorem 3 resolves the polynomial gap $[\Omega(d^{k/2}),\, O(k^2 d^{(k+1)/2})]$ of Ambainis–Childs–Le Gall–Tani (`arXiv:0903.1291` / *QIC* 2010, §Open questions L289) by establishing the matching $\Omega(d^{(k+1)/2})$ lower bound uniformly for all $d \ge 2, k \ge 1$ — closing $Q_0(F_{d,k}) = \Theta(d^{(k+1)/2})$ completely for $k = 2$ and for every constant depth $k \ge 1$, and settling Buhrman–Cleve–de Wolf–Zalka (`cs/9904019` / *FOCS 1999*). For **growing** depth $k = \omega(1)$ (for example, constant degree $d = 2$ with $k = \log_2 n$), the polylogarithmic $O(k^2)$ gap between $\Omega(d^{(k+1)/2})$ and ACLT's $O(k(1 + k\frac{\log d}{\sqrt{d}})d^{(k+1)/2})$ upper bound (ACLT's separate first open question at L287 regarding constant-degree formulas) remains open and is not claimed to be closed here.
- **Comparison with Prior Polynomial Bounds:**
  - *Buhrman–Cleve–de Wolf–Zalka (1999, `cs/9904019` / `DOI:10.1109/sffcs.1999.814607`):* Established $Q_0(\mathsf{AND}_{N^{1/3}} \circ \mathsf{OR}_{N^{2/3}}) = \Theta(N^{2/3})$ via sensitivity (matching $M\sqrt{N_{\mathrm{in}}} + N_{\mathrm{in}} = N^{2/3}$), and explicitly left $Q_0(\mathsf{OR}_{\sqrt{N}} \circ \mathsf{AND}_{\sqrt{N}}) \in [\Omega(\sqrt{N}), O(N^{3/4})]$ open.
  - *Klauck–Špalek–de Wolf (`quant-ph/0402123`, *FOCS 2004* / *SIAM J. Comput.* 2007) and Ambainis–Špalek–de Wolf (`quant-ph/0511200`, *STOC 2006* / *Algorithmica* 2009):* Proved strong direct product theorems for the **multi-output** $k$-bit vector problem $\mathsf{OR}_n^{(k)}$ (and $k$-fold threshold functions) by reducing via a random permutation to $k$-threshold on $\{0, \dots, kn\}$ and applying partial factorization together with the non-explicit Coppersmith–Rivlin (1992) discrete-to-continuous lemma. Neither work addressed the single-bit functions $\mathsf{OR}_M \circ \mathsf{AND}_N$, $\mathsf{AND}_M \circ \mathsf{OR}_N$, or $Q_0(F_{d,k})$ (indeed, Ambainis–Childs–Le Gall–Tani explicitly cited `KSW07` while leaving $Q_0(F_{d,k})$ open). By taking the **continuous** Bernoulli expectation $G(u) = \mathbb{E}_{X \sim \mathrm{Bern}(u)^{MN}}[p(X)]$, Theorem 1 directly obtains a polynomial bounded on the entire interval $[0, 1]$, bypassing both random-permutation $e^{-M}$ loss and Coppersmith–Rivlin completely and yielding explicit sharp constants valid for every $M, N \ge 1$.
  - *Kayal–Laplante–Larroque–Prūsis–Vihrovs (Sep 2026, `arXiv:2609.26757` / `ECCC TR26-206`):* Introduced operational certification $Q_0^{\mathrm{cert}} = Q_E^{\mathrm{cert}}$ and one-sided-error approximate bounded-polynomial degree $\widehat{\mathrm{osdeg}}_\varepsilon$ as lower bounds on $Q_0$ (Theorem 8), and separated $Q_0$ from $Q$ and $\mathrm{rdeg}$ on a different function $\mathsf{AND}_m \circ \neg\mathsf{Exact}_{1,m}$ (Theorem 10). Their Proposition 52 analyzes only $\deg, \deg^{\mathrm{cert}}, \widetilde{\deg}, \widetilde{\deg}^{\mathrm{cert}}$ of `Tribes` and does not bound $\widehat{\mathrm{osdeg}}(\mathsf{OR}_M \circ \mathsf{AND}_N)$ or $Q_0(F_{d,k})$. Corollary 2 determines $\widehat{\mathrm{osdeg}}_\varepsilon(\mathsf{OR}_M \circ \mathsf{AND}_N)$ tightly, and Corollary 4 shows that on $F_{d,2}$, $\widehat{\mathrm{osdeg}}_{1/2}$ and $Q_0$ strictly exceed even operational certification $Q_0^{\mathrm{cert}} = Q_E^{\mathrm{cert}}$ by a polynomial factor $\Theta(d^{1/2})$.

---

## 2. Preliminaries: Quantum Query Models and Polynomial Degree

### 2.1 Definitions of Query Models and Polynomial Measures

Let $f : \{0, 1\}^n \to \{0, 1\}$ be a Boolean function. A quantum query algorithm accesses an input $x \in \{0, 1\}^n$ via the standard oracle $O_x |i, b, w\rangle = |i, b \oplus x_i, w\rangle$ for $i \in \{1, \dots, n\}$, $b \in \{0, 1\}$, and workspace $w$ (equivalently, the phase oracle $O_x^{\mathrm{phase}} |i, w\rangle = (-1)^{x_i} |i, w\rangle$ with null index $x_0 := 0$). Note that even without an explicit null index $i = 0$, the bit-flip oracle satisfies $O_x |1, +, w\rangle = |1, +, w\rangle$ for $|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$, providing a query-independent identity ("null query") action.

- **Worst-case three-outcome zero-error complexity $Q_0(f)$:** The minimum integer $T \ge 0$ such that there exists a quantum algorithm making at most $T$ queries (in the worst case) and outputting a value in $\{0, 1, \bot\}$ satisfying, for every $x \in \{0, 1\}^n$:
  $$\Pr[\mathcal{A}(x) = 1 - f(x)] = 0 \qquad\text{and}\qquad \Pr[\mathcal{A}(x) = f(x)] \ge \frac{1}{2}.$$
- **Expected-query zero-error complexity $Q_0^{\mathrm{exp}}(f)$:** The infimum of $T_{\mathrm{exp}} \ge 0$ over all quantum query algorithms (allowing intermediate measurements, classical randomness, and adaptive halting) that on every $x \in \{0, 1\}^n$ halt with probability $1$, always output $f(x)$ (zero error), and satisfy $\mathbb{E}[Q(x)] \le T_{\mathrm{exp}}$, where $Q(x) \in \mathbb{Z}_{\ge 0}$ is the random number of oracle queries made on input $x$.
- **One-sided-error quantum query complexity $Q_{1,\epsilon}(f)$:** For $\epsilon \in (0, 1]$, the minimum integer $T \ge 0$ such that there exists a worst-case $T$-query quantum algorithm outputting a bit in $\{0, 1\}$ satisfying $\Pr[\mathcal{A}(x) = 1] = 0$ for all $x \in f^{-1}(0)$ (zero false positives) and $\Pr[\mathcal{A}(x) = 1] \ge \epsilon$ for all $x \in f^{-1}(1)$.
- **One-sided-error approximate bounded-polynomial degree $\widehat{\mathrm{osdeg}}_\varepsilon(f)$ (`arXiv:2609.26757`):** For $\varepsilon \in (0, 1)$, let $\widehat{\mathrm{osdeg}}_\varepsilon^0(f)$ be the minimum degree of a real multilinear polynomial $P$ on $\{0, 1\}^n$ with $P(x) = 0$ for all $x \in f^{-1}(0)$ and $P(x) \in [1-\varepsilon, 1]$ for all $x \in f^{-1}(1)$; let $\widehat{\mathrm{osdeg}}_\varepsilon^1(f)$ be the minimum degree of a real multilinear polynomial $P$ with $P(x) = 1$ for all $x \in f^{-1}(1)$ and $P(x) \in [0, \varepsilon]$ for all $x \in f^{-1}(0)$; and define $\widehat{\mathrm{osdeg}}_\varepsilon(f) := \max\big(\widehat{\mathrm{osdeg}}_\varepsilon^0(f),\, \widehat{\mathrm{osdeg}}_\varepsilon^1(f)\big)$.
- **Comparison measures used in Corollary 4:** $Q(f)$ is bounded-error (error $\le 1/3$) quantum query complexity; $\widetilde{\deg}(f)$ is $1/3$-approximate polynomial degree ($\min\{\deg(P) : |P(x) - f(x)| \le 1/3\ \forall x\}$); $\mathrm{ndeg}(f)$ is nondeterministic polynomial degree ($\min\{\deg(P) : P(x) \ne 0 \iff f(x) = 1\}$); $\mathrm{rdeg}(f) := \max(\mathrm{ndeg}(f), \mathrm{ndeg}(\neg f))$ is rational degree (`arXiv:2609.26757`); and $Q_0^{\mathrm{cert}}(f), Q_E^{\mathrm{cert}}(f), D^{\mathrm{cert}}(f)$ are operational zero-error quantum, exact quantum, and deterministic certification complexities (`arXiv:2609.26757`: $\max_{z \in \{0,1\}^n}$ of the query complexity of distinguishing $z$ from $f^{-1}(1 - f(z))$ in the corresponding model, with $D^{\mathrm{cert}}(f) = C(f)$, the standard classical certificate complexity).

### 2.2 Polynomial Representation, Markov Truncation, and Restrictions

**Lemma 2.1 (Polynomial Method, Markov Truncation, and Restriction Monotonicity).**  
*Let $f : \{0, 1\}^n \to \{0, 1\}$ be any Boolean function.*
1. *(Beals–Buhrman–Cleve–Mosca–de Wolf 1998, Lemmas 4.1–4.2 + Deferred Measurement):* *Every quantum query algorithm (even allowing arbitrary intermediate measurements, classical randomness, and adaptive halting) that makes at most $T$ oracle queries in the worst case induces (for each fixed realization $\omega$ of any classical randomness, or in a single finite-dimensional dilation when the classical randomness is finite) a finite-dimensional unitary $T$-query algorithm with final state $|\psi_T(x)\rangle = \sum_{z \in Z} \alpha_z(x) |z\rangle$ and a partition $Z = \bigsqcup_b Z_b$ over output symbols $b$ such that:*
   - *each basis amplitude $\alpha_z(x)$ is a complex multilinear polynomial in $(x_1, \dots, x_n)$ of total degree at most $T$;*
   - *each outcome probability $p_b(x) = \Pr[\mathcal{A}(x) = b] = \mathbb{E}_\omega\big[\sum_{z \in Z_b} |\alpha_z^{(\omega)}(x)|^2\big]$ is a real multilinear polynomial in $(x_1, \dots, x_n)$ of total degree at most $2T$.*
2. *(Expected-to-worst-case Markov truncation):* *For every real $\gamma > 1$, any expected-query zero-error algorithm with expected cost $\le T_{\mathrm{exp}}$ on every input can be truncated at $T := \lfloor \gamma T_{\mathrm{exp}} \rfloor$ queries (outputting $\bot$ if not halted after $T$ queries) to yield a worst-case $T$-query zero-error algorithm with $\Pr[\text{output } f(x)] > 1 - \frac{1}{\gamma}$ on every $x \in \{0, 1\}^n$. In particular ($\gamma = 2$),*
   $$Q_0(f) \;\le\; \lfloor 2 Q_0^{\mathrm{exp}}(f) \rfloor \;\le\; 2 Q_0^{\mathrm{exp}}(f).$$
3. *(Monotonicity under variable restrictions):* *If $g$ is obtained from $f$ by fixing a subset of variables $S \subseteq [n]$ to constants $c_i \in \{0, 1\}$ ($i \in S$), then $Q_0(g) \le Q_0(f)$, $Q_0^{\mathrm{exp}}(g) \le Q_0^{\mathrm{exp}}(f)$, $Q_{1,\epsilon}(g) \le Q_{1,\epsilon}(f)$, and $\widehat{\mathrm{osdeg}}_\varepsilon(g) \le \widehat{\mathrm{osdeg}}_\varepsilon(f)$.*

*Proof.*  
(1) Condition on any fixed realization $\omega$ of any classical random coins (for finite randomness, coins may equivalently be initialized in superposition on fresh ancillas). Within each fixed-coin run, the algorithm uses a finite-dimensional workspace and finitely many rounds between queries; by the Principle of Deferred Measurement (and Naimark dilation for any intermediate POVM), each intermediate measurement is replaced by an isometry copying the measured register into a fresh, subsequently untouched ancilla register followed by coherent classically controlled unitaries, and once a branch reaches a "halted" flag qubit $|1\rangle$, each remaining query slot routes the oracle input to the null-query state ($|0, b, w\rangle$ or $|1, +, w\rangle$). Thus the final state for fixed $\omega$ has the form $|\psi_T^{(\omega)}(x)\rangle = U_T^{(\omega)} O_x \cdots U_1^{(\omega)} O_x U_0^{(\omega)} |0\rangle$ with input-independent unitaries $U_0^{(\omega)}, \dots, U_T^{(\omega)}$ and preserves all conditional output probabilities $p_b^{(\omega)}(x)$ identically. By induction on $t = 0, \dots, T$: at $t = 0$, the amplitudes of $U_0^{(\omega)}|0\rangle$ are constants (degree $0$). Applying $O_x$ maps the amplitude of $|i, b, w\rangle$ ($i \ge 1$) to $(1 - x_i)\alpha_{i,b,w}^{(t-1)}(x) + x_i \alpha_{i,1-b,w}^{(t-1)}(x)$ (and leaves null-query amplitudes unchanged); reducing $x_i^2 = x_i$ on $\{0, 1\}^n$ gives multilinear polynomials of degree at most $t$. Applying $U_t^{(\omega)}$ forms $\mathbb{C}$-linear combinations, preserving max degree $\le t$. Hence $p_b^{(\omega)}(x) = \sum_{z \in Z_b} \alpha_z^{(\omega)}(x)\overline{\alpha_z^{(\omega)}(x)}$ reduces modulo $x_i^2 = x_i$ to a real multilinear polynomial of degree at most $2T$, and averaging over $\omega$ preserves membership in the finite-dimensional vector space of real multilinear polynomials of degree at most $2T$.

(2) Let $Q(x) \in \mathbb{Z}_{\ge 0}$ be the number of queries made by the expected-query algorithm on input $x$, with $\mathbb{E}[Q(x)] \le T_{\mathrm{exp}}$. Put $T := \lfloor \gamma T_{\mathrm{exp}} \rfloor \in \mathbb{Z}_{\ge 0}$. Then $T + 1 > \gamma T_{\mathrm{exp}}$ strictly (including when $T_{\mathrm{exp}} = 0$, where $T = 0$ and $T + 1 = 1 > 0$). Since $Q(x)$ is integer-valued, the event $\{Q(x) > T\}$ coincides with $\{Q(x) \ge T + 1\}$. By Markov's inequality,
$$\Pr[\text{output } \bot \text{ on } x] = \Pr[Q(x) \ge T + 1] \;\le\; \frac{\mathbb{E}[Q(x)]}{T + 1} \;\le\; \frac{T_{\mathrm{exp}}}{T + 1} \;<\; \frac{1}{\gamma}.$$
Whenever the algorithm halts within $T$ queries it outputs $f(x)$ with zero error, so $\Pr[\text{output } f(x)] > 1 - 1/\gamma$ and $\Pr[\text{output } 1 - f(x)] = 0$. Setting $\gamma = 2$ yields $Q_0(f) \le \lfloor 2 T_{\mathrm{exp}} \rfloor$; taking the infimum over $T_{\mathrm{exp}}$ (since $Q_0(f)$ is an integer and $2 Q_0^{\mathrm{exp}}(f) \ge Q_0(f)$) gives $Q_0(f) \le \lfloor 2 Q_0^{\mathrm{exp}}(f) \rfloor \le 2 Q_0^{\mathrm{exp}}(f)$.

(3) One oracle query $O_{x(y)}$ to the restricted input $x(y)$ (where $x_i = c_i$ for $i \in S$ and $x_i = y_i$ for $i \notin S$) is simulated using exactly one oracle query $O_y$ to the free variables: apply an input-independent unitary that, controlled on $i \in S$, maps $|i, b, w\rangle \mapsto |i, b \oplus c_i, w\rangle$ and swaps the oracle wire to the null-query state; apply $O_y$; then uncompute the swap. Thus any query algorithm for $f$ induces one for $g$ with identical (or smaller) query count on every input. Similarly, substituting $x_i = c_i$ into a multilinear polynomial cannot increase its total degree. $\square$

---

**Lemma 2.2 (Exact Zero-Error Lower Bound for $\mathsf{AND}_L$ and $\mathsf{NAND}_L$; BBCMW98 Prop. 6.1).**  
*For every integer $L \ge 1$ and every $\varepsilon \in (0, 1)$,*
$$Q_0(\mathsf{AND}_L) = Q_0^{\mathrm{exp}}(\mathsf{AND}_L) = Q_0(\mathsf{NAND}_L) = Q_0^{\mathrm{exp}}(\mathsf{NAND}_L) = L,$$
*and $\widehat{\mathrm{osdeg}}_\varepsilon^0(\mathsf{AND}_L) = L$.*

*Proof.*  
The upper bound $L$ is trivial by querying all $L$ variables classically. Since $\mathsf{NAND}_L = \neg\mathsf{AND}_L$, it suffices to prove the lower bounds for $\mathsf{AND}_L$.

First, let $\mathcal{A}$ be any worst-case $T$-query quantum algorithm on $\{0, 1\}^L$ such that $\Pr[\mathcal{A}(x) = 1] = 0$ for all $x \in \{0, 1\}^L \setminus \{1^L\}$ and $\Pr[\mathcal{A}(1^L) = 1] > 0$. By Lemma 2.1(1), $\Pr[\mathcal{A}(x) = 1] = \sum_{z \in Z_1} |\alpha_z(x)|^2$, where each $\alpha_z(x)$ is a complex multilinear polynomial of degree at most $T$. Because $\sum_{z \in Z_1} |\alpha_z(1^L)|^2 > 0$, there exists $z^* \in Z_1$ with $c := \alpha_{z^*}(1^L) \ne 0$. For every $x \ne 1^L$, non-negativity of $|\alpha_z(x)|^2$ and $\sum_{z \in Z_1} |\alpha_z(x)|^2 = 0$ imply $\alpha_{z^*}(x) = 0$. The $2^L$ multilinear monomials $\{\prod_{j \in S} x_j : S \subseteq [L]\}$ form a basis for the $2^L$-dimensional vector space of all functions $\{0, 1\}^L \to \mathbb{C}$, so the unique multilinear polynomial agreeing with $\alpha_{z^*}$ on $\{0, 1\}^L$ is $c \prod_{j=1}^L x_j$, which has degree $L$. Hence $T \ge \deg(\alpha_{z^*}) = L$. In particular, $Q_0(\mathsf{AND}_L) \ge L$.

Second, let $\mathcal{A}$ be any expected-query zero-error quantum algorithm for $\mathsf{AND}_L$, and let $Q(1^L) \in \mathbb{Z}_{\ge 0}$ be the number of queries it makes on $1^L$. If $\Pr[Q(1^L) \le L - 1] > 0$, then truncating $\mathcal{A}$ after $L - 1$ queries (outputting $\bot$ if not halted) yields a worst-case $(L - 1)$-query algorithm that outputs $1$ with probability $0$ on all $x \ne 1^L$ and with probability $\Pr[Q(1^L) \le L - 1] > 0$ on $1^L$, contradicting the paragraph above ($L - 1 \ge L$). Therefore $\Pr[Q(1^L) \ge L] = 1$, whence $\mathbb{E}[Q(1^L)] \ge L$ and $Q_0^{\mathrm{exp}}(\mathsf{AND}_L) \ge L$.

Finally, any real multilinear polynomial $P$ witnessing $\widehat{\mathrm{osdeg}}_\varepsilon^0(\mathsf{AND}_L)$ satisfies $P(x) = 0$ for all $x \ne 1^L$ and $P(1^L) \ge 1 - \varepsilon > 0$, so by uniqueness $P(x) = P(1^L)\prod_{j=1}^L x_j$ has degree $L$. $\square$

---

## 3. Chebyshev Growth Bound and Proof of Theorem 1

### 3.1 Self-Contained Chebyshev Extremal Lemma and Elementary Estimates

Recall that the Chebyshev polynomials of the first kind $T_m \in \mathbb{Z}[z]$ ($m \ge 0$) are defined recursively by $T_0(z) = 1$, $T_1(z) = z$, and $T_{m+1}(z) = 2z T_m(z) - T_{m-1}(z)$ for $m \ge 1$.

**Lemma 3.1 (Chebyshev Identities and Extremal Growth Bound).**  
*For every integer $m \ge 0$:*
1. *For all $\theta \in \mathbb{R}$, $T_m(\cos\theta) = \cos(m\theta)$.*
2. *For all real $w > 0$, $T_m\!\left(\frac{w + w^{-1}}{2}\right) = \frac{w^m + w^{-m}}{2}$. In particular, for every $\delta \in (0, 1)$, setting $w := \frac{1 + \sqrt{\delta}}{1 - \sqrt{\delta}} > 1$ gives $\frac{w + w^{-1}}{2} = \frac{1 + \delta}{1 - \delta}$ and*
   $$\frac{1 + T_m\!\left(\frac{1 + \delta}{1 - \delta}\right)}{2} = \frac{(w^{m/2} + w^{-m/2})^2}{4} = \cosh^2\!\left(\frac{m}{2}\ln\frac{1 + \sqrt{\delta}}{1 - \sqrt{\delta}}\right). \tag{6}$$
3. *(Extremal growth bound):* *Let $P \in \mathbb{R}[z]$ be any real polynomial of degree at most $m$ satisfying $|P(z)| \le L$ for all $z \in [-1, 1]$ (with $L > 0$). Then for every real $z_1 > 1$,*
   $$|P(z_1)| \;\le\; L\, T_m(z_1). \tag{7}$$

*Proof.*  
(1) Immediate induction on $m$ using $\cos((m+1)\theta) + \cos((m-1)\theta) = 2\cos\theta \cos(m\theta)$.

(2) Induction on $m$: for $m = 0$, $T_0(\frac{w+w^{-1}}{2}) = 1 = \frac{1+1}{2}$; for $m = 1$, $T_1(\frac{w+w^{-1}}{2}) = \frac{w+w^{-1}}{2}$; for $m \ge 1$,
$$T_{m+1}\!\left(\frac{w+w^{-1}}{2}\right) = (w + w^{-1})\frac{w^m + w^{-m}}{2} - \frac{w^{m-1} + w^{-(m-1)}}{2} = \frac{w^{m+1} + w^{-(m+1)}}{2}.$$
For $\delta \in (0, 1)$ and $w = \frac{1+\sqrt{\delta}}{1-\sqrt{\delta}} > 1$, direct algebra gives
$$\frac{w + w^{-1}}{2} = \frac{(1+\sqrt{\delta})^2 + (1-\sqrt{\delta})^2}{2(1-\delta)} = \frac{1+\delta}{1-\delta},$$
and therefore
$$\frac{1 + T_m\!\left(\frac{1+\delta}{1-\delta}\right)}{2} = \frac{2 + w^m + w^{-m}}{4} = \left(\frac{w^{m/2} + w^{-m/2}}{2}\right)^2 = \cosh^2\!\left(\frac{m}{2}\ln w\right).$$

(3) If $m = 0$, then $P$ is a constant polynomial, so $|P(z_1)| = |P(0)| \le L = L\,T_0(z_1)$. Now assume $m \ge 1$ and suppose for contradiction that $|P(z_1)| > L\,T_m(z_1)$ for some $z_1 > 1$. Since $z_1 > 1$, we may write $z_1 = \frac{w + w^{-1}}{2}$ with $w = z_1 + \sqrt{z_1^2 - 1} > 1$, so $T_m(z_1) = \frac{w^m + w^{-m}}{2} > 1 > 0$. Define
$$\lambda := \frac{L\, T_m(z_1)}{P(z_1)},$$
so that $|\lambda| < 1$ strictly and $\lambda P(z_1) = L\, T_m(z_1)$. Consider the polynomial $Q(z) := L\,T_m(z) - \lambda P(z)$ of degree at most $m$. By construction, $Q(z_1) = 0$. At the $m + 1$ points $x_j := \cos(j\pi/m)$ ($j = 0, 1, \dots, m$), which satisfy $1 = x_0 > x_1 > \dots > x_m = -1$, part (1) gives $T_m(x_j) = (-1)^j$, while $|\lambda P(x_j)| \le |\lambda| L < L$. Hence
$$(-1)^j Q(x_j) = L - (-1)^j \lambda P(x_j) > 0 \qquad (j = 0, 1, \dots, m).$$
Thus $Q$ strictly alternates in sign across the $m + 1$ points $x_0, x_1, \dots, x_m$. By the Intermediate Value Theorem, $Q$ has at least one root strictly inside each of the $m$ pairwise disjoint open intervals $(x_j, x_{j-1}) \subset (-1, 1)$ ($j = 1, \dots, m$). Together with $z_1 > 1$, the polynomial $Q$ has at least $m + 1$ distinct real roots. Since $\deg(Q) \le m$, we must have $Q \equiv 0$, contradicting $Q(x_0) > 0$. $\square$

---

**Lemma 3.2 (Elementary Logarithm and Constant Inequalities).**
1. *For every $x \in (0, 1)$, $\ln\frac{1+x}{1-x} \le \frac{2x}{1 - x^2}$.*
2. *For every $x \in (0, 1/2]$, $\ln\frac{1+x}{1-x} \le \frac{20}{9} x$.*
3. *$\ln 4 > \frac{4}{3}$, and consequently $\frac{9\ln 4}{40} > \frac{3}{10} > \frac{1}{4}$.*

*Proof.*  
For $x \in (0, 1)$, the convergent Taylor series $\ln\frac{1+x}{1-x} = 2\sum_{k=0}^\infty \frac{x^{2k+1}}{2k+1}$ has positive terms.
(1) Bounding $\frac{1}{2k+1} \le 1$ yields $\ln\frac{1+x}{1-x} \le 2x \sum_{k=0}^\infty x^{2k} = \frac{2x}{1-x^2}$.
(2) Separating $k = 0$ and bounding $\frac{1}{2k+1} \le \frac{1}{3}$ for $k \ge 1$ yields
$$\ln\frac{1+x}{1-x} \;\le\; 2x\left(1 + \frac{x^2}{3}\sum_{k=0}^\infty x^{2k}\right) = 2x\left(1 + \frac{x^2}{3(1 - x^2)}\right).$$
For $x \in (0, 1/2]$, $x^2 \le 1/4$ and $1 - x^2 \ge 3/4$, so $\frac{x^2}{3(1-x^2)} \le \frac{1}{9}$, giving $\ln\frac{1+x}{1-x} \le \frac{20}{9}x$.
(3) From $e = \sum_{j=0}^\infty \frac{1}{j!}$ and $\sum_{j=6}^\infty \frac{1}{j!} < \frac{1}{720}\sum_{r=0}^\infty 7^{-r} = \frac{1}{720} \cdot \frac{7}{6} = \frac{7}{4320}$, we obtain
$$e \;<\; 1 + 1 + \frac{1}{2} + \frac{1}{6} + \frac{1}{24} + \frac{1}{120} + \frac{7}{4320} = \frac{11743}{4320} < \frac{272}{100}.$$
Hence $e^4 < (272/100)^4 = 5473632256 / 100^4 < 64 = 4^3$. Taking logarithms gives $4 < 3\ln 4$, i.e., $\ln 4 > \frac{4}{3}$, so $\frac{9\ln 4}{40} > \frac{12}{40} = \frac{3}{10} > \frac{1}{4}$. $\square$

---

### 3.2 Proof of Theorem 1

*Proof of Theorem 1.*  
Replacing $p$ by $p / \beta$ preserves the degree $D$ and the zero set $p^{-1}(0) \supseteq f_{M,N}^{-1}(1)$, and rescales the range on $f_{M,N}^{-1}(0)$ to $[\tilde\epsilon, 1]$. Thus without loss of generality we assume $\beta = 1$ and $\epsilon = \tilde\epsilon \in (0, 1]$.

**Step 1: Continuous Bernoulli expectation.**  
Write the multilinear polynomial $p$ on $\{0, 1\}^{M \times N}$ as
$$p(x) = \sum_{\substack{S \subseteq [M] \times [N] \\ |S| \le D}} c_S \prod_{(i,j) \in S} x_{i,j}.$$
For any real $u \in [0, 1]$, let $X \sim \mathrm{Bern}(u)^{M \times N}$ be a random Boolean matrix whose entries $X_{i,j}$ are independent with $\Pr[X_{i,j} = 1] = u$ and $\Pr[X_{i,j} = 0] = 1 - u$. Define
$$G(u) := \mathbb{E}_{X \sim \mathrm{Bern}(u)^{M \times N}}[p(X)].$$
By linearity of expectation and independence of coordinates, $\mathbb{E}\big[\prod_{(i,j) \in S} X_{i,j}\big] = u^{|S|}$, so
$$G(u) = \sum_{r=0}^D \left(\sum_{|S| = r} c_S\right) u^r$$
is a univariate real polynomial in $u$ of degree $\deg(G) \le D$.

On the other hand, expanding the expectation over all $x \in \{0, 1\}^{M \times N}$, every probability weight $\Pr[X = x] = u^{|x|}(1-u)^{MN - |x|}$ is non-negative for $u \in [0, 1]$. Since $p(x) = 0$ whenever $f_{M,N}(x) = 1$ and $\epsilon \le p(x) \le 1$ whenever $f_{M,N}(x) = 0$, we obtain
$$\epsilon\, \Pr[f_{M,N}(X) = 0] \;\le\; G(u) \;\le\; \Pr[f_{M,N}(X) = 0] \qquad \forall\, u \in [0, 1].$$
Now $f_{M,N}(X) = 0$ if and only if each of the $M$ independent rows fails to be all-$1$. Each row is all-$1$ with probability $u^N$, so $\Pr[f_{M,N}(X) = 0] = (1 - u^N)^M$. Thus for all $u \in [0, 1]$,
$$\epsilon (1 - u^N)^M \;\le\; G(u) \;\le\; (1 - u^N)^M. \tag{8}$$

**Step 2: Exact divisibility by $(1 - u)^M$.**  
For all $u \in [0, 1]$,
$$0 \;\le\; G(u) \;\le\; (1 - u^N)^M = (1 - u)^M \left(\sum_{j=0}^{N-1} u^j\right)^M \;\le\; N^M (1 - u)^M.$$
Expand $G(u) = \sum_{r=0}^D a_r (1 - u)^r$ around $u = 1$. Suppose for contradiction that $a_r \ne 0$ for some $r \in \{0, \dots, \min(D, M - 1)\}$, and let $r_0 < M$ be the least such index. Then as $u \to 1^-$,
$$\lim_{u \to 1^-} \frac{G(u)}{(1 - u)^{r_0}} = a_{r_0} \ne 0, \qquad\text{whereas}\qquad 0 \le \frac{G(u)}{(1 - u)^{r_0}} \le N^M (1 - u)^{M - r_0} \to 0,$$
a contradiction. Hence $a_r = 0$ for every $r \in \{0, \dots, \min(D, M - 1)\}$, so $(1 - u)^M$ divides $G(u)$ in $\mathbb{R}[u]$. Moreover, $G(0) \ge \epsilon > 0$, so $G$ is not identically zero and $\deg(G) \ge M$; in particular $D \ge \deg(G) \ge M$.

Define the real polynomial
$$H(u) := \frac{G(u)}{(1 - u)^M} \in \mathbb{R}[u], \qquad m := \deg(H) = \deg(G) - M \le D - M.$$
Dividing (8) by $(1 - u)^M > 0$ for $u \in [0, 1)$ gives
$$\epsilon\left(\sum_{j=0}^{N-1} u^j\right)^M \;\le\; H(u) \;\le\; \left(\sum_{j=0}^{N-1} u^j\right)^M \qquad \forall\, u \in [0, 1).$$
Since both $H(u)$ and $\sum_{j=0}^{N-1} u^j$ are polynomials (hence continuous on $[0, 1]$), this inequality holds on all of $[0, 1]$; in particular, at $u = 1$,
$$H(1) \;\ge\; \epsilon N^M. \tag{9}$$

**Step 3: Chebyshev extremal bound on $[0, 1 - \delta]$.**  
Fix any $\delta \in (0, 1)$. Because $\sum_{j=0}^{N-1} u^j$ is non-negative and non-decreasing on $[0, 1]$, for every $u \in [0, 1 - \delta]$ we have
$$0 \;\le\; H(u) \;\le\; \left(\sum_{j=0}^{N-1} (1 - \delta)^j\right)^M = \left(\frac{1 - (1 - \delta)^N}{\delta}\right)^M =: B(\delta) > 0.$$
Define the polynomial $P \in \mathbb{R}[z]$ of degree $m \le D - M$ by
$$P(z) := H\!\left(\frac{1 - \delta}{2}(z + 1)\right) - \frac{B(\delta)}{2}.$$
As $z$ ranges over $[-1, 1]$, $u = \frac{1-\delta}{2}(z+1)$ ranges over $[0, 1 - \delta]$, so $0 \le H(u) \le B(\delta)$ and hence $|P(z)| \le \frac{B(\delta)}{2}$ for all $z \in [-1, 1]$. At $z_1 := \frac{1 + \delta}{1 - \delta} > 1$, we have $\frac{1-\delta}{2}(z_1 + 1) = 1$, so by (9),
$$P(z_1) = H(1) - \frac{B(\delta)}{2} \;\ge\; \epsilon N^M - \frac{B(\delta)}{2}.$$
Applying Lemma 3.1(3) to $P$ with $L = \frac{B(\delta)}{2}$ yields
$$\epsilon N^M - \frac{B(\delta)}{2} \;\le\; P(z_1) \;\le\; |P(z_1)| \;\le\; \frac{B(\delta)}{2}\, T_m\!\left(\frac{1 + \delta}{1 - \delta}\right).$$
Rearranging and applying Lemma 3.1(2) together with $m \le D - M$ (noting $\cosh$ is strictly increasing on $[0, \infty)$),
$$\cosh^2\!\left(\frac{D - M}{2}\ln\frac{1 + \sqrt{\delta}}{1 - \sqrt{\delta}}\right) \;\ge\; \cosh^2\!\left(\frac{m}{2}\ln\frac{1 + \sqrt{\delta}}{1 - \sqrt{\delta}}\right) = \frac{1 + T_m\!\left(\frac{1+\delta}{1-\delta}\right)}{2} \;\ge\; \frac{\epsilon N^M}{B(\delta)} = \epsilon\left(\frac{N\delta}{1 - (1-\delta)^N}\right)^M,$$
which proves (1).

**Step 4: Proof of explicit consequences (2)–(5).**

*Proof of (2):* Put $c := 4\epsilon^{-1/M} \ge 4$.
- *Case 1 ($N < 4c = 16\epsilon^{-1/M}$):* Then $\sqrt{N} < 4\epsilon^{-1/(2M)}$, so $\frac{1}{4}\epsilon^{1/(2M)}\sqrt{N} < 1$, whence $D \ge M > \frac{1}{4}\epsilon^{1/(2M)} M\sqrt{N}$.
- *Case 2 ($N \ge 4c = 16\epsilon^{-1/M}$):* Set $\delta := c/N \in (0, 1/4]$ and $x := \sqrt{\delta} = \frac{2}{\epsilon^{1/(2M)}\sqrt{N}} \in (0, 1/2]$. Since $1 - \delta \in [3/4, 1)$, we have $(1 - \delta)^N > 0$, hence $1 - (1-\delta)^N < 1$ and $R := \frac{N\delta}{1 - (1-\delta)^N} > N\delta = c$. Therefore
  $$y := \sqrt{\epsilon}\, R^{M/2} \;>\; \sqrt{\epsilon}\, c^{M/2} = 2^M \;\ge\; 2 > 1.$$
  From (1), $\cosh\big(\frac{D-M}{2}\ln\frac{1+x}{1-x}\big) \ge y$, so
  $$(D - M)\ln\frac{1+x}{1-x} \;\ge\; 2\operatorname{arccosh}(y) = 2\ln\!\big(y + \sqrt{y^2 - 1}\big) \;>\; 2\ln y \;>\; 2M\ln 2 = M\ln 4.$$
  By Lemma 3.2(2) and (3), $\ln\frac{1+x}{1-x} \le \frac{20}{9}x = \frac{40}{9\epsilon^{1/(2M)}\sqrt{N}}$ and $\frac{9\ln 4}{40} > \frac{3}{10} > \frac{1}{4}$, so
  $$D - M \;>\; \frac{M\ln 4}{\frac{40}{9\epsilon^{1/(2M)}\sqrt{N}}} = \frac{9\ln 4}{40}\,\epsilon^{1/(2M)} M\sqrt{N} \;>\; \frac{1}{4}\,\epsilon^{1/(2M)} M\sqrt{N}.$$
Thus $D > \frac{1}{4}\epsilon^{1/(2M)} M\sqrt{N}$ holds in both cases.

*Proof of (3) ($\epsilon = 1/2$):*
- *Case 1 ($1 \le N \le 15$):* $\sqrt{N} < 4$, so $D \ge M > \frac{1}{4} M\sqrt{N}$.
- *Case 2 ($N \ge 16$):* Set $\delta := 4/N \in (0, 1/4]$ and $x := \sqrt{\delta} = 2/\sqrt{N} \in (0, 1/2]$. Again $R := \frac{N\delta}{1 - (1-\delta)^N} > 4$, so $R^M > 4^M \ge 4$ and $y := \sqrt{R^M / 2} > \sqrt{2} > 1$. Observe the identity
  $$2\operatorname{arccosh}(y) = \ln\!\Big(\big(y + \sqrt{y^2 - 1}\big)^2\Big) = \ln\!\big(2y^2 - 1 + 2y\sqrt{y^2 - 1}\big) = \ln\!\big(R^M - 1 + \sqrt{R^{2M} - 2R^M}\big).$$
  Since $R^M > 4$, we have $R^{2M} - 2R^M = R^M(R^M - 2) > 4 \cdot 2 = 8 > 1$, so $\sqrt{R^{2M} - 2R^M} > 1$ and therefore $2\operatorname{arccosh}(y) > \ln(R^M) > M\ln 4$. Dividing by $\ln\frac{1+x}{1-x} \le \frac{20}{9}x = \frac{40}{9\sqrt{N}}$ (Lemma 3.2(2)) and applying Lemma 3.2(3) gives
  $$D - M \;>\; \frac{9\ln 4}{40}\, M\sqrt{N} \;>\; \frac{3}{10}\, M\sqrt{N} \;>\; \frac{1}{4}\, M\sqrt{N}.$$

*Proof of (4) and (5) ($N \ge 8$):* Since $e < 2.72$ (Lemma 3.2(3)), $e^2 < 7.3984 < 8 \le N$, so $\delta := e^2 / N \in (0, 1)$ and $x := \sqrt{\delta} = e / \sqrt{N} \in (0, 1)$. Here $R := \frac{N\delta}{1 - (1-\delta)^N} > e^2$.
- For (4) ($\epsilon = 1/2$, any $M \ge 1$): $R^M > e^{2M} \ge e^2 > 7 > 4$, so as above $R^M(R^M - 2) > 1$ and $2\operatorname{arccosh}(\sqrt{R^M / 2}) > \ln(R^M) > 2M$. By Lemma 3.2(1), $\ln\frac{1+x}{1-x} \le \frac{2x}{1-x^2} = \frac{2e}{\sqrt{N}(1 - e^2/N)}$, whence
  $$D - M \;>\; \frac{2M}{\frac{2e}{\sqrt{N}(1 - e^2/N)}} = \left(1 - \frac{e^2}{N}\right)\frac{1}{e}\, M\sqrt{N}.$$
- For (5) (general $\epsilon \in (0, 1]$, $M > \frac{1}{2}\ln(1/\epsilon)$): $y := \sqrt{\epsilon}\, R^{M/2} > \sqrt{\epsilon}\, e^M > 1$, so $2\operatorname{arccosh}(y) > 2\ln y > 2M - \ln(1/\epsilon)$. Dividing by $\ln\frac{1+x}{1-x} \le \frac{2e}{\sqrt{N}(1 - e^2/N)}$ yields
  $$D - M \;>\; \left(1 - \frac{e^2}{N}\right)\left(1 - \frac{\ln(1/\epsilon)}{2M}\right)\frac{1}{e}\, M\sqrt{N}. \qquad \square$$

---

## 4. Tight Quantum Query Complexity of $\mathsf{OR}_M \circ \mathsf{AND}_N$ (Proof of Corollary 2)

*Proof of Corollary 2.*

**(1) One-sided-error lower bound and strong direct product for $\mathsf{AND}_M \circ \mathsf{OR}_N$.**  
Let $\mathcal{A}$ be any worst-case $T$-query quantum algorithm for $g_{M,N} = \mathsf{AND}_M \circ \mathsf{OR}_N$ with zero false positives ($\Pr[\mathcal{A}(y) = 1] = 0$ on $g_{M,N}^{-1}(0)$) and acceptance probability $\ge \epsilon$ on $g_{M,N}^{-1}(1)$. Define $p(x) := \Pr[\mathcal{A}(\neg x) = 1]$ for $x \in \{0, 1\}^{M \times N}$, where $\neg x = (1 - x_{i,j})$. By Lemma 2.1(1), $p(x)$ is a real multilinear polynomial in $x$ of degree $D \le 2T$ (substituting $y_{i,j} = 1 - x_{i,j}$ preserves total degree). Since $g_{M,N}(\neg x) = \neg f_{M,N}(x)$, we have $p(x) = 0$ for all $x \in f_{M,N}^{-1}(1)$ and $\epsilon \le p(x) \le 1$ for all $x \in f_{M,N}^{-1}(0)$. Theorem 1(2) gives
$$2T \;\ge\; D \;>\; \frac{1}{4}\,\epsilon^{1/(2M)} M\sqrt{N} \;\implies\; T \;>\; \frac{1}{8}\,\epsilon^{1/(2M)} M\sqrt{N}.$$
If $T \le \alpha M\sqrt{N}$ with $\alpha \in (0, 1/8)$, rearranging yields $\epsilon^{1/(2M)} < 8\alpha$, hence $\epsilon < (8\alpha)^{2M}$. For $\epsilon = 1/2$, Theorem 1(3) gives $Q_{1,1/2}(\mathsf{AND}_M \circ \mathsf{OR}_N) > \frac{1}{8} M\sqrt{N}$, matching the worst-case $O(M\sqrt{N})$ upper bound obtained by applying Markov truncation at $\gamma = 2$ (Lemma 2.1(2)) to the expected-$O(M\sqrt{N})$-query Procedure $B_0$ below (applied to $\neg y$, outputting $0$ if truncated).

**(2) Lower and upper bounds on $Q_0(\mathsf{OR}_M \circ \mathsf{AND}_N)$ and $Q_0^{\mathrm{exp}}(\mathsf{OR}_M \circ \mathsf{AND}_N)$.**  
*Lower bounds:* Let $\mathcal{A}$ be any worst-case $T$-query three-outcome zero-error algorithm for $f_{M,N} = \mathsf{OR}_M \circ \mathsf{AND}_N$.
- Its $0$-output probability $p_0(x) = \Pr[\mathcal{A}(x) = 0]$ has multilinear degree $\le 2T$ (Lemma 2.1(1)), vanishes on $f_{M,N}^{-1}(1)$, and satisfies $p_0(x) \in [1/2, 1]$ on $f_{M,N}^{-1}(0)$. By Theorem 1(3), $2T \ge \deg(p_0) > \frac{1}{4} M\sqrt{N}$, so $T > \frac{1}{8} M\sqrt{N}$.
- Fixing rows $2, \dots, M$ to $0^N$ restricts $f_{M,N}$ to $\mathsf{AND}_N$ on row $1$. By Lemma 2.1(3) and Lemma 2.2, $T \ge Q_0(\mathsf{AND}_N) = N$.

Hence $Q_0(f_{M,N}) \ge \max(\frac{1}{8} M\sqrt{N},\, N)$. For $Q_0^{\mathrm{exp}}(f_{M,N})$, Lemma 2.1(2) yields $Q_0^{\mathrm{exp}}(f_{M,N}) \ge \frac{1}{2} Q_0(f_{M,N}) > \frac{1}{16} M\sqrt{N}$, while Lemma 2.1(3) and Lemma 2.2 directly yield $Q_0^{\mathrm{exp}}(f_{M,N}) \ge Q_0^{\mathrm{exp}}(\mathsf{AND}_N) = N$, giving $Q_0^{\mathrm{exp}}(f_{M,N}) \ge \max(\frac{1}{16} M\sqrt{N},\, N)$.

*Matching upper bound $O(M\sqrt{N} + N)$:* We dovetail two zero-error certification procedures $B_0$ and $B_1$ (running $1$ query of $B_0$ and $1$ query of $B_1$ alternately until one halts):
- **Procedure $B_0$ (certifying $f_{M,N}(x) = 0$):** Sequentially for $i = 1, \dots, M$, run Boyer–Brassard–Høyer–Tapp quantum search (BBHT98) on row $i$ to find an index $j \in \{1, \dots, N\}$ with $x_{i,j} = 0$, verifying each candidate with $1$ classical query $x_{i,j} \stackrel{?}{=} 0$ and repeating until a $0$-entry is verified. Output $0$ once a $0$-entry has been verified in every row. If $f_{M,N}(x) = 1$, at least one row is all-$1$, so $B_0$ never halts (zero error). If $f_{M,N}(x) = 0$, every row contains at least one $0$, so BBHT98 finds and verifies a $0$ in row $i$ in expected $O(\sqrt{N})$ queries; by linearity of expectation, $B_0$ halts in expected $O(M\sqrt{N})$ queries.
- **Procedure $B_1$ (certifying $f_{M,N}(x) = 1$):** Repeat the following trial until verification succeeds:
  1. Run Høyer–Mosca–de Wolf robust quantum search (`HMW03`, `quant-ph/0304052`, Theorem 1) over the $M$ rows using bounded-error Grover search ($O(\sqrt{N})$ queries, error $\le 1/3$) as the inner subroutine for $\mathsf{AND}_N$ on each row. Whenever at least one row is all-$1$, this returns an index $i^* \in \{1, \dots, M\}$ with $\mathsf{AND}_N(x_{i^*}) = 1$ with probability at least $2/3$ using $O(\sqrt{M}\cdot\sqrt{N}) = O(\sqrt{MN})$ queries.
  2. Classically query all $N$ bits $x_{i^*, 1}, \dots, x_{i^*, N}$ ($N$ queries). If all $N$ bits equal $1$, halt and output $1$.

  If $f_{M,N}(x) = 0$, step 2 never accepts, so $B_1$ never halts (zero error). If $f_{M,N}(x) = 1$, each independent trial uses $O(\sqrt{MN} + N)$ queries and succeeds with probability $\ge 2/3$, so the expected number of trials is $\le 3/2$ and the expected query cost of $B_1$ is $O(\sqrt{MN} + N)$. Since $M \ge 1$ implies $\sqrt{MN} \le M\sqrt{N}$, we have $O(\sqrt{MN} + N) \subseteq O(M\sqrt{N} + N)$.

Dovetailing $B_0$ and $B_1$ outputs $f_{M,N}(x)$ with zero error in expected $O(M\sqrt{N} + N)$ queries on every input $x \in \{0, 1\}^{M \times N}$ (valid for all $M, N \ge 1$, including asymmetric regimes such as $M = \sqrt{N}$ where $\sqrt{MN} + N = N^{3/4} + N = O(N)$). Thus $Q_0^{\mathrm{exp}}(f_{M,N}) = O(M\sqrt{N} + N)$, and Markov truncation at $2 Q_0^{\mathrm{exp}}$ (Lemma 2.1(2)) gives $Q_0(f_{M,N}) = O(M\sqrt{N} + N)$. By duality $g_{M,N}(y) = \neg f_{M,N}(\neg y)$, the same bounds hold for $\mathsf{AND}_M \circ \mathsf{OR}_N$.

**(3) Exact characterization of $\widehat{\mathrm{osdeg}}_\varepsilon(\mathsf{OR}_M \circ \mathsf{AND}_N)$.**  
Fix $\varepsilon \in (0, 1)$. For the lower bound:
- If $P$ witnesses $\widehat{\mathrm{osdeg}}_\varepsilon^1(f_{M,N})$, then $p := 1 - P$ has $\deg(p) = \deg(P)$, $p(x) = 0$ on $f_{M,N}^{-1}(1)$, and $p(x) \in [1-\varepsilon, 1]$ on $f_{M,N}^{-1}(0)$; Theorem 1(2) gives $\deg(P) > \frac{1}{4}(1-\varepsilon)^{1/(2M)} M\sqrt{N}$.
- Restricting rows $2, \dots, M$ to $0^N$ gives $\widehat{\mathrm{osdeg}}_\varepsilon^0(f_{M,N}) \ge \widehat{\mathrm{osdeg}}_\varepsilon^0(\mathsf{AND}_N) = N$ (Lemmas 2.1(3) and 2.2).

For the upper bound: repeating our three-outcome zero-error algorithm for $f_{M,N}$ (with $\Pr[\bot] \le 1/2$) independently $r := \lceil \log_2(1/\varepsilon) \rceil \le \log_2(2/\varepsilon)$ times (note $r \ge 1$ and $\log_2(2/\varepsilon) > 1$ uniformly for all $\varepsilon \in (0, 1)$) and outputting the first non-$\bot$ result (or $\bot$ if all $r$ runs return $\bot$) produces a zero-error quantum algorithm making $T = O(\log(2/\varepsilon)(M\sqrt{N} + N))$ queries with $\Pr[\bot] \le 2^{-r} \le \varepsilon$ on every input. By Lemma 2.1(1), its $1$-acceptance probability $p_1(x)$ witnesses $\widehat{\mathrm{osdeg}}_\varepsilon^0(f_{M,N}) \le 2T$ and $1 - p_0(x)$ witnesses $\widehat{\mathrm{osdeg}}_\varepsilon^1(f_{M,N}) \le 2T$. $\square$

---

## 5. Balanced $\mathsf{NAND}$ Formulas: Proof of Theorem 3 and Corollary 4

### 5.1 Normal Form and Exact Variable Restrictions of $F_{d,k}$

**Lemma 5.1 (Alternating $\mathsf{OR}$-$\mathsf{AND}$ Normal Form of $F_{d,k}$).**  
*For every integer $d \ge 2$:*
1. *For every integer $r \ge 1$,*
   $$F_{d, 2r} = \underbrace{(\mathsf{OR}_d \circ \mathsf{AND}_d) \circ \cdots \circ (\mathsf{OR}_d \circ \mathsf{AND}_d)}_{r \text{ pairs}} = (\mathsf{OR}_d \circ \mathsf{AND}_d)^{\circ r},$$
   *with no outer negation (regardless of $2r \bmod 4$). In particular, $F_{d, 2r}$ is monotone increasing with $F_{d, 2r}(0^{d^{2r}}) = 0$ and $F_{d, 2r}(1^{d^{2r}}) = 1$.*
2. *For every integer $r \ge 0$,*
   $$F_{d, 2r+1} = \neg\big(\mathsf{AND}_d \circ F_{d, 2r}\big).$$

*Proof.*  
We prove both statements simultaneously by induction on $r \ge 0$ (extending (1) to $r = 0$ via $F_{d,0}(x) = x$, which is monotone with $F_{d,0}(0) = 0, F_{d,0}(1) = 1$). For $r = 0$: $F_{d,1} = \mathsf{NAND}_d = \neg(\mathsf{AND}_d \circ F_{d,0})$. Now assume (1) and (2) hold for $r - 1 \ge 0$. By definition and De Morgan's law,
$$F_{d, 2r} = \neg\bigwedge_{a=1}^d F_{d, 2r-1} = \neg\bigwedge_{a=1}^d \neg\big(\mathsf{AND}_d \circ F_{d, 2r-2}\big) = \bigvee_{a=1}^d \big(\mathsf{AND}_d \circ F_{d, 2r-2}\big) = (\mathsf{OR}_d \circ \mathsf{AND}_d) \circ F_{d, 2r-2} = (\mathsf{OR}_d \circ \mathsf{AND}_d)^{\circ r},$$
which uses only $\mathsf{OR}$ and $\mathsf{AND}$ gates and hence satisfies $F_{d,2r}(0^{d^{2r}}) = 0$ and $F_{d,2r}(1^{d^{2r}}) = 1$. Then $F_{d, 2r+1} = \neg\bigwedge_{a=1}^d F_{d, 2r} = \neg(\mathsf{AND}_d \circ F_{d, 2r})$, completing the induction. $\square$

---

**Lemma 5.2 (Exact Restrictions of $F_{d,k}$).**  
*Let $d \ge 2$ be an integer.*
1. *For every even $k = 2r \ge 2$, there exists a variable restriction $\rho_{\mathrm{even}}$ fixing $d^{2r} - d^{r+1}$ leaves of $F_{d,2r}$ to $1$ such that the restricted function on the remaining $d^{r+1} = d^r \cdot d$ free variables is identically $\mathsf{OR}_{d^r} \circ \mathsf{AND}_d$.*
2. *For every even $k = 2r \ge 0$, there exists a variable restriction $\tau_r$ fixing $d^{2r} - d^r$ leaves of $F_{d,2r}$ to $0$ such that the restricted function on the remaining $d^r$ free variables is identically $\mathsf{AND}_{d^r}$. Consequently, for every odd $k = 2r + 1 \ge 1$, there exists a variable restriction $\rho_{\mathrm{odd}}$ fixing $d^{2r+1} - d^{r+1}$ leaves of $F_{d,2r+1}$ to $0$ such that the restricted function on the remaining $d^{r+1} = d^{(k+1)/2}$ free variables is identically $\mathsf{NAND}_{d^{(k+1)/2}}$.*

*Proof.*  
**(1) Even $k = 2r$ ($r \ge 1$):** By induction on $r \ge 1$. For $r = 1$, $F_{d,2} = \mathsf{OR}_d \circ \mathsf{AND}_d = \mathsf{OR}_{d^1} \circ \mathsf{AND}_d$ (empty restriction, $0$ variables fixed). For $r \ge 2$, Lemma 5.1 writes
$$F_{d,2r}(x) = \bigvee_{a=1}^d \bigwedge_{b=1}^d F_{d,2r-2}(x^{(a,b)}),$$
where the $d^2$ input blocks $x^{(a,b)}$ are disjoint blocks of $d^{2r-2}$ variables. For every $a \in \{1, \dots, d\}$ and every $b \in \{2, \dots, d\}$, fix all variables in $x^{(a,b)}$ to $1$. By Lemma 5.1(1), $F_{d,2r-2}(1^{d^{2r-2}}) = 1$, which is the identity element for $\bigwedge$, so
$$F_{d,2r}(x) = \bigvee_{a=1}^d F_{d,2r-2}(x^{(a,1)}).$$
By the inductive hypothesis, each of the $d$ disjoint subformulas $F_{d,2r-2}(x^{(a,1)})$ restricts (by fixing variables to $1$) to $\mathsf{OR}_{d^{r-1}} \circ \mathsf{AND}_d$ on $d^r$ free variables. Taking their $\bigvee_{a=1}^d$ yields $\mathsf{OR}_d \circ \mathsf{OR}_{d^{r-1}} \circ \mathsf{AND}_d = \mathsf{OR}_{d^r} \circ \mathsf{AND}_d$ on $d \cdot d^r = d^{r+1}$ free variables.

**(2) Odd $k = 2r + 1$ ($r \ge 0$):** First prove the claim for $\tau_r$ on $F_{d,2r}$ by induction on $r \ge 0$. For $r = 0$, $F_{d,0}(x) = x = \mathsf{AND}_{d^0}(x)$ ($0$ variables fixed). For $r \ge 1$, write $F_{d,2r}(x) = \bigvee_{a=1}^d \bigwedge_{b=1}^d F_{d,2r-2}(x^{(a,b)})$ as above. For every $a \in \{2, \dots, d\}$ and every $b \in \{1, \dots, d\}$, fix all variables in $x^{(a,b)}$ to $0$. By Lemma 5.1(1), $F_{d,2r-2}(0^{d^{2r-2}}) = 0$, so every disjunct $a \ge 2$ evaluates to $0$ and
$$F_{d,2r}(x) = \bigwedge_{b=1}^d F_{d,2r-2}(x^{(1,b)}).$$
Applying the inductive restriction $\tau_{r-1}$ to each of the $d$ disjoint blocks $x^{(1,b)}$ reduces $F_{d,2r}$ to $\bigwedge_{b=1}^d \mathsf{AND}_{d^{r-1}} = \mathsf{AND}_{d^r}$ on $d^r$ free variables. Finally, for odd $k = 2r + 1$, Lemma 5.1(2) gives $F_{d,2r+1}(x) = \neg\bigwedge_{a=1}^d F_{d,2r}(x^{(a)})$; applying $\tau_r$ independently to each of the $d$ disjoint blocks $x^{(a)}$ restricts $F_{d,2r+1}$ to $\neg\bigwedge_{a=1}^d \mathsf{AND}_{d^r} = \mathsf{NAND}_{d^{r+1}} = \mathsf{NAND}_{d^{(k+1)/2}}$. $\square$

---

### 5.2 Proof of Theorem 3 and Corollary 4

*Proof of Theorem 3.*  
Let $d \ge 2$ and $k \ge 1$.

1. **Odd $k = 2r + 1$ ($r \ge 0$):** By Lemma 5.2(2), $F_{d,k}$ restricts to $\mathsf{NAND}_{d^{(k+1)/2}}$. By Lemma 2.1(3) and Lemma 2.2,
   $$Q_0(F_{d,k}) \;\ge\; Q_0(\mathsf{NAND}_{d^{(k+1)/2}}) \;=\; d^{(k+1)/2}, \qquad Q_0^{\mathrm{exp}}(F_{d,k}) \;\ge\; Q_0^{\mathrm{exp}}(\mathsf{NAND}_{d^{(k+1)/2}}) \;=\; d^{(k+1)/2}.$$

2. **Even $k = 2r$ ($r \ge 1$):** By Lemma 5.2(1), $F_{d,k}$ restricts to $f_{M,N} = \mathsf{OR}_M \circ \mathsf{AND}_N$ with $M = d^r = d^{k/2}$ and $N = d$, so $M\sqrt{N} = d^{(k+1)/2}$. By Lemma 2.1(3) and Corollary 2(2),
   $$Q_0(F_{d,k}) \;\ge\; Q_0(f_{d^r, d}) \;>\; \frac{1}{8}\, d^{(k+1)/2}, \qquad Q_0^{\mathrm{exp}}(F_{d,k}) \;\ge\; Q_0^{\mathrm{exp}}(f_{d^r, d}) \;>\; \frac{1}{16}\, d^{(k+1)/2}.$$
   For the sharp asymptotic constant as $d \to \infty$ (uniformly over all even $k = 2r \ge 2$, where $M = d^r \ge d$ and $N = d \ge 8$):
   - From Theorem 1(4) (with $\tilde\epsilon = 1/2$) and Lemma 2.1(1),
     $$Q_0(F_{d,k}) \;\ge\; \frac{1}{2}\left(d^r + \left(1 - \frac{e^2}{d}\right)\frac{1}{e}\, d^{(k+1)/2}\right) \;>\; \left(1 - \frac{e^2}{d}\right)\frac{1}{2e}\, d^{(k+1)/2}.$$
   - For $Q_0^{\mathrm{exp}}(F_{d,k})$, apply Lemma 2.1(2) with $\gamma := 1 + \frac{1}{M} = 1 + d^{-r}$ to truncate any expected-query zero-error algorithm for $f_{M,d}$ (with expected cost $T_{\mathrm{exp}}$) at $T = \lfloor (1 + M^{-1}) T_{\mathrm{exp}} \rfloor \le (1 + M^{-1}) T_{\mathrm{exp}}$ queries, yielding acceptance probability $> 1 - \frac{1}{1 + M^{-1}} = \frac{1}{M + 1} =: \epsilon$ on every input. Since $M = d^r \ge d \ge 8$, we have $\frac{1}{2}\ln(M + 1) < M$ (indeed $\ln(M + 1) < M$ for all $M \ge 2$). Applying Theorem 1(5) yields
     $$2(1 + M^{-1})\, T_{\mathrm{exp}} \;\ge\; 2T \;>\; \left(1 - \frac{e^2}{d}\right)\left(1 - \frac{\ln(M + 1)}{2M}\right)\frac{1}{e}\, d^{(k+1)/2}.$$
     Because $M \ge d$, both $M^{-1} \le d^{-1} \to 0$ and $\frac{\ln(M+1)}{2M} \le \frac{\ln(d+1)}{2d} \to 0$ as $d \to \infty$, uniformly over all $r \ge 1$. Hence $Q_0^{\mathrm{exp}}(F_{d,k}) \ge \big(\frac{1}{2e} - o(1)\big) d^{(k+1)/2}$ as $d \to \infty$.

Combining our uniform $\Omega(d^{(k+1)/2})$ lower bound with the certification upper bound $Q_0(F_{d,k}) \le O\big(k(1 + k\frac{\log d}{\sqrt{d}})d^{(k+1)/2}\big) \subseteq O(k^2 d^{(k+1)/2})$ of Ambainis–Childs–Le Gall–Tani (`arXiv:0903.1291` / *QIC* 2010, Theorem 1 & Lemma 2) yields $Q_0(F_{d,k}) = \Theta(d^{(k+1)/2})$ for every constant $k \ge 1$, and in particular $Q_0(F_{d,2}) = \Theta(d^{3/2}) = \Theta(n^{3/4})$ for $k = 2$. $\square$

---

*Proof of Corollary 4.*  
Consider $F_{d,2} = \mathsf{OR}_d \circ \mathsf{AND}_d$ on $n = d^2$ variables.
- **Bounded-error quantum query complexity and approximate degree:** $Q(F_{d,2}) = \Theta(d)$ (Ambainis–Childs–Reichardt–Špalek–Zhang 2007; Barnum–Saks 2004) and $\widetilde{\deg}(F_{d,2}) = \Theta(d)$ (Bun–Thaler 2013; Sherstov 2013).
- **Nondeterministic and rational degree:** The degree-$d$ polynomial $P_1(x) := \sum_{i=1}^d \prod_{j=1}^d x_{i,j}$ satisfies $P_1(x) = 0$ iff $F_{d,2}(x) = 0$ and $P_1(x) \ge 1 > 0$ iff $F_{d,2}(x) = 1$, so $\mathrm{ndeg}(F_{d,2}) \le d$. The degree-$d$ polynomial $P_0(x) := \prod_{i=1}^d \sum_{j=1}^d (1 - x_{i,j})$ satisfies $P_0(x) = 0$ iff $F_{d,2}(x) = 1$ and $P_0(x) \ge 1 > 0$ iff $F_{d,2}(x) = 0$, so $\mathrm{ndeg}(\neg F_{d,2}) \le d$. Restricting to a single row yields $\mathsf{AND}_d$ (forcing $\mathrm{ndeg}(F_{d,2}) \ge d$), and restricting to column $1$ while setting all other columns to $1$ yields $\mathsf{OR}_d$ (forcing $\mathrm{ndeg}(\neg F_{d,2}) \ge d$). Since $\mathrm{rdeg}(f) = \max(\mathrm{ndeg}(f), \mathrm{ndeg}(\neg f))$ (see e.g. `arXiv:2609.26757`), we have $\mathrm{rdeg}(F_{d,2}) = d$.
- **Operational certification complexity (`arXiv:2609.26757`):** Every $1$-input $z$ of $F_{d,2}$ has a $1$-certificate of size $d$ (an all-$1$ row), and every $0$-input $z$ has a $0$-certificate of size $d$ (one $0$-entry from each of the $d$ rows), so classical certificate complexity satisfies $C(F_{d,2}) = d$. Certifying consistency with a fixed input $z$ against all inputs $x$ with $F_{d,2}(x) \ne F_{d,2}(z)$ therefore takes at most $d$ deterministic queries, whence $Q_0^{\mathrm{cert}}(F_{d,2}) \le Q_E^{\mathrm{cert}}(F_{d,2}) \le D^{\mathrm{cert}}(F_{d,2}) = C(F_{d,2}) = d$. On the other hand, fixing $z = 1^d \times (0^d)^{d-1}$ (a $1$-input) and restricting to row $1$ requires distinguishing $1^d$ from $\{0, 1\}^d \setminus \{1^d\}$ with zero error, so $d = Q_0(\mathsf{AND}_d) \le Q_0^{\mathrm{cert}}(F_{d,2}) \le Q_E^{\mathrm{cert}}(F_{d,2}) \le d$. Thus $Q_0^{\mathrm{cert}}(F_{d,2}) = Q_E^{\mathrm{cert}}(F_{d,2}) = d = \Theta(d)$.
- **One-sided-error approximate bounded-polynomial degree and $Q_0$:** Corollary 2(2)–(3) with $M = N = d$ gives $\widehat{\mathrm{osdeg}}_{1/2}(F_{d,2}) = \Theta(d^{3/2})$ and $Q_0(F_{d,2}) = \Theta(d^{3/2})$. $\square$

---

## 6. Verification Summary

The accompanying pure-stdlib exact-arithmetic verification script [verify.py](verify.py) (zero floating point, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, zero `random`) independently verifies:
1. Exhaustive truth-table normal form (Lemma 5.1) and exact restriction embeddings (Lemma 5.2) for $F_{2,1}, F_{2,2}, F_{2,3}, F_{2,4}, F_{3,1}, F_{3,2}$ and deterministic structured/critical suites for $F_{2,5}, F_{2,6}, F_{3,3}, F_{3,4}, F_{4,3}, F_{4,4}$;
2. Symbolic exact-`Fraction` Chebyshev identities $T_m(\frac{w+w^{-1}}{2}) = \frac{w^m+w^{-m}}{2}$ and $\frac{1+T_m((1+\delta)/(1-\delta))}{2} = \frac{1}{4}(w^{m/2}+w^{-m/2})^2$ (Lemma 3.1) plus explicit growth-bound tests;
3. Exact rational verification of $e < \frac{11743}{4320} < \frac{272}{100}$, $e^4 < 64$, Lemma 3.2 logarithm bounds via certified Taylor remainders, and the Master Inequality (1) at $\tilde\epsilon = \frac{1}{2}$ across $84$ pairs $(M, N)$ (with $\delta = (2/\lfloor \sqrt{N} \rfloor)^2$) as well as over an exact rational $\delta$-grid in Suite 4;
4. Exact `Fraction`-arithmetic Phase-I Simplex computation of the exact minimal degree $D^*(M, N)$ for $\tilde\epsilon = \frac{1}{2}$ across $11$ pairs $(M, N)$ up to $(3, 3)$, with exact rational Farkas infeasibility witnesses at $D^* - 1$, exact polynomial evaluations at $D^*$ (including exact Bernoulli expectation $(1 - u)^M \mid G(u)$), and exact Chebyshev lower-bound comparison;
5. Exhaustive verification of the degree-$d$ nondeterministic witness polynomials $P_0, P_1$ for $F_{d,2}$ (Corollary 4) and exact Möbius inversion uniqueness for $\mathsf{AND}_L$ (Lemma 2.2);
6. Self-AST purity audit confirming zero forbidden constructs.

---

## References

- **[ACLT09/10]** A. Ambainis, A. M. Childs, F. Le Gall, and S. Tani, *"The quantum query complexity of certification"*, `arXiv:0903.1291` (2009); *Quantum Information & Computation* **10**(3–4):181–188 (2010), `DOI:10.26421/qic10.3-4-1`.
- **[ACRSZ07]** A. Ambainis, A. M. Childs, B. W. Reichardt, R. Špalek, and S. Zhang, *"Any AND-OR formula of size $N$ can be evaluated in time $N^{1/2 + o(1)}$ on a quantum computer"*, *Proc. 48th IEEE FOCS* (2007), pp. 363–372.
- **[ASW06/09]** A. Ambainis, R. Špalek, and R. de Wolf, *"A new quantum lower bound method, with applications to direct product theorems and time-space tradeoffs"*, `arXiv:quant-ph/0511200`; *Proc. 38th ACM STOC* (2006), pp. 618–633; *Algorithmica* **55**(3):422–461 (2009).
- **[BBCMW98]** R. Beals, H. Buhrman, R. Cleve, M. Mosca, and R. de Wolf, *"Quantum lower bounds by polynomials"*, *Proc. 39th IEEE FOCS* (1998), pp. 352–361; *J. ACM* **48**(4):778–797 (2001).
- **[BBHT98]** M. Boyer, G. Brassard, P. Høyer, and A. Tapp, *"Tight bounds on quantum searching"*, *Fortschritte der Physik* **46**(4–5):493–505 (1998).
- **[BCWZ99]** H. Buhrman, R. Cleve, R. de Wolf, and C. Zalka, *"Bounds for small-error and zero-error quantum algorithms"*, `arXiv:cs/9904019`; *Proc. 40th IEEE FOCS* (1999), pp. 358–368, `DOI:10.1109/sffcs.1999.814607`.
- **[BS04]** H. Barnum and M. Saks, *"A lower bound on the quantum query complexity of read-once functions"*, *J. Comput. Syst. Sci.* **69**(2):244–258 (2004).
- **[BT13]** M. Bun and J. Thaler, *"Dual lower bounds for approximate degree and Markov-Bernstein inequalities"*, *Proc. 40th ICALP* (2013), pp. 303–314 (`ECCC TR13-032`).
- **[HMW03]** P. Høyer, M. Mosca, and R. de Wolf, *"Quantum search on bounded-error inputs"*, *Proc. 30th ICALP* (2003), LNCS 2719, pp. 291–299 (`arXiv:quant-ph/0304052`).
- **[KLLPV26]** C. Kayal, S. Laplante, É. Larroque, K. Prūsis, and J. Vihrovs, *"Certification complexity of Boolean functions"*, `arXiv:2609.26757` / `ECCC TR26-206` (Sep 2026).
- **[KSW07]** H. Klauck, R. Špalek, and R. de Wolf, *"Quantum and classical strong direct product theorems and optimal time-space tradeoffs"*, `arXiv:quant-ph/0402123`; *Proc. 45th IEEE FOCS* (2004); *SIAM J. Comput.* **36**(5):1472–1493 (2007).
- **[She13]** A. A. Sherstov, *"Approximating the AND-OR tree"*, *Theory of Computing* **9**(20):653–663 (2013).
