# Counterexample: Branching Bisimulation Does Not Imply Weak Bisimulation or a Commuting Lumping Diagram for Markov Reward Chains

- **Problem:** Nikola Trčka, *Strong, Weak and Branching Bisimulation for Transition Systems and Markov Reward Chains: A Unifying Matrix Approach*, *QFM'09*, *EPTCS* **13**, pp. 55–65, 2009 (`doi:10.4204/EPTCS.13.5`, `arXiv:0912.1902`, Section 4 (Markov Reward Chains), Definition 4.4, p. 64).
- **Result (Negative — Finite Counterexample):** Definition 4.4 (Branching bisimulation-MRC) does **not** imply Definition 4.3 (Weak bisimulation-MRC) for Markov reward chains (even on a 3-state MRC with strictly positive initial probabilities $\sigma$, strictly positive rewards $\rho$, and nonzero slow generator $Q_s$, and likewise on a 4-state MRC where additionally $\Pi^{(V)} Q_f V \neq 0$), and admits **no** commuting lumping diagram onto the quotient state space induced by $V$. (As a contrast remark, when $Q_f$ is irreducible, branching bisimulation does imply weak bisimulation trivially.)
- **Classification:** `counterexample, verified by exact computation`.
- **Verification script:** [verify.py](verify.py) (independently verified pure-integer exact rational verifier, `ast`/`signal`/`sys` only, `496` lines, `17,438` B, `5,179` AST nodes, `2` exact `//` ops at line `126`, SHA-256 `b110a83a3dac7f3c681d80260e96b04818ad5e1d09c51e20e1229822a184a6ff`, exit `0`, `OVERALL=PASS`). Verified scope: pure-integer reduced `(num, den)` exact rational verification (`ast`/`signal`/`sys` only) of generator/stochastic axioms, $Q^2 = -rQ$ and $(Q_f - \Pi)$ explicit rational inverse uniqueness identities for ergodic projections, a negative check showing the rank-$1$ matrix $P$ (every row $(0, 0, 1, 0)$) yields singular $Q_f - P$, all three branching-bisimulation equations across multiple/parametric distributors $U$, simultaneous failure of all three weak-bisimulation equations, the $t = 0^+$ commuting-diagram obstruction, the 4-state $\Pi^{(V)} Q_f V \neq 0$ variant, the $Q_s = 0$ variant, and an irreducible-$Q_f$ negative control (with $(Q_{\mathrm{irr}} - \Pi_{\mathrm{irr}})$ inverse check).

---

## 1. Exact Definitions

All definitions follow Trčka (*EPTCS* **13**, 2009, `arXiv:0912.1902`, Section 4, pp. 62–64):

1. **Generator matrix:** A square matrix $Q \in \mathbb{R}^{n \times n}$ whose off-diagonal entries are nonnegative and whose row sums equal $0$ ($Q \mathbf{1} = 0$).
2. **Markov reward chain with fast transitions:** A tuple $(\sigma, Q_s, Q_f, \rho)$ where $\sigma \in \mathbb{R}^{1 \times n}$ is a stochastic initial probability row vector, $Q_s, Q_f \in \mathbb{R}^{n \times n}$ are generator matrices (giving $Q = Q_s + \tau Q_f$ for parameter $\tau > 0$), and $\rho \in \mathbb{R}^{n \times 1}$ is a state reward column vector (Definition 4.1, p. 62 allows arbitrary real entries; our counterexamples use strictly positive rewards, satisfying both $\mathbb{R}^{n \times 1}$ and $\mathbb{R}_{\ge 0}^{n \times 1}$).
3. **Collector and distributor matrices:** A collector matrix $V \in \{0, 1\}^{n \times N}$ ($n \ge N$) partitions $\{1, \dots, n\}$ into $N$ nonempty blocks (each row has exactly one $1$, so $V \mathbf{1} = \mathbf{1}$). A distributor matrix $U \in \mathbb{R}^{N \times n}$ for $V$ satisfies $U \mathbf{1} = \mathbf{1}$ and $U V = I^N$. (In fact, our counterexamples work uniformly for **every** real matrix $U \in \mathbb{R}^{N \times n}$ with $U \mathbf{1} = \mathbf{1}$ and $U V = I^N$, whether entrywise nonnegative or not.)
4. **Ergodic projections:** $\Pi := \lim_{t \to \infty} e^{Q_f t}$ is the ergodic projection at zero of $Q_f$. The matrix $Q_f^{(V)}$ is obtained from the Hadamard product $Q_f \sqcap V V^\top$ (retaining only intra-block off-diagonal entries of $Q_f$) by adjusting its diagonal so each row sums to $0$, turning it into a generator matrix; $\Pi^{(V)} := \lim_{t \to \infty} e^{Q_f^{(V)} t}$ is its ergodic projection at zero.
5. **Weak bisimulation-MRC (Definition 4.3, p. 63):** $V$ is a weak bisimulation on $(\sigma, Q_s, Q_f, \rho)$ if for some distributor $U$ for $V$,
   $$V U \Pi V = \Pi V, \qquad V U \Pi Q_s \Pi V = \Pi Q_s \Pi V, \qquad V U \Pi \rho = \Pi \rho. \tag{W}$$
