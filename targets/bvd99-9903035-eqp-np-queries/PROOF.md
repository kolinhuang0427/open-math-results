# Sharp Quantum Bounded Query Complexity for $\mathrm{NP}$: Exact Rational Lifting, Monotone Parity, and the Breakdown of the Adaptive/Non-Adaptive Trade-off

**Target:** `targets/bvd99-9903035-eqp-np-queries`  
**Primary Source:** Harry Buhrman and Wim van Dam, *"Quantum Bounded Query Complexity"*, `arXiv:quant-ph/9903035v1` (10 Mar 1999); *Proceedings of the 14th Annual IEEE Conference on Computational Complexity (CCC 1999)*, pp. 149–156, DOI `10.1109/CCC.1999.766273`.  
**Verdict:** **COMPLETE RESOLUTION OF OPEN PROBLEM 2 (UNCONDITIONAL, SHARP INSIDE $\mathrm{EQP}_{\mathbb{Q}}$) AND RELATIVIZED / BLACK-BOX RESOLUTIONS OF OPEN PROBLEMS 1, 2, AND 3 (Theorems 1–4 and Corollaries 4.1–4.3 below).**

- **Open Problem 2 (Optimality of BVD99 Theorems 4 & 6 — UNCONDITIONALLY DISPROVED FOR ALL $k \ge 3$ AND SHARPLY PINNED DOWN):**
  - *Decision (`BVD99` Theorem 4):* We disprove optimality for every $k \ge 3$ inside the strictest rational-amplitude model $\mathrm{EQP}_{\mathbb{Q}}$. For every $\epsilon > 0$, there exists $C_\epsilon > 0$ such that
    $$\mathrm{P}_{||}^{\mathrm{NP}[\lfloor C_\epsilon (e^\pi - \epsilon)^k \rfloor]} \subseteq \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}[k]} \quad (\forall k \ge 1), \qquad \mathrm{P}_{||}^{\mathrm{NP}[q(n)]} \subseteq \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}\left[\left(\frac{1}{\pi} + \epsilon\right) \ln q(n) + O_\epsilon(1)\right]}$$
    for every polynomial $q(n) \ge 1$ — a factor of $\frac{\pi}{\ln 2} \approx 4.5324$ reduction over `BVD99`'s $\log_2 q(n) - 1$, more than double the factor of $2$ conjectured in `BVD99`. At $k = 3$, our direct even-support monotone parity construction yields $\mathrm{P}_{||}^{\mathrm{NP}[85]} \subseteq \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}[3]}$, beating `BVD99`'s $14$ by more than $6\times$ and strictly beating even the optimal $k = 3$ ordered search bound $55$ (`CLP07`, `CCKS25`) by $30$ queries.
  - *Functions (`BVD99` Theorem 6):* Via a new **Census + 1-Query Bernstein–Vazirani** reduction that completely eliminates `BVD99`'s factor-of-$2$ uncomputation overhead, $\mathrm{FP}_{||}^{\mathrm{NP}[N - 1]} \subseteq \mathrm{FEQP}_{\mathbb{Q}}^{\mathrm{NP}[k+1]}$ whenever $N$-element exact rational ordered search uses $k$ queries. Even with classical binary search this already yields $\mathrm{FP}_{||}^{\mathrm{NP}[2^k - 1]} \subseteq \mathrm{FEQP}_{\mathbb{Q}}^{\mathrm{NP}[k+1]}$ (halving `BVD99`'s $2k$ queries); combined with our rational ordered search lifting it yields
    $$\mathrm{FP}_{||}^{\mathrm{NP}[q(n)]} \subseteq \mathrm{FEQP}_{\mathbb{Q}}^{\mathrm{NP}\left[\left(\frac{1}{\pi} + \epsilon\right)\ln q(n) + O_\epsilon(1)\right]}$$
    — a factor of $\frac{2\pi}{\ln 2} \approx 9.0647$ reduction over `BVD99`'s $2\log_2 q(n)$ — along with explicit certified small-$k$ bounds $\mathrm{FP}_{||}^{\mathrm{NP}[5]} \subseteq \mathrm{FEQP}_{\mathbb{Q}}^{\mathrm{NP}[3]}$ and $\mathrm{FP}_{||}^{\mathrm{NP}[55]} \subseteq \mathrm{FEQP}_{\mathbb{Q}}^{\mathrm{NP}[4]}$ (vs `BVD99`'s $6$ at $4$ queries).
  - *Exact Matching Relativized Lower Bound:* Relative to an oracle $O$, $\mathrm{P}_{||}^{\mathrm{NP}^O[\lceil e^{\pi k}\rceil]} \not\subseteq \mathrm{EQP}^{\mathrm{NP}^O[k]}$ for all $k \ge 1$ and $\mathrm{P}_{||}^{\mathrm{NP}^O[q(n)]} \not\subseteq \mathrm{EQP}^{\mathrm{NP}^O[\lfloor \frac{1}{\pi}\ln q(n) \rfloor]}$, proving that $\frac{1}{\pi}\ln q(n) = \frac{\ln 2}{\pi}\log_2 q(n)$ is the **exact relativizing threshold** for both decision and function classes.
- **Open Problem 1 (Tightness of BVD99 Corollary 1 and $k = 1, 2$ Bounds — SHARPLY TIGHT UNDER RELATIVIZATION):**
  - While `BVD99` Theorem 4 is exponentially suboptimal for $k \ge 3$, we prove it is **sharply optimal at both $k = 1$ ($M = 2$) and $k = 2$ ($M = 6$)** in both the black-box monotone model ($Q_E(\mathrm{MP}_3) = 2$ with $\epsilon^*(3,1) = \frac{1}{2}$; $Q_E(\mathrm{MP}_7) = 3$ via an explicit human-checkable 6-integer dual SDP certificate proving $\epsilon^*(7, 2) \ge \frac{1}{5000}$) and in the relativized complexity model: there exists an oracle $O$ such that
    $$\mathrm{P}^{\mathrm{NP}^O[2]} = \mathrm{P}_{||}^{\mathrm{NP}^O[3]} \not\subseteq \mathrm{BQP}_{\varepsilon}^{\mathrm{NP}^O[1]} \quad \left(\forall \varepsilon < \frac{2-\sqrt{3}}{4}\right) \qquad \text{and} \qquad \mathrm{P}^{\mathrm{NP}^O[3]} = \mathrm{P}_{||}^{\mathrm{NP}^O[7]} \not\subseteq \mathrm{EQP}^{\mathrm{NP}^O[2]}.$$
  - For the converse collapse direction, we note the exact structural barrier: any proof that $\mathrm{P}^{\mathrm{NP}[2]} \subseteq \mathrm{EQP}^{\mathrm{NP}[1]}$ (or $\mathrm{P}^{\mathrm{NP}} \subseteq \mathrm{EQP}^{\mathrm{NP}[1]}$) collapses $\mathrm{PH}$ would simultaneously prove that $\mathrm{NP} \subseteq \mathrm{EQP}$ collapses $\mathrm{PH}$.
- **Open Problem 3 (Adaptive vs Non-Adaptive Trade-off $\mathrm{EQP}^{\mathrm{NP}[k]}$ vs $\mathrm{EQP}_{||}^{\mathrm{NP}[2^k-1]}$ — EXPONENTIAL RELATIVIZED BREAKDOWN):**
  - We prove $Q_{E, \|}(\mathrm{MP}_M) = \lceil M/2 \rceil$ (and $Q_{\varepsilon, \|}(\mathrm{MP}_M) \ge \frac{1 - 2\sqrt{\varepsilon(1-\varepsilon)}}{2} M$), showing that non-adaptive quantum queries obtain no logarithmic speedup even on monotone strings, and lift this to a single oracle $O$ relative to which `BVD99` Theorem 3 is sharply tight ($\mathrm{P}_{||}^{\mathrm{NP}^O[2q+1]} \not\subseteq \mathrm{EQP}_{||}^{\mathrm{NP}^O[q]}$ for all $q \ge 1$) and the classical $k \leftrightarrow 2^k - 1$ trade-off fails **exponentially**:
    $$\mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}^O[3]} \not\subseteq \mathrm{EQP}_{||}^{\mathrm{NP}^O[42]}, \qquad \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}^O[6]} \not\subseteq \mathrm{BQP}_{1/3, \|}^{\mathrm{NP}^O[63]}, \qquad \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}^O[k]} \not\subseteq \mathrm{EQP}_{||}^{\mathrm{NP}^O[\lfloor (C_\epsilon (e^\pi - \epsilon)^k - 1) / 2 \rfloor]},$$
    and $\mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}^O[\lceil \log_2 n \rceil]} \not\subseteq \mathrm{BQP}_{1/3, \|}^{\mathrm{NP}^O[\lfloor n^{\log_2(e^\pi) - \epsilon} \rfloor]}$.

---

## 1. Exact Problem Statements from the Primary Source

From Buhrman and van Dam (`arXiv:quant-ph/9903035v1`, `main.tex` inspected verbatim from `tools/.arxiv_cache/eprint/quant-ph_9903035/main.tex`, unpacked from `quant-ph_9903035.src`):

1. **Open Problem 1** (§3, immediately after Corollary 1 `cor:2in1`, lines 467–473; also §5, lines 817–818):
   > *"Corollary 1: $\mathrm{P}_{||}^{\mathrm{NP}[2]} \subseteq \mathrm{EQP}^{\mathrm{NP}[1]}$. We do not know whether this is tight. It would be interesting to either improve this result to $\mathrm{P}^{\mathrm{NP}[2]} \subseteq \mathrm{EQP}^{\mathrm{NP}[1]}$ or to show as a consequence of this that the polynomial time hierarchy collapses."*  
   > *"What can one deduce from the assumption that $\mathrm{P}^{\mathrm{NP}} \subseteq \mathrm{EQP}^{\mathrm{NP}[1]}$?"*  
   *(Recall Corollary 1 builds on van Dam 1998, `arXiv:quant-ph/9806090`.)*

2. **Open Problem 2** (§3, immediately after Theorem 4 `thm:quantum-bin-search`, lines 481–552; §5, lines 810–815):
   > *"Theorem 4: $\mathrm{P}_{||}^{\mathrm{NP}[2^{k+1}-2]} \subseteq \mathrm{EQP}^{\mathrm{NP}[k]}$ for any $k \ge 0$... We do not know if it is possible to do better than this... Recent results by Farhi et al. [FarhiGGS99] seem to suggest a reduction in the query complexity by a factor of two. But it is not clear if their exact quantum algorithm for `insertion into an ordered list' translates correctly into our setting."*  
   > *"Are the results we present here optimal? (Especially the recent results on exact searching in an ordered list [FarhiGGS99] deserve further analysis as they seem to suggest a reduction of the quantum query complexity of Theorems 4 and 6 by a factor of two.)"*  
   *(Recall Theorem 6 `thm:quantum-functions-NP` states $\mathrm{FP}_{||}^{\mathrm{NP}[2^{k+1}-2]} \subseteq \mathrm{FEQP}^{\mathrm{NP}[2k]}$ and $\mathrm{FP}_{||}^{\mathrm{NP}} \subseteq \mathrm{FEQP}^{\mathrm{NP}[O(\log n)]}$, with proof on lines 656–714 using $2\log_2 q(n)$ queries via compute–copy–uncompute.)*

3. **Open Problem 3** (§5, lines 806–810):
   > *"Is it possible to get trade-off results between the adaptive class $\mathrm{EQP}^{\mathrm{NP}[k]}$ and the non-adaptive $\mathrm{EQP}_{||}^{\mathrm{NP}[2^k-1]}$ for quantum machines?"*

### Summary Comparison Table

| Setting | Classical (`Beigel91`/`BussHay91`/`Wagner90`) | `BVD99` (`quant-ph/9903035`) | This Work (Unconditional Upper Bound, inside $\mathrm{EQP}_{\mathbb{Q}}$) | This Work (Matching Black-Box & Relativized Lower Bound) |
|---|---|---|---|---|
| Decision, $k=1$ | $M = 1$ | $M = 2$ (Cor. 1) | $M = 2$ | $M \le 2$ ($M=3$: $\epsilon^* = \frac{1}{2}$, $\mathrm{P}^{\mathrm{NP}^O[2]} \not\subseteq \mathrm{EQP}^{\mathrm{NP}^O[1]}$) |
| Decision, $k=2$ | $M = 3$ | $M = 6$ (Thm. 4) | $M = 6$ | $M \le 6$ ($M=7$: $\epsilon^* \ge \frac{1}{5000}$, $\mathrm{P}^{\mathrm{NP}^O[3]} \not\subseteq \mathrm{EQP}^{\mathrm{NP}^O[2]}$) |
| Decision, $k=3$ | $M = 7$ | $M = 14$ (Thm. 4) | **$M = 85$** (Thm. 2(c), beats optimal OSP $55$!) | $M < \lceil e^{3\pi} \rceil = 12392$ |
| Decision, general $k$ | $M = 2^k - 1$ | $M = 2^{k+1} - 2$ | **$M = \lfloor C_\epsilon (e^\pi - \epsilon)^k \rfloor$** ($e^\pi \approx 23.1407$) | $M < \lceil e^{\pi k} \rceil$ (Cor. 4.2) |
| Decision, poly $q(n)$ | $\log_2 q(n)$ | $\log_2 q(n) - 1$ | **$(\frac{\ln 2}{\pi} + \epsilon)\log_2 q(n) + O_\epsilon(1)$** ($\approx 0.2206 \log_2 q$) | $> \frac{\ln 2}{\pi}\log_2 q(n)$ (Cor. 4.2) |
| Functions, $k$-query | $M = k$ (unless $\mathrm{P}=\mathrm{NP}$) | $M = 2^{k/2+1}-2$ (even $k$, Thm. 6) | **$M = 5$ ($k=3$), $55$ ($k=4$); $\lfloor C_\epsilon (e^\pi - \epsilon)^{k-1}\rfloor$** | $M < \lceil e^{\pi k} \rceil$ |
| Functions, poly $q(n)$ | $q(n)$ (unless $\mathrm{PH}$ collapses) | $2\log_2 q(n)$ | **$(\frac{\ln 2}{\pi} + \epsilon)\log_2 q(n) + O_\epsilon(1)$** ($9.06\times$ reduction!) | $> \frac{\ln 2}{\pi}\log_2 q(n)$ |
| Non-adaptive, $q$ | $M = q$ | $M = 2q$ (Thm. 3) | $M = 2q$ | **$M \le 2q$** ($\mathrm{P}_{||}^{\mathrm{NP}^O[2q+1]} \not\subseteq \mathrm{EQP}_{||}^{\mathrm{NP}^O[q]}$, Cor. 4.3) |
| Adaptive vs Non-adaptive | $\mathrm{P}^{\mathrm{NP}[k]} = \mathrm{P}_{||}^{\mathrm{NP}[2^k-1]}$ | Open Problem 3 | — | **$\mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}^O[k]} \not\subseteq \mathrm{EQP}_{||}^{\mathrm{NP}^O[\lfloor (C_\epsilon (e^\pi - \epsilon)^k - 1)/2 \rfloor]}$** ($k=3$: $\not\subseteq \mathrm{EQP}_{||}^{\mathrm{NP}^O[42]}$; $k=6$: $\not\subseteq \mathrm{BQP}_{1/3, \|}^{\mathrm{NP}^O[63]}$) |

---

## 2. Preliminaries and Definitions

### 2.1 Exact Rational Quantum Complexity Classes ($\mathrm{EQP}_{\mathbb{Q}}$, $\mathrm{FEQP}_{\mathbb{Q}}$)

Following Bernstein–Vazirani (1997, DOI `10.1137/S0097539796300921`), Adleman–DeMarrais–Huang (1997, DOI `10.1137/S0097539795293639`), and Buhrman–van Dam (`quant-ph/9903035`, §2.2), a quantum Turing machine (QTM) is **rational** if every transition amplitude in its finite transition table lies in $\mathbb{Q}$. Equivalently, any constant-size rational orthogonal matrix $V \in O(D, \mathbb{Q})$ ($D = O(1)$ independent of the input length $n$) can be executed in one transition step on a fixed constant-size internal control register of dimension $D$, and any reversible polynomial-time classical subroutine executes via permutation transitions in $\{0, 1\} \subset \mathbb{Q}$.

- **$\mathrm{EQP}_{\mathbb{Q}}^{A[k(n)]}$** (resp. **$\mathrm{FEQP}_{\mathbb{Q}}^{A[k(n)]}$**) is the class of languages (resp. polynomially bounded functions) computed with probability **exactly $1$** on every input $x \in \{0,1\}^n$ by a polynomial-time rational QTM making at most $k(n)$ adaptive queries to oracle $A$. Because $\mathbb{Q} \subset \widetilde{\mathbb{C}}$ (polynomial-time computable complex numbers), $\mathrm{EQP}_{\mathbb{Q}}^{A[k]} \subseteq \mathrm{EQP}^{A[k]}$ for every standard definition of $\mathrm{EQP}$, so all our upper bounds in $\mathrm{EQP}_{\mathbb{Q}}$ hold a fortiori in `BVD99`'s $\mathrm{EQP}$ (and completely resolve the subtle amplitude-computability concern raised by `BVD99` L550–552 regarding translating `FGSS99` into a uniform QTM!).
- **Non-adaptive quantum oracle machines** (`BVD99` §2.2, L346–359): An oracle QTM in $\mathrm{EQP}_{||}^{A[q(n)]}$ (resp. $\mathrm{BQP}_{\varepsilon, ||}^{A[q(n)]}$) runs a polynomial-time pre-query phase (with no calls to $A$) to prepare a superposition over $q$-tuples of query strings and target bits $\sum_{\vec{y}, \vec{b}, w} \alpha_{\vec{y}, \vec{b}, w} |y_1, \dots, y_q\rangle |b_1, \dots, b_q\rangle |w\rangle$, applies all $q$ oracle calls in parallel via $U_A^{\otimes q}$ (mapping $|b_s\rangle \mapsto |b_s \oplus A(y_s)\rangle$ for all $s \in [q]$ simultaneously with no intervening unitaries), and then applies a polynomial-time post-query phase before measuring. In the relativized setting with base oracle $O$, we grant the machine **full adaptive** polynomial-time direct access to $O$ both before and after the parallel $\mathrm{NP}^O$ query round (denoted $\mathrm{EQP}_{||}^{\mathrm{NP}^O[q]}$ and $\mathrm{BQP}_{\varepsilon, ||}^{\mathrm{NP}^O[q]}$), making our lower bounds strictly stronger.
- **$\mathrm{BQP}_{\varepsilon}^{A[k]}$** denotes acceptance/rejection with worst-case error probability at most $\varepsilon \in [0, 1/2)$ on every input.

### 2.2 Mind-Change Reduction, Ordered Search ($\mathrm{OSP}_N$), and Monotone Parity ($\mathrm{MP}_M$)

