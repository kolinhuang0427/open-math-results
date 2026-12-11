# Separation of `BQP-OBDD` and `BPP-OBDD` for Total Boolean Functions

## Target Statement and Resolution

From Martin Sauerhoff and Detlef Sieling, *"Quantum Branching Programs and Space-Bounded Nonuniform Quantum Complexity"*, `arXiv:quant-ph/0403164v2` (*Theoretical Computer Science* **334**(1–3):177–225, 2005), Section 8 (*Open Problems*, `paper.tex`, lines 3504–3507):

> *"With respect to the comparison of OBDDs and QOBDDs, the relationship between the classes $\mbox{BQP-OBDD}$ and $\mbox{BPP-OBDD}$ for total functions is left open."*

(See also Section 6.3, `paper.tex`, lines 2807–2812: *"It remains open to find an example of a total function with polynomial size QOBDDs but only exponential size randomized OBDDs."*)

### Main Result

We completely resolve this open problem by proving that **`BQP-OBDD` and `BPP-OBDD` are incomparable** for total Boolean functions.

**Theorem 1 (Main Theorem: $\mathrm{BQP\text{-}OBDD} \not\subseteq \mathrm{BPP\text{-}OBDD}$ for Total Functions).**
*There exists a family of **total** Boolean functions $f = (f_n : \{0,1\}^n \to \{0,1\})_{n \in \mathbb{N}}$ such that:*
1. *(Polynomial-size QOBDD upper bound):* *For every $n \in \mathbb{N}$, $f_n$ is computed with two-sided error at most $1/3$ by a leveled, acyclic, read-once, ordered, unidirectional, well-formed quantum branching program (QOBDD) $G_n$ of size $|G_n| = O(n^{107/26}) = O(n^5)$ (width $O(n^{81/26}) = O(n^4)$) whose transition amplitudes are exact rational numbers in $\mathbb{Q}$ of bit-length $O(n^{3/52} \log n) = \mathrm{poly}(|G_n|)$ (hence short amplitudes in the sense of Definition 2.8 of Sauerhoff–Sieling). In particular, $f \in \mathrm{BQP\text{-}OBDD}$.*
2. *(Exponential arbitrary-order POBDD lower bound):* *For every fixed constant $\varepsilon \in (0, 1/2)$, every bounded-error randomized OBDD computing $f_n$ with two-sided error at most $\varepsilon$ under **any** variable ordering $\pi \in S_n$ has size $2^{\Omega_\varepsilon((n/\log n)^{1/52})}$. In particular, $f \notin \mathrm{BPP\text{-}OBDD}$.*

**Corollary 2 (Incomparability of $\mathrm{BQP\text{-}OBDD}$ and $\mathrm{BPP\text{-}OBDD}$ for Total Functions).**
*For total Boolean functions, $\mathrm{BPP\text{-}OBDD} \not\subseteq \mathrm{BQP\text{-}OBDD}$ and $\mathrm{BQP\text{-}OBDD} \not\subseteq \mathrm{BPP\text{-}OBDD}$.*

*Proof of Corollary 2.* Sauerhoff–Sieling (`paper.tex`, Theorem 6.6 / `the:NO` and Corollary 6.7, L2471–2477) prove that $\mathrm{DISJ}_n$ and $\mathrm{IP}_n$ lie in $\mathrm{P\text{-}OBDD} \subseteq \mathrm{BPP\text{-}OBDD}$ while every bounded-error QOBDD computing them requires size $2^{\Omega(n)}$, establishing $\mathrm{BPP\text{-}OBDD} \not\subseteq \mathrm{BQP\text{-}OBDD}$. Theorem 1 establishes the remaining open direction $\mathrm{BQP\text{-}OBDD} \not\subseteq \mathrm{BPP\text{-}OBDD}$. $\square$

### Relation to Prior Work and Overview of New Techniques

In December 2026, Abhishek Anand (`hexagon:2612.00252v1`, Dec 2, 2026; `hexagon:2612.00289v1`, Dec 3, 2026) resolved the two-party communication complexity problem of Klauck (2000) and Aaronson (2004) by constructing total Boolean functions with $Q^1(f) = O(\log n)$ versus $R^1(f) = \Omega(\sqrt{n/\log n})$ and $R(f) = \Omega((n/\log n)^{1/4})$ respectively, combining polynomial periodicity over finite fields with the global hypercontractivity inequality of Keller, Lifshitz, and Marcus (*J. Eur. Math. Soc.*, 2026, `arXiv:2307.01356v2`). Neither communication problem directly separates `BQP-OBDD` from `BPP-OBDD`:
- The function of `2612.00252v1` actually lies in $\mathrm{BPP\text{-}OBDD}$ (reading the $4\log q$ bits of $g$ first allows a polynomial-width randomized OBDD to sample a random point $v \in \mathbb{F}_q^2$ and check the identity in one pass).
- The function of `2612.00289v1` uses Gavinsky's simultaneous eigenspace measurement of $S = \sum_{i=1}^m P_i$ across all $m$ tests on Bob's side, which cannot be executed by a read-once QOBDD (Bob cannot store $m$ degree-$O(p^3)$ polynomials in polynomial width, cannot divide by an additive polynomial $L_i(z)$ without entangling an ancilla $|L_i(z)\rangle$ with $|z\rangle$ and destroying cycle interference, and cannot apply $V_i^\dagger$ without re-reading test $i$ a second time); moreover, its variables are not protected against arbitrary variable interleaving $\pi$ chosen by a randomized OBDD.

To overcome all four obstructions simultaneously while keeping the proof completely self-contained (relying externally only on Keller–Lifshitz–Marcus 2026, Corollary 4.7(2)), we introduce four mechanisms:
1. **Incremental telescoping group transitions ($W_i = V_i V_{i-1}^{-1}$):** Bob's $m$ tests are encoded differentially so that each step applies $U_{W_i}$ in place on $\mathbb{C}^{q^3}$ with zero ancillas and zero uncomputation/re-reading; on honest inputs $V_i = U_{W_i} \cdots U_{W_1}$ telescopes cleanly to test $i$, while on arbitrary (adversarial) inputs $V_i$ evaluates a well-defined rational function $R_i(x_1, x_2)$ of bounded degree $\le 2a + mD \ll q$.
2. **Factored one-hot multipliers $L_\alpha(z) = \prod_{j=1}^a (z - \alpha_j)$ over $S \subset \mathbb{F}_q$ ($|S| = p^{11}$):** Each bit multiplies or divides $|y\rangle$ in place by a fixed linear form $(x_2 - \beta x_1)$ (a $0$-$1$ permutation matrix with zero ancillas), keeping adversarial degree $\le a|S| = p^{14} \ll p^{18} = q$. On the classical lower-bound side, we prove an elementary 10-line **Vieta Subspace-Avoidance Lemma** showing $\Pr_{\alpha \in S^a}[L_\alpha \in V] \le \binom{a}{r} a^r / |S|^r \le (a^2/|S|)^r$ for every codimension-$r$ affine subspace $V \subseteq M_a$, with no algebraic geometry required.
3. **Sequential QOBDD halting measurements via exact rational orthogonal matrices $\widetilde{O}_p \in O(p, \mathbb{Q})$:** Taking $m = \lfloor p^{1/3} \rfloor$, each false test has overlap $\le 1/(100m^2)$. Replacing Gavinsky's simultaneous eigenspace measurement by sequential halting projections $(\widetilde{\Pi}, I - \widetilde{\Pi})$ (using an explicit exact rational orthogonal matrix $\widetilde{O}_p$ built from Pythagorean Givens rotations and folded directly into variable transitions with zero unlabeled nodes), an exact telescoping **Quantum Union Bound** gives acceptance probability $\le 0.19$ on all $0$-inputs and $\ge 0.98$ on all $1$-inputs with purely rational amplitudes.
4. **All-variable-orderings `POBDD` lower bound via Bob-free gap pigeonhole and high-min-entropy subset-sum encoding:** We encode Alice's polynomial $X \in S_{2a} \cong \mathbb{F}_p^K$ as a $\{0,1\}$-subset sum of $N_A = (N_B + 1) T$ fixed polynomials $Q_1, \dots, Q_{N_A} \in S_{2a}$. Using an exact closed-form cosine sum and a Fourier–Markov union bound, every $T$-subset $I$ induces a distribution $\mu_I$ on $S_{2a}$ with relative density at most $2^{O((\log p)^2)}$. In **any** variable ordering $\pi$, the $N_B$ Bob bits leave a contiguous Bob-free gap containing a $T$-subset $I^*$, reducing any $\pi$-POBDD of size $S$ to a $2$-round randomized protocol of cost $2\lceil\log_2(S+2)\rceil$ bits; a layer-cake decomposition absorbs the $O((\log p)^2)$ min-entropy loss into the partition budget $C = \Theta(p)$, yielding $S = 2^{\Omega_\varepsilon((n/\log n)^{1/52})}$.

---

## 0. Model Definitions (Sauerhoff–Sieling 2004/2005)

We work strictly with the definitions of Sauerhoff–Sieling (`arXiv:quant-ph/0403164v2`, `paper.tex`, Sections 2 and 6):

- **Quantum Branching Program (QBP), Def. 2.4 (`paper.tex`, L476–504):** A directed multigraph $G = (V, E)$ over $X = \{x_1, \dots, x_n\}$ with start node $s \in V$, sink set $F \subseteq V$ partitioned into $0$-sinks and $1$-sinks (and optionally $?$-sinks), variable labeling $\var : V \setminus F \to \{1, \dots, n\}$, edge labels in $\{0, 1\} \times \mathbb{C}$ yielding transition amplitudes $\delta : V \times V \times \{0, 1\} \to \mathbb{C}$ (with $\delta(v, w, b) = 0$ for $v \in F$), satisfying:
  1. **Well-formedness `(W)`:** For all $u, v \in V \setminus F$ with $\var(u) = i$ and $\var(v) = j$ and all assignments $a = (a_1, \dots, a_n) \in \{0, 1\}^n$,
     $$\sum_{w \in V} \delta^*(u, w, a_i)\,\delta(v, w, a_j) = \begin{cases} 1, & \text{if } u = v, \\ 0, & \text{if } u \neq v. \end{cases}$$
  2. **Unidirectionality:** For every $w \in V$, all $v \in V$ for which there exists $b \in \{0, 1\}$ with $\delta(v, w, b) \neq 0$ have the same variable label $\var(v)$.
- **Semantics, Def. 2.5 (`paper.tex`, L511–571):** On input $a \in \{0, 1\}^n$, starting at $|s\rangle \in \mathbb{C}^{|V|}$, let $E_0, E_1, E_{\mathrm{cont}}$ be the orthogonal projections onto the $0$-sinks, $1$-sinks, and interior nodes $V \setminus F$, respectively, and let $U(a)$ be any unitary extension of $|v\rangle \mapsto \sum_{w \in V} \delta(v, w, a_{\var(v)}) |w\rangle$ ($v \in V \setminus F$). The probability of outputting $r \in \{0, 1\}$ within $T$ steps is $p_{G, r}(a, T) = \sum_{t=0}^{T} \| E_r (U(a) E_{\mathrm{cont}})^t |s\rangle \|^2$, and $p_{G, r}(a) = \lim_{T \to \infty} p_{G, r}(a, T)$. $G$ computes $f : \{0, 1\}^n \to \{0, 1\}$ with bounded error $\varepsilon \in [0, 1/2)$ if $p_{G, f(a)}(a) \ge 1 - \varepsilon$ for all $a \in \{0, 1\}^n$. The size of $G$ is $|G| = |V|$.
- **Quantum OBDD (QOBDD) & `BQP-OBDD`, Def. 6.1 (`paper.tex`, L2257–2316):** A QOBDD is a read-once QBP in which on every path from $s$ to a sink, variables are tested according to the same global variable order $\pi \in S_n$ (each variable at most once; hence $G$ is acyclic). $\mathrm{BQP\text{-}OBDD}$ is the class of families $(f_n : \{0, 1\}^n \to \{0, 1\})_{n \in \mathbb{N}}$ computed with bounded error (equivalently error $\le 1/3$, by probability amplification) by QOBDDs of size $\mathrm{poly}(n)$.
- **Short Amplitudes, Def. 2.8 (`paper.tex`, L617–626):** A sequence $(G_n)$ has short amplitudes if there exist finitely many algebraic numbers $\alpha_1, \dots, \alpha_k$ independent of $n$ such that every amplitude in $G_n$ is a rational polynomial of degree $\mathrm{poly}(|G_n|)$ in $\alpha_1, \dots, \alpha_k$ with rational coefficients of bit-length $\mathrm{poly}(|G_n|)$. In particular, rational amplitudes in $\mathbb{Q}$ of bit-length $\mathrm{poly}(|G_n|)$ are short amplitudes (with $k = 0$).
- **Randomized OBDD & `BPP-OBDD`, Def. 2.3 (`paper.tex`, L452–470, L2308–2310):** A randomized OBDD (POBDD) is a directed graph with a start node, $0$- and $1$-sinks, variable-labeled nodes (with $0$- and $1$-outgoing edges) tested along every path in accordance with some fixed variable order $\pi \in S_n$ (each variable at most once), and unlabeled randomized nodes (with two unlabeled outgoing edges chosen independently with probability $1/2$ each; cycles among randomized nodes are permitted). $\mathrm{BPP\text{-}OBDD}$ is the class of function families computed with bounded two-sided error $\varepsilon < 1/2$ by polynomial-size randomized OBDDs (where the variable order $\pi_n \in S_n$ may depend arbitrarily on $n$).

---

## 1. Construction of the Total Boolean Function Family $(f_n)$

### 1.1 Parameters for a Prime $p$

Fix a large odd prime $p \ge 5$ (an explicit threshold $p_0$ is verified in Section 3.5; for error $\varepsilon = 1/3$, $p_0 = 10^8 + 7$ suffices). Set:
$$a := p^3, \qquad q := p^{18}, \qquad \mathbb{F} := \mathbb{F}_q, \qquad m := \lfloor p^{1/3} \rfloor.$$
Fix once and for all:
- an $\mathbb{F}_p$-basis $\{\gamma_0, \dots, \gamma_{17}\}$ of $\mathbb{F}_q$,
- a primitive root (generator) $\omega$ of the cyclic group $\mathbb{F}_q^\times$ (of order $q - 1$),
- an arbitrary fixed subset $S \subset \mathbb{F}_q$ of cardinality $|S| = p^{11}$.

Define the degree bound $D := a |S| = p^{14}$, the $\mathbb{F}_p$-dimension $K := 18(2a + 1) = 36 p^3 + 18$ of the space $S_{2a}$ of homogeneous binary forms of degree $2a$ over $\mathbb{F}_q$ in $(x_1, x_2)$, and bit lengths
$$b_p := \lceil \log_2 p \rceil, \qquad b_{q-1} := \lceil \log_2(q - 1) \rceil \le 18 b_p.$$

### 1.2 Bob's Incremental Input Encoding ($W = (W_1, \dots, W_m)$)

We encode three algebraic building blocks into Boolean strings so that **every** bitstring defines a valid algebraic object and **every** target algebraic object is realized:

1. **Invertible $2 \times 2$ matrices $N \in \mathrm{GL}_2(\mathbb{F}_q)$ via Bruhat 1-bit generators.**
   Let $\Gamma_{\mathrm{shear}} := \left(\begin{pmatrix} 1 & 2^r \gamma_\ell \\ 0 & 1 \end{pmatrix}\right)_{0 \le \ell < 18,\, 0 \le r < b_p}$ (length $18 b_p$),
   $\Gamma_{d_2} := \left(\begin{pmatrix} 1 & 0 \\ 0 & \omega^{2^r} \end{pmatrix}\right)_{0 \le r < b_{q-1}}$ (length $b_{q-1}$),
   $\Gamma_{d_1} := \left(\begin{pmatrix} \omega^{2^r} & 0 \\ 0 & 1 \end{pmatrix}\right)_{0 \le r < b_{q-1}}$ (length $b_{q-1}$), and
   $\Gamma_{\mathrm{swap}} := \left(\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}\right)$ (length $1$).
   Form the ordered list $\Gamma = (G_1, \dots, G_{L_{\mathrm{GL}}})$ of length $L_{\mathrm{GL}} := 36 b_p + 1 + 2 b_{q-1}$ by concatenating $\Gamma_{\mathrm{shear}}, \Gamma_{d_2}, \Gamma_{d_1}, \Gamma_{\mathrm{swap}}, \Gamma_{\mathrm{shear}}$.
   A bitstring $u = (u_1, \dots, u_{L_{\mathrm{GL}}}) \in \{0, 1\}^{L_{\mathrm{GL}}}$ encodes the matrix
   $$N(u) := G_{L_{\mathrm{GL}}}^{u_{L_{\mathrm{GL}}}} \cdots G_2^{u_2} G_1^{u_1} \in \mathrm{GL}_2(\mathbb{F}_q).$$

   **Lemma 1.1 (Bruhat Encoding of $\mathrm{GL}_2(\mathbb{F}_q)$).** *For every $u \in \{0, 1\}^{L_{\mathrm{GL}}}$, $N(u) \in \mathrm{GL}_2(\mathbb{F}_q)$ is invertible. Conversely, every $N \in \mathrm{GL}_2(\mathbb{F}_q)$ equals $N(u)$ for at least one $u \in \{0, 1\}^{L_{\mathrm{GL}}}$.*

   *Proof.* Every generator $G_t$ has $\det(G_t) \neq 0$, so every product $N(u)$ is invertible. Conversely, let $N = \begin{pmatrix} n_{11} & n_{12} \\ n_{21} & n_{22} \end{pmatrix} \in \mathrm{GL}_2(\mathbb{F}_q)$.
   - If $n_{21} = 0$, then $n_{11}, n_{22} \in \mathbb{F}_q^\times$ and $N = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}^0 \begin{pmatrix} n_{11} & 0 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ 0 & n_{22} \end{pmatrix} \begin{pmatrix} 1 & n_{12}/n_{11} \\ 0 & 1 \end{pmatrix}$.
   - If $n_{21} \neq 0$, set $d_1 := n_{21} \in \mathbb{F}_q^\times$, $c_1 := n_{11}/d_1$, $c_2 := n_{22}/d_1$, and $d_2 := n_{12} - c_1 d_1 c_2 = -\det(N)/d_1 \in \mathbb{F}_q^\times$. Direct multiplication gives
     $$\begin{pmatrix} 1 & c_1 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} d_1 & 0 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ 0 & d_2 \end{pmatrix} \begin{pmatrix} 1 & c_2 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} c_1 d_1 & c_1 d_1 c_2 + d_2 \\ d_1 & d_1 c_2 \end{pmatrix} = N.$$
   Since every element of $\mathbb{F}_p$ is represented in binary by $b_p$ bits (so every $c \in \mathbb{F}_q$ is a $\{0, 1\}$-combination of $\{2^r \gamma_\ell\}$) and every $d \in \mathbb{F}_q^\times$ equals $\omega^e$ for $0 \le e \le q - 2 < 2^{b_{q-1}}$, every factor is realized by the corresponding bits of $u$. $\square$

2. **Homogeneous degree-$2a$ polynomials $P \in S_{2a}$.**
   A bitstring of length $L_{\mathrm{poly}} := K b_p = 18(2a + 1) b_p$, indexed by $(k, \ell, r) \in \{0, \dots, 2a\} \times \{0, \dots, 17\} \times \{0, \dots, b_p - 1\}$, encodes
   $$P(x_1, x_2) := \sum_{k=0}^{2a} \left( \sum_{\ell=0}^{17} \sum_{r=0}^{b_p - 1} d_{k, \ell, r} \cdot 2^r \gamma_\ell \right) x_1^{2a - k} x_2^k \in S_{2a}.$$
   Every bitstring yields a polynomial in $S_{2a}$ and every $P \in S_{2a}$ is realized.

3. **Factored multipliers $A, B \in \mathbb{F}_q[x_1, x_2]$.**
   A bitstring $e = (e_{j, \beta})_{1 \le j \le a,\, \beta \in S} \in \{0, 1\}^{a |S|}$ of length $D = a |S| = p^{14}$ encodes the homogeneous polynomial
   $$M(e)(x_1, x_2) := \prod_{j=1}^{a} \prod_{\beta \in S} (x_2 - \beta x_1)^{e_{j, \beta}} \in \mathbb{F}_q[x_1, x_2].$$
   For **every** $e \in \{0, 1\}^D$, $M(e)$ is a **nonzero** homogeneous polynomial of degree $\sum_{j, \beta} e_{j, \beta} \le D$. Conversely, for any tuple $\alpha = (\alpha_1, \dots, \alpha_a) \in S^a$, setting $e_{j, \alpha_j} = 1$ and $e_{j, \beta} = 0$ ($\beta \neq \alpha_j$) yields $M(e)(x_1, x_2) = \prod_{j=1}^a (x_2 - \alpha_j x_1) = x_1^a L_\alpha(x_2 / x_1)$, where $L_\alpha(z) := \prod_{j=1}^a (z - \alpha_j)$.

**Bob's full input $W = (W_1, \dots, W_m)$:**
- Block $W_1$ encodes $(N_1, \tilde{Z}_1, B_1)$ using $L_{\mathrm{GL}} + L_{\mathrm{poly}} + D$ bits (and implicitly sets $A_1 \equiv 1$, $Q_1^{\mathrm{add}} \equiv 0$).
- For each $i \in \{2, \dots, m\}$, block $W_i$ encodes $(A_i, Q_i^{\mathrm{add}}, N_i, \tilde{Z}_i, B_i)$ using $2 D + 2 L_{\mathrm{poly}} + L_{\mathrm{GL}}$ bits.

The total number of Bob bits is
$$N_B := (L_{\mathrm{GL}} + L_{\mathrm{poly}} + D) + (m - 1)(2 D + 2 L_{\mathrm{poly}} + L_{\mathrm{GL}}).$$
Since $m \le p^{1/3}$, $D = p^{14}$, $L_{\mathrm{poly}} = O(p^3 \log p)$, and $L_{\mathrm{GL}} = O(\log p)$, we have $N_B + 1 < 3 p^{43/3} < p^{15}$ for all $p \ge 7$.

### 1.3 Alice's High-Min-Entropy Subset-Sum Encoding ($X \in S_{2a}$)

Set $L := N_B + 1 < p^{15}$, $c_1 := 60 b_p$, $T := c_1 K$, and $N_A := L \cdot T$. Identify $S_{2a} \cong \mathbb{F}_p^K$ via the fixed $\mathbb{F}_p$-basis $\{\gamma_\ell x_1^{2a - k} x_2^k\}$. Given fixed vectors $Q_1, \dots, Q_{N_A} \in \mathbb{F}_p^K$, an Alice bitstring $x = (x_1, \dots, x_{N_A}) \in \{0, 1\}^{N_A}$ encodes
$$X(x) := \sum_{t=1}^{N_A} x_t \, Q_t \in S_{2a}.$$

**Lemma 1.2 (Gap-Existence / Subset-Sum Min-Entropy Lemma).** *For every prime $p \ge 11$, there exists a fixed tuple $(Q_1, \dots, Q_{N_A}) \in (S_{2a})^{N_A}$ such that for **every** subset $I \subseteq \{1, \dots, N_A\}$ of cardinality $|I| = T$, the distribution $\mu_I$ of $\sum_{t \in I} b_t Q_t \in S_{2a}$ induced by $b \sim \mathrm{Unif}(\{0, 1\}^I)$ satisfies*
$$\max_{X \in S_{2a}} \mu_I(X) \le \frac{2^{\Delta}}{|S_{2a}|}, \qquad \Delta := c_1 b_p = 60 b_p^2 = O((\log p)^2).$$

*Proof.* Draw $Q_1, \dots, Q_{N_A} \in \mathbb{F}_p^K$ independently and uniformly at random. Let $\omega_p := e^{2\pi i / p}$. For any subset $I \subseteq \{1, \dots, N_A\}$ of size $T$ and any frequency $\xi \in \mathbb{F}_p^K$, the Fourier coefficient of $\mu_I$ at $\xi$ is
$$\widehat{\mu_I}(\xi) = \mathbb{E}_{b \sim \mathrm{Unif}(\{0,1\}^I)}\!\left[\omega_p^{\sum_{t \in I} b_t \langle \xi, Q_t \rangle}\right] = \prod_{t \in I} \frac{1 + \omega_p^{\langle \xi, Q_t \rangle}}{2},$$
so $|\widehat{\mu_I}(\xi)| = \prod_{t \in I} |\cos(\pi \langle \xi, Q_t \rangle / p)|$.

We first evaluate $\mathbb{E}_{r \sim \mathrm{Unif}(\mathbb{F}_p)}[|\cos(\pi r / p)|]$ in closed form. Setting $\theta := \pi / p$, the telescoping identity $2\sin(\theta/2)\cos(r\theta) = \sin((r + 1/2)\theta) - \sin((r - 1/2)\theta)$ summed over $r = 1, \dots, (p-1)/2$ yields
$$1 + 2 \sum_{r=1}^{(p-1)/2} \cos\!\left(\frac{\pi r}{p}\right) = 1 + \frac{\sin(\pi/2) - \sin(\pi/(2p))}{\sin(\pi/(2p))} = \frac{1}{\sin(\pi/(2p))}.$$
Hence
$$\mathbb{E}_{r \sim \mathrm{Unif}(\mathbb{F}_p)}\!\left[\left|\cos\!\left(\frac{\pi r}{p}\right)\right|\right] = \frac{1}{p \sin(\pi / (2p))}.$$
For all $p \ge 5$, $x := \pi/(2p) \le \pi/10 < 63/200$ and $\pi/2 > 157/100$; using $\sin(x)/x \ge 1 - x^2/6$, we get
$$p \sin\!\left(\frac{\pi}{2p}\right) > \frac{157}{100}\left(1 - \frac{1}{6}\left(\frac{63}{200}\right)^2\right) > \frac{4}{3},$$
so $\mathbb{E}_r[|\cos(\pi r / p)|] < 3/4$.

For each $I$ of size $T$, define the heavy-frequency set $B_I := \{\xi \in \mathbb{F}_p^K : |\widehat{\mu_I}(\xi)| > p^{-K}\}$. By Fourier inversion, for every $X \in \mathbb{F}_p^K$,
$$\mu_I(X) \le \frac{1}{p^K} \sum_{\xi \in \mathbb{F}_p^K} |\widehat{\mu_I}(\xi)| \le \frac{1}{p^K} \left( |B_I| + p^K \cdot p^{-K} \right) = \frac{1 + |B_I|}{p^K}.$$
Suppose $|B_I| > p^{c_1 - 1}$. Then $B_I$ cannot be contained in any $(c_1 - 1)$-dimensional subspace of $\mathbb{F}_p^K$, so $B_I$ contains $c_1$ linearly independent vectors $\xi_1, \dots, \xi_{c_1} \in \mathbb{F}_p^K$ (note $c_1 = 60 b_p \le K$ for all $p \ge 5$). For any fixed linearly independent $\xi_1, \dots, \xi_{c_1} \in \mathbb{F}_p^K$ and each $t \in I$, the map $Q \mapsto (\langle \xi_1, Q \rangle, \dots, \langle \xi_{c_1}, Q \rangle)$ is a surjective linear map $\mathbb{F}_p^K \to \mathbb{F}_p^{c_1}$, so the $c_1$ inner products are independent and uniform in $\mathbb{F}_p$. By independence over $t \in I$,
$$\mathbb{E}_{Q_I}\!\left[\prod_{j=1}^{c_1} |\widehat{\mu_I}(\xi_j)|\right] = \prod_{t \in I} \prod_{j=1}^{c_1} \mathbb{E}_r\!\left[\left|\cos\!\left(\frac{\pi r}{p}\right)\right|\right] < \left(\frac{3}{4}\right)^{c_1 T}.$$
Since $\xi_1, \dots, \xi_{c_1} \in B_I$ implies $\prod_{j=1}^{c_1} |\widehat{\mu_I}(\xi_j)| > p^{-c_1 K}$, Markov's inequality gives
$$\Pr_{Q_I}\bigl[\xi_1, \dots, \xi_{c_1} \in B_I\bigr] < p^{c_1 K} \left(\frac{3}{4}\right)^{c_1 T}.$$
Taking a union bound over all $\binom{LT}{T} \le (e L)^T \le (3 p^{15})^T$ subsets $I$ of size $T$ and all at most $p^{c_1 K}$ ordered $c_1$-tuples $(\xi_1, \dots, \xi_{c_1}) \in (\mathbb{F}_p^K)^{c_1}$,
$$\Pr\bigl[\exists\, |I| = T : |B_I| > p^{c_1 - 1}\bigr] < (3 p^{15})^T \cdot p^{2 c_1 K} \cdot \left(\frac{3}{4}\right)^{c_1 T} = p^{2 c_1 K} \left(3 p^{15} \left(\frac{3}{4}\right)^{c_1}\right)^T.$$
Since $c_1 = 60 b_p \ge 60 \log_2 p$ and $\log_2(4/3) > 0.415$, we have $(3/4)^{c_1} \le p^{-24.9}$, so for all $p \ge 11$, $3 p^{15} (3/4)^{c_1} < p^{-8}$. With $T = c_1 K$, the union bound is strictly less than $p^{2 c_1 K - 8 c_1 K} = p^{-6 c_1 K} < 1$. Therefore, there exists a deterministic tuple $(Q_1, \dots, Q_{N_A})$ such that every $T$-subset $I$ has $|B_I| \le p^{c_1 - 1}$, whence
$$\max_{X \in S_{2a}} \mu_I(X) \le \frac{1 + p^{c_1 - 1}}{p^K} \le \frac{p^{c_1}}{p^K} \le \frac{2^{c_1 b_p}}{|S_{2a}|} = \frac{2^\Delta}{|S_{2a}|}. \qquad \square$$

Fix once and for all a tuple $(Q_1, \dots, Q_{N_A})$ guaranteed by Lemma 1.2 for each prime $p \ge 11$.

### 1.4 Definition of the Total Boolean Function $F_p$ and the Family $(f_n)_{n \in \mathbb{N}}$

