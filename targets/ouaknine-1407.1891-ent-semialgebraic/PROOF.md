# Proof: `ENT` Is Not Semi-Algebraic in General

## Main Result

**Theorem (answers `arXiv:1407.1891v2` `preliminaries.tex` L85–92: NO).**
Consider the homogeneous simple integer linear loop in dimension $d = 4$ with single guard ($m = 1$, $\boldsymbol{a} = \boldsymbol{0}$, $c = 0$):
$$\boldsymbol{x} \leftarrow \boldsymbol{u} \; ; \; \mathbf{while}\; x_1 + x_3 + x_4 \ge 0 \;\mathbf{do}\; \boldsymbol{x} \leftarrow A\boldsymbol{x},$$
where
$$A := \begin{pmatrix} 6 & -8 & 0 & 0 \\ 8 & 6 & 0 & 0 \\ 0 & 0 & 10 & 0 \\ 0 & 0 & 0 & 5 \end{pmatrix} \in \mathbb{Z}^{4 \times 4}, \qquad B := \begin{pmatrix} 1 & 0 & 1 & 1 \end{pmatrix} \in \mathbb{Z}^{1 \times 4}.$$
Then $A$ is invertible ($\det A = 5000$) and diagonalisable over $\mathbb{C}$ (four distinct eigenvalues $6 + 8i, 6 - 8i, 10, 5$), yet the set
$$\mathit{ENT} = \{\boldsymbol{u} \in \mathbb{R}^4 : \exists N \in \mathbb{N},\; \forall n \ge N,\; B A^n \boldsymbol{u} \ge 0\}$$
of eventually non-terminating points is **not** semi-algebraic.

*(Remark 1: The same holds with the loop guard strict $B\boldsymbol{x} > 0$, and in every dimension $d \ge 4$ by padding with unused coordinates.)*

*(Remark 2 — prior work on `NT` and $\mathbb{R}^d \setminus \mathit{NT}$: The separate question of whether $\mathit{NT}$ and $\mathbb{R}^d \setminus \mathit{NT}$ are semi-algebraic (`conclusion.tex` L61–63) was already answered NO in dimension $d = 3$ by Liyun Dai and Bican Xia, "Non-Termination Sets of Simple Linear Loops", `arXiv:1206.0232` [cs.LO], ICTAC 2012, LNCS 7521, pp. 61–73, `doi:10.1007/978-3-642-32943-2_5`, using $A = \mathrm{diag}(2,3,5)$ and $B = (1,2,1)$ — for which $\mathit{ENT} = \{x_3 > 0\} \cup \{x_3 = 0, x_2 > 0\} \cup \{x_3 = x_2 = 0, x_1 \ge 0\}$ is semi-algebraic. We retain the $\mathit{NT}$ facts below solely as a self-contained corollary of the same proof and make no novelty claim for `conclusion.tex` L61–63.)*

---

## Proof

### Step 1: Orbit Formula on an Algebraic Circle $C' \subset \mathbb{R}^4$

Let $\alpha := \arccos(3/5) \in (0, \pi/2)$, so $\cos\alpha = 3/5$, $\sin\alpha = 4/5$, and $6 \pm 8i = 10 e^{\pm i\alpha}$. For every $n \in \mathbb{N} = \{0, 1, 2, \dots\}$,
$$A^n = \begin{pmatrix} 10^n \cos(n\alpha) & -10^n \sin(n\alpha) & 0 & 0 \\ 10^n \sin(n\alpha) & 10^n \cos(n\alpha) & 0 & 0 \\ 0 & 0 & 10^n & 0 \\ 0 & 0 & 0 & 5^n \end{pmatrix}.$$
Dividing $B A^n \boldsymbol{u} \ge 0$ by $10^n > 0$ yields
$$B A^n \boldsymbol{u} \ge 0 \iff u_1 \cos(n\alpha) - u_2 \sin(n\alpha) + u_3 + u_4 \cdot 2^{-n} \ge 0.$$