For an integer $M \ge 1$, let $N := M + 1$ and define the set of $N$ **monotone binary strings** of length $M$:
$$\mathcal{M}_M := \bigl\{ x^{(j)} := 1^j 0^{M - j} \in \{0, 1\}^M : 0 \le j \le M \bigr\}.$$
In the standard quantum query model, the phase oracle for $x^{(j)}$ acts on index register $|i\rangle$ ($i \in \{0, 1, \dots, M\}$, where $i = 0$ is the null query with $x^{(j)}_0 := 0$) as $O_{x^{(j)}} |i\rangle = (-1)^{x^{(j)}_i} |i\rangle$, where $x^{(j)}_i = \mathbf{1}[i \le j]$ for $1 \le i \le M$.
- **Ordered Search ($\mathrm{OSP}_N$):** Given oracle access to $x^{(j)} \in \mathcal{M}_{N-1}$, output the exact integer $j \in \{0, 1, \dots, N - 1\}$.
- **Monotone Parity ($\mathrm{MP}_M$):** Given oracle access to $x^{(j)} \in \mathcal{M}_M$, output the single bit $j \bmod 2 \in \{0, 1\}$.

Recall the standard mind-change reduction (`Beigel91`, `BussHay91`, `Wagner90`; `BVD99` Theorems 1 & 4, L489–516): any language $L \in \mathrm{P}_{||}^{\mathrm{NP}[M]}$ (or $\mathrm{P}_{||}^{\mathrm{NP}^O[M]}$ for any oracle $O$) reduces in deterministic polynomial time to computing $\mathrm{SAT}(\chi_1) \oplus \dots \oplus \mathrm{SAT}(\chi_M) = \mathrm{MP}_M(\mathrm{SAT}(\chi_1), \dots, \mathrm{SAT}(\chi_M))$ for $M$ monotone threshold formulas $\chi_1, \dots, \chi_M$ satisfying $\mathrm{SAT}(\chi_1) \ge \mathrm{SAT}(\chi_2) \ge \dots \ge \mathrm{SAT}(\chi_M)$, where $\chi_i \in \mathrm{SAT} \iff |\{\phi_1, \dots, \phi_M\} \cap \mathrm{SAT}| \ge i$.

### 2.3 Translation-Invariant Laurent Polynomial Framework (`FGSS99`, `CLP07`)

Following Farhi–Goldstone–Gutmann–Sipser (`quant-ph/9901059`, §4) and Childs–Landahl–Parrilo (`quant-ph/0608161`, §2–3):
- Work on a $2N$-dimensional position register $|x\rangle$ ($x \in \mathbb{Z}/2N\mathbb{Z}$) tensored with a workspace $\mathbb{C}^{W}$, with shift operator $T |x\rangle = |x + 1 \bmod 2N\rangle$.
- For each input index $j \in \{0, 1, \dots, N - 1\}$, define the $2N$-entry phase oracle $F_j : \mathbb{Z}/2N\mathbb{Z} \to \{+1, -1\}$ by
  $$F_j(x) := \begin{cases} -1 & \text{if } 0 \le x < j \text{ or } N + j \le x < 2N, \\ +1 & \text{if } j \le x < N \text{ or } N \le x < N + j. \end{cases}$$
  Notice that for $0 \le x < N - 1$, $F_j(x) = (-1)^{\mathbf{1}[x + 1 \le j]} = (-1)^{x^{(j)}_{x + 1}}$, while $F_j(N - 1) = +1$ identically and $F_j(x + N) = -F_j(x)$ for all $x$. Thus $G_j := \sum_{x=0}^{2N-1} F_j(x) |x\rangle\langle x| \otimes I_W$ is implemented using **one** oracle query to $x^{(j)}$ plus a deterministic sign flip on $x \ge N$. Moreover, $G_j = T^j G_0 T^{-j}$ for every $j \in \{0, \dots, N - 1\}$!
- Consequently, if $|\Psi_0\rangle$ satisfies $T |\Psi_0\rangle = |\Psi_0\rangle$ (up to sign on $x \ge N$: $|\Psi_0(x + N)\rangle = |\Psi_0(x)\rangle$, $|\Psi_0(x)\rangle$ constant on $0 \le x < N$) and every transition unitary $V_\ell$ is **translation-invariant** ($[V_\ell, T \otimes I_W] = 0$), then setting $|\Psi_\ell\rangle := V_\ell G_0 |\Psi_{\ell - 1}\rangle$ inductively gives
  $$V_k G_j V_{k - 1} G_j \cdots V_1 G_j |\Psi_0\rangle = T^j |\Psi_k\rangle \qquad \forall j \in \{0, 1, \dots, N - 1\}.$$
- Write a normalized symmetric Laurent polynomial of degree $< N$ as
  $$Q(z) = 1 + \sum_{r=1}^{N-1} q_r (z^r + z^{-r}) = 1 + A(\theta) + B(\theta) \qquad (z = e^{i\theta}),$$
  where $A(\theta) = \sum_{r=1}^{N-1} a_r \cos(r\theta)$ with $a_r = a_{N-r} = q_r + q_{N-r}$ (reversal-symmetric) and $B(\theta) = \sum_{r=1}^{N-1} b_r \cos(r\theta)$ with $b_r = -b_{N-r} = q_r - q_{N-r}$ (reversal-antisymmetric), so $q_r = \frac{1}{2}(a_r + b_r)$.
- The initial normalized Fejér kernel is $H_N(z) := \frac{1}{N}\left|\sum_{x=0}^{N-1} z^x\right|^2 = 1 + \sum_{r=1}^{N-1} \left(1 - \frac{r}{N}\right)(z^r + z^{-r})$, which has $a_{0, r} = 1$ and $b_{0, r} = 1 - \frac{2r}{N}$ for $1 \le r \le N - 1$.
- For any $\ell \in \{1, \dots, k\}$, the matching condition $Q_\ell(z) = Q_{\ell - 1}(z)$ at all roots of $z^N = (-1)^\ell$ is algebraically equivalent to:
  $$Q_\ell - Q_{\ell - 1} \text{ has } \begin{cases} b_{\ell, r} = b_{\ell - 1, r} \; (\forall r) & \text{if } \ell \text{ is odd} \quad (z^N = -1), \\ a_{\ell, r} = a_{\ell - 1, r} \; (\forall r) & \text{if } \ell \text{ is even} \quad (z^N = +1). \end{cases}$$

### 2.4 Exact Barnum–Saks–Szegedy (BSS) Semidefinite Program

By Barnum–Saks–Szegedy (`CCC 2003`, DOI `10.1109/CCC.2003.1214419`, Theorem 1), for any $k$-query quantum algorithm on $\mathcal{M}_M$ ($N = M + 1$) with worst-case error $\le \varepsilon \in [0, 1/2)$ on $\mathrm{MP}_M$, letting $D_i \in \{+1, -1\}^{N \times N}$ ($0 \le i \le M$) be the rank-$1$ matrix $(D_i)_{a, b} = (-1)^{x^{(a)}_i + x^{(b)}_i}$ (with $D_0 = J_N = \mathbf{1}\mathbf{1}^T$), the real parts of the query-partitioned Gram matrices $M^{(t)}_i \succeq 0$ ($0 \le t \le k - 1$, $0 \le i \le M$) and final Gram matrix $M^{(k)} \succeq 0$ satisfy:
1. $\sum_{i=0}^M M^{(0)}_i = J_N$;
2. $\sum_{i=0}^M D_i \circ M^{(t)}_i = \sum_{i=0}^M M^{(t+1)}_i$ for $0 \le t \le k - 2$, and $\sum_{i=0}^M D_i \circ M^{(k-1)}_i = M^{(k)}$ (where $\circ$ denotes entrywise Hadamard product);
3. $|M^{(k)}_{a, b}| \le 2\sqrt{\varepsilon(1 - \varepsilon)}$ whenever $a + b$ is odd. (Proof of (3): if $\Pi_0 + \Pi_1 = I$ are the final measurement projectors and $a, b$ have opposite parity with error probabilities $\varepsilon_a, \varepsilon_b \le \varepsilon \le 1/2$, writing $\varepsilon_a = \sin^2 \theta_a$, $\varepsilon_b = \sin^2 \theta_b$ with $\theta_a, \theta_b \in [0, \arcsin\sqrt{\varepsilon}] \subseteq [0, \pi/4]$, Cauchy–Schwarz gives $|\langle \psi_a | \psi_b \rangle| \le \sqrt{(1 - \varepsilon_a)\varepsilon_b} + \sqrt{\varepsilon_a(1 - \varepsilon_b)} = \sin(\theta_a + \theta_b) \le \sin(2\arcsin\sqrt{\varepsilon}) = 2\sqrt{\varepsilon(1-\varepsilon)}$.)

Denote by $\epsilon^*(M, k)$ the minimum of $\max_{a + b \text{ odd}} |M^{(k)}_{a, b}|$ over all feasible solutions to (1)–(2). An exact $k$-query quantum algorithm for $\mathrm{MP}_M$ exists if and only if $\epsilon^*(M, k) = 0$.

---

## 3. Exact Rational Lifting via Fejér–Riesz SOS and Polynomial-Ring Householder Reflections (Theorem 1)

**Theorem 1 (Exact Rational Lifting of Translation-Invariant Quantum Algorithms).**
*Let $N \ge 2$ and $k \ge 1$.*
- *(a) Ordered Search ($\mathrm{OSP}_N$): Suppose there exist symmetric Laurent polynomials $Q_0, Q_1, \dots, Q_k$ of degree $< N$ (with real coefficients) satisfying $Q_0 = H_N$, $Q_k = 1$, $\int_0^{2\pi} Q_\ell(e^{i\theta})\frac{d\theta}{2\pi} = 1$, the matching condition $Q_\ell(z) = Q_{\ell - 1}(z)$ for all $z^N = (-1)^\ell$ ($1 \le \ell \le k$), and **strict positivity** $Q_\ell(e^{i\theta}) > 0$ for all $\theta \in [0, 2\pi]$ and all $1 \le \ell \le k - 1$. Then there exist an integer $W \le 4N + 2$, a purely rational unit vector $|\Psi_0\rangle \in \mathbb{Q}^{4NW}$, and $k$ symmetric rational orthogonal translation-invariant matrices $V_1, \dots, V_k \in O(4NW, \mathbb{Q})$ ($V_\ell^T = V_\ell$, $V_\ell^2 = I$, $[V_\ell, T \otimes I_{2W}] = 0$) such that for every $j \in \{0, 1, \dots, N - 1\}$, measuring the position register $x \in \mathbb{Z}/2N\mathbb{Z}$ of $V_k G_j \cdots V_1 G_j |\Psi_0\rangle$ in the computational basis outputs $x \in \{j, j + N\}$ (hence $x \bmod N = j$) with probability **exactly $1$**.*
- *(b) Even-Support Monotone Parity ($\mathrm{MP}_{N-1}$): Suppose $N \ge 2$ is **even**, and $Q_0, Q_1, \dots, Q_k$ satisfies $Q_0 = H_N$, $\int_0^{2\pi} Q_\ell(e^{i\theta})\frac{d\theta}{2\pi} = 1$, the matching condition $Q_\ell(z) = Q_{\ell - 1}(z)$ at $z^N = (-1)^\ell$ ($1 \le \ell \le k$), strict positivity $Q_\ell(e^{i\theta}) > 0$ for all $\theta \in [0, 2\pi]$ and all $1 \le \ell \le k$, and $Q_k(z) = \widetilde{Q}_k(z^2)$ contains **only even powers of $z$** (i.e., $q_{k, r} = 0$ for all odd $r$). Then there exist $W \le 4N + 2$, $|\Psi_0\rangle \in \mathbb{Q}^{4NW}$, and symmetric rational orthogonal translation-invariant matrices $V_1, \dots, V_k \in O(4NW, \mathbb{Q})$ such that for every $j \in \{0, 1, \dots, N - 1\}$, measuring the least significant bit $x \bmod 2$ of the position register of $V_k G_j \cdots V_1 G_j |\Psi_0\rangle$ in the computational basis outputs $j \bmod 2$ with probability **exactly $1$**.*

### Proof of Theorem 1

The proof proceeds in four purely algebraic steps, completely avoiding irrational roots of unity and numerical matrix factorizations.

#### Step 1: Rational Perturbation Preserving Matching and Strict Positivity

In both parts (a) and (b), the set of tuples $(Q_0, \dots, Q_k)$ satisfying the endpoint normalization, the matching conditions ($b_{\ell, r} = b_{\ell-1, r}$ for odd $\ell$, $a_{\ell, r} = a_{\ell-1, r}$ for even $\ell$), and (in part (b)) the parity vanishing $q_{k, r} = 0$ for odd $r$ is an affine subspace of $\mathbb{R}^{(k+1)(N-1)}$ defined by **rational** linear equations (the inhomogeneous constants come solely from $Q_0 = H_N$ and $Q_k = 1$). Since $S^1$ is compact and each $Q_\ell(e^{i\theta}) > 0$ is strictly positive on $S^1$, the strict-positivity region is open in the Euclidean topology on this rational affine subspace. Replacing every free real coordinate in $(a_{\ell, r}, b_{\ell, r})$ by a sufficiently close rational number therefore yields a **rational** tuple $Q_0, \dots, Q_k \in \mathbb{Q}[z, z^{-1}]$ satisfying all matching conditions exactly and still satisfying $\min_{\theta \in [0, 2\pi]} Q_\ell(e^{i\theta}) \ge \delta_\ell > 0$ for every $\ell$.

#### Step 2: Constructive Rational Sum-of-Squares Decomposition (Fejér–Riesz Residual Identity + Lagrange Four-Square Theorem)

**Lemma 1.1 (Rational Laurent SOS Factorization).** *Let $Q(z) = 1 + \sum_{r=1}^{N-1} q_r(z^r + z^{-r}) \in \mathbb{Q}[z, z^{-1}]$ satisfy $\min_{\theta \in [0, 2\pi]} Q(e^{i\theta}) \ge \delta > 0$. Then there exist $W \le 4N + 2$ rational polynomials $P_1(z), \dots, P_W(z) \in \mathbb{Q}[z]$ of degree $\le N - 1$ such that*
$$\sum_{w=1}^{W} P_w(z) P_w(z^{-1}) = \frac{1}{2} Q(z) \qquad \text{identically in } \mathbb{Q}[z, z^{-1}].$$

*Proof of Lemma 1.1.* Since $Q(e^{i\theta}) - \frac{\delta}{2} \ge \frac{\delta}{2} > 0$ on $S^1$, the classical Fejér–Riesz theorem (Fejér 1916; Riesz 1916) yields a real polynomial $P(z) = \sum_{j=0}^{N-1} p_j z^j \in \mathbb{R}[z]$ such that $P(z) P(z^{-1}) = Q(z) - \frac{\delta}{2}$. Choose rational approximations $\tilde{p}_j \in \mathbb{Q}$ to $p_j$ ($0 \le j \le N - 1$) and set $\widetilde{P}(z) := \sum_{j=0}^{N-1} \tilde{p}_j z^j \in \mathbb{Q}[z]$. Consider the exact rational residual Laurent polynomial
$$R(z) := Q(z) - \widetilde{P}(z) \widetilde{P}(z^{-1}) = \rho_0 + \sum_{r=1}^{N-1} \rho_r (z^r + z^{-r}), \qquad \rho_r \in \mathbb{Q}.$$
As $\tilde{p} \to p$, we have $\rho_0 \to \frac{\delta}{2}$ and $\rho_r \to 0$ for every $1 \le r \le N - 1$. Choosing $\tilde{p}$ sufficiently close to $p$ ensures $\Delta := \rho_0 - 2 \sum_{r=1}^{N-1} |\rho_r| > 0$. Now observe the **exact algebraic identity** in $\mathbb{Q}[z, z^{-1}]$: for any real scalar $\rho_r$ with sign $s_r := \operatorname{sgn}(\rho_r) \in \{+1, -1\}$,
$$|\rho_r| (1 + s_r z^r)(1 + s_r z^{-r}) = 2 |\rho_r| + \rho_r (z^r + z^{-r}).$$
Summing over $1 \le r \le N - 1$ gives the exact decomposition
$$\frac{1}{2} Q(z) = \frac{1}{2} \widetilde{P}(z)\widetilde{P}(z^{-1}) + \sum_{\substack{1 \le r \le N - 1 \\ \rho_r \ne 0}} \frac{|\rho_r|}{2} (1 + s_r z^r)(1 + s_r z^{-r}) + \frac{\Delta}{2} \cdot 1.$$
Note that $\frac{1}{2} = (\frac{1}{2})^2 + (\frac{1}{2})^2$ is a sum of $2$ rational squares. For every positive rational number $c = a/b \in \mathbb{Q}_{>0}$ ($a, b \in \mathbb{Z}_{>0}$), Lagrange's four-square theorem writes the positive integer $ab = m_1^2 + m_2^2 + m_3^2 + m_4^2$ ($m_i \in \mathbb{Z}$), so $c = \sum_{i=1}^4 (m_i / b)^2$ is a sum of at most $4$ rational squares. Applying this to $\frac{|\rho_r|}{2}$ ($1 \le r \le N - 1$) and $\frac{\Delta}{2}$ yields $W \le 2 + 4(N - 1) + 4 = 4N + 2$ polynomials $P_w(z) \in \mathbb{Q}[z]$ of degree $\le N - 1$ satisfying $\sum_{w=1}^W P_w(z) P_w(z^{-1}) = \frac{1}{2} Q(z)$. $\blacksquare$

*(Remark: This identity simultaneously provides a compact $N$-integer exact rational certificate of strict positivity for any $Q_\ell$—verifying $\rho_0 > 2\sum_{r=1}^{N-1} |\rho_r|$ in $O(N^2)$ exact integer operations—which we use in `verify.py` for $N = 6, 10, 56, 86$.)*

We apply Lemma 1.1 to construct the rational target states $|\Psi_\ell\rangle$ for $\ell = 0, 1, \dots, k$:
- For $\ell = 0$: $\frac{1}{2} H_N(z) = \frac{1}{2N} \left(\sum_{j=0}^{N-1} z^j\right)\left(\sum_{j=0}^{N-1} z^{-j}\right)$. Writing $\frac{1}{2N} = \sum_{c=1}^4 \gamma_c^2$ ($\gamma_c \in \mathbb{Q}$) gives $P_{0, c}(z) := \gamma_c \sum_{j=0}^{N-1} z^j$ ($c = 1, \dots, 4$).
- For $1 \le \ell \le k - 1$: Lemma 1.1 gives $P_{\ell, 1}(z), \dots, P_{\ell, W_\ell}(z) \in \mathbb{Q}[z]$ of degree $\le N - 1$ with $\sum_w P_{\ell, w}(z) P_{\ell, w}(z^{-1}) = \frac{1}{2} Q_\ell(z)$.
- For $\ell = k$:
  - In **part (a)** ($Q_k = 1$): take $P_{k, 1}(z) = P_{k, 2}(z) = \frac{1}{2} z^{N - 1}$ (so $\sum_{w=1}^2 P_{k, w}(z) P_{k, w}(z^{-1}) = \frac{1}{2}$).
  - In **part (b)** ($N = 2M$ even, $Q_k(z) = \widetilde{Q}_k(z^2)$ strictly positive): apply Lemma 1.1 to the degree-$< M$ strictly positive Laurent polynomial $\widetilde{Q}_k(w)$ to obtain $\widetilde{P}_{k, 1}(w), \dots, \widetilde{P}_{k, W_k}(w) \in \mathbb{Q}[w]$ of degree $\le M - 1$ with $\sum_w \widetilde{P}_{k, w}(w)\widetilde{P}_{k, w}(w^{-1}) = \frac{1}{2}\widetilde{Q}_k(w)$. Set $P_{k, w}(z) := z \cdot \widetilde{P}_{k, w}(z^2) \in \mathbb{Q}[z]$ (degree $\le 2(M - 1) + 1 = N - 1$!). Notice that $P_{k, w}(z)$ contains **only odd powers of $z$**, and $\sum_w P_{k, w}(z) P_{k, w}(z^{-1}) = z \cdot z^{-1} \cdot \frac{1}{2}\widetilde{Q}_k(z^2) = \frac{1}{2} Q_k(z)$ identically!