Let $N(p) := N_A + N_B$. Given any input bitstring $z = (x, W) \in \{0, 1\}^{N_A} \times \{0, 1\}^{N_B}$, define the rational functions $R_0, R_1, \dots, R_m \in \mathbb{F}_q(x_1, x_2)$ inductively by
$$R_0(x_1, x_2) := X(x)(x_1, x_2) \in \mathbb{F}_q[x_1, x_2],$$
and for $i = 1, \dots, m$ (with $A_1 \equiv 1$, $Q_1^{\mathrm{add}} \equiv 0$):
$$R_i(x) := \frac{A_i(N_i^{-1} x) \, R_{i-1}(N_i^{-1} x) + Q_i^{\mathrm{add}}(N_i^{-1} x) - \tilde{Z}_i(x)}{B_i(x)} \in \mathbb{F}_q(x_1, x_2),$$
where $x = (x_1, x_2)^T \in \mathbb{F}_q^2$. Because every $B_i$ is a product of nonzero linear factors and every $N_i \in \mathrm{GL}_2(\mathbb{F}_q)$ is invertible, every $R_i$ is a well-defined element of the rational function field $\mathbb{F}_q(x_1, x_2)$ on **every** input $z \in \{0, 1\}^{N(p)}$.

Define the total Boolean function $F_p : \{0, 1\}^{N(p)} \to \{0, 1\}$ by
$$F_p(z) := \begin{cases} 1, & \text{if there exists } i \in \{1, \dots, m\} \text{ such that } R_i(x_1, x_2 + x_1) = R_i(x_1, x_2) \text{ in } \mathbb{F}_q(x_1, x_2), \\ 0, & \text{otherwise.} \end{cases}$$

To obtain a family $(f_n)_{n \in \mathbb{N}}$ defined for **every** input length $n \in \mathbb{N}$, fix $p_0 := 10^8 + 7$ (a prime). For $n < N(p_0)$, set $f_n \equiv 0$. For $n \ge N(p_0)$, let $p(n)$ be the largest prime with $N(p(n)) \le n$, and define $f_n : \{0, 1\}^n \to \{0, 1\}$ to evaluate $F_{p(n)}$ on the first $N(p(n))$ input bits (ignoring the remaining $n - N(p(n))$ padding bits).

Since $N_B = \Theta(m D) = \Theta(p^{43/3})$ and $T = 60 b_p (36 p^3 + 18) = \Theta(p^3 \log p)$, the total input length satisfies $N(p) = N_A + N_B = \Theta(p^{52/3} \log p)$. By Bertrand's postulate, there is a prime in $(p(n), 2 p(n)]$, so $N(p(n)) \le n < N(2 p(n)) = O(N(p(n)))$, giving
$$p(n) = \Theta\!\left(\left(\frac{n}{\log n}\right)^{3/52}\right), \qquad q^3 = p(n)^{54} = O\!\left(\left(\frac{n}{\log n}\right)^{81/26}\right) = O(n^4),$$
and QOBDD size $|G_n| = 1 + N(p(n)) q^3 = O(n^{107/26}) = O(n^5) = \mathrm{poly}(n)$.

---

## 2. Polynomial-Size QOBDD Upper Bound ($f \in \mathrm{BQP\text{-}OBDD}$)

### 2.1 Exact Rational Orthogonal Cycle Projector

Let $u_0 := \frac{1}{\sqrt{p}}(1, 1, \dots, 1)^T \in \mathbb{R}^p$ and let $e_1 = (1, 0, \dots, 0)^T \in \mathbb{R}^p$.

**Lemma 2.1 (Exact Rational Orthogonal Matrix $\widetilde{O}_p \in O(p, \mathbb{Q})$).** *For every integer $p \ge 3$ and every integer $M_0 \ge 10 p$, there exists an explicit orthogonal matrix $\widetilde{O}_p \in O(p, \mathbb{Q})$ (satisfying $\widetilde{O}_p^T \widetilde{O}_p = I_p$ identically) and an exact real orthogonal matrix $O_p \in O(p, \mathbb{R})$ with $O_p u_0 = e_1$ such that:*
1. $\| \widetilde{O}_p - O_p \|_{\mathrm{op}} \le \frac{3p}{M_0}$, *and*
2. *every entry of $\widetilde{O}_p$ is a rational number with numerator and denominator of bit-length $O(p \log M_0)$.*

*Proof.* For each $j \in \{1, \dots, p - 1\}$, set $d_j := p - j + 1 \ge 2$ and let $G_j \in SO(p, \mathbb{R})$ be the Givens rotation acting on coordinates $(j, j+1)$ via $\begin{pmatrix} c_j & -s_j \\ s_j & c_j \end{pmatrix}$ with $c_j := 1/\sqrt{d_j}$ and $s_j := \sqrt{(d_j - 1)/d_j}$, and acting as identity on all other coordinates. By induction on $j$, $G_{p-1} \cdots G_1 e_1 = u_0$; hence $O_p := G_1^T G_2^T \cdots G_{p-1}^T \in O(p, \mathbb{R})$ satisfies $O_p u_0 = e_1$.

For each $j \in \{1, \dots, p - 1\}$, set $t_j^* := \tan(\theta_j / 2) = \frac{1 - c_j}{s_j} = \frac{\sqrt{d_j} - 1}{\sqrt{d_j - 1}} \in (0, 1)$, and let $k_j := \lfloor M_0 t_j^* \rfloor \in \{0, \dots, M_0 - 1\}$ and $t_j := k_j / M_0 \in \mathbb{Q}$. Define the exact rational Pythagorean rotation $\widetilde{G}_j \in SO(p, \mathbb{Q})$ on coordinates $(j, j+1)$ by
$$\widetilde{c}_j := \frac{M_0^2 - k_j^2}{M_0^2 + k_j^2}, \qquad \widetilde{s}_j := \frac{2 M_0 k_j}{M_0^2 + k_j^2}.$$
Clearly $\widetilde{c}_j^2 + \widetilde{s}_j^2 = 1$, so $\widetilde{G}_j \in SO(p, \mathbb{Q})$. On $[0, 1]$, the map $\phi(t) := \left(\frac{1-t^2}{1+t^2}, \frac{2t}{1+t^2}\right)$ has $\|\phi'(t)\|_2 = \frac{2}{1 + t^2} \le 2$. Since $|t_j - t_j^*| \le 1/M_0$, we have $\|(\widetilde{c}_j, \widetilde{s}_j) - (c_j, s_j)\|_2 \le 2/M_0$. Because $(\widetilde{G}_j - G_j)^T (\widetilde{G}_j - G_j) = \bigl((\widetilde{c}_j - c_j)^2 + (\widetilde{s}_j - s_j)^2\bigr) I_2$ on the $(j, j+1)$ plane (and $0$ outside), this gives $\|\widetilde{G}_j - G_j\|_{\mathrm{op}} = \|(\widetilde{c}_j, \widetilde{s}_j) - (c_j, s_j)\|_2 \le 2/M_0$.

Set $\widetilde{O}_p := \widetilde{G}_1^T \widetilde{G}_2^T \cdots \widetilde{G}_{p-1}^T \in O(p, \mathbb{Q})$. By telescoping and orthogonal invariance of the operator norm,
$$\|\widetilde{O}_p - O_p\|_{\mathrm{op}} \le \sum_{j=1}^{p-1} \|\widetilde{G}_j^T - G_j^T\|_{\mathrm{op}} \le \frac{2(p-1)}{M_0} \le \frac{3p}{M_0}.$$
Each $\widetilde{G}_j$ has denominator $M_0^2 + k_j^2 \le 2 M_0^2$, so the product of $p - 1$ matrices has common denominator at most $(2 M_0^2)^{p-1}$ and numerators bounded by the same quantity (since $\|\widetilde{O}_p\|_{\mathrm{op}} = 1 \implies |(\widetilde{O}_p)_{ab}| \le 1$), giving bit-length $O(p \log M_0)$. $\square$

Set $M_0 := 1000 m p^2$, and let $\widetilde{O}_p \in O(p, \mathbb{Q})$ be given by Lemma 2.1.

### 2.2 Explicit Construction of the QOBDD $G_p$

Let $\mathcal{H} := \mathbb{C}^{\mathbb{F}_q^2 \times \mathbb{F}_q}$ have dimension $W := q^3 = p^{54}$ with orthonormal basis $\{|x_1, x_2, y\rangle : x_1, x_2, y \in \mathbb{F}_q\}$. Let $S_{\mathrm{shear}}$ be the fixed permutation unitary on $\mathcal{H}$ given by $S_{\mathrm{shear}} |x_1, x_2, y\rangle = |x_1, x_2 + x_1, y\rangle$, and let $P_{\neq 0}$ be the orthogonal projection onto $\operatorname{span}\{|x_1, x_2, y\rangle : x_1 \neq 0\}$.

For each $x_1 \in \mathbb{F}_q^\times$ and $y \in \mathbb{F}_q$, $S_{\mathrm{shear}}$ partitions $\{(x_1, x_2, y) : x_2 \in \mathbb{F}_q\}$ into $q/p$ disjoint $p$-cycles $\{(x_1, x_2^{(0)} + j x_1, y) : j \in \{0, \dots, p-1\}\}$ (where $x_2^{(0)}$ is a fixed canonical representative of each coset of $\mathbb{F}_p \cdot x_1$ in $\mathbb{F}_q$). Define:
- $\mathcal{O}_p, \widetilde{\mathcal{O}}_p \in O(\mathcal{H})$ acting as $O_p$ and $\widetilde{O}_p$, respectively, on each $p$-cycle (ordered $j = 0, 1, \dots, p-1$) and as the identity on $\{x_1 = 0\}$;
- $E_1$ the computational-basis projection onto the accepting set $\mathcal{A} := \{(x_1, x_2^{(0)}, y) : x_1 \in \mathbb{F}_q^\times,\; x_2^{(0)} \text{ a coset rep.},\; y \in \mathbb{F}_q\}$ (the $j = 0$ coordinate of every $p$-cycle);
- $\Pi := \mathcal{O}_p^T E_1 \mathcal{O}_p = P_{\neq 0} \cdot \left(\frac{1}{p} \sum_{j=0}^{p-1} S_{\mathrm{shear}}^j\right)$ and $\widetilde{\Pi} := \widetilde{\mathcal{O}}_p^T E_1 \widetilde{\mathcal{O}}_p$.

Since $\widetilde{\mathcal{O}}_p$ is orthogonal, $\widetilde{\Pi}$ is an exact orthogonal projector satisfying
$$\|\widetilde{\Pi} - \Pi\|_{\mathrm{op}} = \|\widetilde{\mathcal{O}}_p^T E_1 \widetilde{\mathcal{O}}_p - \mathcal{O}_p^T E_1 \mathcal{O}_p\|_{\mathrm{op}} \le 2 \|\widetilde{\mathcal{O}}_p - \mathcal{O}_p\|_{\mathrm{op}} \le \frac{6p}{M_0} = \frac{6}{1000 m p} < \frac{1}{100 m p}.$$

