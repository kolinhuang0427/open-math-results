# Optimal Query–Witness Tradeoff for Finite-Angle `QMA_1` Quantum Oracles

**Target:** `aaronson-0806.0450-finite-qma1-tradeoff` (Scott Aaronson, *"On Perfect Completeness for QMA"*, `arXiv:0806.0450v3`, 23 Aug 2008 / *Quantum Inf. Comput.* 9(1–2):81–89, 2009, `doi:10.26421/QIC9.1-2-5`; `qma1.tex` §5 Open Problem 1).
**Verifier:** `verify.py` (exact zero-float SymPy + rational verification).

---

## Setting and Definitions

For $\theta \in \mathbb{R}$, let
$$U(\theta) := \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}.$$
Given a finite set $S \subset (0, 2\pi)$ of $|S| \ge 1$ pairwise distinct angles (equivalently, distinct modulo $2\pi$ and nonzero modulo $2\pi$), consider the promise problem $\mathrm{Rot}_S$:
- **NO instance:** $\theta = 0$ (i.e., $U(0) = I$).
- **YES instance:** $\theta \in S$.

A verifier $V$ with parameters $(T, Q)$ takes a $Q$-qubit quantum witness $|\varphi\rangle \in \mathbb{C}^N$ ($N := 2^Q$), uses arbitrary $1$- and $2$-qubit gates (and any number of ancilla qubits initialized to $|0\rangle$), makes at most $T$ (possibly adaptive) queries to $U(\theta)$ — and, for the lower bound, may also query $U(\theta)^{-1}$, controlled-$U(\theta)$, and controlled-$U(\theta)^{-1}$, with intermediate measurements — and satisfies:
- **Perfect completeness:** For every $\theta \in S$, there exists a unit vector $|\varphi_\theta\rangle \in \mathbb{C}^N$ such that $V$ accepts with probability $1$.
- **Soundness:** For $\theta = 0$, $V$ accepts with probability at most $1/2$ (in the lower bound, strictly less than $1$) for every unit vector $|\varphi\rangle \in \mathbb{C}^N$.

Write $T_{\mathrm{q}}(S, Q)$ for the minimum $T$ achievable by a $Q$-qubit quantum witness, and $T_{\mathrm{c}}(S, Q)$ for the minimum $T$ achievable by a classical $Q$-bit witness (i.e., Merlin sends a computational basis state $|j\rangle$, $j \in \{0, \dots, 2^Q - 1\}$, and soundness $\le 1/2$ still holds against all quantum cheating witnesses $|\varphi\rangle \in \mathbb{C}^{2^Q}$ — or equivalently, Arthur immediately measures the witness in the computational basis).

---

## Theorem (Complete Resolution of Open Problem 1)

1. **(Unconditional lower bound for all finite $S \subset (0, 2\pi)$):** For every finite set $S \subset (0, 2\pi)$ with $|S| \ge 1$ and every $(T, Q)$ verifier solving $\mathrm{Rot}_S$ with completeness $1$ and soundness $a(0) < 1$ (even with $U(\theta)^{\pm 1}$, controlled-$U(\theta)^{\pm 1}$, adaptive queries, and arbitrary gates),
   $$T \cdot 2^Q \ge \frac{|S|}{2}.$$
   In particular, $\max(T, 2^Q) \ge \sqrt{|S|/2}$, so either $T \ge \sqrt{|S|/2}$ or $Q \ge \frac{1}{2}\log_2 |S| - \frac{1}{2}$. This lower bound is sharp (e.g., $S = \{\pi/2, 3\pi/2\}$ admits $T = 1, Q = 0$, achieving $T \cdot 2^Q = 1 = |S|/2$ via $a(\theta) = \sin^2\theta$).

2. **(Matching classical-witness upper bound for $S \subset [1, 2]$):** For every finite $S \subset [\pi/4, 3\pi/4]$ (in particular every $S \subset [1, 2]$, matching Theorem `\ref{osep}` of `qma1.tex`) and every integer $Q \ge 0$, there exists a verifier solving $\mathrm{Rot}_S$ using **only a classical $Q$-bit witness** and **only uncontrolled forward queries to $U(\theta)$** (with $1$ ancilla qubit if $2^Q < |S|$, $0$ if $2^Q \ge |S|$, exact $1$- and $2$-qubit phase rotations, completeness $1$, and soundness $0$ for $2^Q < |S|$ or $\le 1/2$ for $2^Q \ge |S|$ — strictly $< 1/2$ on $[1, 2]$) with query complexity
   $$T_{\mathrm{c}}(S, Q) \le \begin{cases} 2 \lceil |S| / 2^Q \rceil & \text{if } 2^Q < |S|, \\ 1 & \text{if } 2^Q \ge |S|. \end{cases}$$

