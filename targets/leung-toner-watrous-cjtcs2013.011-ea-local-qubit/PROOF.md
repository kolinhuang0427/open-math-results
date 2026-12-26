# Proof: Non-Closure of Entanglement-Assisted Local Quantum Channels for 2-Dimensional Inputs

## Theorem

Let $S, T, A, B$ be finite-dimensional complex Euclidean spaces with $\dim(S) \ge 2$, $\dim(T) \ge 2$, $\dim(A) \ge 3$, and $\dim(B) \ge 3$. Then the set $\mathcal{L}(S, T; A, B)$ of entanglement-assisted local quantum channels $\Phi : L(S \otimes T) \to L(A \otimes B)$ is **not** closed (in the standard topology on linear maps between finite-dimensional spaces, equivalently in the diamond norm or the trace norm on Choi operators).

In particular, setting $S = T = \mathbb{C}^2$ and $A = B = \mathbb{C}^3$ answers the open question of Leung, Toner, and Watrous (*CJTCS* 2013, Art. 11, p. 11) in the negative.

*(Recall that $\Phi : L(S \otimes T) \to L(A \otimes B)$ belongs to $\mathcal{L}(S, T; A, B)$ if there exist finite-dimensional complex Euclidean spaces $X_A, X_B$, a density operator $\rho \in D(X_A \otimes X_B)$, and quantum channels (completely positive trace-preserving maps) $\Psi_A : L(S \otimes X_A) \to L(A)$ and $\Psi_B : L(T \otimes X_B) \to L(B)$ such that $\Phi(\xi) = (\Psi_A \otimes \Psi_B)(\rho \otimes \xi)$ for all $\xi \in L(S \otimes T)$, under the natural identification $(S \otimes T) \otimes (X_A \otimes X_B) \cong (S \otimes X_A) \otimes (T \otimes X_B)$.)*

---

## Proof

We first construct an explicit sequence $\{\Phi_N\}_{N=1}^{\infty} \subset \mathcal{L}(\mathbb{C}^2, \mathbb{C}^2; \mathbb{C}^3, \mathbb{C}^3)$ and its limit channel $\Phi$, then show $\Phi \notin \mathcal{L}(\mathbb{C}^2, \mathbb{C}^2; \mathbb{C}^3, \mathbb{C}^3)$, and finally extend to arbitrary $\dim(S), \dim(T) \ge 2$ and $\dim(A), \dim(B) \ge 3$.

Let $S = T = \mathbb{C}^2$ have orthonormal basis $\{|0\rangle, |1\rangle\}$, and let $A = B = \mathbb{C}^3$ have orthonormal basis $\{|0\rangle, |1\rangle, |2\rangle\}$. Set
$$a := \frac{1}{\sqrt{2}}, \qquad |\beta\rangle := \frac{1}{\sqrt{2}}\bigl(|00\rangle + |11\rangle\bigr) \in \mathbb{C}^2 \otimes \mathbb{C}^2, \qquad |\varphi\rangle := \frac{1}{\sqrt{2}}\bigl(|11\rangle + |22\rangle\bigr) \in A \otimes B.$$

### Step 1. Explicit sequence of entanglement-assisted local channels $\Phi_N$

Fix any integer $N \ge 1$. Let
$$X_A = X_B = Y_A = Y_B := (\mathbb{C}^2)^{\otimes (N+1)},$$
with computational basis vectors $|x_1, \dots, x_{N+1}\rangle$ for $(x_1, \dots, x_{N+1}) \in \{0, 1\}^{N+1}$.

For each $k \in \{1, \dots, N+1\}$, define the unit vector in $X_A \otimes X_B$ (identifying $(\mathbb{C}^2)^{\otimes (N+1)} \otimes (\mathbb{C}^2)^{\otimes (N+1)}$ slotwise with $(\mathbb{C}^2 \otimes \mathbb{C}^2)^{\otimes (N+1)}$):
$$|\eta_k\rangle := |00\rangle^{\otimes k} \otimes |\beta\rangle^{\otimes (N+1-k)}.$$
In particular, $|\eta_{N+1}\rangle = |00\rangle^{\otimes (N+1)}$. Since $\langle 00 | 00 \rangle = \langle \beta | \beta \rangle = 1$ and $\langle 00 | \beta \rangle = \langle \beta | 00 \rangle = a$, we have for all $k, k' \in \{1, \dots, N+1\}$:
$$\langle \eta_{k'} | \eta_k \rangle = a^{|k - k'|}. \tag{1}$$