Now define the leveled directed multigraph $G_p$ with $N(p) + 1$ levels (Levels $0, 1, \dots, N(p)$), using the natural variable order $\pi^* = (1, 2, \dots, N(p))$ (all $N_A$ Alice bits first, followed by Bob's blocks $W_1, W_2, \dots, W_m$ in sequence, with each $W_i$ ordered $A_i, Q_i^{\mathrm{add}}, N_i, \tilde{Z}_i, B_i$ and $N_i$ ordered $G_1, \dots, G_{L_{\mathrm{GL}}}$):

1. **Level $0$ (Start node):** One node $s$, labeled by Alice's first bit $z_1$. For $b \in \{0, 1\}$, $b$-edges leave $s$ to the $q^2$ nodes $(x, b \cdot Q_1(x))$ on Level $1$ ($x \in \mathbb{F}_q^2$), each with rational amplitude $1/q$.
2. **Alice Levels $1, \dots, N_A - 1$:** Each level $t - 1$ ($2 \le t \le N_A$) has $W = q^3$ interior nodes indexed by $\mathbb{F}_q^2 \times \mathbb{F}_q$, all labeled by $z_t$. The $0$-edges implement the identity permutation $|x, y\rangle \mapsto |x, y\rangle$; the $1$-edges implement the permutation $|x, y\rangle \mapsto |x, y + Q_t(x)\rangle$ (all amplitudes $1$).
3. **Bob Levels $N_A, \dots, N(p) - 1$:** For each variable $z_t$ in Bob's block $W_i$:
   - Let $U_{t, 0} := I$ and let $U_{t, 1}$ be the $0$-$1$ permutation unitary on $\mathcal{H}$ corresponding to bit $z_t$:
     - For bit $(j, \beta)$ of $A_i$: $|x_1, x_2, y\rangle \mapsto |x_1, x_2, (x_2 - \beta x_1) y\rangle$ if $x_2 \neq \beta x_1$, and identity if $x_2 = \beta x_1$.
     - For bit $(k, \ell, r)$ of $Q_i^{\mathrm{add}}$ (resp. $\tilde{Z}_i$): $|x, y\rangle \mapsto |x, y + 2^r \gamma_\ell x_1^{2a-k} x_2^k\rangle$ (resp. $-2^r \gamma_\ell x_1^{2a-k} x_2^k$).
     - For bit $r$ of $N_i$ (generator $G_r \in \mathrm{GL}_2(\mathbb{F}_q)$): $|x, y\rangle \mapsto |G_r x, y\rangle$.
     - For bit $(j, \beta)$ of $B_i$: $|x_1, x_2, y\rangle \mapsto |x_1, x_2, y / (x_2 - \beta x_1)\rangle$ if $x_2 \neq \beta x_1$, and identity if $x_2 = \beta x_1$.
   - Let $\ell_1 < \ell_2 < \dots < \ell_m = N(p)$ be the level indices immediately following the **last** bit of $B_1, B_2, \dots, B_m$, respectively. Since each $W_i$ has at least $D \ge 2$ bits, the first and last bits of each $W_i$ are distinct variables.
   - **Last bit of $B_i$ (Level $\ell_i - 1 \to \ell_i$):** For $b \in \{0, 1\}$, edges implement the orthogonal matrix $\widetilde{\mathcal{O}}_p U_{\ell_i, b}$. On Level $\ell_i$:
     - If $i < m$: nodes in $\mathcal{A}$ are designated **$1$-sinks** (no outgoing edges); nodes in $(\mathbb{F}_q^2 \times \mathbb{F}_q) \setminus \mathcal{A}$ are interior nodes labeled by variable $\ell_i + 1$ (first bit of $W_{i+1}$).
     - If $i = m$: nodes in $\mathcal{A}$ are **$1$-sinks**, and all remaining nodes on Level $N(p)$ are **$0$-sinks**.
   - **First bit of $W_i$ for $i \ge 2$ (Level $\ell_{i-1} \to \ell_{i-1} + 1$):** From the interior nodes $(\mathbb{F}_q^2 \times \mathbb{F}_q) \setminus \mathcal{A}$ on Level $\ell_{i-1}$, for $b \in \{0, 1\}$, edges implement the column-orthonormal matrix $U_{\ell_{i-1} + 1, b} \widetilde{\mathcal{O}}_p^T$ restricted to columns in $(\mathbb{F}_q^2 \times \mathbb{F}_q) \setminus \mathcal{A}$.
   - **All other bits of $W_i$:** All $W$ nodes on Level $t - 1$ are interior nodes labeled by $z_t$, and edges implement $U_{t, b}$.

**Verification of Sauerhoff–Sieling Axioms (Definitions 2.4, 2.8, 6.1):**
- *Acyclic, read-once, ordered:* Every edge goes from Level $t - 1$ to Level $t$, and every interior node on Level $t - 1$ is labeled by $z_t$. Thus every path tests variables strictly in order $\pi^* = (1, \dots, N(p))$, each at most once.
- *Unidirectional:* Every node $w$ on Level $t \ge 1$ receives edges only from interior nodes on Level $t - 1$, all of which carry the identical label $z_t$.
- *Well-formed `(W)`:* Two interior nodes on different levels have disjoint target levels, so their outgoing amplitude vectors have inner product $0$. At Level $0$, the unique start node $s$ has outgoing squared norm $q^2 (1/q)^2 = 1$ for both $b \in \{0, 1\}$. At every Level $t \in \{1, \dots, N(p) - 1\}$, all interior nodes share variable $z_{t+1}$, and for each $b \in \{0, 1\}$ their outgoing amplitude vectors are columns of an orthogonal matrix (either $U_{t+1, b}$, $\widetilde{\mathcal{O}}_p U_{t+1, b}$, or $U_{t+1, b} \widetilde{\mathcal{O}}_p^T$), hence orthonormal.
- *Size and short amplitudes:* $|G_p| = 1 + N(p) q^3$. Since $N(p) = \Theta(p^{52/3} \log p)$ and $q^3 = p^{54}$, we have $q^3 = O((N(p)/\log N(p))^{81/26}) = O(n^{81/26})$ and $|G_p| = O(n^{107/26}) = O(n^5) = \mathrm{poly}(n)$. Every transition amplitude is a rational number in $\mathbb{Q}$ of bit-length $O(p \log(m p^2)) = O(p \log p) = O(n^{3/52} \log n) = \mathrm{poly}(|G_p|)$ (short amplitudes, Def. 2.8).

### 2.3 Correctness and Error Analysis of $G_p$

For each $i \in \{1, \dots, m\}$, let $U_{W_i}$ be the product of the permutation unitaries for all bits of $W_i$ (i.e. $U_{W_i} = \Phi_{B_i}^{-1} \Psi_{-\tilde{Z}_i} \Gamma_{N_i} \Psi_{+Q_i^{\mathrm{add}}} \Phi_{A_i}$), let $V_i := U_{W_i} \cdots U_{W_1}$ (with $V_0 := I$), let $M_i := (N_i \cdots N_1)^{-1} \in \mathrm{GL}_2(\mathbb{F}_q)$ (with $M_0 := I$), and define the orthogonal projectors
$$P_i := V_i^\dagger \Pi V_i, \qquad \widetilde{P}_i := V_i^\dagger \widetilde{\Pi} V_i.$$
Also set $|\psi_X\rangle := \frac{1}{q} \sum_{x \in \mathbb{F}_q^2} |x, X(x)\rangle \in \mathcal{H}$ (the exact state on Level $N_A$).

**Lemma 2.2 (Exact State Evolution Outside the Bad Set).** *For every input $z \in \{0, 1\}^{N(p)}$ and every $i \in \{1, \dots, m\}$:*
1. *Writing $Q_i^{\mathrm{den}}(x) := \prod_{k=1}^i B_k(M_k^{-1} M_i x)$, we have $R_i = P_i^{\mathrm{num}} / Q_i^{\mathrm{den}}$ for a polynomial $P_i^{\mathrm{num}} \in \mathbb{F}_q[x_1, x_2]$ with $\deg(Q_i^{\mathrm{den}}) \le i D \le m D$ and $\deg(P_i^{\mathrm{num}}) \le 2a + i D \le 2a + m D$.*
2. *Define the bad set*
   $$\mathcal{B}_i := \left\{ x \in \mathbb{F}_q^2 : \exists k \in \{1, \dots, i\} \text{ with } A_k(M_{k-1}^{-1} M_i x) = 0 \text{ or } B_k(M_k^{-1} M_i x) = 0 \right\}.$$
   *Then $|\mathcal{B}_i| \le 2 i D q \le 2 m D q$, and for every $x \in \mathbb{F}_q^2 \setminus \mathcal{B}_i$,*
   $$V_i |M_i x, X(M_i x)\rangle = |x, R_i(x)\rangle.$$

*Proof.*
(1) Induction on $i$: for $i = 0$, $Q_0^{\mathrm{den}} = 1$ (degree $0$) and $P_0^{\mathrm{num}} = X$ (degree $\le 2a$). For $i \ge 1$, since $M_k^{-1} M_i = M_k^{-1} M_{i-1} N_i^{-1}$, we have $Q_i^{\mathrm{den}}(x) = B_i(x) Q_{i-1}^{\mathrm{den}}(N_i^{-1} x)$ of degree $\le D + (i-1)D = iD$, and
$$P_i^{\mathrm{num}}(x) = A_i(N_i^{-1} x) P_{i-1}^{\mathrm{num}}(N_i^{-1} x) + \bigl(Q_i^{\mathrm{add}}(N_i^{-1} x) - \tilde{Z}_i(x)\bigr) Q_{i-1}^{\mathrm{den}}(N_i^{-1} x),$$
whose degree is at most $\max(D + 2a + (i-1)D,\; 2a + (i-1)D) = 2a + iD$.

(2) Each $A_k$ and $B_k$ is a product of at most $D$ nonzero linear forms; composing with an invertible linear map yields at most $D$ nonzero linear forms, each vanishing on a line of $q$ points in $\mathbb{F}_q^2$. A union bound over $k = 1, \dots, i$ gives $|\mathcal{B}_i| \le 2 i D q$. The state identity follows by induction on $i$: for $x \notin \mathcal{B}_i$, set $x' := N_i^{-1} x = M_{i-1}^{-1} M_i x$. Then $x' \notin \mathcal{B}_{i-1}$, $A_i(x') \neq 0$, and $B_i(x) \neq 0$. By the induction hypothesis $V_{i-1}|M_i x, X(M_i x)\rangle = V_{i-1}|M_{i-1} x', X(M_{i-1} x')\rangle = |x', R_{i-1}(x')\rangle$. Since every active linear factor of $A_i$ is nonzero at $x'$, $\Phi_{A_i}$ multiplies the label by $A_i(x')$; $\Psi_{+Q_i^{\mathrm{add}}}$ adds $Q_i^{\mathrm{add}}(x')$; $\Gamma_{N_i}$ sends $x' \mapsto N_i x' = x$; $\Psi_{-\tilde{Z}_i}$ subtracts $\tilde{Z}_i(x)$; and since every active linear factor of $B_i$ is nonzero at $x$, $\Phi_{B_i}^{-1}$ divides the label by $B_i(x)$, yielding $|x, R_i(x)\rangle$. $\square$

**Lemma 2.3 (Per-Test Overlap Bounds).** *For every input $z \in \{0, 1\}^{N(p)}$ and every $i \in \{1, \dots, m\}$:*
1. *If $R_i(x_1, x_2 + x_1) \neq R_i(x_1, x_2)$ in $\mathbb{F}_q(x_1, x_2)$ (test $i$ is false), then*
   $$\langle \psi_X | \widetilde{P}_i | \psi_X \rangle \le \frac{1}{p} + \frac{7 m D}{q} + \frac{1}{100 m p}.$$
2. *If $R_i(x_1, x_2 + x_1) = R_i(x_1, x_2)$ in $\mathbb{F}_q(x_1, x_2)$ (test $i$ is true), then*
   $$\| (I - \widetilde{P}_i) |\psi_X\rangle \| \le \sqrt{\frac{2 m p D + 1}{q}} + \frac{1}{100 m p}.$$

*Proof.* Write $|\phi_i\rangle := V_i |\psi_X\rangle = \frac{1}{q} \sum_{x \in \mathbb{F}_q^2} |x, y_i(x)\rangle$, where by Lemma 2.2, $y_i(x) = R_i(x)$ for all $x \notin \mathcal{B}_i$.

(1) Suppose test $i$ is false. Let $\sigma$ be the automorphism of $\mathbb{F}_q(x_1, x_2)$ sending $(x_1, x_2) \mapsto (x_1, x_2 + x_1)$; in characteristic $p$, $\sigma^p = \mathrm{id}$. Since $p$ is prime, every $j \in \{1, \dots, p-1\}$ has a multiplicative inverse $k \bmod p$, so $\sigma^j(R_i) = R_i$ would imply $\sigma(R_i) = \sigma^{jk}(R_i) = R_i$, a contradiction. Thus for every $j \in \{1, \dots, p-1\}$, clearing denominators gives a nonzero polynomial
$$\Delta_{i, j}(x_1, x_2) := P_i^{\mathrm{num}}(x_1, x_2 + j x_1) Q_i^{\mathrm{den}}(x_1, x_2) - P_i^{\mathrm{num}}(x_1, x_2) Q_i^{\mathrm{den}}(x_1, x_2 + j x_1) \not\equiv 0$$
of total degree at most $\deg(P_i^{\mathrm{num}}) + \deg(Q_i^{\mathrm{den}}) \le 2a + 2 m D \le 3 m D$ (as $2a = 2p^3 < p^{14} = D$). By the bivariate Schwartz–Zippel lemma, $\Delta_{i, j}$ vanishes on at most $3 m D q$ points of $\mathbb{F}_q^2$. For each $j \in \{1, \dots, p-1\}$,
$$\langle \phi_i | P_{\neq 0} S_{\mathrm{shear}}^j | \phi_i \rangle = \frac{1}{q^2} \bigl|\{ x \in \mathbb{F}_q^2 : x_1 \neq 0 \text{ and } y_i(x_1, x_2 + j x_1) = y_i(x_1, x_2) \}\bigr|.$$
Any $x$ in this set either lies in $\mathcal{B}_i$ ($\le 2 m D q$ points), satisfies $(x_1, x_2 + j x_1) \in \mathcal{B}_i$ ($\le 2 m D q$ points), or satisfies $\Delta_{i, j}(x) = 0$ ($\le 3 m D q$ points), for a total of at most $7 m D q$ points. Including $j = 0$ (which contributes $\le 1/p$),
$$\langle \psi_X | P_i | \psi_X \rangle = \frac{1}{p} \sum_{j=0}^{p-1} \langle \phi_i | P_{\neq 0} S_{\mathrm{shear}}^j | \phi_i \rangle \le \frac{1}{p} + \frac{7 m D}{q}.$$
Finally, $|\langle \psi_X | (\widetilde{P}_i - P_i) | \psi_X \rangle| \le \|\widetilde{P}_i - P_i\|_{\mathrm{op}} = \|\widetilde{\Pi} - \Pi\|_{\mathrm{op}} < \frac{1}{100 m p}$.

(2) Suppose test $i$ is true. If $x \in \mathbb{F}_q^2$ has $x_1 \neq 0$ and its entire $p$-cycle $\{S_{\mathrm{shear}}^j x : j \in \mathbb{F}_p\}$ is disjoint from $\mathcal{B}_i$, then $y_i(S_{\mathrm{shear}}^j x) = R_i(S_{\mathrm{shear}}^j x) = R_i(x)$ is constant along the cycle, so the cycle's component of $|\phi_i\rangle$ lies entirely in $\operatorname{im}(\Pi)$. Thus $(I - \Pi)|\phi_i\rangle$ is supported only on $\{x_1 = 0\} \cup \bigcup_{j=0}^{p-1} S_{\mathrm{shear}}^{-j}(\mathcal{B}_i)$, which has at most $q + p |\mathcal{B}_i| \le (2 m p D + 1) q$ points. Therefore $\|(I - P_i)|\psi_X\rangle\|^2 = \|(I - \Pi)|\phi_i\rangle\|^2 \le \frac{2 m p D + 1}{q}$, and the triangle inequality with $\|\widetilde{P}_i - P_i\|_{\mathrm{op}} < \frac{1}{100 m p}$ yields (2). $\square$

**Lemma 2.4 (Sequential Halting & Telescoping Quantum Union Bound).** *For every prime $p \ge p_0 = 10^8 + 7$ and every input $z \in \{0, 1\}^{N(p)}$, the QOBDD $G_p$ satisfies:*
- *if $F_p(z) = 0$, then $p_{G_p, 1}(z) \le 0.19 < 1/3$;*
- *if $F_p(z) = 1$, then $p_{G_p, 1}(z) \ge 0.98 > 2/3$.*

*Proof.* By induction on $i = 1, \dots, m$, following the exact Definition 2.5 semantics of $G_p$:
- No sinks appear before Level $\ell_1$, so the state arriving at Level $\ell_1$ is $|\alpha_1\rangle = \widetilde{\mathcal{O}}_p V_1 |\psi_X\rangle$.
- After the halting projection $(E_1, I - E_1)$ at Level $\ell_{i-1}$ ($i \ge 2$), the continuing unnormalized state is $(I - E_1) |\alpha_{i-1}\rangle$. Applying $\widetilde{\mathcal{O}}_p^T$ (folded into the first bit of $W_i$), then $U_{W_i}$, then $\widetilde{\mathcal{O}}_p$ (folded into the last bit of $B_i$) produces the state arriving at Level $\ell_i$:
  $$|\alpha_i\rangle = \widetilde{\mathcal{O}}_p U_{W_i} \widetilde{\mathcal{O}}_p^T (I - E_1) |\alpha_{i-1}\rangle = \widetilde{\mathcal{O}}_p U_{W_i} (I - \widetilde{\Pi}) \widetilde{\mathcal{O}}_p^T |\alpha_{i-1}\rangle.$$
  By induction, $|\alpha_i\rangle = \widetilde{\mathcal{O}}_p V_i Q_{i-1} \cdots Q_1 |\psi_X\rangle$, where $Q_k := I - \widetilde{P}_k$.
- At Level $\ell_m = N(p)$, all surviving amplitude in $(I - E_1)|\alpha_m\rangle$ lands on $0$-sinks. Since every transition is unitary/isometric on interior nodes, $p_{G_p, 0}(z) + p_{G_p, 1}(z) = 1$, and
  $$p_{G_p, 0}(z) = \| (I - E_1) |\alpha_m\rangle \|^2 = \| Q_m Q_{m-1} \cdots Q_1 |\psi_X\rangle \|^2.$$

For any $r \in \{1, \dots, m\}$, telescoping gives the exact operator identity
$$I - Q_r \cdots Q_1 = \sum_{k=1}^{r} Q_r \cdots Q_{k+1} (I - Q_k) = \sum_{k=1}^{r} Q_r \cdots Q_{k+1} \widetilde{P}_k.$$
Since each $Q_j$ is an orthogonal projector, $\|Q_j\|_{\mathrm{op}} \le 1$, so by the triangle inequality,
$$\bigl\| |\psi_X\rangle - Q_r \cdots Q_1 |\psi_X\rangle \bigr\| \le \sum_{k=1}^{r} \| \widetilde{P}_k |\psi_X\rangle \| = \sum_{k=1}^{r} \sqrt{\langle \psi_X | \widetilde{P}_k | \psi_X \rangle}.$$
For $p \ge 10^8 + 7$, we have $m = \lfloor p^{1/3} \rfloor \ge 464$, $200 m^2 \le 200 p^{2/3} < p$, so by Lemma 2.3:
- Every false test $k$ satisfies $\langle \psi_X | \widetilde{P}_k | \psi_X \rangle \le \frac{1}{p} + \frac{7 p^{43/3}}{p^{18}} + \frac{1}{100 m p} < \frac{2}{p} \le \frac{1}{100 m^2}$, hence $\|\widetilde{P}_k |\psi_X\rangle\| \le \frac{1}{10 m}$.
- Every true test $k$ satisfies $\|Q_k |\psi_X\rangle\| \le \sqrt{\frac{2 p^{46/3} + 1}{p^{18}}} + \frac{1}{100 m p} < 0.01$.

Now consider the two cases:
- **If $F_p(z) = 0$:** All $m$ tests are false, so $\||\psi_X\rangle - Q_m \cdots Q_1 |\psi_X\rangle\| \le m \cdot \frac{1}{10 m} = \frac{1}{10}$. Thus $\|Q_m \cdots Q_1 |\psi_X\rangle\| \ge \frac{9}{10}$, giving $p_{G_p, 0}(z) \ge 0.81$ and $p_{G_p, 1}(z) \le 0.19 < 1/3$.
- **If $F_p(z) = 1$:** Let $i^* := \min\{i \in \{1, \dots, m\} : \text{test } i \text{ is true}\}$. Then tests $1, \dots, i^* - 1$ are all false, and test $i^*$ is true. Since $\|Q_k\|_{\mathrm{op}} \le 1$,
  $$\sqrt{p_{G_p, 0}(z)} = \| Q_m \cdots Q_1 |\psi_X\rangle \| \le \| Q_{i^*} Q_{i^*-1} \cdots Q_1 |\psi_X\rangle \|$$
  $$\le \| Q_{i^*} |\psi_X\rangle \| + \| Q_{i^*} (Q_{i^*-1} \cdots Q_1 |\psi_X\rangle - |\psi_X\rangle) \| < 0.01 + \frac{i^* - 1}{10 m} < 0.11,$$
  so $p_{G_p, 0}(z) < 0.0121$ and $p_{G_p, 1}(z) > 0.9879 > 2/3$. $\square$

For $n < N(p_0)$, $f_n \equiv 0$ is computed with zero error by the trivial $1$-node constant-$0$ QOBDD. For $n \ge N(p_0)$, $G_{p(n)}$ computes $f_n$ (ignoring the padding bits) with size $O(n^{107/26}) = O(n^5)$, proving Part 1 of Theorem 1.

---

## 3. Exponential Lower Bound for Arbitrary-Order Randomized OBDDs ($f \notin \mathrm{BPP\text{-}OBDD}$)

Fix any constant $\varepsilon \in (0, 1/2)$ and set $\delta_0 := 1 - 2\varepsilon > 0$. We prove that for every sufficiently large prime $p \ge p_0(\varepsilon)$ and every $n$ with $p(n) = p$, every randomized OBDD computing $f_n$ with two-sided error at most $\varepsilon$ under **any** variable ordering $\pi \in S_n$ has size $S = 2^{\Omega_\varepsilon(p^{1/3})} = 2^{\Omega_\varepsilon((n/\log n)^{1/52})}$.

### 3.1 From an Arbitrary-Order Randomized OBDD to a 2-Round Protocol

Let $\mathcal{Y} := (\mathbb{F}_q \times \mathbb{F}_q^\times) \times S^a \times S_{2a}$, equipped with the uniform probability measure $\mu := \mathrm{Unif}(\mathcal{Y})$ (which has full support on $\mathcal{Y}$). Each element $y = ((s, \lambda), \alpha, Z) \in \mathcal{Y}$ specifies:
- the affine line $g(z) = (z, \lambda + s z)$ in $\mathbb{F}_q^2$, with matrix $M_g := \begin{pmatrix} 0 & 1 \\ \lambda & s \end{pmatrix} \in \mathrm{GL}_2(\mathbb{F}_q)$ ($\det M_g = -\lambda \neq 0$),
- the monic degree-$a$ polynomial $L_\alpha(z) := \prod_{j=1}^a (z - \alpha_j)$ and its homogenization $\tilde{L}_\alpha(x_1, x_2) = x_1^a L_\alpha(x_2/x_1)$,
- the univariate polynomial $Z(z)$ of degree $\le 2a$ and its homogenization $\tilde{Z}(x_1, x_2) = x_1^{2a} Z(x_2/x_1) \in S_{2a}$.

Given a list $Y = (y_1, \dots, y_m) \in \mathcal{Y}^m$ with $y_i = ((s_i, \lambda_i), \alpha_i, Z_i)$ and $M_i := M_{g_i}$, define Bob's local encoding $\mathrm{Enc}_B(Y) \in \{0, 1\}^{N_B}$ by setting:
- $N_1 := M_1^{-1}$, $\tilde{Z}_1(x) := x_1^{2a} Z_1(x_2/x_1)$, $B_1 := \tilde{L}_{\alpha_1}$ (via Lemma 1.1 and one-hot encoding of $\alpha_1$);
- for $i = 2, \dots, m$: $A_i := \tilde{L}_{\alpha_{i-1}}$, $Q_i^{\mathrm{add}} := \tilde{Z}_{i-1}$, $N_i := M_i^{-1} M_{i-1}$, $\tilde{Z}_i(x) := x_1^{2a} Z_i(x_2/x_1)$, $B_i := \tilde{L}_{\alpha_i}$.

**Telescoping check:** For any $X \in S_{2a}$ and $Y \in \mathcal{Y}^m$, induction on $i = 1, \dots, m$ yields
$$R_i(x_1, x_2) = \frac{X(M_i x) - \tilde{Z}_i(x)}{\tilde{L}_{\alpha_i}(x)} = x_1^a \, \frac{X_{g_i}(x_2/x_1) - Z_i(x_2/x_1)}{L_{\alpha_i}(x_2/x_1)} = x_1^a H_i(x_2 / x_1),$$
where $X_{g_i}(z) := X(z, \lambda_i + s_i z)$ and $H_i(z) := (X_{g_i}(z) - Z_i(z)) / L_{\alpha_i}(z)$. Since $x_1$ is invariant under $(x_1, x_2) \mapsto (x_1, x_2 + x_1)$, we have $R_i(x_1, x_2 + x_1) = R_i(x_1, x_2)$ in $\mathbb{F}_q(x_1, x_2)$ **if and only if** $H_i(z + 1) = H_i(z)$ in $\mathbb{F}_q(z)$.

Define the **planted** test distribution $K_X$ on $\mathcal{Y}$ (for fixed $X \in S_{2a}$) by drawing $(s, \lambda) \sim \mathrm{Unif}(\mathbb{F}_q \times \mathbb{F}_q^\times)$, $\alpha \sim \mathrm{Unif}(S^a)$, and $B \sim \mathrm{Unif}(S_{p^2})$ independently, and setting
$$Z := X_g + L_\alpha \cdot (B \circ \pi), \qquad \pi(z) := z^p - z.$$
Since $\deg(L_\alpha) = a = p^3$ and $\deg(B \circ \pi) \le p \cdot p^2 = p^3 = a$, we have $\deg Z \le 2a$, so $((s, \lambda), \alpha, Z) \in \mathcal{Y}$. Moreover, $\pi(z + 1) = (z+1)^p - (z+1) = z^p - z = \pi(z)$ in characteristic $p$, so $H(z) = -B(\pi(z))$ always has period $1$. Conversely, for a reference test $y \sim \mu$: fixing any $g, \alpha$, there exists $z_0 \in \mathbb{F}_q$ with $L_\alpha(z_0) L_\alpha(z_0 + 1) \neq 0$ (since $q > 2a$); as $Z \sim \mathrm{Unif}(S_{2a})$ and $2a \ge 2$, the pair $(Z(z_0), Z(z_0 + 1))$ is uniform in $\mathbb{F}_q^2$, so $\Pr[H(z_0 + 1) = H(z_0)] = 1/q$. Thus:
- A **planted list** (replacing one uniformly random entry of $Y \sim \mu^{\otimes m}$ with a draw from $K_X$) satisfies $F_p = 1$ with probability $1$.
- A **reference list** $Y \sim \mu^{\otimes m}$ satisfies $F_p = 1$ with probability at most $m / q$.

**Lemma 3.1 (All-Order `POBDD` to 2-Round Protocol Reduction).** *Let $G$ be any randomized $\pi$-OBDD of size $S = |G|$ computing $f_n$ with two-sided error at most $\varepsilon$ under an arbitrary variable ordering $\pi \in S_n$. Then there exists a subset $I^* \subseteq \{1, \dots, N_A\}$ of size $|I^*| = T$ and a $2$-round interactive randomized communication protocol $\Pi$ between Alice (holding $b \in \{0, 1\}^{I^*}$, encoding $X = \Phi(b) := \sum_{t \in I^*} b_t Q_t \in S_{2a}$) and Bob (holding $Y \in \mathcal{Y}^m$) such that:*
1. *$\Pi$ communicates at most $c := 2 \lceil \log_2(S + 2) \rceil$ bits in total, and*
2. *for every $(b, Y) \in \{0, 1\}^{I^*} \times \mathcal{Y}^m$, $\Pi(b, Y)$ outputs $F_p(b_{\mathrm{pad}}, \mathrm{Enc}_B(Y))$ with error at most $\varepsilon + \delta_0 / 10$, where $b_{\mathrm{pad}} \in \{0, 1\}^{N_A}$ sets all Alice coordinates outside $I^*$ to $0$.*

*Proof.* In the permutation $\pi$ of $\{1, \dots, n\}$, the $N_B$ Bob-variable positions partition the $N_A = (N_B + 1) T$ Alice-variable positions into $L = N_B + 1$ maximal contiguous intervals containing no Bob variables. By the pigeonhole principle, at least one such Bob-free interval contains at least $T$ Alice variables; choose $I^*$ to be any $T$-element subset of those Alice variables. Fix all Alice bits outside $I^*$ and all $n - N(p)$ padding bits to $0$.

Let $J_{\mathrm{mid}} := [\min_\pi I^*, \max_\pi I^*]$ be the entire contiguous interval in $\pi$ spanned by $I^*$ (which contains no Bob variables; any non-$I^*$ Alice or padding bits inside $J_{\mathrm{mid}}$ are fixed to $0$ and known to Alice). Partition the variable-labeled nodes of $G$ into $V_{\mathrm{pre}}$, $V_{\mathrm{mid}}$, and $V_{\mathrm{post}}$ according to whether their variables lie strictly before $J_{\mathrm{mid}}$, inside $J_{\mathrm{mid}}$, or strictly after $J_{\mathrm{mid}}$ in $\pi$, respectively. Because $G$ is a $\pi$-OBDD, no directed path in $G$ can pass from $V_{\mathrm{mid}}$ back to $V_{\mathrm{pre}}$, or from $V_{\mathrm{post}}$ back to $V_{\mathrm{pre}} \cup V_{\mathrm{mid}}$. For each fixed input $z \in \{0, 1\}^n$, the probability $p_{G, f_n(z)}(z, T_0)$ of reaching a correct sink within $T_0$ steps increases monotonically to $p_{G, f_n(z)}(z) \ge 1 - \varepsilon$ as $T_0 \to \infty$; since $\{0, 1\}^n$ is finite, there exists a finite step bound $T_0$ such that $p_{G, f_n(z)}(z, T_0) \ge 1 - \varepsilon - \delta_0 / 10$ for every $z \in \{0, 1\}^n$. Now define $\Pi$ (mapping any $?$-sink to `halt-0` and giving each of the three phases its own independent $T_0$-step budget):
- **Round 1 (Bob $\to$ Alice):** Starting at $s$, Bob simulates $G$ using $\mathrm{Enc}_B(Y)$ (and fixed $0$s for non-$I^*$ Alice bits and padding bits) and his local randomness for up to $T_0$ steps, stopping if he reaches a sink (sending a $2$-state flag `halt-0`/`halt-1`), runs out of $T_0$ steps (sending `halt-0`), or first hits a node $u \in V_{\mathrm{mid}} \cup V_{\mathrm{post}}$ (sending the index of $u$). Message length: $\lceil \log_2(|V_{\mathrm{mid}} \cup V_{\mathrm{post}}| + 2) \rceil \le \lceil \log_2(S + 2) \rceil$ bits.
- **Round 2 (Alice $\to$ Bob):** If Bob did not halt: if $u \in V_{\mathrm{post}}$, Alice simply echoes $u$ back to Bob; if $u \in V_{\mathrm{mid}}$, Alice simulates $G$ from $u$ using $b \in \{0, 1\}^{I^*}$ (and fixed $0$s for any non-$I^*$ Alice or padding bits in $J_{\mathrm{mid}}$) for up to $T_0$ steps, stopping if she hits a sink, exhausts $T_0$ steps, or first hits a node $v \in V_{\mathrm{post}}$, and sends the outcome (`halt-0`/`halt-1`) or index of $v$ to Bob ($\le \lceil \log_2(S + 2) \rceil$ bits).
- **Output (Bob):** If not yet halted, Bob simulates $G$ from $v \in V_{\mathrm{post}}$ using $\mathrm{Enc}_B(Y)$ (and fixed $0$s for non-$I^*$ Alice/padding bits) for up to $T_0$ steps, outputting the reached sink label (or $0$ if unhalted / $?$-sink).

The total communication is at most $2 \lceil \log_2(S + 2) \rceil$ bits, and every execution path of $G$ that reaches a correct sink within $T_0$ total steps is simulated faithfully across the three phases (since each phase spends at most $T_0$ steps), yielding $\Pr[\Pi = f_n(z)] \ge p_{G, f_n(z)}(z, T_0) \ge 1 - \varepsilon - \delta_0 / 10$. $\square$

### 3.2 Elementary Vieta Subspace-Avoidance Lemma

Let $M_a := \{z^a + \sum_{j=0}^{a-1} c_j z^j : c_j \in \mathbb{F}_q\} \cong \mathbb{F}_q^a$ denote the $a$-dimensional affine space of monic degree-$a$ polynomials over $\mathbb{F}_q$.

**Lemma 3.2 (Elementary Vieta Subspace-Avoidance).** *For every finite nonempty subset $S \subseteq \mathbb{F}_q$, every $a \ge 0$, every $0 \le r \le a$, and every affine subspace $V \subseteq M_a$ of codimension $r$ (i.e., $\dim V = a - r$),*
$$\Bigl|\bigl\{\alpha = (\alpha_1, \dots, \alpha_a) \in S^a : L_\alpha \in V\bigr\}\Bigr| \le \binom{a}{r} a^r |S|^{a - r}, \qquad L_\alpha(z) := \prod_{i=1}^{a} (z - \alpha_i).$$
*In particular, for any linear subspace $W \subseteq S_a$ of codimension $r \ge 1$ in the $(a+1)$-dimensional space $S_a$,*
$$\Pr_{\alpha \sim \mathrm{Unif}(S^a)}\bigl[L_\alpha \in W\bigr] \le \left(\frac{a^2}{|S|}\right)^r.$$

*Proof.* We prove the first inequality by induction on $a \ge 0$.
- If $V = \emptyset$, the count is $0$. Assume $V \neq \emptyset$.
- If $r = 0$, then $V = M_a$ and the count is $|S|^a = \binom{a}{0} a^0 |S|^a$ (with $0^0 := 1$).
- If $r = a$, then $V = \{L_0\}$ is a singleton. By unique factorization in $\mathbb{F}_q[z]$, at most $a! \le a^a = \binom{a}{a} a^a |S|^0$ tuples $\alpha \in S^a$ satisfy $\prod_{i=1}^a (z - \alpha_i) = L_0$.
- Now suppose $a \ge 2$ and $1 \le r \le a - 1$. Fix any $L_0 \in V$. Since $\deg L_0 = a$, $L_0$ has at most $a$ distinct roots in $S$. For each $c \in S$, let $H_c := \{L \in M_a : L(c) = 0\}$ (an affine hyperplane of $M_a$) and let $\psi_c : M_{a-1} \to H_c$ be the affine bijection $\psi_c(P)(z) := (z - c) P(z)$. Then $\alpha = (\alpha', c) \in S^{a-1} \times \{c\}$ satisfies $L_\alpha \in V$ iff $L_{\alpha'} \in V_c := \psi_c^{-1}(V \cap H_c)$.
  - **Case 1 ($V \subseteq H_c$):** Then $L_0(c) = 0$, which occurs for **at most $a$** values of $c \in S$. Moreover, $V \cap H_c = V$ has dimension $a - r$ inside the $(a - 1)$-dimensional affine space $H_c$, so $V_c$ has codimension $(a - 1) - (a - r) = r - 1$ in $M_{a-1}$. By the induction hypothesis, each such $c$ contributes at most $\binom{a-1}{r-1} (a-1)^{r-1} |S|^{a-r}$ tuples.
  - **Case 2 ($V \not\subseteq H_c$):** Then either $V \cap H_c = \emptyset$ (contributing $0$) or $V \cap H_c$ has dimension $(a - r) - 1 = (a - 1) - r$ in $H_c$, so $V_c$ has codimension $r$ in $M_{a-1}$. By the induction hypothesis, each such $c$ contributes at most $\binom{a-1}{r} (a-1)^r |S|^{a-1-r}$ tuples.
  Summing over all $c \in S$ (at most $a$ in Case 1 and at most $|S|$ in Case 2) and using $(a-1)^{r-1} \le a^{r-1}$, $(a-1)^r \le a^r$,
  $$\text{Count} \le a \binom{a-1}{r-1} (a-1)^{r-1} |S|^{a-r} + |S| \binom{a-1}{r} (a-1)^r |S|^{a-1-r} \le \left(\binom{a-1}{r-1} + \binom{a-1}{r}\right) a^r |S|^{a-r} = \binom{a}{r} a^r |S|^{a-r}.$$

For the second inequality, let $W \subseteq S_a$ be a linear subspace of codimension $r$ ($\dim W = a + 1 - r$). If $W \cap M_a = \emptyset$ (including $r = a + 1$, where $W = \{0\}$), then $\Pr[L_\alpha \in W] = 0$. Otherwise $W \not\subseteq \{L \in S_a : \operatorname{coeff}_{z^a}(L) = 0\}$, so $V := W \cap M_a$ is an affine subspace of $M_a$ of dimension $\dim W - 1 = a - r$ (codimension $r$ in $M_a$, with $r \le a$). Dividing the first bound by $|S|^a$ and using $\binom{a}{r} \le a^r$ gives $\Pr[L_\alpha \in W] \le (a^2/|S|)^r$. $\square$

### 3.3 From One Test to a List of $m$ Tests

The following general interactive list-hiding lemma is adapted directly from `hexagon:2612.00289v1`, Lemma 3; we include the complete self-contained proof.

**Lemma 3.3 (From One Test to a List).** *Let $\mathcal{X}, \mathcal{Y}$ be finite alphabets, let $B$ be a random variable on $\mathcal{X}$ with arbitrary distribution, and let $\mu$ be a full-support distribution on $\mathcal{Y}$. Let $Y = (Y_1, \dots, Y_m) \sim \mu^{\otimes m}$ be independent of $B$, and let $Y^{\mathrm{pl}}$ be obtained by replacing $Y_I$ (for $I \sim \mathrm{Unif}(\{1, \dots, m\})$) with a fresh draw from a kernel $K_B$ on $\mathcal{Y}$. Suppose that for every deterministic $(c + 1)$-bit encoding $M : \mathcal{X} \to \{0, 1\}^{c+1}$,*
$$\mathrm{TV}\bigl((M(B), K_B),\; (M(B), \mu)\bigr) \le \varepsilon_1.$$
*Then for every $c$-bit interactive randomized protocol (with public/private coins) between Alice (holding $B$) and Bob (holding $Y$), planting changes the distribution of the output bit by at most $\frac{\varepsilon_1}{\ln 2} + \frac{c + 1}{m}$ in total variation.*

*Proof.* By convexity of total variation, fix the random coins so the protocol is deterministic, and append its $1$-bit output to the $c$-bit transcript to obtain $T = T(B, Y) \in \{0, 1\}^{c+1}$. All expectations below are taken under the reference law $(B, Y) \sim \mathrm{Law}(B) \otimes \mu^{\otimes m}$. Each leaf $t \in \{0, 1\}^{c+1}$ corresponds to a combinatorial rectangle $A_t \times B_t \subseteq \mathcal{X} \times \mathcal{Y}^m$. For every $t$ with $\Pr[B \in A_t] > 0$, define the mixture $P_t(y) := \mathbb{E}[K_B(y) \mid B \in A_t]$, the shortfall $d_t(y) := (1 - P_t(y)/\mu(y))_+ \in [0, 1]$, and $a_t := \mathbb{E}_{y \sim \mu}[d_t(y)] = \mathrm{TV}(P_t, \mu)$.

For each fixed list $y \in \mathcal{Y}^m$, the map $b \mapsto T(b, y)$ is a deterministic $(c+1)$-bit encoding $M_y$ of $B$ whose nonempty fibers are $\{A_t : y \in B_t\}$, so $\mathbb{E}_B[a_{T(B, y)}] = \mathrm{TV}((M_y(B), K_B), (M_y(B), \mu)) \le \varepsilon_1$. Averaging over $y \sim \mu^{\otimes m}$ yields $\mathbb{E}[a_T] \le \varepsilon_1$.

For any $(b, y) \in \mathcal{X} \times \mathcal{Y}^m$, the planted-to-reference likelihood ratio is $\frac{1}{m} \sum_{i=1}^m K_b(y_i)/\mu(y_i)$. Summing over $b \in A_t$ for any $(t, y)$ with $y \in B_t$ and $\Pr[B \in A_t] > 0$ gives
$$\frac{\Pr_{\mathrm{pl}}[T = t, Y = y]}{\Pr_{\mathrm{ref}}[T = t, Y = y]} = \frac{1}{m} \sum_{i=1}^{m} \frac{P_t(y_i)}{\mu(y_i)}.$$
By data processing and the subadditivity of $(\cdot)_+$,
$$\mathrm{TV}(\mathrm{out}_{\mathrm{pl}}, \mathrm{out}_{\mathrm{ref}}) \le \mathrm{TV}\bigl((T, Y)_{\mathrm{pl}}, (T, Y)_{\mathrm{ref}}\bigr) = \mathbb{E}\!\left[\left(1 - \frac{1}{m}\sum_{i=1}^m \frac{P_T(Y_i)}{\mu(Y_i)}\right)_+\right] \le \mathbb{E}\!\left[\frac{1}{m}\sum_{i=1}^m d_T(Y_i)\right].$$
For any fixed $t$, using independence of $Y_1, \dots, Y_m \sim \mu$ and the elementary inequality $2^u \le 1 + u$ on $[0, 1]$, we have $\mathbb{E}_Y[2^{\sum_{i=1}^m d_t(Y_i)}] = \prod_{i=1}^m \mathbb{E}_{Y_i}[2^{d_t(Y_i)}] \le (1 + a_t)^m \le e^{m a_t}$. Summing over all at most $2^{c+1}$ nonempty leaves $t$ gives
$$\mathbb{E}\!\left[2^{\sum_{i=1}^m d_T(Y_i)} e^{-m a_T}\right] \le \sum_{t} \mathbb{E}_Y\!\left[2^{\sum_{i=1}^m d_t(Y_i)} e^{-m a_t}\right] \le 2^{c+1}.$$
Applying $\log_2$ and Jensen's inequality (concavity of $\log_2$) yields $\mathbb{E}[\sum_{i=1}^m d_T(Y_i) - \frac{m a_T}{\ln 2}] \le c + 1$; dividing by $m$ and substituting $\mathbb{E}[a_T] \le \varepsilon_1$ completes the proof. $\square$

### 3.4 One-Test Indistinguishability Under the High-Min-Entropy Law $\mu_{I^*}$

We now establish the one-test hypothesis of Lemma 3.3 for $B \sim \mathrm{Unif}(\{0, 1\}^{I^*})$ and $X = \Phi(B) \sim \mu_{I^*}$.

**Lemma 3.4 (One-Test Bound for $L_\alpha$ and $\mu_{I^*}$).** *Fix any $\theta \in (0, 1/100]$, and let $C$ be the largest even integer at most $\theta p$. Set $s_0 := \lceil \log_2(1/\theta) \rceil$. Then for all sufficiently large primes $p$ (depending only on $\theta$), every deterministic $(c + 1)$-bit encoding $M : \{0, 1\}^{I^*} \to \{0, 1\}^{c+1}$ with $c + 1 + \Delta + s_0 \le C / 2$ satisfies*
$$\mathrm{TV}\bigl((M(B), K_{\Phi(B)}),\; (M(B), \mu)\bigr) \le 5 \theta.$$

*Proof.* We proceed in six self-contained steps.

**Step 1: Reduction from $M(B)$ to a deterministic encoding of $X \sim \mu_{I^*}$, and layer-cake decomposition.**
Since $K_{\Phi(B)}$ depends on $B$ only through $X = \Phi(B)$, let $p_m(x) := \Pr[M(B) = m \mid \Phi(B) = x]$ for each $x \in S_{2a}$ and $m \in \{0, 1\}^{c+1}$. Drawing independent $U_x \sim \mathrm{Unif}[0, 1]$ ($x \in S_{2a}$) and partitioning $[0, 1]$ into intervals of lengths $p_m(x)$ defines a random deterministic $(c+1)$-bit encoding $M_U : S_{2a} \to \{0, 1\}^{c+1}$ whose joint law with $K_X$ (resp. $\mu$) averaged over $U$ equals the joint law of $(M(B), K_{\Phi(B)})$ (resp. $(M(B), \mu)$). By convexity of total variation, it suffices to prove the $5\theta$ bound for an arbitrary **deterministic** $(c+1)$-bit encoding $M : S_{2a} \to \{0, 1\}^{c+1}$ of $X \sim \mu_{I^*}$.

By Lemma 1.2, $d\mu_{I^*} / dU \le 2^\Delta$ pointwise, where $U := \mathrm{Unif}(S_{2a})$. For $t \in [0, 1]$, define the superlevel set $A_t := \{x \in S_{2a} : \mu_{I^*}(x) \ge t \cdot 2^\Delta / |S_{2a}|\}$. By the exact layer-cake identity,
$$\mu_{I^*}(x) = \int_0^1 \frac{2^\Delta}{|S_{2a}|} \mathbf{1}_{A_t}(x)\, dt = \int_0^1 \lambda(dt) \, \mathrm{Unif}(A_t)(x), \qquad \lambda(dt) := 2^\Delta U(A_t)\, dt.$$
Here $\lambda$ is a probability measure on $[0, 1]$, and the set of small slices $\mathcal{T}_{\mathrm{small}} := \{t \in [0, 1] : U(A_t) < 2^{-\Delta - s_0}\}$ has measure $\lambda(\mathcal{T}_{\mathrm{small}}) \le 2^\Delta \cdot 2^{-\Delta - s_0} = 2^{-s_0} \le \theta$. By convexity of total variation, it suffices to prove that for every $t \notin \mathcal{T}_{\mathrm{small}}$ (so $U(A_t) \ge 2^{-\Delta - s_0}$), under $X \sim \mathrm{Unif}(A_t)$,
$$\mathrm{TV}\bigl((M(X), K_X),\; (M(X), \mu)\bigr) \le 4\theta.$$

**Step 2: Two maximal-restriction residue partitions.**
Fix $A := A_t \subseteq S_{2a}$ with $U(A) \ge 2^{-\Delta - s_0}$. A *divisor* $D$ is a nonzero homogeneous binary form up to scaling; fixing $X \in S_{2a}$ modulo a divisor $D$ of degree $d_D \le 2a$ fixes a coset of $D S_{2a - d_D}$ (a *residue fiber* fixing $d_D$ field coordinates). By Chinese Remainder Theorem / polynomial interpolation on $\mathbb{P}^1(\mathbb{F}_q)$, residues modulo pairwise coprime divisors whose degrees sum to at most $2a + 1$ are independent and uniform under $U$.

Given any residue fiber with uniform law $P$, any subset $E$ of that fiber, and parameters $\alpha > 1$, $\eta \in (0, 1)$, the maximal-restriction partition (Göös–Pitassi–Watson 2017, Lemma 5) repeatedly picks a subfiber $H$ (fixing $d_H \ge 0$ additional coordinates, allowing $d_H = 0$) maximizing $P(E \mid H) / \alpha^{d_H}$ while $P(E) \ge \eta$, outputs the piece $E \cap H$, removes it from $E$, and repeats. Because $H = \emptyset$ achieves $P(E) \ge \eta$ while $P(E \mid H) \le 1$, each extracted piece satisfies $d_H \le \log_\alpha(1/\eta)$, $P(E \mid H) \ge \eta$ (so its uniform law $\nu_H$ satisfies $d\nu_H / dP(\cdot \mid H) \le \eta^{-1}$), and for every further extension $J \subseteq H$ adding $s \ge 0$ coordinates, optimality of $H$ gives $\nu_H(J) = P(J \mid H) \frac{P(E \mid J)}{P(E \mid H)} \le \alpha^s P(J \mid H)$. When the loop terminates, the discarded remainder has $P$-mass $< \eta$.

1. *First partition:* Apply this procedure inside $S_{2a}$ (with $P = U$, $\alpha = 2$, $\eta = 2^{-C}$) to each message class $E_m := \{x \in A : M(x) = m\}$ ($m \in \{0, 1\}^{c+1}$). The total discarded $U$-mass across all $\le 2^{c+1}$ classes is at most $2^{c+1 - C}$; dividing by $U(A) \ge 2^{-\Delta - s_0}$ shows that the discarded $\mathrm{Unif}(A)$-mass is at most $2^{c + 1 + \Delta + s_0 - C} \le 2^{-C/2}$. Fix a surviving first piece; it lies in a single message class $m$ and on a fiber $P_0$ fixing $X \bmod D$ of degree $t_D := \deg D \le C$. Its uniform law $\nu$ satisfies $d\nu / dP_0 \le 2^C$ and $\nu(J) \le 2^s P_0(J)$ for every extension $J$ adding $s$ coordinates.
2. *Second partition:* Apply the procedure again to this first piece inside $P_0$ with $\alpha = 2^{1/p^2}$ and $\eta = 2^{-2C}$. The discarded $P_0$-mass is $\le 2^{-2C}$, so its $\nu$-mass is $\le 2^C \cdot 2^{-2C} = 2^{-C}$. Each second piece fixes a multiple $H$ of $D$ of degree at most $h := C + 2 C p^2 \le 2 \theta p^3 + C$, and its uniform law $\mu_H$ satisfies
   $$\mu_H(J) \le \alpha^{2pC} P_0(J \mid H) \le K_{\mathrm{part}} P_0(J \mid H), \qquad K_{\mathrm{part}} := 2^{2C/p} \le 2^{2\theta} \le 1 + 3\theta,$$
   whenever $J \subseteq H$ adds at most $2 p C$ coordinates beyond $H$.

**Step 3: Cycle completion and the Frobenius-symmetric overlap bound.**
Both partitions are fixed before drawing $g(z) = (z, \lambda + s z)$ with uniform $(s, \lambda) \in \mathbb{F}_q \times \mathbb{F}_q^\times$. Expressing forms in the coordinates of $X_g(z) = X(z, \lambda + s z)$, a direction $(1, u)$ ($u \in \overline{\mathbb{F}_q}$) maps to $z = \lambda / (u - s)$ when $u \neq s$, while $(0, 1)$ maps to $z = 0$ and $(1, s)$ maps to $\infty$. Discard a second piece with divisor $H$ if:
- any root of $H$ over $\overline{\mathbb{F}_q}$ hits the pole $s$ (probability $\le h / q$), or
- two distinct roots of $H_g$ land on the same $\mathbb{F}_p$-cycle, i.e. differ by an element of $\mathbb{F}_p^\times$ (for any fixed pair of distinct roots avoiding $s$, varying $\lambda \in \mathbb{F}_q^\times$ makes their difference land in $\mathbb{F}_p^\times$ with probability $(p - 1)/(q - 1)$, giving union bound $\le \binom{h}{2} \frac{p-1}{q-1} \le \frac{h^2 p}{q - 1}$).

Let $\nu_g$ be the sub-probability measure obtained by summing the surviving second pieces with their $\nu$-weights; then $\nu_g \le \nu$ pointwise and $\mathbb{E}_g[1 - \|\nu_g\|_1] \le 2^{-C} + \frac{h}{q} + \frac{h^2 p}{q - 1} = O(p^{-11}) = o(1)$.

Fix any $g$ with a surviving piece. Then $D$ (which divides $H$) has no root at $\infty$ and its distinct roots over $\overline{\mathbb{F}_q}$ lie on distinct $\mathbb{F}_p$-cycles. Let $D_0(w) := \prod_\rho (w - \pi(\rho))^{e_\rho}$ be the image of $D(z) = \prod_\rho (z - \rho)^{e_\rho}$ under $\pi(z) = z^p - z$; by Frobenius invariance of $\pi$, $D_0 \in \mathbb{F}_q[w]$ has degree $t_D \le C < p^2$. Since $\pi'(z) = -1 \neq 0$, the pullback $D'(z) := (\pi^* D_0)(z) = D_0(z^p - z)$ equals $\prod_{c \in \mathbb{F}_p} D(z + c)$ up to scaling and has degree $p t_D$.

**Ideal law $P_0$:** For every $L_\alpha$ coprime to $D$, under $X \sim P_0$ and $B \sim \mathrm{Unif}(S_{p^2})$, the map $B \mapsto B \circ \pi \bmod D$ has kernel $D_0 S_{p^2 - t_D}$ of codimension $t_D = \deg D$, hence is surjective onto $\mathbb{F}_q[z]/(D)$. Multiplying by $L_\alpha$ preserves uniformity mod $D$, and the uniform free coefficients of $X_g$ fill every coset of $D S_{2a - t_D}$ uniformly; thus $Z = X_g + L_\alpha (B \circ \pi)$ is **exactly uniform on $S_{2a}$** for every $\alpha \in S^a$ with $\gcd(L_\alpha, D) = 1$. Moreover, $\Pr_{\alpha \in S^a}[\gcd(L_\alpha, D) \neq 1] \le \frac{a t_D}{|S|} \le \frac{p^3 C}{p^{11}} \le p^{-7}$.

**Overlap bound:** For any divisor $G$ on the quotient projective line of degree $r \le C$ and any fiber $J$ inside $P_0$ fixing the residue of $X_g \bmod D' \pi^* G$, we claim
$$\nu_g(J) \le K_r P_0(J), \qquad K_r := K_{\mathrm{part}} (1 + 2p)^r.$$
*Proof of claim.* For any surviving second fiber $H$ compatible with $J$, write $\gcd(H, D' \pi^* G) = D R$ (since $D \mid H$ and $D \mid D'$). Because no two distinct roots of $H$ lie on the same $\mathbb{F}_p$-cycle, $H$ misses every nontrivial $\mathbb{F}_p$-translate of every root of $D$, so $\gcd(H/D, D'/D) = 1$ and hence $R \mid \pi^* G$; moreover, $H$ has no root at $\infty$, so $R$ has no root at $\infty$. Let $E_R$ fix the residue of $X_g \bmod D R$ given by $J$. Because $\deg(\operatorname{lcm}(H, D' \pi^* G)) \le h + p(t_D + r) \le h + 2 p C \le 2a$ (for $p \ge 100$), interpolation gives $P_0(J \mid H) = P_0(J) / P_0(E_R)$. Since intersecting $H$ with $J$ adds at most $\deg(D' \pi^* G) - \deg D \le 2 p C$ coordinates, the second partition gives $\mu_H(J) \le K_{\mathrm{part}} P_0(J) / P_0(E_R)$. All surviving pieces producing the same $R$ lie inside $E_R$ (an extension of $P_0$ of cost $\deg R$), so their combined $\nu$-weight is at most $\nu(E_R) \le 2^{\deg R} P_0(E_R)$. Summing over all admissible $R \mid \pi^* G$ gives $\nu_g(J) \le K_{\mathrm{part}} P_0(J) \sum_R 2^{\deg R}$.

To bound $\sum_R 2^{\deg R}$, factor the finite part of $G$ into monic irreducibles over $\mathbb{F}_q$ as $\prod_i P_i^{e_i}$ (so $\sum_i e_i \deg P_i \le r$). For each irreducible factor $P$ of degree $d_P$ with multiplicity $e$: over $\overline{\mathbb{F}_q}$, the roots of $P(z^p - z)$ partition into $\mathbb{F}_p$-cycles over the Galois conjugates of a root $\omega_0$ of $P$. If $\mathrm{Tr}_{\mathbb{F}_{q^{d_P}}/\mathbb{F}_p}(\omega_0) \neq 0$, then every $\mathbb{F}_q$-irreducible factor of $P(z^p - z)$ contains a full $\mathbb{F}_p$-cycle of roots, so no surviving $H$ can share any factor with $P(z^p - z)$ (contributing $1$). If $\mathrm{Tr}_{\mathbb{F}_{q^{d_P}}/\mathbb{F}_p}(\omega_0) = 0$, then $P(z^p - z)$ splits over $\mathbb{F}_q$ into $p$ distinct irreducibles $Q_1, \dots, Q_p$ of degree $d_P$ each, and a surviving $H$ can divide at most one $Q_k$ with multiplicity $j \in \{1, \dots, e\}$. Thus this factor contributes at most
$$1 + p \sum_{j=1}^{e} 2^{j d_P} \le (1 + 2p)^{e d_P}$$
(equality for $d_P = e = 1$; for $d_P = 1, e \ge 2$: $1 + p(2^{e+1} - 2) \le (1 + 2p)^e$; for $d_P \ge 2, e \ge 1$: $1 + p \sum_{j=1}^e 2^{j d_P} \le 1 + 2p \cdot 2^{e d_P} \le (1 + 2p)^{e d_P}$ since $1 + 2p \ge 7$ and $7^{m - 1} \ge 2^m$ for all $m \ge 2$). Multiplying over all factors $P_i^{e_i}$ gives $\sum_R 2^{\deg R} \le (1 + 2p)^r$, proving the claim.

**Step 4: Fourier mixing via Lemma 3.2 and rank-to-residue localization.**
Condition under $P_0$ on $X_g \bmod D'$ and independently on $B \bmod D_0$. Choosing representatives $X_0, B_0$, we have
$$X_g = X_0 + D' A, \qquad B = B_0 + D_0 B', \qquad Z = X_0 + L_\alpha \pi^* B_0 + D'(A + L_\alpha \pi^* B'),$$
where $A \in S_d$ and $B' \in S_k$ are independent and uniform, with $k := p^2 - t_D$ and $d := 2a - p t_D = a + p k$. On this slice, let $w(A) := (d\nu_g / dP_0)(X_0 + D' A) \in [0, 2^C]$ (without renormalizing). The overlap bound from Step 3 directly gives $\mathbb{E}_A[w(A)] \le K_{\mathrm{part}}$ and $\mathbb{E}_A[w(A) \mid A \bmod \pi^* G] \le K_r$ for every divisor $G$ of degree $r \le C$ and every prescribed residue.

For fixed $\alpha \in S^a$, let $w_{L_\alpha}$ be the density of $A + L_\alpha \pi^* B'$ under weight $w(A)$ and uniform $B' \in S_k$, relative to uniform on $S_d$. Fix a nontrivial additive character $\chi : \mathbb{F}_q \to \mathbb{C}^\times$ to identify $S_d^*$ with the character group of $S_d$. For each $u \in S_d^*$, define the linear subspace $V_u := \{L \in S_a : u(L \pi^* B') = 0 \;\forall B' \in S_k\} \subseteq S_a$ and its codimension $r(u) := \operatorname{codim}_{S_a}(V_u) = \operatorname{rank}(B' \mapsto [L \mapsto u(L \pi^* B')])$. Averaging over uniform $B' \in S_k$ gives $\widehat{w_{L_\alpha}}(u) = \widehat{w}(u) \cdot \mathbf{1}_{\{L_\alpha \in V_u\}}$. By Parseval and Lemma 3.2,
$$\mathbb{E}_{\alpha \sim \mathrm{Unif}(S^a)} \| w_{L_\alpha} - \mathbb{E} w \|_2^2 = \sum_{u \neq 0} \Pr_{\alpha \in S^a}[L_\alpha \in V_u] \, |\widehat{w}(u)|^2 \le \sum_{u \neq 0} \left(\frac{a^2}{|S|}\right)^{r(u)} |\widehat{w}(u)|^2.$$

We localize every low-rank frequency $u \neq 0$ with $r := r(u) \le C$:
- The kernel $\mathcal{K}_u := \{B' \in S_k : u(L \pi^* B') = 0 \;\forall L \in S_a\} \subseteq S_k$ has dimension $k + 1 - r$. Let $G$ be the greatest common divisor of all forms in $\mathcal{K}_u$, with $s := \deg G$. Since $\mathcal{K}_u \subseteq G S_{k - s}$, $k + 1 - r \le k - s + 1$, so $s \le r$.
- Dividing $\mathcal{K}_u$ by $G$ yields a subspace $\mathcal{W} \subseteq S_{k - s}$ of dimension $k + 1 - r \ge 2$ whose elements have gcd $1$. Pick any nonzero $F_1 \in \mathcal{W}$. Each of the $\le k - s < q$ roots of $F_1$ over $\overline{\mathbb{F}_q}$ imposes a proper linear condition on $\mathcal{W}$; since $|\mathbb{F}_q| = q > k - s$, there exists $F_2 \in \mathcal{W}$ coprime to $F_1$.
- Their pullbacks $\pi^* F_1, \pi^* F_2 \in S_e$ ($e := p(k - s) \le p k \le a$) are coprime, so $(S_a \pi^* F_1) \cap (S_a \pi^* F_2) = (\pi^* F_1)(\pi^* F_2) S_{a - e}$ has dimension $a - e + 1$. Thus $\dim(S_a \pi^* F_1 + S_a \pi^* F_2) = 2(a + 1) - (a - e + 1) = a + e + 1 = \dim S_{a + e}$, whence $S_a \pi^* F_1 + S_a \pi^* F_2 = S_{a + e}$.
- Since $G F_1, G F_2 \in \mathcal{K}_u$, $u$ vanishes on $(\pi^* G)(S_a \pi^* F_1 + S_a \pi^* F_2) = (\pi^* G) S_{a + e} = (\pi^* G) S_{d - ps}$. Thus $u(A)$ depends **only on the residue $A \bmod \pi^* G$** (and $r = 0$ forces $G = 1$, $u = 0$).