3. **(Optimal tradeoff & quantum vs. classical witnesses):** Combining (1) and (2), for every finite $S \subset [1, 2]$ ($|S| \ge 1$) and every integer $Q \ge 0$:
   $$\max\!\left(1,\; \frac{|S|}{2 \cdot 2^Q}\right) \;\le\; T_{\mathrm{q}}(S, Q) \;\le\; T_{\mathrm{c}}(S, Q) \;\le\; \begin{cases} 2 \lceil |S| / 2^Q \rceil < 4 |S| / 2^Q & \text{if } 2^Q < |S|, \\ 1 & \text{if } 2^Q \ge |S|. \end{cases}$$
   Thus:
   - *(Question 1)* **Yes:** either $T = |S|^{\Omega(1)}$ or $Q = \Omega(\log |S|)$ (indeed $T \cdot 2^Q \ge |S|/2$).
   - *(Question 2)* The optimal tradeoff on $S \subset [1, 2]$ is $T \cdot 2^Q = \Theta(|S|)$ for $2^Q \le |S|$ (and $T = 1$ for $2^Q \ge |S|$), tight up to a universal constant factor $< 8$ (in fact $T \le 4|S|/2^Q$ vs. $T \ge |S|/(2 \cdot 2^Q)$).
   - *(Question 3)* **No asymptotic advantage:** on $S \subset [1, 2]$ (and more generally on $S \subset [\delta, \pi - \delta]$ for fixed $\delta \in (0, \pi/2)$, see Remark 1), quantum witnesses are never more powerful than classical witnesses of the same size $Q$ beyond a constant factor in $T$ (at most factor $8$, and factor $1$ when $2^Q \ge |S|$).

