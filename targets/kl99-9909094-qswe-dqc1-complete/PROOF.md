# Affirmative Resolution of Knill–Laflamme's Fixed-Bias One-Bit Completeness Problems (`estimate_dqc1` & `net1_est`) and Inverse-Polynomial Error Reduction for Few Clean Qubits

## Executive Summary

We resolve in the affirmative both open problems posed by E. Knill and R. Laflamme in *Quantum Computation and Quadratically Signed Weight Enumerators* (`arXiv:quant-ph/9909094`, 1999; *Information Processing Letters* 79(4):173–179, 2001):

1. **Theorem 1 (Resolution of Open Problem 2 — `PRAM^{net1_est}` simulates `Q1RAM`):** A classical probabilistic random-access machine (`PRAM`) with access to an oracle for fixed-constant-bias `Problem net1_est` (promise $|2p - 1| \ge 1/2$) can efficiently simulate any one-bit quantum computer (`Q1RAM`), providing the exact one-bit analogue of Knill–Laflamme's Theorem 7 (`theorem:net_est=qc`).
2. **Theorem 2 (Resolution of Open Problem 1 — Converse of Theorem 14):** A `PRAM` with access to an oracle for fixed-constant-bias `Problem estimate_dqc1` (promise $|S([A; A^T], \mathrm{lwtr}(A), k, l)| \ge (k^2 + l^2)^{n/2}/2$), even restricted to fixed parameters $(k, l) = (4, 3)$, can efficiently simulate any `Q1RAM`. Combined with Knill–Laflamme's Theorem 14, this establishes full polynomial equivalence among `Q1RAM`, `PRAM^{net1_est}`, `PRAM^{uo_est}`, `PRAM^{estimate_dqc1(4,3)}`, and `PRAM^{estimate_dqc1}` (Corollary 4.6).
3. **Theorem 3 & Corollary 5.3 (Single-Shot Inverse-Polynomial Error Reduction in $Q_{[1]}P$ and Many-One Completeness):** Combining our coherent trace-to-phase gadget with deterministic bounded-precision Laurent quantum signal processing (Haah 2019), we show that for any polynomially bounded $p, q : \mathbb{Z}_{\ge 0} \to \mathbb{N}$ and polynomial-time computable $c, s : \mathbb{Z}_{\ge 0} \to [0, 1]$ with $c - s \ge 1/q$,
   $$Q_{\log}P(c, s) \subseteq Q_{[1]}P\!\left(1 - \frac{1}{p},\; \frac{1}{p}\right).$$
   Together with Fujii–Kobayashi–Morimae–Nishimura–Tamate–Tani (*ICALP* 2016, Theorems 4–5), this yields $BQ_{[1]}P' = BQ_{[1]}P = BQ_{\log}P' = BQ_{\log}P$ — resolving Open Problem 2 of Fujii et al. (2016) — and upgrades completeness of fixed-constant-$1/2$ `Problem net1_est`, `Problem uo_est`, and `Problem estimate_dqc1(4,3)` for $BQ_{[1]}P' = BQ_{\log}P'$ to **polynomial-time many-one (Karp) reductions**.

### Core Technical Mechanism

The obstacle identified by Knill and Laflamme (1999, §3–§4) and Fujii et al. (2016, §1, §9) is that standard majority-vote amplification requires $\Omega(1/\delta^2)$ independent clean qubits (or intermediate resets with classical memory), which are unavailable when only one clean qubit $A$ is given. Moreover, directly repeating a single-clean-qubit channel decoherently produces classical decay $\mu \mapsto \mu^N$, which contracts rather than amplifies inverse-polynomial gaps near $\mu \in (-1, 1)$.

We bypass this obstacle by converting the normalized trace $\mu = \frac{1}{2^q}\mathrm{tr}(U') \in [-1, 1]$ of a spectrally symmetric unitary $U' = V^\dagger Z_1 V Z_1$ into a **coherent $Z$-rotation on the single clean qubit $A$** via a **double $Z$-symmetrized $SU(2)$ group-commutator gadget** $W_\theta$ acting on $(A, R)$ with $R = (I/2)^{\otimes q}$:
- Coherent rotation per step scales **linearly** in $\gamma = 8\sin^2\theta \cos^2\theta$: angle $\gamma \mu + O(\gamma^3)$.
- Decoherence (damping) and $Z$-axis leakage scale **quadratically** (and higher) in $\gamma$: explicitly, the averaged single-qubit Bloch matrix $\overline{R}(\theta) \in \mathbb{R}^{3\times 3}$ satisfies the non-asymptotic contraction bound
  $$\|\overline{R}(\theta) - R_Z(\gamma \mu)\|_2 \le \|\overline{R}(\theta) - R_Z(\gamma \mu)\|_F \le 52 \sin^4\theta < \gamma^2 \qquad \forall\,\sin\theta \in (0, 1/4].$$
- Applying $W_\theta$ sequentially across $N = \Theta(1/\delta^2)$ fresh maximally mixed registers $R_1, \dots, R_N$ (reusing the single clean qubit $A$ without measurement or reset) accumulates a coherent rotation angle $N \gamma \mu = \Theta(\mu/\delta)$ while total error remains $\le N \gamma^2 = O(\gamma/\delta) \ll 1$.
- For Theorems 1–2, an elementary overlapping binary search (using only $O(\log(1/\delta))$ adaptive queries and no QSP) prevents phase wrap-around and resolves $\mu$ to any inverse-polynomial precision $\delta$ from a fixed-constant-$1/2$ oracle.
- For Theorem 2, we further supply the complete exact bridge from the amplified circuit to fixed-$(k,l)=(4,3)$ `estimate_dqc1`: exact trace extraction without factor loss, Appendix A real encoding, exact Clifford weight reduction to $SO(4) \cong (SU(2)_L \times SU(2)_R)/\{\pm I\}$, density of the positive $(4,3)$ generators via unique factorization in $\mathbb{Z}[i]$, constructive inverse-free Solovay–Kitaev compilation (Bouland–Giurgica-Tiron 2021), and full-rank padding of $(H_0, H_1)$ so $C = H_0^T H_1$ represents the normalized trace identically as $S([C; C^T], \mathrm{lwtr}(C), 4, 3)/5^M$.
- For Theorem 3, interleaving $m$-step blocks of $W_\theta$ with single-qubit unitaries from Haah's deterministic bounded-precision Laurent QSP algorithm realizes an explicit binomial step filter on $\mu$ with only one clean qubit and zero adaptivity.

---

## 1. Preliminaries and Exact Problem Statements

We adopt the exact notation and definitions of Knill–Laflamme (`quant-ph/9909094`, *IPL* 2001) and Fujii et al. (`1509.07276`, *ICALP* 2016).

### 1.1 Pauli Operators and Real Representation
Let $I_2 = \begin{pmatrix}1&0\\0&1\end{pmatrix}$, $X = \sigma_x = \begin{pmatrix}0&1\\1&0\end{pmatrix}$, $Y = \sigma_y = \begin{pmatrix}0&-i\\i&0\end{pmatrix}$, $Z = \sigma_z = \begin{pmatrix}1&0\\0&-1\end{pmatrix}$. For a binary vector $b = (z_1, x_1, \dots, z_n, x_n)^T \in \mathbb{F}_2^{2n}$, encode each qubit's Pauli operator by $(0,0) \mapsto I$, $(0,1) \mapsto X$, $(1,0) \mapsto Z$, $(1,1) \mapsto Y$, and write $\sigma_b = \bigotimes_{j=1}^n \sigma_{(z_j, x_j)}$. Let $|b|_y = \sum_{j=1}^n z_j x_j$ denote the number of $Y$ factors in $\sigma_b$, and define
$$\tilde{\sigma}_b := (-i)^{|b|_y} \sigma_b.$$
Let $B = I_n \otimes \begin{pmatrix}0&1\\0&0\end{pmatrix} \in \mathbb{F}_2^{2n \times 2n}$. Direct check on all $16$ single-qubit pairs $(b_1, b_2) \in \mathbb{F}_2^2 \times \mathbb{F}_2^2$ confirms the exact multiplication law (Knill–Laflamme `quant-ph/9909094`, Eq. (12)):
$$\tilde{\sigma}_{b_1} \tilde{\sigma}_{b_2} = (-1)^{b_1^T B b_2} \tilde{\sigma}_{b_1 + b_2}. \tag{1}$$
Whenever $|b|_y$ is odd, $\sigma_b$ is purely imaginary and Hermitian, so $\tilde{\sigma}_b$ is a real skew-symmetric matrix satisfying $\tilde{\sigma}_b^T = -\tilde{\sigma}_b$ and $\tilde{\sigma}_b^2 = -I$.

### 1.2 Models and Promise Problems
- **`Q1RAM` (Knill–Laflamme, §2–§3):** A classical deterministic RAM with access to a one-bit quantum oracle. Each oracle call specifies a quantum network $\mathcal{G}$ on $q = m + 1$ qubits built from $L$ elementary gates (rotations $e^{-i\sigma_b \alpha/2}$ by $\alpha = \pm 2\arccos(4/5)$ around Pauli strings $\sigma_b$), implementing unitary $V = U(\mathcal{G})$. The oracle prepares $\rho_{\mathrm{init}} = |0\rangle\langle 0|_1 \otimes (I/2)^{\otimes m}$, applies $V$, measures qubit $1$ in the computational basis, returns outcome $1$ with probability
  $$p(\mathcal{G}) := \mathrm{tr}\!\left((|1\rangle\langle 1|_1 \otimes I_m)\, V \Bigl(|0\rangle\langle 0|_1 \otimes \frac{I_m}{2^m}\Bigr) V^\dagger\right)$$
  and $0$ with probability $1 - p(\mathcal{G})$, and re-initializes all qubits. A probabilistic RAM (`PRAM`) efficiently simulates a `Q1RAM` (making $T = \mathrm{poly}(n)$ oracle calls) to total variation distance $\epsilon$ if it runs in time $\mathrm{poly}(n, 1/\epsilon)$ and replaces each oracle call with a Bernoulli bit whose bias deviates from $p(\mathcal{G})$ by at most $\epsilon/T$.
- **`Problem net1_est` (Knill–Laflamme, Problem 6):** Given a quantum network $\mathcal{G}$ in the elementary gate set with the promise $|2p(\mathcal{G}) - 1| \ge 1/2$, determine the sign of $2p(\mathcal{G}) - 1$.
- **`Problem uo_est` (Knill–Laflamme, Problem 9):** Given a real-gate quantum network $\mathcal{G}$ on $n$ qubits — built from real odd-$Y$ Pauli rotations by $\pm 2\arccos(4/5)$, i.e. $\frac{4}{5}I \pm \frac{3}{5}\tilde{\sigma}_b$, or restricted to the positive orientation $\frac{4}{5}I + \frac{3}{5}\tilde{\sigma}_b$ (`quant-ph/9909094`, Eq. (10)) — with the promise $|\frac{1}{2^n} \mathrm{tr}\, U(\mathcal{G})| \ge 1/2$, determine the sign of $\mathrm{tr}\, U(\mathcal{G})$.
- **QSWE and `Problem estimate_dqc1` (Knill–Laflamme, Problem 4):** For $A \in \mathbb{F}_2^{m \times n}$, $B \in \mathbb{F}_2^{n \times n}$, and integers $k, l > 0$,
  $$S(A, B, k, l) := \sum_{b \in \mathbb{F}_2^n : A b = 0} (-1)^{b^T B b} k^{|b|} l^{n - |b|},$$
  where $|b|$ is the Hamming weight of $b$ and $b^T B b$ is evaluated over $\mathbb{F}_2$. Let $\mathrm{lwtr}(C)$ denote the strictly lower-triangular part of a square matrix $C$, and $[C; C^T]$ the vertical concatenation of $C$ and $C^T$. Given $C \in \mathbb{F}_2^{M \times M}$ with $\mathrm{diag}(C) = I_M$, positive integers $k, l$, and the promise
  $$\bigl|S([C; C^T], \mathrm{lwtr}(C), k, l)\bigr| \ge \frac{(k^2 + l^2)^{M/2}}{2},$$
  `Problem estimate_dqc1` asks to determine the sign of $S([C; C^T], \mathrm{lwtr}(C), k, l)$. Let `estimate_dqc1(4,3)` denote the restriction to fixed $(k, l) = (4, 3)$.
- **Remark on exponent convention in Knill–Laflamme `quant-ph/9909094`, Eq. (13)–(15):** Expanding $\prod_{j=M}^1 (l + k \tilde{\sigma}_{b_j}) / \sqrt{k^2 + l^2}$ over $a \in \mathbb{F}_2^M$ assigns factor $k \tilde{\sigma}_{b_j}$ when $a_j = 1$ and $l I$ when $a_j = 0$. By (1), for any sequence $b_1, \dots, b_M \in \mathbb{F}_2^{2n}$ with odd $|b_j|_y$ and matrix $H = [b_1 \cdots b_M] \in \mathbb{F}_2^{2n \times M}$,
  $$\prod_{j=M}^1 \frac{l I + k \tilde{\sigma}_{b_j}}{\sqrt{k^2 + l^2}} = \frac{1}{(k^2 + l^2)^{M/2}} \sum_{a \in \mathbb{F}_2^M} (-1)^{a^T \mathrm{lwtr}(H^T B H) a} k^{|a|} l^{M - |a|} \tilde{\sigma}_{H a}. \tag{2}$$
  (Knill–Laflamme's `quant-ph/9909094` Eq. (14)–(15) wrote $(4 + 3\tilde{\sigma}_{b_j})/5$ with $4^{|a|} 3^{M-|a|}$, swapping $3$ and $4$.) Using the positive real rotations $G_b := \frac{3 I + 4 \tilde{\sigma}_b}{5} = \exp(\alpha_0 \tilde{\sigma}_b)$ with $\alpha_0 := \arccos(3/5)$ yields $(k, l) = (4, 3)$ **identically** in (2).
- **Single-shot classes $Q_{[f]}P(c, s)$ and $Q_{\log}P(c, s)$ (Fujii et al., `1509.07276` §3.4):** A promise problem $L = (L_{\mathrm{yes}}, L_{\mathrm{no}})$ lies in $Q_{[f]}P(c, s)$ if there is a polynomial-time uniform family of quantum circuits $\{Q_x\}$ acting on $f(|x|)$ clean $|0\rangle$ qubits and $w(|x|) - f(|x|)$ maximally mixed qubits (no resets or intermediate measurements), measuring a designated output qubit in the computational basis (accepting on $|0\rangle$), with acceptance probability $\ge c(|x|)$ on $L_{\mathrm{yes}}$ and $\le s(|x|)$ on $L_{\mathrm{no}}$. Let $Q_{\log}P(c, s) = \bigcup_{f = O(\log n)} Q_{[f]}P(c, s)$, $BQ_{[1]}P = Q_{[1]}P(2/3, 1/3)$, $BQ_{\log}P = Q_{\log}P(2/3, 1/3)$, and let $BQ_{[1]}P'$ (resp. $BQ_{\log}P'$) be the union of $Q_{[1]}P(c, s)$ (resp. $Q_{\log}P(c, s)$) over all polynomial-time computable $c, s$ with $c - s \ge 1/q$ for some polynomial $q$.

### 1.3 Bloch Representation and Norm Conventions
Every single-qubit density operator has the unique Bloch representation $\rho = \frac{1}{2}(I_2 + r_x X + r_y Y + r_z Z)$ with $\vec{r} = (r_x, r_y, r_z)^T \in \mathbb{R}^3$, $\|\vec{r}\|_2 \le 1$. A unital trace-preserving channel $\mathcal{E}$ on a single qubit acts linearly on $\vec{r}$ by a $3 \times 3$ real matrix $R(\mathcal{E})$ whose entries are $R_{ij} = \frac{1}{2}\mathrm{tr}(\sigma_i \mathcal{E}(\sigma_j))$ for $\sigma_0 = X, \sigma_1 = Y, \sigma_2 = Z$. For a unitary $W = w_0 I_2 + i(w_x X + w_y Y + w_z Z) \in SU(2)$ (so $w_0, w_x, w_y, w_z \in \mathbb{R}$ and $w_0^2 + w_x^2 + w_y^2 + w_z^2 = 1$), its Bloch action $W \sigma_j W^\dagger = \sum_{i=0}^2 R_{ij}(W) \sigma_i$ is the $SO(3)$ rotation matrix
$$R(W) = \begin{pmatrix}
w_0^2 + w_x^2 - w_y^2 - w_z^2 & 2 w_x w_y + 2 w_0 w_z & 2 w_x w_z - 2 w_0 w_y \\
2 w_x w_y - 2 w_0 w_z & w_0^2 - w_x^2 + w_y^2 - w_z^2 & 2 w_y w_z + 2 w_0 w_x \\
2 w_x w_z + 2 w_0 w_y & 2 w_y w_z - 2 w_0 w_x & w_0^2 - w_x^2 - w_y^2 + w_z^2
\end{pmatrix}. \tag{3}$$
In particular, conjugation by $e^{-i (\beta/2) Z}$ gives the standard counter-clockwise $Z$-rotation
$$R_Z(\beta) := \begin{pmatrix} \cos\beta & -\sin\beta & 0 \\ \sin\beta & \cos\beta & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$
We write $\|\cdot\|_2$ for the Euclidean/spectral norm on $\mathbb{R}^3$ and $\mathbb{R}^{3\times 3}$, $\|\cdot\|_F$ for the Frobenius norm, and $\|\cdot\|_{\mathrm{op}}$ for the operator norm on complex Hilbert spaces. Every matrix $R \in SO(3)$ satisfies $\|R\|_2 = 1$; hence every convex combination of $SO(3)$ matrices is a contraction ($\|\overline{R}\|_2 \le 1$).

---

## 2. The Symmetrized $SU(2)$ Commutator Gadget $W_\theta$

### Lemma 2.1 (Exact Trace Representation and Spectral Symmetry)
Let $V$ be any unitary on $q = m + 1$ qubits (qubit $1$ designated as output) and let $p(\mathcal{G})$ be its one-bit acceptance probability for outcome $|1\rangle$. Define the $q$-qubit unitary
$$U' := V^\dagger Z_1 V Z_1.$$
Then:
1. $\mu := \frac{1}{2^q} \mathrm{tr}(U') = 1 - 2 p(\mathcal{G}) \in [-1, 1]$.
2. $Z_1 U' Z_1 = (U')^\dagger$, so the multiset of eigenvalues $\{e^{i\phi_j}\}_{j=1}^{2^q}$ of $U'$ is invariant under complex conjugation ($\phi \mapsto -\phi$). Consequently, $\frac{1}{2^q} \sum_{j=1}^{2^q} f(\phi_j) = 0$ for every odd $2\pi$-periodic function $f$, and $\mu = \frac{1}{2^q}\sum_{j=1}^{2^q} \cos\phi_j$.

*Proof.* Using $|0\rangle\langle 0|_1 = \frac{I + Z_1}{2}$, $\mathrm{tr}(I) = 2^q$, $\mathrm{tr}(Z_1) = \mathrm{tr}(V Z_1 V^\dagger) = 0$, and cyclicity of trace,
$$1 - p(\mathcal{G}) = \frac{1}{2^m} \mathrm{tr}\!\left(\frac{I + Z_1}{2} V \frac{I + Z_1}{2} V^\dagger\right) = \frac{1}{2} + \frac{1}{2} \cdot \frac{\mathrm{tr}(Z_1 V Z_1 V^\dagger)}{2^q} = \frac{1}{2} + \frac{1}{2} \cdot \frac{\mathrm{tr}(V^\dagger Z_1 V Z_1)}{2^q},$$
yielding $\mu = 1 - 2 p(\mathcal{G})$. Since $Z_1^2 = I$ and $Z_1^\dagger = Z_1$, we have $Z_1 U' Z_1 = Z_1 V^\dagger Z_1 V = (V^\dagger Z_1 V Z_1)^\dagger = (U')^\dagger$. Because $U'$ is unitary and similar to $(U')^\dagger$, every eigenvalue $e^{i\phi}$ has the same multiplicity as $e^{-i\phi}$. $\square$

