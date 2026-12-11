# Complete Resolution of Ambainis–Gasarch–Srinivasan–Utis (2004/2015) Conjectures 1–4 on Exact Deterministic and Quantum Communication Complexity of Hamming Distance

- **Target:** `targets/ambainis-cs0411076-ham-exact-cc`
- **Primary Source:** Andris Ambainis, William I. Gasarch, Aravind Srinivasan, and Andrey Utis, *"Lower Bounds on the Deterministic and Quantum Communication Complexity of Hamming-Distance Problems"*, `arXiv:cs/0411076v2` (v1: 20 Nov 2004; v2: 12 Jan 2015) / `ECCC TR04-120` / *ISAAC 2006* (pp. 628–637) / *ACM Trans. Comput. Theory* **7**(3):10:1–10:10 (2015), `doi:10.1145/2698587`; `tools/.arxiv_cache/eprint/cs_0411076/main.tex` §Open Problems (L783–800).
- **Result Label:** Written proof (self-contained from first principles) + infinite counterexample family to Conjecture 3, with exact-arithmetic mechanical verification of all key lemmas, matrix ranks over $\mathbb{Q}$ and $\mathbb{Q}(i)$, exhaustive small-$n$ exact $D(f)$, explicit $n$-bit protocols for $\mathrm{HAM}_{2k}^{(=k)}$, superdense-coding protocols, and the operator-product eigenvalue identity (not peer-reviewed).

---

## Verbatim Problem Statement (`main.tex` L783–800)

For $x, y \in \{0, 1\}^n$ ($n \ge 1$), let $\mathrm{HAM}(x, y) := |\{i \in [n] : x_i \neq y_i\}|$. Define:
- $\mathrm{HAM}_n^{(a)}(x, y) := \mathbf{1}[\mathrm{HAM}(x, y) \le a]$ for $0 \le a \le n - 1$,
- $\mathrm{HAM}_n^{(=a)}(x, y) := \mathbf{1}[\mathrm{HAM}(x, y) = a]$ for $0 \le a \le n$.

In the two-party exact communication complexity model of AGSU (`main.tex` §2, L288–310), **both Alice and Bob learn $f(x, y)$** at the end of the protocol without error:
- $D(f)$ is the deterministic communication complexity (worst-case bits exchanged);
- $C^*(f)$ is the exact quantum communication complexity with unlimited (finite) shared EPR pairs and a **classical** channel;
- $Q^*(f)$ is the exact quantum communication complexity with unlimited (finite) shared EPR pairs and a **quantum** channel, with fixed input-independent per-round qubit counts $c_1, c_2, \dots, c_T \in \mathbb{Z}_{\ge 1}$.

AGSU (`main.tex` §Open Problems, L783–800) conjecture:

> 1. For all $n$, for all $a$, $0 \le a \le n - 1$, $D(\mathrm{HAM}_n^{(a)}) = C^*(\mathrm{HAM}_n^{(a)}) = n + 1$.
> 2. For all $n$, for all $a$, $0 \le a \le n - 1$, $Q^*(\mathrm{HAM}_n^{(a)}) = \frac{n}{2} + 1$.
> 3. For all $n$, for all $a$, $0 \le a \le n$, $D(\mathrm{HAM}_n^{(=a)}) = C^*(\mathrm{HAM}_n^{(=a)}) = n + 1$.
> 4. For all $n$, for all $a$, $0 \le a \le n - 1$, $Q^*(\mathrm{HAM}_n^{(=a)}) = \frac{n}{2} + 1$.

---

## Main Theorem (Complete Resolution of All Four Conjectures)

**Theorem 0.1.** For every integer $n \ge 1$:

1. **Conjecture 1 (TRUE for all $n \ge 1$ and all $0 \le a \le n - 1$):**
   $$D(\mathrm{HAM}_n^{(a)}) = C^*(\mathrm{HAM}_n^{(a)}) = n + 1.$$
   Moreover, the lower bound $C^*(\mathrm{HAM}_n^{(a)}) \ge n + 1$ holds both for fixed-schedule classical-channel protocols and for general **adaptive** LOCC protocol trees with arbitrary finite-dimensional (possibly mixed) shared entangled states and arbitrary local quantum instruments/POVMs.