6. **Branching bisimulation-MRC (Definition 4.4, p. 64):** $V$ is a branching bisimulation on $(\sigma, Q_s, Q_f, \rho)$ if for some distributor $U$ for $V$,
   $$V U \Pi^{(V)} Q_f V = \Pi^{(V)} Q_f V, \qquad V U \Pi^{(V)} Q_s V = \Pi^{(V)} Q_s V, \qquad V U \Pi^{(V)} \rho = \Pi^{(V)} \rho. \tag{B}$$
   *(Note: on the RHS of the first equation in Definition 4.4, p. 64, the compiled VoR PDF prints $\Pi_V$, a harmless typo for $\Pi^{(V)}$, which appears in the other five positions.)*

*Key row-equality lemma:* For any matrix $M \in \mathbb{R}^{n \times k}$ and any matrix $U \in \mathbb{R}^{N \times n}$, if rows $i$ and $j$ of the collector $V$ are equal (i.e., states $s_i$ and $s_j$ belong to the same block of $V$), then rows $i$ and $j$ of $V U M$ are equal: $e_i^\top (V U M) = (e_i^\top V) U M = (e_j^\top V) U M = e_j^\top (V U M)$. Conversely, if rows $i$ and $j$ of $M$ are **unequal**, then **no** matrix $U$ satisfies $V U M = M$.

---

## 2. Main 3-State Counterexample (Strictly Positive $\sigma, \rho$, Nonzero $Q_s$)

Consider the 3-state MRC $(\sigma, Q_s, Q_f, \rho)$ and collector $V \in \{0, 1\}^{3 \times 2}$ partitioning $\{s_1, s_2, s_3\}$ into blocks $\{s_1, s_2\}$ and $\{s_3\}$:
$$\sigma = \begin{pmatrix} 1/3 & 1/3 & 1/3 \end{pmatrix}, \quad
Q_f = \begin{pmatrix} -2 & 1 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}, \quad
Q_s = \begin{pmatrix} 0 & 0 & 0 \\ 0 & -1 & 1 \\ 0 & 1 & -1 \end{pmatrix}, \quad
\rho = \begin{pmatrix} 1 \\ 1 \\ 2 \end{pmatrix}, \quad
V = \begin{pmatrix} 1 & 0 \\ 1 & 0 \\ 0 & 1 \end{pmatrix}.$$

Every entry of $\sigma$ and $\rho$ is strictly positive, $\sigma \mathbf{1} = 1$, $Q_f$ and $Q_s$ are valid generator matrices (off-diagonals $\ge 0$, row sums $= 0$), and $V$ is a valid collector matrix ($V \mathbf{1} = \mathbf{1}$, nonempty blocks). (Setting $Q_s = 0$, $\rho = (0, 0, 1)^\top$, or $\sigma = (1, 0, 0)$ yields an even simpler instance with the same failure on $\Pi V$ and $\Pi \rho$; keeping $Q_s \neq 0$ and strictly positive $\sigma, \rho$ makes all three equations of `(W)` fail simultaneously.)

