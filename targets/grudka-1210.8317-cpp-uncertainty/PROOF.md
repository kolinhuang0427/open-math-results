# Disproof of `arXiv:1210.8317v2`, Eq. (10) (`\label{cpp}`)

We disprove the conjectured / numerically reported two-vs-two mutual uncertainty inequality from Grudka, M. Horodecki, P. Horodecki, R. Horodecki, Kłobus, and Pankowski (*Phys. Rev. A* **88**, 032106 (2013), `arXiv:1210.8317v2`, Section III, Eq. (10) and Table I):
$$I(A^{(1)}:B^{(1)}) + I(A^{(2)}:B^{(2)}) \le \log c'' - 2\log d, \qquad c'' = \sum_{i,j,k,l=0}^{d-1} \frac{|\langle a_i^{(1)}|a_j^{(2)}\rangle|^{1/2}}{|\langle b_k^{(1)}|b_l^{(2)}\rangle|^{1/2}}.$$

Because changing the base of the logarithm from $e$ to any $b > 1$ divides both sides by $\ln b > 0$, it suffices to show a strict violation using natural logarithms ($\ln$).

---

## Theorem 1 (Primary Counterexample: $d = 2$, Maximally Entangled, All Four Bases Distinct, Non-Singular $c''$)

Let $d = 2$, $p = \frac{1}{2}$, and define the planar rotation matrix
$$R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}.$$
Choose three rational Pythagorean angles $a, b, c$ defined by
$$\begin{aligned}
(\cos a, \sin a) &= \left(\frac{62499}{62501},\; \frac{500}{62501}\right) && (m_a = 250:\; m_a^2 - 1, 2m_a, m_a^2 + 1), \\
(\cos b, \sin b) &= \left(\frac{24}{25},\; \frac{7}{25}\right) && (m = 7:\; m^2 - 1, 2m, m^2 + 1 \text{ halved}), \\
(\cos c, \sin c) &= \left(\frac{3}{5},\; \frac{4}{5}\right) && (m_c = 2:\; 3^2 + 4^2 = 5^2),
\end{aligned}$$
so that
$$(\cos(c+b), \sin(c+b)) = \left(\frac{3\cdot 24 - 4\cdot 7}{125},\; \frac{4\cdot 24 + 3\cdot 7}{125}\right) = \left(\frac{44}{125},\; \frac{117}{125}\right).$$

Take the four orthonormal bases of $\mathbb{C}^2$ to be the columns of:
$$A^{(1)} = I_2, \qquad A^{(2)} = R(a), \qquad B^{(1)} = R(c), \qquad B^{(2)} = R(c+b).$$

Take the two-qubit pure state $|\psi\rangle = \frac{1}{\sqrt{2N}} \sum_{x,y \in \{0,1\}} M_{xy} |x\rangle|y\rangle$, where
$$N = (m_a^2 + 1)(m^2 + 1) = 62501 \cdot 50 = 3125050, \qquad u = m_a m + 1 = 1751, \qquad v = m_a - m = 243,$$
and
$$M = \begin{pmatrix} u & v \\ -v & u \end{pmatrix} B^{(1)T} = \frac{1}{5}\begin{pmatrix} 3u - 4v & 4u + 3v \\ -(4u + 3v) & 3u - 4v \end{pmatrix} = \frac{1}{5}\begin{pmatrix} 4281 & 7733 \\ -7733 & 4281 \end{pmatrix}.$$

Then:
1. **Orthonormality, distinctness, and non-singularity.** Every matrix $A^{(1)}, A^{(2)}, B^{(1)}, B^{(2)}$ is real orthogonal ($X^T X = I_2$). All six unordered pairs of bases have all squared overlaps strictly in $(0, 1)$ (no two bases coincide up to permutation or phase, and all entries of $A^{(1)T} A^{(2)}$ and $B^{(1)T} B^{(2)}$ are strictly nonzero, so $c''$ is finite and non-singular).
2. **Unit-norm maximally entangled state.** Since $u^2 + v^2 = 1751^2 + 243^2 = 3066001 + 59049 = 3125050 = N$, we have
   $$M^T M = B^{(1)} \begin{pmatrix} u^2 + v^2 & 0 \\ 0 & u^2 + v^2 \end{pmatrix} B^{(1)T} = N I_2.$$
   Therefore $\Psi = \frac{1}{\sqrt{2N}} M$ satisfies $\operatorname{Tr}(\Psi^T \Psi) = \frac{2N}{2N} = 1$ and $\rho_A = \Psi \Psi^T = \frac{1}{2} I_2$, so $|\psi\rangle$ is a normalized maximally entangled pure two-qubit state.