**Step 5: Bounding low-rank Fourier mass via global hypercontractivity (`KLM26`).**
Fix $r \in \{1, \dots, C\}$. Represent residues modulo pullbacks $\pi^* G$ as coordinates on the quotient projective line:
- For each monic irreducible $P \in \mathbb{F}_q[w]$ of degree $j \le r$, expand $A(1, z)$ in base $P(z^p - z)$: each digit lies in $\Omega_{P, m} \cong \mathbb{F}_q^{pj}$ and has cost $j$.
- At $\infty$, group the leading coefficients of $A(x_1, x_2)$ (i.e. $A \bmod x_1^{p m}$) into successive blocks of $p$ coefficients, each lying in $\Omega_{\infty, m} \cong \mathbb{F}_q^p$ and having cost $1$.

A *prefix* takes an initial segment of digits at finitely many closed points; a prefix of total cost $s$ bijectively specifies a residue $A \bmod \pi^* G$ for a divisor $G$ of degree $s$. Let $\mathcal{F}$ be the downward-closed family of coordinate sets contained in prefixes of total cost at most $r$. Every $I \in \mathcal{F}$ has $|I| \le r$ (each coordinate has cost $\ge 1$). Moreover, any union of $C$ sets in $\mathcal{F}$ fits inside a prefix of total cost at most $C r \le C^2$, which fixes at most $p C^2 \le \theta^2 p^3 \le a \le d$ field coordinates of $A \in S_d$; hence by interpolation, the coordinates in any union of $C$ sets of $\mathcal{F}$ are **independent and uniform** under $A \sim \mathrm{Unif}(S_d)$.

