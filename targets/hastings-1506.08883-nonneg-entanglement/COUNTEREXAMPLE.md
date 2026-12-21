# Disproof of Hastings' Dimension-Independent `PropDecrease` Conjecture (`arXiv:1506.08883v3`, L848)

**Target statement** (`tools/.arxiv_cache/eprint/1506.08883/intrev.tex`, §III.B, L831–848; *J. Math. Phys.* 57, 015210, 2016, `doi:10.1063/1.4936216`):

> For any finite $d_A, d_C$, Proposition `\ref{PropDecrease}` gives a constant $c < 1$ such that for every normalized tripartite wavefunction $\psi(i, j, k) \ge 0$ (in a fixed product basis $|i\rangle_A \otimes |j\rangle_B \otimes |k\rangle_C$, with finite $d_B$ arbitrary per L647) satisfying $\rho_{AC} = \rho_A \otimes \rho_C$ (Eq. `\ref{fac}`, L608),
> $$\sum_j P^B_j S(\rho_A(j)) \le c \cdot \max\bigl(S(\rho_A), S(\rho_C)\bigr) \qquad (\text{\ref{leqc}})$$
> and
> $$\sum_j P^B_j S(\rho_A(j)) \le \tilde{c} \cdot \frac{S(\rho_A) + S(\rho_C)}{2}, \qquad \tilde{c} = \frac{1 + c}{2}. \qquad (\text{\ref{leqcavg}})$$
> **Conjecture (L848):** *"We conjecture that this result can be improved to show that the constant $c$ can be chosen independently of $d_A, d_C$."*

**Theorem (Refutation).** For every integer $m \ge 2$, there exists a finite $d_B$ and a normalized non-negative tripartite wavefunction $\psi \in \mathbb{R}_{\ge 0}^{d_A \times d_B \times d_C}$ with $d_A = d_C = m^2$ such that $\rho_{AC} = \rho_A \otimes \rho_C$, $S(\rho_A) = S(\rho_C) > 0$, and
$$\frac{\sum_j P^B_j S(\rho_A(j))}{\max\bigl(S(\rho_A), S(\rho_C)\bigr)} = \frac{\sum_j P^B_j S(\rho_A(j))}{\bigl(S(\rho_A) + S(\rho_C)\bigr)/2} > \frac{m - 1}{m + 1}.$$
In particular, $\sup_{d_A, d_C, d_B, \psi} \frac{\sum_j P^B_j S(\rho_A(j))}{\max(S(\rho_A), S(\rho_C))} = 1$, so **no** constant $c < 1$ (and no $\tilde{c} < 1$) independent of $d_A, d_C$ exists.

*(The same conclusion holds even if $d_B$ is restricted to $d_A d_C + \sqrt{d_A d_C} = O(d_A d_C)$ along prime-power $d = q^2$, and even if strict positivity $\psi(i, j, k) > 0$ for all $i, j, k$ is imposed; see Remarks 1–2 below.)*

---

## Proof

Fix any integer $m \ge 2$, and set
$$d_A = d_C = d := m^2 \ge 4, \qquad \alpha := \frac{1}{m + 1}, \qquad p := \frac{m - 1}{m + 1}, \qquad q := \frac{1}{m + 1}.$$
Notice that $p > 0$, $q > 0$, $\alpha \in (0, 1)$, and
$$p + 2q = 1, \qquad p + q = \frac{m}{m + 1} = 1 - \alpha, \qquad \frac{p}{d - 1} = \frac{m - 1}{(m + 1)(m^2 - 1)} = \frac{1}{(m + 1)^2} = \alpha^2.$$