### 2.1 Exact Computation of $Q_f^{(V)}$, $\Pi^{(V)}$, and Verification of `(B)`

Retaining only intra-block off-diagonal entries of $Q_f$ (namely entry $(1, 2) = 1$, discarding cross-block entry $(1, 3) = 1$) and adjusting the diagonal gives
$$Q_f^{(V)} = \begin{pmatrix} -1 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}.$$
Direct multiplication yields $(Q_f^{(V)})^2 = -Q_f^{(V)}$, and by induction $(Q_f^{(V)})^k = (-1)^{k-1} Q_f^{(V)}$ for every $k \ge 1$. Therefore, for all $t \ge 0$,
$$e^{Q_f^{(V)} t} = I + \sum_{k=1}^{\infty} \frac{t^k}{k!} (-1)^{k-1} Q_f^{(V)} = I + (1 - e^{-t}) Q_f^{(V)},$$
and taking $t \to \infty$ gives the exact ergodic projection
$$\Pi^{(V)} = I + Q_f^{(V)} = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$
(Indeed $\Pi^{(V)} Q_f^{(V)} = Q_f^{(V)} \Pi^{(V)} = 0$ and $(\Pi^{(V)})^2 = \Pi^{(V)}$.) Now compute the three matrices in `(B)`:
$$Q_f V = \begin{pmatrix} -1 & 1 \\ 0 & 0 \\ 0 & 0 \end{pmatrix} \implies \Pi^{(V)} Q_f V = \begin{pmatrix} 0 & 0 \\ 0 & 0 \\ 0 & 0 \end{pmatrix},$$
$$Q_s V = \begin{pmatrix} 0 & 0 \\ -1 & 1 \\ 1 & -1 \end{pmatrix} \implies \Pi^{(V)} Q_s V = \begin{pmatrix} -1 & 1 \\ -1 & 1 \\ 1 & -1 \end{pmatrix}, \qquad
\Pi^{(V)} \rho = \begin{pmatrix} 1 \\ 1 \\ 2 \end{pmatrix}.$$
The general distributor $U \in \mathbb{R}^{2 \times 3}$ for $V$ (satisfying $U \mathbf{1} = \mathbf{1}$ and $U V = I^2$) is
$$U = \begin{pmatrix} u & 1 - u & 0 \\ 0 & 0 & 1 \end{pmatrix} \qquad (u \in \mathbb{R}; \text{ stochastic for } u \in [0, 1]),$$
for which $V U = \begin{pmatrix} u & 1-u & 0 \\ u & 1-u & 0 \\ 0 & 0 & 1 \end{pmatrix}$. Because rows $1$ and $2$ of $\Pi^{(V)} Q_f V$, $\Pi^{(V)} Q_s V$, and $\Pi^{(V)} \rho$ are each identical, $V U$ fixes all three matrices identically for **every** $u \in \mathbb{R}$:
$$V U \Pi^{(V)} Q_f V = \Pi^{(V)} Q_f V, \qquad V U \Pi^{(V)} Q_s V = \Pi^{(V)} Q_s V, \qquad V U \Pi^{(V)} \rho = \Pi^{(V)} \rho.$$
Hence $V$ is a branching bisimulation on $(\sigma, Q_s, Q_f, \rho)$ under Definition 4.4 (Branching bisimulation-MRC).

### 2.2 Exact Computation of $\Pi$ and Simultaneous Failure of All Three Equations in `(W)`