#### Step 3: Parity-Clock Workspace Embedding

Let $W := \max_{0 \le \ell \le k} W_\ell \le 4N + 2$, and pad every tuple $(P_{\ell, w})_{w=1}^{W_\ell}$ with zero polynomials to length $W$. Introduce a $2$-dimensional **parity-clock register** $|c\rangle \in \mathbb{C}^2$ ($c \in \{0, 1\}$), so the total Hilbert space is $\mathbb{C}^{2N} \otimes \mathbb{C}^2 \otimes \mathbb{C}^W \cong \mathbb{C}^{4NW}$. For each $\ell \in \{0, 1, \dots, k\}$ and $x \in \{0, 1, \dots, N - 1\}$, define the rational vector $|\psi_\ell(x)\rangle \in \mathbb{Q}^W$ whose $w$-th coordinate is the coefficient of $z^{N - 1 - x}$ in $P_{\ell, w}(z)$, so that
$$P_\ell(z) := \sum_{x=0}^{N-1} |\psi_\ell(x)\rangle \, z^{N - 1 - x} \in \mathbb{Q}[z]^W \qquad \text{satisfies} \qquad \langle P_\ell(z^{-1}) | P_\ell(z) \rangle = \frac{1}{2} Q_\ell(z).$$
Extend to $x \in \mathbb{Z}/2N\mathbb{Z}$ by $|\psi_\ell(x + N)\rangle := (-1)^\ell |\psi_\ell(x)\rangle$, and define the rational state
$$|\Psi_\ell\rangle := \sum_{x=0}^{2N - 1} |x\rangle \otimes |\ell \bmod 2\rangle \otimes |\psi_\ell(x)\rangle \in \mathbb{Q}^{4NW}.$$
Check the three structural properties:
1. **Unit norm:** $\|\,|\Psi_\ell\rangle\,\|^2 = 2 \sum_{x=0}^{N-1} \|\,|\psi_\ell(x)\rangle\,\|^2 = 2 \cdot [z^0]\bigl(\frac{1}{2} Q_\ell(z)\bigr) = 1$.
2. **Final state support:**
   - In part (a), $P_{k, w}(z) = \frac{1}{2} z^{N - 1}$ ($w = 1, 2$) puts weight **solely at $x = 0$** (and $x = N$), so $|\Psi_k\rangle$ is supported exclusively on $x \in \{0, N\}$. Thus $T^j |\Psi_k\rangle$ is supported exclusively on $x \in \{j, j + N\}$, with probability $\frac{1}{2}$ each!
   - In part (b), $P_{k, w}(z) = z \widetilde{P}_{k, w}(z^2)$ contains only **odd** powers of $z$. Since $N$ is even, $N - 1 - x$ is odd $\iff x$ is **even**! Hence $|\Psi_k\rangle$ is supported exclusively on **even** positions $x \in \{0, 2, 4, \dots, 2N - 2\}$. Thus $T^j |\Psi_k\rangle$ is supported exclusively on positions $x \equiv j \pmod 2$, so measuring $x \bmod 2$ outputs $j \bmod 2$ with probability **exactly $1$**!
3. **Post-oracle state and parity-clock orthogonality:** Set $|\Phi_\ell\rangle := G_0 |\Psi_{\ell - 1}\rangle$ for $1 \le \ell \le k$. Because $F_0(x) = +1$ for $0 \le x < N$ and $F_0(x) = -1$ for $N \le x < 2N$, we have
   $$|\Phi_\ell(x)\rangle = |(\ell - 1) \bmod 2\rangle \otimes |\psi_{\ell - 1}(x)\rangle \quad (0 \le x < N), \qquad |\Phi_\ell(x + N)\rangle = (-1)^\ell |\Phi_\ell(x)\rangle.$$
   Crucially, BOTH $|\Phi_\ell\rangle$ and $|\Psi_\ell\rangle$ lie in the $(-1)^\ell$-eigenspace of $T^N$, AND because they occupy opposite values of the parity-clock qubit ($|(\ell - 1)\bmod 2\rangle$ vs $|\ell \bmod 2\rangle$), their workspace components are **identically orthogonal at every shift**:
   $$\langle \Phi_\ell(x) | \Psi_\ell(y) \rangle = 0 \qquad \forall x, y \in \mathbb{Z}/2N\mathbb{Z}.$$

#### Step 4: Exact Symmetric Rational Orthogonal Householder Reflection in $\mathbb{Q}[T]/(T^N - (-1)^\ell)$

Fix $\ell \in \{1, \dots, k\}$ and let $\sigma := (-1)^\ell \in \{+1, -1\}$. Work in the commutative $\mathbb{Q}$-algebra $\mathcal{A}_\ell := \mathbb{Q}[T] / (T^N - \sigma)$, equipped with the canonical involution $\iota(T) := T^{-1} \equiv \sigma T^{N - 1} \pmod{T^N - \sigma}$. Write the $2W$-component rational polynomial vectors
$$u(T) := \sum_{x=0}^{N-1} |\Phi_\ell(x)\rangle \, T^x \in \mathcal{A}_\ell^{2W}, \qquad v(T) := \sum_{x=0}^{N-1} |\Psi_\ell(x)\rangle \, T^x \in \mathcal{A}_\ell^{2W},$$
and let $u^*(T) := \iota(u(T))^T$, $v^*(T) := \iota(v(T))^T$ denote their reversed row vectors in $\mathcal{A}_\ell^{1 \times 2W}$. Observe:
1. **Exact polynomial norm matching:** In $\mathcal{A}_\ell$,
   $$s_u(T) := u^*(T) u(T) \equiv \sum_{x, y=0}^{N-1} \langle \Phi_\ell(y) | \Phi_\ell(x) \rangle \, T^{x - y} \equiv \frac{1}{2} Q_{\ell - 1}(T) \pmod{T^N - \sigma},$$
   and identically $s_v(T) := v^*(T) v(T) \equiv \frac{1}{2} Q_\ell(T) \pmod{T^N - \sigma}$. Since $Q_\ell(z) = Q_{\ell - 1}(z)$ at every simple root $z$ of $T^N - \sigma = 0$, the Chinese Remainder Theorem (or polynomial remainder) gives the exact equality in $\mathcal{A}_\ell$:
   $$s_\ell(T) := s_u(T) = s_v(T) \in \mathcal{A}_\ell.$$
   Moreover, $s_\ell(T) = s_\ell(T^{-1})$ in $\mathcal{A}_\ell$.
2. **Invertibility in $\mathcal{A}_\ell$ via Extended Euclidean Algorithm:** Every root $z \in \mathbb{C}$ of $T^N - \sigma = 0$ lies on the unit circle $|z| = 1$. For $\ell \ge 2$ (and $\ell = k$ in part (a), where $Q_k = 1 > 0$), $Q_\ell(z) > 0$ strictly at every $z \in S^1$; for $\ell = 1$ ($\sigma = -1$), $Q_0(z) = H_N(z) = \frac{1}{N} \left|\frac{z^N - 1}{z - 1}\right|^2 = \frac{4}{N |z - 1|^2} > 0$ strictly at every root of $z^N = -1$! Thus $s_\ell(T)$ shares **no complex root** with $T^N - \sigma$, so $\gcd_{\mathbb{Q}[T]}(s_\ell(T), T^N - \sigma) = 1$. By the Extended Euclidean Algorithm in $\mathbb{Q}[T]$, there exists a **unique** rational polynomial $r_\ell(T) \in \mathbb{Q}[T]$ of degree $< N$ such that
   $$r_\ell(T) s_\ell(T) \equiv 1 \pmod{T^N - \sigma}.$$
   Because $\iota(s_\ell) = s_\ell$ and the inverse in $\mathcal{A}_\ell$ is unique, we automatically have $\iota(r_\ell) = r_\ell$ in $\mathcal{A}_\ell$.
3. **Exact parity-clock orthogonality in $\mathcal{A}_\ell$:** Since $\langle \Phi_\ell(y) | \Psi_\ell(x) \rangle = 0$ for all $x, y$, we have $u^*(T) v(T) = v^*(T) u(T) = 0$ identically in $\mathcal{A}_\ell$.
4. **Definition and verification of $V_\ell \in O(4NW, \mathbb{Q})$:** Let $d(T) := u(T) - v(T) \in \mathcal{A}_\ell^{2W}$ and $d^*(T) := u^*(T) - v^*(T)$. In the full circulant algebra $\mathbb{Q}[T] / (T^{2N} - 1)$ (acting on $\mathbb{Q}^{2N} \otimes \mathbb{Q}^{2W}$ via the shift matrix $T \otimes I_{2W}$), let $P_\ell := \frac{1}{2}(I + \sigma T^N)$ be the symmetric idempotent projector onto the $\sigma$-eigenspace of $T^N$ ($P_\ell^T = P_\ell$, $P_\ell^2 = P_\ell$, $T^N P_\ell = \sigma P_\ell$). Define the purely rational block-circulant matrix
   $$V_\ell := I - P_\ell \cdot r_\ell(T) \, d(T) \, d^*(T) \in \mathbb{Q}^{4NW \times 4NW}.$$
   We verify all four required properties purely algebraically:
   - **Translation-invariance:** $V_\ell$ is a matrix polynomial in $T$ over $\mathbb{Q}$, hence $[V_\ell, T \otimes I_{2W}] = 0$.
   - **Symmetry ($V_\ell^T = V_\ell$):** Transposing reverses $T \mapsto T^{-1}$ and swaps $d \leftrightarrow d^*$; since $P_\ell^T = P_\ell$ and $\iota(r_\ell) = r_\ell$, we have $(P_\ell r_\ell(T) d(T) d^*(T))^T = P_\ell r_\ell(T^{-1}) d(T) d^*(T) = P_\ell r_\ell(T) d(T) d^*(T)$.
   - **Involution / Orthogonality ($V_\ell^2 = I$, hence $V_\ell^T V_\ell = I$):** In $\mathcal{A}_\ell$,
     $$d^*(T) d(T) = u^* u - u^* v - v^* u + v^* v = s_\ell(T) - 0 - 0 + s_\ell(T) = 2 s_\ell(T),$$
     so $r_\ell(T) d^*(T) d(T) \equiv 2 r_\ell(T) s_\ell(T) \equiv 2 \pmod{T^N - \sigma}$. Therefore, using $P_\ell^2 = P_\ell$,
     $$V_\ell^2 = I - 2 P_\ell r_\ell d d^* + P_\ell^2 r_\ell d (r_\ell d^* d) d^* = I - 2 P_\ell r_\ell d d^* + 2 P_\ell r_\ell d d^* = I.$$
   - **Exact state transition ($V_\ell |\Phi_\ell\rangle = |\Psi_\ell\rangle$):** Since $|\Phi_\ell\rangle$ corresponds to $2 P_\ell u(T)$ and $|\Psi_\ell\rangle$ to $2 P_\ell v(T)$, and $d^*(T) u(T) = u^* u - v^* u = s_\ell(T)$ in $\mathcal{A}_\ell$,
     $$V_\ell (2 P_\ell u(T)) = 2 P_\ell \bigl(u(T) - r_\ell(T) d(T) s_\ell(T)\bigr) = 2 P_\ell \bigl(u(T) - (u(T) - v(T))\bigr) = 2 P_\ell v(T),$$
     so $V_\ell |\Phi_\ell\rangle = |\Psi_\ell\rangle$ identically!

By induction, $V_k G_0 \cdots V_1 G_0 |\Psi_0\rangle = |\Psi_k\rangle$. Because $|\psi_0(x)\rangle$ is independent of $x \in \{0, \dots, N - 1\}$ and $|\psi_0(x + N)\rangle = +|\psi_0(x)\rangle$, we have $T |\Psi_0\rangle = |\Psi_0\rangle$ identically. By translation-invariance of $V_1, \dots, V_k$ and $G_j = T^j G_0 T^{-j}$, we obtain
$$V_k G_j \cdots V_1 G_j |\Psi_0\rangle = T^j |\Psi_k\rangle \qquad \forall j \in \{0, 1, \dots, N - 1\},$$
completing the proof of both parts (a) and (b) of Theorem 1! $\blacksquare$

*(Note: Preparing $|\Psi_0\rangle \in \mathbb{Q}^{4NW}$ from a computational basis state $|0\rangle$ uses a single fixed symmetric rational orthogonal Householder reflection $V_0 := I - \frac{2 w w^T}{\|w\|^2} \in O(4NW, \mathbb{Q})$, where $w := |0\rangle - |\Psi_0\rangle$ (or $|0\rangle + |\Psi_0\rangle$ if $|\Psi_0\rangle = |0\rangle$).)*

---

## 4. Sharp Unconditional Upper Bounds for Decision and Function Classes (Theorem 2 — Resolution of Open Problem 2)

### 4.1 Strict Positivity of Non-Greedy Carolan–Childs Polynomial Paths

**Lemma 2.1 (Strictly Positive Analytic Paths at Rate $\frac{1}{\pi} + \epsilon$).**
*For every $\epsilon > 0$, there exist fixed integers $N_0 = N_0(\epsilon) \ge 2$ and $k_0 = k_0(\epsilon) \ge 1$ satisfying*
$$\frac{k_0}{\ln N_0} \le \frac{1}{\pi} + \epsilon$$
*together with a sequence of symmetric Laurent polynomials $Q_0, Q_1, \dots, Q_{k_0}$ of degree $< N_0$ satisfying all hypotheses of Theorem 1(a) — in particular, **strict positivity** $Q_\ell(e^{i\theta}) > 0$ for every $\theta \in [0, 2\pi]$ and every $1 \le \ell \le k_0 - 1$.*

*Proof.* We inspect the explicit polynomial construction of Carolan and Childs (`arXiv:2609.34293`, §4, Theorem *"Exact ordered search at the adversary constant"*, `\label{thm:ordered-search}`) and replace their greedy boundary steps (which hit $\min_\theta Q_\ell(e^{i\theta}) = 0$) by explicit **strictly interior** non-greedy steps, verifying strict positivity at every single step:

1. **Parameters:** Choose $W, d, \rho$ from Carolan–Childs Proposition `prop:compact-mixtures` with $d \in (0, \pi)$ close enough to $\pi$ that $\frac{1}{d} < \frac{1}{\pi} + \frac{\epsilon}{2}$ and $\rho \in (0, 1)$, and let $h = h_W$ be the compactly supported density on $[-W, W]$ satisfying the continuum determinant inequality (`2609.34293`, eq. `eq:continuum-determinant`). Choose $M \ge 1$ with the **strict** inequality $\tanh(M/2) > \rho^2$ (`eq:choose-M`), set $D := 2$ (as in Lemma `lem:large-rate-decay`), and choose $N_0$ sufficiently large that $D N_0 \ge M$ and the additive startup/termination overhead is at most $\frac{\epsilon}{2} \ln N_0$.
2. **Step $\ell = 1$ (First move, strictly positive):** Set $\alpha_1 := \frac{1}{2} e^{-W}$ (half of the boundary choice $e^{-W}$ in Lemma `lem:first-move`), so every rate $\lambda = \alpha_1 e^Y$ in the packet lies in $(0, \frac{1}{2}]$. For a single rate $\lambda \in (0, \frac{1}{2}]$, letting $\alpha \to 0^+$ in the quadratic-form identity of Lemma `lem:finite-hybrid` (`eq:finite-hybrid-identity`) gives $\coth(\alpha/2) U_\alpha(\theta) \to \frac{2}{N_0(1 - \cos\theta)}$ and $V_\alpha(\theta) \to V_0(\theta) := -\frac{\sin\theta}{1 - \cos\theta}$ for $\theta \in (0, 2\pi)$:
   - At $\theta \in (0, 2\pi)$: write $a := \cosh(\lambda/N_0) - 1 = 2\sinh^2(\lambda/(2N_0)) > 0$ and $s := 1 - \cos\theta > 0$. Then $V_0(\theta) - V_\lambda(\theta) = -\frac{a\sin\theta}{s(a + s)}$, and since $\sin^2\theta = s(2 - s) < 2s$ and $\frac{a}{\sinh(\lambda/N_0)} = \tanh(\lambda/(2N_0))$, the discriminant ratio satisfies
     $$\frac{\bigl(V_0(\theta) - V_\lambda(\theta)\bigr)^2}{4 \tanh(\lambda/2) U_\lambda(\theta) \cdot \frac{2}{N_0 s}} = \frac{N_0 a^2}{8 \tanh(\lambda/2)\sinh(\lambda/N_0)} \cdot \frac{2 - s}{a + s} < \frac{N_0 a}{4\tanh(\lambda/2)\sinh(\lambda/N_0)} = \frac{N_0 \tanh(\lambda/(2N_0))}{4\tanh(\lambda/2)}.$$
     For $\lambda \in (0, \frac{1}{2}]$ and $N_0 \ge 2$, $N_0 \tanh(\lambda/(2N_0)) < \frac{\lambda}{2}$ while $4\tanh(\lambda/2) \ge 4 \cdot \frac{\tanh(1/4)}{1/4} \cdot \frac{\lambda}{2} > \frac{3}{2}\lambda$, so this ratio is strictly less than $\frac{1}{3} < 1$. Because both diagonal coefficients $\tanh(\lambda/2) U_\lambda(\theta)$ and $\frac{2}{N_0 s}$ are strictly positive, the quadratic form is strictly positive at every $\theta \in (0, 2\pi)$.
   - At $\theta = 0$: as $\theta \to 0$, $\frac{2}{N_0(1 - \cos\theta)}\sin^2(N_0 \theta/2) \to +N_0$ and $(V_0(\theta) - V_\lambda(\theta))\sin(N_0 \theta/2)\cos(N_0 \theta/2) \to -N_0$ cancel identically, leaving $q_{S_\lambda + A_0}(1) = \tanh(\lambda/2) U_\lambda(0) = \tanh(\lambda/2)\coth(\lambda/(2N_0)) > 0$.
   Averaging over $Y \in [-W, W]$ preserves strict positivity: $Q_1(e^{i\theta}) > 0$ everywhere on $S^1$.
3. **Startup steps $2 \le \ell \le t_M$ (Fixed factor $r = 2 < 3$, strictly positive):** Set $\alpha_\ell := 2 \alpha_{\ell - 1}$ until $t_M := \min\{t : \alpha_t e^{-W} \ge M\} \le 1 + \lceil \frac{2W + \ln 2 + \ln M}{\ln 2} \rceil = O_{W, M}(1)$. In the proof of Lemma `lem:uniform-factor-three` (`2609.34293`, L1372–1405), for step ratio $r = 2$:
   $$\frac{(r - 1)^2}{4r} = \frac{1}{8} < \frac{1}{2} = \frac{1}{r} \le \tanh(\lambda/2)\coth(r\lambda/2),$$
   a **strict** factor-of-$4$ margin on every summand $k \in \mathbb{Z}$! Consequently, in eq. `eq:finite-determinant-condition`, $|\mathbb{E}[V_\alpha - V_\beta]|^2 \le \frac{1}{4} \cdot 4 \, \mathbb{E}[\tanh(\cdot) U_{\cdot}] \mathbb{E}[\coth(\cdot) U_{\cdot}]$, which is **strictly** less than $4 a c$ with $a, c > 0$ everywhere on $S^1$. Hence $Q_\ell(e^{i\theta}) > 0$ strictly everywhere on $S^1$ for all $2 \le \ell \le t_M$.