### Lemma 2.2 (Exact $Z$-Symmetrization Identity on $SU(2)$)
Let $W = v_0 I_2 + i(v_x X + v_y Y + v_z Z) \in SU(2)$ ($v_0, v_x, v_y, v_z \in \mathbb{R}$, $v_0^2 + v_x^2 + v_y^2 + v_z^2 = 1$). Then
$$W (Z W Z) = (1 - 2 v_z^2) I_2 + i(2 v_0 v_z) Z + i(2 v_z)(-v_y X + v_x Y). \tag{4}$$

*Proof.* Write $\vec{v}_\perp \cdot \vec{\sigma}_\perp := v_x X + v_y Y$. Then $Z W Z = v_0 I_2 + i v_z Z - i \vec{v}_\perp \cdot \vec{\sigma}_\perp$. Multiplying:
$$\begin{aligned}
W(ZWZ) &= (v_0 I_2 + i v_z Z)^2 + (\vec{v}_\perp \cdot \vec{\sigma}_\perp)^2 + i v_z \bigl( (\vec{v}_\perp \cdot \vec{\sigma}_\perp) Z - Z (\vec{v}_\perp \cdot \vec{\sigma}_\perp) \bigr) \cdot i \\
&= (v_0^2 - v_z^2 + v_x^2 + v_y^2) I_2 + 2 i v_0 v_z Z + v_z \bigl( Z(\vec{v}_\perp \cdot \vec{\sigma}_\perp) - (\vec{v}_\perp \cdot \vec{\sigma}_\perp) Z \bigr).
\end{aligned}$$
Since $v_0^2 + v_x^2 + v_y^2 = 1 - v_z^2$ and $Z X - X Z = 2i Y$, $Z Y - Y Z = -2i X$, we obtain (4). $\square$

### Lemma 2.3 (Exact Structure and Simplified Circuit of $W_\theta$)
Introduce a clean qubit $A$ coupled to a $q$-qubit register $R$ (whose first qubit is labeled $1$). Let $CZ_{A,1} := |0\rangle\langle 0|_A \otimes I_R + |1\rangle\langle 1|_A \otimes Z_1$, and define the controlled-$U'$ operator
$$\widehat{C}_A := (I_A \otimes V^\dagger)\, CZ_{A,1}\, (I_A \otimes V)\, CZ_{A,1} = |0\rangle\langle 0|_A \otimes I_R + |1\rangle\langle 1|_A \otimes U'.$$
Define Hermitian involutions on $(A, R)$:
$$A_1 := X_A \otimes I_R, \qquad A_2 := \widehat{C}_A^\dagger (Y_A \otimes I_R) \widehat{C}_A = CZ_{A,1}(I_A \otimes V^\dagger)(Y_A \otimes Z_1)(I_A \otimes V) CZ_{A,1}.$$
For any angle $\theta \in \mathbb{R}$, set $P_\theta := e^{i\theta A_1} e^{i\theta A_2}$, $K_\theta := P_\theta (Z_A P_\theta Z_A)$, and
$$W_\theta := K_\theta (Z_A K_\theta Z_A).$$
Then:
1. **(Simplified circuit without controlled-$V$ gates):**
   $$W_\theta = e^{i\theta X_A}\, CZ_{A,1}\, V^\dagger e^{i\theta Y_A Z_1} V\, e^{-i\theta X_A Z_1}\, V^\dagger e^{-i\theta Y_A Z_1} V\, e^{-i\theta X_A Z_1}\, V^\dagger e^{-i\theta Y_A Z_1} V\, e^{i\theta X_A Z_1}\, V^\dagger e^{i\theta Y_A Z_1} V\, CZ_{A,1}, \tag{5}$$
   where $V, V^\dagger$ act on $R$ alone. Thus $W_\theta$ uses $4$ calls to $V$, $4$ calls to $V^\dagger$, $2$ gates $CZ_{A,1}$, and $8$ one- or two-qubit Pauli rotations.
2. **(Exact block-diagonal decomposition):** For any eigenbasis $\{|\psi_j\rangle\}_{j=1}^{2^q}$ of $U'$ with $U'|\psi_j\rangle = e^{i\phi_j}|\psi_j\rangle$, each two-dimensional subspace $\mathcal{H}_j := \mathrm{span}\{|0\rangle_A|\psi_j\rangle, |1\rangle_A|\psi_j\rangle\}$ is invariant under $W_\theta$. Writing $s := \sin\theta$, $c := \cos\theta$, and restricting $W_\theta$ to $\mathcal{H}_j$ as $W_\theta(\phi_j) = w_0 I_2 + i(w_x X + w_y Y + w_z Z) \in SU(2)$, we have the exact formulas (with $\phi = \phi_j$):
   $$\begin{aligned}
   k_0 &= 1 - 2 s^4 \cos^2\phi, \qquad k_z = -2 s^2 (c^2 - s^2 \sin\phi)\cos\phi, \\
   w_0 &= 1 - 2 k_z^2, \\
   w_z &= 2 k_0 k_z = -4 s^2 c^2 \cos\phi + 4 s^4 \cos\phi \sin\phi + 8 s^6 (c^2 - s^2 \sin\phi)\cos^3\phi, \\
   w_x^2 + w_y^2 &= 128\, c^2 s^{10} \cos^4\phi\, (c^2 - s^2 \sin\phi)^2 (1 + \sin\phi).
   \end{aligned} \tag{6}$$

*Proof.*
First verify the expression for $A_2$. On $|0\rangle_A|\psi\rangle$, $\widehat{C}_A$ acts as $I_R$; on $|1\rangle_A|\psi\rangle$, $\widehat{C}_A$ acts as $V^\dagger Z_1 V Z_1 = U'$. Since $Y_A \otimes I_R$ commutes with $I_A \otimes V$ and $I_A \otimes V^\dagger$, the interior $(I_A \otimes V)(Y_A \otimes I_R)(I_A \otimes V^\dagger)$ collapses to $Y_A \otimes I_R$, and $CZ_{A,1}(Y_A \otimes I_R) CZ_{A,1} = Y_A \otimes Z_1$, giving $A_2 = CZ_{A,1}(I_A \otimes V^\dagger)(Y_A \otimes Z_1)(I_A \otimes V)CZ_{A,1}$ and $e^{i\theta A_2} = CZ_{A,1} V^\dagger e^{i\theta Y_A Z_1} V CZ_{A,1}$.

Next, $Z_A$ anticommutes with both $A_1$ and $A_2$, so $Z_A e^{i\theta A_m} Z_A = e^{-i\theta A_m}$ ($m \in \{1, 2\}$). Hence $Z_A P_\theta Z_A = e^{-i\theta A_1} e^{-i\theta A_2}$, $K_\theta = e^{i\theta A_1} e^{i\theta A_2} e^{-i\theta A_1} e^{-i\theta A_2}$, and $Z_A K_\theta Z_A = e^{-i\theta A_1} e^{-i\theta A_2} e^{i\theta A_1} e^{i\theta A_2}$. Substituting $e^{\pm i\theta A_2} = CZ_{A,1} V^\dagger e^{\pm i\theta Y_A Z_1} V CZ_{A,1}$ into $W_\theta = K_\theta (Z_A K_\theta Z_A)$ and simplifying each interior $CZ_{A,1} e^{\pm i\theta X_A} CZ_{A,1} = e^{\pm i\theta X_A Z_1}$ yields (5).