Let $\rho := \frac{1}{16 C}$. For each $I \in \mathcal{F}$ and each assignment $E = \{V_I = v_I\}$ on $I$, define the polynomial on the product space $\prod_i \Omega_i$ (endowed with the independent uniform product law) by
$$G_E(x) := \sum_{\substack{\xi :\, \operatorname{supp}(\xi) \cap I = \emptyset \\ I \cup \operatorname{supp}(\xi) \in \mathcal{F}}} \rho^{|\xi|} \, \mathbb{E}_A\bigl[ w(A) \, \overline{\chi_\xi(V(A))} \;\big|\; E \bigr] \, \chi_\xi(x).$$
Because $w(A) \in \mathbb{R}$, $\overline{\chi_\xi} = \chi_{-\xi}$, and $\operatorname{supp}(-\xi) = \operatorname{supp}(\xi)$, every function $G_E$ is **real-valued**.

For any coordinate $i \notin I$ and any $u \in \Omega_i$, consider the discrete derivative $D_{i, u} G_E := (L_i G_E)_{i \to u}$. If $I \cup \{i\} \notin \mathcal{F}$, then no character in $G_E$ contains $i$ and $D_{i, u} G_E = 0$. If $I \cup \{i\} \in \mathcal{F}$, then summing over $\xi_i \in \widehat{\Omega_i} \setminus \{0\}$ inserts $|\Omega_i| \mathbf{1}_{\{V_i(A) = u\}} - 1$; since $V_i(A)$ is uniform given $E$ by interpolation, character orthogonality yields the exact identity
$$D_{i, u} G_E = \rho \Bigl( G_{E_u} - \mathbb{E}_{u' \sim \mathrm{Unif}(\Omega_i)}[G_{E_{u'}}] \Bigr), \qquad E_u := E \wedge \{V_i = u\}.$$
Setting $M := \max_{I \in \mathcal{F},\, E} \|G_E\|_2$, induction on $|S|$ yields $\|D_{S, u_S} G_E\|_2 \le (2\rho)^{|S|} M \le M$ for all $S$ and $u_S$ (since $2\rho = \frac{1}{8C} \le 1$). Choosing $E^*$ attaining $M = \|G_{E^*}\|_2$ and putting $G := G_{E^*}$, $G$ is $(1, \|G\|_2)$-$L_2$-global on $\prod_i \Omega_i$. Pulling $G$ back along coordinatewise surjective linear projections $\pi_i : \Omega \to \Omega_i$ from the single uniform alphabet $\Omega := \mathbb{F}_q^{pr}$ preserves expectations, norms, derivatives, and $T_\rho$ identically. Applying **Keller–Lifshitz–Marcus (*J. Eur. Math. Soc.* 2026 / `arXiv:2307.01356v2`, Definition 4.4 and Corollary 4.7(2))** with parameters $(r_{\mathrm{glob}} = 1, \gamma = \|G\|_2, q_{\mathrm{norm}} = C \ge 4)$ and $\rho = \frac{1}{16 C} \le \frac{\ln C}{16 C}$ yields
$$\|T_\rho G\|_C \le \|G\|_2.$$