For the full fast generator $Q_f$, direct multiplication yields $Q_f^2 = -2 Q_f$, hence $Q_f^k = (-2)^{k-1} Q_f$ for all $k \ge 1$. Therefore, for all $t \ge 0$,
$$e^{Q_f t} = I + \frac{1 - e^{-2t}}{2} Q_f, \qquad \Pi = \lim_{t \to \infty} e^{Q_f t} = I + \frac{1}{2} Q_f = \begin{pmatrix} 0 & 1/2 & 1/2 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$
(Indeed $\Pi Q_f = Q_f \Pi = 0$ and $\Pi^2 = \Pi$.) Computing the three matrices in `(W)` gives:
$$\Pi V = \begin{pmatrix} 1/2 & 1/2 \\ 1 & 0 \\ 0 & 1 \end{pmatrix}, \qquad
\Pi Q_s \Pi V = \begin{pmatrix} 0 & 0 \\ -1 & 1 \\ 1 & -1 \end{pmatrix}, \qquad
\Pi \rho = \begin{pmatrix} 3/2 \\ 1 \\ 2 \end{pmatrix}.$$
(Checking $\Pi Q_s \Pi V$ step by step: $\Pi V$ above gives $Q_s \Pi V = \begin{pmatrix} 0 & 0 \\ -1 & 1 \\ 1 & -1 \end{pmatrix}$ because rows $2, 3$ of $\Pi$ are $e_2^\top, e_3^\top$; multiplying on the left by $\Pi$ averages rows $2$ and $3$ into row $1$, yielding $\frac{1}{2}(-1, 1) + \frac{1}{2}(1, -1) = (0, 0)$.)

In all three matrices, rows $1$ and $2$ differ:
- Row $1$ vs. row $2$ of $\Pi V$: $(1/2, 1/2) \neq (1, 0)$.
- Row $1$ vs. row $2$ of $\Pi Q_s \Pi V$: $(0, 0) \neq (-1, 1)$.
- Row $1$ vs. row $2$ of $\Pi \rho$: $3/2 \neq 1$.

By the row-equality lemma of Section 1, **no** distributor $U \in \mathbb{R}^{2 \times 3}$ satisfies *any* of the three equations of `(W)`. Thus $V$ is **not** a weak bisimulation on $(\sigma, Q_s, Q_f, \rho)$.

### 2.3 Failure of the Commuting Lumping Diagram

First, because weak bisimulation coincides with ordinary lumping on the limiting discontinuous MRC $(\sigma, \Pi e^{\Pi Q_s \Pi t}, \rho)$, the failure of `(W)` immediately shows that the limiting discontinuous MRC cannot be ordinarily lumped along $V$.

Moreover, **no** 2-state lumped MRC with fast transitions $(\sigma V, \widehat{Q}_s, \widehat{Q}_f, \widehat{\rho})$ (regardless of how a hypothetical branching-lumping operator defines $\widehat{Q}_s, \widehat{Q}_f, \widehat{\rho}$ from $Q_s, Q_f, \rho, V$) can preserve the limiting expected reward rate $R_\infty(t) := \lim_{\tau \to \infty} \sigma e^{(Q_s + \tau Q_f)t} \rho = \sigma \Pi e^{\Pi Q_s \Pi t} \rho$ across initial distributions compatible with $V$: take $\sigma_1 = (1, 0, 0)$ and $\sigma_2 = (0, 1, 0)$ (both satisfying `(B)` with the exact same $Q_s, Q_f, \rho, V$, since $\sigma$ does not appear in `(B)`). Then $\sigma_1 V = \sigma_2 V = (1, 0)$, so the two chains would map to the identical 2-state lumped chain and yield the same limiting reward at $t = 0^+$, whereas
$$\lim_{t \to 0^+} R_\infty^{(1)}(t) = \sigma_1 \Pi \rho = \frac{3}{2} \neq 1 = \sigma_2 \Pi \rho = \lim_{t \to 0^+} R_\infty^{(2)}(t).$$
Thus no commuting diagram analogous to the weak-lumping diagram exists for Definition 4.4 (Branching bisimulation-MRC).

---

## 3. 4-State Variant with $\Pi^{(V)} Q_f V \neq 0$

To confirm that the failure does not rely on $\Pi^{(V)} Q_f V = 0$, consider the 4-state MRC with blocks $\{s_1, s_2\}, \{s_3\}, \{s_4\}$:
$$\sigma = \begin{pmatrix} 1/4 & 1/4 & 1/4 & 1/4 \end{pmatrix}, \quad
Q_f = \begin{pmatrix} -4 & 1 & 1 & 2 \\ 0 & -2 & 1 & 1 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{pmatrix}, \quad
Q_s = \begin{pmatrix} 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & -1 & 1 \\ 0 & 0 & 1 & -1 \end{pmatrix}, \quad
\rho = \begin{pmatrix} 1 \\ 1 \\ 2 \\ 3 \end{pmatrix}, \quad
V = \begin{pmatrix} 1 & 0 & 0 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$