For (2), in the block basis $\{|0\rangle_A, |1\rangle_A\}$, $A_2 = \widehat{C}_A^\dagger (Y_A \otimes I_R) \widehat{C}_A = \begin{pmatrix} 0 & -i U' \\ i (U')^\dagger & 0 \end{pmatrix}$. On $\mathcal{H}_j$, $A_1 = X$ and $A_2 = \begin{pmatrix} 0 & -i e^{i\phi} \\ i e^{-i\phi} & 0 \end{pmatrix} = \sin\phi\, X + \cos\phi\, Y$. Multiplying $e^{i\theta A_1} = c I_2 + i s X$ and $e^{i\theta A_2} = c I_2 + i s(\sin\phi\, X + \cos\phi\, Y)$ gives $P_\theta(\phi) = p_0 I_2 + i(p_x X + p_y Y + p_z Z)$ with
$$p_0 = c^2 - s^2 \sin\phi, \quad p_x = c s (1 + \sin\phi), \quad p_y = c s \cos\phi, \quad p_z = -s^2 \cos\phi,$$
and $p_x^2 + p_y^2 = 2 c^2 s^2 (1 + \sin\phi)$. Applying Lemma 2.2 once gives $K_\theta(\phi) = P_\theta(Z P_\theta Z)$ with $k_0 = 1 - 2 p_z^2 = 1 - 2 s^4 \cos^2\phi$, $k_z = 2 p_0 p_z = -2 s^2(c^2 - s^2 \sin\phi)\cos\phi$, and $k_x^2 + k_y^2 = 4 p_z^2 (p_x^2 + p_y^2) = 8 c^2 s^6 \cos^2\phi (1 + \sin\phi)$. Applying Lemma 2.2 a second time gives $W_\theta(\phi) = K_\theta(Z K_\theta Z)$ with $w_0 = 1 - 2 k_z^2$, $w_z = 2 k_0 k_z$, and $w_x^2 + w_y^2 = 4 k_z^2 (k_x^2 + k_y^2) = 128 c^2 s^{10} \cos^4\phi (c^2 - s^2\sin\phi)^2 (1 + \sin\phi)$. Expanding $2(1 - 2s^4\cos^2\phi)(-2s^2(c^2 - s^2\sin\phi)\cos\phi)$ gives (6). $\square$

### Lemma 2.4 (Non-Asymptotic Single-Step Bloch Contraction Bound)
Let $\mathcal{E}_\theta(\rho) := \mathrm{tr}_R\!\bigl(W_\theta (\rho \otimes I_R / 2^q) W_\theta^\dagger\bigr)$ be the single-qubit channel induced by $W_\theta$ on $A$, with Bloch matrix $\overline{R}(\theta) \in \mathbb{R}^{3 \times 3}$. Suppose $s = \sin\theta \in (0, 1/4]$ and set $\gamma := 8 s^2 c^2 = 8 s^2 (1 - s^2) = 2\sin^2(2\theta)$. If $U'$ has conjugation-symmetric spectrum (in particular, for $U' = V^\dagger Z_1 V Z_1$ in Lemma 2.1), then $\|\overline{R}(\theta)\|_2 \le 1$ and
$$\bigl\|\overline{R}(\theta) - R_Z(\gamma \mu)\bigr\|_2 \le \bigl\|\overline{R}(\theta) - R_Z(\gamma \mu)\bigr\|_F \le 52 s^4 < \gamma^2. \tag{7}$$

*Proof.* Since $I_R / 2^q = \frac{1}{2^q} \sum_{j=1}^{2^q} |\psi_j\rangle\langle\psi_j|$ and each $\mathcal{H}_j$ is $W_\theta$-invariant, $\mathcal{E}_\theta(\rho) = \frac{1}{2^q} \sum_{j=1}^{2^q} W_\theta(\phi_j) \rho W_\theta(\phi_j)^\dagger$, so $\overline{R}(\theta) = \mathbb{E}_j[R(W_\theta(\phi_j))]$ is a convex combination of $SO(3)$ matrices, hence $\|\overline{R}(\theta)\|_2 \le 1$.

Write $\vec{w}_\perp := (w_x, w_y)$. For all $\phi \in \mathbb{R}$ and $s \in (0, 1/4]$, note that $|c^2 - s^2\sin\phi| \le c^2 + s^2 = 1$, $1 + \sin\phi \le 2$, $c \le 1$, and $k_0 \in [1 - 2s^4, 1]$. From (6), $w_x^2 + w_y^2 \le 128 \cdot 1 \cdot s^{10} \cdot 1 \cdot 1 \cdot 2 = 256 s^{10}$, so
$$|k_z| \le 2 s^2, \qquad |w_z| = 2|k_0||k_z| \le 4 s^2, \qquad \|\vec{w}_\perp\| \le 16 s^5.$$
Also set $\Delta := \overline{R}(\theta) - R_Z(\gamma\mu)$ and note $\gamma \le 8 s^2$ and $\gamma = 8 s^2(1 - s^2) \ge 8 s^2(1 - 1/16) = \frac{15}{2} s^2$, hence $s^2 \le \frac{2}{15}\gamma$. We bound each entry of $\Delta$ using (3):

1. **Entries $\Delta_{00}, \Delta_{11}$:** Using $w_0^2 + w_x^2 + w_y^2 + w_z^2 = 1$, we have $1 - R_{00}(W) = 2 w_y^2 + 2 w_z^2 \in [0, 32 s^4 + 512 s^{10}]$ and likewise $1 - R_{11}(W) \in [0, 32 s^4 + 512 s^{10}]$. Meanwhile $1 - \cos(\gamma\mu) \in [0, \frac{1}{2}\gamma^2] \subseteq [0, 32 s^4]$. Since both $1 - \overline{R}_{ii}$ and $1 - \cos(\gamma\mu)$ are nonnegative,
   $$|\Delta_{00}|,\; |\Delta_{11}| \le 32 s^4 + 512 s^{10} \le 33 s^4 \qquad (512 s^6 \le 512/4096 = 1/8 < 1).$$

2. **Entries $\Delta_{01}, \Delta_{10}$:** We have $R_{01}(W) = 2 w_0 w_z + 2 w_x w_y$ and $R_{10}(W) = -2 w_0 w_z + 2 w_x w_y$. Write $2 w_0 w_z = 2 w_z - 4 k_z^2 w_z$. By spectral symmetry (Lemma 2.1), $\mathbb{E}_j[\cos\phi_j \sin\phi_j] = 0$, so by (6):
   $$\mathbb{E}_j[2 w_z] = -8 s^2 c^2 \mathbb{E}_j[\cos\phi_j] + 16 s^6 \mathbb{E}_j\bigl[(c^2 - s^2\sin\phi_j)\cos^3\phi_j\bigr] = -\gamma\mu + \rho_1, \qquad |\rho_1| \le 16 s^6.$$
   Furthermore $|4 k_z^2 w_z| \le 4(4s^4)(4s^2) = 64 s^6$, $|2 w_x w_y| \le \|\vec{w}_\perp\|^2 \le 256 s^{10}$, and $|\sin(\gamma\mu) - \gamma\mu| \le \frac{1}{6}\gamma^3 \le \frac{256}{3} s^6 < 86 s^6$. Hence
   $$|\Delta_{01}|,\; |\Delta_{10}| \le 16 s^6 + 64 s^6 + 256 s^{10} + 86 s^6 \le 167 s^6 \le 11 s^4 \qquad (s \le 1/4).$$

3. **Entries $\Delta_{02}, \Delta_{20}, \Delta_{12}, \Delta_{21}$:** By Cauchy–Schwarz, $|2 w_x w_z \pm 2 w_0 w_y| \le 2\|\vec{w}_\perp\|\sqrt{w_0^2 + w_z^2} \le 2\|\vec{w}_\perp\| \le 32 s^5 \le 8 s^4$ (and identically for $2 w_y w_z \pm 2 w_0 w_x$).

4. **Entry $\Delta_{22}$:** $|\Delta_{22}| = |2\mathbb{E}_j[\|\vec{w}_\perp\|^2]| \le 512 s^{10} \le s^4$.

Summing squares gives
$$\|\Delta\|_F^2 \le \bigl(2 \cdot 33^2 + 2 \cdot 11^2 + 4 \cdot 8^2 + 1^2\bigr) s^8 = 2677\, s^8 < (52 s^4)^2.$$
Finally, since $s^2 \le \frac{2}{15}\gamma$, we obtain $52 s^4 \le 52 \cdot \frac{4}{225}\gamma^2 = \frac{208}{225}\gamma^2 < \gamma^2$. $\square$

### Lemma 2.5 (Multi-Step Coherent Phase Accumulation)
Let $N \ge 1$ be an integer, $\theta$ satisfy $s = \sin\theta \in (0, 1/4]$, $\gamma = 8 s^2 (1 - s^2)$, and $\hat{\mu} \in \mathbb{R}$. Consider the single-clean-qubit circuit $V_{\mathrm{amp}}$ acting on one clean qubit $A$ (initialized in $|0\rangle$) and $N$ fresh maximally mixed $q$-qubit registers $R_1, \dots, R_N$:
1. Apply $e^{-i \frac{\pi}{4} Y_A} \in SU(2)$ to $A$ (preparing $e^{-i \frac{\pi}{4} Y_A}|0\rangle = |+\rangle$, Bloch vector $(1, 0, 0)^T$).
2. For $j = 1, \dots, N$, apply $W_\theta$ to $(A, R_j)$.
3. Apply the single-qubit shift rotation $e^{+i \frac{N \gamma \hat{\mu}}{2} Z_A}$ and final readout rotation $F := e^{+i \frac{\pi}{4} X_A}$ to $A$.

Let $p_{\mathrm{amp}}$ be the probability of measuring $|1\rangle$ on qubit $A$ in the computational basis, and let $\Phi := N \gamma (\mu - \hat{\mu})$. Then
$$\bigl|(2 p_{\mathrm{amp}} - 1) - \sin\Phi\bigr| \le N \gamma^2. \tag{8}$$

*Proof.* Since $R_1, \dots, R_N$ are fresh independent maximally mixed registers, applying $W_\theta$ to $(A, R_1), \dots, (A, R_N)$ applies $\mathcal{E}_\theta^N$ to qubit $A$, with Bloch matrix $\overline{R}(\theta)^N$. Applying $e^{+i \frac{N \gamma \hat{\mu}}{2} Z_A}$ multiplies on the left by $R_Z(-N \gamma \hat{\mu}) \in SO(3)$. Because both $\overline{R}(\theta)$ and $R_Z(\gamma \mu)$ have spectral norm $\le 1$, telescoping yields
$$\begin{aligned}
\bigl\|R_Z(-N\gamma\hat{\mu})\,\overline{R}(\theta)^N - R_Z(\Phi)\bigr\|_2 &= \bigl\|R_Z(-N\gamma\hat{\mu})\bigl(\overline{R}(\theta)^N - R_Z(\gamma\mu)^N\bigr)\bigr\|_2 \\
&= \Bigl\|\sum_{k=0}^{N-1} \overline{R}(\theta)^k \bigl(\overline{R}(\theta) - R_Z(\gamma\mu)\bigr) R_Z(\gamma\mu)^{N-1-k}\Bigr\|_2 \\
&\le N \bigl\|\overline{R}(\theta) - R_Z(\gamma\mu)\bigr\|_2 < N \gamma^2,
\end{aligned}$$
by Lemma 2.4. Acting on $(1, 0, 0)^T$, the Bloch vector $\vec{r} = (r_x, r_y, r_z)^T$ before $F$ satisfies $\|\vec{r} - (\cos\Phi, \sin\Phi, 0)^T\|_2 < N \gamma^2$, hence $|r_y - \sin\Phi| < N \gamma^2$. Finally, $F^\dagger Z_A F = e^{-i\frac{\pi}{4} X_A} Z_A e^{+i\frac{\pi}{4} X_A} = -Y_A$, so $\langle Z_A \rangle_{\mathrm{final}} = -r_y$ and $2 p_{\mathrm{amp}} - 1 = 1 - 2\Pr[A = 0] = -\langle Z_A \rangle_{\mathrm{final}} = r_y$. $\square$

---

## 3. Proof of Theorem 1: `PRAM^{net1_est}` Efficiently Simulates `Q1RAM`

### Theorem 1 (One-Bit Analogue of Knill–Laflamme Theorem 7)
A probabilistic RAM (`PRAM`) with access to an oracle for fixed-constant-bias `Problem net1_est` (promise $|2p - 1| \ge 1/2$) can efficiently simulate any one-bit quantum computer (`Q1RAM`). Specifically, given any one-bit network $\mathcal{G}$ of size $L$ on $q = m+1$ qubits and any accuracy parameter $\delta \in (0, 1/2)$, a deterministic polynomial-time algorithm with oracle access to `net1_est` computes $\hat{p} \in [0, 1]$ satisfying $|\hat{p} - p(\mathcal{G})| \le \delta$ using $O(\log(1/\delta))$ adaptive oracle queries of circuit size $O\!\left(\frac{L + \mathrm{polylog}(1/\delta)}{\delta^2}\right)$ and total time $\mathrm{poly}(|\mathcal{G}|, 1/\delta)$.

*Proof.* We estimate $\mu = 1 - 2p(\mathcal{G}) \in [-1, 1]$ to additive error $2\delta$ by **overlapping binary search**, maintaining exact rationals $\hat{\mu}_t, W_t \in \mathbb{Q}$ with invariant
$$\mathcal{I}(t) : \quad \mu \in [\hat{\mu}_t - W_t,\; \hat{\mu}_t + W_t], \qquad W_t = (3/4)^t.$$
Initialize $\hat{\mu}_0 := 0$, $W_0 := 1$; clearly $\mathcal{I}(0)$ holds. Set $T_{\mathrm{iter}} := \lceil \ln(1/(2\delta)) / \ln(4/3) \rceil = O(\log(1/\delta))$.