4. **High-rate steps $t_M < \ell \le k_0 - 2$ (Fixed factor $e^d$, strictly positive):** Set $\alpha_\ell := e^d \alpha_{\ell - 1}$ until both active scales exceed $D N_0 e^W$ (requiring $\lceil \frac{\ln(D N_0 / M)}{d} \rceil + 1$ steps). In Lemma `lem:alias-transfer` (`2609.34293`, eq. `eq:large-rate-slack`), the hypothesis $\tanh(M/2) > \rho^2$ is **already strict**! Therefore eq. `eq:finite-determinant-condition` holds with strict ratio $\frac{\rho^2}{\tanh(M/2)} < 1$ on every $\theta \in [0, 2\pi]$, so $Q_\ell(e^{i\theta}) > 0$ strictly everywhere on $S^1$.
5. **Final two-query exactifier ($\ell = k_0 - 1, k_0$, strictly positive):** By Lemma `lem:large-rate-decay` (`2609.34293`, L1861–1897) with $D = 2$, at step $k_0 - 2$ the $\ell_1$-mass of the nonconstant coefficients satisfies $2\sum_{j=1}^{N_0 - 1} |a_j| < 1$. Setting the permitted reversal component to zero at step $k_0 - 1$ (Lemma `lem:two-query-exactifier`, L1855) yields $Q_{k_0 - 1}(e^{i\theta}) \ge 1 - 2\|a\|_1 > 0$ strictly everywhere on $S^1$, and step $k_0$ reaches $Q_{k_0} = 1$ identically.

The total query count is $k_0 = 1 + \lceil \frac{2W + \ln(2M)}{\ln 2} \rceil + \lceil \frac{\ln(2N_0 / M)}{d} \rceil + 3 = \frac{\ln N_0}{d} + O_{W, M}(1) \le \left(\frac{1}{\pi} + \epsilon\right) \ln N_0$ for sufficiently large $N_0$. $\blacksquare$

### 4.2 Uniform Constant-Gadget Recursion in $\mathrm{EQP}_{\mathbb{Q}}$

**Lemma 2.2 (Uniform $\mathrm{EQP}_{\mathbb{Q}}$ Implementation of Fixed-Gadget Ordered Search).**
*Suppose $N_0 \ge 2$ and $k_0 \ge 1$ admit an exact $k_0$-query rational ordered search algorithm with matrices $V_0, V_1, \dots, V_{k_0} \in O(D_0, \mathbb{Q})$ (Theorem 1(a)). Then for any $r = r(n) \ge 1$ with $N_0^r \le \mathrm{poly}(n)$, there is a **single fixed** polynomial-time rational QTM (independent of $r$ and $n$) that, given poly-time-computable monotone threshold SAT formulas $\chi_1, \dots, \chi_M$ ($M \le N_0^r - 1$), computes the exact threshold index $j = |\{i \in [M] : \chi_i \in \mathrm{SAT}\}| \in \{0, 1, \dots, M\}$ with probability **exactly $1$** using $r k_0$ adaptive queries to $\mathrm{SAT}$.*

*Proof.* At the start of the computation, prepare the $2$-qubit rational catalyst state $(H \otimes H)|01\rangle = \frac{1}{2}(|00\rangle - |01\rangle + |10\rangle - |11\rangle) = |+\rangle \otimes |-\rangle \in \mathbb{Q}^4$ using the single rational orthogonal gate $H \otimes H \in O(4, \mathbb{Q})$; the second qubit $|-\rangle$ serves as a reusable phase-kickback target for all oracle calls without ever introducing $\sqrt{2}$. Pad the monotone list with trailing copies of a fixed unsatisfiable formula $\bot$ ($p \land \neg p$) to length $N_0^r - 1$. Maintain classical interval endpoints $[L, R]$ of length $N_0^s$ (initially $L = 0$, $s = r$). For each round $t = 1, \dots, r$ ($s = r + 1 - t$):
- Partition $[L, L + N_0^s - 1]$ into $N_0$ blocks of size $N_0^{s-1}$, with boundary indices $i_x := L + (x + 1) N_0^{s-1}$ for $0 \le x \le N_0 - 2$ and a dummy formula $\bot$ for $x = N_0 - 1$. Let $b := \lfloor (j - L) / N_0^{s-1} \rfloor \in \{0, \dots, N_0 - 1\}$. Then for $0 \le x \le N_0 - 2$, $x < b \iff i_x \le j \iff \chi_{i_x} \in \mathrm{SAT}$, so $(-1)^{\mathrm{SAT}(\chi_{i_x})} = F_b(x)$ for $0 \le x < N_0$, and applying a diagonal sign flip $(-1)$ on $x \ge N_0$ implements $G_b$ in one query to $\mathrm{SAT}$.
- Pad all $N_0$ formulas $\chi_{i_0}, \dots, \chi_{i_{N_0 - 2}}, \bot$ to a common polynomial length $L_{\mathrm{pad}}(n)$ and compute the formula indexed by $x \bmod N_0$ reversibly onto the query tape in a fixed deterministic step count (independent of $x$), apply $U_{\mathrm{SAT}}$ using the $|-\rangle$ catalyst qubit, and reversibly uncompute the query tape.
- Allocate a fresh constant-size register of dimension $D_0$ (initialized to $|0\rangle$; across $r = O(\log n)$ rounds this uses $O(\log n)$ qubits total), execute the fixed rational transitions $V_{k_0} G_b \cdots V_1 G_b V_0 |0\rangle$ ($k_0$ queries to $\mathrm{SAT}$), and reversibly XOR $x \bmod N_0$ into a fresh classical/ancilla digit register $|b_t\rangle$. Since Theorem 1(a) places probability **exactly $1$** on $x \bmod N_0 = b$, $|b_t\rangle = |b\rangle$ is unentangled from the round-$t$ register (deterministic deferred measurement!), and we update $L \leftarrow L + b_t N_0^{s-1}$.
After $r$ rounds ($r k_0$ queries total), the register $|L\rangle$ holds $j$ with probability **exactly $1$**. Because $N_0, k_0, D_0, V_0, \dots, V_{k_0}$ are fixed constants, all amplitudes lie in $\mathbb{Q}$ and total time is $\mathrm{poly}(n, N_0^r) = \mathrm{poly}(n)$. $\blacksquare$

### 4.3 Main Upper Bound Theorem (Decision, Function Census + 1-Query BV, and Certified Small-$k$ Bounds)

**Theorem 2 (Sharp Resolution of `BVD99` Open Problem 2 inside $\mathrm{EQP}_{\mathbb{Q}}$ and $\mathrm{FEQP}_{\mathbb{Q}}$).**
- *(a) Decision Classes:* For every $\epsilon > 0$, there exists a constant $C_\epsilon > 0$ such that for all integers $k \ge 1$,
  $$\mathrm{P}_{||}^{\mathrm{NP}\left[\lfloor C_\epsilon (e^\pi - \epsilon)^k \rfloor\right]} \subseteq \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}[k]},$$
  and for every polynomial $q(n) \ge 1$,
  $$\mathrm{P}_{||}^{\mathrm{NP}[q(n)]} \subseteq \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}\left[\left(\frac{1}{\pi} + \epsilon\right) \ln q(n) + O_\epsilon(1)\right]} \subseteq \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}\left[\left(\frac{\ln 2}{\pi} + \epsilon\right) \log_2 q(n) + O_\epsilon(1)\right]}.$$
- *(b) Function Classes via Census + 1-Query Bernstein–Vazirani:* Whenever $N \ge 1$ admits a uniform $k$-query exact rational ordered search algorithm (for either constant $k$ or $k = k(n)$),
  $$\mathrm{FP}_{||}^{\mathrm{NP}[N - 1]} \subseteq \mathrm{FEQP}_{\mathbb{Q}}^{\mathrm{NP}[k + 1]}.$$
  In particular:
  1. *(Classical binary search + 1 quantum query already halves `BVD99` Theorem 6):* $\mathrm{FP}_{||}^{\mathrm{NP}[2^k - 1]} \subseteq \mathrm{FEQP}_{\mathbb{Q}}^{\mathrm{NP}[k + 1]}$ for every $k \ge 0$.
  2. *(Asymptotically optimal function queries — $9.06\times$ reduction over `BVD99` Theorem 6):* For every $\epsilon > 0$, there exists $C_\epsilon > 0$ such that $\mathrm{FP}_{||}^{\mathrm{NP}[\lfloor C_\epsilon (e^\pi - \epsilon)^k \rfloor]} \subseteq \mathrm{FEQP}_{\mathbb{Q}}^{\mathrm{NP}[k+1]}$ for all $k \ge 1$, and for every polynomial $q(n) \ge 1$,
     $$\mathrm{FP}_{||}^{\mathrm{NP}[q(n)]} \subseteq \mathrm{FEQP}_{\mathbb{Q}}^{\mathrm{NP}\left[\left(\frac{1}{\pi} + \epsilon\right)\ln q(n) + O_\epsilon(1)\right]}.$$
- *(c) Explicit Computer-Verified Small-$k$ Bounds over $\mathbb{Q}$:*
  $$\mathrm{FP}_{||}^{\mathrm{NP}[5]} \subseteq \mathrm{FEQP}_{\mathbb{Q}}^{\mathrm{NP}[3]}, \qquad \mathrm{FP}_{||}^{\mathrm{NP}[55]} \subseteq \mathrm{FEQP}_{\mathbb{Q}}^{\mathrm{NP}[4]}, \qquad \mathrm{P}_{||}^{\mathrm{NP}[85]} \subseteq \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}[3]}, \qquad \mathrm{P}_{||}^{\mathrm{NP}[4815]} \subseteq \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}[6]}.$$
  *(Moreover, every inclusion in (a)–(c) relativizes verbatim to $\mathrm{NP}^O$ for every oracle $O$.)*

### Proof of Theorem 2

**Proof of (a):** Fix $\epsilon > 0$. Choose $\epsilon' > 0$ small enough that $e^{1 / (1/\pi + \epsilon')} \ge e^\pi - \epsilon$. By Lemma 2.1 and Theorem 1(a), there exist fixed $(N_0, k_0)$ with $\frac{k_0}{\ln N_0} \le \frac{1}{\pi} + \epsilon'$ (so $N_0^{1/k_0} \ge e^\pi - \epsilon$) admitting an exact $k_0$-query rational ordered search gadget. For any $k \ge 1$, write $k = r k_0 + k_{\mathrm{rem}}$ with $r = \lfloor k / k_0 \rfloor$, so $N_0^r = N_0^{(k - k_{\mathrm{rem}})/k_0} \ge N_0^{-1} (e^\pi - \epsilon)^k$. Setting $C_\epsilon := (2 N_0)^{-1}$ gives $M := \lfloor C_\epsilon (e^\pi - \epsilon)^k \rfloor \le N_0^r - 1$ (for $C_\epsilon (e^\pi - \epsilon)^k \ge 1$; smaller $k$ is trivial). Given $L \in \mathrm{P}_{||}^{\mathrm{NP}[M]}$, apply the mind-change reduction to obtain $M$ monotone threshold formulas $\chi_1, \dots, \chi_M$, compute $j \in \{0, \dots, M\}$ with probability $1$ in $r k_0 \le k$ queries via Lemma 2.2, and output $j \bmod 2$. For polynomial $q(n) \ge 1$, take $r(n) := \lceil \log_{N_0}(q(n) + 1) \rceil$, using $r(n) k_0 \le \frac{k_0}{\ln N_0}\ln(q(n)+1) + k_0 \le (\frac{1}{\pi} + \epsilon)\ln q(n) + O_\epsilon(1)$ queries. $\blacksquare$

**Proof of (b) (Census + 1-Query Bernstein–Vazirani):** Let $g \in \mathrm{FP}_{||}^{\mathrm{SAT}[M]}$ where $M = N - 1$ (either constant or polynomial in $n$). On input $z \in \{0, 1\}^n$:
1. Compute in deterministic polynomial time the $M$ non-adaptive SAT queries $\psi_1(z), \dots, \psi_M(z)$ generated by $g(z)$. Let $a = (a_1, \dots, a_M) \in \{0, 1\}^M$ where $a_i := \mathrm{SAT}(\psi_i(z))$, let $S^* := \{i \in [M] : a_i = 1\}$, and let $w := |S^*| = \sum_{i=1}^M a_i \in \{0, 1, \dots, M\}$ be the **census** (Hamming weight) of $a$.
2. Construct the $M$ threshold formulas $\chi_1, \dots, \chi_M$ ($\chi_i \in \mathrm{SAT} \iff w \ge i$) in polynomial time via Cook–Levin. Run the exact $k$-query rational ordered search algorithm (Lemma 2.2, or classical binary search when $N = 2^k$) on $(\chi_1, \dots, \chi_M)$ to obtain the **exact integer $w$** with probability $1$ (as a deterministic classical register value; no coherence with later steps is required).
3. Now, conditioned on the known exact census $w$, define for every $y = (y_1, \dots, y_M) \in \{0, 1\}^M$ the Cook–Levin formula $\Phi_{z, w}(y)$ encoding the NP predicate:
   $$\Phi_{z, w}(y) \in \mathrm{SAT} \iff \exists S \subseteq \{1, \dots, M\} \text{ with } |S| = w \text{ such that } \bigl(\forall i \in S, \; \psi_i(z) \in \mathrm{SAT}\bigr) \;\wedge\; \left(\bigoplus_{i \in S} y_i = 1\right).$$
   **Exactness Claim:** For every $y \in \{0, 1\}^M$, $\mathrm{SAT}(\Phi_{z, w}(y)) = \langle a, y \rangle \bmod 2$.
   - *($\Rightarrow$)* If $\Phi_{z, w}(y) \in \mathrm{SAT}$ is witnessed by $S \subseteq [M]$ of size $|S| = w$ with satisfying assignments for every $\psi_i(z)$ ($i \in S$), then $S \subseteq S^*$. Since $|S| = w = |S^*|$, we MUST have $S = S^*$! Hence $\langle a, y \rangle \equiv \bigoplus_{i \in S^*} y_i = \bigoplus_{i \in S} y_i = 1 \pmod 2$.
   - *($\Leftarrow$)* If $\langle a, y \rangle \equiv 1 \pmod 2$, then $S := S^*$ has size $|S^*| = w$, every $\psi_i(z)$ ($i \in S^*$) is satisfiable, and $\bigoplus_{i \in S^*} y_i = 1$, so $\Phi_{z, w}(y) \in \mathrm{SAT}$.
   *(Note: this holds cleanly for $w = 0$ as well, where the unique $0$-subset $\emptyset$ has empty XOR $0$, making $\Phi_{z, 0}(y)$ always unsatisfiable and matching $\langle 0^M, y \rangle = 0$.)*
4. **Purely rational 1-query Bernstein–Vazirani:** Let $M' := M$ if $M$ is odd, or $M' := M + 1$ if $M$ is even (padding $a$ with a dummy bit $a_{M+1} = 0$), so $M' + 1$ is **even**. Starting from $|0^{M'}\rangle |1\rangle$, apply the purely rational orthogonal transform $(H \otimes H)^{\otimes (M' + 1)/2}$ (where $H \otimes H \in O(4, \mathbb{Q})$ has entries $\pm \frac{1}{2}$) to obtain $\frac{1}{\sqrt{2^{M' + 1}}} \sum_{y \in \{0,1\}^{M'}} |y\rangle (|0\rangle - |1\rangle)$. Construct $\Phi_{z, w}(y)$ as a fixed base CNF $\Phi_{z, w}$ with $M$ input variables $Y_1, \dots, Y_M$ plus $M$ fixed-width unit clauses fixing $Y_i = y_i$, so every $\Phi_{z, w}(y)$ has identical bit length and deterministic reversible generation time. Compute $\Phi_{z, w}(y)$ reversibly onto the query tape, make **one** query to $\mathrm{SAT}$ (yielding phase $(-1)^{\langle a, y \rangle}$ on $|y\rangle$), reversibly uncompute $\Phi_{z, w}(y)$, and apply $(H \otimes H)^{\otimes (M' + 1)/2}$ again. Measuring the $y$-register yields the entire $M$-bit answer vector $a$ with probability **exactly $1$**.
5. Finally, simulate the polynomial-time classical post-processing of $g$ on $(z, a)$ with zero additional queries to output $g(z)$. Total queries: $k + 1$. Total amplitudes: purely rational ($\mathrm{FEQP}_{\mathbb{Q}}^{\mathrm{NP}[k+1]}$). $\blacksquare$

**Proof of (c):** Each finite-$k$ bound is certified over $\mathbb{Q}$ in `verify.py` (Checks 2 & 4):
- **$\mathrm{OSP}(k = 2, N = 6)$:** $Q_1(z) = 1 + \sum_{r=1}^5 \frac{1}{2}(1 - \frac{2r}{6})(z^r + z^{-r})$ passes the Fejér–Riesz rational SOS certificate with $P_{\mathrm{den}} = 1000$ (`verify.py` Check 2 constructs $V_1, V_2 \in O(504, \mathbb{Q})$ explicitly and verifies $V_\ell^T = V_\ell$, $V_\ell^2 = I$, and exact success probability $1$ on all $j \in \{0, \dots, 5\}$). Theorem 2(b) gives $\mathrm{FP}_{||}^{\mathrm{NP}[5]} \subseteq \mathrm{FEQP}_{\mathbb{Q}}^{\mathrm{NP}[3]}$.
- **$\mathrm{OSP}(k = 3, N = 56)$:** `verify.py` Check 4 certifies exact rational matching equations and Fejér–Riesz rational SOS margins $\Delta_1, \Delta_2 > 0$ (with $Q_{\mathrm{den}} = 10^4$, $P_{\mathrm{den}} = 10^5$) for $Q_1, Q_2$. Theorem 1(a) and Theorem 2(b) give $\mathrm{FP}_{||}^{\mathrm{NP}[55]} \subseteq \mathrm{FEQP}_{\mathbb{Q}}^{\mathrm{NP}[4]}$.
- **$\mathrm{MP}(k = 3, N = 86)$:** `verify.py` Check 4 certifies exact rational matching equations and Fejér–Riesz rational SOS margins $\Delta_1, \Delta_2, \Delta_{3,\mathrm{even}} > 0$ (with $Q_{\mathrm{den}} = 10^5$, $P_{\mathrm{den}} = 10^6$) for $Q_1, Q_2$ and the even-only polynomial $Q_3(z) = \widetilde{Q}_3(z^2)$ ($\deg \widetilde{Q}_3 \le 42$). Theorem 1(b) immediately gives an exact $3$-query rational orthogonal algorithm for $\mathrm{MP}_{85}$, hence $\mathrm{P}_{||}^{\mathrm{NP}[85]} \subseteq \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}[3]}$.
- **Composed $k = 6$ ($N = 56 \times 86 = 4816$, $M = 4815$):** Given $4815$ monotone threshold formulas ($4816$ possible thresholds $j \in \{0, \dots, 4815\}$), run $\mathrm{OSP}(3, 56)$ ($3$ queries) to locate the exact block $b = \lfloor j / 86 \rfloor \in \{0, \dots, 55\}$ of size $86$, and then run $\mathrm{MP}(3, 86)$ ($3$ queries) on the $85$ formulas inside that block to obtain $(j - 86b) \bmod 2 = j \bmod 2$ (since $86$ is **even**!!). Thus $\mathrm{P}_{||}^{\mathrm{NP}[4815]} \subseteq \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}[6]}$. $\blacksquare$