3. **Exact measurement distributions.** For $s \in \{1, 2\}$, the amplitude matrix is $\langle a_i^{(s)}, b_j^{(s)} | \psi \rangle = \frac{1}{\sqrt{2N}} (A^{(s)T} M B^{(s)})_{ij}$.
   - For $s = 1$: $A^{(1)T} M B^{(1)} = M B^{(1)} = \begin{pmatrix} u & v \\ -v & u \end{pmatrix}$.
   - For $s = 2$: Since $B^{(1)T} B^{(2)} = R(b)$ and $A^{(2)T} = R(-a)$, and because planar rotations commute,
     $$A^{(2)T} M B^{(2)} = R(-a) \begin{pmatrix} u & v \\ -v & u \end{pmatrix} R(b) = \begin{pmatrix} u & v \\ -v & u \end{pmatrix} R(b - a).$$
     Letting $t = \frac{b-a}{2}$, note that $\cos t = \frac{u}{\sqrt{N}}$, $\sin t = \frac{v}{\sqrt{N}}$, so $\begin{pmatrix} u & v \\ -v & u \end{pmatrix} = \sqrt{N} R(-t)$ and hence
     $$A^{(2)T} M B^{(2)} = \sqrt{N} R(-t) R(2t) = \sqrt{N} R(t) = \begin{pmatrix} u & -v \\ v & u \end{pmatrix}.$$
   Squaring entrywise and dividing by $2N$, both distributions are identical:
   $$P^{(1)} = P^{(2)} = \frac{1}{2}\begin{pmatrix} 1 - q & q \\ q & 1 - q \end{pmatrix}, \qquad q = \frac{v^2}{N} = \frac{59049}{3125050}, \qquad 1 - q = \frac{u^2}{N} = \frac{3066001}{3125050}.$$
4. **Exact LHS.** Both marginals of $P^{(1)}$ and $P^{(2)}$ are uniform $(\frac{1}{2}, \frac{1}{2})$, so for $s = 1, 2$,
   $$I(A^{(s)}:B^{(s)}) = \sum_{i,j} P^{(s)}_{ij} \ln \frac{P^{(s)}_{ij}}{1/4} = \ln 2 + q \ln q + (1 - q) \ln(1 - q).$$
   Thus
   $$\mathrm{LHS} = I(A^{(1)}:B^{(1)}) + I(A^{(2)}:B^{(2)}) = 2\ln 2 + 2q \ln q + 2(1-q)\ln(1-q) \approx 1.198878\text{ nats} \approx 1.729615\text{ bits}.$$
5. **Exact RHS.** Since $|A^{(1)T} A^{(2)}| = \begin{pmatrix}\cos a & \sin a \\ \sin a & \cos a\end{pmatrix}$ and $|B^{(1)T} B^{(2)}| = |R(b)| = \begin{pmatrix}\cos b & \sin b \\ \sin b & \cos b\end{pmatrix}$, the sum over all $2^4 = 16$ tuples $(i,j,k,l)$ factors:
   $$c'' = \left(\sum_{i,j=0}^{1} |\langle a_i^{(1)}|a_j^{(2)}\rangle|^{1/2}\right)\left(\sum_{k,l=0}^{1} |\langle b_k^{(1)}|b_l^{(2)}\rangle|^{-1/2}\right) = 4\left(\sqrt{\frac{62499}{62501}} + \sqrt{\frac{500}{62501}}\right)\left(\sqrt{\frac{25}{24}} + \sqrt{\frac{25}{7}}\right).$$
   Hence
   $$\mathrm{RHS} = \ln c'' - 2\ln 2 = \ln\left(\frac{c''}{4}\right) = \ln\!\left[\left(\sqrt{\frac{62499}{62501}} + \sqrt{\frac{500}{62501}}\right)\left(\sqrt{\frac{25}{24}} + \sqrt{\frac{25}{7}}\right)\right] \approx 1.153956\text{ nats} \approx 1.664807\text{ bits}.$$
6. **Strict violation.** Numerically (and certified with exact pure-integer rational arithmetic in `verify.py` via `isqrt` bracketing and the convergent series $\ln\frac{1+x}{1-x} = 2\sum_{k\ge 0}\frac{x^{2k+1}}{2k+1}$ with geometric tail bound),
   $$\mathrm{LHS} - \mathrm{RHS} \approx +0.044921\text{ nats} \approx +0.064808\text{ bits} > 0.$$
   Therefore Eq. (10) fails at $d = 2$ and $p = \frac{1}{2}$. $\square$