Now evaluate $\|G\|_2^2$ by Parseval and apply Hölder's inequality (exponents $\frac{C}{C-1}$ and $C$) under the true law of $A$ given $E^*$:
$$\|G\|_2^2 = \mathbb{E}_A\bigl[ w(A) \, (T_\rho G)(V(A)) \;\big|\; E^* \bigr] \le \Bigl(\mathbb{E}_A\bigl[w(A)^{\frac{C}{C-1}} \;\big|\; E^*\bigr]\Bigr)^{1 - 1/C} \Bigl(\mathbb{E}_A\bigl[|(T_\rho G)(V(A))|^C \;\big|\; E^*\bigr]\Bigr)^{1/C}.$$
- Because $0 \le w(A) \le 2^C$, the first factor is at most $2 (\mathbb{E}_A[w(A) \mid E^*])^{1 - 1/C}$.
- Because $C$ is even and $T_\rho G$ is real-valued, $|(T_\rho G)(V(A))|^C = ((T_\rho G)(V(A)))^C$; every monomial in its expansion depends on a union $\bigcup_{j=1}^C (I^* \cup S_j)$ of $C$ sets belonging to $\mathcal{F}$, which are independent and uniform given $E^*$ by interpolation. Hence the second factor equals $\|T_\rho G\|_C \le \|G\|_2$.