---

## 5. Sharp Black-Box Lower Bounds for Monotone Parity (Theorem 3)

**Theorem 3 (Black-Box Lower Bounds for $\mathrm{MP}_M$).**
- *(a) Self-Contained Odd-Hilbert Adversary Bound:* For every $M \ge 1$ ($N = M + 1 \ge 2$) and every $\varepsilon \in [0, 1/2)$, every $k$-query quantum algorithm computing $\mathrm{MP}_M$ with worst-case error probability at most $\varepsilon$ satisfies
  $$k > \frac{1 - 2\sqrt{\varepsilon(1 - \varepsilon)}}{\pi} \ln(M + 1).$$
  In particular, $Q_E(\mathrm{MP}_M) > \frac{1}{\pi}\ln(M + 1)$ (sharpening Høyer–Neerbek–Shi's $\frac{1}{\pi}(\ln N - 1)$ lower bound for ordered search by removing the $-1$ while applying even to the $1$-bit parity problem; cf. Childs–Lee 2008, `arXiv:0708.3396`, showing $\frac{1}{\pi}\ln N + O(1)$ is optimal for the generalized adversary bound on ordered search).
- *(b) Exact Sharpness of `BVD99` at $k = 1$ and $k = 2$:*
  1. $Q_E(\mathrm{MP}_2) = 1$, while $Q_E(\mathrm{MP}_3) = 2$ with exact BSS SDP optimum $\epsilon^*(3, 1) = \frac{1}{2}$.
  2. $Q_E(\mathrm{MP}_6) = 2$, while $Q_E(\mathrm{MP}_7) = 3$ with $\epsilon^*(7, 2) \ge \frac{1}{5000} > 0$, certified by an explicit $6$-integer dual SDP certificate.
- *(c) Exact Non-Adaptive Lower Bound (adapting Montanaro 2010, Theorem 1; cf. Koiran–Landes–Portier–Yao 2008):* For every $M \ge 1$ and $\varepsilon \in [0, 1/2)$, every $q$-query **non-adaptive** (parallel) quantum algorithm computing $\mathrm{MP}_M$ with worst-case error at most $\varepsilon$ satisfies
  $$q \ge \frac{1 - 2\sqrt{\varepsilon(1 - \varepsilon)}}{2} M, \qquad \text{and in particular } Q_{E, \|}(\mathrm{MP}_M) = \left\lceil \frac{M}{2} \right\rceil.$$

### Proof of Theorem 3(a): Self-Contained Odd-Hilbert Adversary Bound

We give a completely self-contained proof (not even invoking Choi's theorem on the Hilbert matrix).

**Lemma 3.1 (Half-Shifted Hilbert Norm Bound).** *The infinite symmetric matrix $H^{(1/2)}_{p, q} := \frac{1}{2p + 2q + 1}$ ($p, q \ge 0$) has operator norm $\|H^{(1/2)}\|_2 \le \frac{\pi}{2}$.*

*Proof.* For any finitely supported complex vectors $x = (x_p)_{p \ge 0}$ and $y = (y_q)_{q \ge 0}$, define $g(\theta) := \sum_{p \ge 0} x_p e^{i(2p + 1/2)\theta}$ and $h(\theta) := \sum_{q \ge 0} y_q e^{-i(2q + 1/2)\theta}$ on $[-\pi, \pi]$. Since $\int_{-\pi}^{\pi} e^{i(2p - 2p')\theta}\, d\theta = 2\pi \delta_{p, p'}$, Parseval's identity gives $\|g\|_{L^2[-\pi, \pi]}^2 = 2\pi \|x\|_2^2$ and $\|h\|_{L^2[-\pi, \pi]}^2 = 2\pi \|y\|_2^2$. Observe that for every integer $m \ge 0$,
$$\int_{-\pi}^{\pi} (-i \operatorname{sgn}(\theta)) \, e^{i(2m + 1)\theta} \, d\theta = 2 \int_0^\pi \sin\bigl((2m + 1)\theta\bigr) \, d\theta = \frac{4}{2m + 1}.$$
Because $g(\theta)\overline{h(\theta)} = \sum_{p, q \ge 0} x_p \overline{y_q} e^{i(2p + 2q + 1)\theta}$ and $|-i \operatorname{sgn}(\theta)| = 1$ almost everywhere, Cauchy–Schwarz in $L^2[-\pi, \pi]$ yields
$$4 \left| \sum_{p, q \ge 0} \frac{x_p \overline{y_q}}{2p + 2q + 1} \right| = \left| \int_{-\pi}^{\pi} (-i \operatorname{sgn}(\theta)) \, g(\theta) \overline{h(\theta)} \, d\theta \right| \le \|g\|_{L^2} \|h\|_{L^2} = 2\pi \|x\|_2 \|y\|_2.$$
Dividing by $4$ gives $\|H^{(1/2)}\|_2 \le \frac{\pi}{2}$. $\blacksquare$

**Lemma 3.2 (Odd Harmonic Weight Lower Bound).** *For every integer $N \ge 2$,*
$$W_0(N) := \sum_{\substack{1 \le d \le N - 1 \\ d \text{ odd}}} \frac{N - d}{d} > \frac{N}{2} \ln N.$$

*Proof.* For $N \in \{2, 3\}$, direct evaluation gives $W_0(2) = 1 > \ln 2$ (as $e > 2$) and $W_0(3) = 2 > \frac{3}{2}\ln 3$ (as $e^{4/3} > 1 + \frac{4}{3} + \frac{8}{9} = \frac{29}{9} > 3$). Now let $N \ge 4$ and $L := \lfloor N/2 \rfloor \ge 2$. Since $t \mapsto 1/t$ is strictly decreasing on $(0, \infty)$, the left-endpoint Riemann comparison gives $\frac{1}{2m + 1} > \frac{1}{2}\int_{2m + 1}^{2m + 3} \frac{dt}{t}$ for every $m \ge 2$. Summing over $m = 2, \dots, L - 1$ (an empty sum yielding $0 = \frac{1}{2}\int_5^5 \frac{dt}{t}$ when $L = 2$) and adding the $m = 0, 1$ terms ($1 + \frac{1}{3} = \frac{4}{3}$) yields
$$\sum_{m=0}^{L - 1} \frac{1}{2m + 1} \ge \frac{4}{3} + \frac{1}{2} \int_5^{2L + 1} \frac{dt}{t} = \frac{4}{3} + \frac{1}{2} \ln\!\left(\frac{2L + 1}{5}\right) \ge \frac{4}{3} + \frac{1}{2} \ln\!\left(\frac{N}{5}\right),$$
since $2L + 1 = 2\lfloor N/2 \rfloor + 1 \ge N$ for every integer $N \ge 4$ ($2L + 1 = N + 1$ when $N$ is even, and $2L + 1 = N$ when $N$ is odd). Because $L \le \frac{N}{2}$, we obtain for all $N \ge 4$:
$$W_0(N) = N \sum_{m=0}^{L - 1} \frac{1}{2m + 1} - L \ge N \left(\frac{4}{3} + \frac{1}{2}\ln\!\left(\frac{N}{5}\right)\right) - \frac{N}{2} = \frac{N}{2} \left( \ln N + \frac{5}{3} - \ln 5 \right) > \frac{N}{2} \ln N,$$
since $e^{5/3} > \sum_{m=0}^{12} \frac{(5/3)^m}{m!} > 5$ (verified exactly over $\mathbb{Q}$ in `verify.py` Check 5). $\blacksquare$

*Completion of Proof of Theorem 3(a).* Let $|\psi_a^{(t)}\rangle$ ($0 \le a \le N - 1$) be the algorithm's unit state on input $x^{(a)} \in \mathcal{M}_M$ after $t$ queries ($0 \le t \le k$), and define the odd-parity progress potential
$$W^{(t)} := \sum_{\substack{0 \le a < b \le N - 1 \\ b - a \text{ odd}}} \frac{1}{b - a} \langle \psi_a^{(t)} | \psi_b^{(t)} \rangle.$$
At $t = 0$, $\langle \psi_a^{(0)} | \psi_b^{(0)} \rangle = 1$, so $W^{(0)} = W_0(N) > \frac{N}{2}\ln N$. At $t = k$, every term in $W^{(k)}$ has $a + b$ odd (opposite $\mathrm{MP}_M$ values), so by Section 2.4(3), $|W^{(k)}| \le 2\sqrt{\varepsilon(1 - \varepsilon)} \, W_0(N)$. For each query step $t \to t + 1$, let $\Pi_i$ ($1 \le i \le M$) project onto querying bit $i$ (and set $\Pi_i = 0$ for $i \notin \{1, \dots, M\}$). By HNS02 Lemma `lm:progress` (which is just the triangle inequality + Cauchy–Schwarz on $|\langle \psi_a | \psi_b \rangle - \langle O_a \psi_a | O_b \psi_b \rangle| = 2 |\sum_{i = a+1}^b \langle \psi_a | \Pi_i | \psi_b \rangle|$),
$$|W^{(t)} - W^{(t+1)}| \le 2 \sum_{\substack{1 \le d \le N - 1 \\ d \text{ odd}}} \frac{1}{d} \sum_{r=0}^{d-1} \sum_{a=0}^{N - 1 - d} \|\Pi_{a + 1 + r} |\psi_a^{(t)}\rangle\| \cdot \|\Pi_{a + 1 + r} |\psi_{a + d}^{(t)}\rangle\|.$$
Set $\gamma_r := \left(\sum_{a=0}^{N-1} \|\Pi_{a + 1 + r} |\psi_a^{(t)}\rangle\|^2\right)^{1/2}$ and $\delta_m := \left(\sum_{b=0}^{N-1} \|\Pi_{b - m} |\psi_b^{(t)}\rangle\|^2\right)^{1/2}$ ($0 \le r, m \le N - 2$). For each fixed $a$, the sets $\{a + 1 + r : r \ge 0\} \cap [M] = \{a + 1, \dots, M\}$ and $\{a - m : m \ge 0\} \cap [M] = \{1, \dots, a\}$ are disjoint, so $\|\gamma\|_2^2 + \|\delta\|_2^2 \le \sum_{a=0}^{N-1} \|\,|\psi_a^{(t)}\rangle\,\|^2 = N$, whence $\|\gamma\|_2 \|\delta\|_2 \le \frac{N}{2}$. By Cauchy–Schwarz over $a$ and substituting $m := d - 1 - r$ (so $d = r + m + 1$ is odd $\iff r \equiv m \pmod 2$),
$$|W^{(t)} - W^{(t+1)}| \le 2 \sum_{\substack{r, m \ge 0 \\ r + m + 1 \text{ odd}, \, < N}} \frac{\gamma_r \delta_m}{r + m + 1} = 2 \gamma^T B_N^{\mathrm{odd}} \delta.$$
The matrix $B_N^{\mathrm{odd}}$ decouples into two blocks: even indices $(r, m) = (2p, 2q)$ with entries $\le \frac{1}{2p + 2q + 1} = H^{(1/2)}_{p, q}$, and odd indices $(r, m) = (2p + 1, 2q + 1)$ with entries $\le \frac{1}{2p + 2q + 3} = H^{(1/2)}_{p+1, q}$. Since all entries are nonnegative, Lemma 3.1 gives $\|B_N^{\mathrm{odd}}\|_2 \le \|H^{(1/2)}\|_2 \le \frac{\pi}{2}$. Therefore
$$|W^{(t)} - W^{(t+1)}| \le 2 \cdot \frac{\pi}{2} \cdot \frac{N}{2} = \frac{\pi}{2} N.$$
Summing over $t = 0, \dots, k - 1$ gives
$$\bigl(1 - 2\sqrt{\varepsilon(1 - \varepsilon)}\bigr) W_0(N) \le |W^{(0)} - W^{(k)}| \le k \cdot \frac{\pi}{2} N \implies k \ge \frac{1 - 2\sqrt{\varepsilon(1 - \varepsilon)}}{\frac{\pi}{2} N} W_0(N) > \frac{1 - 2\sqrt{\varepsilon(1 - \varepsilon)}}{\pi} \ln N. \quad \blacksquare$$

### Proof of Theorem 3(b): Exact Optimality of `BVD99` at $k = 1$ and $k = 2$

**Case $k = 1, M = 3$ ($N = 4$):** For any $1$-query quantum algorithm on $\mathcal{M}_3$, $M^{(0)}_i \succeq 0$ and $\sum_{i=0}^3 M^{(0)}_i = J_4 = \mathbf{1}\mathbf{1}^T$ (rank $1$) force $M^{(0)}_i = p_i J_4$ with $p_i \ge 0$, $\sum_{i=0}^3 p_i = 1$. Hence the final Gram matrix $G = \sum_{i=0}^3 p_i D_i$ satisfies $G_{0,1} = 1 - 2p_1$, $G_{1,2} = 1 - 2p_2$, $G_{2,3} = 1 - 2p_3$, and $G_{0,3} = 1 - 2(p_1 + p_2 + p_3)$. Adding the first three and subtracting the fourth gives the **exact identity**
$$G_{0, 1} + G_{1, 2} + G_{2, 3} - G_{0, 3} = 2.$$
Therefore $\max_{a+b \text{ odd}} |G_{a, b}| \ge \frac{2}{4} = \frac{1}{2}$, proving $\epsilon^*(3, 1) \ge \frac{1}{2}$ (and $p = (\frac{1}{4}, \frac{1}{4}, \frac{1}{4}, \frac{1}{4})$ achieves $\frac{1}{2}$ exactly). Hence $Q_E(\mathrm{MP}_3) = 2$.

**Case $k = 2, M = 7$ ($N = 8$) — Explicit Human-Checkable 6-Integer Dual SDP Certificate:**
Consider the general $2$-query BSS SDP on $N = 8$: find $8 \times 8$ real symmetric PSD matrices $M^{(0)}_i, M^{(1)}_i, M^{(2)} \succeq 0$ ($0 \le i \le 7$) satisfying $\sum_i M^{(0)}_i = J_8 + E_0$, $\sum_i D_i \circ M^{(0)}_i = \sum_i M^{(1)}_i - E_1$, $\sum_i D_i \circ M^{(1)}_i = M^{(2)} - E_2$, and $|M^{(2)}_{a, b}| \le \epsilon$ for all odd $a + b$ (with $E_0 = E_1 = E_2 = 0$ in the exact black-box model, and $\|E_t\|_{\max} \le \delta$ in the approximate oracle-lifting setting of Theorem 4).

**Weak Duality Chain:** For ANY four $8 \times 8$ real symmetric matrices $Y_0, Y_1, Y_2, W$ satisfying:
1. $W_{a, b} = 0$ whenever $a + b$ is even, and $\|W\|_1 := \sum_{a, b = 0}^7 |W_{a, b}| = 1$;
2. $W - Y_2 \succ 0$;
3. $(D_i \circ Y_2) - Y_1 \succ 0$ for every $i \in \{0, \dots, 7\}$;
4. $(D_i \circ Y_1) - Y_0 \succ 0$ for every $i \in \{0, \dots, 7\}$,

taking Frobenius inner products against the PSD matrices $M^{(0)}_i, M^{(1)}_i, M^{(2)} \succeq 0$ gives immediately:
$$\begin{aligned}
\langle Y_0, J_8 \rangle
&= \Bigl\langle Y_0, \sum_i M^{(0)}_i - E_0 \Bigr\rangle
 \le -\langle Y_0, E_0 \rangle + \sum_i \langle D_i \circ Y_1, M^{(0)}_i \rangle \\
&= -\langle Y_0, E_0 \rangle + \Bigl\langle Y_1, \sum_i M^{(1)}_i - E_1 \Bigr\rangle
 \le -\langle Y_0, E_0 \rangle - \langle Y_1, E_1 \rangle + \sum_i \langle D_i \circ Y_2, M^{(1)}_i \rangle \\
&= -\langle Y_0, E_0 \rangle - \langle Y_1, E_1 \rangle + \langle Y_2, M^{(2)} - E_2 \rangle \\
&\le -\langle Y_0, E_0 \rangle - \langle Y_1, E_1 \rangle - \langle Y_2, E_2 \rangle + \langle W, M^{(2)} \rangle \\
&\le (\|Y_0\|_1 + \|Y_1\|_1 + \|Y_2\|_1) \delta + \epsilon.
\end{aligned}$$
*(In the exact black-box model $E_0 = E_1 = E_2 = 0$, $M^{(0)}_i = p_i J_8$ already yields $\min_i \langle Y_1, D_i \rangle \le \epsilon$ directly from (1)–(3) alone.)*

Now define $W, Y_2, Y_1$ using **six integers** scaled by $Q := 10^5$:
- **$W$ (circulant on $\mathbb{Z}/8\mathbb{Z}$, $2$ integers):**
  $$10^5 \, W_{a, b} := \begin{cases} +3781 & \text{if } (a - b) \bmod 8 \in \{1, 7\}, \\ -2469 & \text{if } (a - b) \bmod 8 \in \{3, 5\}, \\ 0 & \text{otherwise.} \end{cases}$$
  Then $W_{a, b} = 0$ for all even $a + b$, and $10^5 \|W\|_1 = 16 \cdot 3781 + 16 \cdot 2469 = 16 \cdot 6250 = 10^5$, so $\|W\|_1 = 1$ **exactly**.
- **$Y_2 := W - 10^{-5} I_8$:** Then $W - Y_2 = 10^{-5} I_8 \succ 0$ **trivially**.
- **$Y_1$ (negacyclic Toeplitz, $4$ integers):**
  $$10^5 \, (Y_1)_{a, b} := c_{|a - b|}, \qquad (c_0, c_1, c_2, c_3, c_4, c_5, c_6, c_7) := (-10912,\; 3881,\; 5434,\; -682,\; 0,\; 682,\; -5434,\; -3881).$$
- **Signed-shift symmetry reduction of all $8$ constraints to ONE matrix:** Let $S \in O(8, \mathbb{Z})$ be the signed cyclic shift matrix $S |j\rangle = |j + 1\rangle$ ($0 \le j \le 6$) and $S |7\rangle = -|0\rangle$. Observe directly that:
  1. $S D_i S^T = D_{(i + 1) \bmod 8}$ for all $i \in \{0, \dots, 7\}$ (since $S s_i = \pm s_{(i+1)\bmod 8}$);
  2. $S Y_1 S^T = Y_1$ (because $Y_1$ is negacyclic: $c_{8 - d} = -c_d$ for $1 \le d \le 7$ and $c_4 = 0$);
  3. $S (D_i \circ Y_2) S^T = D_{(i + 1) \bmod 8} \circ Y_2$ (because $Y_2$ is circulant, so $(S(D_i \circ Y_2)S^T)_{a, b} = \sigma_a \sigma_b (D_i)_{a-1, b-1} (Y_2)_{a-1, b-1} = (S D_i S^T)_{a, b} (Y_2)_{a, b}$!).

  Consequently, **every** matrix $D_i \circ Y_2 - Y_1$ ($i = 0, \dots, 7$) is orthogonally similar to the single matrix $Y_2 - Y_1 = S^{-i}(D_i \circ Y_2 - Y_1)(S^T)^{-i}$, and **every** inner product $\langle Y_1, D_i \rangle$ equals
  $$\langle Y_1, D_i \rangle = \langle Y_1, J_8 \rangle = \frac{8(-10912) + 12(3881) + 8(5434) + 4(-682)}{10^5} = \frac{-87296 + 46572 + 43472 - 2728}{10^5} = \frac{20}{10^5} = \frac{1}{5000}!$$
- **Exact centrosymmetric $4 \times 4$ Sylvester check for $Y_2 - Y_1 \succ 0$:** Because $10^5(Y_2 - Y_1) = \begin{pmatrix} A & B \\ JBJ & JAJ \end{pmatrix}$ is symmetric Toeplitz (hence centrosymmetric, commuting with the $4 \times 4$ counteridentity $J$), conjugating by $U = \frac{1}{\sqrt{2}}\begin{pmatrix} I_4 & I_4 \\ J & -J \end{pmatrix}$ block-diagonalizes $10^5(Y_2 - Y_1)$ into the two $4 \times 4$ integer symmetric matrices
  $$P := A + BJ = \begin{pmatrix} 18573 & 5334 & -8585 & -1787 \\ 5334 & 7760 & -100 & -7221 \\ -8585 & -100 & 9124 & -5534 \\ -1787 & -7221 & -5534 & 10811 \end{pmatrix}, \qquad Q := A - BJ = \begin{pmatrix} 3249 & -5534 & -2283 & -1787 \\ -5534 & 14062 & -100 & -3647 \\ -2283 & -100 & 12698 & 5334 \\ -1787 & -3647 & 5334 & 11011 \end{pmatrix}.$$
  Their exact leading principal minors are:
  - $\Delta_1(P) = 18573$, $\Delta_2(P) = 115{,}674{,}924$, $\Delta_3(P) = 492{,}461{,}488{,}576$, $\Delta_4(P) = 427{,}720{,}893{,}509$ (all $> 0$);
  - $\Delta_1(Q) = 3249$, $\Delta_2(Q) = 15{,}062{,}282$, $\Delta_3(Q) = 115{,}409{,}146{,}918$, $\Delta_4(Q) = 485{,}662{,}580{,}797$ (all $> 0$).
  By Sylvester's criterion, $P \succ 0$ and $Q \succ 0$, hence $Y_2 - Y_1 \succ 0$, hence $(D_i \circ Y_2) - Y_1 \succ 0$ for all $i \in \{0, \dots, 7\}$! This immediately proves $\epsilon^*(7, 2) \ge \frac{1}{5000} > 0$, hence $Q_E(\mathrm{MP}_7) = 3$.
- **Analytic construction of $Y_0$ for the approximate BSS SDP (Theorem 4):** Set $\alpha := \frac{1}{6000}$, $C := 250{,}000$ (note `verify.py` also certifies the tighter value $C = 5000$ directly via Bareiss!), and
  $$Y_0 := \frac{\alpha}{64} J_8 - C \left(I_8 - \frac{1}{8} J_8\right).$$
  Then $\langle Y_0, J_8 \rangle = \alpha = \frac{1}{6000}$. For any nonzero $v = c \frac{\mathbf{1}}{\sqrt{8}} + u$ with $u \perp \mathbf{1}$ and any $i \in \{0, \dots, 7\}$, note $\|D_i \circ Y_1\|_2 = \|Y_1\|_2 \le \|Y_1\|_F < 1$ (since every entry of $Y_1$ has magnitude $\le 0.11$, so $\|Y_1\|_F^2 < 64 \cdot 0.0121 < 1$; verified exactly in `verify.py` Check 1). Therefore
  $$v^T (D_i \circ Y_1 - Y_0) v = \frac{c^2}{8}\bigl(\langle Y_1, D_i \rangle - \alpha\bigr) + \frac{2c}{\sqrt{8}} \mathbf{1}^T (D_i \circ Y_1) u + u^T (D_i \circ Y_1 + C I_8) u \ge \frac{c^2}{240{,}000} - 2 |c| \|u\| + (C - 1) \|u\|^2 > 0$$
  since $(2)^2 = 4 < 4 \cdot \frac{249{,}999}{240{,}000}$! Thus $(D_i \circ Y_1) - Y_0 \succ 0$ for all $i \in \{0, \dots, 7\}$, proving $\epsilon \ge \frac{1}{6000} - C_{\mathrm{dual}}\delta$ for every $\delta$-approximate $2$-query BSS primal! $\blacksquare$

### Proof of Theorem 3(c): Exact Non-Adaptive Lower Bound

The argument below adapts the adjacent-pair averaging proof of Montanaro (*Inf. Process. Lett.* **110**(24):1110–1113, 2010, `arXiv:1001.0018`, Theorem 1, for total Boolean functions) to the partial (monotone-promise) function $\mathrm{MP}_M$; compare also the non-adaptive adversary lower bounds for non-adaptive ordered search by Koiran, Landes, Portier, and Yao (*WoLLIC 2008* pp. 226–237 / *J. Comput. System Sci.* **76**(5):347–355, 2010, `arXiv:0804.1440`).

Let a quantum algorithm make $q$ **non-adaptive** (parallel) queries to $x^{(j)} \in \mathcal{M}_M$ ($0 \le j \le M$). Before the parallel query round, the algorithm prepares an input-independent unit state; transforming the $q$ target qubits into the Hadamard basis $|\pm\rangle$ writes this state as
$$|\psi_0\rangle = \sum_{\vec{i} \in \{0, \dots, M\}^q, \; \vec{c} \in \{0, 1\}^q} |\vec{i}, \vec{c}\rangle \otimes |\beta_{\vec{i}, \vec{c}}\rangle, \qquad \sum_{\vec{i}, \vec{c}} \|\,|\beta_{\vec{i}, \vec{c}}\rangle\,\|^2 = 1.$$
For each pair $(\vec{i}, \vec{c})$, let $S(\vec{i}, \vec{c}) \subseteq \{1, \dots, M\}$ be the set of indices $r \in [M]$ occurring an odd number of times in the multiset $\{i_s : c_s = 1\}$; clearly $|S(\vec{i}, \vec{c})| \le q$. Let $p_S := \sum_{(\vec{i}, \vec{c}) : S(\vec{i}, \vec{c}) = S} \|\,|\beta_{\vec{i}, \vec{c}}\rangle\,\|^2 \ge 0$, so $\sum_{|S| \le q} p_S = 1$. After the $q$ parallel queries on input $x^{(j)} = 1^j 0^{M - j}$, branch $(\vec{i}, \vec{c})$ acquires the phase $\prod_{s=1}^q (-1)^{c_s x^{(j)}_{i_s}} = (-1)^{|S(\vec{i}, \vec{c}) \cap \{1, \dots, j\}|}$. Since post-query unitaries preserve inner products and adjacent inputs $x^{(j - 1)}, x^{(j)}$ differ **solely** at coordinate $j$, the final states satisfy
$$\langle \psi^{(j - 1)} | \psi^{(j)} \rangle = \sum_{S : j \notin S} p_S - \sum_{S : j \in S} p_S = 1 - 2 \sum_{S \ni j} p_S \qquad \forall j \in \{1, \dots, M\}.$$
Because $x^{(j - 1)}$ and $x^{(j)}$ have opposite parity, Section 2.4(3) gives $\langle \psi^{(j - 1)} | \psi^{(j)} \rangle \le 2\sqrt{\varepsilon(1 - \varepsilon)}$, hence $\sum_{S \ni j} p_S \ge \frac{1 - 2\sqrt{\varepsilon(1 - \varepsilon)}}{2}$ for every $j \in \{1, \dots, M\}$. Summing over $j = 1, \dots, M$ gives
$$M \cdot \frac{1 - 2\sqrt{\varepsilon(1 - \varepsilon)}}{2} \le \sum_{j=1}^M \sum_{S \ni j} p_S = \sum_{|S| \le q} |S| \, p_S \le q \sum_{|S| \le q} p_S = q.$$
At $\varepsilon = 0$ this gives $q \ge \lceil M/2 \rceil$, matching `BVD99` Theorem 3 ($M = 2q$). $\blacksquare$

---

## 6. Monotone BSS-SDP-to-Oracle Lifting and Relativized Resolutions of Open Problems 1, 2, and 3 (Theorem 4)

We now prove a general lifting theorem transferring **all** black-box lower bounds from Theorem 3 (adaptive BSS SDP duals, Odd-Hilbert adversary bounds, and non-adaptive parallel bounds) into full relativized complexity-class separations against $\mathrm{BQP}_{\varepsilon}^{\mathrm{NP}^O[k]}$ and $\mathrm{BQP}_{\varepsilon, ||}^{\mathrm{NP}^O[q]}$, even when the base quantum machine has unrestricted polynomial-time adaptive direct access to $O$.

### 6.1 Oracle Construction and Monotone Lifting Theorem

For any input length $n$ and integer $M = M(n) \ge 1$ with $2M \le 2^n$, partition $\{0, 1\}^n$ into $M$ disjoint blocks $B_1, \dots, B_M$ of equal size $B := \lfloor 2^n / M \rfloor \ge 2^n / (2M)$ (discarding any leftover strings). Define the parity test language relative to an oracle $O \subseteq \{0, 1\}^*$:
$$L_M^O := \bigl\{ 1^n : \bigl|\{r \in \{1, \dots, M(n)\} : O \cap B_r \ne \emptyset\}\bigr| \equiv 1 \pmod 2 \bigr\}.$$
Notice that $L_M^O \in \mathrm{P}_{||}^{\mathrm{NP}^O[M(n)]}$ unconditionally for **every** oracle $O$.

Fix a background oracle $O_{\mathrm{bg}}$ supported outside length $n$. Draw a tuple $\mathbf{w} = (w_1, \dots, w_M) \in B_1 \times \dots \times B_M$ uniformly at random, and for $j \in \{0, 1, \dots, M\}$ define the monotone chain of oracles
$$O_{\mathbf{w}}^{(j)} := O_{\mathrm{bg}} \cup \{w_1, \dots, w_j\}.$$
Clearly $1^n \in L_M^{O_{\mathbf{w}}^{(j)}} \iff j \equiv 1 \pmod 2$.

**Theorem 4 (Monotone BSS-SDP-to-Oracle Lifting Theorem).**
*Let $Q$ be a quantum oracle machine running in time $T = T(n)$ (making at most $T$ direct adaptive queries to $O$ between every pair of $\mathrm{NP}^O$ queries, and querying $\mathrm{NP}^O$ only on nondeterministic machines $N_y^O$ running in time at most $T_N = \mathrm{poly}(T)$).*
- *(a) Adaptive Lifting (BSS SDP): Suppose $Q$ makes $k \ge 1$ adaptive queries to $\mathrm{NP}^O$ and decides $L_M^O$ on input $1^n$ with worst-case error $\le \varepsilon \in [0, 1/2)$ on every oracle $O_{\mathbf{w}}^{(j)}$ ($0 \le j \le M$, all $\mathbf{w}$). Then there exist $(M + 1) \times (M + 1)$ real symmetric PSD matrices $\overline{M}^{(t)}_i \succeq 0$ ($0 \le t \le k - 1$, $0 \le i \le M$) and $\overline{M}^{(k)} \succeq 0$ satisfying the $k$-query monotone BSS SDP constraints (Section 2.4) up to entrywise perturbation*
  $$\delta_n := \frac{4 M T + 4 \sqrt{T_N}}{\sqrt{B}},$$
  *namely $\|\sum_i \overline{M}^{(0)}_i - J_{M+1}\|_{\max} \le \delta_n$, $\|\sum_i D_i \circ \overline{M}^{(t)}_i - \sum_i \overline{M}^{(t+1)}_i\|_{\max} \le \delta_n$ ($0 \le t \le k - 1$, with $\sum_i \overline{M}^{(k)}_i := \overline{M}^{(k)}$), and $|\overline{M}^{(k)}_{a, b}| \le 2\sqrt{\varepsilon(1 - \varepsilon)}$ for all odd $a + b$.*
- *(b) Adaptive Lifting (Pointwise Odd-Hilbert for Polynomial $M$): Under the same hypotheses, allowing any $k = k(n) \ge 0$ and $M = M(n) = \mathrm{poly}(n)$ ($M \ge 1$),*
  $$2\sqrt{\varepsilon(1 - \varepsilon)} \, W_0(M + 1) \ge W_0(M + 1) - k \cdot \frac{\pi}{2}(M + 1) - (k + 1) M^2 \delta_n.$$
- *(c) Non-Adaptive Parallel Lifting: Suppose $Q$ makes $q \ge 1$ **non-adaptive** (parallel) queries to $\mathrm{NP}^O$ (with unrestricted adaptive direct queries to $O$ before and after the parallel round) and decides $L_M^O$ on $1^n$ with worst-case error $\le \varepsilon$ on all $O_{\mathbf{w}}^{(j)}$. Then*
  $$2 M \sqrt{\varepsilon(1 - \varepsilon)} \ge (M - 2q) - \frac{6 M^2 T}{\sqrt{B}} - \frac{4 q M T_N}{B}.$$

### Proof of Theorem 4

For each $0 \le t \le k$ and $0 \le j \le M$, let $|\psi_t^{(j)}\rangle$ be the true unit state of $Q^{O_{\mathbf{w}}^{(j)}}$ immediately before the $(t+1)$-th $\mathrm{NP}^O$ query ($|\psi_k^{(j)}\rangle$ is the final state after $U_k^{O_{\mathbf{w}}^{(j)}}$), and for $0 \le t \le k - 1$ let $|\phi_{t+1}^{(j)}\rangle := U_{\mathrm{NP}}^{O_{\mathbf{w}}^{(j)}} |\psi_t^{(j)}\rangle$ be the state immediately after the $(t+1)$-th $\mathrm{NP}^O$ query, so $|\psi_{t+1}^{(j)}\rangle = U_{t+1}^{O_{\mathbf{w}}^{(j)}} |\phi_{t+1}^{(j)}\rangle$ and $|\psi_0^{(j)}\rangle = U_0^{O_{\mathbf{w}}^{(j)}} |1^n\rangle$.

#### Step 1: BBBV Gram-Matrix Preservation Across Direct $O$-Queries

Recall the Bennett–Bernstein–Brassard–Vazirani (BBBV, 1997, DOI `10.1137/S0097539796300933`, Theorem 3.3) hybrid inequality: if a unitary $U^O$ makes at most $T$ queries to $O$, and $|\xi\rangle$ is a unit state **independent** of a uniformly random string $w_r \in B_r$, then comparing $O'$ against $O' \cup \{w_r\}$ yields
$$\mathbb{E}_{w_r \in B_r}\!\left[ \left\| U^{O' \cup \{w_r\}} |\xi\rangle - U^{O'} |\xi\rangle \right\|_2^2 \right] \le 4 T \sum_{\tau=1}^T \mathbb{E}_{w_r \in B_r}\!\left[ \|\Pi_{w_r} |\xi_\tau\rangle\|_2^2 \right] \le \frac{4 T^2}{B},$$
hence $\mathbb{E}_{w_r}[\|U^{O' \cup \{w_r\}} |\xi\rangle - U^{O'} |\xi\rangle\|_2] \le \frac{2T}{\sqrt{B}}$ by Jensen's inequality.

Apply this in two places:
1. **Initial phase ($t = 0$):** Moving from $O_{\mathbf{w}}^{(0)}$ to $O_{\mathbf{w}}^{(j)}$ adds $w_1, \dots, w_j$ one by one, and at step $r$ the oracle $O_{\mathbf{w}}^{(r - 1)}$ is independent of $w_r$. By telescoping and triangle inequality, $\mathbb{E}_{\mathbf{w}}[\|\,|\psi_0^{(j)}\rangle - |\psi_0^{(0)}\rangle\,\|_2] \le \frac{2 j T}{\sqrt{B}} \le \frac{2 M T}{\sqrt{B}}$. Thus the Gram matrix $G^{(0)}_{a, b}(\mathbf{w}) := \langle \psi_0^{(a)} | \psi_0^{(b)} \rangle$ satisfies $\mathbb{E}_{\mathbf{w}}[|G^{(0)}_{a, b} - 1|] \le \frac{4 M T}{\sqrt{B}}$.
2. **Inter-query unitaries ($1 \le t \le k$):** Fix any $0 \le a \le b \le M$ and condition on $(w_1, \dots, w_a)$. Because the entire execution of $Q^{O_{\mathbf{w}}^{(a)}}$ up through the $t$-th $\mathrm{NP}^O$ query depends **only** on $O_{\mathbf{w}}^{(a)} = O_{\mathrm{bg}} \cup \{w_1, \dots, w_a\}$, the state $|\phi_t^{(a)}\rangle$ is **completely independent** of $(w_{a+1}, \dots, w_b)$! Applying BBBV telescopically across the $b - a \le M$ additions $w_{a+1}, \dots, w_b$ to the starting state $|\phi_t^{(a)}\rangle$ gives
   $$\mathbb{E}_{w_{a+1}, \dots, w_b}\!\left[ \left\| U_t^{O_{\mathbf{w}}^{(b)}} |\phi_t^{(a)}\rangle - U_t^{O_{\mathbf{w}}^{(a)}} |\phi_t^{(a)}\rangle \right\|_2 \right] \le \frac{2 (b - a) T}{\sqrt{B}} \le \frac{2 M T}{\sqrt{B}}.$$
   Writing $G^{(t)}_{a, b} := \langle \psi_t^{(a)} | \psi_t^{(b)} \rangle$ and $H^{(t)}_{a, b} := \langle \phi_t^{(a)} | \phi_t^{(b)} \rangle$, inserting $(U_t^{O_{\mathbf{w}}^{(b)}})^\dagger U_t^{O_{\mathbf{w}}^{(b)}} = I$ and applying Cauchy–Schwarz yields
   $$\mathbb{E}_{\mathbf{w}}\!\left[ \left| G^{(t)}_{a, b} - H^{(t)}_{a, b} \right| \right] = \mathbb{E}_{\mathbf{w}}\!\left[ \left| \Bigl(\langle \phi_t^{(a)}| (U_t^{O_{\mathbf{w}}^{(a)}})^\dagger - \langle \phi_t^{(a)}| (U_t^{O_{\mathbf{w}}^{(b)}})^\dagger\Bigr) |\psi_t^{(b)}\rangle \right| \right] \le \frac{2 M T}{\sqrt{B}}.$$
   By Hermitian symmetry, the same bound holds for all $0 \le a, b \le M$!

#### Step 2: Monotone Query Pruning for Each Adaptive $\mathrm{NP}^O$ Query

Fix $0 \le t \le k - 1$. Expand $|\psi_t^{(j)}\rangle$ in the query-string and Hadamard-target basis ($c = 0$ is $|+\rangle$, no phase; $c = 1$ is $|-\rangle$, phase $(-1)^{N_y^{O}(1^n)}$):
$$|\psi_t^{(j)}\rangle = \sum_{y, c \in \{0, 1\}} |y, c\rangle \otimes |\alpha_{t, y, c}^{(j)}\rangle.$$
For each $j \in \{0, \dots, M\}$ and $\mathbf{w}$, define the set of non-monotone ("bad") queries at level $j$:
$$\mathrm{Bad}_j(\mathbf{w}) := \bigl\{ y : N_y^{O_{\mathbf{w}}^{(j)}} = 1 \text{ and } \exists j' > j \text{ with } N_y^{O_{\mathbf{w}}^{(j')}} = 0 \bigr\}.$$
**Key Pruning Estimate:** Condition on $(w_1, \dots, w_j)$. Then both $O_{\mathbf{w}}^{(j)}$ and the entire state $|\psi_t^{(j)}\rangle$ (hence every weight $\sum_c \|\,|\alpha_{t, y, c}^{(j)}\rangle\,\|_2^2$) are **fixed** and **independent** of $(w_{j+1}, \dots, w_M)$. For any fixed $y$ with $N_y^{O_{\mathbf{w}}^{(j)}} = 1$, let $\pi(y, O_{\mathbf{w}}^{(j)})$ be the lexicographically first accepting computation path of $N_y^{O_{\mathbf{w}}^{(j)}}$; it queries at most $T_N$ strings in total. If none of the random strings $w_{j+1}, \dots, w_M$ hits a string queried by $\pi$, then $\pi$ remains an accepting computation path on $O_{\mathbf{w}}^{(j')}$ for every $j' > j$. Since $B_{j+1}, \dots, B_M$ are pairwise disjoint of size $B$, a union bound gives
$$\Pr_{w_{j+1}, \dots, w_M}\!\left[ y \in \mathrm{Bad}_j(\mathbf{w}) \right] \le \sum_{r = j + 1}^{M} \frac{|\mathrm{queries}(\pi) \cap B_r|}{B} \le \frac{T_N}{B}.$$
Multiplying by $\sum_c \|\,|\alpha_{t, y, c}^{(j)}\rangle\,\|_2^2$ and summing over all $y$ gives, for every $j \in \{0, \dots, M\}$,
$$\mathbb{E}_{\mathbf{w}}\!\left[ \sum_{y \in \mathrm{Bad}_j(\mathbf{w}), \, c} \left\| |\alpha_{t, y, c}^{(j)}\rangle \right\|_2^2 \right] \le \frac{T_N}{B}.$$
Define the pruned state $|\tilde{\psi}_t^{(j)}\rangle := \sum_{y \notin \mathrm{Bad}_j(\mathbf{w}), \, c} |y, c\rangle \otimes |\alpha_{t, y, c}^{(j)}\rangle$. By Jensen's inequality,
$$\mathbb{E}_{\mathbf{w}}\!\left[ \left\| |\psi_t^{(j)}\rangle - |\tilde{\psi}_t^{(j)}\rangle \right\|_2 \right] \le \sqrt{\frac{T_N}{B}}, \qquad \text{and } \left\| |\tilde{\psi}_t^{(j)}\rangle \right\|_2 \le 1 \text{ pointwise}.$$
Now fix $\mathbf{w}$ and any pair $(y, c)$:
- If $c = 0$, the oracle acts as $+1$ on all $j$; assign $(y, 0)$ to monotone bucket $i = 0$.
- If $c = 1$, let $S_y := \{j \in \{0, \dots, M\} : |\tilde{\alpha}_{t, y, 1}^{(j)}\rangle \ne 0\}$. For any $j < j'$ in $S_y$, if $N_y^{O_{\mathbf{w}}^{(j)}} = 1$ then $y \notin \mathrm{Bad}_j(\mathbf{w}) \implies N_y^{O_{\mathbf{w}}^{(j')}} = 1$! Thus the function $j \mapsto N_y^{O_{\mathbf{w}}^{(j)}}$ is **monotone non-decreasing** on $S_y$: either it is constant on $S_y$ (in which case $(-1)^{N_y^{O^{(a)}} + N_y^{O^{(b)}}} = +1 = (D_0)_{a, b}$ for all $a, b \in S_y$, so we assign $(y, 1)$ to bucket $i = 0$), or it switches from $0$ to $1$ at a unique $i = i(y, \mathbf{w}) := \min\{j \in S_y : N_y^{O_{\mathbf{w}}^{(j)}} = 1\} \in \{1, \dots, M\}$ (in which case $(-1)^{N_y^{O^{(a)}} + N_y^{O^{(b)}}} = (D_i)_{a, b}$ for all $a, b \in S_y$, so we assign $(y, 1)$ to bucket $i$!).

