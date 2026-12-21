# Proof: Emptiness Problems 4 and 5 Are Undecidable for Rational-Transition `LaQFA`s

## Main Theorem

**Theorem (answers `arXiv:1507.01988v2` `Automata_and_Quantum_Computing-v28.tex` L880, first open problem: NO / UNDECIDABLE).**
There is an effective (finite-time computable) transformation mapping any $k$-state one-way probabilistic finite automaton (1PFA) $\mathcal{P} = (Q_{\mathcal{P}}, \Sigma, \{A_\sigma \mid \sigma \in \tilde{\Sigma}\}, q_0, Q_a^{\mathcal{P}})$ with rational column-stochastic transition matrices $A_\sigma \in \mathbb{Q}_{\ge 0}^{k \times k}$ and any rational cutpoint $\lambda \in \mathbb{Q} \cap [0, 1]$ to a Latvian quantum finite automaton (LaQFA) $\mathcal{M}$ over $\Sigma$ with:
- finite state set $Q = \{0, \dots, n - 1\} \times \{0, \dots, M - 1\}$ ($n = 4^q \ge k + 2$, $M = 4^R$), initial state $|0, 0\rangle$, and accepting set $Q_a = Q_a^{(0)} \times \{0, \dots, M - 1\}$ where $Q_a^{(0)} = \{0, 2, 3, \dots, n/2\}$;
- for each $\sigma \in \tilde{\Sigma} = \Sigma \cup \{\cent, \dollar\}$, the two-step outcome-independent sequence $T_\sigma = (U_1, M_{\mathrm{std}}, U_{\sigma, 2}, M_{\mathrm{std}})$, where $M_{\mathrm{std}}$ is the standard-basis projective measurement $\{|i, j\rangle\langle i, j|\}$, $U_1 \in O_{nM}(\mathbb{Z}[1/2])$ is a real orthogonal matrix with entries in $\{\pm 2^{-R}, 0\}$, and $U_{\sigma, 2} \in O_{nM}(\{0, 1\})$ is a permutation matrix;
- strictly positive rational constants $\alpha, \beta \in \mathbb{Q}_{>0}$

such that for every word $w \in \Sigma^*$,
$$f_{\mathcal{M}}(w) = \frac{1}{2} + \beta \alpha^{|w|+1}\bigl(f_{\mathcal{P}}(w) - \lambda\bigr).$$
(Equivalently, choosing $Q_a = \{0\} \times \{0, \dots, M - 1\}$ gives constant term $\frac{1}{n}$ in place of $\frac{1}{2}$.)

**Corollary.** Emptiness Problems 4 ($\exists w \in \Sigma^*,\; f_{\mathcal{M}}(w) > \frac{1}{2}$) and 5 ($\exists w \in \Sigma^*,\; f_{\mathcal{M}}(w) < \frac{1}{2}$) — and likewise Problems 1–3 ($\ge, \le, =$) — are **undecidable** for `LaQFA`s with rational (in fact dyadic-rational real orthogonal) transition matrices and fixed rational cutpoint $\lambda' = \frac{1}{2}$ (and hence also for algebraic and computable transitions, and variable rational cutpoints $\lambda' \in \mathbb{Q} \cap [0, 1]$).

*Reduction to `1PFA`s:* For every $w \in \Sigma^*$, since $\alpha, \beta > 0$, we have $f_{\mathcal{M}}(w) > \frac{1}{2} \iff f_{\mathcal{P}}(w) > \lambda$ and $f_{\mathcal{M}}(w) < \frac{1}{2} \iff f_{\mathcal{P}}(w) < \lambda$ (and $f_{\mathcal{M}}(w) = \frac{1}{2} \iff f_{\mathcal{P}}(w) = \lambda$). As stated in `1507.01988v2` L870 (citing Paz 1971, Bertoni 1975, Bertoni–Mauri–Torelli 1977, Blondel–Canterini 2003), Problems 1–5 are undecidable for `1PFA`s with rational transition matrices and rational cutpoints (and Problem 5 also reduces directly to Problem 4 by replacing $Q_a^{\mathcal{P}}$ with $Q_{\mathcal{P}} \setminus Q_a^{\mathcal{P}}$ and $\lambda$ with $1 - \lambda$). Note that if a `1PFA` omits the left endmarker $\cent$ (or both endmarkers), setting $A_\cent = I_k$ (and $A_\dollar = I_k$) preserves $f_{\mathcal{P}}(w)$ identically for all $w \in \Sigma^*$ (including $w = \varepsilon$, and also on $\Sigma^+$).