Restrict to the real-algebraic circle
$$C' := \left\{\boldsymbol{u} \in \mathbb{R}^4 : u_1^2 + u_2^2 = 1,\; u_3 = 1,\; u_4 = -\frac{1}{16}\right\},$$
parameterised by $\boldsymbol{u}(\varphi) := (\cos\varphi, -\sin\varphi, 1, -1/16)$ for $\varphi \in [0, 2\pi)$. Since $\cos\varphi \cos(n\alpha) + \sin\varphi \sin(n\alpha) = \cos(n\alpha - \varphi)$, we have
$$B A^n \boldsymbol{u}(\varphi) \ge 0 \iff 1 + \cos(n\alpha - \varphi) \ge 2^{-(n+4)}.$$
Define the bad sets
$$E_n := \left\{\varphi \in [0, 2\pi) : 1 + \cos(n\alpha - \varphi) < 2^{-(n+4)}\right\} \qquad (n \in \mathbb{N}).$$
Then, writing $\Phi_{\mathit{ENT}} := \{\varphi \in [0, 2\pi) : \boldsymbol{u}(\varphi) \in \mathit{ENT}\}$ and $\Phi_{\mathit{NT}} := \{\varphi \in [0, 2\pi) : \boldsymbol{u}(\varphi) \in \mathit{NT}\}$, we have
$$\Phi_{\mathit{NT}} = [0, 2\pi) \setminus \bigcup_{n=0}^{\infty} E_n, \qquad \Phi_{\mathit{ENT}} = [0, 2\pi) \setminus \bigcap_{N=0}^{\infty} \bigcup_{n=N}^{\infty} E_n,$$
and in particular $\Phi_{\mathit{NT}} \subseteq \Phi_{\mathit{ENT}}$.

### Step 2: $\alpha/\pi \notin \mathbb{Q}$ and Density of $C' \setminus \mathit{ENT}$ (and $C' \setminus \mathit{NT}$)

First, $\alpha/\pi \notin \mathbb{Q}$: if $n\alpha = m\pi$ ($n \ge 1, m \in \mathbb{Z}$), then $e^{2in\alpha} = 1$. Since $e^{i\alpha} = (3+4i)/5 = (2+i)^2 / ((2+i)(2-i)) = (2+i)/(2-i)$, this yields $(2+i)^{2n} = (2-i)^{2n}$ in the Gaussian integers $\mathbb{Z}[i]$ (a UFD). Because $2+i$ and $2-i$ are Gaussian primes of norm $5$ that are not associates (their ratio $(3+4i)/5 \notin \mathbb{Z}[i]$), this contradicts unique factorization.

Consequently, for every $N \in \mathbb{N}$, the set $\{\boldsymbol{u}(n\alpha - \pi) : n \ge N\}$ is dense in $C'$ (by Kronecker's theorem, or simply pigeonhole on the circle: for any $\varepsilon > 0$ there exist $k_2 > k_1 \ge 0$ with $0 < |(k_2 - k_1)\alpha \bmod 2\pi| < \varepsilon$, so $\{n\alpha - \pi : n \ge N\}$ hits every arc of length $\varepsilon$).