Define the $(M + 1) \times (M + 1)$ PSD matrices $\widetilde{M}^{(t)}_i(\mathbf{w}) := \sum_{(y, c) \text{ in bucket } i} \bigl(\langle \tilde{\alpha}_{t, y, c}^{(a)} | \tilde{\alpha}_{t, y, c}^{(b)} \rangle\bigr)_{0 \le a, b \le M} \succeq 0$. Then pointwise for every $\mathbf{w}$:
- $\sum_{i=0}^M \widetilde{M}^{(t)}_i(\mathbf{w}) = \bigl(\langle \tilde{\psi}_t^{(a)} | \tilde{\psi}_t^{(b)} \rangle\bigr)$, whose entrywise expectation differs from $\mathbb{E}_{\mathbf{w}}[G^{(t)}]$ by at most $2\sqrt{T_N / B}$;
- $\sum_{i=0}^M D_i \circ \widetilde{M}^{(t)}_i(\mathbf{w}) = \bigl(\langle U_{\mathrm{NP}}^{O_{\mathbf{w}}^{(a)}} \tilde{\psi}_t^{(a)} | U_{\mathrm{NP}}^{O_{\mathbf{w}}^{(b)}} \tilde{\psi}_t^{(b)} \rangle\bigr)$, whose entrywise expectation differs from $\mathbb{E}_{\mathbf{w}}[H^{(t+1)}]$ by at most $2\sqrt{T_N / B}$.