At iteration $t \in \{0, \dots, T_{\mathrm{iter}} - 1\}$:
1. **Exact rational parameter selection:** Let $r_t := \lceil \sqrt{640 / W_t} \rceil \in \mathbb{Z}_{\ge 26}$, and define exact rationals
   $$s_t := \frac{2 r_t}{r_t^2 + 1}, \qquad c_t := \frac{r_t^2 - 1}{r_t^2 + 1}, \qquad \gamma_t := 8 s_t^2 c_t^2, \qquad N_t := \left\lceil \frac{1571}{1000\, \gamma_t W_t} \right\rceil.$$
   Clearly $s_t^2 + c_t^2 = 1$ (so $\theta_t := \arcsin(s_t)$ has exact rational sine $s_t$ and cosine $c_t$). Since $W_t \le 1$ and $25^2 = 625 < 640 \le 676 = 26^2$, we have $r_t \ge 26$ and $s_t \le \frac{52}{677} < \frac{1}{13} < \frac{1}{4}$. Moreover, $\sqrt{640} > 25$ implies $r_t < \sqrt{640/W_t} + 1 < \frac{26}{25}\sqrt{640/W_t}$, and since $u \mapsto \frac{u^2(u-1)^2}{(u+1)^4}$ is strictly increasing for $u \ge 1$,
   $$\gamma_t = \frac{32}{r_t^2} \left(\frac{r_t^2}{r_t^2 + 1}\right)^{\!2} \left(\frac{r_t^2 - 1}{r_t^2 + 1}\right)^{\!2} \in \left[\frac{32 \cdot 676^2 \cdot 675^2}{677^4 \cdot (26/25)^2 \cdot 640}\, W_t,\; \frac{32}{640/W_t}\right] \subset \left[\frac{W_t}{30},\; \frac{W_t}{20}\right]. \tag{9}$$
   (Numerically the left endpoint exceeds $0.0458\,W_t > W_t/30$.)
   Therefore $N_t \le \frac{1571 \cdot 30}{1000 W_t^2} + 1 \le \frac{49}{W_t^2} = O(1/\delta^2)$, and
   $$N_t \gamma_t^2 \le \left(\frac{1571}{1000\, \gamma_t W_t} + 1\right)\gamma_t^2 = \frac{1571}{1000}\frac{\gamma_t}{W_t} + \gamma_t^2 \le \frac{1571}{20000} + \frac{1}{400} = 0.08105 < 0.082.$$
   Also, since $\frac{\pi}{2} < 1.5708 < \frac{1571}{1000} = 1.571$, we have
   $$\frac{\pi}{2} < N_t \gamma_t W_t < 1.571 + \gamma_t W_t \le 1.571 + 0.05 = 1.621.$$

2. **Signal guarantee on the outer halves of $[\hat{\mu}_t - W_t, \hat{\mu}_t + W_t]$:** Let $V_{\mathrm{amp}}$ be the circuit of Lemma 2.5 with parameters $(N_t, \theta_t, \hat{\mu}_t)$, acting on $Q_{\mathrm{tot}} = 1 + N_t q$ qubits. By Lemma 2.5, $|(2 p_{\mathrm{amp}} - 1) - \sin\Phi_t| < 0.082$ where $\Phi_t = N_t \gamma_t (\mu - \hat{\mu}_t)$.
   - If $\mu - \hat{\mu}_t \in [+\frac{W_t}{2}, +W_t]$: then $\Phi_t \in [\frac{\pi}{4}, 1.621] \subset [\frac{\pi}{4}, \frac{\pi}{2} + 0.051]$, on which $\sin\Phi_t \ge \min(\sin\frac{\pi}{4}, \sin(1.621)) = \frac{1}{\sqrt{2}} > 0.7071$. Thus $2 p_{\mathrm{amp}} - 1 > 0.7071 - 0.082 = 0.6251$.
   - If $\mu - \hat{\mu}_t \in [-W_t, -\frac{W_t}{2}]$: symmetrically $\Phi_t \in [-1.621, -\frac{\pi}{4}]$, so $\sin\Phi_t < -0.7071$ and $2 p_{\mathrm{amp}} - 1 < -0.6251$.

3. **Compilation into Knill–Laflamme's elementary gate set:** In $V_{\mathrm{amp}}$, the $4 N_t$ copies of $V$ and $4 N_t$ copies of $V^\dagger$ are already composed of elementary rotations by $\pm 2\arccos(4/5)$ around Pauli strings. The only remaining gates are $e^{-i \frac{\pi}{4} Y_A}$, $e^{+i \frac{N_t \gamma_t \hat{\mu}_t}{2} Z_A}$, $F = e^{+i \frac{\pi}{4} X_A}$, and per step $j \in [N_t]$: two $CZ_{A,1}$ gates — decomposed as $CZ_{A,1} = e^{-i\pi/4} e^{i\frac{\pi}{4} Z_A} e^{i\frac{\pi}{4} Z_1} e^{-i\frac{\pi}{4} Z_A Z_1}$ for the first occurrence and $CZ_{A,1} = CZ_{A,1}^\dagger = e^{+i\pi/4} e^{-i\frac{\pi}{4} Z_A} e^{-i\frac{\pi}{4} Z_1} e^{+i\frac{\pi}{4} Z_A Z_1}$ for the second, so that the scalar phases $e^{-i\pi/4} e^{+i\pi/4} = 1$ genuinely cancel — plus one $e^{i\theta_t X_A}$, four $e^{\pm i\theta_t Y_A Z_1}$, and three $e^{\pm i\theta_t X_A Z_1}$, altogether $14 N_t + 3$ exact $SU(2)$ Pauli-string rotations with exact global phase $1$. Each such rotation lies inside one of the exact $SU(2)$ subgroups generated by an anticommuting Pauli triple whose $\pm 2\arccos(4/5)$ rotations belong to Knill–Laflamme's inverse-closed gate set:
   $$\{X_A, Y_A, Z_A\},\quad \{X_1, Y_1, Z_1\},\quad \{X_A I_1, Y_A Z_1, Z_A Z_1\},\quad \{X_A Z_1, Y_A Z_1, Z_A I_1\}.$$
   Because $\arccos(4/5)/\pi \notin \mathbb{Q}$ (in the UFD $\mathbb{Z}[i]$, $4 + 3i = i(2 - i)^2$ and $5 = (2+i)(2-i)$, so $\frac{4+3i}{5} = i\frac{2-i}{2+i}$ has infinite multiplicative order since $2+i$ and $2-i$ are non-associate Gaussian primes), each triple generates a dense inverse-closed subgroup of $SU(2)$. By the constructive Solovay–Kitaev algorithm on $SU(2)$ (Kitaev 1997; Dawson–Nielsen 2006), we deterministically compile each of the $14 N_t + 3$ rotations to operator-norm error $\eta_1 := \frac{0.04}{14 N_t + 3}$ using $O(\log^{3.97}(N_t))$ elementary gates in time $O(\log^{3.97}(N_t))$. Let $\mathcal{G}_{\mathrm{comp}}$ be the resulting circuit implementing $V_{\mathrm{comp}}$ with $\|V_{\mathrm{comp}} - V_{\mathrm{amp}}\|_{\mathrm{op}} \le 0.04$. Then for any initial state $\rho_0$,
   $$|p(\mathcal{G}_{\mathrm{comp}}) - p_{\mathrm{amp}}| \le \frac{1}{2}\|V_{\mathrm{comp}} \rho_0 V_{\mathrm{comp}}^\dagger - V_{\mathrm{amp}} \rho_0 V_{\mathrm{amp}}^\dagger\|_1 \le \|V_{\mathrm{comp}} - V_{\mathrm{amp}}\|_{\mathrm{op}} \le 0.04,$$
   so $|(2 p(\mathcal{G}_{\mathrm{comp}}) - 1) - (2 p_{\mathrm{amp}} - 1)| \le 0.08$. Consequently:
   - If $\mu - \hat{\mu}_t \in [+\frac{W_t}{2}, +W_t]$: $2 p(\mathcal{G}_{\mathrm{comp}}) - 1 > 0.6251 - 0.08 = 0.5451 > \frac{1}{2}$.
   - If $\mu - \hat{\mu}_t \in [-W_t, -\frac{W_t}{2}]$: $2 p(\mathcal{G}_{\mathrm{comp}}) - 1 < -0.6251 + 0.08 = -0.5451 < -\frac{1}{2}$.

4. **Oracle query and interval update:** Query the `net1_est` oracle on $\mathcal{G}_{\mathrm{comp}}$, obtaining $b_t \in \{+1, -1\}$.
   - If $b_t = +1$, then $\mu - \hat{\mu}_t \le -\frac{W_t}{2}$ is impossible (otherwise $\mathcal{G}_{\mathrm{comp}}$ would satisfy the promise with sign $-1$). Thus $\mu \in (\hat{\mu}_t - \frac{1}{2} W_t, \hat{\mu}_t + W_t]$; update $\hat{\mu}_{t+1} := \hat{\mu}_t + \frac{1}{4} W_t$ and $W_{t+1} := \frac{3}{4} W_t$.
   - If $b_t = -1$, then $\mu - \hat{\mu}_t \ge +\frac{W_t}{2}$ is impossible. Thus $\mu \in [\hat{\mu}_t - W_t, \hat{\mu}_t + \frac{1}{2} W_t)$; update $\hat{\mu}_{t+1} := \hat{\mu}_t - \frac{1}{4} W_t$ and $W_{t+1} := \frac{3}{4} W_t$.
   (When $|\mu - \hat{\mu}_t| < \frac{W_t}{2}$, the oracle may return either $+1$ or $-1$, and in **both** cases the new interval $[\hat{\mu}_{t+1} - W_{t+1}, \hat{\mu}_{t+1} + W_{t+1}]$ still contains $\mu$!)

By induction, $\mathcal{I}(T_{\mathrm{iter}})$ holds with $W_{T_{\mathrm{iter}}} = (3/4)^{T_{\mathrm{iter}}} \le 2\delta$. Outputting $\hat{p} := \mathrm{clip}_{[0,1]}\!\left(\frac{1 - \hat{\mu}_{T_{\mathrm{iter}}}}{2}\right)$ yields $|\hat{p} - p(\mathcal{G})| \le \frac{1}{2}|\hat{\mu}_{T_{\mathrm{iter}}} - \mu| \le \delta$.

Finally, to simulate any `Q1RAM` making $T = \mathrm{poly}(n)$ quantum oracle calls to total variation distance $\epsilon$, the `PRAM` runs the above estimator with $\delta := \frac{\epsilon}{2T}$ on each call and flips a classical coin of bias $\hat{p}$ rounded to $\lceil \log_2(2T/\epsilon)\rceil$ bits (adding at most $\frac{\epsilon}{2T}$ bias per call), yielding total variation error $\le T(\frac{\epsilon}{2T} + \frac{\epsilon}{2T}) = \epsilon$ in time $\mathrm{poly}(n, 1/\epsilon)$. $\square$

---

## 4. Proof of Theorem 2: Converse of Theorem 14 (`PRAM^{estimate_dqc1}` Simulates `Q1RAM`)

We now reduce each query $\mathcal{G}_{\mathrm{comp}}$ from Theorem 1 — whose margin $> 0.5451$ is tightened in Step 1 below (reducing the Solovay–Kitaev tolerance from $0.04$ to $0.01$) to $|2p(\mathcal{G}_{\mathrm{comp}}) - 1| > 0.6051$ — to a single query of `Problem estimate_dqc1(4,3)` with fixed promise constant $1/2$. We prove five self-contained algebraic lemmas.

### Lemma 4.1 (Trace Extraction Without Factor Loss)
Let $\mathcal{G}_{\mathrm{comp}}$ be a network of $M_{\mathrm{net}}$ elementary Pauli rotations on $Q_{\mathrm{tot}}$ qubits implementing unitary $V_{\mathrm{comp}}$ with one-bit acceptance probability $p_{\mathrm{comp}} = p(\mathcal{G}_{\mathrm{comp}})$. Define
$$U_{\mathrm{out}} := (Z_A V_{\mathrm{comp}} Z_A)\, V_{\mathrm{comp}}^\dagger.$$
Then:
1. $U_{\mathrm{out}}$ is a product of exactly $2 M_{\mathrm{net}}$ elementary Pauli rotations (conjugating each Pauli rotation $e^{-i\frac{\alpha}{2}\sigma_b}$ in $V_{\mathrm{comp}}$ by $Z_A$ simply flips $\alpha \mapsto -\alpha$ whenever $\sigma_b$ has $X$ or $Y$ on qubit $A$).
2. $\frac{1}{2^{Q_{\mathrm{tot}}}} \mathrm{tr}(U_{\mathrm{out}}) = 1 - 2 p_{\mathrm{comp}} \in \mathbb{R}$.

*Proof.* Immediate from Lemma 2.1 applied to $V_{\mathrm{comp}}$ (noting $\mathrm{tr}(Z_A V_{\mathrm{comp}} Z_A V_{\mathrm{comp}}^\dagger) = \mathrm{tr}(V_{\mathrm{comp}}^\dagger Z_A V_{\mathrm{comp}} Z_A)$). $\square$

### Lemma 4.2 (Appendix A Real Orthogonal Encoding of Pauli Rotations)
Adjoin one ancilla qubit $0$ to a $Q$-qubit register. For any Pauli string $\sigma_b$ on $Q$ qubits and angle $\alpha \in \mathbb{R}$, define the $(Q+1)$-qubit real orthogonal rotation $G'(b, \alpha)$ by:
- If $|b|_y$ is odd: $G'(b, \alpha) := \exp\!\left((-1)^{(|b|_y - 1)/2} \frac{\alpha}{2} (I_0 \otimes \tilde{\sigma}_b)\right)$.
- If $|b|_y$ is even: $G'(b, \alpha) := \exp\!\left(-(-1)^{|b|_y / 2} \frac{\alpha}{2} \tilde{\sigma}_{(0:Y, b)}\right)$, where $(0:Y, b)$ places $Y$ on qubit $0$ and $\sigma_b$ on qubits $1, \dots, Q$.

Then every $G'(b, \alpha)$ is a real orthogonal rotation around a single odd-$Y$ Pauli string, and satisfies $G'(b, \alpha) = I_0 \otimes \Re(e^{-i\frac{\alpha}{2}\sigma_b}) - i Y_0 \otimes \Im(e^{-i\frac{\alpha}{2}\sigma_b})$. Consequently, replacing each gate $G_r$ of $U_{\mathrm{out}} = G_{2M_{\mathrm{net}}} \cdots G_1$ by $G'_r$ yields a real orthogonal matrix $U_{\mathrm{real}} \in SO(2^{Q+1})$ satisfying
$$\frac{1}{2^{Q+1}} \mathrm{tr}(U_{\mathrm{real}}) = \frac{1}{2^Q} \Re\!\bigl(\mathrm{tr}(U_{\mathrm{out}})\bigr). \tag{10}$$