Define the normalized shared pure state $|E_N\rangle \in X_A \otimes X_B$ and its shifted counterpart $|E'_N\rangle \in Y_A \otimes Y_B$ by
$$|E_N\rangle := \frac{1}{\sqrt{M_N}} \sum_{k=1}^{N} |\eta_k\rangle, \qquad |E'_N\rangle := \frac{1}{\sqrt{M_N}} \sum_{k=1}^{N} |\eta_{k+1}\rangle,$$
where, by (1),
$$M_N := \left\| \sum_{k=1}^{N} |\eta_k\rangle \right\|^2 = \sum_{k=1}^{N} \sum_{k'=1}^{N} a^{|k - k'|}.$$
Because every term $a^{|k - k'|}$ is strictly positive and each diagonal term ($k = k'$) equals $1$, we have
$$M_N \ge N \ge 1, \tag{2}$$
and by (1), $\||E'_N\rangle\|^2 = M_N^{-1} \sum_{k,k'=1}^{N} a^{|(k+1)-(k'+1)|} = M_N^{-1} M_N = 1$, so both $|E_N\rangle$ and $|E'_N\rangle$ are unit vectors.

Define the linear operator $W : \mathbb{C}^2 \otimes (\mathbb{C}^2)^{\otimes (N+1)} \to \mathbb{C}^3 \otimes (\mathbb{C}^2)^{\otimes (N+1)}$ on computational basis vectors by
$$W\bigl(|0\rangle \otimes |x_1, \dots, x_{N+1}\rangle\bigr) := |0\rangle \otimes |x_1, \dots, x_{N+1}\rangle,$$
$$W\bigl(|1\rangle \otimes |x_1, \dots, x_{N+1}\rangle\bigr) := |1 + x_{N+1}\rangle \otimes |0, x_1, \dots, x_N\rangle.$$

**Claim 1.** $W$ is an isometry ($W^* W = I$).

*Proof of Claim 1.* On the subspace $\{|0\rangle\} \otimes (\mathbb{C}^2)^{\otimes (N+1)}$, $W$ maps distinct computational basis vectors to distinct computational basis vectors whose first register is $|0\rangle$. On the subspace $\{|1\rangle\} \otimes (\mathbb{C}^2)^{\otimes (N+1)}$, the map $(x_1, \dots, x_{N+1}) \mapsto (1 + x_{N+1}, 0, x_1, \dots, x_N)$ is injective (since $x_{N+1}$ and $x_1, \dots, x_N$ are uniquely recovered from the output tuple), so $W$ maps distinct computational basis vectors to distinct computational basis vectors whose first register lies in $\{|1\rangle, |2\rangle\}$. Because $0 \notin \{1, 2\}$, the two image sets are disjoint. Hence $W$ maps the entire orthonormal computational basis of $\mathbb{C}^2 \otimes (\mathbb{C}^2)^{\otimes (N+1)}$ to an orthonormal set in $\mathbb{C}^3 \otimes (\mathbb{C}^2)^{\otimes (N+1)}$, so $W^* W = I$. $\square$

Let $W_A : S \otimes X_A \to A \otimes Y_A$ and $W_B : T \otimes X_B \to B \otimes Y_B$ be two copies of $W$, and define local quantum channels $\Psi_A : L(S \otimes X_A) \to L(A)$ and $\Psi_B : L(T \otimes X_B) \to L(B)$ by
$$\Psi_A(\sigma) := \mathrm{Tr}_{Y_A}(W_A \sigma W_A^*), \qquad \Psi_B(\tau) := \mathrm{Tr}_{Y_B}(W_B \tau W_B^*).$$
Since $W_A$ and $W_B$ are isometries, $\Psi_A$ and $\Psi_B$ are CPTP maps. Setting $\rho_N := |E_N\rangle\langle E_N| \in D(X_A \otimes X_B)$ and
$$\Phi_N(\xi) := (\Psi_A \otimes \Psi_B)(\rho_N \otimes \xi),$$
we have $\Phi_N \in \mathcal{L}(\mathbb{C}^2, \mathbb{C}^2; \mathbb{C}^3, \mathbb{C}^3)$ for every $N \ge 1$.

For each $(i, j) \in \{0, 1\}^2$, define the unit vector
$$|\Omega_{ij}^{(N)}\rangle := (W_A \otimes W_B)\bigl(|i\rangle_S |j\rangle_T \otimes |E_N\rangle_{X_A X_B}\bigr) \in A \otimes B \otimes Y_A \otimes Y_B.$$
Then for all $i, j, i', j' \in \{0, 1\}$,
$$\Phi_N\bigl(|ij\rangle\langle i'j'|\bigr) = \mathrm{Tr}_{Y_A Y_B}\bigl(|\Omega_{ij}^{(N)}\rangle\langle \Omega_{i'j'}^{(N)}|\bigr). \tag{3}$$

---

### Step 2. Exact evaluation of all $16$ matrix units and convergence $\Phi_N \to \Phi$

We compute $|\Omega_{ij}^{(N)}\rangle$ explicitly for each $(i, j) \in \{0, 1\}^2$.

1. **Case $(i, j) = (0, 0)$.** Neither register shifts, so
   $$|\Omega_{00}^{(N)}\rangle = |00\rangle_{AB} \otimes |E_N\rangle_{Y_A Y_B}.$$

2. **Case $(i, j) = (1, 1)$.** For every $k \in \{1, \dots, N\}$, slot $N+1$ of $|\eta_k\rangle$ is $|\beta\rangle$ (since $k \le N < N+1$), and slots $1, \dots, N$ form $|00\rangle^{\otimes k} \otimes |\beta\rangle^{\otimes (N-k)}$. Applying $W_A \otimes W_B$ sends slot $N+1$ to $\frac{1}{\sqrt{2}}(|11\rangle + |22\rangle) = |\varphi\rangle_{AB}$ and prepends $|00\rangle$ to slots $1, \dots, N$, yielding $|00\rangle^{\otimes (k+1)} \otimes |\beta\rangle^{\otimes (N-k)} = |\eta_{k+1}\rangle_{Y_A Y_B}$. Summing over $k = 1, \dots, N$ gives
   $$|\Omega_{11}^{(N)}\rangle = |\varphi\rangle_{AB} \otimes |E'_N\rangle_{Y_A Y_B}.$$

3. **Case $(i, j) = (0, 1)$.** For each $k \in \{1, \dots, N\}$, expanding slot $N+1$ of $|\eta_k\rangle$ as $|\beta\rangle = a(|00\rangle + |11\rangle)$ and applying $W_A \otimes W_B$ leaves Alice's qubits $1, \dots, N+1$ in place (with slot $N+1$ holding $|b\rangle$, $b \in \{0, 1\}$), outputs $|0\rangle_A |1 + b\rangle_B$, sets Bob's $Y_B$-slot $1$ to $|0\rangle$, and shifts Bob's old slots $1, \dots, N$ into $Y_B$-slots $2, \dots, N+1$. Thus
   $$|\Omega_{01}^{(N)}\rangle = a\, |01\rangle_{AB} \otimes |\alpha_0^{(N)}\rangle_{Y_A Y_B} + a\, |02\rangle_{AB} \otimes |\alpha_1^{(N)}\rangle_{Y_A Y_B},$$
   where for $b \in \{0, 1\}$,
   $$|\alpha_b^{(N)}\rangle := \frac{1}{\sqrt{M_N}} \sum_{k=1}^{N} |u_{k, b}\rangle,$$
   and $|u_{k, b}\rangle \in Y_A \otimes Y_B$ has computational-basis expansion
   $$|u_{k, b}\rangle = a^{N-k} \sum_{\substack{x, y \in \{0,1\}^{N+1} \\ x_{N+1} = b,\; y_1 = 0 \\ x_m = y_{m+1}\;(1 \le m \le N) \\ x_1 = \dots = x_k = 0}} |x\rangle_{Y_A} |y\rangle_{Y_B}. \tag{4}$$
   Indeed, the $k$ pairs $(x_1, y_2), \dots, (x_k, y_{k+1})$ are fixed to $(0, 0)$, the $N - k$ pairs $(x_{k+1}, y_{k+2}), \dots, (x_N, y_{N+1})$ form $|\beta\rangle^{\otimes (N-k)}$ (each contributing factor $a$), $x_{N+1} = b$, and $y_1 = 0$.

4. **Case $(i, j) = (1, 0)$.** By swapping the roles of $A$ and $B$,
   $$|\Omega_{10}^{(N)}\rangle = a\, |10\rangle_{AB} \otimes |\tilde{\alpha}_0^{(N)}\rangle_{Y_A Y_B} + a\, |20\rangle_{AB} \otimes |\tilde{\alpha}_1^{(N)}\rangle_{Y_A Y_B},$$
   where $|\tilde{\alpha}_b^{(N)}\rangle := M_N^{-1/2} \sum_{k=1}^{N} |\tilde{u}_{k, b}\rangle$ and
   $$|\tilde{u}_{k, b}\rangle = a^{N-k} \sum_{\substack{x, y \in \{0,1\}^{N+1} \\ y_{N+1} = b,\; x_1 = 0 \\ y_m = x_{m+1}\;(1 \le m \le N) \\ y_1 = \dots = y_k = 0}} |x\rangle_{Y_A} |y\rangle_{Y_B}. \tag{5}$$

For reference, the computational-basis expansion of $|\eta_r\rangle$ for any $r \in \{1, \dots, N+1\}$ is
$$|\eta_r\rangle = a^{N+1-r} \sum_{\substack{x, y \in \{0,1\}^{N+1} \\ x_m = y_m\;(1 \le m \le N+1) \\ x_1 = \dots = x_r = 0}} |x\rangle_{Y_A} |y\rangle_{Y_B}. \tag{6}$$

We now evaluate all $10$ upper-triangular blocks of (3) (the remaining $6$ follow by Hermiticity $\Phi_N(|i'j'\rangle\langle ij|) = \Phi_N(|ij\rangle\langle i'j'|)^*$):

- **Diagonal blocks:**
  - $\Phi_N(|00\rangle\langle 00|) = \langle E_N | E_N \rangle \, |00\rangle\langle 00| = |00\rangle\langle 00|$.
  - $\Phi_N(|11\rangle\langle 11|) = \langle E'_N | E'_N \rangle \, |\varphi\rangle\langle\varphi| = |\varphi\rangle\langle\varphi|$.
  - For $|01\rangle\langle 01|$, since $x_{N+1} = b$ separates $|u_{k,0}\rangle$ and $|u_{k',1}\rangle$, we have $\langle u_{k', b'} | u_{k, b} \rangle = \delta_{b, b'} a^{|k - k'|}$ (matching the $N$-pair inner product of $|00\rangle^{\otimes k} |\beta\rangle^{\otimes (N-k)}$ and $|00\rangle^{\otimes k'} |\beta\rangle^{\otimes (N-k')}$). Hence $\langle \alpha_{b'}^{(N)} | \alpha_b^{(N)} \rangle = \delta_{b, b'}$, and since $a^2 = \frac{1}{2}$,
    $$\Phi_N(|01\rangle\langle 01|) = \frac{1}{2}\bigl(|01\rangle\langle 01| + |02\rangle\langle 02|\bigr).$$
  - By $A \leftrightarrow B$ symmetry,
    $$\Phi_N(|10\rangle\langle 10|) = \frac{1}{2}\bigl(|10\rangle\langle 10| + |20\rangle\langle 20|\bigr).$$

- **Block $|00\rangle\langle 11|$:** We have $\Phi_N(|00\rangle\langle 11|) = c_N \, |00\rangle\langle\varphi|$, where by (1),
  $$c_N := \langle E'_N | E_N \rangle = \frac{1}{M_N} \sum_{k=1}^{N} \sum_{k'=1}^{N} a^{|k - (k' + 1)|} = \frac{1}{M_N} \sum_{k=1}^{N} \sum_{m=2}^{N+1} a^{|k - m|}.$$
  Subtracting this sum from $M_N = \sum_{k=1}^{N} \sum_{m=1}^{N} a^{|k - m|}$ cancels all terms with $2 \le m \le N$ and telescopes the remaining boundary terms:
  $$M_N - \sum_{k=1}^{N} \sum_{m=2}^{N+1} a^{|k - m|} = \sum_{k=1}^{N} a^{k - 1} - \sum_{k=1}^{N} a^{N + 1 - k} = \sum_{j=0}^{N-1} a^j - \sum_{j=1}^{N} a^j = 1 - a^N.$$
  Therefore,
  $$c_N = 1 - \frac{1 - a^N}{M_N}. \tag{7}$$
  Since $0 < 1 - a^N < 1$ and $M_N \ge N$ by (2), we obtain $1 - \frac{1}{N} < c_N < 1$, so $\lim_{N \to \infty} c_N = 1$.

- **Blocks $|00\rangle\langle 01|$ and $|00\rangle\langle 10|$:** Compare the basis-support constraints of (4) (with index $k' \in \{1, \dots, N\}$ and bit $b$) and (6) (with $r = k \in \{1, \dots, N\}$). Any pair $(x, y) \in \{0, 1\}^{N+1} \times \{0, 1\}^{N+1}$ contributing to $\langle u_{k', b} | \eta_k \rangle$ satisfies $y_1 = 0$, $x_m = y_m$ for all $1 \le m \le N+1$, and $x_m = y_{m+1}$ for all $1 \le m \le N$, which forces
  $$0 = y_1 = x_1 = y_2 = x_2 = \dots = y_N = x_N = y_{N+1} = x_{N+1} = b.$$
  Thus $\langle u_{k', 1} | \eta_k \rangle = 0$, while for $b = 0$ the unique common basis vector is $x = y = 0^{N+1}$ (which satisfies $x_1 = \dots = x_k = 0$ and $x_1 = \dots = x_{k'} = 0$), giving $\langle u_{k', 0} | \eta_k \rangle = a^{(N+1-k) + (N-k')}$. Define
  $$d_N := \frac{a}{M_N} \sum_{k=1}^{N} \sum_{k'=1}^{N} a^{(N+1-k) + (N-k')} = \frac{1}{M_N} \left(\sum_{j=1}^{N} a^j\right)^2. \tag{8}$$
  Then $\Phi_N(|00\rangle\langle 01|) = d_N\, |00\rangle\langle 01|$, and by $A \leftrightarrow B$ symmetry, $\Phi_N(|00\rangle\langle 10|) = d_N\, |00\rangle\langle 10|$.

- **Blocks $|01\rangle\langle 11|$ and $|10\rangle\langle 11|$:** Comparing (4) (with index $k \in \{1, \dots, N\}$ and bit $b$) and (6) (with $r = k' + 1 \in \{2, \dots, N+1\}$) yields the exact same chain $0 = y_1 = x_1 = \dots = x_{N+1} = b$. Thus $\langle \eta_{k'+1} | u_{k, 1} \rangle = 0$, and for $b = 0$ the unique common basis vector $x = y = 0^{N+1}$ satisfies $x_1 = \dots = x_k = 0$ and $x_1 = \dots = x_{k'+1} = 0$, giving $\langle \eta_{k'+1} | u_{k, 0} \rangle = a^{(N-k) + (N-k')}$. Since $a \cdot a^{(N-k)+(N-k')} = \sqrt{2}\, a^{(N+1-k)+(N+1-k')}$, we get
  $$\Phi_N(|01\rangle\langle 11|) = \sqrt{2}\, d_N\, |01\rangle\langle\varphi| = d_N\bigl(|01\rangle\langle 11| + |01\rangle\langle 22|\bigr),$$
  and by $A \leftrightarrow B$ symmetry,
  $$\Phi_N(|10\rangle\langle 11|) = \sqrt{2}\, d_N\, |10\rangle\langle\varphi| = d_N\bigl(|10\rangle\langle 11| + |10\rangle\langle 22|\bigr).$$

- **Block $|01\rangle\langle 10|$:** Comparing (4) (with $k, b$) and (5) (with $k', b'$), any common basis vector $(x, y)$ satisfies $x_1 = 0$, $y_1 = 0$, $x_m = y_{m+1}$, and $y_m = x_{m+1}$ for all $1 \le m \le N$. These link into two chains covering all coordinates:
  $$0 = x_1 = y_2 = x_3 = y_4 = \dots, \qquad 0 = y_1 = x_2 = y_3 = x_4 = \dots,$$
  forcing $x = y = 0^{N+1}$, and in particular $b = x_{N+1} = 0$ and $b' = y_{N+1} = 0$. Hence $\langle \tilde{u}_{k', b'} | u_{k, b} \rangle = 0$ unless $b = b' = 0$, in which case the unique common basis vector $x = y = 0^{N+1}$ gives $\langle \tilde{u}_{k', 0} | u_{k, 0} \rangle = a^{(N-k)+(N-k')}$. Multiplying by $a^2$ from $|\Omega_{01}^{(N)}\rangle$ and $|\Omega_{10}^{(N)}\rangle$ yields
  $$\Phi_N(|01\rangle\langle 10|) = \frac{a^2}{M_N} \sum_{k=1}^{N} \sum_{k'=1}^{N} a^{(N-k)+(N-k')}\, |01\rangle\langle 10| = d_N\, |01\rangle\langle 10|.$$

Now bound $d_N$: since $0 < a = 1/\sqrt{2} < 1$,
$$\sum_{j=1}^{N} a^j < \frac{a}{1 - a} = \frac{1}{\sqrt{2} - 1} = \sqrt{2} + 1,$$
so by (2) and (8),
$$0 < d_N < \frac{(\sqrt{2} + 1)^2}{M_N} = \frac{3 + 2\sqrt{2}}{M_N} < \frac{6}{N} \xrightarrow{N \to \infty} 0,$$
where $3 + 2\sqrt{2} < 6$ holds because $(2\sqrt{2})^2 = 8 < 9 = 3^2$.

Define the linear map $\Phi : L(\mathbb{C}^2 \otimes \mathbb{C}^2) \to L(\mathbb{C}^3 \otimes \mathbb{C}^3)$ on matrix units by
$$\begin{aligned}
\Phi(|00\rangle\langle 00|) &= |00\rangle\langle 00|, &
\Phi(|11\rangle\langle 11|) &= |\varphi\rangle\langle\varphi|, \\
\Phi(|01\rangle\langle 01|) &= \tfrac{1}{2}\bigl(|01\rangle\langle 01| + |02\rangle\langle 02|\bigr), &
\Phi(|10\rangle\langle 10|) &= \tfrac{1}{2}\bigl(|10\rangle\langle 10| + |20\rangle\langle 20|\bigr), \\
\Phi(|00\rangle\langle 11|) &= |00\rangle\langle\varphi|, &
\Phi(|11\rangle\langle 00|) &= |\varphi\rangle\langle 00|,
\end{aligned}$$
and $\Phi(|ij\rangle\langle i'j'|) = 0$ for the remaining $10$ matrix units. Since $c_N \to 1$ and $d_N \to 0$, every matrix entry of the Choi operator $J(\Phi_N) = \sum_{i,j,i',j'} |ij\rangle\langle i'j'| \otimes \Phi_N(|ij\rangle\langle i'j'|)$ converges to the corresponding entry of $J(\Phi)$. Because $L(\mathbb{C}^2 \otimes \mathbb{C}^2)$ and $L(\mathbb{C}^3 \otimes \mathbb{C}^3)$ are finite-dimensional, all norms on linear maps between them are equivalent, so $\Phi_N \to \Phi$ in every channel norm (including the diamond norm). Furthermore, $\Phi$ is a valid quantum channel (explicitly, it has Kraus operators $K_0 = |00\rangle\langle 00| + |\varphi\rangle\langle 11|$, $K_1 = a|01\rangle\langle 01|$, $K_2 = a|02\rangle\langle 01|$, $K_3 = a|10\rangle\langle 10|$, $K_4 = a|20\rangle\langle 10|$, satisfying $\sum_{m=0}^4 K_m^* K_m = I_4$ and $\Phi(\xi) = \sum_{m=0}^4 K_m \xi K_m^*$; it also lies in the closed set of CPTP maps as a limit of CPTP maps $\Phi_N$).

---

### Step 3. $\Phi$ is not an entanglement-assisted local quantum channel

Suppose for contradiction that $\Phi \in \mathcal{L}(\mathbb{C}^2, \mathbb{C}^2; \mathbb{C}^3, \mathbb{C}^3)$. Then there exist finite-dimensional complex Euclidean spaces $X_A, X_B$, a density operator $\rho \in D(X_A \otimes X_B)$, and quantum channels $\Psi_A : L(S \otimes X_A) \to L(A)$ and $\Psi_B : L(T \otimes X_B) \to L(B)$ such that $\Phi(\xi) = (\Psi_A \otimes \Psi_B)(\rho \otimes \xi)$ for all $\xi \in L(S \otimes T)$.

Take a spectral decomposition $\rho = \sum_{m=1}^{q} p_m |\psi_m\rangle\langle\psi_m|$ with $p_m > 0$, $\sum_{m=1}^{q} p_m = 1$, and unit vectors $|\psi_m\rangle \in X_A \otimes X_B$ ($q \ge 1$). Take Stinespring representations of $\Psi_A$ and $\Psi_B$: finite-dimensional complex Euclidean spaces $Y_A, Y_B$ and linear isometries $V_A : S \otimes X_A \to A \otimes Y_A$, $V_B : T \otimes X_B \to B \otimes Y_B$ such that $\Psi_A(\sigma) = \mathrm{Tr}_{Y_A}(V_A \sigma V_A^*)$ and $\Psi_B(\tau) = \mathrm{Tr}_{Y_B}(V_B \tau V_B^*)$.

For each $m \in \{1, \dots, q\}$, define the unit vectors
$$|\Gamma_{0, m}\rangle := (V_A \otimes V_B)\bigl(|00\rangle_{ST} \otimes |\psi_m\rangle_{X_A X_B}\bigr), \qquad |\Gamma_{1, m}\rangle := (V_A \otimes V_B)\bigl(|11\rangle_{ST} \otimes |\psi_m\rangle_{X_A X_B}\bigr),$$
and the reduced operators $\sigma_{0, m} := \mathrm{Tr}_{Y_A Y_B}(|\Gamma_{0, m}\rangle\langle\Gamma_{0, m}|)$ and $\sigma_{1, m} := \mathrm{Tr}_{Y_A Y_B}(|\Gamma_{1, m}\rangle\langle\Gamma_{1, m}|)$ in $D(A \otimes B)$.

Then
$$\sum_{m=1}^{q} p_m \sigma_{0, m} = \Phi(|00\rangle\langle 00|) = |00\rangle\langle 00|, \qquad \sum_{m=1}^{q} p_m \sigma_{1, m} = \Phi(|11\rangle\langle 11|) = |\varphi\rangle\langle\varphi|.$$
Since $|00\rangle\langle 00|$ and $|\varphi\rangle\langle\varphi|$ are rank-$1$ projections (extreme points of $D(A \otimes B)$) and every $p_m > 0$, we must have $\sigma_{0, m} = |00\rangle\langle 00|$ and $\sigma_{1, m} = |\varphi\rangle\langle\varphi|$ for every $m \in \{1, \dots, q\}$.

In fact, for any pure bipartite vector $|\Gamma\rangle \in (A \otimes B) \otimes (Y_A \otimes Y_B)$ whose reduced density operator $\mathrm{Tr}_{Y_A Y_B}(|\Gamma\rangle\langle\Gamma|)$ equals a pure state $|\omega\rangle\langle\omega|$, its Schmidt decomposition has only a single nonzero term, so $|\Gamma\rangle = |\omega\rangle_{AB} \otimes |\chi\rangle_{Y_A Y_B}$ for some unit vector $|\chi\rangle \in Y_A \otimes Y_B$. Applying this to $|\Gamma_{0, m}\rangle$ and $|\Gamma_{1, m}\rangle$ yields unit vectors $|\chi_{0, m}\rangle, |\chi_{1, m}\rangle \in Y_A \otimes Y_B$ such that
$$|\Gamma_{0, m}\rangle = |00\rangle_{AB} \otimes |\chi_{0, m}\rangle_{Y_A Y_B}, \qquad |\Gamma_{1, m}\rangle = |\varphi\rangle_{AB} \otimes |\chi_{1, m}\rangle_{Y_A Y_B}. \tag{9}$$

Now evaluate the off-diagonal output $\Phi(|00\rangle\langle 11|)$:
$$|00\rangle\langle\varphi| = \Phi(|00\rangle\langle 11|) = \sum_{m=1}^{q} p_m\, \mathrm{Tr}_{Y_A Y_B}\bigl(|\Gamma_{0, m}\rangle\langle\Gamma_{1, m}|\bigr) = \left(\sum_{m=1}^{q} p_m \langle\chi_{1, m} | \chi_{0, m}\rangle\right) |00\rangle\langle\varphi|.$$
Taking the Hilbert–Schmidt inner product with $|00\rangle\langle\varphi|$ (or applying $\langle 00| \cdot |\varphi\rangle$) yields
$$\sum_{m=1}^{q} p_m \langle\chi_{1, m} | \chi_{0, m}\rangle = 1.$$
By Cauchy–Schwarz, $\operatorname{Re}\langle\chi_{1, m} | \chi_{0, m}\rangle \le |\langle\chi_{1, m} | \chi_{0, m}\rangle| \le \||\chi_{1, m}\rangle\| \cdot \||\chi_{0, m}\rangle\| = 1$ for every $m$. Since $p_m > 0$ and $\sum_{m=1}^{q} p_m = 1$, we must have $\operatorname{Re}\langle\chi_{1, m} | \chi_{0, m}\rangle = 1$ for every $m \in \{1, \dots, q\}$. Fixing $m = 1$,
$$\bigl\||\chi_{0, 1}\rangle - |\chi_{1, 1}\rangle\bigr\|^2 = \||\chi_{0, 1}\rangle\|^2 + \||\chi_{1, 1}\rangle\|^2 - 2\operatorname{Re}\langle\chi_{1, 1} | \chi_{0, 1}\rangle = 1 + 1 - 2 = 0,$$
so $|\chi_{0, 1}\rangle = |\chi_{1, 1}\rangle =: |\chi\rangle$.

Finally, compare the Schmidt rank $\operatorname{SR}(\cdot)$ (the rank of the reduced density operator on Alice's side) across the bipartition between Alice's spaces and Bob's spaces. Recall two elementary facts:
- For any pure bipartite state $|\zeta\rangle \in H_A \otimes H_B$ and any linear isometries $V_A : H_A \to H'_A$, $V_B : H_B \to H'_B$, the reduced operator of $(V_A \otimes V_B)|\zeta\rangle$ on $H'_A$ is $V_A \bigl(\mathrm{Tr}_{H_B}|\zeta\rangle\langle\zeta|\bigr) V_A^*$, which has the same rank as $\mathrm{Tr}_{H_B}|\zeta\rangle\langle\zeta|$ (since $V_A^* V_A = I_{H_A}$). Thus $\operatorname{SR}((V_A \otimes V_B)|\zeta\rangle) = \operatorname{SR}(|\zeta\rangle)$.
- For any two pure bipartite states $|\zeta_1\rangle \in H_A \otimes H_B$ and $|\zeta_2\rangle \in K_A \otimes K_B$, the reduced operator of $|\zeta_1\rangle \otimes |\zeta_2\rangle$ on $H_A \otimes K_A$ is the tensor product of their reduced operators, so $\operatorname{SR}(|\zeta_1\rangle \otimes |\zeta_2\rangle) = \operatorname{SR}(|\zeta_1\rangle)\,\operatorname{SR}(|\zeta_2\rangle)$.

Let $r := \operatorname{SR}(|\psi_1\rangle)$ and $s := \operatorname{SR}(|\chi\rangle)$. Because $X_A, X_B$ are finite-dimensional and $|\psi_1\rangle$ is a unit vector, $r$ is a finite positive integer ($1 \le r \le \min(\dim(X_A), \dim(X_B))$). Using (9) with $|\chi_{0,1}\rangle = |\chi_{1,1}\rangle = |\chi\rangle$:
- From $|\Gamma_{0, 1}\rangle = (V_A \otimes V_B)(|00\rangle \otimes |\psi_1\rangle) = |00\rangle \otimes |\chi\rangle$ and $\operatorname{SR}(|00\rangle) = 1$:
  $$r = 1 \cdot r = \operatorname{SR}(|\Gamma_{0, 1}\rangle) = 1 \cdot s = s.$$
- From $|\Gamma_{1, 1}\rangle = (V_A \otimes V_B)(|11\rangle \otimes |\psi_1\rangle) = |\varphi\rangle \otimes |\chi\rangle$, $\operatorname{SR}(|11\rangle) = 1$, and $\operatorname{SR}(|\varphi\rangle) = \operatorname{rank}\!\bigl(\tfrac{1}{2}|1\rangle\langle 1| + \tfrac{1}{2}|2\rangle\langle 2|\bigr) = 2$:
  $$r = 1 \cdot r = \operatorname{SR}(|\Gamma_{1, 1}\rangle) = 2 \cdot s = 2r.$$
This gives $r = 2r$ for a finite integer $r \ge 1$, a contradiction. Therefore $\Phi \notin \mathcal{L}(\mathbb{C}^2, \mathbb{C}^2; \mathbb{C}^3, \mathbb{C}^3)$, while $\Phi = \lim_{N \to \infty} \Phi_N$ with $\Phi_N \in \mathcal{L}(\mathbb{C}^2, \mathbb{C}^2; \mathbb{C}^3, \mathbb{C}^3)$, so $\mathcal{L}(\mathbb{C}^2, \mathbb{C}^2; \mathbb{C}^3, \mathbb{C}^3)$ is not closed.

---

### Step 4. Extension to all $\dim(S), \dim(T) \ge 2$ and $\dim(A), \dim(B) \ge 3$

Let $S, T, A, B$ be arbitrary finite-dimensional complex Euclidean spaces with $d_S := \dim(S) \ge 2$, $d_T := \dim(T) \ge 2$, $d_A := \dim(A) \ge 3$, and $d_B := \dim(B) \ge 3$. Choose orthonormal sets $\{|0\rangle_S, |1\rangle_S\} \subset S$, $\{|0\rangle_T, |1\rangle_T\} \subset T$, $\{|0\rangle_A, |1\rangle_A, |2\rangle_A\} \subset A$, and $\{|0\rangle_B, |1\rangle_B, |2\rangle_B\} \subset B$, and extend them to orthonormal bases $\{|i\rangle_S\}_{i=0}^{d_S-1}$, $\{|j\rangle_T\}_{j=0}^{d_T-1}$, $\{|a\rangle_A\}_{a=0}^{d_A-1}$, $\{|b\rangle_B\}_{b=0}^{d_B-1}$.

Define local CPTP maps:
- $\iota_S : L(\mathbb{C}^2) \to L(S)$ and $\iota_T : L(\mathbb{C}^2) \to L(T)$ as the isometric embeddings $|i\rangle \mapsto |i\rangle_S$, $|j\rangle \mapsto |j\rangle_T$ ($i, j \in \{0, 1\}$);
- $\pi_S : L(S) \to L(\mathbb{C}^2)$ by $\pi_S(\sigma) := P_S \sigma P_S + \sum_{i=2}^{d_S-1} |0\rangle\langle i|_S \sigma |i\rangle_S\langle 0|$ (where $P_S := |0\rangle\langle 0|_S + |1\rangle\langle 1|_S$ and $\mathrm{ran}(P_S)$ is identified with $\mathbb{C}^2$ via $|0\rangle_S \mapsto |0\rangle, |1\rangle_S \mapsto |1\rangle$), and analogously $\pi_T : L(T) \to L(\mathbb{C}^2)$;
- $\iota_A : L(\mathbb{C}^3) \to L(A)$ and $\iota_B : L(\mathbb{C}^3) \to L(B)$ as the isometric embeddings $|a\rangle \mapsto |a\rangle_A$, $|b\rangle \mapsto |b\rangle_B$ ($a, b \in \{0, 1, 2\}$);
- $\pi_A : L(A) \to L(\mathbb{C}^3)$ by $\pi_A(\alpha) := P_A \alpha P_A + \sum_{a=3}^{d_A-1} |0\rangle\langle a|_A \alpha |a\rangle_A\langle 0|$ (with $P_A := \sum_{a=0}^2 |a\rangle\langle a|_A$), and analogously $\pi_B : L(B) \to L(\mathbb{C}^3)$.

Each $\pi_S, \pi_T, \pi_A, \pi_B$ is CPTP (explicit Kraus operators $P_S$ and $|0\rangle\langle i|_S$ satisfy $P_S^* P_S + \sum_{i \ge 2} |i\rangle_S\langle 0|0\rangle\langle i|_S = I_S$), and satisfies $\pi_S \circ \iota_S = \mathrm{id}_{L(\mathbb{C}^2)}$, $\pi_T \circ \iota_T = \mathrm{id}_{L(\mathbb{C}^2)}$, $\pi_A \circ \iota_A = \mathrm{id}_{L(\mathbb{C}^3)}$, and $\pi_B \circ \iota_B = \mathrm{id}_{L(\mathbb{C}^3)}$.

Set $\widetilde{\Phi}_N := (\iota_A \otimes \iota_B) \circ \Phi_N \circ (\pi_S \otimes \pi_T)$ and $\widetilde{\Phi} := (\iota_A \otimes \iota_B) \circ \Phi \circ (\pi_S \otimes \pi_T)$. Then:
1. Each $\widetilde{\Phi}_N$ belongs to $\mathcal{L}(S, T; A, B)$ (composing $\Psi_{A, N}, \Psi_{B, N}$ locally with $\pi_S, \pi_T$ on input and $\iota_A, \iota_B$ on output).
2. By continuity of composition with fixed linear maps, $\widetilde{\Phi}_N \to \widetilde{\Phi}$.
3. If $\widetilde{\Phi}$ belonged to $\mathcal{L}(S, T; A, B)$, then $(\pi_A \otimes \pi_B) \circ \widetilde{\Phi} \circ (\iota_S \otimes \iota_T) = \Phi$ would belong to $\mathcal{L}(\mathbb{C}^2, \mathbb{C}^2; \mathbb{C}^3, \mathbb{C}^3)$ (again by local composition), contradicting Step 3.

Hence $\mathcal{L}(S, T; A, B)$ is not closed. $\square$