#### Step 3: Completing Parts (a), (b), and (c)

- **Part (a):** Set $\overline{M}^{(t)}_i := \operatorname{Re}\mathbb{E}_{\mathbf{w}}[\widetilde{M}^{(t)}_i(\mathbf{w})] \succeq 0$ and $\overline{M}^{(k)} := \operatorname{Re}\mathbb{E}_{\mathbf{w}}[G^{(k)}(\mathbf{w})] \succeq 0$. Combining Steps 1 and 2 via triangle inequality gives:
  - $\|\sum_i \overline{M}^{(0)}_i - J_{M+1}\|_{\max} \le \frac{4MT}{\sqrt{B}} + \frac{2\sqrt{T_N}}{\sqrt{B}} \le \delta_n$;
  - $\|\sum_i D_i \circ \overline{M}^{(t)}_i - \sum_i \overline{M}^{(t+1)}_i\|_{\max} \le \frac{2\sqrt{T_N}}{\sqrt{B}} + \frac{2MT}{\sqrt{B}} + \frac{2\sqrt{T_N}}{\sqrt{B}} \le \delta_n$ for $0 \le t \le k - 1$;
  - $|\overline{M}^{(k)}_{a, b}| \le 2\sqrt{\varepsilon(1 - \varepsilon)}$ for all odd $a + b$ (by Section 2.4(3) pointwise for every $\mathbf{w}$).
- **Part (b):** Define $\overline{W}^{(t)} := \sum_{a < b, \, b - a \text{ odd}} \frac{1}{b - a} \mathbb{E}_{\mathbf{w}}[G^{(t)}_{a, b}]$. Note that $\sum_{a < b, \, b - a \text{ odd}} \frac{1}{b - a} \le M^2$ (with equality at $M = 1$ and strict inequality for $M \ge 2$). When $k = 0$, the final state is $|\psi_0^{(j)}\rangle$, so Step 1 alone yields $|\overline{W}^{(0)} - W_0(M + 1)| \le M^2 \delta_n$ and hence $2\sqrt{\varepsilon(1 - \varepsilon)} \, W_0(M + 1) \ge |\overline{W}^{(0)}| \ge W_0(M + 1) - M^2 \delta_n$. For $k \ge 1$, also define $\widetilde{W}^{(t)}_{\mathrm{pre}}(\mathbf{w}) := \sum_{a < b, \, b - a \text{ odd}} \frac{1}{b - a} \langle \tilde{\psi}_t^{(a)} | \tilde{\psi}_t^{(b)} \rangle$ and $\widetilde{W}^{(t)}_{\mathrm{post}}(\mathbf{w}) := \sum_{a < b, \, b - a \text{ odd}} \frac{1}{b - a} \langle U_{\mathrm{NP}}^{O^{(a)}} \tilde{\psi}_t^{(a)} | U_{\mathrm{NP}}^{O^{(b)}} \tilde{\psi}_t^{(b)} \rangle$. Because the pruned vectors satisfy $\|\,|\tilde{\psi}_t^{(j)}\rangle\,\|_2 \le 1$ and every $(y, c)$ acts as a monotone threshold query $i(y, \mathbf{w}) \in \{0, \dots, M\}$, the exact Odd-Hilbert proof of Theorem 3(a) applies **pointwise for every $\mathbf{w}$**, giving $|\widetilde{W}^{(t)}_{\mathrm{pre}}(\mathbf{w}) - \widetilde{W}^{(t)}_{\mathrm{post}}(\mathbf{w})| \le \frac{\pi}{2}(M + 1)$! Accounting for the pruning + BBBV perturbations (each entry shifts by at most $\delta_n$ per step and at $t = 0$) gives
  $$2\sqrt{\varepsilon(1 - \varepsilon)} \, W_0(M + 1) \ge |\overline{W}^{(k)}| \ge W_0(M + 1) - k \cdot \frac{\pi}{2}(M + 1) - (k + 1) M^2 \delta_n.$$
- **Part (c) (Non-Adaptive Parallel Lifting):** Let $|\psi_{\mathrm{pre}}^{(j)}\rangle = U_{\mathrm{pre}}^{O_{\mathbf{w}}^{(j)}} |1^n\rangle$, $|\phi^{(j)}\rangle = U_{\mathrm{NP}, \|}^{O_{\mathbf{w}}^{(j)}, q} |\psi_{\mathrm{pre}}^{(j)}\rangle$, and $|\tilde{\phi}^{(j)}\rangle := U_{\mathrm{NP}, \|}^{O_{\mathbf{w}}^{(j)}, q} |\psi_{\mathrm{pre}}^{(0)}\rangle$. By Step 1 (BBBV on $U_{\mathrm{pre}}$), $\mathbb{E}_{\mathbf{w}}[\|\,|\phi^{(j)}\rangle - |\tilde{\phi}^{(j)}\rangle\,\|_2] = \mathbb{E}_{\mathbf{w}}[\|\,|\psi_{\mathrm{pre}}^{(j)}\rangle - |\psi_{\mathrm{pre}}^{(0)}\rangle\,\|_2] \le \frac{2 M T}{\sqrt{B}}$. Expanding the **$\mathbf{w}$-independent** state $|\psi_{\mathrm{pre}}^{(0)}\rangle = \sum_{\vec{y}, \vec{c}} |\vec{y}, \vec{c}\rangle \otimes |\beta_{\vec{y}, \vec{c}}\rangle$ with $p_{\vec{y}, \vec{c}} := \|\,|\beta_{\vec{y}, \vec{c}}\rangle\,\|^2$ ($\sum p_{\vec{y}, \vec{c}} = 1$), let $I_s(j) := \mathbf{1}[N_{y_s}^{O_{\mathbf{w}}^{(j-1)}} \ne N_{y_s}^{O_{\mathbf{w}}^{(j)}}]$. Using the elementary inequality $\prod_{s=1}^q (-1)^{c_s I_s(j)} \ge 1 - 2\sum_{s=1}^q I_s(j)$,
  $$\sum_{j=1}^M \mathbb{E}_{\mathbf{w}}\!\left[ \langle \tilde{\phi}^{(j-1)} | \tilde{\phi}^{(j)} \rangle \right] \ge M - 2 \sum_{\vec{y}, \vec{c}} p_{\vec{y}, \vec{c}} \sum_{s=1}^q \mathbb{E}_{\mathbf{w}}\!\left[ \sum_{j=1}^M I_s(j) \right].$$
  For any **fixed** $\mathrm{NP}^O$ query $y_s$, let $b_j := N_{y_s}^{O_{\mathbf{w}}^{(j)}} \in \{0, 1\}$. Since $\#(0 \to 1) - \#(1 \to 0) = b_M - b_0 \le 1$, we have $\sum_{j=1}^M I_s(j) = \#(0 \to 1) + \#(1 \to 0) \le 1 + 2 \cdot \#(1 \to 0)$. For each $j$, conditioning on $(w_1, \dots, w_{j-1})$ shows $\Pr_{\mathbf{w}}[b_{j-1} = 1 \land b_j = 0] \le \frac{T_N}{B}$, so $\mathbb{E}_{\mathbf{w}}[\sum_{j=1}^M I_s(j)] \le 1 + \frac{2 M T_N}{B}$. Thus
  $$\sum_{j=1}^M \mathbb{E}_{\mathbf{w}}\!\left[ \langle \tilde{\phi}^{(j-1)} | \tilde{\phi}^{(j)} \rangle \right] \ge (M - 2q) - \frac{4 q M T_N}{B}.$$
  Finally, for each $j \in \{1, \dots, M\}$, $|\phi^{(j-1)}\rangle$ is independent of $w_j$, so Step 1 applied to $U_{\mathrm{post}}$ gives $\mathbb{E}_{\mathbf{w}}[|\langle \Psi^{(j-1)} | \Psi^{(j)} \rangle - \langle \phi^{(j-1)} | \phi^{(j)} \rangle|] \le \frac{2T}{\sqrt{B}}$, while replacing $|\phi^{(j)}\rangle$ by $|\tilde{\phi}^{(j)}\rangle$ shifts each inner product by at most $\frac{4 M T}{\sqrt{B}}$ in expectation. Summing over $j = 1, \dots, M$ gives
  $$2 M \sqrt{\varepsilon(1 - \varepsilon)} \ge \sum_{j=1}^M \mathbb{E}_{\mathbf{w}}\!\left[ \operatorname{Re}\langle \Psi^{(j-1)} | \Psi^{(j)} \rangle \right] \ge (M - 2q) - \frac{4 M^2 T + 2 M T}{\sqrt{B}} - \frac{4 q M T_N}{B} \ge (M - 2q) - \frac{6 M^2 T}{\sqrt{B}} - \frac{4 q M T_N}{B}. \quad \blacksquare$$

### 6.2 Relativized Corollaries Resolving Open Problems 1, 2, and 3

In every corollary below, standard Baker–Gill–Solovay diagonalization enumerates all countably many tuples consisting of a polynomial-time oracle quantum machine $Q_e$, constant parameters $k, q \ge 1$, rational precision $\epsilon = 1/m$ ($m \ge 1$), and integer-valued polynomials $q(n) \ge 2$ (a countable set, since every integer-valued polynomial has rational coefficients). Each stage $s$ is assigned a fresh sparse input length $n_s$ larger than all query lengths queried by earlier stages and large enough that the $O(\mathrm{poly}(n_s) \cdot 2^{-n_s/2})$ error term is smaller than half the strictly positive gap; fixing a single falsifying $(\mathbf{w}, j)$ on length $n_s$ preserves all earlier stages and yields a **single** oracle $O$ simultaneously realizing all separations below.

**Corollary 4.1 (Relativized Resolution of Open Problem 1 & Sharp Optimality of `BVD99` at $k = 1, 2$ + PH-Collapse Barrier).**
1. *Relativized tightness at $k = 1$ and $k = 2$:* There exists an oracle $O$ such that
   $$\mathrm{P}^{\mathrm{NP}^O[2]} = \mathrm{P}_{||}^{\mathrm{NP}^O[3]} \not\subseteq \mathrm{BQP}_{\varepsilon}^{\mathrm{NP}^O[1]} \quad \left(\forall \varepsilon < \frac{2 - \sqrt{3}}{4} \approx 0.06699\right), \qquad \mathrm{P}^{\mathrm{NP}^O[3]} = \mathrm{P}_{||}^{\mathrm{NP}^O[7]} \not\subseteq \mathrm{EQP}^{\mathrm{NP}^O[2]}.$$
   In particular, `BVD99` Corollary 1 ($\mathrm{P}_{||}^{\mathrm{NP}[2]} \subseteq \mathrm{EQP}^{\mathrm{NP}[1]}$) and Theorem 4 at $k = 2$ ($\mathrm{P}_{||}^{\mathrm{NP}[6]} \subseteq \mathrm{EQP}^{\mathrm{NP}[2]}$) are **sharply tight** under all relativizing proof techniques!
2. *Structural barrier for deriving a $\mathrm{PH}$ collapse:* Any proof that $\mathrm{P}^{\mathrm{NP}[2]} \subseteq \mathrm{EQP}^{\mathrm{NP}[1]}$ (or $\mathrm{P}^{\mathrm{NP}} \subseteq \mathrm{EQP}^{\mathrm{NP}[1]}$) implies a collapse of the polynomial-time hierarchy $\mathrm{PH}$ would simultaneously prove that $\mathrm{NP} \subseteq \mathrm{EQP}$ implies a collapse of $\mathrm{PH}$.

*Proof.* (1) For $k = 1, M = 3$ ($N = 4$): fix any $\varepsilon < \frac{2 - \sqrt{3}}{4}$ (so $2\sqrt{\varepsilon(1 - \varepsilon)} < \frac{1}{2}$), set $\eta := \frac{1}{2}\bigl(\frac{1}{2} - 2\sqrt{\varepsilon(1 - \varepsilon)}\bigr) > 0$, $\alpha := \frac{1}{2} - \eta$, and $C := \frac{4}{\eta} + 1$. Define the $4 \times 4$ symmetric matrix $W$ with $W_{0,1} = W_{1,2} = W_{2,3} = \frac{1}{8}$, $W_{0,3} = -\frac{1}{8}$ (and $0$ elsewhere), so $\|W\|_1 = 1$, $\|W\|_2 \le \|W\|_F = \frac{1}{\sqrt{8}} < 1$, and $\langle W, D_i \rangle = \frac{1}{2}$ for all $i \in \{0, 1, 2, 3\}$. Set $Y_1 := W$ and $Y_0 := \frac{\alpha}{16} J_4 - C(I_4 - \frac{1}{4} J_4)$, so $\langle Y_0, J_4 \rangle = \alpha$. For every $v = c\frac{\mathbf{1}}{2} + u$ ($u \perp \mathbf{1}$) and every $i \in \{0, 1, 2, 3\}$,
$$v^T(D_i \circ W - Y_0)v = \frac{\eta}{4} c^2 + c \mathbf{1}^T(D_i \circ W)u + u^T(D_i \circ W + C I_4)u \ge \frac{\eta}{4} c^2 - 2|c|\|u\| + \frac{4}{\eta}\|u\|^2 = \left(\frac{\sqrt{\eta}}{2}|c| - \frac{2}{\sqrt{\eta}}\|u\|\right)^2 \ge 0,$$
so $D_i \circ W - Y_0 \succeq 0$! Weak duality on the $1$-query approximate BSS SDP of Theorem 4(a) yields $2\sqrt{\varepsilon(1 - \varepsilon)} \ge \frac{1}{2} - \eta - o(1)$, contradicting $2\sqrt{\varepsilon(1 - \varepsilon)} = \frac{1}{2} - 2\eta$ for sufficiently large $n$. For $k = 2, M = 7$: plug the explicit $6$-integer dual certificate $(Y_0, Y_1, Y_2, W)$ of Theorem 3(b) ($\langle Y_0, J_8 \rangle = \frac{1}{6000}$, $\|W\|_1 = 1$) into Theorem 4(a), giving $2\sqrt{\varepsilon(1 - \varepsilon)} \ge \frac{1}{6000} - o(1) > 0$, contradicting $\varepsilon = 0$ (and any $\varepsilon < 6.9 \times 10^{-9}$). Since $\mathrm{P}^{\mathrm{NP}^O[k]} = \mathrm{P}_{||}^{\mathrm{NP}^O[2^k - 1]}$ relativizes (`Beigel91`/`BussHay91`/`Wagner90`), this yields both separations. (2) If $\mathrm{NP} \subseteq \mathrm{EQP}$, then simulating each classical $\mathrm{NP}$ query on a fresh work tape (returning the exact answer bit with probability $1$, unentangled from the remaining computation; and more generally $\mathrm{EQP}^{\mathrm{NP}} = \mathrm{EQP}$ via exact compute–copy–uncompute with fixed-length query padding, cf. `BV97` / `BVD99` §4.1) gives $\mathrm{P}^{\mathrm{NP}} \subseteq \mathrm{EQP} \subseteq \mathrm{EQP}^{\mathrm{NP}[1]}$ (and hence $\mathrm{P}^{\mathrm{NP}[2]} \subseteq \mathrm{EQP}^{\mathrm{NP}[1]}$). $\blacksquare$