*(Gate-basis caveat: Part 2 uses exact real phase rotations $e^{i\tilde\phi_k Z}$ and $e^{i\tilde\phi_k Z \otimes Z}$, matching `qma1.tex`'s arbitrary-gate model with zero approximation error; if $S_n$ consists of algebraic/computable angles, the resulting QSP phase angles are algebraic/computable as well, though we do not analyze finite-gate-set approximation or circuit uniformity/bit-length.)*

---

## Proof

### Proof of Part 1 (Lower Bound via Determinant Multiplicity)

Write $N := 2^Q$. Note that every entry of $U(\theta)$, $U(\theta)^{-1} = U(-\theta)$, $\mathrm{c}\text{-}U(\theta)$, and $\mathrm{c}\text{-}U(\theta)^{-1}$ is a polynomial of degree at most $1$ in $\cos\theta$ and $\sin\theta$. (Adaptive intermediate measurements may be pushed to the end of the circuit by the principle of deferred measurement, introducing fresh ancilla qubits initialized to $|0\rangle$ and oracle-independent controlled unitaries without changing the acceptance probability $a(\theta, |\varphi\rangle)$ or the query count $T$.)

By Lemma `\ref{vlem}` of `qma1.tex` (Beals et al. polynomial method applied to the $T$-query circuit), there exists an $N \times N$ matrix $E(\theta)$ such that:
1. every entry of $E(\theta)$ is a polynomial in $\cos\theta$ and $\sin\theta$ of degree at most $2T$;
2. $E(\theta)$ is Hermitian and satisfies $0 \preceq E(\theta) \preceq I_N$ for all $\theta \in \mathbb{R}$ (since $0 \le \langle \varphi | E(\theta) | \varphi \rangle = a(\theta, |\varphi\rangle) \le 1$ for every unit vector $|\varphi\rangle$);
3. $a(\theta) := \max_{\|\varphi\|=1} a(\theta, |\varphi\rangle) = \lambda_{\max}(E(\theta))$ for all $\theta \in \mathbb{R}$.

*(Double-check: for adaptive queries with controlled-$U^{\pm 1}$, each oracle call applies a block-diagonal unitary whose entries are $\{0, 1, \cos\theta, \pm\sin\theta\}$, all of degree $\le 1$ in $(\cos\theta, \sin\theta)$, so after $T$ queries every output amplitude on the witness state is a linear combination of entries of $|\varphi\rangle$ with coefficients of degree $\le T$ in $(\cos\theta, \sin\theta)$. Summing $|\langle v_i(\theta) | \varphi \rangle|^2$ over accepting basis states $i$ produces $E(\theta) = \sum_i |v_i(\theta)\rangle\langle v_i(\theta)|$ with entries of degree $\le 2T$ in $(\cos\theta, \sin\theta)$ — note $E(\theta)$ is even conjugate-symmetric since $\cos\theta, \sin\theta \in \mathbb{R}$!)*

Now substitute $\cos\theta = \frac{z + z^{-1}}{2}$ and $\sin\theta = \frac{z - z^{-1}}{2i}$ for $z \in \mathbb{C}^*$. Each entry of $I_N - E(\theta)$ becomes a complex Laurent polynomial in $z$ containing only monomials $z^r$ with $-2T \le r \le 2T$. Define the Laurent polynomial
$$f(z) := \det\bigl(I_N - \tilde{E}(z)\bigr),$$
where $\tilde{E}(z)$ denotes $E(\theta)$ with $\cos\theta, \sin\theta$ replaced by $\frac{z+z^{-1}}{2}, \frac{z-z^{-1}}{2i}$ (so $\tilde{E}(e^{i\theta}) = E(\theta)$ for all $\theta \in \mathbb{R}$). Since $f(z)$ is a sum of products of $N$ entries of $I_N - \tilde{E}(z)$, it contains only monomials $z^r$ with $-2TN \le r \le 2TN$. Hence
$$g(z) := z^{2TN} f(z) \in \mathbb{C}[z]$$
is an ordinary polynomial of degree at most $4TN$.

- **Nonzero:** At $\theta = 0$ ($z = 1$), since $a(0) = \lambda_{\max}(E(0)) < 1$, every eigenvalue of $I_N - E(0)$ is strictly positive. Therefore $g(1) = f(1) = \det(I_N - E(0)) > 0$, so $g$ is not identically zero.
- **Double roots on $S$:** Define the smooth real-valued function $h(\theta) := f(e^{i\theta}) = \det(I_N - E(\theta))$ for $\theta \in \mathbb{R}$. Because $I_N - E(\theta) \succeq 0$ for all $\theta \in \mathbb{R}$, we have $h(\theta) \ge 0$ for all $\theta \in \mathbb{R}$. For each $\theta_0 \in S$, perfect completeness gives $\lambda_{\max}(E(\theta_0)) = 1$, so $0$ is an eigenvalue of $I_N - E(\theta_0)$, hence $h(\theta_0) = 0$. Since $h(\theta_0) = 0$ is a global minimum of the differentiable function $h$, we also have $h'(\theta_0) = 0$.

  Now $g(e^{i\theta}) = e^{2iTN\theta} h(\theta)$. Evaluating at $\theta_0$ gives $g(e^{i\theta_0}) = 0$, and differentiating with respect to $\theta$ at $\theta_0$ yields
  $$i e^{i\theta_0} g'(e^{i\theta_0}) = 2iTN e^{2iTN\theta_0} h(\theta_0) + e^{2iTN\theta_0} h'(\theta_0) = 0.$$
  Since $i e^{i\theta_0} \ne 0$, we obtain $g'(e^{i\theta_0}) = 0$, so $e^{i\theta_0}$ is a root of $g$ of algebraic multiplicity at least $2$.

Because the angles in $S \subset (0, 2\pi)$ are pairwise distinct modulo $2\pi$, the points $\{e^{i\theta} : \theta \in S\}$ are $|S|$ pairwise distinct roots of the nonzero polynomial $g$, each of multiplicity at least $2$. Therefore
$$2|S| \le \deg(g) \le 4TN = 4 T \cdot 2^Q,$$
giving $T \cdot 2^Q \ge |S|/2$. Moreover, since $T \ge 0$ and $|S| \ge 1$, this forces $T \ge 1$ as well, and $\max(T, 2^Q) \ge \sqrt{T \cdot 2^Q} \ge \sqrt{|S|/2}$ (so either $T \ge \sqrt{|S|/2}$ or $Q \ge \frac{1}{2}\log_2 |S| - \frac{1}{2}$).

Finally, for $S = \{\pi/2, 3\pi/2\}$, the $1$-query, $0$-witness circuit applying $U(\theta)$ to $|0\rangle$ and accepting on $|1\rangle$ has $a(\theta) = \sin^2\theta$, giving $a(0) = 0$ and $a(\pi/2) = a(3\pi/2) = 1$, achieving $T \cdot 2^Q = 1 = |S|/2$. $\square$

---

### Proof of Part 2 (Matching Classical-Witness Upper Bound via Real QSP)

First note that $[1, 2] \subset (\pi/4, 3\pi/4)$ (since $\pi/4 < 0.79 < 1$ and $2 < 2.35 < 3\pi/4$). For any $\theta \in [\pi/4, 3\pi/4]$, we have $\sin\theta > 0$ and $|\cos\theta| \le 1/\sqrt{2}$, hence $\cos^2\theta \le 1/2$.

**Case 2a ($2^Q \ge |S|$): $T = 1$ query.**
Enumerate $S = \{\theta_0, \dots, \theta_{|S|-1}\}$. Arthur immediately measures the $Q$-qubit witness in the computational basis, obtaining $j \in \{0, \dots, 2^Q - 1\}$. If $j \ge |S|$, Arthur rejects. Otherwise, Arthur prepares $|0\rangle$, queries $U(\theta)$ once, applies the known single-qubit gate $U(-\theta_j)$, and accepts iff measuring in the computational basis yields $|0\rangle$. The acceptance probability given outcome $j < |S|$ is
$$\bigl|\langle 0 | U(-\theta_j) U(\theta) | 0 \rangle\bigr|^2 = \cos^2(\theta - \theta_j).$$
- If $\theta = \theta_{j^*} \in S$, the classical witness $|j^*\rangle$ accepts with probability $\cos^2(0) = 1$.
- If $\theta = 0$, every $j < |S|$ accepts with probability $\cos^2\theta_j \le 1/2$ (and $j \ge |S|$ with probability $0$), so every quantum cheating witness $|\varphi\rangle$ accepts with probability at most $1/2$.

**Case 2b ($2^Q < |S|$): $T \le 2 \lceil |S| / 2^Q \rceil$ queries, soundness $0$.**
We first build a $0$-witness verifier for any nonempty finite set $A = \{\theta_1, \dots, \theta_M\} \subset [\pi/4, 3\pi/4]$ using exactly $2M$ uncontrolled forward queries to $U(\theta)$ and $1$ ancilla qubit, with completeness $1$ on $A$ and soundness $0$ at $\theta = 0$.

Set $x_j := \cos\theta_j$ for $j \in [M]$; then $0 \le x_j^2 \le 1/2$, so $1 - x_j^2 \ge 1/2 \ge x_j^2$. Define the real polynomial
$$p(x) := \prod_{j=1}^M \frac{x^2 - x_j^2}{1 - x_j^2} \in \mathbb{R}[x].$$
Observe that:
1. $\deg(p) = 2M$ and $p$ has even parity ($2M \bmod 2 = 0$);
2. $p(1) = 1$, and $p(x_j) = 0$ for every $j \in [M]$;
3. for every $x \in [-1, 1]$ and every $j \in [M]$, $-(1 - x_j^2) \le -x_j^2 \le x^2 - x_j^2 \le 1 - x_j^2$, so $\bigl|\frac{x^2 - x_j^2}{1 - x_j^2}\bigr| \le 1$, and hence $|p(x)| \le 1$ on $[-1, 1]$.

By Gilyén–Su–Low–Wiebe (`arXiv:1806.01838v4`, Theorem `\ref{thm:cleverSOS}` applied to $\tilde{P} = p$, $\tilde{Q} \equiv 0$, $k = 2M$, together with Theorem `\ref{thm:basicCharacterisation}`), there exist real phases $\Phi = (\phi_0, \phi_1, \dots, \phi_{2M}) \in \mathbb{R}^{2M+1}$ and polynomials $P, Q \in \mathbb{C}[x]$ with $\mathrm{Re}(P(x)) = p(x)$ for all $x \in [-1, 1]$ such that
$$W_\Phi(x) := e^{i\phi_0 Z} \prod_{r=1}^{2M} \bigl(W(x)\, e^{i\phi_r Z}\bigr) = \begin{pmatrix} P(x) & i Q(x) \sqrt{1 - x^2} \\ i Q^*(x) \sqrt{1 - x^2} & P^*(x) \end{pmatrix} \qquad \forall x \in [-1, 1],$$
where $W(x) := \begin{pmatrix} x & i\sqrt{1 - x^2} \\ i\sqrt{1 - x^2} & x \end{pmatrix}$ and $Z = \mathrm{diag}(1, -1)$.

Now for every $\theta \in [0, \pi]$ (which includes $\theta = 0$ and all $\theta \in A \subset [\pi/4, 3\pi/4]$), we have $\sin\theta \ge 0$, so $\sin\theta = \sqrt{1 - \cos^2\theta}$, and direct multiplication gives
$$e^{-i\frac{\pi}{4} Z} U(\theta) e^{+i\frac{\pi}{4} Z} = \begin{pmatrix} e^{-i\pi/4} & 0 \\ 0 & e^{i\pi/4} \end{pmatrix} \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix} \begin{pmatrix} e^{i\pi/4} & 0 \\ 0 & e^{-i\pi/4} \end{pmatrix} = \begin{pmatrix} \cos\theta & i\sin\theta \\ i\sin\theta & \cos\theta \end{pmatrix} = W(\cos\theta).$$
Since diagonal matrices $e^{i\alpha Z}$ commute, setting $\tilde\phi_0 := \phi_0 - \pi/4$, $\tilde\phi_{2M} := \phi_{2M} + \pi/4$, and $\tilde\phi_r := \phi_r$ for $1 \le r \le 2M - 1$ yields (for all $\theta \in [0, \pi]$):
$$W_\Phi(\cos\theta) = e^{i\tilde\phi_0 Z} \left(\prod_{r=1}^{2M-1} U(\theta)\, e^{i\tilde\phi_r Z}\right) U(\theta)\, e^{i\tilde\phi_{2M} Z}.$$