---

## Proof of the Theorem

We index vectors and matrices starting at $0$, denote the standard basis of $\mathbb{Q}^n$ by $e_0, \dots, e_{n-1}$, the all-ones vector by $\mathbf{1}_n$, and the all-ones matrix by $J_n = \mathbf{1}_n \mathbf{1}_n^T$.

### Lemma 1 (Zero-sum multiplicative embedding)

For any $s \ge 1$ and $n = s + 2$, define $\iota : \mathbb{Q}^{s \times s} \to \mathbb{Q}^{n \times n}$ in block form with block sizes $(s, 1, 1)$ by
$$\iota(B) = \begin{pmatrix} B & 0 & -B\mathbf{1}_s \\ -\mathbf{1}_s^T B & 0 & \mathbf{1}_s^T B \mathbf{1}_s \\ 0 & 0 & 0 \end{pmatrix}.$$
Then for all $B, B_1, B_2 \in \mathbb{Q}^{s \times s}$:
1. $\iota(B)\mathbf{1}_n = 0$ and $\mathbf{1}_n^T \iota(B) = 0$, hence $\iota(B) J_n = J_n \iota(B) = 0$.
2. $\iota(B_1)\iota(B_2) = \iota(B_1 B_2)$.

*Proof.*
1. $\iota(B)(\mathbf{1}_s^T, 1, 1)^T = (B\mathbf{1}_s - B\mathbf{1}_s,\; -\mathbf{1}_s^T B\mathbf{1}_s + \mathbf{1}_s^T B\mathbf{1}_s,\; 0)^T = 0$, and $(\mathbf{1}_s^T, 1, 1)\iota(B) = (\mathbf{1}_s^T B - \mathbf{1}_s^T B,\; 0,\; -\mathbf{1}_s^T B\mathbf{1}_s + \mathbf{1}_s^T B\mathbf{1}_s) = 0$.
2. Because the middle column of $\iota(B_1)$ and bottom row of $\iota(B_2)$ are zero, direct block multiplication gives
   $$\iota(B_1)\iota(B_2) = \begin{pmatrix} B_1 B_2 & 0 & -B_1 B_2 \mathbf{1}_s \\ -\mathbf{1}_s^T B_1 B_2 & 0 & \mathbf{1}_s^T B_1 B_2 \mathbf{1}_s \\ 0 & 0 & 0 \end{pmatrix} = \iota(B_1 B_2). \quad \square$$

### Lemma 2 (Effective integer Birkhoff–von Neumann decomposition)

Let $N \in \mathbb{Z}_{\ge 0}^{n \times n}$ be a nonnegative integer matrix whose every row sum and every column sum equals $M \in \mathbb{Z}_{\ge 0}$. Then one can effectively compute $n \times n$ permutation matrices $P_0, \dots, P_{M-1}$ such that $N = \sum_{j=0}^{M-1} P_j$.