---

## Remark 1 (Simpler Separable Counterexample at $d = 2$)

Allowing $A^{(1)} = A^{(2)} = B^{(1)} = I_2$ and $B^{(2)} = R(b)$ with $(\cos b, \sin b) = (24/25, 7/25)$, we obtain $q = \frac{1}{50}$, $1 - q = \frac{49}{50}$ for **both** the maximally entangled pure state $|\psi\rangle = \frac{1}{\sqrt{2}}(I_2 \otimes R(b/2))(|00\rangle + |11\rangle)$ and the **separable** classical-quantum state
$$\rho_{AB} = \frac{1}{2}|0\rangle\langle 0| \otimes |v_0\rangle\langle v_0| + \frac{1}{2}|1\rangle\langle 1| \otimes |v_1\rangle\langle v_1|, \qquad |v_k\rangle = R(b/2)|k\rangle.$$
Then $\mathrm{LHS} = 2(\ln 2 + \frac{1}{50}\ln\frac{1}{50} + \frac{49}{50}\ln\frac{49}{50}) \approx 1.717119\text{ bits}$, whereas $c''/4 = \sqrt{25/24} + \sqrt{25/7}$ gives $\mathrm{RHS} = \ln(\sqrt{25/24} + \sqrt{25/7}) \approx 1.541239\text{ bits}$, a violation of $+0.175880$ bits ($+0.121911$ nats). This is also certified in pure integer arithmetic by `verify.py`.

## Remark 2 (Why the Inequality Fails and Why Symmetric/Haar Sampling Missed It)

By Cauchy–Schwarz,
$$c''(A,B)\, c''(B,A) = \left(\sum_{i,j} \sqrt{\alpha_{ij}}\right)\left(\sum_{k,l} \frac{1}{\sqrt{\beta_{kl}}}\right)\left(\sum_{k,l} \sqrt{\beta_{kl}}\right)\left(\sum_{i,j} \frac{1}{\sqrt{\alpha_{ij}}}\right) \ge (d^2)^2 \cdot (d^2)^2 = d^8,$$
so whenever $A$ and $B$ have identical overlap matrices (or in at least one of the two party orderings), $\log c'' - 2\log d \ge 2\log d \ge I_1 + I_2$ holds trivially. Violation occurs in the asymmetric regime where $A^{(1)}, A^{(2)}$ are close (so $\sum_{i,j} \sqrt{\alpha_{ij}} \approx d$) while $B^{(1)}, B^{(2)}$ are moderately separated. For general $d \ge 4$, taking $A^{(1)} = A^{(2)} = B^{(1)} = I_d$, $B^{(2)} = I_d + \frac{e^{it}-1}{d} J_d$ (with $J_d$ the all-ones matrix and fixed $t = 0.35$), and $|\psi\rangle = (I_d \otimes W)|\Phi^+\rangle$ where $W = I_d + \frac{e^{it/2}-1}{d} J_d$ ($W^T = W$, unitary), the matrix $B^{(2)}$ has $d$ diagonal entries of size $1 - O_t(1/d)$ and $d(d-1)$ off-diagonal entries of size $|e^{it}-1|/d = \Theta_t(1/d)$. Thus $\sum_{k,l} |B^{(2)}_{kl}|^{-1/2} = \Theta_t(d^{5/2})$, so $c''/d^2 = \Theta_t(d^{3/2})$ and $\mathrm{RHS} = \frac{3}{2}\log d + O_t(1)$, whereas each outcome distribution $P^{(1)} = \frac{1}{d}|W|^{\circ 2}$ and $P^{(2)} = \frac{1}{d}|(B^{(2)})^\dagger W|^{\circ 2}$ puts mass $\frac{1}{d}|1 + (e^{\pm it/2}-1)/d|^2 = \frac{1}{d}(1 - O_t(1/d))$ on each diagonal entry $(i,i)$ (and $O_t(1/d^3)$ on each off-diagonal entry), giving $H(P^{(s)}|A) = O_t((\log d)/d) = o(1)$, $\mathrm{LHS} = 2\log d - o(1)$, and hence an unbounded gap $\mathrm{LHS} - \mathrm{RHS} = \frac{1}{2}\log d - O_t(1) \to +\infty$ as $d \to \infty$ (at $t = 0.35$: $d = 4$ gives $3.8800 > 3.4820$, $+0.3980$ bits; $d = 5$: $+0.5207$ bits; $d = 6$: $+0.6276$ bits; $d = 8$: $+0.8058$ bits).