Define the $d \times d$ real symmetric matrix
$$\rho := \frac{1}{d}\bigl((1 - \alpha) I_d + \alpha J_d\bigr),$$
where $I_d$ is the identity and $J_d$ is the all-ones matrix. Its entries are $\rho_{i, i'} = \frac{1}{d}$ for $i = i'$ and $\rho_{i, i'} = \frac{\alpha}{d}$ for $i \neq i'$. Since $J_d$ has eigenvalue $d$ (multiplicity $1$, eigenvector $|+\rangle := \frac{1}{\sqrt{d}} \sum_{i=1}^d |i\rangle$) and eigenvalue $0$ (multiplicity $d - 1$), the eigenvalues of $\rho$ are:
- $\lambda_1 = \frac{1 - \alpha}{d} + \alpha = \frac{1 + (m^2 - 1)/(m + 1)}{m^2} = \frac{1}{m}$ (multiplicity $1$);
- $\lambda_2 = \dots = \lambda_d = \frac{1 - \alpha}{d} = \frac{1}{m(m + 1)}$ (multiplicity $d - 1 = m^2 - 1$).

Both eigenvalues are strictly positive, and $\operatorname{tr}(\rho) = \frac{1}{m} + \frac{m^2 - 1}{m(m+1)} = 1$, so $\rho$ is a valid full-rank density matrix. Because $\rho$ is not equal to $\frac{1}{d} I_d$ (as $\lambda_1 \neq \lambda_2$), its von Neumann entropy (in any fixed logarithm base $b > 1$; write $\ln$ for definiteness, as the entropy ratio is independent of the base) satisfies
$$0 < S(\rho) < \ln d.$$
*(Explicitly, $S(\rho) = \frac{1}{m} \ln m + \frac{m - 1}{m} \ln(m(m + 1)) = \bigl(2 - \frac{1}{m}\bigr)\ln m + \frac{m - 1}{m}\ln(1 + \frac{1}{m}) < \ln d$ since $\rho \neq \frac{1}{d} I_d$ uniquely maximizes $S$ on $d \times d$ density matrices.)*

### 1. Construction of $\psi(i, j, k) \ge 0$

Take the computational basis of $\mathcal{H}_B$ to be indexed by the finite disjoint union
$$J := S_d \sqcup \{L_1, \dots, L_d\} \sqcup \{R_1, \dots, R_d\},$$
so $d_B = |J| = d! + 2d$. Define the amplitudes $\psi(i, j, k)$ for $i, k \in \{1, \dots, d\}$ and $j \in J$ by:
$$\psi(i, \pi, k) := \sqrt{\frac{p}{d \cdot d!}}\,\mathbf{1}_{k = \pi(i)} \quad (\pi \in S_d),$$
$$\psi(i, L_a, k) := \sqrt{\frac{q}{d^2}}\,\mathbf{1}_{i = a} \quad (1 \le a \le d),$$
$$\psi(i, R_b, k) := \sqrt{\frac{q}{d^2}}\,\mathbf{1}_{k = b} \quad (1 \le b \le d).$$
Clearly $\psi(i, j, k) \ge 0$ for all $i \in \{1, \dots, d\}$, $j \in J$, and $k \in \{1, \dots, d\}$.

### 2. Verification of Normalization and Eq. (\ref{fac}) ($\rho_{AC} = \rho_A \otimes \rho_C$)

Since $\psi$ is real, the reduced density matrix $\rho_{AC} = \operatorname{tr}_B |\psi\rangle\langle\psi|$ has matrix elements
$$(\rho_{AC})_{(i, k), (i', k')} = \sum_{j \in J} \psi(i, j, k)\,\psi(i', j, k').$$
Evaluating the three disjoint sums:

1. **Permutation block ($j = \pi \in S_d$):**
   $$\sum_{\pi \in S_d} \psi(i, \pi, k)\,\psi(i', \pi, k') = \frac{p}{d \cdot d!}\,\bigl|\{\pi \in S_d : \pi(i) = k \text{ and } \pi(i') = k'\}\bigr|.$$
   - If $i = i'$ and $k = k'$: there are $(d - 1)!$ permutations with $\pi(i) = k$, giving $\frac{p}{d^2}$.
   - If $i \neq i'$ and $k \neq k'$: there are $(d - 2)!$ permutations with $\pi(i) = k, \pi(i') = k'$, giving $\frac{p}{d^2(d - 1)} = \frac{\alpha^2}{d^2}$.
   - If $i = i', k \neq k'$ or $i \neq i', k = k'$: no bijection satisfies both constraints, giving $0$.

2. **Left-product block ($j = L_a$):**
   $$\sum_{a=1}^d \psi(i, L_a, k)\,\psi(i', L_a, k') = \frac{q}{d^2} \sum_{a=1}^d \mathbf{1}_{i = a}\mathbf{1}_{i' = a} = \frac{q}{d^2}\,\delta_{i, i'} = \frac{\alpha}{d^2}\,\delta_{i, i'}.$$

3. **Right-product block ($j = R_b$):**
   $$\sum_{b=1}^d \psi(i, R_b, k)\,\psi(i', R_b, k') = \frac{q}{d^2} \sum_{b=1}^d \mathbf{1}_{k = b}\mathbf{1}_{k' = b} = \frac{q}{d^2}\,\delta_{k, k'} = \frac{\alpha}{d^2}\,\delta_{k, k'}.$$

Summing the three contributions in all four index cases:
$$(\rho_{AC})_{(i, k), (i', k')} = \begin{cases}
\dfrac{p + 2q}{d^2} = \dfrac{1}{d^2} = \rho_{i,i}\rho_{k,k} & \text{if } i = i',\ k = k', \\[8pt]
\dfrac{\alpha}{d^2} = \rho_{i,i}\rho_{k,k'} & \text{if } i = i',\ k \neq k', \\[8pt]
\dfrac{\alpha}{d^2} = \rho_{i,i'}\rho_{k,k} & \text{if } i \neq i',\ k = k', \\[8pt]
\dfrac{\alpha^2}{d^2} = \rho_{i,i'}\rho_{k,k'} & \text{if } i \neq i',\ k \neq k'.
\end{cases}$$
Hence $\rho_{AC} = \rho \otimes \rho$ **identically**. Taking trace gives $\sum_{i,j,k} \psi(i,j,k)^2 = \operatorname{tr}(\rho_{AC}) = \operatorname{tr}(\rho)^2 = 1$ (so $\psi$ is normalized), and taking partial traces gives $\rho_A = \rho$ and $\rho_C = \rho$, so $\rho_{AC} = \rho_A \otimes \rho_C$ (Eq. `\ref{fac}`).

### 3. Post-Measurement Entanglement Entropy

Measuring $B$ in the basis $\{|j\rangle : j \in J\}$ gives:

- **Outcome $j = \pi \in S_d$:** probability
  $$P^B_\pi = \sum_{i, k = 1}^d \psi(i, \pi, k)^2 = \sum_{i=1}^d \frac{p}{d \cdot d!} = \frac{p}{d!},$$
  and normalized conditional pure state $|\psi(\pi)\rangle = \frac{1}{\sqrt{d}} \sum_{i=1}^d |i\rangle_A \otimes |\pi(i)\rangle_C$. Its reduced density matrix on $A$ is
  $$\rho_A(\pi)_{i, i'} = \frac{1}{d} \sum_{k=1}^d \mathbf{1}_{k = \pi(i)}\mathbf{1}_{k = \pi(i')} = \frac{1}{d}\,\delta_{i, i'},$$
  i.e., $\rho_A(\pi) = \frac{1}{d} I_d$, which has von Neumann entropy $S(\rho_A(\pi)) = \ln d$.

- **Outcome $j = L_a$ ($1 \le a \le d$):** probability $P^B_{L_a} = \frac{q}{d}$, conditional state $|a\rangle_A \otimes |+\rangle_C$, reduced state $\rho_A(L_a) = |a\rangle\langle a|$, entropy $S(\rho_A(L_a)) = 0$.

- **Outcome $j = R_b$ ($1 \le b \le d$):** probability $P^B_{R_b} = \frac{q}{d}$, conditional state $|+\rangle_A \otimes |b\rangle_C$, reduced state $\rho_A(R_b) = |+\rangle\langle +|$, entropy $S(\rho_A(R_b)) = 0$.

*(Check: $\sum_{j \in J} P^B_j = p + 2q = 1$, and $\sum_{j \in J} P^B_j \rho_A(j) = \frac{p+q}{d} I_d + q |+\rangle\langle +| = \rho = \rho_A$.)*

Therefore,
$$\sum_{j \in J} P^B_j S(\rho_A(j)) = \sum_{\pi \in S_d} \frac{p}{d!}\,\ln d = p \ln d = \frac{m - 1}{m + 1}\,\ln d.$$
Since $\rho_A = \rho_C = \rho$ and $0 < S(\rho) < \ln d$, we obtain
$$\frac{\sum_{j \in J} P^B_j S(\rho_A(j))}{\max\bigl(S(\rho_A), S(\rho_C)\bigr)} = \frac{\sum_{j \in J} P^B_j S(\rho_A(j))}{\bigl(S(\rho_A) + S(\rho_C)\bigr)/2} = \frac{\frac{m - 1}{m + 1}\,\ln d}{S(\rho)} > \frac{m - 1}{m + 1}.$$
Letting $m \to \infty$, $\frac{m - 1}{m + 1} \to 1$. Hence no constant $c < 1$ (and no $\tilde{c} < 1$) satisfies Eq. (\ref{leqc}) or Eq. (\ref{leqcavg}) uniformly over all finite $d_A, d_C$. $\square$

---

## Remark 1 — Polynomial Ancilla Dimension $d_B = d^2 + d = O(d_A d_C)$

Whenever $d = m^2$ is a prime power (e.g., $m = 2^t$, so $d = 4^t$ and the finite field $\mathbb{F}_d$ exists), replacing $S_d$ by the sharply $2$-transitive affine group $G := \{x \mapsto a x + b : a \in \mathbb{F}_d^\times,\ b \in \mathbb{F}_d\}$ of size $|G| = d(d - 1)$ preserves every count identically (for $i \neq i', k \neq k'$, a unique $(a, b) \in \mathbb{F}_d^\times \times \mathbb{F}_d$ maps $i \mapsto k$ and $i' \mapsto k'$, giving $\frac{1}{d(d - 1)}$; for $i = i', k = k'$, $d - 1$ elements map $i \mapsto k$, giving $\frac{1}{d}$). Setting $\psi(i, g, k) := \sqrt{\frac{p}{d^2(d - 1)}}\,\mathbf{1}_{k = g(i)}$ yields the exact same $\rho_{AC} = \rho \otimes \rho$ and average entropy $p \ln d$ with only $d_B = d(d - 1) + 2d = d^2 + d = O(d_A d_C)$! *(Verified explicitly for $d = 4$, $d_B = 20$ in `verify.py`.)*

## Remark 2 — Strict Positivity $\psi(i, j, k) > 0$ Does Not Rescue the Conjecture

The counterexample also survives if strict positivity $\psi(i, j, k) > 0$ for all $i, j, k$ is imposed. Fix any $m \ge 3$, set $d := m^2$, $\alpha := \frac{1}{m + 1}$, and $r := \frac{1}{m^3} \in (0, \alpha^2)$ (since $(m+1)^2 < m^3$ for $m \ge 3$). Put $p_0 := (d - 1)(\alpha^2 - r) > 0$, $q_0 := \alpha - r > 0$, and $s_0 := 1 - p_0 - 2q_0 - r = d r = \frac{1}{m} > 0$. Over $J' := S_d \sqcup \{L_1, \dots, L_d\} \sqcup \{R_1, \dots, R_d\} \sqcup \{1, \dots, d\}^2$, for $\varepsilon > 0$ define:
- $\psi(i, \pi, k) := \sqrt{\frac{p_0}{d \cdot d!}}\,(\mathbf{1}_{k = \pi(i)} + \varepsilon) > 0$,
- $\psi(i, L_a, k) := \sqrt{\frac{q_0}{d^2}}\,(\mathbf{1}_{i = a} + \varepsilon) > 0$,
- $\psi(i, R_b, k) := \sqrt{\frac{q_0}{d^2}}\,(\mathbf{1}_{k = b} + \varepsilon) > 0$,
- $\psi(i, (a, b), k) := \sqrt{\frac{s_0}{d^2}}\,(\mathbf{1}_{i = a, k = b} + \varepsilon) > 0$.

Because each cross-term and $\varepsilon^2$-term is independent of $(i, k, i', k')$ (specifically:
- $\sum_{\pi \in S_d} (\mathbf{1}_{k=\pi(i)} + \varepsilon)(\mathbf{1}_{k'=\pi(i')} + \varepsilon) = \sum_\pi \mathbf{1}_{k=\pi(i)}\mathbf{1}_{k'=\pi(i')} + (2\varepsilon(d - 1)! + \varepsilon^2 d!)$,
- $\sum_{a=1}^d (\mathbf{1}_{i=a} + \varepsilon)(\mathbf{1}_{i'=a} + \varepsilon) = \delta_{i, i'} + (2\varepsilon + \varepsilon^2 d)$,
- $\sum_{b=1}^d (\mathbf{1}_{k=b} + \varepsilon)(\mathbf{1}_{k'=b} + \varepsilon) = \delta_{k, k'} + (2\varepsilon + \varepsilon^2 d)$,
- $\sum_{a,b=1}^d (\mathbf{1}_{i=a,k=b} + \varepsilon)(\mathbf{1}_{i'=a,k'=b} + \varepsilon) = \delta_{i, i'}\delta_{k, k'} + (2\varepsilon + \varepsilon^2 d^2)$),

the sum of all $\varepsilon$- and $\varepsilon^2$-terms equals $\frac{r_\varepsilon}{d^2} J_{d^2}$ where
$$r_\varepsilon := 2\varepsilon(p_0 + 2q_0 + s_0) + \varepsilon^2(p_0 d + 2q_0 d + s_0 d^2) = 2\varepsilon(1 - r) + \varepsilon^2(p_0 d + 2q_0 d + s_0 d^2).$$
Since $r_0 = 0$, $r_\varepsilon$ is continuous and strictly increasing with $\lim_{\varepsilon \to \infty} r_\varepsilon = +\infty$, there is a unique $\varepsilon > 0$ with $r_\varepsilon = r$, giving **exact** equality $\rho_{AC} = \rho \otimes \rho$ with $\psi(i, j, k) > 0$ everywhere. For each $\pi \in S_d$, writing $M_\pi := P_\pi + \varepsilon J_d$, we have $M_\pi M_\pi^T = I_d + (2\varepsilon + \varepsilon^2 d)J_d$ and $\operatorname{tr}(M_\pi M_\pi^T) = d(1 + 2\varepsilon + \varepsilon^2 d)$, so $P^B_\pi = \frac{p_0}{d!}(1 + 2\varepsilon + \varepsilon^2 d)$ and $\rho_A(\pi)$ has eigenvalues $\frac{(1 + \varepsilon d)^2}{d(1 + 2\varepsilon + \varepsilon^2 d)}$ (multiplicity $1$) and $\frac{1}{d(1 + 2\varepsilon + \varepsilon^2 d)}$ (multiplicity $d - 1$). Dropping the first term in $S(\rho_A(\pi))$ and using $\ln(d(1 + 2\varepsilon + \varepsilon^2 d)) > \ln d$ gives exact cancellation of $(1 + 2\varepsilon + \varepsilon^2 d)$:
$$\frac{\sum_{j \in J'} P^B_j S(\rho_A(j))}{S(\rho)} > \frac{\sum_{\pi \in S_d} P^B_\pi S(\rho_A(\pi))}{\ln d} > p_0 \cdot \frac{d - 1}{d} = \left(\frac{m - 1}{m + 1} - \frac{m^2 - 1}{m^3}\right)\frac{m^2 - 1}{m^2} \xrightarrow{m \to \infty} 1.$$
*(Notice we did not even need an upper bound on $\varepsilon$! Verified algebraically in `verify.py`.)*