*Proof.* Induct on $M$. For $M = 0$, $N = 0$ is the empty sum. For $M \ge 1$, form the bipartite graph on $\{0, \dots, n-1\} \sqcup \{0, \dots, n-1\}$ with edge $(r, c)$ iff $N_{r, c} > 0$. For any subset $S$ of rows and its neighborhood $T = \{c : \exists r \in S,\; N_{r, c} > 0\}$,
$$M |S| = \sum_{r \in S} \sum_{c \in T} N_{r, c} \le \sum_{c \in T} \sum_{r=0}^{n-1} N_{r, c} = M |T|,$$
so $|T| \ge |S|$. By Hall's marriage theorem, this finite graph has a perfect matching, which is found effectively in finite time (e.g., via augmenting paths) and yields a permutation matrix $P$ supported on positive entries of $N$. Let $w = \min\{N_{r, c} : P_{r, c} = 1\} \ge 1$. Then $N' = N - wP \in \mathbb{Z}_{\ge 0}^{n \times n}$ has every row sum and column sum equal to $M - w < M$. By induction, $N'$ decomposes effectively into $M - w$ permutation matrices; adding $w$ copies of $P$ completes the proof. $\square$

### Construction of the Rational `LaQFA` $\mathcal{M}$

Given a $k$-state rational `1PFA` $\mathcal{P}$ ($k \ge 1$, re-indexing $Q_{\mathcal{P}} = \{0, \dots, k-1\}$ with initial state $0$) and rational cutpoint $\lambda = a_\lambda / b_\lambda \in [0, 1]$ ($b_\lambda \in \mathbb{Z}_{\ge 1}$):

1. **Power-of-4 padding:** Let $q \ge 1$ be the least integer with $n := 4^q \ge k + 2$ (so $n \ge 4$ and $s := n - 2 \ge k$). For each $\sigma \in \tilde{\Sigma}$, form $A'_\sigma = \begin{pmatrix} A_\sigma & 0 \\ 0 & 0 \end{pmatrix} \in \mathbb{Q}_{\ge 0}^{s \times s}$. Let $L \in \mathbb{Z}_{\ge 1}$ be the least common multiple of the denominators of all entries of $\{A_\sigma : \sigma \in \tilde{\Sigma}\}$, so $L \iota(A'_\sigma) \in \mathbb{Z}^{n \times n}$.
   Since each $A_\sigma$ is column-stochastic with nonnegative entries, every entry of $A_\sigma$ lies in $[0, 1]$, every column sum is $1$, every row sum is at most $k$, and $\mathbf{1}_s^T A'_\sigma \mathbf{1}_s = k$. Hence $\|\iota(A'_\sigma)\|_\infty = k$.