Consider the following $2$-qubit circuit $\mathcal{C}_A(\theta)$ on `(anc, sys)` making exactly $2M$ **uncontrolled** forward queries to $U(\theta)$:
1. Initialize to $|+, 0\rangle = (H \otimes I)|0, 0\rangle$.
2. Apply the same sequence of gates as $W_\Phi(\cos\theta)$ (right-to-left: $e^{i\tilde\phi_{2M} Z}$, $U(\theta)$, ..., $U(\theta)$, $e^{i\tilde\phi_0 Z}$), replacing each $e^{i\tilde\phi_r Z}$ by the fixed $2$-qubit gate $e^{i\tilde\phi_r Z_{\mathrm{anc}} \otimes Z_{\mathrm{sys}}}$ and each $U(\theta)$ by $I_{\mathrm{anc}} \otimes U(\theta)$.
3. Apply $H \otimes I$, measure both qubits in the computational basis, and **accept iff the outcome is not $(0, 0)$**.

Because $e^{i\tilde\phi_r Z_{\mathrm{anc}} \otimes Z_{\mathrm{sys}}}$ acts as $e^{+i\tilde\phi_r Z}$ when `anc` $= |0\rangle$ and as $e^{-i\tilde\phi_r Z}$ when `anc` $= |1\rangle$, and because $U(\theta)$ has purely real entries (so $U(\theta)^* = U(\theta)$), step 2 maps $|+, 0\rangle$ to
$$\frac{1}{\sqrt{2}}\bigl(|0\rangle \otimes W_\Phi(\cos\theta)|0\rangle + |1\rangle \otimes W_\Phi(\cos\theta)^*|0\rangle\bigr).$$
Applying $H \otimes I$, the amplitude of $|0, 0\rangle$ is
$$\langle 0, 0 | \mathcal{C}_A(\theta) | 0, 0 \rangle = \frac{1}{2}\bigl(\langle 0 | W_\Phi(\cos\theta) | 0 \rangle + \langle 0 | W_\Phi(\cos\theta)^* | 0 \rangle\bigr) = \frac{P(\cos\theta) + P(\cos\theta)^*}{2} = \mathrm{Re}\bigl(P(\cos\theta)\bigr) = p(\cos\theta).$$
Therefore $\mathcal{C}_A(\theta)$ accepts with probability $1 - p(\cos\theta)^2$:
- For every $\theta \in A$: $p(\cos\theta) = 0 \implies$ accepts with probability **$1$**.
- For $\theta = 0$: $p(\cos 0) = p(1) = 1 \implies$ accepts with probability **$0$**.