2. **Conjecture 2 (TRUE for all even $n \ge 2$ and all $0 \le a \le n - 1$; exact integer value $\lceil n/2 \rceil + 1$ for all $n \ge 1$):**
   For every $n \ge 1$ and every $0 \le a \le n - 1$,
   $$Q^*(\mathrm{HAM}_n^{(a)}) = \left\lceil \frac{n}{2} \right\rceil + 1 = \begin{cases} \dfrac{n}{2} + 1 & \text{if } n \text{ is even,} \\[6pt] \dfrac{n + 3}{2} & \text{if } n \text{ is odd.} \end{cases}$$
   *(For odd $n$, $\frac{n}{2} + 1$ is a half-integer and cannot equal an integer qubit count; AGSU's superdense-coding remark `main.tex` L799–800 implicitly omits the ceiling on $\lceil n/2 \rceil$ qubits from Alice to Bob.)*

3. **Conjecture 3 (FALSE for every even $n \ge 2$ at $a = n/2$; TRUE for all other $(n, a)$):**
   For every $n \ge 1$ and every $0 \le a \le n$,
   $$D(\mathrm{HAM}_n^{(=a)}) = C^*(\mathrm{HAM}_n^{(=a)}) = \begin{cases} n & \text{if } n \text{ is even and } a = n/2, \\[4pt] n + 1 & \text{otherwise.} \end{cases}$$
   In particular, Conjecture 3 fails on the infinite family $\{(2k, k) : k \ge 1\}$ (for arbitrarily large even $n$), witnessed by an explicit $n$-bit deterministic protocol via bitwise complement symmetry.

4. **Conjecture 4 (TRUE for all even $n \ge 2$ and all $0 \le a \le n$, *including* $a = n/2$; exact integer value $\lceil n/2 \rceil + 1$ for all $n \ge 1$):**
   For every $n \ge 1$ and every $0 \le a \le n$ (covering both AGSU's stated range $0 \le a \le n - 1$ and the endpoint $a = n$),
   $$Q^*(\mathrm{HAM}_n^{(=a)}) = \left\lceil \frac{n}{2} \right\rceil + 1 = \begin{cases} \dfrac{n}{2} + 1 & \text{if } n \text{ is even,} \\[6pt] \dfrac{n + 3}{2} & \text{if } n \text{ is odd.} \end{cases}$$
   Remarkably, while complement symmetry saves $1$ classical bit for $D(\mathrm{HAM}_{2k}^{(=k)}) = C^*(\mathrm{HAM}_{2k}^{(=k)}) = 2k$, it saves **$0$ qubits** under superdense coding because $\lceil (2k - 1)/2 \rceil = k = \lceil 2k / 2 \rceil$, so Conjecture 4 holds at $a = n/2$ as well.

---

## Section 1: Exact Communication Models

Let $X = Y = \{0, 1\}^n$ with $n \ge 1$, and let $f : X \times Y \to \{0, 1\}$. Let $M_f \in \{0, 1\}^{2^n \times 2^n}$ be the communication matrix $(M_f)_{x, y} = f(x, y)$, let $J \in \{1\}^{2^n \times 2^n}$ be the all-ones matrix, and define the complex phase matrix
$$E(f) := J + (i - 1) M_f \in \{1, i\}^{2^n \times 2^n}, \qquad E(f)_{x, y} = i^{f(x, y)}.$$

### 1.1 Deterministic Protocols ($D(f)$)
A deterministic protocol of depth $\ell$ is a rooted binary tree of height $\le \ell$. At each internal node, either Alice sends $1$ bit (a function of $x$ and the transcript so far) or Bob sends $1$ bit (a function of $y$ and the transcript so far). At each leaf $s$, **both** Alice (using $(x, s)$) and Bob (using $(y, s)$) output $f(x, y)$ with certainty.

### 1.2 Entanglement-Assisted Classical-Channel Protocols ($C^*(f)$)
We treat the **most general** adaptive LOCC model (which contains fixed-schedule $C^*$ protocols as a special case):
- Before communication begins, Alice and Bob share an arbitrary finite-dimensional bipartite quantum state $\rho_{AB}$ on $\mathcal{H}_A \otimes \mathcal{H}_B$ (for example, $k$ shared EPR pairs $|\Phi^+\rangle^{\otimes k}$, or arbitrary shared randomness plus EPR pairs).
- A protocol $\Pi$ of worst-case communication $\ell$ bits is a finite rooted full binary tree $\mathcal{T}_0$ of height $\le \ell$. Each internal node $u$ has a designated speaker $p(u) \in \{A, B\}$.
- If $p(u) = A$, Alice applies a 2-outcome quantum instrument $\{\mathcal{E}_{u, 0}^{(x)}, \mathcal{E}_{u, 1}^{(x)}\}$ on her current local space (possibly conditioned on her input $x$, the public transcript $u$, and her private memory of earlier measurement outcomes), sends the classical outcome $b \in \{0, 1\}$ to Bob, and transitions to child $ub$. Symmetrically if $p(u) = B$.
- At each leaf $s$ of $\mathcal{T}_0$, Alice performs a local 2-outcome POVM $\{P_{s, 0}^A(x), P_{s, 1}^A(x)\}$ and Bob performs a local 2-outcome POVM $\{P_{s, 0}^B(y), P_{s, 1}^B(y)\}$, outputting $a, b \in \{0, 1\}$. Exactness requires $\Pr[a = b = f(x, y) \mid x, y] = 1$ for every $(x, y) \in X \times Y$.

**Reduction to pure shared states:** Writing $\rho_{AB} = \sum_j p_j |\Phi_j\rangle\langle \Phi_j|$ with $p_j > 0$ and $\sum_j p_j = 1$, exactness on $\rho_{AB}$ implies
$$0 = \Pr[\text{error} \mid x, y, \rho_{AB}] = \sum_j p_j \Pr[\text{error} \mid x, y, |\Phi_j\rangle] \implies \Pr[\text{error} \mid x, y, |\Phi_1\rangle] = 0 \quad \forall (x, y).$$
Hence without loss of generality the shared state is a unit pure state $|\Phi\rangle \in \mathcal{H}_A \otimes \mathcal{H}_B$ of finite Schmidt rank $R \ge 1$.

### 1.3 Entanglement-Assisted Quantum-Channel Protocols ($Q^*(f)$)
Per `main.tex` L298–301, Alice and Bob share an arbitrary finite-dimensional state $\rho_{AB}$ (w.l.o.g. a pure unit state $|\Phi\rangle \in \mathcal{H}_A \otimes \mathcal{H}_B$ of finite Schmidt rank $R \ge 1$, by the same 2-line reduction) and exchange qubits over $T$ rounds with fixed, input-independent positive integer message sizes $c_1, c_2, \dots, c_T \in \mathbb{Z}_{\ge 1}$ (total cost $\ell = \sum_{r=1}^T c_r$). Between rounds, Alice and Bob may apply arbitrary local CPTP maps (including intermediate local measurements and ancilla attachments) depending on their respective inputs $x$ and $y$. At the end of round $T$, Alice and Bob each perform a local 2-outcome POVM and both output $f(x, y)$ with probability $1$ on every $(x, y) \in X \times Y$.

*(Note on finite-dimensional entanglement: As in Buhrman–de Wolf [BdW01, §2] and AGSU [AGSU15], any finite-round quantum protocol touches only finitely many shared EPR pairs, i.e., a finite-dimensional entangled state $|\Phi\rangle$. All proofs below hold for every finite-Schmidt-rank state $|\Phi\rangle$.)*

---

## Section 2: Hadamard Spectral Diagonalization and Exact Krawtchouk Rank Bounds

Everything in this section is proved from first principles, without citing Szegő's orthogonal-polynomial root-interlacing theorem.

### Lemma 2.1 (Hadamard Simultaneous Diagonalization and Rank Equalities)
Let $n \ge 1$ and let $f(x, y) = S(\mathrm{HAM}(x, y))$ be a symmetric XOR function for some predicate $S : \{0, \dots, n\} \to \{0, 1\}$. Let $H \in \{-1, 1\}^{2^n \times 2^n}$ be the Walsh–Hadamard matrix with $H_{x, z} = (-1)^{x \cdot z}$ (where $x \cdot z = \sum_{j=1}^n x_j z_j$). For each $z \in \{0, 1\}^n$ with Hamming weight $|z| = m$, define the column vector $v_z(x) = (-1)^{x \cdot z}$. Then:
1. $H^T H = 2^n I_{2^n}$, so $\{v_z : z \in \{0, 1\}^n\}$ is an orthogonal basis of $\mathbb{C}^{2^n}$.
2. $M_f v_z = \lambda(m) v_z$, where
   $$\lambda(m) = \sum_{j=0}^n S(j) G(j, n; m), \qquad G(j, n; m) := \sum_{k=0}^j (-1)^k \binom{m}{k} \binom{n - m}{j - k}.$$
   In particular, $\lambda(m) = F(a, n; m) := \sum_{j=0}^a G(j, n; m)$ for $f = \mathrm{HAM}_n^{(a)}$, and $\lambda(m) = G(a, n; m)$ for $f = \mathrm{HAM}_n^{(=a)}$.
3. $J v_{0^n} = 2^n v_{0^n}$ and $J v_z = 0$ for all $z \neq 0^n$.
4. Consequently, for every $f \in \{\mathrm{HAM}_n^{(a)} : 0 \le a \le n - 1\} \cup \{\mathrm{HAM}_n^{(=a)} : 0 \le a \le n\}$ (with $n \ge 1$):
   $$\mathrm{rank}_{\mathbb{C}}(E(f)) = \mathrm{rank}_{\mathbb{R}}(J - M_f) = \mathrm{rank}_{\mathbb{R}}(M_f) = \sum_{\substack{0 \le m \le n \\ \lambda(m) \neq 0}} \binom{n}{m}.$$

**Proof.**
(1) and (3) are immediate since $\sum_{x \in \{0,1\}^n} (-1)^{x \cdot (z \oplus z')} = 2^n \mathbf{1}[z = z']$ and $v_{0^n} = \mathbf{1}$.

(2) For any $x, z \in \{0, 1\}^n$ with $|z| = m$, setting $u = x \oplus y$ gives
$$(M_f v_z)(x) = \sum_{y \in \{0,1\}^n} S(|x \oplus y|) (-1)^{y \cdot z} = (-1)^{x \cdot z} \sum_{u \in \{0,1\}^n} S(|u|) (-1)^{u \cdot z}.$$
Grouping $u$ by $j = |u|$ and $k = |\{r \in [n] : u_r = 1 \text{ and } z_r = 1\}|$, there are $\binom{m}{k}\binom{n-m}{j-k}$ strings $u$ with weight $j$ and overlap $k$ with $z$, each contributing $(-1)^k$. Thus $(M_f v_z)(x) = \lambda(m) v_z(x)$.

(4) Since $H$ is invertible over $\mathbb{C}$ (and $\mathbb{R}$), the rank of any matrix simultaneously diagonalized by $H$ equals the number of its nonzero eigenvalues.
- The eigenvalues of $M_f$ are $\lambda(|z|)$ ($z \in \{0, 1\}^n$).
- The eigenvalues of $J - M_f$ are $2^n - \lambda(0)$ (at $z = 0^n$) and $-\lambda(|z|)$ (at $z \neq 0^n$).
- The eigenvalues of $E(f) = J + (i - 1) M_f$ are $(2^n - \lambda(0)) + i \lambda(0)$ (at $z = 0^n$) and $(i - 1)\lambda(|z|)$ (at $z \neq 0^n$).

For $f = \mathrm{HAM}_n^{(a)}$ ($0 \le a \le n - 1$), $\lambda(0) = \sum_{j=0}^a \binom{n}{j}$ satisfies $1 \le \lambda(0) \le 2^n - 1$.
For $f = \mathrm{HAM}_n^{(=a)}$ ($0 \le a \le n$, $n \ge 1$), $\lambda(0) = \binom{n}{a}$ satisfies $1 \le \lambda(0) < 2^n$ (since $n \ge 1$ implies $\binom{n}{0} + \binom{n}{1} \le 2^n$ with at least two positive binomial coefficients).
Hence in all cases BOTH $\lambda(0) > 0$ AND $2^n - \lambda(0) > 0$, so at $z = 0^n$ all three eigenvalues $\lambda(0)$, $2^n - \lambda(0)$, and $(2^n - \lambda(0)) + i\lambda(0)$ are nonzero. For $z \neq 0^n$, since $i - 1 \neq 0$, all three eigenvalues $\lambda(|z|)$, $-\lambda(|z|)$, and $(i-1)\lambda(|z|)$ vanish on the exact same set of $z$. $\square$

---

### Lemma 2.2 (Elementary Krawtchouk Identities and Non-Adjacency of Integer Zeros)
For integers $N \ge 0$ and $0 \le a, x \le N$, let $G(a, N; x) := \sum_{k=0}^a (-1)^k \binom{x}{k} \binom{N - x}{a - k}$ (with the standard convention $\binom{p}{q} = 0$ if $q < 0$ or $q > p$). Then:
1. **Generating function:** For every $0 \le x \le N$,
   $$P_x(t) := (1 - t)^x (1 + t)^{N - x} = \sum_{a=0}^N G(a, N; x) t^a.$$
2. **Endpoints:** $G(a, N; 0) = \binom{N}{a} \ge 1$ and $G(a, N; N) = (-1)^a \binom{N}{a} \neq 0$.
3. **Symmetry:** $G(N - a, N; x) = (-1)^x G(a, N; x)$.
4. **Duality:** $\binom{N}{x} G(a, N; x) = \binom{N}{a} G(x, N; a)$.
5. **Exact degree in $x$:** Viewed as a polynomial in $x$, $G(a, N; x)$ has exact degree $a$ with leading term $\frac{(-2)^a}{a!} x^a$. In particular, it has at most $a$ roots in $\mathbb{C}$.
6. **Three-term recurrence in $x$:** For every $N \ge 2$, $0 \le a \le N$, and $1 \le x \le N - 1$,
   $$(N - x) G(a, N; x + 1) + x G(a, N; x - 1) = (N - 2a) G(a, N; x).$$
7. **Non-adjacency of integer zeros (self-contained):** For every $N \ge 1$, $0 \le a \le N$, and $0 \le x \le N - 1$, we cannot have $G(a, N; x) = G(a, N; x + 1) = 0$.
8. **Ball-to-sphere identity:** For every $n \ge 1$, $0 \le a \le n - 1$, and $1 \le m \le n$,
   $$F(a, n; m) := \sum_{j=0}^a G(j, n; m) = G(a, n - 1; m - 1).$$
   In particular, $F(a, n; 1) = \binom{n - 1}{a} \ge 1$ and $F(a, n; n) = (-1)^a \binom{n - 1}{a} \neq 0$.
9. **Exact midpoint evaluation:** For every $k \ge 1$ ($N = 2k, a = k$) and $0 \le m \le 2k$:
   - If $m = 2r + 1$ is odd, then $G(k, 2k; 2r + 1) = 0$.
   - If $m = 2r$ is even, then $\binom{2k}{2r} G(k, 2k; 2r) = (-1)^r \binom{2k}{k} \binom{k}{r} \neq 0$.

**Proof.**
(1) Expanding $(1 - t)^x = \sum_{k=0}^x (-1)^k \binom{x}{k} t^k$ and $(1 + t)^{N-x} = \sum_{j=0}^{N-x} \binom{N-x}{j} t^j$, the coefficient of $t^a$ is $\sum_{k=0}^a (-1)^k \binom{x}{k} \binom{N-x}{a-k} = G(a, N; x)$.

(2) Substitute $x = 0$ (giving $(1 + t)^N$) and $x = N$ (giving $(1 - t)^N$) in (1).

(3) Substitute $t \mapsto 1/t$ in (1): $t^N P_x(1/t) = (t - 1)^x (t + 1)^{N - x} = (-1)^x (1 - t)^x (1 + t)^{N - x} = (-1)^x P_x(t)$. Comparing the coefficient of $t^a$ gives $G(N - a, N; x) = (-1)^x G(a, N; x)$.

(4) Compute the bivariate generating function:
$$\sum_{x=0}^N \sum_{a=0}^N \binom{N}{x} G(a, N; x) u^x t^a = \sum_{x=0}^N \binom{N}{x} \big(u(1 - t)\big)^x (1 + t)^{N - x} = (1 + u + t - ut)^N.$$
Since $(1 + u + t - ut)^N$ is symmetric in $u$ and $t$, extracting $[u^x t^a]$ yields $\binom{N}{x} G(a, N; x) = \binom{N}{a} G(x, N; a)$.

(5) Each summand $(-1)^k \binom{x}{k} \binom{N-x}{a-k}$ is a polynomial in $x$ of degree $k + (a - k) = a$ with $x^a$-coefficient $(-1)^k \frac{1}{k!} \cdot \frac{(-1)^{a-k}}{(a-k)!} = \frac{(-1)^a}{a!} \binom{a}{k}$. Summing over $k = 0, \dots, a$ gives the leading coefficient $\frac{(-1)^a 2^a}{a!} = \frac{(-2)^a}{a!} \neq 0$.

(6) Differentiating $P_x(t) = (1 - t)^x (1 + t)^{N - x}$ gives
$$(1 - t^2) P'_x(t) = \big(-x(1 + t) + (N - x)(1 - t)\big) P_x(t) = (N - 2x - Nt) P_x(t).$$
Extracting $[t^j]$ on both sides for $1 \le j \le N - 1$ gives
$$(j + 1) G(j + 1, N; x) - (j - 1) G(j - 1, N; x) = (N - 2x) G(j, N; x) - N G(j - 1, N; x),$$
i.e.,
$$(j + 1) G(j + 1, N; x) + (N - j + 1) G(j - 1, N; x) = (N - 2x) G(j, N; x).$$
Swapping the roles of $(j, x)$ to $(x, a)$ gives $(x + 1) G(x + 1, N; a) + (N - x + 1) G(x - 1, N; a) = (N - 2a) G(x, N; a)$. Multiplying by $\binom{N}{a}$ and using (4) together with $(x + 1)\binom{N}{x + 1} = (N - x)\binom{N}{x}$ and $(N - x + 1)\binom{N}{x - 1} = x \binom{N}{x}$, we obtain
$$(N - x)\binom{N}{x} G(a, N; x + 1) + x \binom{N}{x} G(a, N; x - 1) = (N - 2a) \binom{N}{x} G(a, N; x).$$
Dividing by $\binom{N}{x} > 0$ proves (6).

(7) Suppose for contradiction that $G(a, N; x) = G(a, N; x + 1) = 0$ for some $0 \le x \le N - 1$. If $x = 0$, this contradicts (2) ($G(a, N; 0) = \binom{N}{a} \ge 1$). Otherwise $x \ge 1$, and (6) at $x$ gives $x G(a, N; x - 1) = 0 \implies G(a, N; x - 1) = 0$. Repeating (6) downwards for $x - 1, x - 2, \dots, 1$ yields $G(a, N; 0) = 0$, contradicting (2).

(8) For $1 \le m \le n$, using (1) and $\sum_{j=0}^a [t^j] f(t) = [t^a]\frac{f(t)}{1 - t}$:
$$F(a, n; m) = \sum_{j=0}^a [t^j] \big((1 - t)^m (1 + t)^{n - m}\big) = [t^a]\left(\frac{(1 - t)^m (1 + t)^{n - m}}{1 - t}\right) = [t^a]\big((1 - t)^{m - 1} (1 + t)^{(n - 1) - (m - 1)}\big) = G(a, n - 1; m - 1).$$
Evaluating at $m = 1$ and $m = n$ via (2) gives $F(a, n; 1) = \binom{n - 1}{a} \ge 1$ and $F(a, n; n) = (-1)^a \binom{n - 1}{a} \neq 0$.

(9) By (4) with $N = 2k, a = k$,
$$\binom{2k}{m} G(k, 2k; m) = \binom{2k}{k} G(m, 2k; k) = \binom{2k}{k} [t^m]\big((1 - t)^k (1 + t)^k\big) = \binom{2k}{k} [t^m](1 - t^2)^k.$$
For odd $m = 2r + 1$, $[t^{2r+1}](1 - t^2)^k = 0$. For even $m = 2r$, $[t^{2r}](1 - t^2)^k = (-1)^r \binom{k}{r} \neq 0$. $\square$

---

### Lemma 2.3 (Greedy Independent Set Bound on Monotone Positive Sequences)
Let $r \ge 1$ and let $0 < w_1 < w_2 < \dots < w_r$ be a strictly increasing sequence of positive real numbers. For any independent set $I \subseteq \{1, 2, \dots, r\}$ (meaning $I$ contains no two consecutive integers):
$$\sum_{j \in I} w_j \le \sum_{\substack{1 \le j \le r \\ j \equiv r \pmod 2}} w_j.$$
Moreover, if $r$ is **odd**, equality holds **if and only if** $I = \{1, 3, 5, \dots, r\}$.

**Proof.** We prove both claims by strong induction on $r$.
- **Base case $r = 1$:** $I \subseteq \{1\}$ gives $\sum_{j \in I} w_j \le w_1$, with equality iff $I = \{1\}$.
- **Base case $r = 2$:** $I \in \{\emptyset, \{1\}, \{2\}\}$, and since $0 < w_1 < w_2$, $\sum_{j \in I} w_j \le w_2$.
- **Inductive step ($r \ge 3$):** Let $S(r) := \sum_{1 \le j \le r, \, j \equiv r \pmod 2} w_j = w_r + S(r - 2)$.
  - *Case 1: $r \in I$.* Then $r - 1 \notin I$, so $I' := I \setminus \{r\} \subseteq \{1, \dots, r - 2\}$ is an independent set. By the inductive hypothesis on $r - 2$,
    $$\sum_{j \in I} w_j = w_r + \sum_{j \in I'} w_j \le w_r + S(r - 2) = S(r).$$
    If $r$ is odd, then $r - 2$ is odd, so by induction equality holds iff $I' = \{1, 3, \dots, r - 2\}$, i.e., $I = \{1, 3, \dots, r\}$.
  - *Case 2: $r \notin I$ and $r - 1 \notin I$.* Then $I \subseteq \{1, \dots, r - 2\}$, so by induction $\sum_{j \in I} w_j \le S(r - 2) < w_r + S(r - 2) = S(r)$ (strict inequality since $w_r > 0$).
  - *Case 3: $r \notin I$ and $r - 1 \in I$.* Then $I \setminus \{r - 1\} \subseteq \{1, \dots, r - 3\}$ (empty if $r = 3$). By induction (for $r > 3$) or trivially (for $r = 3$),
    $$\sum_{j \in I} w_j \le w_{r - 1} + S(r - 3) = S(r - 1).$$
    Comparing term-by-term:
    - If $r = 2t$ is even: $S(r - 1) = w_{2t-1} + w_{2t-3} + \dots + w_1$, while $S(r) = w_{2t} + w_{2t-2} + \dots + w_2$. Since $w_{2j-1} < w_{2j}$ for every $j = 1, \dots, t$, we have $S(2t - 1) < S(2t)$.
    - If $r = 2t + 1$ is odd: $S(r - 1) = w_{2t} + w_{2t-2} + \dots + w_2$, while $S(r) = w_{2t+1} + w_{2t-1} + \dots + w_3 + w_1$. Since $w_{2j} < w_{2j+1}$ for every $j = 1, \dots, t$ and $w_1 > 0$, we have $S(2t) < S(2t + 1)$ strictly.

Thus in all cases $\sum_{j \in I} w_j \le S(r)$, and when $r$ is odd, Cases 2 and 3 yield strict inequalities, so equality forces $I = \{1, 3, \dots, r\}$. $\square$

*(Remark: By reversing indices, the exact same bound and odd-length uniqueness hold for a strictly decreasing positive sequence $w_1 > w_2 > \dots > w_r > 0$, with the unique odd-length maximizer $\{1, 3, \dots, r\}$. For $r = 0$, an empty index range trivially has sum $0$, matching the empty-sum convention used in Theorem 2.4 below.)*

---

### Theorem 2.4 (Sharp Real and Phase-Matrix Rank Bounds)
Let $n \ge 1$.
1. For every $0 \le a \le n - 1$:
   $$\mathrm{rank}_{\mathbb{C}}\big(E(\mathrm{HAM}_n^{(a)})\big) = \mathrm{rank}_{\mathbb{R}}(J - M_{\mathrm{HAM}_n^{(a)}}) = \mathrm{rank}_{\mathbb{R}}(M_{\mathrm{HAM}_n^{(a)}}) \ge \begin{cases} 2^{n - 1} + 2 & \text{if } n \text{ is even,} \\ 2^{n - 1} + 1 & \text{if } n \text{ is odd.} \end{cases}$$
   *(This bound is exact for odd $n = 2k + 1$ at $a = k$, where $\mathrm{rank}_{\mathbb{R}}(M_{\mathrm{HAM}_{2k+1}^{(k)}}) = 2^{2k} + 1$.)*
2. For every $0 \le a \le n$ such that NOT ($n$ is even and $a = n/2$):
   $$\mathrm{rank}_{\mathbb{C}}\big(E(\mathrm{HAM}_n^{(=a)})\big) = \mathrm{rank}_{\mathbb{R}}(J - M_{\mathrm{HAM}_n^{(=a)}}) = \mathrm{rank}_{\mathbb{R}}(M_{\mathrm{HAM}_n^{(=a)}}) \ge 2^{n - 1} + 1.$$
3. For every even $n = 2k \ge 2$ and $a = k = n/2$:
   $$\mathrm{rank}_{\mathbb{C}}\big(E(\mathrm{HAM}_{2k}^{(=k)})\big) = \mathrm{rank}_{\mathbb{R}}(J - M_{\mathrm{HAM}_{2k}^{(=k)}}) = \mathrm{rank}_{\mathbb{R}}(M_{\mathrm{HAM}_{2k}^{(=k)}}) = 2^{2k - 1} = 2^{n - 1}.$$

**Proof.**
By Lemma 2.1(4), it suffices to bound $\mathrm{rank}_{\mathbb{R}}(M_f) = 2^n - \sum_{m \in Z} \binom{n}{m}$, where $Z = \{m \in \{0, \dots, n\} : \lambda(m) = 0\}$.

**Part 3 ($f = \mathrm{HAM}_{2k}^{(=k)}$):** By Lemma 2.2(9), $Z = \{1, 3, 5, \dots, 2k - 1\}$, so $\sum_{m \in Z} \binom{2k}{m} = 2^{2k - 1}$, giving $\mathrm{rank}_{\mathbb{R}}(M_{\mathrm{HAM}_{2k}^{(=k)}}) = 2^{2k} - 2^{2k - 1} = 2^{2k - 1}$.

**Part 1 ($f = \mathrm{HAM}_n^{(a)}$, $0 \le a \le n - 1$):**
By Lemma 2.1(4) and Lemma 2.2(8), $F(a, n; 0) \ge 1$, $F(a, n; 1) = \binom{n - 1}{a} \ge 1$, and $F(a, n; n) = (-1)^a \binom{n - 1}{a} \neq 0$, so $Z \subseteq \{2, 3, \dots, n - 1\}$.
(For $n \in \{1, 2\}$, $Z = \emptyset$, so $\mathrm{rank} = 2^n$, which equals $2$ for $n = 1$ and $4 = 2^1 + 2$ for $n = 2$.)
For $n \ge 3$, since $F(a, n; m) = G(a, n - 1; m - 1)$ for $1 \le m \le n$, Lemma 2.2(7) implies $Z$ is an independent set in $\{2, \dots, n - 1\}$.

Recall that $\sum_{m \text{ even}} \binom{n}{m} = \sum_{m \text{ odd}} \binom{n}{m} = 2^{n - 1}$, that $\binom{n}{0} < \binom{n}{1} < \dots < \binom{n}{\lfloor n/2 \rfloor}$ is strictly increasing, and that $\binom{n}{\lceil n/2 \rceil} > \dots > \binom{n}{n}$ is strictly decreasing.

- **Case 1a: $n = 2k$ is even ($k \ge 2$).**
  - If $k \in Z$, then $k - 1, k + 1 \notin Z$. Applying Lemma 2.3 to $Z \cap \{2, \dots, k - 2\}$ (increasing) and $Z \cap \{k + 2, \dots, 2k - 1\}$ (decreasing) gives
    $$\sum_{m \in Z} \binom{2k}{m} \le \binom{2k}{k} + \sum_{\substack{2 \le m \le k - 2 \\ m \equiv k \pmod 2}} \binom{2k}{m} + \sum_{\substack{k + 2 \le m \le 2k - 1 \\ m \equiv k \pmod 2}} \binom{2k}{m} = \sum_{\substack{2 \le m \le 2k - 1 \\ m \equiv k \pmod 2}} \binom{2k}{m}.$$
    If $k$ is even, this omits $m = 0$ and $m = 2k$ from all even indices, so it equals $2^{n - 1} - 2$. If $k$ is odd, this omits $m = 1$ from all odd indices, so it equals $2^{n - 1} - n \le 2^{n - 1} - 4 < 2^{n - 1} - 2$.
  - If $k \notin Z$, applying Lemma 2.3 to $Z \cap \{2, \dots, k - 1\}$ and $Z \cap \{k + 1, \dots, 2k - 1\}$ gives
    $$\sum_{m \in Z} \binom{2k}{m} \le \sum_{\substack{2 \le m \le 2k - 1 \\ m \equiv k - 1 \pmod 2}} \binom{2k}{m}.$$
    If $k - 1$ is even, this omits $m = 0$ and $m = 2k$, giving $2^{n - 1} - 2$. If $k - 1$ is odd, this omits $m = 1$, giving $2^{n - 1} - n \le 2^{n - 1} - 4 < 2^{n - 1} - 2$.

  Hence $\sum_{m \in Z} \binom{n}{m} \le 2^{n - 1} - 2$, so $\mathrm{rank}_{\mathbb{R}}(M_{\mathrm{HAM}_n^{(a)}}) \ge 2^{n - 1} + 2$.

- **Case 1b: $n = 2k + 1$ is odd ($k \ge 1$).**
  Since $Z$ is an independent set, at most one of $k, k + 1$ belongs to $Z$.
  - If $k \notin Z$, applying Lemma 2.3 to $Z \cap \{2, \dots, k - 1\}$ (increasing) and $Z \cap \{k + 1, \dots, 2k\}$ (decreasing) gives
    $$\sum_{m \in Z} \binom{2k + 1}{m} \le \sum_{\substack{2 \le m \le 2k \\ m \equiv k + 1 \pmod 2}} \binom{2k + 1}{m}.$$
    If $k + 1$ is even, this omits $m = 0$, giving $2^{n - 1} - 1$. If $k + 1$ is odd, this omits $m = 1$ and $m = n$, giving $2^{n - 1} - n - 1 < 2^{n - 1} - 1$.
  - If $k \in Z$ (vacuous for $k = 1$, since $Z \subseteq \{2, \dots, 2k\}$; for $k \ge 2$, $k + 1 \notin Z$), applying Lemma 2.3 to $Z \cap \{2, \dots, k\}$ and $Z \cap \{k + 2, \dots, 2k\}$ gives
    $$\sum_{m \in Z} \binom{2k + 1}{m} \le \sum_{\substack{2 \le m \le 2k \\ m \equiv k \pmod 2}} \binom{2k + 1}{m},$$
    which omits $m = 0$ (if $k$ is even, giving $2^{n - 1} - 1$) or $m = 1, n$ (if $k$ is odd, giving $2^{n - 1} - n - 1$).

  Hence $\sum_{m \in Z} \binom{n}{m} \le 2^{n - 1} - 1$, so $\mathrm{rank}_{\mathbb{R}}(M_{\mathrm{HAM}_n^{(a)}}) \ge 2^{n - 1} + 1$.
  (At $a = k$, Lemma 2.2(8, 9) shows $F(k, 2k + 1; m) = G(k, 2k; m - 1) = 0$ iff $m \in \{2, 4, \dots, 2k\}$, giving $\mathrm{rank} = 2^{2k} + 1$.)

**Part 2 ($f = \mathrm{HAM}_n^{(=a)}$, $0 \le a \le n$, NOT ($n$ even and $a = n/2$)):**
By Lemma 2.2(2, 7), $0, n \notin Z$, so $Z \subseteq \{1, 2, \dots, n - 1\}$ is an independent set. (For $n = 1$, $Z = \emptyset$ and $\mathrm{rank} = 2 = 2^0 + 1$.)

- **Case 2a: $n = 2k + 1$ is odd ($k \ge 1$).**
  Since $Z$ cannot contain both $k$ and $k + 1$, applying Lemma 2.3 identically to Case 1b on $\{1, \dots, 2k\}$ yields:
  - If $k \notin Z$: $\sum_{m \in Z} \binom{n}{m} \le \sum_{1 \le m \le 2k, \, m \equiv k + 1 \pmod 2} \binom{n}{m}$, which omits $m = 0$ (if $k + 1$ is even) or $m = n$ (if $k + 1$ is odd), so in both parities it is $\le 2^{n - 1} - 1$.
  - If $k \in Z$: $\sum_{m \in Z} \binom{n}{m} \le \sum_{1 \le m \le 2k, \, m \equiv k \pmod 2} \binom{n}{m}$, which omits $m = 0$ (if $k$ is even) or $m = n$ (if $k$ is odd), again $\le 2^{n - 1} - 1$.

  Hence $\mathrm{rank}_{\mathbb{R}}(M_{\mathrm{HAM}_n^{(=a)}}) \ge 2^{n - 1} + 1$.

- **Case 2b: $n = 2k$ is even ($k \ge 1$) and $a \neq k$.**
  For $k = 1$ ($n = 2$), $a \in \{0, 2\}$ has $G(a, 2; 1) = \binom{1}{a} - \binom{1}{a - 1} \in \{1, -1\} \neq 0$, so $Z = \emptyset$ and $\mathrm{rank} = 4 > 2$.
  For $k \ge 2$, we analyze whether $k \in Z$:
  - If $k \in Z$ and $k$ is even, OR $k \notin Z$ and $k$ is odd: applying Lemma 2.3 on $\{1, \dots, k - 2\}$ and $\{k + 2, \dots, 2k - 1\}$ (resp. $\{1, \dots, k - 1\}$ and $\{k + 1, \dots, 2k - 1\}$) yields $\sum_{m \in Z} \binom{2k}{m} \le \sum_{2 \le m \le 2k - 2, \, m \text{ even}} \binom{2k}{m} = 2^{n - 1} - 2 < 2^{n - 1}$.
  - If $k \in Z$ and $k$ is odd: then $Z \cap \{1, \dots, k - 2\}$ (of **odd** length $k - 2$) and $Z \cap \{k + 2, \dots, 2k - 1\}$ (of **odd** length $k - 2$) each satisfy Lemma 2.3, giving $\sum_{m \in Z} \binom{2k}{m} \le \sum_{m \text{ odd}} \binom{2k}{m} = 2^{n - 1}$, with equality **if and only if** $Z = \{1, 3, 5, \dots, 2k - 1\}$.
  - If $k \notin Z$ and $k$ is even: then $Z \cap \{1, \dots, k - 1\}$ (of **odd** length $k - 1$) and $Z \cap \{k + 1, \dots, 2k - 1\}$ (of **odd** length $k - 1$) each satisfy Lemma 2.3, giving $\sum_{m \in Z} \binom{2k}{m} \le \sum_{m \text{ odd}} \binom{2k}{m} = 2^{n - 1}$, with equality **if and only if** $Z = \{1, 3, 5, \dots, 2k - 1\}$.

  Finally, can $Z = \{1, 3, 5, \dots, 2k - 1\}$ when $a \neq k$? Let $a' := \min(a, 2k - a) \le k - 1$. By Lemma 2.2(3), $G(a, 2k; m) = 0 \iff G(a', 2k; m) = 0$. By Lemma 2.2(5), $G(a', 2k; m)$ is a nonzero polynomial in $m$ of degree $a' \le k - 1$, so it has at most $k - 1$ roots and CANNOT vanish on the $k$-element set $\{1, 3, 5, \dots, 2k - 1\}$. Thus $Z \neq \{1, 3, \dots, 2k - 1\}$, forcing $\sum_{m \in Z} \binom{2k}{m} \le 2^{n - 1} - 1$ and $\mathrm{rank}_{\mathbb{R}}(M_{\mathrm{HAM}_n^{(=a)}}) \ge 2^{n - 1} + 1$. $\square$

---

## Section 3: Exact Deterministic Lower Bound ($D$)

### Lemma 3.1 (Two-Sided Leaf Monochromaticity)
In any deterministic protocol $\Pi$ for $f : X \times Y \to \{0, 1\}$ in which both Alice and Bob learn $f(x, y)$, the set of input pairs $R_s = A_s \times B_s$ reaching any leaf $s$ is monochromatic for $f$.

**Proof.** At leaf $s$, Alice outputs a function $\alpha_s(x)$ of $(x, s)$ and Bob outputs a function $\beta_s(y)$ of $(y, s)$ such that $\alpha_s(x) = f(x, y) = \beta_s(y)$ for all $(x, y) \in A_s \times B_s$. For any $(x, y), (x', y') \in A_s \times B_s$, we also have $(x, y') \in A_s \times B_s$, so $f(x, y) = \alpha_s(x) = f(x, y') = \beta_s(y') = f(x', y')$. $\square$

### Theorem 3.2 (Two-Sided Rank-Sum Bound)
For every Boolean function $f : X \times Y \to \{0, 1\}$,
$$2^{D(f)} \ge \mathrm{rank}_{\mathbb{R}}(M_f) + \mathrm{rank}_{\mathbb{R}}(J - M_f).$$

**Proof.** A deterministic protocol of depth $d = D(f)$ has at most $2^d$ leaves, partitioning $X \times Y$ into $L_1$ $1$-monochromatic rectangles and $L_0$ $0$-monochromatic rectangles (by Lemma 3.1), with $L_1 + L_0 \le 2^d$. Writing $M_f$ as the sum of the $L_1$ indicator matrices of the $1$-rectangles (each of rank $1$) gives $L_1 \ge \mathrm{rank}_{\mathbb{R}}(M_f)$. Writing $J - M_f$ as the sum of the $L_0$ indicator matrices of the $0$-rectangles gives $L_0 \ge \mathrm{rank}_{\mathbb{R}}(J - M_f)$. Adding yields $2^d \ge L_1 + L_0 \ge \mathrm{rank}_{\mathbb{R}}(M_f) + \mathrm{rank}_{\mathbb{R}}(J - M_f)$. $\square$

### Corollary 3.3 (Deterministic Lower Bounds)
Combining Theorem 2.4 and Theorem 3.2:
1. For every $n \ge 1$ and $0 \le a \le n - 1$: $2^{D(\mathrm{HAM}_n^{(a)})} \ge 2(2^{n - 1} + 1) = 2^n + 2 > 2^n \implies D(\mathrm{HAM}_n^{(a)}) \ge n + 1$.
2. For every $n \ge 1$ and $0 \le a \le n$ except ($n$ even and $a = n/2$): $2^{D(\mathrm{HAM}_n^{(=a)})} \ge 2(2^{n - 1} + 1) = 2^n + 2 > 2^n \implies D(\mathrm{HAM}_n^{(=a)}) \ge n + 1$.
3. For every even $n = 2k \ge 2$ and $a = k$: $2^{D(\mathrm{HAM}_{2k}^{(=k)})} \ge 2 \cdot 2^{n - 1} = 2^n \implies D(\mathrm{HAM}_{2k}^{(=k)}) \ge n$.

*(Note: Theorem 4.2 below also implies Corollary 3.3 via $D(f) \ge C^*(f)$, giving two independent proofs of the deterministic lower bounds.)*

---

## Section 4: Unified Operator-Product Eigenvalue Lower Bounds for $C^*$ and $Q^*$

We prove a single algebraic amplification lemma and apply it to both exact adaptive LOCC ($C^*$) and exact quantum-channel ($Q^*$) protocols.

### Lemma 4.1 (Operator-Product Rank Amplification)
Let $f : X \times Y \to \{0, 1\}$, and let $E(f) = J + (i - 1) M_f \in \mathbb{C}^{|X| \times |Y|}$ have complex rank $r := \mathrm{rank}_{\mathbb{C}}(E(f)) \ge 1$. Suppose $\mathcal{H}_A, \mathcal{H}_B$ are finite-dimensional Hilbert spaces, $|\Phi\rangle \in \mathcal{H}_A \otimes \mathcal{H}_B$ is a unit vector of Schmidt rank $R \ge 1$, and for each $(x, y) \in X \times Y$ there exists a linear operator $M(x, y) \in \mathrm{End}(\mathcal{H}_A \otimes \mathcal{H}_B)$ of the form
$$M(x, y) = \sum_{\alpha = 1}^K C_\alpha(x) \otimes D_\alpha(y), \qquad C_\alpha(x) \in \mathrm{End}(\mathcal{H}_A), \quad D_\alpha(y) \in \mathrm{End}(\mathcal{H}_B),$$
such that
$$M(x, y) |\Phi\rangle = i^{f(x, y)} |\Phi\rangle \qquad \forall (x, y) \in X \times Y.$$
Then $K \ge \mathrm{rank}_{\mathbb{C}}(E(f))$.

**Proof.** Fix any integer $m \ge 1$. For any $\vec{x} = (x^{(1)}, \dots, x^{(m)}) \in X^m$ and $\vec{y} = (y^{(1)}, \dots, y^{(m)}) \in Y^m$, applying $M(x^{(1)}, y^{(1)}), \dots, M(x^{(m)}, y^{(m)})$ successively to $|\Phi\rangle$ yields
$$M(x^{(m)}, y^{(m)}) \cdots M(x^{(1)}, y^{(1)}) |\Phi\rangle = \left(\prod_{t = 1}^m i^{f(x^{(t)}, y^{(t)})}\right) |\Phi\rangle = (E(f)^{\otimes m})_{\vec{x}, \vec{y}} \, |\Phi\rangle.$$
Taking the inner product with $\langle \Phi |$ (using $\langle \Phi | \Phi \rangle = 1$), expanding the $m$-fold product of sums, and substituting a Schmidt decomposition $|\Phi\rangle = \sum_{u = 1}^R \lambda_u |a_u\rangle_A \otimes |b_u\rangle_B$, we obtain
$$(E(f)^{\otimes m})_{\vec{x}, \vec{y}} = \sum_{\vec{\alpha} \in [K]^m} \sum_{u = 1}^R \sum_{v = 1}^R \underbrace{\Big(\lambda_v^* \lambda_u \langle a_v | C_{\alpha_m}(x^{(m)}) \cdots C_{\alpha_1}(x^{(1)}) | a_u \rangle\Big)}_{p_{\vec{\alpha}, u, v}(\vec{x})} \cdot \underbrace{\Big(\langle b_v | D_{\alpha_m}(y^{(m)}) \cdots D_{\alpha_1}(y^{(1)}) | b_u \rangle\Big)}_{q_{\vec{\alpha}, u, v}(\vec{y})}.$$
This expresses the matrix $E(f)^{\otimes m}$ as a sum of $K^m R^2$ rank-$1$ matrices over $\mathbb{C}$, so
$$r^m = \mathrm{rank}_{\mathbb{C}}(E(f)^{\otimes m}) \le K^m R^2 \qquad \forall m \ge 1.$$
*(For XOR matrices $E(f) = \frac{1}{2^n} H \Lambda H$, the identity $\mathrm{rank}_{\mathbb{C}}(E(f)^{\otimes m}) = r^m$ follows directly from $E(f)^{\otimes m} = \frac{1}{2^{nm}} H^{\otimes m} \Lambda^{\otimes m} H^{\otimes m}$.)*

Suppose for contradiction that $K < r$. Since $K, r$ are positive integers, $r \ge K + 1$, so $\frac{r}{K} \ge 1 + \frac{1}{K}$. Setting $m := K R^2$ and applying Bernoulli's inequality $(1 + 1/K)^m \ge 1 + m/K$ yields
$$\left(\frac{r}{K}\right)^m \ge \left(1 + \frac{1}{K}\right)^{K R^2} \ge 1 + R^2 > R^2,$$
contradicting $r^m \le K^m R^2$. Hence $K \ge r$. $\square$

---

### Theorem 4.2 (Exact Lower Bound for Adaptive LOCC / $C^*(f)$)
Let $f : X \times Y \to \{0, 1\}$ be any non-constant Boolean function. Then every exact entanglement-assisted classical-channel protocol $\Pi$ (even with adaptive speaker order, arbitrary local quantum instruments/POVMs, and an arbitrary finite-dimensional mixed shared state) in which both Alice and Bob learn $f(x, y)$ uses at least
$$C^*(f) \ge \left\lceil \log_2 \mathrm{rank}_{\mathbb{C}}(E(f)) \right\rceil + 1$$
bits of communication in the worst case.

**Proof.** Let $\Pi$ be an exact adaptive LOCC protocol of worst-case communication $\ell$ bits, represented by a finite rooted full binary tree $\mathcal{T}_0$ of height $\le \ell$. By Section 1.2, we may assume the shared state is a finite-dimensional unit pure state $|\Phi\rangle \in \mathcal{H}_A \otimes \mathcal{H}_B$ of Schmidt rank $R \ge 1$; absorbing any finite-dimensional local ancillas (prepared in $|0\rangle$) into $\mathcal{H}_A$ and $\mathcal{H}_B$ at the outset leaves $R$ unchanged. Since $f$ is non-constant, $\ell \ge 1$ (at $\ell = 0$, no-signaling forces Alice's output to depend only on $x$ and Bob's output to depend only on $y$, making $f$ constant on $X \times Y$).

**Step 1 (Stinespring dilation of local instruments along $\mathcal{T}_0$).**
At any internal node $u$ of $\mathcal{T}_0$ with speaker $p(u) = A$, Alice's 2-outcome quantum instrument $\{\mathcal{E}_{u, 0}^{(x)}, \mathcal{E}_{u, 1}^{(x)}\}$ acts on her active local register (and implicitly as $I_{\mathrm{env}}$ on all previously attached local environment registers, whose tensor product with her active register forms $\mathcal{H}_{A, u}$). It has finite Kraus representations $\mathcal{E}_{u, b}^{(x)}(\rho) = \sum_\gamma K_{u, b, \gamma}(x) \rho K_{u, b, \gamma}(x)^\dagger$ satisfying $\sum_{b \in \{0, 1\}} \sum_\gamma K_{u, b, \gamma}(x)^\dagger K_{u, b, \gamma}(x) = I_{\mathcal{H}_{A, u}}$ (if Alice's instrument depends on earlier private classical outcomes recorded in a register of $\mathcal{H}_{A, u}$, each $K_{u, b, \gamma}(x)$ is block-diagonal on that register). Define linear maps $L_{u, b}^A(x) : \mathcal{H}_{A, u} \to \mathcal{H}_{A, ub} := \mathcal{H}_{A, u} \otimes \mathcal{H}_{\text{env}, u}^A$ for $b \in \{0, 1\}$ by
$$L_{u, b}^A(x) |\psi\rangle := \sum_\gamma \big(K_{u, b, \gamma}(x) |\psi\rangle\big) \otimes |\gamma\rangle_{\text{env}, u}^A.$$
Then
$$L_{u, 0}^A(x)^\dagger L_{u, 0}^A(x) + L_{u, 1}^A(x)^\dagger L_{u, 1}^A(x) = I_{\mathcal{H}_{A, u}}.$$
If the non-speaker Bob also applies a local CPTP map upon receiving bit $b$ at edge $(u, ub)$, its Stinespring dilation is a local isometry $V_{u, b}^B(y) : \mathcal{H}_{B, u} \to \mathcal{H}_{B, ub} := \mathcal{H}_{B, u} \otimes \mathcal{H}_{\text{env}, u}^B$ (acting as $I_{\mathrm{env}}$ on prior environment registers) satisfying $V_{u, b}^B(y)^\dagger V_{u, b}^B(y) = I_{\mathcal{H}_{B, u}}$ (if Bob does nothing, set $V_{u, b}^B(y) = I_{\mathcal{H}_{B, u}}$). Hence
$$\sum_{b \in \{0, 1\}} \big(L_{u, b}^A(x)^\dagger L_{u, b}^A(x)\big) \otimes \big(V_{u, b}^B(y)^\dagger V_{u, b}^B(y)\big) = \Big(L_{u, 0}^A(x)^\dagger L_{u, 0}^A(x) + L_{u, 1}^A(x)^\dagger L_{u, 1}^A(x)\Big) \otimes I_{\mathcal{H}_{B, u}} = I_{\mathcal{H}_{A, u}} \otimes I_{\mathcal{H}_{B, u}}.$$
Symmetrically, if $p(u) = B$, we obtain $L_{u, b}^B(y) : \mathcal{H}_{B, u} \to \mathcal{H}_{B, ub}$ satisfying $L_{u, 0}^B(y)^\dagger L_{u, 0}^B(y) + L_{u, 1}^B(y)^\dagger L_{u, 1}^B(y) = I_{\mathcal{H}_{B, u}}$ and Alice's local isometries $V_{u, b}^A(x) : \mathcal{H}_{A, u} \to \mathcal{H}_{A, ub}$ satisfying $V_{u, b}^A(x)^\dagger V_{u, b}^A(x) = I_{\mathcal{H}_{A, u}}$.

For any node $v$ of $\mathcal{T}_0$, let $A_v(x) : \mathcal{H}_A \to \mathcal{H}_{A, v}$ be the chronological composition of Alice's step maps ($L_{u, b}^A(x)$ when $p(u) = A$, and $V_{u, b}^A(x)$ when $p(u) = B$) along the path from the root to $v$, and let $B_v(y) : \mathcal{H}_B \to \mathcal{H}_{B, v}$ be the chronological composition of Bob's step maps ($L_{u, b}^B(y)$ when $p(u) = B$, and $V_{u, b}^B(y)$ when $p(u) = A$). Then the unnormalized post-transcript pure state at node $v$ (prior to tracing out local environments) is $|\psi_v(x, y)\rangle := (A_v(x) \otimes B_v(y)) |\Phi\rangle$.

**Step 2 (Pruning the last bit).**
Form a full binary tree $\mathcal{T}$ from $\mathcal{T}_0$ by removing the two child leaves $s0, s1$ of every depth-$(\ell - 1)$ internal node $s$ of $\mathcal{T}_0$. Then every leaf $s \in \mathrm{Leaves}(\mathcal{T})$ has depth $\le \ell - 1$, so
$$K := |\mathrm{Leaves}(\mathcal{T})| \le 2^{\ell - 1}.$$
By straightforward induction on the height of $\mathcal{T}$ (using $\sum_{b \in \{0,1\}} (L_{u, b}^\dagger L_{u, b}) \otimes (V_{u, b}^\dagger V_{u, b}) = I \otimes I$ at each internal node $u$), the leaf operators satisfy the exact completeness identity
$$\sum_{s \in \mathrm{Leaves}(\mathcal{T})} \big(A_s(x)^\dagger A_s(x)\big) \otimes \big(B_s(y)^\dagger B_s(y)\big) = I_{\mathcal{H}_A} \otimes I_{\mathcal{H}_B} \qquad \forall (x, y).$$

We partition $\mathrm{Leaves}(\mathcal{T}) = S_A \sqcup S_B$ and construct exact local output POVMs at every leaf $s$ of $\mathcal{T}$:
- If $s$ was already a leaf of $\mathcal{T}_0$, put $s \in S_A$ and keep Alice's leaf POVM $\{P_{s, 0}^A(x), P_{s, 1}^A(x)\}$ on $\mathcal{H}_{A, s}$ (acting as $I_{\mathrm{env}}$ on local environment registers).
- If $s$ was a depth-$(\ell - 1)$ internal node of $\mathcal{T}_0$ with speaker $p(s) = A$ (so its children $s0, s1$ are leaves of $\mathcal{T}_0$), put $s \in S_A$ and define Alice's merged POVM on $\mathcal{H}_{A, s}$ by
  $$P_{s, c}^A(x) := \sum_{b \in \{0, 1\}} L_{s, b}^A(x)^\dagger P_{sb, c}^A(x) L_{s, b}^A(x) \qquad (c \in \{0, 1\}).$$
  Then $P_{s, c}^A(x) \succeq 0$, $P_{s, 0}^A(x) + P_{s, 1}^A(x) = \sum_{b} L_{s, b}^A(x)^\dagger I L_{s, b}^A(x) = I_{\mathcal{H}_{A, s}}$, and since $|\psi_{sb}(x, y)\rangle = (L_{s, b}^A(x) \otimes V_{s, b}^B(y)) |\psi_s(x, y)\rangle$ with $V_{s, b}^B(y)^\dagger V_{s, b}^B(y) = I_{\mathcal{H}_{B, s}}$,
  $$\langle \psi_s(x, y) | \big(P_{s, 1 - f(x, y)}^A(x) \otimes I_{\mathcal{H}_{B, s}}\big) | \psi_s(x, y) \rangle = \sum_{b \in \{0, 1\}} \langle \psi_{sb}(x, y) | \big(P_{sb, 1 - f(x, y)}^A(x) \otimes I_{\mathcal{H}_{B, sb}}\big) | \psi_{sb}(x, y) \rangle = 0 + 0 = 0,$$
  because $\Pi$ errs with probability $0$ on Alice's output at both child leaves $s0, s1$.
- Symmetrically, if $s$ was a depth-$(\ell - 1)$ internal node of $\mathcal{T}_0$ with speaker $p(s) = B$, put $s \in S_B$ and define Bob's merged POVM $P_{s, c}^B(y) := \sum_{b \in \{0, 1\}} L_{s, b}^B(y)^\dagger P_{sb, c}^B(y) L_{s, b}^B(y)$ on $\mathcal{H}_{B, s}$, which satisfies $P_{s, c}^B(y) \succeq 0$, $P_{s, 0}^B(y) + P_{s, 1}^B(y) = I_{\mathcal{H}_{B, s}}$, and $\langle \psi_s(x, y) | (I_{\mathcal{H}_{A, s}} \otimes P_{s, 1 - f(x, y)}^B(y)) | \psi_s(x, y) \rangle = 0$.

**Step 3 (Phase operator and eigenvalue equation).**
For any positive semidefinite operator $Q \succeq 0$ and vector $|\psi\rangle$, $\langle \psi | Q | \psi \rangle = \|\sqrt{Q} |\psi\rangle\|^2 = 0 \implies Q |\psi\rangle = 0$.
- For every $s \in S_A$, define $Z_{s, A}(x) := P_{s, 0}^A(x) + i P_{s, 1}^A(x)$ and $Z_{s, B}(y) := I_{\mathcal{H}_{B, s}}$. Since $(P_{s, 1 - f(x, y)}^A(x) \otimes I) |\psi_s(x, y)\rangle = 0$ and $P_{s, 0}^A(x) + P_{s, 1}^A(x) = I$, we have $(P_{s, f(x, y)}^A(x) \otimes I)|\psi_s(x, y)\rangle = |\psi_s(x, y)\rangle$, hence
  $$\big(Z_{s, A}(x) \otimes Z_{s, B}(y)\big) |\psi_s(x, y)\rangle = i^{f(x, y)} |\psi_s(x, y)\rangle.$$
- Symmetrically, for every $s \in S_B$, defining $Z_{s, A}(x) := I_{\mathcal{H}_{A, s}}$ and $Z_{s, B}(y) := P_{s, 0}^B(y) + i P_{s, 1}^B(y)$ gives the exact same eigenvalue identity $(Z_{s, A}(x) \otimes Z_{s, B}(y)) |\psi_s(x, y)\rangle = i^{f(x, y)} |\psi_s(x, y)\rangle$.

Now define $M(x, y) \in \mathrm{End}(\mathcal{H}_A \otimes \mathcal{H}_B)$ by
$$M(x, y) := \sum_{s \in \mathrm{Leaves}(\mathcal{T})} \underbrace{\big(A_s(x)^\dagger Z_{s, A}(x) A_s(x)\big)}_{C_s(x)} \otimes \underbrace{\big(B_s(y)^\dagger Z_{s, B}(y) B_s(y)\big)}_{D_s(y)}.$$
Applying $M(x, y)$ to $|\Phi\rangle$ gives
$$M(x, y) |\Phi\rangle = \sum_{s \in \mathrm{Leaves}(\mathcal{T})} (A_s(x)^\dagger \otimes B_s(y)^\dagger) (Z_{s, A}(x) \otimes Z_{s, B}(y)) |\psi_s(x, y)\rangle$$
$$= i^{f(x, y)} \left(\sum_{s \in \mathrm{Leaves}(\mathcal{T})} (A_s(x)^\dagger A_s(x)) \otimes (B_s(y)^\dagger B_s(y))\right) |\Phi\rangle = i^{f(x, y)} |\Phi\rangle.$$
By Lemma 4.1, $2^{\ell - 1} \ge K \ge \mathrm{rank}_{\mathbb{C}}(E(f))$, and since $\ell - 1$ is an integer, $\ell \ge \lceil \log_2 \mathrm{rank}_{\mathbb{C}}(E(f)) \rceil + 1$. $\square$

---

### Theorem 4.3 (Exact Lower Bound for Quantum-Channel Protocols $Q^*(f)$)
Let $f : X \times Y \to \{0, 1\}$ be any non-constant Boolean function. Then every exact entanglement-assisted quantum communication protocol $\Pi$ with fixed per-round qubit counts $c_1, \dots, c_T \in \mathbb{Z}_{\ge 1}$ (arbitrary local CPTP maps/POVMs and arbitrary finite-dimensional shared state) in which both Alice and Bob learn $f(x, y)$ uses at least
$$Q^*(f) \ge \left\lceil \frac{1}{2} \log_2 \mathrm{rank}_{\mathbb{C}}(E(f)) \right\rceil + 1$$
qubits of communication.

**Proof.** Let $\Pi$ have total communication $\ell = \sum_{r=1}^T c_r$ qubits and shared unit pure state $|\Phi\rangle \in \mathcal{H}_A \otimes \mathcal{H}_B$ of finite Schmidt rank $R \ge 1$. Since $f$ is non-constant, $T \ge 1$ and $c_T \ge 1$ (no-signaling rules out $T = 0$). Without loss of generality, suppose **Bob** sends the $c_T$ qubits in the final round $T$ to Alice (if Alice sends round $T$, swap the roles of Alice and Bob below).

By Stinespring dilation (deferred measurement), purify every local CPTP map of Alice (resp. Bob) across rounds $1, \dots, T$ into a local isometry $V_r^A(x) \otimes I$ (resp. $I \otimes V_r^B(y)$) that attaches finite-dimensional local environment registers never sent across the channel. Let $\Pi'$ be the truncated execution consisting of rounds $1, \dots, T - 1$ followed by Bob's round-$T$ local isometry $V_T^B(y)$ — stopping **immediately before** Bob transmits the $c_T$-qubit message register $C_T$ to Alice. Let $\ell' := \sum_{r=1}^{T - 1} c_r = \ell - c_T \le \ell - 1$.

Let $U_{\Pi'}(x, y) : \mathcal{H}_A \otimes \mathcal{H}_B \to \mathcal{H}_A^{\text{end}} \otimes \mathcal{H}_B^{\text{end}}$ denote the overall linear map of $\Pi'$ (where $\mathcal{H}_B^{\text{end}} = C_T \otimes \mathcal{H}_B^{\text{keep}}$ includes the unsent channel register $C_T$ on Bob's side). Note:
1. **Isometry:** $U_{\Pi'}(x, y)$ is a composition of local isometries and unitary register-transfers, hence $U_{\Pi'}(x, y)^\dagger U_{\Pi'}(x, y) = I_{\mathcal{H}_A \otimes \mathcal{H}_B}$.
2. **Operator Schmidt rank $\le 2^{\ell'}$:** Each local isometry has operator Schmidt rank $1$. Each round-$r$ transfer ($1 \le r \le T - 1$) moving a $c_r$-qubit register $C_r$ from Alice to Bob is the bipartite operator
   $$T_r = \sum_{b \in \{0, 1\}^{c_r}} \big(I \otimes \langle b |_{C_r}\big) \otimes \big(|b\rangle_{C_r} \otimes I\big)$$
   (and symmetrically from Bob to Alice), which is a sum of $2^{c_r}$ tensor product operators. Since the number of product terms is sub-multiplicative under composition, $U_{\Pi'}(x, y)$ expands as
   $$U_{\Pi'}(x, y) = \sum_{j = 1}^{2^{\ell'}} A_j(x) \otimes B_j(y), \qquad A_j(x) : \mathcal{H}_A \to \mathcal{H}_A^{\text{end}}, \quad B_j(y) : \mathcal{H}_B \to \mathcal{H}_B^{\text{end}}.$$
3. **Bob already knows $f(x, y)$:** In $\Pi$, after Bob sends $C_T$ to Alice, Bob's final output POVM $\{P_0^B(y), P_1^B(y)\}$ acts solely on $\mathcal{H}_B^{\text{keep}}$, which commutes with Alice's operations on $\mathcal{H}_A^{\text{end}} \otimes C_T$. Hence on the state $|\Psi(x, y)\rangle := U_{\Pi'}(x, y) |\Phi\rangle$,
   $$\langle \Psi(x, y) | \big(I_{\mathcal{H}_A^{\text{end}}} \otimes I_{C_T} \otimes P_{1 - f(x, y)}^B(y)\big) | \Psi(x, y) \rangle = 0.$$
   Defining $Z_B(y) := I_{C_T} \otimes \big(P_0^B(y) + i P_1^B(y)\big) \in \mathrm{End}(\mathcal{H}_B^{\text{end}})$, positive semidefiniteness of $P_{1 - f(x, y)}^B(y)$ and $P_0^B(y) + P_1^B(y) = I$ imply
   $$\big(I_{\mathcal{H}_A^{\text{end}}} \otimes Z_B(y)\big) U_{\Pi'}(x, y) |\Phi\rangle = i^{f(x, y)} U_{\Pi'}(x, y) |\Phi\rangle.$$

Now define $M(x, y) := U_{\Pi'}(x, y)^\dagger \big(I_{\mathcal{H}_A^{\text{end}}} \otimes Z_B(y)\big) U_{\Pi'}(x, y) \in \mathrm{End}(\mathcal{H}_A \otimes \mathcal{H}_B)$. Then:
- $M(x, y) |\Phi\rangle = i^{f(x, y)} U_{\Pi'}(x, y)^\dagger U_{\Pi'}(x, y) |\Phi\rangle = i^{f(x, y)} |\Phi\rangle$, and
- $M(x, y) = \sum_{j = 1}^{2^{\ell'}} \sum_{j' = 1}^{2^{\ell'}} \big(A_{j'}(x)^\dagger A_j(x)\big) \otimes \big(B_{j'}(y)^\dagger Z_B(y) B_j(y)\big)$ is a sum of $K = (2^{\ell'})^2 = 4^{\ell'}$ product operators.

Applying Lemma 4.1 yields $4^{\ell'} \ge \mathrm{rank}_{\mathbb{C}}(E(f))$, so $\ell' \ge \frac{1}{2} \log_2 \mathrm{rank}_{\mathbb{C}}(E(f))$. Since $\ell' \in \mathbb{Z}_{\ge 0}$ and $c_T \ge 1$,
$$\ell = \ell' + c_T \ge \left\lceil \frac{1}{2} \log_2 \mathrm{rank}_{\mathbb{C}}(E(f)) \right\rceil + 1. \qquad \square$$

---

## Section 5: Explicit Upper-Bound Protocols and Infinite Counterexample Family to Conjecture 3

### Proposition 5.1 (Standard Upper Bounds)
For every Boolean function $f : \{0, 1\}^n \times \{0, 1\}^n \to \{0, 1\}$ ($n \ge 1$):
1. $C^*(f) \le D(f) \le n + 1$: Alice sends $x \in \{0, 1\}^n$ ($n$ bits); Bob computes $f(x, y)$ and sends $f(x, y)$ ($1$ bit) back to Alice.
2. $Q^*(f) \le \lceil n / 2 \rceil + 1$: Let $k = \lceil n / 2 \rceil$, so $2k \ge n$. Pad $x$ with $2k - n \in \{0, 1\}$ zero bits to $\tilde{x} \in \{0, 1\}^{2k}$. Alice and Bob share $k$ EPR pairs $|\Phi^+\rangle^{\otimes k}$. In Round 1, using Bennett–Wiesner superdense coding (applying Pauli $X^{\tilde{x}_{2j-1}} Z^{\tilde{x}_{2j}}$ to her $j$-th half of $|\Phi^+\rangle$), Alice sends $k = \lceil n / 2 \rceil$ qubits to Bob. Bob measures each pair in the Bell basis to recover $x$ with certainty, computes $f(x, y)$, and in Round 2 sends $|f(x, y)\rangle$ ($1$ qubit) back to Alice. Both learn $f(x, y)$ with zero error in $\lceil n / 2 \rceil + 1$ qubits.

### Theorem 5.2 (Complement-Symmetry Reduction and Infinite Counterexample Family to Conjecture 3)
For every integer $k \ge 1$ (so $n = 2k \ge 2$ is even and $a = k = n / 2$), define $\phi : \{0, 1\}^{2k} \to \{0, 1\}^{2k - 1}$ (indexing the $2k - 1$ output coordinates by $j \in \{2, \dots, 2k\}$) by
$$\phi(z_1, z_2, \dots, z_{2k}) := (z_2 \oplus z_1, \, z_3 \oplus z_1, \, \dots, \, z_{2k} \oplus z_1), \qquad \text{i.e., } \phi(z)_j := z_j \oplus z_1.$$
Then for all $x, y \in \{0, 1\}^{2k}$:
$$\mathrm{HAM}_{2k}^{(=k)}(x, y) = \mathrm{HAM}_{2k - 1}^{(=k)}\big(\phi(x), \phi(y)\big).$$
Consequently, the following explicit deterministic protocol computes $\mathrm{HAM}_{2k}^{(=k)}(x, y)$ for **both** players in exactly $n = 2k$ bits:
- **Round 1 ($n - 1$ bits, Alice $\to$ Bob):** Alice sends $x' = \phi(x) \in \{0, 1\}^{2k - 1}$.
- **Round 2 ($1$ bit, Bob $\to$ Alice):** Bob locally computes $y' = \phi(y) \in \{0, 1\}^{2k - 1}$, evaluates $b := \mathbf{1}[\mathrm{HAM}(x', y') = k]$, and sends $b$ to Alice. Both players output $b$.

Thus $C^*(\mathrm{HAM}_{2k}^{(=k)}) \le D(\mathrm{HAM}_{2k}^{(=k)}) \le 2k = n < n + 1$ for **every** even $n = 2k \ge 2$, refuting Conjecture 3 on an infinite family of arbitrarily large input sizes.

**Proof.** Let $x' = \phi(x)$ and $y' = \phi(y)$. For each $j \in \{2, \dots, 2k\}$,
$$x'_j \oplus y'_j = (x_j \oplus x_1) \oplus (y_j \oplus y_1) = (x_j \oplus y_j) \oplus (x_1 \oplus y_1).$$
- If $x_1 = y_1$ (so $x_1 \oplus y_1 = 0$), then $x_j \oplus y_j = x'_j \oplus y'_j$ for all $j \ge 2$, so $\mathrm{HAM}(x, y) = 0 + \mathrm{HAM}(x', y') = \mathrm{HAM}(x', y')$.
- If $x_1 \neq y_1$ (so $x_1 \oplus y_1 = 1$), then $x_j \oplus y_j = 1 - (x'_j \oplus y'_j)$ for all $j \ge 2$, so $\mathrm{HAM}(x, y) = 1 + \big((2k - 1) - \mathrm{HAM}(x', y')\big) = 2k - \mathrm{HAM}(x', y')$.

In both cases, $\mathrm{HAM}(x, y) = k \iff \mathrm{HAM}(x', y') = k$. The protocol transmits $(2k - 1) + 1 = 2k = n$ bits and both players output the exact value. $\square$

---

## Section 6: Proof of Theorem 0.1 (Assembly of All Four Conjectures)

Let $n \ge 1$. For any integer $r \ge 2^{n - 1} + 1$:
- $\log_2 r > n - 1 \implies \lceil \log_2 r \rceil \ge n$.
- $\frac{1}{2} \log_2 r > \frac{n - 1}{2}$, so since $\lceil \frac{1}{2} \log_2 r \rceil$ is an integer:
  - if $n = 2k$ is even, $\frac{n - 1}{2} = k - \frac{1}{2} \implies \lceil \frac{1}{2} \log_2 r \rceil \ge k = \lceil n / 2 \rceil$;
  - if $n = 2k + 1$ is odd, $\frac{n - 1}{2} = k \implies \lceil \frac{1}{2} \log_2 r \rceil \ge k + 1 = \lceil n / 2 \rceil$.
  Thus in all cases $\lceil \frac{1}{2} \log_2 r \rceil \ge \lceil n / 2 \rceil$.

Now apply Theorem 2.4, Theorems 4.2 and 4.3, Proposition 5.1, and Theorem 5.2:

1. **$\mathrm{HAM}_n^{(a)}$ ($0 \le a \le n - 1$, Conjectures 1 and 2):**
   By Theorem 2.4(1), $r = \mathrm{rank}_{\mathbb{C}}(E(\mathrm{HAM}_n^{(a)})) \ge 2^{n - 1} + 1$.
   - By Theorem 4.2 and Proposition 5.1(1): $n + 1 \le C^*(\mathrm{HAM}_n^{(a)}) \le D(\mathrm{HAM}_n^{(a)}) \le n + 1$ (with Corollary 3.3 giving an independent proof of $D \ge n + 1$). Hence $D(\mathrm{HAM}_n^{(a)}) = C^*(\mathrm{HAM}_n^{(a)}) = n + 1$.
   - By Theorem 4.3 and Proposition 5.1(2): $\lceil n / 2 \rceil + 1 \le Q^*(\mathrm{HAM}_n^{(a)}) \le \lceil n / 2 \rceil + 1$. Hence $Q^*(\mathrm{HAM}_n^{(a)}) = \lceil n / 2 \rceil + 1$.

2. **$\mathrm{HAM}_n^{(=a)}$ ($0 \le a \le n$, NOT ($n$ even and $a = n/2$), Conjectures 3 and 4):**
   By Theorem 2.4(2), $r = \mathrm{rank}_{\mathbb{C}}(E(\mathrm{HAM}_n^{(=a)})) \ge 2^{n - 1} + 1$.
   - By Theorem 4.2 and Proposition 5.1(1): $D(\mathrm{HAM}_n^{(=a)}) = C^*(\mathrm{HAM}_n^{(=a)}) = n + 1$.
   - By Theorem 4.3 and Proposition 5.1(2): $Q^*(\mathrm{HAM}_n^{(=a)}) = \lceil n / 2 \rceil + 1$.

3. **$\mathrm{HAM}_{2k}^{(=k)}$ ($n = 2k \ge 2$ even, $a = k = n/2$, Conjectures 3 and 4):**
   By Theorem 2.4(3), $r = \mathrm{rank}_{\mathbb{C}}(E(\mathrm{HAM}_{2k}^{(=k)})) = 2^{n - 1}$.
   - By Theorem 4.2: $C^*(\mathrm{HAM}_{2k}^{(=k)}) \ge \lceil \log_2(2^{n - 1}) \rceil + 1 = n$. Combined with Theorem 5.2 ($C^* \le D \le n$), we obtain $D(\mathrm{HAM}_{2k}^{(=k)}) = C^*(\mathrm{HAM}_{2k}^{(=k)}) = n$.
   - By Theorem 4.3: $Q^*(\mathrm{HAM}_{2k}^{(=k)}) \ge \lceil \frac{1}{2} \log_2(2^{n - 1}) \rceil + 1 = \lceil k - \frac{1}{2} \rceil + 1 = k + 1 = \frac{n}{2} + 1$. Combined with Proposition 5.1(2), $Q^*(\mathrm{HAM}_{2k}^{(=k)}) = \frac{n}{2} + 1$. $\square$

---

## Section 7: Exact Computational Verification

The pure-stdlib exact-arithmetic script `targets/ambainis-cs0411076-ham-exact-cc/verify.py` (using only exact `int` and `fractions.Fraction`, with zero floating-point or complex types) independently checks:
1. All Krawtchouk identities of Lemma 2.2 (endpoints, symmetry, duality, 3-term recurrence, non-adjacency of integer zeros, $F(a, n; m) = G(a, n - 1; m - 1)$, and exact midpoint evaluation) for all $1 \le n \le 30$.
2. Lemma 2.3 (greedy monotone independent set bound and strict odd-length uniqueness) exhaustively over all independent sets for $1 \le r \le 14$.
3. Explicit Hadamard diagonalization $H M H = 2^n \Lambda$ and direct Gaussian-elimination verification of $\mathrm{rank}_{\mathbb{Q}}(M_f) = \mathrm{rank}_{\mathbb{Q}}(J - M_f) = \mathrm{rank}_{\mathbb{Q}(i)}(E(f))$ for all $1 \le n \le 5$ and all $a$.
4. Theorem 2.4 sharp spectral rank bounds for all $1 \le n \le 40$ and all $a$.
5. Exhaustive exact deterministic protocol-tree computation of $D(\mathrm{HAM}_n^{(a)})$ and $D(\mathrm{HAM}_n^{(=a)})$ for all $n \in \{1, 2, 3\}$ and all $a$.
6. Exhaustive simulation of the explicit $n$-bit counterexample protocol to Conjecture 3 (Theorem 5.2) on all $2^n \times 2^n$ input pairs for $n \in \{2, 4, 6, 8\}$.
7. Exact $\mathbb{Q}(i)$ verification of the LOCC completeness identity, adaptive $S_A \sqcup S_B$ operator-product eigenvalue equation $M(x, y)|\Phi\rangle = i^{f(x, y)}|\Phi\rangle$, and Bennett–Wiesner superdense-coding encoding/decoding and operator Schmidt rank.