For each $N \in \mathbb{N}$, let
$$U_N := \bigcup_{n=N}^{\infty} \{\boldsymbol{u}(\varphi) \in C' : 1 + \cos(n\alpha - \varphi) < 2^{-(n+4)}\}.$$
Each $U_N$ is open in $C'$ and contains the dense set $\{\boldsymbol{u}(n\alpha - \pi) : n \ge N\}$ (since $1 + \cos\pi = 0 < 2^{-(n+4)}$), so $U_N$ is **open and dense** in $C'$. By the Baire category theorem on the compact metric space $C'$, the intersection $G := \bigcap_{N=0}^{\infty} U_N$ is **dense** in $C'$. Since $G = C' \setminus \mathit{ENT} \subseteq C' \setminus \mathit{NT}$, both $C' \setminus \mathit{ENT}$ and $C' \setminus \mathit{NT}$ are dense in $C'$.

*(Note: This argument also works verbatim for strict guard $B\boldsymbol{x} > 0$, replacing `<` with `≤` in $E_n$ and noting the open subset with `<` is already contained in the complement.)*

### Step 3: Full Measure of $\Phi_{\mathit{ENT}}$ and Positive Measure of $\Phi_{\mathit{NT}}$

Let $\mu$ denote $1$-dimensional Lebesgue measure on $[0, 2\pi)$. Fix any $n \in \mathbb{N}$. For any $t \in [0, 2\pi)$, put $\theta := (t - \pi)/2 \in [-\pi/2, \pi/2)$, so $1 + \cos t = 2\cos^2(t/2) = 2\sin^2\theta$. Because $\sin$ is concave on $[0, \pi/2]$ with $\sin 0 = 0$ and $\sin(\pi/2) = 1$, we have $|\sin\theta| \ge \frac{2}{\pi}|\theta|$ for all $\theta \in [-\pi/2, \pi/2]$. Therefore,
$$1 + \cos t < 2^{-(n+4)} \implies |\sin\theta| < 2^{-(n+5)/2} \implies |\theta| < \frac{\pi}{2} \cdot 2^{-(n+5)/2} \implies |t - \pi| < \pi \cdot 2^{-(n+5)/2}.$$
By translation invariance of Lebesgue measure on $\mathbb{R}/2\pi\mathbb{Z}$,
$$\mu(E_n) \le 2\pi \cdot 2^{-(n+5)/2} \qquad \text{for every } n \in \mathbb{N}.$$
Summing the geometric series gives
$$\sum_{n=0}^{\infty} \mu(E_n) \le 2\pi \sum_{n=0}^{\infty} 2^{-(n+5)/2} = 2\pi \cdot \frac{2^{-5/2}}{1 - 2^{-1/2}} = 2\pi \cdot \frac{1}{4(\sqrt{2} - 1)} = 2\pi \cdot \frac{\sqrt{2} + 1}{4} < 2\pi$$
(since $\sqrt{2} < 3 \iff 2 < 9$). By countable subadditivity:
1. **$\mu(\Phi_{\mathit{NT}}) > 0$:** $\mu\big(\bigcup_{n=0}^{\infty} E_n\big) \le \sum_{n=0}^{\infty} \mu(E_n) \le 2\pi \frac{\sqrt{2}+1}{4} < 2\pi$, so $\mu(\Phi_{\mathit{NT}}) \ge 2\pi \frac{3 - \sqrt{2}}{4} > 0$.
2. **$\mu(\Phi_{\mathit{ENT}}) = 2\pi$:** Since $\sum_{n=0}^{\infty} \mu(E_n) < \infty$, the tails vanish: $\mu\big(\bigcap_{N=0}^{\infty} \bigcup_{n=N}^{\infty} E_n\big) \le \lim_{N\to\infty} \sum_{n=N}^{\infty} \mu(E_n) = 0$ (first Borel–Cantelli lemma). Hence $\mu(\Phi_{\mathit{ENT}}) = 2\pi$.

*(For strict guard $B\boldsymbol{x} > 0$, replacing `<` with `≤` replaces strict inequalities with non-strict inequalities in the interval bound above, yielding the exact same upper bound $\mu(E_n) \le 2\pi \cdot 2^{-(n+5)/2}$.)*

### Step 4: Contradiction with Semi-Algebraicity

Consider the rational curve $\psi : \mathbb{R} \to C' \setminus \{(-1, 0, 1, -1/16)\}$ defined by
$$\psi(t) := \left(\frac{1 - t^2}{1 + t^2},\; \frac{-2t}{1 + t^2},\; 1,\; -\frac{1}{16}\right) = \boldsymbol{u}(2\arctan t).$$
Note that $\psi$ is a homeomorphism onto $C' \setminus \{(-1, 0, 1, -1/16)\}$ and $\varphi(t) := 2\arctan t$ is a $C^1$-diffeomorphism from $\mathbb{R}$ onto $(-\pi, \pi)$ (with strictly positive derivative $\frac{2}{1+t^2}$), so $\varphi$ maps finite sets to finite sets (measure $0$) and nondegenerate intervals to nondegenerate arcs.

Let $X \in \{\mathit{ENT}, \mathit{NT}\}$. If $X$ were semi-algebraic in $\mathbb{R}^4$, then $S := \psi^{-1}(X) \subseteq \mathbb{R}$ would be semi-algebraic in $\mathbb{R}$ (substituting the rational coordinates of $\psi(t)$ into the defining polynomial inequalities and clearing the strictly positive denominators $16$ and $(1 + t^2)^k$ produces a Boolean combination of integer polynomial inequalities in $t$). Every semi-algebraic subset of $\mathbb{R}$ is a **finite union of points and intervals**.
- If $S$ contains a nondegenerate open interval $(a, b)$, then $\psi((a, b))$ is a nonempty open arc in $C'$ contained in $C' \cap X$, contradicting Step 2 ($C' \setminus X$ is dense in $C'$).
- If $S$ contains no nondegenerate open interval, then $S$ is finite, so $\Phi_X \subseteq \{\pi\} \cup \varphi(S)$ (identified modulo $2\pi$) is finite and has Lebesgue measure $0$, contradicting Step 3 ($\mu(\Phi_{\mathit{ENT}}) = 2\pi > 0$ and $\mu(\Phi_{\mathit{NT}}) > 0$).

Hence $\mathit{ENT}$ is **not** semi-algebraic. *(Corollary: The same argument also recovers non-semi-algebraicity of $\mathit{NT}$ and hence by complementation $\mathbb{R}^4 \setminus \mathit{NT}$; as noted in Remark 2, those two sets were previously shown non-semi-algebraic in 3D by Dai–Xia 2012, `arXiv:1206.0232`.)* $\square$