Finally, for general $Q \ge 0$ with $2^Q < |S|$, partition $S = S_0 \sqcup S_1 \sqcup \dots \sqcup S_{2^Q - 1}$ into $2^Q$ nonempty subsets each of size $M_j := |S_j| \le \lceil |S| / 2^Q \rceil$. Arthur measures the $Q$-qubit witness in the computational basis to obtain $j \in \{0, \dots, 2^Q - 1\}$, then runs $\mathcal{C}_{S_j}(\theta)$ using $2 M_j \le 2 \lceil |S| / 2^Q \rceil$ uncontrolled queries to $U(\theta)$ (making at most $2\lceil |S|/2^Q \rceil$ queries on every branch).
- If $\theta \in S$, then $\theta \in S_{j^*}$ for a unique $j^*$, and the classical $Q$-bit witness $|j^*\rangle$ accepts with probability $1$.
- If $\theta = 0$, every outcome $j$ accepts with probability $0$, so every quantum witness $|\varphi\rangle$ accepts with probability $0 \le 1/2$.

### Proof of Part 3

For $2^Q < |S|$, write $u := |S| / 2^Q > 1$; then $\lceil u \rceil < u + 1 < 2u$, so $2\lceil |S|/2^Q \rceil < 4 |S|/2^Q$. Combining with Part 1 gives $|S|/(2 \cdot 2^Q) \le T_{\mathrm{q}}(S, Q) \le T_{\mathrm{c}}(S, Q) < 4 |S|/2^Q$. For $2^Q \ge |S|$, Part 1 forces $T_{\mathrm{q}}(S, Q) \ge 1$ and Part 2 gives $T_{\mathrm{c}}(S, Q) \le 1$, so $T_{\mathrm{q}}(S, Q) = T_{\mathrm{c}}(S, Q) = 1$. $\square$