Dividing by $\|G\|_2$ (or noting $\|G\|_2 = 0$ is trivial) and completing $I^*$ to a prefix of cost $\le r$ (where averaging gives $\mathbb{E}_A[w \mid E^*] \le K_r$ and $K_r^{1 - 1/C} \le K_r$ since $K_r \ge 1$) gives
$$\|G_\emptyset\|_2 \le \|G\|_2 \le 2 K_r.$$
Every character $\chi_\xi$ in $G_\emptyset$ has $|\xi| \le r$, so removing the factor $\rho^{2|\xi|} \ge (16 C)^{-2r}$ yields
$$\sum_{\operatorname{supp}(\xi) \in \mathcal{F}} \bigl|\mathbb{E}_A[w(A) \overline{\chi_\xi(V(A))}]\bigr|^2 \le 4 K_r^2 (16 C)^{2r} = 4 K_{\mathrm{part}}^2 \bigl(16 C (1 + 2p)\bigr)^{2r}.$$

Every frequency $u \in S_d^*$ of rank $r$ corresponds injectively to a product character supported in $\mathcal{F}$ (if $u_1, u_2$ gave the same character $\chi_\xi$, then $\chi(u_1(A)) = \chi_\xi(V(A)) = \chi(u_2(A))$ for all $A \in S_d$, forcing $u_1 = u_2$). Combining ranks $1 \le r \le C$ with Parseval for ranks $r > C$ (where $\|w\|_2^2 \le 2^C \cdot 2^C = 4^C$),
$$\mathbb{E}_\alpha \|w_{L_\alpha} - \mathbb{E} w\|_2^2 \le 4 K_{\mathrm{part}}^2 \sum_{r=1}^{C} \left( \frac{a^2 \bigl(16 C (1 + 2p)\bigr)^2}{|S|} \right)^r + \left(\frac{a^2}{|S|}\right)^{C+1} 4^C.$$
Since $C \le p/100$, $16 C (1 + 2p) \le \frac{16}{100} p \cdot 3p < \frac{1}{2} p^2$, so $\frac{a^2 (16 C (1 + 2p))^2}{|S|} \le \frac{p^6 \cdot p^4/4}{p^{11}} = \frac{1}{4p}$. Also $a^2 / |S| = p^{-5}$, so the high-rank tail is $4^C p^{-5(C+1)} < p^{-5}$. Hence
$$\mathbb{E}_\alpha \|w_{L_\alpha} - \mathbb{E} w\|_2^2 \le 4 K_{\mathrm{part}}^2 \cdot \frac{1}{2p} + p^{-5} = O(1/p),$$
and by Cauchy–Schwarz, $\mathbb{E}_\alpha \|w_{L_\alpha} - \mathbb{E} w\|_1 \le O(p^{-1/2}) = o(1)$, uniformly over all slices $(X_0, B_0)$.

**Step 6: Putting everything together.**
Let $\tau(m, g, \alpha, Z) \in [0, 1]$ be any test function. On each slice $(X_0, B_0)$ and for each fixed $(g, \alpha)$, replacing $w_{L_\alpha}$ by $\mathbb{E}[w] \le K_{\mathrm{part}}$ gives
$$\mathbb{E}_U\bigl[w_{L_\alpha}(U)\, \tau(m, g, \alpha, X_0 + L_\alpha \pi^* B_0 + D' U)\bigr] \le K_{\mathrm{part}}\, \mathbb{E}_U\bigl[\tau(m, g, \alpha, X_0 + L_\alpha \pi^* B_0 + D' U)\bigr] + \|w_{L_\alpha} - \mathbb{E} w\|_1.$$
Averaging over $(X_0, B_0)$ with their $P_0 \times \mathrm{Unif}$ probabilities and over $\alpha \sim \mathrm{Unif}(S^a)$, using that for $\gcd(L_\alpha, D) = 1$ (probability $\ge 1 - p^{-7}$) the planted $Z$ under $P_0$ is uniform on $S_{2a}$, and restoring the discarded mass $1 - \|\nu_g\|_1$ gives
$$\mathbb{E}_{\nu, \alpha, B}[\tau(m, g, \alpha, Z_{\mathrm{pl}})] \le K_{\mathrm{part}} \, \mathbb{E}_{\alpha, Z \sim U}[\tau(m, g, \alpha, Z)] + \frac{K_{\mathrm{part}}}{p^7} + (1 - \|\nu_g\|_1) + O(p^{-1/2}).$$
Average over $g$ (using $\mathbb{E}_g[1 - \|\nu_g\|_1] = O(p^{-11})$) and write the surviving first pieces as $\nu_j$ with $\mathrm{Unif}(A)$-weights $w_j$ summing to $1 - \eta_{\mathrm{rem}}$ (where $\eta_{\mathrm{rem}} \le 2^{-C/2}$) and constant message values $m_j$. Because $\tau \in [0, 1]$, we have both $K_{\mathrm{part}} \mathbb{E}[\tau] \le \mathbb{E}[\tau] + (K_{\mathrm{part}} - 1)$ and $\sum_j w_j \mathbb{E}_{g, \alpha, Z \sim U}[\tau(m_j, g, \alpha, Z)] \le \mathbb{E}_{X \sim \mathrm{Unif}(A), g, \alpha, Z \sim U}[\tau(M(X), g, \alpha, Z)]$. Adding back $\eta_{\mathrm{rem}}$ for the discarded first-partition remainder and subtracting the reference expectation yields
$$\mathbb{E}_{X \sim \mathrm{Unif}(A), K_X}[\tau] - \mathbb{E}_{X \sim \mathrm{Unif}(A), \mu}[\tau] \le (K_{\mathrm{part}} - 1) + 2^{-C/2} + \frac{K_{\mathrm{part}}}{p^7} + O(p^{-1/2}) \le 3\theta + o(1) \le 4\theta$$
for all sufficiently large $p$. Taking the supremum over $\tau \in [0, 1]$ gives $\mathrm{TV}((M(X), K_X), (M(X), \mu)) \le 4\theta$. Combined with the $\le \theta$ layer-cake tail from Step 1, this yields $\mathrm{TV}((M(B), K_{\Phi(B)}), (M(B), \mu)) \le 5\theta$, proving Lemma 3.4. $\square$

### 3.5 Proof of Theorem 1, Part 2 (Arbitrary-Order `POBDD` Lower Bound)

Fix any constant $\varepsilon \in (0, 1/2)$, set $\delta_0 := 1 - 2\varepsilon > 0$, and choose $\theta := \min\!\left(\frac{1}{100},\; \frac{\delta_0}{30}\right)$. Let $p \ge p_0(\varepsilon)$ be sufficiently large that Lemma 3.4 applies, $\theta m \le \theta p / 4$, $\Delta + s_0 + 2 \le \theta p / 4$ (recall $\Delta = O((\log p)^2) = o(p)$), $C \ge \theta p - 2$, and $m / q < \delta_0 / 10$.

Suppose for contradiction that some randomized $\pi$-OBDD $G$ of size $S$ computes $f_n$ (where $p(n) = p$) with error at most $\varepsilon$ under some variable order $\pi \in S_n$, and that
$$c := 2 \lceil \log_2(S + 2) \rceil \le \theta m - 1.$$
By Lemma 3.1, there exists a $T$-subset $I^* \subseteq \{1, \dots, N_A\}$ and a $c$-bit $2$-round randomized protocol $\Pi$ for $F_p(b_{\mathrm{pad}}, \mathrm{Enc}_B(Y))$ with worst-case error at most $\varepsilon' := \varepsilon + \delta_0 / 10$.
- Under the planted distribution $(B, Y^{\mathrm{pl}})$ (with $B \sim \mathrm{Unif}(\{0, 1\}^{I^*})$), $F_p = 1$ always, so $\Pr[\Pi(B, Y^{\mathrm{pl}}) = 1] \ge 1 - \varepsilon'$.
- Under the reference distribution $(B, Y)$, $F_p = 1$ with probability at most $m / q$, so $\Pr[\Pi(B, Y) = 1] \le \varepsilon' + m/q$.

Hence planting must change the acceptance probability of $\Pi$ by at least
$$1 - 2\varepsilon' - \frac{m}{q} = \delta_0 - \frac{2\delta_0}{10} - \frac{m}{q} > 0.7 \delta_0.$$
On the other hand, since $c + 1 \le \theta m \le \theta p / 4$ and $\Delta + s_0 + 2 \le \theta p / 4$, we have $c + 1 + \Delta + s_0 \le \frac{\theta p}{2} - 2 < \frac{\theta p - 2}{2} \le \frac{C}{2}$. Lemmas 3.4 and 3.3 therefore bound the total variation distance between $\Pi(B, Y^{\mathrm{pl}})$ and $\Pi(B, Y)$ by
$$\frac{5\theta}{\ln 2} + \frac{c + 1}{m} \le \left(\frac{5}{\ln 2} + 1\right)\theta < 9 \theta \le 0.3 \delta_0 < 0.7 \delta_0,$$
a contradiction. Therefore $2 \lceil \log_2(S + 2) \rceil > \theta m - 1$, which implies
$$S = 2^{\Omega_\varepsilon(m)} = 2^{\Omega_\varepsilon(p^{1/3})} = 2^{\Omega_\varepsilon((n/\log n)^{1/52})}.$$
This completes the proof of Theorem 1 and Corollary 2. $\square$

---

## 4. Mechanical Verification Summary

The accompanying pure-stdlib exact-arithmetic script `verify.py` (using only `int`, `fractions.Fraction`, and `math`; zero floats, zero complex numbers, zero `/` or `**`/`pow()`, zero randomness) mechanically verifies:
1. **Exact $\mathbb{F}_9$ arithmetic and exhaustive Bruhat decomposition of $\mathrm{GL}_2(\mathbb{F}_9)$:** All $5760$ invertible matrices are realized by the $15$-bit generator word, and all $2^{15} = 32768$ bitstrings yield $\det \neq 0$.
2. **Exhaustive check of Lemma 3.2 (Elementary Vieta Subspace-Avoidance):** Checked across every codimension-$r$ affine subspace $V \subseteq M_a$ for $(p, a, |S|) \in \{(5,2,4), (5,2,5), (5,3,4), (7,2,5)\}$.
3. **Exact rational orthogonal matrices $\widetilde{O}_p \in O(p, \mathbb{Q})$ (Lemma 2.1):** Constructed via exact integer binary search for Pythagorean Givens rotations; $\widetilde{O}_p^T \widetilde{O}_p = I_p$ and the operator-norm error bound verified exactly for $p \in \{3, 5, 7, 11, 13\}$.
4. **End-to-end exact QOBDD construction and Definition 2.4/2.5/6.1 verification ($p = 3, q = 9, a = 1, m = 2$):** Explicitly constructs all $90$ levels of width $W = 729$, verifies acyclicity, read-once ordering, unidirectionality, and exact column-orthonormality `(W)` in `Fraction` arithmetic at every level for both $b \in \{0, 1\}$, and runs exact rational simulations on planted YES-instances (at test 1 and hidden at test 2), reference NO-instances, all-zero inputs, and adversarial non-canceling inputs.
5. **Exact telescoping Quantum Union Bound and Lemma 3.3 likelihood-ratio identity:** Verified in exact `Fraction` arithmetic on non-commuting rational projectors and an explicit interactive protocol tree.
6. **Exact cosine-sum bound ($1/(p\sin(\pi/(2p))) < 3/4$ for all $p \ge 5$) and all explicit asymptotic parameter inequalities** at $p = 10^8 + 7$ and $p = 10^9 + 7$.

---

## 5. References

1. M. Sauerhoff and D. Sieling, *"Quantum Branching Programs and Space-Bounded Nonuniform Quantum Complexity"*, `arXiv:quant-ph/0403164v2` (2005); *Theoretical Computer Science* **334**(1–3):177–225, 2005, `DOI:10.1016/j.tcs.2004.12.031`.
2. N. Keller, N. Lifshitz, and O. Marcus, *"Sharp hypercontractivity for global functions"*, *Journal of the European Mathematical Society* (online 2026), `DOI:10.4171/JEMS/1762`, `arXiv:2307.01356v2`.
3. M. Göös, T. Pitassi, and T. Watson, *"Query-to-communication lifting for BPP"*, *FOCS 2017*, pp. 132–143.
4. A. Anand, *"Exponential quantum advantage in one-way communication for a total Boolean function"*, `hexagon:2612.00252v1` (2 Dec 2026).
5. A. Anand, *"One quantum message versus unlimited classical interaction for a total Boolean function"*, `hexagon:2612.00289v1` (3 Dec 2026).