2. **Scaling for $\sigma \in \Sigma \cup \{\cent\}$:** Choose the least integer $t \ge q$ such that $4^t \ge n k L$, and set $\alpha := \frac{L}{4^t} \in \mathbb{Q}_{>0}$ and
   $$D_\sigma := \frac{1}{n} J_n + \alpha \iota(A'_\sigma) \qquad (\sigma \in \Sigma \cup \{\cent\}).$$
   Then $4^t D_\sigma = 4^{t-q} J_n + L \iota(A'_\sigma) \in \mathbb{Z}^{n \times n}$, every entry is at least $4^{t-q} - L k = \frac{4^t}{n} - L k \ge 0$, and by Lemma 1.1 every row and column sum equals $n \cdot 4^{t-q} = 4^t$.

3. **Scaling for $\dollar$:** Let $\chi \in \{0, 1\}^k$ be the indicator vector of $Q_a^{\mathcal{P}}$, put $v := \chi - \lambda \mathbf{1}_k \in \mathbb{Q}^k$, $c := \mathbf{1}_k^T v \in \mathbb{Q}$, and
   $$\hat{v} := \begin{pmatrix} v \\ 0_{n-k} \end{pmatrix} - \frac{c}{n} \mathbf{1}_n \in \mathbb{Q}^n.$$
   Then $n b_\lambda \hat{v} \in \mathbb{Z}^n$ (since $b_\lambda v \in \mathbb{Z}^k$ and $b_\lambda c \in \mathbb{Z}$). Define
   $$Z_\dollar := (e_0 - e_1) \hat{v}^T \iota(A'_\dollar) \in \mathbb{Q}^{n \times n}.$$
   Since $n \ge 4$, both $e_0, e_1$ exist; moreover $Z_\dollar \mathbf{1}_n = 0$ (by Lemma 1.1) and $\mathbf{1}_n^T Z_\dollar = (\mathbf{1}_n^T(e_0 - e_1))\hat{v}^T \iota(A'_\dollar) = 0$. Also $n b_\lambda L Z_\dollar = (e_0 - e_1)(n b_\lambda \hat{v})^T (L \iota(A'_\dollar)) \in \mathbb{Z}^{n \times n}$.
   Put $K_\dollar := \|n b_\lambda L Z_\dollar\|_\infty \in \mathbb{Z}_{\ge 0}$, choose the least integer $t' \ge q$ such that $4^{t'} \ge n K_\dollar$, and set $\beta := \frac{n b_\lambda L}{4^{t'}} \in \mathbb{Q}_{>0}$ and
   $$D_\dollar := \frac{1}{n} J_n + \beta Z_\dollar.$$
   Then $4^{t'} D_\dollar = 4^{t'-q} J_n + n b_\lambda L Z_\dollar \in \mathbb{Z}_{\ge 0}^{n \times n}$ has every row and column sum equal to $4^{t'}$.

4. **Effective Birkhoff–von Neumann decomposition:** Set $R := \max(t, t') \ge q$ and $M := 4^R$. For every $\sigma \in \tilde{\Sigma}$, $M D_\sigma \in \mathbb{Z}_{\ge 0}^{n \times n}$ has every row and column sum equal to $M$ (scaling $4^t D_\sigma$ by $4^{R-t}$, or $4^{t'} D_\dollar$ by $4^{R-t'}$). By Lemma 2, effectively compute $n \times n$ permutation matrices $P_{\sigma, 0}, \dots, P_{\sigma, M-1}$ such that
   $$D_\sigma = \frac{1}{M} \sum_{j=0}^{M-1} P_{\sigma, j}.$$

5. **Unitaries and `LaQFA` definition:** Define the rational orthogonal Hadamard matrix
   $$H_4 := \frac{1}{2}\begin{pmatrix} 1 & 1 & 1 & 1 \\ 1 & -1 & 1 & -1 \\ 1 & 1 & -1 & -1 \\ 1 & -1 & -1 & 1 \end{pmatrix} \in O_4(\mathbb{Z}[1/2]),$$
   which satisfies $H_4^T H_4 = I_4$ and $(H_4)_{j, u}^2 = \frac{1}{4}$ for all $j, u$. Let $H_M := H_4^{\otimes R} \in O_M(\mathbb{Z}[1/2])$; then $H_M^T H_M = I_M$ and $(H_M)_{j, u}^2 = 4^{-R} = \frac{1}{M}$ for all $j, u \in \{0, \dots, M-1\}$.

   Define the $(nM)$-state `LaQFA` $\mathcal{M}$ with basis $\{|i, j\rangle : 0 \le i < n,\; 0 \le j < M\}$, initial state $|0, 0\rangle$, accepting set $Q_a = Q_a^{(0)} \times \{0, \dots, M-1\}$ where $Q_a^{(0)} = \{0, 2, 3, \dots, n/2\}$ (note $|Q_a^{(0)}| = n/2 \ge 2$, $0 \in Q_a^{(0)}$, $1 \notin Q_a^{(0)}$), and for each $\sigma \in \tilde{\Sigma}$ the transformation $T_\sigma = (U_1, M_{\mathrm{std}}, U_{\sigma, 2}, M_{\mathrm{std}})$ where:
   - $U_1 := I_n \otimes H_M \in O_{nM}(\mathbb{Z}[1/2])$,
   - $U_{\sigma, 2} := \sum_{j=0}^{M-1} P_{\sigma, j} \otimes |j\rangle\langle j| \in O_{nM}(\{0, 1\})$ (a permutation matrix: if $P_{\sigma, j}$ maps $|i\rangle \mapsto |\pi_{\sigma, j}(i)\rangle$, then $U_{\sigma, 2}|i, j\rangle = |\pi_{\sigma, j}(i), j\rangle$, a bijection on $Q$),
   - $M_{\mathrm{std}} := \{|i, j\rangle\langle i, j| : (i, j) \in Q\}$ is the standard-basis projective measurement.

   Clearly $U_1^T U_1 = I_n \otimes (H_M^T H_M) = I_{nM}$, $U_{\sigma, 2}^T U_{\sigma, 2} = I_{nM}$, and neither unitary depends on any measurement outcome, so $\mathcal{M}$ is a valid rational-transition `LaQFA` (matching `1507.01988v2` L518 verbatim).

### Exactness of the Simulation

First, for any diagonal density matrix $\rho = \sum_{i, u} p_{i, u} |i, u\rangle\langle i, u|$ with first-register marginal $x_i = \sum_{u=0}^{M-1} p_{i, u}$:
1. Applying $(U_1, M_{\mathrm{std}})$ produces a diagonal density matrix $\rho'$ whose $(i, j)$-entry is
   $$p'_{i, j} = \sum_{i', u} (U_1)_{(i, j), (i', u)}^2 p_{i', u} = \sum_{u=0}^{M-1} (H_M)_{j, u}^2 p_{i, u} = \frac{1}{M} \sum_{u=0}^{M-1} p_{i, u} = \frac{x_i}{M}.$$
2. Applying $(U_{\sigma, 2}, M_{\mathrm{std}})$ produces a diagonal density matrix $\rho''$ whose $(i', j)$-entry is
   $$p''_{i', j} = \sum_{i=0}^{n-1} (P_{\sigma, j})_{i', i}^2 p'_{i, j} = \frac{1}{M} \sum_{i=0}^{n-1} (P_{\sigma, j})_{i', i} x_i = \frac{1}{M}(P_{\sigma, j} x)_{i'}$$
   (since $(P_{\sigma, j})_{i', i} \in \{0, 1\}$).
3. Summing over $j \in \{0, \dots, M-1\}$, the new first-register marginal is
   $$x'_{i'} = \sum_{j=0}^{M-1} \frac{1}{M}(P_{\sigma, j} x)_{i'} = \bigl(D_\sigma x\bigr)_{i'}.$$

Starting from $\rho_0 = |0, 0\rangle\langle 0, 0|$ (diagonal, first-register marginal $e_0$), induction on the symbols of $\tilde{w} = \cent w \dollar$ ($w = w_1 \cdots w_\ell$, $\ell \ge 0$) shows the state after reading $\tilde{w}$ is diagonal with first-register marginal $D_{\tilde{w}} e_0$, where $D_{\tilde{w}} := D_\dollar D_{w_\ell} \cdots D_{w_1} D_\cent$.

Since $\iota(B) J_n = J_n \iota(B) = 0$ and $\iota$ is multiplicative (Lemma 1), and $(\frac{1}{n} J_n)^2 = \frac{1}{n} J_n$, induction on $\ell$ gives
$$D_{w_\ell} \cdots D_{w_1} D_\cent = \frac{1}{n} J_n + \alpha^{\ell+1} \iota(A'_{w_\ell} \cdots A'_{w_1} A'_\cent).$$
Left-multiplying by $D_\dollar = \frac{1}{n} J_n + \beta (e_0 - e_1)\hat{v}^T\iota(A'_\dollar)$ annihilates both cross terms (using $\iota(A'_\dollar) J_n = 0$ and $J_n \iota(A'_{w_\ell}\cdots A'_\cent) = 0$) and gives
$$D_{\tilde{w}} = \frac{1}{n} J_n + \beta \alpha^{\ell+1} (e_0 - e_1) \hat{v}^T \iota(A'_{\tilde{w}}),$$
where $A'_{\tilde{w}} = A'_\dollar A'_{w_\ell} \cdots A'_{w_1} A'_\cent = \begin{pmatrix} A_{\tilde{w}} & 0 \\ 0 & 0 \end{pmatrix}$ and $A_{\tilde{w}} = A_\dollar A_{w_\ell} \cdots A_{w_1} A_\cent$. Because every $A_\sigma$ is column-stochastic, $\mathbf{1}_k^T A_{\tilde{w}} e_0^{(k)} = 1$. Since $\mathbf{1}_n^T \iota(A'_{\tilde{w}}) = 0$, the $-\frac{c}{n}\mathbf{1}_n^T$ part of $\hat{v}^T$ vanishes, yielding
$$\hat{v}^T \iota(A'_{\tilde{w}}) e_0 = (v^T, 0_{n-k}^T) \iota(A'_{\tilde{w}}) e_0 = v^T A_{\tilde{w}} e_0^{(k)} = \chi^T A_{\tilde{w}} e_0^{(k)} - \lambda \mathbf{1}_k^T A_{\tilde{w}} e_0^{(k)} = f_{\mathcal{P}}(w) - \lambda.$$
Finally, the acceptance measurement after reading $\tilde{w}$ (idempotent with the final $M_{\mathrm{std}}$ in $T_\dollar$, and equally valid if $T_\dollar$ omits its trailing $M_{\mathrm{std}}$) accepts iff the first register lies in $Q_a^{(0)}$. Since $\chi_{Q_a^{(0)}}^T \mathbf{1}_n = \frac{n}{2}$ and $\chi_{Q_a^{(0)}}^T (e_0 - e_1) = 1$,
$$f_{\mathcal{M}}(w) = \chi_{Q_a^{(0)}}^T D_{\tilde{w}} e_0 = \frac{1}{2} + \beta \alpha^{|w|+1}\bigl(f_{\mathcal{P}}(w) - \lambda\bigr).$$
(If instead $Q_a^{(0)} = \{0\}$, then $\chi_{Q_a^{(0)}}^T \mathbf{1}_n = 1$ and $\chi_{Q_a^{(0)}}^T (e_0 - e_1) = 1$, yielding constant term $\frac{1}{n}$.) $\square$

---

## Remarks & What Is Not Established

- **No-left-endmarker convention:** If the `LaQFA` itself omits $\cent$ (reading $\tilde{w} = w\dollar$), choose the least $q \ge 1$ with $n = 4^q \ge k + 3$ (so $k \le s - 1$), define $\hat{v} = (v^T, -\mathbf{1}_k^T v, 0_{s-k-1}^T, 0, 0)^T$ (already satisfying $\hat{v}^T \mathbf{1}_n = 0$ and putting $-\mathbf{1}_k^T v$ in slot $k < s$, where row $k$ of $A'_\dollar$ is identically $0$), and obtain $f_{\mathcal{M}}(w) = \frac{1}{2} + \beta \alpha^{|w|}(f_{\mathcal{P}}(w) - \lambda)$ for all $w \in \Sigma^*$ (including $w = \varepsilon$).
- **Single-unitary-per-symbol convention ($m = 1$):** The primary source (`1507.01988v2` L518) explicitly allows any finite sequence $T_\sigma = (U_1, M_1, \dots, U_m, M_m)$ (so $m = 2$ fits verbatim and achieves rational $\mathbb{Z}[1/2]$ orthogonal unitaries without analytic tools). We do **not** establish rational-transition undecidability for the stricter $m = 1$ subclass; for algebraic-transition $m = 1$ `LaQFA`s, see the IFT-based embedding in `targets/ambainis-1507.01988-laqfa-cutpoint/` (not re-proved quantitatively here).
- **Problems 6 and 7 (isolated cutpoint):** We do **not** settle the second open problem in `1507.01988v2` L880 (whether Problems 6 and 7 are decidable for the models between `MCQFA`s and general `1QFA`s).
- **State count:** Our reduction does not fix the state count of $\mathcal{M}$ (unlike `DJK05` for `MCQFA` Problems 1–3).