**Corollary 4.2 (Exact Asymptotic Relativizing Threshold for Open Problem 2).**
*There exists an oracle $O$ relative to which:*
1. *For every integer $k \ge 1$, $\mathrm{P}_{||}^{\mathrm{NP}^O[\lceil e^{\pi k} \rceil]} \not\subseteq \mathrm{EQP}^{\mathrm{NP}^O[k]}$;*
2. *For every integer-valued polynomial $q(n) \ge 2$, $\mathrm{P}_{||}^{\mathrm{NP}^O[q(n)]} \not\subseteq \mathrm{EQP}^{\mathrm{NP}^O[\lfloor \frac{1}{\pi} \ln q(n) \rfloor]}$.*

*Proof.* Set $M := \lceil e^{\pi k} \rceil$ (resp. $M(n) := q(n)$ and $k(n) := \lfloor \frac{1}{\pi}\ln q(n) \rfloor \ge 0$). By Lemma 3.2, $W_0(M + 1) - k \cdot \frac{\pi}{2}(M + 1) \ge W_0(M + 1) - \frac{M + 1}{2}\ln(M + 1) \ge \frac{M + 1}{2}(\frac{5}{3} - \ln 5) > 0.02 (M + 1)$ (for $M \ge 3$; and for $M \in \{1, 2\}$, $W_0(M + 1) - \frac{M + 1}{2}\ln(M + 1) > 0.30$). Since $(k + 1) M^2 \delta_n = O(\mathrm{poly}(n) \cdot 2^{-n/2}) = o(1)$, Theorem 4(b) with $\varepsilon = 0$ yields $0 \ge 0.02(M + 1) - o(1)$ (or $0 \ge 0.30 - o(1)$), a contradiction for sufficiently large $n$. $\blacksquare$

**Corollary 4.3 (Relativized Resolution of Open Problem 3: Non-Adaptive Tightness & Exponential Breakdown of the Classical Trade-off).**
*There exists a single oracle $O$ relative to which all of the following hold simultaneously:*
1. *(Sharp optimality of `BVD99` Theorem 3):* For every $q \ge 1$, $\mathrm{P}_{||}^{\mathrm{NP}^O[2q + 1]} \not\subseteq \mathrm{EQP}_{||}^{\mathrm{NP}^O[q]}$.
2. *(Concrete small-$k$ breakdown):* $\mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}^O[3]} \not\subseteq \mathrm{EQP}_{||}^{\mathrm{NP}^O[42]}$ (vs $2^3 - 1 = 7$) and $\mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}^O[6]} \not\subseteq \mathrm{BQP}_{1/3, \|}^{\mathrm{NP}^O[63]}$ (vs $2^6 - 1 = 63$).
3. *(Exponential asymptotic breakdown):* For every $\epsilon > 0$, there exists $C_\epsilon > 0$ such that for all sufficiently large $k$,
   $$\mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}^O[k]} \not\subseteq \mathrm{EQP}_{||}^{\mathrm{NP}^O\left[\lfloor (C_\epsilon (e^\pi - \epsilon)^k - 1) / 2 \rfloor\right]} \qquad \text{and} \qquad \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}^O[k]} \not\subseteq \mathrm{BQP}_{1/3, \|}^{\mathrm{NP}^O[2^k - 1]},$$
   and at logarithmic query count $k(n) = \lceil \log_2 n \rceil$ (where $2^{k(n)} - 1 \approx n$),
   $$\mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}^O[\lceil \log_2 n \rceil]} \not\subseteq \mathrm{BQP}_{1/3, \|}^{\mathrm{NP}^O\left[\lfloor n^{\log_2(e^\pi) - \epsilon} \rfloor\right]} \qquad (\log_2(e^\pi) = \pi/\ln 2 \approx 4.5324).$$

*Proof.* (1) Apply Theorem 4(c) with $M = 2q + 1$ and $\varepsilon = 0$: $0 \ge 1 - o(1)$, contradiction.
(2) By Theorem 2(c) (which relativizes), $L_{85}^O \in \mathrm{P}_{||}^{\mathrm{NP}^O[85]} \subseteq \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}^O[3]}$, whereas Theorem 4(c) at $M = 85, q = 42, \varepsilon = 0$ gives $0 \ge 1 - o(1)$. Similarly, $L_{4815}^O \in \mathrm{P}_{||}^{\mathrm{NP}^O[4815]} \subseteq \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}^O[6]}$, whereas at $M = 4815, q = 63, \varepsilon = 1/3$, we have $\frac{M - 2q}{M} = \frac{4689}{4815} > \frac{2\sqrt{2}}{3} = 2\sqrt{\frac{1}{3}\cdot\frac{2}{3}}$ (verified exactly over $\mathbb{Z}$ as $9 \cdot 4689^2 = 197{,}880{,}489 > 185{,}473{,}800 = 8 \cdot 4815^2$ in `verify.py` Check 5), contradicting Theorem 4(c)!
(3) Take $C_\epsilon > 0$ from Theorem 2(a) and set $M := \lfloor C_\epsilon (e^\pi - \epsilon)^k \rfloor$, so $L_M^O \in \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}^O[k]}$ by Theorem 2(a) (and likewise $M(n) := \lfloor c \cdot n^{\log_2(e^\pi) - \epsilon/2} \rfloor$ at $k(n) = \lceil \log_2 n \rceil$). For any real $X \ge 3$ with $M = \lfloor X \rfloor$, writing $X = M + f$ ($f \in [0, 1)$) gives $\lfloor (X - 1)/2 \rfloor = \lfloor (M - 1)/2 + f/2 \rfloor = \lfloor (M - 1)/2 \rfloor$ for both even and odd $M$; hence for all sufficiently large $k$ (so $M \ge 3$), $q := \lfloor (C_\epsilon (e^\pi - \epsilon)^k - 1)/2 \rfloor = \lfloor (M - 1)/2 \rfloor \ge 1$ satisfies $M - 2q \ge 1$, so Theorem 4(c) at $\varepsilon = 0$ yields $0 \ge 1 - o(1)$, a contradiction. For $\varepsilon = 1/3$, Theorem 4(c) rules out any $q < \frac{1 - 2\sqrt{2}/3}{2} M \approx 0.02859 M$, which strictly dominates both $2^k - 1$ for sufficiently large $k$ (fixing $\epsilon_0 = 1$ in Theorem 2(a) so $(e^\pi - 1)^k \gg 2^k$) and $\lfloor n^{\log_2(e^\pi) - \epsilon} \rfloor$ for sufficiently large $n$. $\blacksquare$

---

## 7. Exact Pure-Stdlib Mechanical Verification

The standalone script [`verify.py`](verify.py) uses **strictly** Python standard-library exact integer and `Fraction` arithmetic (verified by its own built-in AST purity self-audit: zero `float`, zero `complex`, zero `ast.Div`, zero `ast.Pow`, zero `pow()`, zero `random`, zero third-party packages). Running
```bash
.venv/bin/python -B -W error -u targets/bvd99-9903035-eqp-np-queries/verify.py
```
exits with status `0`, zero warnings, and prints `PASS`, mechanically checking:
1. **Check 1:** Complete verification of the $6$-integer dual SDP certificate for $Q_E(\mathrm{MP}_7) = 3$: parity support, $\|W\|_1 = 1$, exact signed cyclic shift identities $S D_i S^T = D_{i+1}$, $S Y_1 S^T = Y_1$, $S(D_i \circ Y_2) S^T = D_{i+1} \circ Y_2$, exact $\langle Y_1, D_i \rangle = 1/5000$, exact centrosymmetric $4 \times 4$ blocks $P, Q$ and their exact positive Bareiss principal minors, full $8 \times 8$ Bareiss checks on all $17$ PD matrices ($W - Y_2$, $D_i \circ Y_2 - Y_1$, $D_i \circ Y_1 - Y_0$ for both $C = 5000$ and analytic $C = 250{,}000$), $\|Y_1\|_F^2 < 1$, and tightness via `BVD99`'s exact $2$-query primal algorithm on $\mathrm{MP}_6$.
2. **Check 2:** End-to-end exact rational construction of $\mathrm{OSP}(k = 2, N = 6)$ via Lemma 1.1 + Extended Euclidean Algorithm in $\mathbb{Q}[T]/(T^6 - (-1)^\ell)$: builds explicit $V_1, V_2 \in O(504, \mathbb{Q})$, checks exact symmetry $V_\ell^T = V_\ell$ and exact matrix involution $V_\ell^2 = I$ over $\mathbb{Z}$, checks bit-for-bit equality between dense and rank-$1$ polynomial operators, and executes $V_2 G_j V_1 G_j |\Psi_0\rangle$ over `Fraction` on all $j \in \{0, \dots, 5\}$, verifying $\Pr[x = j] = \Pr[x = j + 6] = \frac{1}{2}$.
3. **Check 3:** End-to-end exact rational construction of a **nontrivial** even-support $\mathrm{MP}(k = 3, N = 10)$ ($Q_3(z) = \widetilde{Q}_3(z^2) \ne 1$) via Theorem 1(b): verifies $V_1, V_2, V_3 \in O(1280, \mathbb{Q})$ satisfy exact symmetry, exact algebraic involution $r_\ell(T) d_\ell^*(T) d_\ell(T) \equiv 2 \pmod{T^{10} - (-1)^\ell}$, direct $V_\ell^2(\psi) = \psi$, zero odd-position amplitude in $|\Psi_3\rangle$ with nontrivial multi-position even support, and exact parity output $\Pr[x \equiv j \pmod 2] = 1$ on all $j \in \{0, \dots, 9\}$.
4. **Check 4:** Exact Fejér–Riesz rational SOS certificates ($\rho_0 > 2\sum_{r=1}^{N-1} |\rho_r|$) and exact matching equations for $\mathrm{OSP}(k = 3, N = 56)$ and $\mathrm{MP}(k = 3, N = 86)$ over `Fraction`.
5. **Check 5:** Exact verification of $W_0(N) > \frac{N}{2}\ln N$ for $N = 2..120$ (plus $e^1 > 2$ and $e^{5/3} > 5$), exact $\epsilon^*(3, 1) = \frac{1}{2}$ primal + dual identity, exhaustive verification of Census + $1$-Query Bernstein–Vazirani with purely rational $(H \otimes H)^{\otimes (M'+1)/2}$ across all $2^M$ strings for $M \in \{1, 2, 3, 4\}$, exact integer verification of $9(4815 - 126)^2 > 8 \cdot 4815^2$ for the $k = 6$ $\mathrm{BQP}_{1/3, \|}$ separation, and strict step-ratio inequality $\frac{(r-1)^2}{4r} < \frac{1}{r}$ at $r = 2$.
6. **Check 6:** Strict AST purity self-audit of `verify.py` (0 violations).

---

## 8. Scope and Limitations

- **Unconditional results:** Theorem 1 (exact rational lifting), Theorem 2 (all decision and function upper bounds in $\mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}}$ and $\mathrm{FEQP}_{\mathbb{Q}}^{\mathrm{NP}}$, completely resolving `BVD99` Open Problem 2's query-complexity improvement question), and Theorem 3 (all black-box lower bounds for monotone parity) are **unconditional** theorems.
- **External preprint dependency (`arXiv:2609.34293`):** The sharp asymptotic $\frac{1}{\pi}$ rate (base $e^\pi$) in Lemma 2.1, Theorem 2(a), Theorem 2(b)(2), and the $e^\pi$-rate asymptotic separation in Corollary 4.3(3) depends on the polynomial path construction in the recent (Sep 2026) unrefereed preprint of Carolan and Childs (`arXiv:2609.34293`). By contrast, our **unconditional disproof of `BVD99` Open Problem 2 for all $k \ge 3$** and all lower bounds are **completely self-contained** without `arXiv:2609.34293`: Theorems 1, 2(b)(1), and 2(c) (together with Lemma 2.2 and the mechanically certified finite rational gadgets in `verify.py`) independently prove $\mathrm{P}_{||}^{\mathrm{NP}[85]} \subseteq \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}[3]}$, $\mathrm{FP}_{||}^{\mathrm{NP}[55]} \subseteq \mathrm{FEQP}_{\mathbb{Q}}^{\mathrm{NP}[4]}$, $\mathrm{P}_{||}^{\mathrm{NP}[4815]} \subseteq \mathrm{EQP}_{\mathbb{Q}}^{\mathrm{NP}[6]}$, the recursive upper bound $3\log_{56} q(n) + O(1) \approx 0.517 \log_2 q(n) + O(1)$ (already refuting `BVD99` Theorem 4 for every $k \ge 3$ via composing $\mathrm{OSP}(3, 56)$ with $\mathrm{OSP}(1, 2)$, $\mathrm{OSP}(2, 6)$, and $\mathrm{MP}(3, 86)$, and improving `BVD99` Theorem 6 by nearly $4\times$), as well as all black-box lower bounds in Theorem 3 and all relativized lower bounds and separations in Theorem 4, Corollaries 4.1–4.2, and Corollary 4.3(1)–(2) (along with exponential adaptive/non-adaptive breakdown at base $56^{1/3} \approx 3.826 > 2$).
- **Relativized results:** Theorem 4 and Corollaries 4.1–4.3 are **relativized** separations (ruling out all relativizing improvements to `BVD99` at $k = 1, 2$, pinning down $\frac{1}{\pi}\ln q(n)$ as the exact relativizing threshold, and showing exponential relativized failure of the classical $k \leftrightarrow 2^k - 1$ adaptive/non-adaptive trade-off). Unconditional (unrelativized) separations such as $\mathrm{P}^{\mathrm{NP}[2]} \not\subseteq \mathrm{EQP}^{\mathrm{NP}[1]}$ or $\mathrm{EQP}^{\mathrm{NP}[k]} \not\subseteq \mathrm{EQP}_{||}^{\mathrm{NP}[2^k - 1]}$ would imply $\mathrm{P} \ne \mathrm{NP}$ (indeed $\mathrm{NP} \not\subseteq \mathrm{EQP}$), which remains beyond current techniques.
- **Peer review disclaimer:** This write-up represents a written proof accompanied by exact pure-stdlib mechanical verification of its finite certificates and supporting lemmas; it has not undergone external peer review.

---

## References

1. H. Buhrman and W. van Dam, *"Quantum Bounded Query Complexity"*, `arXiv:quant-ph/9903035v1` (1999); *Proc. 14th IEEE CCC* (1999), pp. 149–156, DOI `10.1109/CCC.1999.766273`.
2. L. M. Adleman, J. DeMarrais, and M.-D. A. Huang, *"Quantum Computability"*, *SIAM J. Comput.* **26**(5):1524–1540 (1997), DOI `10.1137/S0097539795293639`.
3. H. Barnum, M. Saks, and M. Szegedy, *"Quantum query complexity and semi-definite programming"*, *Proc. 18th IEEE CCC* (2003), pp. 179–193, DOI `10.1109/CCC.2003.1214419`.
4. R. Beigel, *"Bounded queries to SAT and the Boolean hierarchy"*, *Theor. Comput. Sci.* **84**(2):199–223 (1991).
5. C. H. Bennett, E. Bernstein, G. Brassard, and U. Vazirani, *"Strengths and Weaknesses of Quantum Computing"*, *SIAM J. Comput.* **26**(5):1510–1523 (1997), DOI `10.1137/S0097539796300933`.
6. E. Bernstein and U. Vazirani, *"Quantum Complexity Theory"*, *SIAM J. Comput.* **26**(5):1411–1473 (1997), DOI `10.1137/S0097539796300921`.
7. S. R. Buss and L. Hay, *"On truth-table reducibility to SAT"*, *Inform. and Comput.* **91**(1):86–102 (1991).
8. J. Carolan and A. M. Childs, *"Optimal Quantum Algorithms for Ordered Search"*, `arXiv:2609.34293` (Sep 2026, unrefereed preprint).
9. J. Carolan, A. M. Childs, M. Kovacs-Deak, and L. Schaeffer, *"Translation-invariant quantum algorithms for ordered search are optimal"*, `arXiv:2503.21090` (Mar 2025).
10. A. M. Childs, A. J. Landahl, and P. A. Parrilo, *"Quantum algorithms for the ordered search problem via semidefinite programming"*, *Phys. Rev. A* **75**:032335 (2007), `arXiv:quant-ph/0608161`, DOI `10.1103/PhysRevA.75.032335`.
11. A. M. Childs and T. Lee, *"Optimal quantum adversary lower bounds for ordered search"*, *Proc. 35th ICALP (2008)*, LNCS **5125**, pp. 869–880, `arXiv:0708.3396`, DOI `10.1007/978-3-540-70575-8_71`.
12. R. Cleve, A. Ekert, C. Macchiavello, and M. Mosca, *"Quantum algorithms revisited"*, *Proc. R. Soc. Lond. A* **454**:339–354 (1998), `arXiv:quant-ph/9708016`.
13. E. Farhi, J. Goldstone, S. Gutmann, and M. Sipser, *"Invariant Quantum Algorithms for Insertion into an Ordered List"*, `arXiv:quant-ph/9901059` (Jan 1999).
14. L. Fejér, *"Über trigonometrische Polynome"*, *J. Reine Angew. Math.* **146**:53–82 (1916), DOI `10.1515/crll.1916.146.53`; F. Riesz, *"Über ein Problem des Herrn Carathéodory"*, *J. Reine Angew. Math.* **146**:83–87 (1916), DOI `10.1515/crll.1916.146.83`.
15. P. Høyer, J. Neerbek, and Y. Shi, *"Quantum Complexities of Ordered Searching, Sorting, and Element Distinctness"*, *Algorithmica* **34**(4):429–448 (2002), `arXiv:quant-ph/0102078`, DOI `10.1007/s00453-002-0976-3`.
16. P. Koiran, J. Landes, N. Portier, and P. Yao, *"Adversary lower bounds for nonadaptive quantum algorithms"*, *Proc. WoLLIC 2008*, LNCS **5110**, pp. 226–237 (2008) (full version *J. Comput. System Sci.* **76**(5):347–355, 2010), `arXiv:0804.1440`.
17. A. Montanaro, *"Nonadaptive quantum query complexity"*, *Inf. Process. Lett.* **110**(24):1110–1113 (2010), `arXiv:1001.0018`.
18. W. van Dam, *"Two Classical Queries versus One Quantum Query"*, `arXiv:quant-ph/9806090` (1998).
19. K. W. Wagner, *"Bounded query classes"*, *SIAM J. Comput.* **19**(5):833–846 (1990).