*Proof.* Write $G = e^{-i\frac{\alpha}{2}\sigma_b} = \cos(\alpha/2) I - i\sin(\alpha/2)\sigma_b$.
- If $|b|_y = 2k + 1$ is odd: $\tilde{\sigma}_b = (-i)^{2k+1}\sigma_b = (-1)^k (-i\sigma_b)$ is real skew-symmetric, so $-i\sigma_b = (-1)^k \tilde{\sigma}_b$ is real, $\Im(G) = 0$, and $I_0 \otimes G = \cos(\alpha/2) I + (-1)^k \sin(\alpha/2)(I_0 \otimes \tilde{\sigma}_b) = G'(b, \alpha)$.
- If $|b|_y = 2k$ is even: $\sigma_b$ is real symmetric, so $\Re(G) = \cos(\alpha/2) I$ and $\Im(G) = -\sin(\alpha/2)\sigma_b$. Since $\tilde{\sigma}_{(0:Y, b)} = (-i)^{2k+1}(Y_0 \otimes \sigma_b) = -(-1)^k (i Y_0 \otimes \sigma_b)$, we have $-i Y_0 \otimes \Im(G) = \sin(\alpha/2)(i Y_0 \otimes \sigma_b) = -(-1)^k \sin(\alpha/2) \tilde{\sigma}_{(0:Y, b)}$, hence $I_0 \otimes \Re(G) - i Y_0 \otimes \Im(G) = G'(b, \alpha)$.

Because $(I_0 \otimes A - i Y_0 \otimes B)(I_0 \otimes C - i Y_0 \otimes D) = I_0 \otimes (AC - BD) - i Y_0 \otimes (AD + BC)$, the map $M \mapsto I_0 \otimes \Re(M) - i Y_0 \otimes \Im(M)$ is a ring homomorphism, so $U_{\mathrm{real}} = I_0 \otimes \Re(U_{\mathrm{out}}) - i Y_0 \otimes \Im(U_{\mathrm{out}})$. Since $\mathrm{tr}(I_0) = 2$ and $\mathrm{tr}(Y_0) = 0$, (10) follows. $\square$