---

## Remarks on General Sets $S \subset (0, 2\pi)$

1. **Any $S \subset [\delta, \pi - \delta]$ (fixed $\delta \in (0, \pi/2)$):** The exact same upper bound generalizes to $T_{\mathrm{c}}(S, Q) = O_\delta(\lceil |S| / 2^Q \rceil)$ by multiplying $q(x) := \prod_{j=1}^M \frac{x^2 - x_j^2}{1 - x_j^2}$ (which satisfies $0 \le q(x) \le 1$ on $[\cos\delta, 1]$ and $|q(x)| \le (\sin\delta)^{-2M}$ on $[-\cos\delta, \cos\delta]$) by the even Chebyshev filter $\frac{T_K(y(x))}{T_K(y_0)}$, where $y(x) := \frac{2x^2 - \cos^2\delta}{\cos^2\delta}$, $y_0 := y(1) = 1 + 2\tan^2\delta > 1$, and $K := \lceil (2M \ln(1/\sin\delta) + \ln 2) / \ln(1 + 2\tan\delta) \rceil$ (since $T_K(y_0) \ge \frac{1}{2}(y_0 + \sqrt{y_0^2 - 1})^K > \frac{1}{2}(1 + 2\tan\delta)^K$).
   *(The degree is $2M + 2K = O_\delta(M)$, and $|p(x)| \le 1$ on all of $[-1, 1]$ by evenness!)*
2. **Angles clustering near $0$:** If $S = \{1/M, 2/M, \dots, 1\}$, then $\|U(1/M) - I\|_{\mathrm{op}} = 2\sin\frac{1}{2M} \le \frac{1}{M}$ (and the same holds for $U^{\pm 1}$ and $\mathrm{c}\text{-}U^{\pm 1}$). By the standard hybrid telescoping bound, for any $T$-query verifier and any witness $|\varphi\rangle$, $\|V^{U(1/M)}|\varphi\rangle - V^{I}|\varphi\rangle\|_2 \le T / M$, so $|a(1/M, |\varphi\rangle) - a(0, |\varphi\rangle)| \le 2T / M$. Thus $a(1/M) = 1$ and $a(0) \le 1/2$ force $T \ge M/4$ for **every** $Q$ (even $Q = \infty$).
3. **Uncontrolled $U(\pi) = -I$:** If $\pi \in S$, then with only uncontrolled queries to $U(\theta)$, $U(\pi) = -I$ differs from $U(0) = I$ only by a global phase and is indistinguishable for any $(T, Q)$ (whereas controlled-$U(\theta)$ reduces $\theta \mapsto \theta/2$, turning $\pi$ into $\pi/2$).