Here $Q_f^{(V)}$ retains only entry $(1, 2) = 1$ (diagonal $-1$), so $(Q_f^{(V)})^2 = -Q_f^{(V)}$ and $\Pi^{(V)} = I + Q_f^{(V)}$ sends $s_1 \mapsto s_2$ while fixing $s_2, s_3, s_4$. Hence
$$\Pi^{(V)} Q_f V = \begin{pmatrix} -2 & 1 & 1 \\ -2 & 1 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix} \neq 0, \qquad
\Pi^{(V)} Q_s V = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & -1 & 1 \\ 0 & 1 & -1 \end{pmatrix}, \qquad
\Pi^{(V)} \rho = \begin{pmatrix} 1 \\ 1 \\ 2 \\ 3 \end{pmatrix}.$$
Rows $1$ and $2$ match in all three matrices, so `(B)` holds for every distributor $U \in \mathbb{R}^{3 \times 4}$ for $V$.

For the full generator $Q_f$, states $s_3$ and $s_4$ are absorbing, state $s_2$ reaches $(s_3, s_4)$ with probabilities $(1/2, 1/2)$, and state $s_1$ jumps to $(s_2, s_3, s_4)$ with probabilities $(1/4, 1/4, 2/4)$, hence reaches $(s_3, s_4)$ with probabilities $(\frac{1}{4}\cdot\frac{1}{2} + \frac{1}{4},\; \frac{1}{4}\cdot\frac{1}{2} + \frac{1}{2}) = (3/8, 5/8)$. Thus the ergodic projection is
$$\Pi = \begin{pmatrix} 0 & 0 & 3/8 & 5/8 \\ 0 & 0 & 1/2 & 1/2 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}.$$
In addition to $\Pi Q_f = Q_f \Pi = 0$, $\Pi^2 = \Pi$, and stochasticity, the matrix $Q_f - \Pi$ is upper triangular with diagonal $(-4, -2, -1, -1)$ and hence invertible (with explicit exact rational inverse verified in [verify.py](verify.py)), certifying $\mathrm{rank}(\Pi) + \mathrm{rank}(Q_f) = 4$ and uniquely pinning $\Pi = \lim_{t \to \infty} e^{Q_f t}$ alongside the hitting-probability derivation. This gives:
$$\Pi V = \begin{pmatrix} 0 & 3/8 & 5/8 \\ 0 & 1/2 & 1/2 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \qquad
\Pi Q_s \Pi V = \begin{pmatrix} 0 & 1/4 & -1/4 \\ 0 & 0 & 0 \\ 0 & -1 & 1 \\ 0 & 1 & -1 \end{pmatrix}, \qquad
\Pi \rho = \begin{pmatrix} 21/8 \\ 5/2 \\ 2 \\ 3 \end{pmatrix}.$$
Again rows $1$ and $2$ differ in all three matrices ($3/8 \neq 1/2$, $1/4 \neq 0$, $21/8 \neq 5/2$), so every equation of `(W)` fails for every distributor $U \in \mathbb{R}^{3 \times 4}$.

---

## 4. Contrast Remark: Irreducible $Q_f$

The counterexample exploits multiple closed communicating classes of $Q_f$ (yielding distinct rows in $\Pi$). If $Q_f$ is **irreducible**, then its ergodic projection has rank $1$, $\Pi = \mathbf{1} \pi$, where $\pi \in \mathbb{R}^{1 \times n}$ is the unique stationary distribution. Then for **every** collector $V$ and distributor $U$ ($U \mathbf{1} = \mathbf{1}$),
$$V U \Pi = V U \mathbf{1} \pi = V \mathbf{1} \pi = \mathbf{1} \pi = \Pi,$$
so all three equations of `(W)` hold automatically (with $\Pi Q_s \Pi V = \mathbf{1}(\pi Q_s \mathbf{1})(\pi V) = 0$ since $Q_s \mathbf{1} = 0$).