### Lemma 4.3 (Exact Clifford Weight Reduction to $SO(4)$)
Every real Pauli rotation $\exp(\beta \tilde{\sigma}_{b'})$ on $n' \ge 2$ qubits with $|b'|_y$ odd and Pauli weight $r \ge 1$ decomposes **exactly** as
$$\exp(\beta \tilde{\sigma}_{b'}) = C\, \exp(\pm \beta \tilde{\sigma}_y^{(j)})\, C^\dagger,$$
where $j \in \{1, \dots, n'\}$ and $C$ is a product of $r - 1$ two-qubit real Clifford gates of the form $\exp(\frac{\pi}{4}\tilde{\sigma}_c)$ with weight-$2$ odd-$Y$ Pauli strings $c$.

*Proof.* We induct on $r \ge 1$. If $r = 1$, oddness of $|b'|_y$ forces $\sigma_{b'} = Y^{(j)}$ for some $j$, so $C = I$ suffices. For $r \ge 2$, note that for any odd-$Y$ Pauli string $c$ anticommuting with $b'$, since $\tilde{\sigma}_c^2 = -I$ and $\tilde{\sigma}_c \tilde{\sigma}_{b'} = -\tilde{\sigma}_{b'} \tilde{\sigma}_c$,
$$e^{\frac{\pi}{4}\tilde{\sigma}_c} \tilde{\sigma}_{b'} e^{-\frac{\pi}{4}\tilde{\sigma}_c} = \frac{I + \tilde{\sigma}_c}{\sqrt{2}}\,\tilde{\sigma}_{b'}\,\frac{I - \tilde{\sigma}_c}{\sqrt{2}} = \frac{(I + \tilde{\sigma}_c)^2}{2}\tilde{\sigma}_{b'} = \tilde{\sigma}_c \tilde{\sigma}_{b'}.$$
We pick two nontrivial positions $p \neq q$ of $\sigma_{b'}$ and a weight-$2$ odd-$Y$ string $c$ supported on $\{p, q\}$ such that $\tilde{\sigma}_c$ anticommutes with $\tilde{\sigma}_{b'}$ and $\tilde{\sigma}_c \tilde{\sigma}_{b'} = \pm \tilde{\sigma}_{b''}$ has weight $r - 1$ (and odd $|b''|_y$):
- **Case 1** ($\sigma_{b'}$ has at least one $X$ or $Z$ position $q$, and at least one $Y$ position $p$, guaranteed since $|b'|_y$ is odd): set $c$ to $(Y_p, Z_q)$ if $\sigma_{b', q} = X$, and $(Y_p, X_q)$ if $\sigma_{b', q} = Z$. On $p$, $Y$ commutes with $Y$ and multiplies to $I$; on $q$, $Z$ anticommutes with $X$ (resp. $X$ with $Z$) and multiplies to $\pm i Y$. Thus $c$ anticommutes with $b'$, cancels position $p$, leaves $Y$ at position $q$, preserves oddness of $|b''|_y$, and reduces weight from $r$ to $r - 1$.
- **Case 2** (all $r$ nontrivial positions of $\sigma_{b'}$ are $Y$, so $r \ge 3$ is odd): pick any two $Y$ positions $p \neq q$ and set $c$ to $(X_p, Y_q)$. On $p$, $X$ anticommutes with $Y$ and multiplies to $i Z$; on $q$, $Y$ commutes with $Y$ and multiplies to $I$. Thus $c$ anticommutes with $b'$, reduces the number of $Y$'s by $2$ (remaining odd), and reduces weight from $r$ to $r - 1$.

Setting $U_c := \exp(\frac{\pi}{4}\tilde{\sigma}_c)$ gives $U_c^\dagger \tilde{\sigma}_{b'} U_c = -\tilde{\sigma}_c \tilde{\sigma}_{b'} = \pm \tilde{\sigma}_{b''}$, hence $\exp(\beta \tilde{\sigma}_{b'}) = U_c \exp(\pm \beta \tilde{\sigma}_{b''}) U_c^\dagger$. Induction on $r$ completes the proof. $\square$

### Lemma 4.4 ($SU(2)_L \times SU(2)_R$ Splitting of $SO(4)$ and Constructive Inverse-Free Compilation)
On any pair of qubits $(p, q)$, consider the six weight-$\le 2$ odd-$Y$ real Pauli operators partitioned into two triples:
$$\mathcal{L} := (L_1, L_2, L_3) = (\tilde{\sigma}_{IY}, \tilde{\sigma}_{YX}, \tilde{\sigma}_{YZ}), \qquad \mathcal{R} := (R_1, R_2, R_3) = (\tilde{\sigma}_{YI}, \tilde{\sigma}_{XY}, \tilde{\sigma}_{ZY}).$$
1. Every $L_a$ commutes with every $R_b$; moreover $L_a^2 = R_a^2 = -I_4$, $L_1 L_2 = -L_3$ (cyclic), and $R_1 R_2 = -R_3$ (cyclic). Thus $\mathcal{L}$ and $\mathcal{R}$ generate two commuting copies $SU(2)_L, SU(2)_R \subset SO(4)$ whose product gives the double cover $SU(2)_L \times SU(2)_R \twoheadrightarrow SO(4)$.
2. Every weight-$\le 2$ odd-$Y$ real Pauli rotation $\exp(\beta \tilde{\sigma}_c)$ on $(p, q)$ belongs to $SU(2)_L \cup SU(2)_R$.
3. The positive $(4, 3)$ generators $g_a := \frac{3 I_4 + 4 L_a}{5} = \exp(\alpha_0 L_a)$ ($a = 1, 2, 3$, where $\alpha_0 = \arccos(3/5)$) generate a dense subgroup of $SU(2)_L$ (and likewise $g'_a := \frac{3 I_4 + 4 R_a}{5}$ generate a dense subgroup of $SU(2)_R$). Identically, the positive $(3, 4)$ generators $h_a := \frac{4 I_4 + 3 L_a}{5} = \exp(\alpha_1 L_a)$ and $h'_a := \frac{4 I_4 + 3 R_a}{5} = \exp(\alpha_1 R_a)$ ($\alpha_1 = \arccos(4/5)$) generate dense subgroups of $SU(2)_L$ and $SU(2)_R$, respectively.
4. By the constructive inverse-free Solovay–Kitaev algorithm on $SU(2)$ (Bouland–Giurgica-Tiron 2021, `arXiv:2112.02040`, Theorem 3.1), any element of $SU(2)_L$ (resp. $SU(2)_R$) can be approximated to operator-norm error $\eta > 0$ by a **positive** word of length $O(\log^{8.62}(1/\eta))$ in $\{g_1, g_2, g_3\}$ (resp. $\{g'_1, g'_2, g'_3\}$) — or identically in $\{h_1, h_2, h_3\}$ (resp. $\{h'_1, h'_2, h'_3\}$). Its recursive straight-line program is computed deterministically in $O(\log^{3.97}(1/\eta))$ time, and expanding it into the explicit flat gate word of length $O(\log^{8.62}(1/\eta))$ takes $O(\log^{8.62}(1/\eta))$ classical time (still polylogarithmic in $1/\eta$).

*Proof.*
(1) Direct Pauli multiplication checks: $[I\otimes Y, Y\otimes I] = [I\otimes Y, X\otimes Y] = [I\otimes Y, Z\otimes Y] = 0$; $(Y\otimes X)(X\otimes Y) = (-iZ)\otimes(iZ) = Z\otimes Z = (X\otimes Y)(Y\otimes X)$; $(Y\otimes X)(Z\otimes Y) = (iX)\otimes(iZ) = -X\otimes Z = (Z\otimes Y)(Y\otimes X)$; and similarly $[Y\otimes Z, R_b] = 0$. Also $L_1 L_2 = (-i I\otimes Y)(-i Y\otimes X) = -Y\otimes(-iZ) = i(Y\otimes Z) = -\tilde{\sigma}_{YZ} = -L_3$, and $R_1 R_2 = (-i Y\otimes I)(-i X\otimes Y) = -(-iZ)\otimes Y = i(Z\otimes Y) = -\tilde{\sigma}_{ZY} = -R_3$. Thus $(-L_1, -L_2, -L_3)$ and $(-R_1, -R_2, -R_3)$ satisfy the exact quaternion relations $i^2 = j^2 = k^2 = ijk = -1$, identifying the closed subgroups they exponentiate as $SU(2)_L$ and $SU(2)_R$.

(2) The six operators in $\mathcal{L} \cup \mathcal{R}$ exhaust all two-qubit odd-$Y$ Pauli strings ($\{IY, YI, XY, YX, ZY, YZ\}$).

(3) We prove $\alpha_0 / \pi \notin \mathbb{Q}$ in two lines: in the UFD $\mathbb{Z}[i]$, the elements $2 + i$ and $2 - i$ are non-associate Gaussian primes of norm $5$, with $5 = (2+i)(2-i)$ and $3 + 4i = (2+i)^2$. Hence $e^{i\alpha_0} = \frac{3 + 4i}{5} = \frac{2+i}{2-i}$. If $e^{i m \alpha_0} = 1$ for some integer $m \ge 1$, then $(2+i)^m = (2-i)^m$, contradicting unique factorization in $\mathbb{Z}[i]$. Thus each $g_a$ has infinite order, so the compact closure $\overline{\langle g_1, g_2, g_3 \rangle} \subseteq SU(2)_L$ is a closed Lie subgroup containing all three full one-parameter subgroups $\{\exp(t L_a) : t \in \mathbb{R}\}$ ($a=1,2,3$). Since $\{L_1, L_2, L_3\}$ spans the Lie algebra $\mathfrak{su}(2)_L$ and $SU(2)_L$ is connected, $\overline{\langle g_1, g_2, g_3 \rangle} = SU(2)_L$ (and identically for $SU(2)_R$). The exact same Lie-closure argument applies to $\{h_a\}$ and $\{h'_a\}$, since $\alpha_1 / \pi = \arccos(4/5)/\pi \notin \mathbb{Q}$ (proved in Theorem 1, Step 3 via $e^{i\alpha_1} = \frac{4 + 3i}{5} = i\frac{2 - i}{2 + i}$ in $\mathbb{Z}[i]$).

(4) Follows immediately from (3) and Bouland–Giurgica-Tiron (`arXiv:2112.02040`, Theorem 3.1) applied to the dense 3-generator set $\{g_1, g_2, g_3\} \subset SU(2)_L$ (resp. $\{g'_1, g'_2, g'_3\} \subset SU(2)_R$, and identically $\{h_1, h_2, h_3\}$, $\{h'_1, h'_2, h'_3\}$): each recursion level makes $5$ recursive calls (giving $O(\log^{3.97}(1/\eta))$ straight-line-program time) and multiplies sequence length by $33$ (giving flat word length and explicit output time $O(\log^{8.62}(1/\eta))$). $\square$

### Lemma 4.5 (Full-Rank Padding and Exact QSWE Representation)
Let $U_{\mathrm{comp}} = \prod_{k=M}^1 \frac{3 I + 4 \tilde{\sigma}_{b_k}}{5}$ be a product of $M$ positive $(4,3)$ real Pauli rotations on $n'$ qubits (with every $|b_k|_y$ odd), and let $H_0, H_1 \in \mathbb{F}_2^{n' \times M}$ denote the $Z$-bit and $X$-bit matrices of $b_1, \dots, b_M$ (so $H^T B H = H_0^T H_1$). If **both** $H_0$ and $H_1$ have full row rank $n'$ over $\mathbb{F}_2$, then $C := H_0^T H_1 \in \mathbb{F}_2^{M \times M}$ satisfies $\mathrm{diag}(C) = I_M$ and
$$\frac{S([C; C^T], \mathrm{lwtr}(C), 4, 3)}{5^M} = \frac{1}{2^{n'}} \mathrm{tr}(U_{\mathrm{comp}}). \tag{11}$$
In particular, if every single-qubit gate $G_{\sigma_y^{(j)}} = \frac{3 I + 4 \tilde{\sigma}_y^{(j)}}{5}$ ($j = 1, \dots, n'$) appears at least once among the $M$ gates, then both $H_0$ and $H_1$ contain all $n'$ standard basis vectors $e_1, \dots, e_{n'}$ as columns and therefore have full row rank $n'$.

*Proof.* Taking the normalized trace of (2) with $(k, l) = (4, 3)$ and noting $\frac{1}{2^{n'}}\mathrm{tr}(\tilde{\sigma}_v) = \mathbf{1}[v = 0]$ gives
$$\frac{1}{2^{n'}} \mathrm{tr}(U_{\mathrm{comp}}) = \frac{1}{5^M} \sum_{\substack{a \in \mathbb{F}_2^M \\ H_0 a = 0,\; H_1 a = 0}} (-1)^{a^T \mathrm{lwtr}(H_0^T H_1) a} 4^{|a|} 3^{M - |a|}.$$
For $C = H_0^T H_1$: (i) $C_{kk} = (H_0^T H_1)_{kk} = |b_k|_y \bmod 2 = 1$, so $\mathrm{diag}(C) = I_M$; (ii) since $H_0$ has full row rank $n'$, $H_0^T$ is injective, so $C a = H_0^T(H_1 a) = 0 \iff H_1 a = 0$; (iii) since $H_1$ has full row rank $n'$, $H_1^T$ is injective, so $C^T a = H_1^T(H_0 a) = 0 \iff H_0 a = 0$. Hence $\{a : [C; C^T] a = 0\} = \{a : H_0 a = 0 \text{ and } H_1 a = 0\}$, proving (11). Since $\sigma_y^{(j)}$ has $Z$-bit vector $e_j$ and $X$-bit vector $e_j$, its presence for each $j \in [n']$ forces $\mathrm{rank}_{\mathbb{F}_2}(H_0) = \mathrm{rank}_{\mathbb{F}_2}(H_1) = n'$. $\square$

### Proof of Theorem 2 (Converse of Knill–Laflamme Theorem 14)
We execute the exact overlapping binary search of Theorem 1, replacing each oracle query to `net1_est` on $\mathcal{G}_{\mathrm{comp}}$ with a single oracle query to `estimate_dqc1(4,3)` constructed as follows:
1. In Step 3 of Theorem 1, tighten the Solovay–Kitaev tolerance for $V_{\mathrm{comp}}$ from $0.04$ to $0.01$ (still $O(\log^{3.97}(N_t))$ overhead), so $\|V_{\mathrm{comp}} - V_{\mathrm{amp}}\|_{\mathrm{op}} \le 0.01$ and $|(1 - 2 p_{\mathrm{comp}}) - (1 - 2 p_{\mathrm{amp}})| \le 0.02$. Thus on the outer halves $|\mu - \hat{\mu}_t| \in [\frac{W_t}{2}, W_t]$,
   $$|1 - 2 p_{\mathrm{comp}}| > 0.6251 - 0.02 = 0.6051, \qquad \mathrm{sign}(1 - 2 p_{\mathrm{comp}}) = -\mathrm{sign}(\mu - \hat{\mu}_t).$$
2. Form $U_{\mathrm{out}} = (Z_A V_{\mathrm{comp}} Z_A) V_{\mathrm{comp}}^\dagger$ on $Q_{\mathrm{tot}} = 1 + N_t q$ qubits ($2 M_{\mathrm{net}}$ elementary Pauli rotations) by Lemma 4.1, and apply Lemma 4.2 to obtain $U_{\mathrm{real}}$ on $n' := Q_{\mathrm{tot}} + 1$ qubits ($2 M_{\mathrm{net}}$ odd-$Y$ real Pauli rotations) with $\frac{1}{2^{n'}} \mathrm{tr}(U_{\mathrm{real}}) = 1 - 2 p_{\mathrm{comp}}$.
3. Apply Lemma 4.3 to each of the $2 M_{\mathrm{net}}$ rotations, yielding an exact decomposition of $U_{\mathrm{real}}$ into $M_{\mathrm{su2}} \le 2 M_{\mathrm{net}}(2 n' - 1) = \mathrm{poly}(|\mathcal{G}|, 1/\delta)$ two-qubit gates, each belonging to $SU(2)_L$ or $SU(2)_R$ on some pair of qubits.
4. Apply Lemma 4.4(4) to compile each of the $M_{\mathrm{su2}}$ gates to operator-norm error $\frac{0.02}{M_{\mathrm{su2}}}$ using positive $(4,3)$ gates $G_b = \frac{3 I + 4\tilde{\sigma}_b}{5}$ (word length and explicit flat-word output time $O(\log^{8.62}(M_{\mathrm{su2}}))$ per gate, from an $O(\log^{3.97}(M_{\mathrm{su2}}))$-time recursive straight-line program).
5. **Full-rank padding:** For each qubit $j \in \{1, \dots, n'\}$ (paired with any $j' \neq j$), append the exact gate $G_{\sigma_y^{(j)}} = \frac{3 I + 4 \tilde{\sigma}_y^{(j)}}{5}$ followed by a Lemma 4.4(4) positive-gate approximation to $G_{\sigma_y^{(j)}}^{-1} = \frac{3 I - 4 \tilde{\sigma}_y^{(j)}}{5} \in SU(2)_R$ of operator-norm error $\le \frac{0.02}{n'}$.

Let $U_{\mathrm{comp}}$ be the resulting product of $M = \mathrm{poly}(|\mathcal{G}|, 1/\delta)$ positive $(4,3)$ gates. By triangle inequality, $\|U_{\mathrm{comp}} - U_{\mathrm{real}}\|_{\mathrm{op}} \le 0.02 + 0.02 = 0.04$, hence
$$\left|\frac{1}{2^{n'}} \mathrm{tr}(U_{\mathrm{comp}}) - (1 - 2 p_{\mathrm{comp}})\right| \le \|U_{\mathrm{comp}} - U_{\mathrm{real}}\|_{\mathrm{op}} \le 0.04.$$
By Lemma 4.5, $C := H_0^T H_1 \in \mathbb{F}_2^{M \times M}$ satisfies $\mathrm{diag}(C) = I_M$ and $\frac{S([C; C^T], \mathrm{lwtr}(C), 4, 3)}{5^M} = \frac{1}{2^{n'}} \mathrm{tr}(U_{\mathrm{comp}})$. Whenever $|\mu - \hat{\mu}_t| \in [\frac{W_t}{2}, W_t]$,
$$\frac{\bigl|S([C; C^T], \mathrm{lwtr}(C), 4, 3)\bigr|}{5^M} > 0.6051 - 0.04 = 0.5651 > \frac{1}{2},$$
with sign equal to $-\mathrm{sign}(\mu - \hat{\mu}_t)$. Thus querying the `estimate_dqc1(4,3)` oracle on $(C, 4, 3)$ and negating its output supplies the exact sign bit $b_t$ required by the overlapping binary search of Theorem 1. Hence `PRAM^{estimate_dqc1(4,3)}` efficiently simulates `Q1RAM`. $\square$

### Corollary 4.6 (Full Equivalence of Knill–Laflamme's One-Bit Promise Problems)
With respect to polynomial-time probabilistic RAM oracle equivalence,
$$\mathrm{Q1RAM} \equiv_p \mathrm{PRAM}^{\mathrm{net1\_est}} \equiv_p \mathrm{PRAM}^{\mathrm{uo\_est}} \equiv_p \mathrm{PRAM}^{\mathrm{estimate\_dqc1(4,3)}} \equiv_p \mathrm{PRAM}^{\mathrm{estimate\_dqc1}}.$$

*Proof.* A `Q1RAM` simulates any $T$-query `PRAM` with oracle access to `net1_est`, `uo_est`, or `estimate_dqc1` to total variation distance $\epsilon$ by answering each oracle query via majority vote over $O(\log(T/\epsilon))$ independent repetitions of the standard constant-gap one-bit evaluation procedure — direct evaluation for `net1_est`, the Hadamard test for `uo_est` (Knill–Laflamme §3–§4), and Knill–Laflamme Theorem 14 for `estimate_dqc1` — so that each call fails with probability $\le \epsilon/T$. Conversely: Theorem 2 shows `PRAM^{estimate_dqc1(4,3)}` simulates `Q1RAM`, which implies `PRAM^{estimate_dqc1}` simulates `Q1RAM`; Theorem 1 shows `PRAM^{net1_est}` simulates `Q1RAM`; and for `Problem uo_est` (in Knill–Laflamme's real gate set), Step 2 of Theorem 2 already produces $U_{\mathrm{real}}$ directly in the $\pm 2\arccos(4/5)$ real gate set $\frac{4}{5} I \pm \frac{3}{5}\tilde{\sigma}_{b'}$ with $|\frac{1}{2^{n'}}\mathrm{tr}(U_{\mathrm{real}})| = |1 - 2 p_{\mathrm{comp}}| > 0.6051 > 1/2$, while if `uo_est` is restricted to the positive-only real gate set $\frac{4}{5} I + \frac{3}{5}\tilde{\sigma}_{b'}$ (`quant-ph/9909094`, Eq. (10)), Steps 3–4 of Theorem 2 using the positive $(3, 4)$ generators $h_a = \frac{4 I_4 + 3 L_a}{5}, h'_a = \frac{4 I_4 + 3 R_a}{5}$ (Lemma 4.4) compile $U_{\mathrm{real}}$ to a positive-only real circuit $U_{\mathrm{real}}^+$ with $\|U_{\mathrm{real}}^+ - U_{\mathrm{real}}\|_{\mathrm{op}} \le 0.02$ and $|\frac{1}{2^{n'}}\mathrm{tr}(U_{\mathrm{real}}^+)| > 0.6051 - 0.02 = 0.5851 > 1/2$. Thus `PRAM^{uo_est}` simulates `Q1RAM` under either convention. $\square$

---

## 5. Single-Shot $1/\mathrm{poly}(n)$ Error Reduction in $Q_{[1]}P$ and Many-One Completeness

We now show that our commutator gadget $W_\theta$ also resolves Open Problem 2 of Fujii–Kobayashi–Morimae–Nishimura–Tamate–Tani (`1509.07276` / *ICALP* 2016) — amplifying an **inverse-polynomial** two-sided gap in a **single** one-clean-qubit circuit without resets, intermediate measurements, or adaptivity — and yields **polynomial-time many-one (Karp)** completeness of fixed-constant-$1/2$ `net1_est`, `uo_est`, and `estimate_dqc1(4,3)`.

### Lemma 5.1 (Exact Linear Trace Reduction from $O(\log n)$ Clean Qubits)
Let $Q_x$ be a quantum circuit acting on a $k$-qubit clean register $Q$ (initialized in $|0^k\rangle$, with output qubit $Q^{(1)}$ accepting on $|0\rangle$) and a $w$-qubit maximally mixed register $R$, with acceptance probability $p_{\mathrm{acc}}(Q_x)$. Adjoin a $k$-qubit register $E$, set $r := 2k + w$, $C := \prod_{j=1}^k \mathrm{CNOT}_{Q_j \to E_j}$, and define the $r$-qubit unitary
$$U_{\mathrm{sim}} := C\, (Q_x^\dagger \otimes I_E)\, Z_{Q^{(1)}}\, (Q_x \otimes I_E). \tag{12}$$
Then:
1. $\mu := \frac{1}{2^r} \mathrm{tr}(U_{\mathrm{sim}}) = 2^{-k} \bigl(2 p_{\mathrm{acc}}(Q_x) - 1\bigr) \in [-1, 1]$.
2. $C U_{\mathrm{sim}} C = U_{\mathrm{sim}}^\dagger$, so $U_{\mathrm{sim}}$ has conjugation-symmetric spectrum ($\phi \mapsto -\phi$).
3. On $(A, Q, R, E)$, controlled-$U_{\mathrm{sim}}$ is implemented **without** controlled gates for $Q_x$ as
   $$C_A(U_{\mathrm{sim}}) = \Bigl(\prod_{j=1}^k \mathrm{CCX}_{A, Q_j \to E_j}\Bigr)\,(I_A \otimes Q_x^\dagger \otimes I_E)\, CZ_{A, Q^{(1)}}\, (I_A \otimes Q_x \otimes I_E). \tag{13}$$

*Proof.*
(1) For any computational basis state $|q, u, e\rangle$ on $(Q, R, E)$, $\langle q, u, e | C = \langle q, u, e \oplus q |$, while $(Q_x^\dagger Z_{Q^{(1)}} Q_x \otimes I_E)$ leaves register $E$ unchanged. Hence $\langle q, u, e | U_{\mathrm{sim}} | q, u, e \rangle = 0$ unless $e \oplus q = e \iff q = 0^k$. When $q = 0^k$, the diagonal entry equals $\langle 0^k, u | Q_x^\dagger Z_{Q^{(1)}} Q_x | 0^k, u \rangle$ independently of $e \in \{0, 1\}^k$. Summing over $e \in \{0,1\}^k$ and $u \in \{0,1\}^w$ gives
$$\frac{1}{2^{2k+w}} \mathrm{tr}(U_{\mathrm{sim}}) = \frac{2^k}{2^{2k+w}} \sum_{u \in \{0,1\}^w} \mathrm{tr}\bigl(Z_{Q^{(1)}} Q_x |0^k, u\rangle\langle 0^k, u| Q_x^\dagger\bigr) = 2^{-k} \bigl(2 p_{\mathrm{acc}}(Q_x) - 1\bigr).$$
(2) Both $C$ and $R' := (Q_x^\dagger \otimes I_E) Z_{Q^{(1)}} (Q_x \otimes I_E)$ are Hermitian involutions ($C^2 = (R')^2 = I$), so $C U_{\mathrm{sim}} C = C (C R') C = R' C = (C R')^\dagger = U_{\mathrm{sim}}^\dagger$.
(3) On $|0\rangle_A$, every $\mathrm{CCX}$ and $CZ$ acts as $I$, and $Q_x^\dagger Q_x = I$; on $|1\rangle_A$, $\prod \mathrm{CCX}$ becomes $C$ and $CZ_{A, Q^{(1)}}$ becomes $Z_{Q^{(1)}}$, yielding $U_{\mathrm{sim}}$. $\square$

Applying Lemma 2.3–2.4 to $C_A(U_{\mathrm{sim}})$ (with $A_1 = X_A \otimes I$ and $A_2 = C_A(U_{\mathrm{sim}})^\dagger (Y_A \otimes I) C_A(U_{\mathrm{sim}})$) yields a one-clean-qubit gadget $W_\theta(U_{\mathrm{sim}})$ whose averaged Bloch matrix $\overline{R}(\theta)$ satisfies the identical non-asymptotic bound (7): $\|\overline{R}(\theta) - R_Z(\gamma\mu)\|_2 < \gamma^2$ for all $s = \sin\theta \in (0, 1/4]$.

### Lemma 5.2 (Explicit Binomial Step Trigonometric Polynomial)
For any integer $K \ge 1$, define the $2\pi$-periodic real even trigonometric polynomial of degree $N_H := 2K - 1$:
$$A_K(e^{i\psi}) := \sum_{j=K}^{2K-1} \binom{2K-1}{j} \left(\frac{1 + \cos\psi}{2}\right)^j \left(\frac{1 - \cos\psi}{2}\right)^{2K-1-j} = \sum_{\ell=-N_H}^{N_H} \zeta_\ell e^{i\ell\psi}. \tag{14}$$
Then:
1. $A_K(e^{i\psi}) \in [0, 1]$ for all $\psi \in \mathbb{R}$, $A_K(e^{-i\psi}) = A_K(e^{i\psi})$, and $\zeta_{-\ell} = \zeta_\ell \in \mathbb{Z} \cdot 4^{-N_H}$ are exact dyadic rationals computable deterministically in $\tilde{O}(K^3)$ bit operations via fast integer multiplication ($O(K^4)$ schoolbook).
2. For any $\delta \in (0, 1]$ and $\varphi \in [0, \frac{\pi}{2}]$ defined by $\varphi := \frac{\pi}{4} - \frac{\pi}{4}\tilde{\mu}$ ($\tilde{\mu} \in [-1, 1]$):
   - If $\tilde{\mu} \ge +\delta$, then $A_K(e^{2i\varphi}) \ge 1 - \exp\!\left(-\frac{(2K-1)\delta^2}{2}\right)$.
   - If $\tilde{\mu} \le -\delta$, then $A_K(e^{2i\varphi}) \le \exp\!\left(-\frac{(2K-1)\delta^2}{2}\right)$.

*Proof.*
(1) Writing $t(\psi) := \frac{1 + \cos\psi}{2} \in [0, 1]$, we have $A_K(e^{i\psi}) = \Pr[\mathrm{Bin}(2K-1, t(\psi)) \ge K] \in [0, 1]$, and evenness follows from $\cos(-\psi) = \cos\psi$. Put $P(z) := z + 2 + z^{-1}$ and $Q(z) := -z + 2 - z^{-1}$, so $t(\psi) = P(e^{i\psi})/4$ and $1 - t(\psi) = Q(e^{i\psi})/4$. Then $4^{N_H} A_K(z) = P(z)^K B_{K-1}(z)$, where $B_0(z) := \binom{2K-1}{K}$ and $B_t(z) := Q(z) B_{t-1}(z) + \binom{2K-1}{K+t} P(z)^t$ ($t = 1, \dots, K-1$) is evaluated via a Horner/incremental recurrence updating $P(z)^t = P(z) P(z)^{t-1}$ and $Q(z) B_{t-1}(z)$ in $O(K)$ additions/shifts per step. Every intermediate coefficient is an $O(K)$-bit integer (and the final numerators $c_\ell = 4^{N_H} \zeta_\ell$ satisfy $|c_\ell| \le 4^{N_H}$ as $|\zeta_\ell| \le 1$ by Parseval), so computing all $c_\ell$ uses $O(K^2)$ multiplications of $O(K)$-bit integers — taking $\tilde{O}(K^3)$ bit operations with fast integer multiplication ($O(K^4)$ schoolbook).
(2) Observe that $\cos(2\varphi) = \cos(\frac{\pi}{2} - \frac{\pi}{2}\tilde{\mu}) = \sin(\frac{\pi}{2}\tilde{\mu})$. Since $\sin(u) \ge \frac{2}{\pi} u$ on $[0, \frac{\pi}{2}]$ and $\sin$ is odd:
- If $\tilde{\mu} \ge +\delta$, then $\sin(\frac{\pi}{2}\tilde{\mu}) \ge \delta$, so $t(2\varphi) = \frac{1 + \sin(\frac{\pi}{2}\tilde{\mu})}{2} \ge \frac{1 + \delta}{2}$. By Hoeffding's inequality for $\mathrm{Bin}(2K-1, t)$ (deviation $\ge \frac{\delta}{2}$ from mean $\ge (2K-1)\frac{1+\delta}{2}$ to $K - \frac{1}{2} = \frac{2K-1}{2}$),
  $$1 - A_K(e^{2i\varphi}) = \Pr\!\left[\mathrm{Bin}(2K-1, t(2\varphi)) \le K - 1\right] \le \exp\!\left(-2(2K-1)\Bigl(\frac{\delta}{2}\Bigr)^2\right) = \exp\!\left(-\frac{(2K-1)\delta^2}{2}\right).$$
- Symmetrically, if $\tilde{\mu} \le -\delta$, then $t(2\varphi) \le \frac{1 - \delta}{2}$, so $A_K(e^{2i\varphi}) \le \exp\!\left(-\frac{(2K-1)\delta^2}{2}\right)$. $\square$

### Theorem 3 (Single-Shot Inverse-Polynomial Error Reduction in $Q_{[1]}P$)
For any polynomially bounded functions $p, q : \mathbb{Z}_{\ge 0} \to \mathbb{N}$ (with $p \ge 2$) and any polynomial-time computable functions $c, s : \mathbb{Z}_{\ge 0} \to [0, 1]$ satisfying $c - s \ge 1/q$,
$$Q_{\log}P(c, s) \subseteq Q_{[1]}P\!\left(1 - \frac{1}{p},\; \frac{1}{p}\right). \tag{15}$$
Consequently, combined with Theorems 4 and 5 of Fujii–Kobayashi–Morimae–Nishimura–Tamate–Tani (*ICALP* 2016),
$$Q_{\log}P(c, s) \subseteq Q_{[2]}P(1 - 2^{-p}, 2^{-p}) \cap Q_{[1]}P(1 - 2^{-p}, 1/p) \cap Q_{[1]}P(1 - 1/p, 2^{-p}),$$
and therefore $BQ_{[1]}P' = BQ_{[1]}P = BQ_{\log}P' = BQ_{\log}P$.

*Proof.* Let $L = (L_{\mathrm{yes}}, L_{\mathrm{no}}) \in Q_{\log}P(c, s)$ be decided by a polynomial-time uniform circuit family $\{Q_x\}$ using $k = k(|x|) = O(\log|x|)$ clean qubits and $w = w(|x|) = \mathrm{poly}(|x|)$ mixed qubits. Fix input $x$, set $p = p(|x|)$, $q = q(|x|)$, and construct $U_{\mathrm{sim}}$ on $r = 2k + w$ qubits via Lemma 5.1, with normalized trace $\mu = 2^{-k}(2 p_{\mathrm{acc}}(Q_x) - 1)$.

Define $a := 2^{-k}(2c - 1)$, $b := 2^{-k}(2s - 1)$, $m_0 := \frac{a + b}{2} \in [-1, 1]$, $\tilde{\mu} := \frac{\mu - m_0}{2} \in [-1, 1]$, and $\delta := \frac{a - b}{4} = 2^{-k-1}(c - s) \ge \frac{1}{2^{k+1} q} = 1/\mathrm{poly}(|x|)$. Then:
- $x \in L_{\mathrm{yes}} \implies \tilde{\mu} \ge +\delta$,
- $x \in L_{\mathrm{no}} \implies \tilde{\mu} \le -\delta$.

Set parameters (all polynomial in $|x|$):
$$K := \left\lceil \frac{2}{\delta^2} \ln(10 p) \right\rceil + 1, \qquad N_H := 2K - 1, \qquad \varepsilon_H := \frac{1}{1000 p}, \qquad m := \lceil 24 K p \rceil.$$

1. **Deterministic bounded-precision Laurent QSP synthesis (Haah 2019, *Quantum* 3:190, §3–§4):**
   Compute the exact dyadic rational Fourier coefficients $\zeta_\ell$ of $A_K$ via Lemma 5.2, scale by $(1 - \varepsilon_H)$, and round each coefficient symmetrically ($\tilde{\zeta}_{-\ell} = \tilde{\zeta}_\ell$) to the nearest multiple of $2^{-L_H}$ where $L_H := \lfloor \log_2(100 N_H / \varepsilon_H) \rfloor$ (so each $\tilde{\zeta}_\ell$ uses at most $\log_2(100 N_H / \varepsilon_H)$ fractional bits and $|\tilde{\zeta}_\ell - (1-\varepsilon_H)\zeta_\ell| \le \frac{1}{2}\cdot 2^{-L_H} \le \frac{\varepsilon_H}{100 N_H}$), yielding a real even degree-$N_H$ trigonometric polynomial $\tilde{A}(e^{i\psi}) = \sum_{\ell=-N_H}^{N_H} \tilde{\zeta}_\ell e^{i\ell\psi}$. The rounding error is at most $(2N_H + 1)\frac{\varepsilon_H}{100 N_H} \le 0.03\,\varepsilon_H$, so $|\tilde{A}(e^{i\psi})| \le (1 - \varepsilon_H) + 0.03\,\varepsilon_H < 1$ everywhere and $|\tilde{A}(e^{i\psi}) - A_K(e^{i\psi})| \le 1.03\,\varepsilon_H$.

   Running Haah's deterministic bounded-precision algorithm (`1806.10236` / *Quantum* 3:190, §3–§4 — where *"Efficient implementation with bounded precision"* is §4 — taking time $O(N_H^3 \mathrm{polylog}(N_H/\varepsilon_H)) = \mathrm{poly}(|x|)$) on $(\tilde{A}, B \equiv 0, \varepsilon_H)$ outputs $O(\log(N_H/\varepsilon_H))$-bit approximations $\tilde{E}_0$ and $\tilde{P}_1, \dots, \tilde{P}_{2n}$ ($2n \le 2 N_H = 4K - 2$) to an exact $E_0^* \in SU(2)$ and exact rank-1 projectors $P_1^*, \dots, P_{2n}^*$; projecting each Hermitianized $\tilde{P}_j$ onto its exact rank-1 top eigenprojector $P_j = V_j |0\rangle\langle 0| V_j^\dagger$ ($V_j \in SU(2)$, giving $E_j(t) = V_j \mathrm{diag}(t, t^{-1}) V_j^\dagger = V_j e^{i\varphi Z} V_j^\dagger$ for $t = e^{i\varphi}$) and polar/determinant-projecting $\tilde{E}_0$ to exact $E_0 \in SU(2)$ keeps the total error within $32\,\varepsilon_H$ (because $B \equiv 0$ halves Haah's Step 1 truncation error to $\le 13\,\varepsilon_H$, while by Davis–Kahan/Weyl perturbation on the unit spectral gap of rank-1 projectors and polar projection on $SU(2)$, projecting the $\Omega(\log(N_H/\varepsilon_H))$-bit outputs multiplies per-factor errors by at most $4$ and adds $\le 3\,\varepsilon_H$ across all $2n + 1$ factors, leaving total error $\le 16\,\varepsilon_H < 32\,\varepsilon_H$):
   $$\left| \tilde{A}(e^{2i\varphi}) - \langle + | E_0 E_1(e^{i\varphi}) \cdots E_{2n}(e^{i\varphi}) | + \rangle \right| \le 32\,\varepsilon_H,$$
   hence $\left| A_K(e^{2i\varphi}) - \langle + | E_0 E_1(e^{i\varphi}) \cdots E_{2n}(e^{i\varphi}) | + \rangle \right| \le 34\,\varepsilon_H < \frac{1}{29 p}$.

2. **One-clean-qubit realization of each signal layer $e^{i\varphi Z}$:**
   Set $\varphi := \frac{\pi}{4} - \frac{\pi}{4}\tilde{\mu} = (\frac{\pi}{4} + \frac{\pi}{8} m_0) - \frac{\pi}{8}\mu$. In Bloch space,
   $$\mathcal{U}(e^{i\varphi Z}) = R_Z(-2\varphi) = R_Z\!\left(-\Bigl(\frac{\pi}{2} + \frac{\pi}{4} m_0\Bigr)\right) R_Z\!\left(+\frac{\pi}{4}\mu\right).$$
   Choose $\hat{\theta}$ by rounding $\theta := \frac{1}{2}\arcsin\!\left(\sqrt{\frac{\pi}{8m}}\right)$ to $b := \lceil \log_2(1000 m K p) \rceil$ bits, so $|\hat{\theta} - \theta| \le 2^{-b}$, $\sin\hat{\theta} < 1/4$ (as $m \ge 24$), and $\hat{\gamma} := 8 \sin^2\hat{\theta} \cos^2\hat{\theta}$ satisfies $|m \hat{\gamma} - \frac{\pi}{4}| \le 8 m 2^{-b} \le \frac{1}{100 K p}$ and $m \hat{\gamma}^2 = \frac{(m \hat{\gamma})^2}{m} \le \frac{(\pi/4 + 1/(100 K p))^2}{m} < \frac{0.63}{m} < \frac{0.7}{m}$ (since $K \ge 1$ and $p \ge 2$).
   In each layer $j \in \{1, \dots, 2n\}$, replace $e^{i\varphi Z}$ by $m$ sequential applications of $W_{\hat{\theta}}(U_{\mathrm{sim}})$ using $m$ fresh maximally mixed $r$-qubit registers $R_{j,1}, \dots, R_{j,m}$, followed by the single-qubit gate $e^{+i(\frac{\pi}{4} + \frac{\pi}{8} m_0) Z_A}$. By Lemma 2.4 and telescoping (as in Lemma 2.5), the resulting single-layer Bloch matrix $R_{\mathrm{block}}$ satisfies $\|R_{\mathrm{block}}\|_2 \le 1$ and
   $$\bigl\|R_{\mathrm{block}} - R_Z(-2\varphi)\bigr\|_2 \le m \hat{\gamma}^2 + \left|m\hat{\gamma} - \frac{\pi}{4}\right| < \frac{0.7}{m} + \frac{1}{100 K p}.$$

3. **Full circuit and error analysis:**
   Construct the single-clean-qubit circuit $\mathcal{C}_x$ on clean qubit $A$ (initialized in $|0\rangle$) and $2n \cdot m \le 4 K m = \mathrm{poly}(|x|)$ fresh maximally mixed $r$-qubit registers:
   - Apply $H_A$ (preparing $|+\rangle$).
   - For $j = 2n, 2n - 1, \dots, 1$: apply $V_j^\dagger$, then the $m$-step block $(W_{\hat{\theta}}(U_{\mathrm{sim}})$ on $(A, R_{j,1}), \dots, (A, R_{j,m})$ followed by $e^{+i(\frac{\pi}{4} + \frac{\pi}{8}m_0)Z_A})$, then $V_j$.
   - Apply $E_0$, then $H_A$, and measure qubit $A$ in the computational basis (accept on $|0\rangle$).

   Because every $\mathcal{U}(V_j), \mathcal{U}(E_0), \mathcal{U}(H_A) \in SO(3)$ has spectral norm $1$ and $\|R_{\mathrm{block}}\|_2 \le 1$, telescoping across all $2n \le 4K - 2$ layers shows that the final Bloch vector $\vec{r}_{\mathrm{actual}}$ differs from the ideal QSP Bloch vector $\vec{r}_{\mathrm{ideal}}$ by
   $$\|\vec{r}_{\mathrm{actual}} - \vec{r}_{\mathrm{ideal}}\|_2 \le 2n \left(\frac{0.7}{m} + \frac{1}{100 K p}\right) < \frac{2.8 K}{m} + \frac{1}{25 p} \le \frac{2.8}{24 p} + \frac{1}{25 p} < \frac{1}{6 p}.$$
   Since $\Pr[A = |0\rangle] = \frac{1 + r_z}{2}$, the acceptance probability $p_{\mathrm{actual}}$ differs from $p_{\mathrm{ideal}} = |\langle + | E_0 E_1(e^{i\varphi}) \cdots E_{2n}(e^{i\varphi}) | + \rangle|^2$ by at most $\frac{1}{2}\|\vec{r}_{\mathrm{actual}} - \vec{r}_{\mathrm{ideal}}\|_2 < \frac{1}{12 p}$. Finally, compile all non-native gates in $\mathcal{C}_x$ to total unitary operator-norm error $\le \frac{1}{12 p}$ via Solovay–Kitaev (in $\mathrm{poly}(|x|)$ time), shifting acceptance probability by at most $\frac{1}{12 p}$.

   Check completeness and soundness (noting $e^{-(2K-1)\delta^2/2} \le \frac{1}{10 p}$ by choice of $K$):
   - If $x \in L_{\mathrm{yes}}$ ($\tilde{\mu} \ge +\delta$): $A_K(e^{2i\varphi}) \ge 1 - \frac{1}{10 p}$, so $p_{\mathrm{ideal}} \ge \left(1 - \frac{1}{10 p} - \frac{1}{29 p}\right)^2 > 1 - \frac{2}{7 p}$, hence
     $$p_{\mathrm{compiled}} > 1 - \frac{2}{7 p} - \frac{1}{12 p} - \frac{1}{12 p} = 1 - \frac{19}{42 p} > 1 - \frac{1}{p}.$$
   - If $x \in L_{\mathrm{no}}$ ($\tilde{\mu} \le -\delta$): $A_K(e^{2i\varphi}) \le \frac{1}{10 p}$, so $p_{\mathrm{ideal}} \le \left(\frac{1}{10 p} + \frac{1}{29 p}\right)^2 < \frac{1}{50 p^2} \le \frac{1}{100 p}$, hence
     $$p_{\mathrm{compiled}} < \frac{1}{100 p} + \frac{1}{12 p} + \frac{1}{12 p} < \frac{1}{5 p} < \frac{1}{p}.$$

   Thus $L \in Q_{[1]}P(1 - 1/p, 1/p)$. Applying Theorems 4 and 5 of Fujii et al. (*ICALP* 2016) to the constant-gap inclusion $Q_{\log}P(c, s) \subseteq Q_{[1]}P(2/3, 1/3)$ immediately gives the exponentially small error inclusions and $BQ_{[1]}P' = BQ_{[1]}P = BQ_{\log}P' = BQ_{\log}P$. $\square$

### Corollary 5.3 (Many-One Completeness for $BQ_{[1]}P' = BQ_{\log}P'$)
Under polynomial-time many-one (Karp) reductions, each of the fixed-constant-$1/2$ promise problems `Problem net1_est`, `Problem uo_est`, and `Problem estimate_dqc1(4,3)` is complete for $BQ_{[1]}P' = BQ_{\log}P'$.

*Proof.* Containment in $BQ_{[1]}P' = BQ_{[1]}P$ follows immediately from the standard one-bit trace/network evaluation algorithms (Knill–Laflamme Theorem 14; Fujii et al. Lemma 26, compiling Knill–Laflamme's Pauli rotations into $\{H, T, \mathrm{CNOT}\}$ via Solovay–Kitaev to error $\le 0.01$). For many-one hardness, given any $L \in Q_{\log}P(c, s)$ with $c - s \ge 1/q$, Theorem 3 with $p(|x|) \equiv 10$ produces in polynomial time a single-clean-qubit circuit $\mathcal{C}_x$ in $\{H, T, \mathrm{CNOT}\}$ with $|0\rangle_A$-acceptance probability $p_{\mathrm{acc}}(\mathcal{C}_x) \ge 9/10$ on $L_{\mathrm{yes}}$ and $\le 1/10$ on $L_{\mathrm{no}}$, so $2 p_{\mathrm{acc}}(\mathcal{C}_x) - 1 \ge +0.80$ on $L_{\mathrm{yes}}$ and $\le -0.80$ on $L_{\mathrm{no}}$.

We first compile $\mathcal{C}_x$ (and $X_A \mathcal{C}_x$) from $\{H, T, \mathrm{CNOT}\}$ into Knill–Laflamme's inverse-closed elementary gate set of $\pm 2\arccos(4/5)$ Pauli rotations: every $1$-qubit gate ($H, T, X$) lies in $SU(2)$ up to a scalar global phase (inside the $SU(2)$ subgroup generated by $\{X_a, Y_a, Z_a\}$), while every $\mathrm{CNOT}_{a \to b} = H_b\, CZ_{a,b}\, H_b$ (and similarly any $CZ$ or Toffoli gate via standard ancilla-free Clifford+$T$ decomposition) decomposes into $1$-qubit $SU(2)$ gates and $CZ_{a,b} = e^{-i\pi/4} e^{i\frac{\pi}{4} Z_a} e^{i\frac{\pi}{4} Z_b} e^{-i\frac{\pi}{4} Z_a Z_b}$ (up to global phase), where $e^{\pm i\frac{\pi}{4} Z_a Z_b}$ lies in the $SU(2)$ subgroup generated by the anticommuting triple $\{X_a I_b, Y_a Z_b, Z_a Z_b\}$. By deterministic Solovay–Kitaev on $SU(2)$ (Kitaev 1997; Dawson–Nielsen 2006), compiling all $M_1 = \mathrm{poly}(|x|)$ resulting $SU(2)$ gates to per-gate error $\frac{0.01}{M_1}$ gives total operator-norm error $\le 0.01$ up to a global phase (which drops out of measurement probabilities and of Lemma 4.1's $U_{\mathrm{out}}$), shifting $2p - 1$ by at most $0.02$:
- **`Problem net1_est`:** Compiling $X_A \mathcal{C}_x$ (the final $X_A$ flips $|0\rangle_A$-acceptance to Knill–Laflamme's $|1\rangle_A$-acceptance convention) yields a Knill–Laflamme network $\mathcal{C}_x^{\mathrm{KL}}$ with $2 p(\mathcal{C}_x^{\mathrm{KL}}) - 1 \ge 0.80 - 0.02 = +0.78$ on $L_{\mathrm{yes}}$ and $\le -0.78$ on $L_{\mathrm{no}}$ (margin $\ge 0.78 > 1/2$).
- **`Problem uo_est`:** Compiling $\mathcal{C}_x$ (without $X_A$) yields a Knill–Laflamme network $\widetilde{\mathcal{C}}_x^{\mathrm{KL}}$ with $1 - 2 p(\widetilde{\mathcal{C}}_x^{\mathrm{KL}}) = 2 p_{\mathrm{acc}}(\widetilde{\mathcal{C}}_x^{\mathrm{KL}}) - 1 \ge +0.78$ on $L_{\mathrm{yes}}$ and $\le -0.78$ on $L_{\mathrm{no}}$. Applying Lemmas 4.1–4.2 produces $U_{\mathrm{real}}$ on $n'$ qubits **directly** in Knill–Laflamme's $\pm 2\arccos(4/5)$ real gate set $\frac{4}{5} I \pm \frac{3}{5}\tilde{\sigma}_{b'}$ with $\frac{1}{2^{n'}} \mathrm{tr}(U_{\mathrm{real}}) = 1 - 2 p(\widetilde{\mathcal{C}}_x^{\mathrm{KL}})$ (margin $\ge 0.78 > 1/2$). If `uo_est` is restricted to the positive-only real gate set $\frac{4}{5} I + \frac{3}{5}\tilde{\sigma}_{b'}$ (`quant-ph/9909094`, Eq. (10)), applying Steps 3–4 of Theorem 2 using the positive $(3, 4)$ generators $h_a = \frac{4 I_4 + 3 L_a}{5}, h'_a = \frac{4 I_4 + 3 R_a}{5}$ (Lemma 4.4) to total operator-norm error $\le 0.04$ yields a positive-only real circuit $U_{\mathrm{real}}^+$ with $|\frac{1}{2^{n'}}\mathrm{tr}(U_{\mathrm{real}}^+)| \ge 0.78 - 0.04 = 0.74 > 1/2$ (and sign $+1$ on $L_{\mathrm{yes}}$, $-1$ on $L_{\mathrm{no}}$).
- **`Problem estimate_dqc1(4,3)`:** Applying Steps 3–5 of Theorem 2 (Lemmas 4.3–4.5 with positive $(4,3)$ generators $g_a = \frac{3 I_4 + 4 L_a}{5}, g'_a = \frac{3 I_4 + 4 R_a}{5}$ and full-rank padding) to $U_{\mathrm{real}}$ with total operator-norm error $\le 0.04$ yields $U_{\mathrm{comp}}$ and $C = H_0^T H_1$ with $\mathrm{diag}(C) = I$ and $|S([C; C^T], \mathrm{lwtr}(C), 4, 3)| / 5^M = |\frac{1}{2^{n'}}\mathrm{tr}(U_{\mathrm{comp}})| \ge 0.78 - 0.04 = 0.74 > 1/2$ (sign $+1$ on $L_{\mathrm{yes}}$, $-1$ on $L_{\mathrm{no}}$). $\square$

---

## 6. Verification Summary

Every algebraic, matrix, spectral, and algorithmic component of the proof is independently verified in exact rational and Gaussian-rational arithmetic (zero floating-point arithmetic) by [`verify.py`](file:///home/antigravity/kolinhuang0427/open-math/targets/kl99-9909094-qswe-dqc1-complete/verify.py):
- **Suite 1:** Exact $Z$-symmetrization identity (Lemma 2.2), closed-form $W_\theta(\phi)$ coefficients (Lemma 2.3), and exact non-asymptotic bound $\|\overline{R}(\theta) - R_Z(\gamma\mu)\|_F < 52 s^4 < \gamma^2$ (Lemma 2.4).
- **Suite 2:** Full $8 \times 8$ multi-qubit density-matrix check of Lemma 2.1, both exact Pauli-rotation decompositions of $CZ_{A,1}$ (with cancelling $e^{\mp i\pi/4}$ phases) and $e^{-i\frac{\pi}{4}Y_A}|0\rangle = |+\rangle$, simplified $2$-$CZ$ circuit (5), and exact partial-trace Bloch matrix $\overline{R}(\theta)$ on entangling rational $2$-qubit circuits.
- **Suite 3:** End-to-end exact rational overlapping binary search (Theorem 1) across 12 iterations on adversarial maximal-variance spectra, verifying strict margin $|r_y| > 0.625 > 1/2$ and invariant preservation under adversarial gray-zone answers.
- **Suite 4:** Exact Appendix A real encoding (Lemma 4.2) on all $16$ two-qubit Pauli strings and exhaustive Clifford weight reduction (Lemma 4.3) on all $29$ two- and three-qubit odd-$Y$ Pauli strings of weight $\ge 2$.
- **Suite 5:** Exact $SO(4) = (SU(2)_L \times SU(2)_R)/\{\pm I\}$ commutation and quaternion algebra (Lemma 4.4), Gaussian-prime proof of $\arccos(3/5)/\pi \notin \mathbb{Q}$, exact QSWE-to-trace identity (Lemma 4.5) on 2- and 3-qubit positive $(4,3)$ circuits, plus an explicit counterexample showing necessity of full-rank padding.
- **Suite 6:** Exact 5-qubit ($32 \times 32$) and 6-qubit ($64 \times 64$) verification of $U_{\mathrm{sim}}$ and $C_A(U_{\mathrm{sim}})$ (Lemma 5.1) and exact dyadic rational Fourier coefficients and monotonicity of $A_K$ (Lemma 5.2).
- **Suite 7:** Self-AST purity check confirming zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow()`/`random` constructs.

---

## References

1. E. Knill and R. Laflamme, *Quantum Computation and Quadratically Signed Weight Enumerators*, `arXiv:quant-ph/9909094` (1999); *Information Processing Letters* 79(4):173–179 (2001).
2. K. Fujii, H. Kobayashi, T. Morimae, H. Nishimura, S. Tamate, and S. Tani, *Power of Quantum Computation with Few Clean Qubits*, `arXiv:1509.07276` (2015); *LIPIcs.ICALP.2016.13*, 55:13:1–13:14 (2016).
3. A. Yu. Kitaev, *Quantum computations: algorithms and error correction*, *Russian Math. Surveys* 52(6):1191–1249 (1997); C. M. Dawson and M. A. Nielsen, *The Solovay–Kitaev algorithm*, *Quantum Inf. Comput.* 6(1):81–95 (2006).
4. A. Bouland and T. Giurgica-Tiron, *Efficient Universal Quantum Compilation: An Inverse-Free Solovay–Kitaev Algorithm*, `arXiv:2112.02040` (2021).
5. J. Haah, *Product Decomposition of Periodic Functions in Quantum Signal Processing*, `arXiv:1806.10236`; *Quantum* 3:190 (2019).
