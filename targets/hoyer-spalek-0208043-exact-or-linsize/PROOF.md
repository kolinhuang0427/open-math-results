# Constant-Depth Linear-Size Quantum Circuits for $\mathrm{OR}_n$ with Unbounded Fan-Out

## Target & Resolution Summary

- **Target:** `targets/hoyer-spalek-0208043-exact-or-linsize`
- **Source problems:**
  - Peter Høyer and Robert Špalek, *"Quantum Fan-out is Powerful"*, `arXiv:quant-ph/0208043v4` / *Theory of Computing* 1(5):81–103 (2005), §7.4 Open Problem 2 (*"Is there a constant-depth linear-size circuit for Or?"*) and §6.1 Theorem 6.3 (`th:ilogn-approx`, achieving error $1/n$ in depth $O(d)$ and size $O(d n \log^{(d)} n)$).
  - Yasuhiro Takahashi and Seiichiro Tani, *"Collapse of the Hierarchy of Constant-Depth Exact Quantum Circuits"*, `arXiv:1112.6063v2` / *Comput. Complex.* 25(4):849–881 (2016), §6 Open Problem 1 (*"Does there exist an $O(1)$-depth $O(n)$-size exact or approximate quantum circuit for $\mathrm{OR}_n$?"*).
- **Main Result (Theorem 4.1 — Affirmative Resolution for Approximate / Near-Exponentially Accurate $\mathrm{OR}_n$):**
  We construct a **log-space uniform** family $\{C_n\}_{n \ge 1}$ of **constant-depth, linear-size ($O(n)$ total gate size and $O(n)$ clean ancilla qubits)** quantum circuits with unbounded fan-out and single-qubit gates $\{H, X, S, S^\dagger, T, T^\dagger, Z(\pm\pi/2^r)\}$ that cleanly computes the $n$-qubit $\mathrm{OR}_n$ unitary
  $$U_{\mathrm{OR}_n} : |x\rangle |y\rangle \longmapsto |x\rangle |y \oplus \mathrm{OR}_n(x)\rangle$$
  with **zero error** on $x = 0^n$ and on all sparse inputs $1 \le |x| \le \Omega(n / (\log \log n)^3)$, and worst-case state-vector (and diamond-norm) error at most $2^{-\Omega(n / (\log \log n)^4)}$ over **all** quantum input superpositions (and more generally error $2^{-\Omega(n / (\log^{(k)} n)^4)}$ in depth $O(k)$ and size $O_k(n)$ for every fixed integer $k \ge 2$). This improves the 2002/2005 bound of Høyer and Špalek ($O(d n \log^{(d)} n)$ size at error $1/n$) to **linear size $O(n)$** while simultaneously improving the error from $1/n$ to **near-exponentially small** $2^{-\Omega(n / (\log \log n)^4)}$.
- **Fixed-Basis Corollary (Corollary 5.1):**
  For every constant $c \ge 1$, combining a non-uniform $M = \lfloor n^{3/4} \rfloor$, $M_1 = \lceil n / \lceil n^{1/4} \rceil \rceil$ instantiation of our construction with Folkertsma–Speelman (`arXiv:2612.02413`, Thm. 1.1 & Lem. 6.1) yields a non-uniform family of **constant-depth, linear-size $O(n)$** clean-ancilla circuits over the **fixed finite basis** $\{H, S, T, \mathrm{CNOT}, \mathrm{FO}\}$ approximating $U_{\mathrm{OR}_n}$ to diamond-norm error $\le 1/n^c$.
- **Scope Honesty (What Remains Open):**
  The **exact (zero-error)** constant-depth linear-size sub-case on dense inputs $|x| > \Omega(n / (\log \log n)^3)$ (exact Item 2) and **exact** constant-depth polynomial-size circuits for $\mathrm{OR}_n$ over a fixed finite basis without advice (Item 3 of Høyer–Špalek) remain open; see §6 for the exact lower-bound barrier implied by Theorem 4.1 and the structural reduction for Item 3.

---

## 1. Preliminaries & Circuit Model

We follow the circuit model of Høyer–Špalek (`quant-ph/0208043v4`, §2 and §6) and Takahashi–Tani (`arXiv:1112.6063v2`, §2) verbatim:

- **Elementary gates:** Single-qubit gates ($H$, $X$, $S$, $S^\dagger$, $T$, $T^\dagger$, and $Z(\theta) = |0\rangle\langle 0| + e^{i\theta}|1\rangle\langle 1|$ for $\theta = \pm \pi / 2^r$), $\mathrm{CNOT}$, and the unbounded fan-out gate $\mathrm{FO}_\ell$ on $\ell + 1$ qubits ($\ell \ge 1$):
  $$\mathrm{FO}_\ell \bigl(|c\rangle \otimes |t_1\rangle \otimes \cdots \otimes |t_\ell\rangle\bigr) = |c\rangle \otimes |t_1 \oplus c\rangle \otimes \cdots \otimes |t_\ell \oplus c\rangle.$$
- **Size and depth:** The *size* of a gate is the number of qubits on which it acts (so $\mathrm{size}(\mathrm{FO}_\ell) = \ell + 1$, $\mathrm{size}(\mathrm{CNOT}) = 2$, single-qubit gates have size $1$). A circuit is partitioned into parallel layers of gates with pairwise disjoint supports. The *depth* is the number of layers; the *size* is the sum of sizes of all gates in the circuit.
- **Derived constant-depth primitives:**
  1. *Controlled phase gate $\mathrm{CZ}(\theta)$:* On two qubits,
     $$\mathrm{CZ}(\theta) = (I \otimes Z(\theta/2)) \cdot \mathrm{CNOT} \cdot (I \otimes Z(-\theta/2)) \cdot \mathrm{CNOT} \cdot (Z(\theta/2) \otimes I)$$
     acts on $|a, b\rangle$ with phase $\exp\!\bigl(i \frac{\theta}{2}(a + b - (a \oplus b))\bigr) = e^{i \theta a b}$. Thus $\mathrm{CZ}(\theta)$ has depth $5$, size $7$, and uses only $Z(\pm\theta/2)$ and $\mathrm{CNOT}$.
  2. *Three-qubit Toffoli gate $\mathrm{CCX}$:* Exact implementation over $\{H, S, T, T^\dagger, \mathrm{CNOT}\}$ of constant depth ($\le 12$) and constant size ($\le 25$).
  3. *Unbounded Parity gate $\mathrm{PA}_\ell$ ($\ell \ge 1$):* Mapping $|x_1, \dots, x_\ell\rangle |z\rangle \mapsto |x_1, \dots, x_\ell\rangle |z \oplus \bigoplus_{j=1}^\ell x_j\rangle$. For $\ell = 1$, $\mathrm{PA}_1 = \mathrm{CNOT}$ (depth $1$, size $2$). For $\ell \ge 2$,
     $$\mathrm{PA}_\ell = H^{\otimes (\ell+1)} \, \mathrm{FO}_\ell \, H^{\otimes (\ell+1)}$$
     (with $z$ as the control qubit of $\mathrm{FO}_\ell$), which has depth $3$ and size $3(\ell + 1)$.
- **Uniformity:** A circuit family $\{C_n\}_{n \ge 1}$ is *log-space uniform* if a deterministic Turing machine, given $1^n$, outputs the description of $C_n$ (with each rotation $Z(\pm\pi/2^r)$ specified by the integer $\pm r$) using $O(\log n)$ work-tape space.
- **Clean unitary approximation:** A circuit $C_n$ on $n + 1 + A_n$ qubits (input register $X$ of $n$ qubits, output qubit $Y$, ancilla register $A$ of $A_n$ qubits initialized to $|0^{A_n}\rangle$) approximates $U_{\mathrm{OR}_n}$ cleanly to error $\varepsilon$ if for every unit state $|\Psi\rangle_{XYE}$ (joint with an arbitrary reference system $E$),
  $$\bigl\| (C_n \otimes I_E)(|\Psi\rangle_{XYE} \otimes |0^{A_n}\rangle_A) - ((U_{\mathrm{OR}_n} \otimes I_E)|\Psi\rangle_{XYE}) \otimes |0^{A_n}\rangle_A \bigr\|_2 \le \varepsilon.$$
  (Note that constant-error $\varepsilon = \Omega(1)$ is already trivial in depth $O(1)$ and size $O(n)$ via $O(\log(1/\varepsilon))$ parallel random inner products $r^{(j)} \cdot x$; the open problem concerns inverse-polynomial error $1/n$ and smaller, matching Høyer–Špalek Def. 2.4 & Thm. 6.3.)

---

## 2. Self-Contained Exact Clean $\mathrm{OR}_M$ in Size $O(M \log \log M)$

We first record the exact clean $\mathrm{OR}_M$ primitive of size $O(M \log \log M)$ (Takahashi–Tani `arXiv:1112.6063v2`, Theorem 1 and §3.2) in self-contained form with explicit clean ancilla restoration.

### Lemma 2.1 (Exact clean $\mathrm{OR}_m$ in depth $O(1)$ and size $O(m \log m)$)
There is a log-space uniform family of constant-depth, $O(m \log m)$-size circuits over $\{H, X, \mathrm{CNOT}, \mathrm{FO}, Z(\pm\pi/2^r)\}$ (with $r \le \lceil\log_2(m+1)\rceil$) implementing $U_{\mathrm{OR}_m} : |x\rangle |z\rangle |0^{a_m}\rangle \mapsto |x\rangle |z \oplus \mathrm{OR}_m(x)\rangle |0^{a_m}\rangle$ **exact**ly (error $0$) for every $m \ge 1$.

*Proof.* For $m = 1$, a single $\mathrm{CNOT}$ suffices. For $m \ge 2$, let $r = \lceil \log_2(m+1) \rceil \ge 2$.

1. **Høyer–Špalek exact reduction ($m \to r$):** Fan out each input qubit $x_j$ ($j \in [m]$) to $r$ copies (depth $1$, size $m r$). In parallel for each $k \in \{0, 1, \dots, r-1\}$, prepare an ancilla in $|+\rangle = H|0\rangle$, fan it out to $m$ qubits (size $m$), apply $\mathrm{CZ}(\pi/2^k)$ between the $k$-th copy of $x_j$ and the $j$-th copy of the target for $j \in [m]$ in parallel (depth $5$, size $7m$), un-fanout (size $m$), and apply $H$ (size $1$). Uncopy the $r$ copies of $x_j$ (depth $1$, size $mr$). This maps $|x\rangle |0^r\rangle |0^{\mathrm{anc}}\rangle \mapsto |x\rangle |\Psi(x)\rangle |0^{\mathrm{anc}}\rangle$, where
   $$|\Psi(x)\rangle = \bigotimes_{k=0}^{r-1} H \left(\frac{|0\rangle + e^{i \pi |x| / 2^k}|1\rangle}{\sqrt{2}}\right).$$
   If $|x| = 0$, then $|\Psi(0^m)\rangle = |0^r\rangle$. If $1 \le |x| \le m < 2^r$, writing $|x| = 2^a (2b + 1)$ with $0 \le a \le r - 1$ and $b \ge 0$ gives $e^{i \pi |x| / 2^a} = -1$, so the $a$-th tensor factor of $|\Psi(x)\rangle$ is $H|-\rangle = |1\rangle$, and hence $|\Psi(x)\rangle$ is a superposition exclusively over basis states $|u\rangle \in \{0, 1\}^r \setminus \{0^r\}$. Total depth is $O(1)$ and size is $O(m r) = O(m \log m)$.

2. **Exact clean $\mathrm{OR}_r$ on $r$ qubits (Takahashi–Tani Lemma 1–2):**
   First, for every $u \in \{0, 1\}^r$,
   $$\sum_{a \in \{0,1\}^r \setminus \{0^r\}} \mathrm{PA}_r^a(u) = 2^{r-1} \mathrm{OR}_r(u),$$
   where $\mathrm{PA}_r^a(u) = \bigoplus_{j=1}^r a_j u_j$: indeed, if $u = 0^r$ every term is $0$, while if $u \ne 0^r$ the linear functional $a \mapsto a \cdot u \pmod 2$ is surjective onto $\mathbb{F}_2$, so exactly half of the $2^r$ vectors $a \in \mathbb{F}_2^r$ (all of which are nonzero) yield $1$.
   Given a basis state $|u\rangle \in \{0, 1\}^r$:
   - Fan out each $u_j$ to $2^{r-1}$ copies (depth $1$, size $r 2^{r-1}$).
   - For all $a \in \{0, 1\}^r \setminus \{0^r\}$ with $|a| \ge 2$, compute $|\mathrm{PA}_r^a(u)\rangle$ in parallel using disjoint parity gates $\mathrm{PA}_{|a|}$ (depth $3$, total size $\le 3 \sum_a (|a| + 1) = O(r 2^r)$).
   - Prepare the $(2^r - 1)$-qubit cat state $\frac{1}{\sqrt{2}}(|0^{2^r-1}\rangle + |1^{2^r-1}\rangle)$ using one $H$ and one $\mathrm{FO}_{2^r-2}$ (depth $2$, size $2^r$).
   - Apply $\mathrm{CZ}(\pi / 2^{r-1})$ in parallel between each of the $2^r - 1$ parity qubits $|\mathrm{PA}_r^a(u)\rangle$ and the $a$-th cat qubit (depth $5$, size $7(2^r - 1)$), turning the cat state into $\frac{1}{\sqrt{2}}(|0^{2^r-1}\rangle + (-1)^{\mathrm{OR}_r(u)} |1^{2^r-1}\rangle)$.
   - Apply $\mathrm{FO}_{2^r-2}$ and $H$ to the first cat qubit, yielding $|\mathrm{OR}_r(u)\rangle |0^{2^r-2}\rangle$ on the cat register.
   - Apply a single $\mathrm{CNOT}$ from this flag qubit to the target qubit $|z\rangle$ (giving $|z \oplus \mathrm{OR}_r(u)\rangle$), and reverse the previous five substeps to cleanly restore all ancillas (including parity and fanout copies) to $|0\rangle$.
   Because $2^r \le 2m$, the depth is $O(1)$ and the size is $O(r 2^r) = O(m \log m)$.

3. **Composition and clean uncomputation:** Applying Step 2 to $|\Psi(x)\rangle |z\rangle$, by linearity over basis states $|u\rangle$ in the support of $|\Psi(x)\rangle$ (all of which satisfy $\mathrm{OR}_r(u) = \mathrm{OR}_m(x)$), the target becomes $|z \oplus \mathrm{OR}_m(x)\rangle$ unentangled from $|\Psi(x)\rangle$. Applying the inverse of Step 1 cleanly restores $|0^r\rangle$ and all ancillas. Every index $a \in \{0, 1\}^r$ occupies $r \le \lceil\log_2(m+1)\rceil$ bits, so the construction is log-space uniform. $\square$

### Lemma 2.2 (Block-iterated exact clean $\mathrm{OR}_M$ in size $O(M \log^{(k)} M)$)
For every fixed integer $k \ge 1$, there is a log-space uniform family of exact clean circuits for $U_{\mathrm{OR}_M}$ of depth $O(k)$ and size $O_k(M \log^{(k)} M)$ (with convention $\log^{(1)} M = \max(2, \log_2 M)$ and $\log^{(j+1)} M = \max(2, \log_2 \log^{(j)} M)$).

*Proof.* By induction on $k$. The base case $k = 1$ is Lemma 2.1. For $k \ge 2$ and $M$ large enough that $b' := \lceil \log^{(k-1)} M \rceil \ge 2$, partition $[M]$ into $K := \lceil M / b' \rceil \le 2M / \log^{(k-1)} M$ contiguous blocks of sizes $s_1, \dots, s_K \in [1, b']$. In parallel on each block $i \in [K]$, apply the $k = 1$ circuit of Lemma 2.1 into an ancilla $v_i$ (depth $O(1)$, total size $\sum_{i=1}^K O(s_i \log_2(s_i + 1)) = O(M \log_2 b') = O(M \log^{(k)} M)$). Then apply the $(k-1)$-level induction circuit to $(v_1, \dots, v_K)$ into the output qubit $|z\rangle$ (depth $O(k-1)$, size $O_{k-1}(K \log^{(k-1)} K) = O_{k-1}(M)$). Finally, run the block layer backwards to uncompute $v_1, \dots, v_K$ cleanly. Total depth is $O(k)$, total size is $O_k(M \log^{(k)} M)$, and log-space uniformity is preserved. $\square$

---

## 3. Self-Contained Explicit Spectral Expander & Log-Space Unbalanced Unique-Neighbor Graph

We construct, in $O(\log n)$ space, a bipartite graph $G = (L(G), R(G), E(G))$ with $|L(G)| = N \in [n, 2n)$, **constant left degree $D = 12$**, right vertex set size $|R(G)| \le N / \lceil \log_2 \log_2 n \rceil$, and unique-neighbor expansion for all nonempty subsets of size up to $\Omega(n / (\log \log n)^3)$.

### Lemma 3.1 (Self-contained spectral gap of the Margulis–Gabber–Galil graph $\mathrm{MGG}_m$)
For any integer $m \ge 2$, let $\mathrm{MGG}_m$ be the $8$-regular undirected multigraph on vertex set $V_m = \mathbb{Z}_m^2$ generated by the four bijections
$$T_1(x,y) = (x+2y, y), \quad T_2(x,y) = (x+2y+1, y), \quad T_3(x,y) = (x, y+2x), \quad T_4(x,y) = (x, y+2x+1)$$
(all coordinates modulo $m$) together with their inverses $T_1^{-1}, T_2^{-1}, T_3^{-1}, T_4^{-1}$. Let $W_m$ be its normalized adjacency matrix, $(W_m f)(u) = \frac{1}{8} \sum_{j=1}^4 (f(T_j u) + f(T_j^{-1} u))$. Then every eigenvalue $\lambda$ of $W_m$ on $\mathbf{1}^\perp = \{ f \in \mathbb{C}^{V_m} : \sum_u f(u) = 0 \}$ satisfies
$$|\lambda| \le \lambda_0 := \frac{\sqrt{11 + 2\sqrt{2}}}{4} < 0.93.$$

*Proof.* Let $f \in \mathbf{1}^\perp$ with $\|f\|_2 = 1$, and define its unitary 2D discrete Fourier transform $\widehat{f}(a, b) = \frac{1}{m} \sum_{x, y \in \mathbb{Z}_m} f(x, y) \omega^{-(ax + by)}$ where $\omega = e^{2\pi i / m}$. Then $\widehat{f}(0,0) = 0$ and $\sum_{(a,b)\ne(0,0)} |\widehat{f}(a,b)|^2 = 1$. Changing variables in the sum shows that $\widehat{f \circ T_1^{\pm 1}}(a,b) = \widehat{f}(a, b \mp 2a)$, $\widehat{f \circ T_2^{\pm 1}}(a,b) = \omega^{\pm a}\widehat{f}(a, b \mp 2a)$, $\widehat{f \circ T_3^{\pm 1}}(a,b) = \widehat{f}(a \mp 2b, b)$, and $\widehat{f \circ T_4^{\pm 1}}(a,b) = \omega^{\pm b}\widehat{f}(a \mp 2b, b)$. By Plancherel's identity,
$$\langle f, W_m f \rangle = \frac{1}{8} \sum_{(a,b)\ne(0,0)} \overline{\widehat{f}(a,b)} \Bigl[ (1+\omega^a)\widehat{f}(a, b-2a) + (1+\omega^{-a})\widehat{f}(a, b+2a) + (1+\omega^b)\widehat{f}(a-2b, b) + (1+\omega^{-b})\widehat{f}(a+2b, b) \Bigr].$$
Setting $g(a,b) := |\widehat{f}(a,b)|$, observing $|1 + \omega^{\pm a}| = 2|\cos(\pi a / m)|$, and reindexing $(a, b-2a) \mapsto (a, b)$ on the first and third terms gives
$$|\langle f, W_m f \rangle| \le \frac{1}{2} \sum_{(a,b)\ne(0,0)} \left|\cos\!\left(\frac{\pi a}{m}\right)\right| g(a,b) g(a, b+2a) + \frac{1}{2} \sum_{(a,b)\ne(0,0)} \left|\cos\!\left(\frac{\pi b}{m}\right)\right| g(a,b) g(a+2b, b).$$

For $z \in \mathbb{R}/\mathbb{Z}$, write $\|z\| := \min_{k \in \mathbb{Z}} |z - k| \in [0, 1/2]$, and define the potential $\phi(x, y) := \|x\| + \|y\|$ on $(\mathbb{R}/\mathbb{Z})^2$. For any two points $u, v \in (\mathbb{R}/\mathbb{Z})^2$, set
$$\rho(u, v) := \begin{cases} 1/\sqrt{2} & \text{if } \phi(v) > \phi(u), \\ \sqrt{2} & \text{if } \phi(v) < \phi(u), \\ 1 & \text{if } \phi(v) = \phi(u), \end{cases}$$
so that $\rho(v, u) = 1/\rho(u, v)$. Applying AM–GM $g(u) g(v) \le \frac{1}{2}\bigl(\rho(u,v) g(u)^2 + \rho(v,u) g(v)^2\bigr)$ to every pair in both sums and collecting coefficients of $g(a,b)^2$ yields $|\langle f, W_m f \rangle| \le \sum_{(a,b)\ne(0,0)} C(a/m, b/m)\, g(a,b)^2$, where for $(x, y) \in (\mathbb{R}/\mathbb{Z})^2 \setminus \{(0,0)\}$,
$$C(x, y) := \frac{1}{4}|\cos(\pi x)|\, s_x(x,y) + \frac{1}{4}|\cos(\pi y)|\, s_y(x,y),$$
with $s_x(x,y) := \rho((x,y),(x,y+2x)) + \rho((x,y),(x,y-2x))$ and $s_y(x,y) := \rho((x,y),(x+2y,y)) + \rho((x,y),(x-2y,y))$. Note that $\phi(x, y \pm 2x) \gtrless \phi(x,y) \iff \|y \pm 2x\| \gtrless \|y\|$, and analogously for $s_y$.

By symmetry under $(x, y) \mapsto (y, x)$, $x \mapsto -x$, and $y \mapsto -y$, assume without loss of generality that $0 \le x \le y \le \frac{1}{2}$ with $y > 0$. First note that $x \le 2y - x \le 1 - x$ (since $x \le y \le \frac{1}{2}$), so $\|x - 2y\| = \min(2y - x, 1 - (2y - x)) \ge x$ **always**; thus $\rho((x,y),(x-2y,y)) \le 1$ everywhere in this sector. We check two exhaustive cases:

- **Case 1: $x + y < \frac{1}{2}$.**
  Then $x < x + 2y < 1 - x$, so $\|x + 2y\| > x$ (weight $1/\sqrt{2}$). Likewise $y \le y + 2x < 1 - y$ (strict if $x > 0$), so $\|y + 2x\| \ge y$ (weight $1/\sqrt{2}$ if $x > 0$, weight $1$ if $x = 0$). Also $-y \le y - 2x \le y$, so $\|y - 2x\| \le y$. Using $|\cos(\cdot)| \le 1$:
  - If $0 < x < y$: we have $x < 2y - x < 1 - x$ (so $\|x - 2y\| > x$, weight $1/\sqrt{2}$), hence $s_y = \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} = \sqrt{2}$ and $s_x \le \frac{1}{\sqrt{2}} + \sqrt{2} = \frac{3}{\sqrt{2}}$, giving $C(x,y) \le \frac{1}{4}(\frac{3}{\sqrt{2}} + \sqrt{2}) = \frac{5\sqrt{2}}{8} < 0.884 < \lambda_0$.
  - If $x = 0 < y < \frac{1}{2}$: $\|y \pm 2x\| = y$ gives $s_x = 2$, while $0 < 2y < 1$ gives $\|x \pm 2y\| = \|2y\| > 0 = x$, so $s_y = \sqrt{2}$, yielding $C(0, y) \le \frac{2 + \sqrt{2}}{4} < 0.854 < \lambda_0$.
  - If $0 < x = y < \frac{1}{4}$: $\|y - 2x\| = x = y$ and $\|x - 2y\| = x$ both give weight $1$, while $x < 3x < 1 - x$ gives $\|y + 2x\| = \|x + 2y\| = \|3x\| > x$ (weight $1/\sqrt{2}$), so $C(x, x) \le \frac{2 + \sqrt{2}}{4} < 0.854 < \lambda_0$.

- **Case 2: $x + y \ge \frac{1}{2}$.**
  Always $s_x \le \sqrt{2} + \sqrt{2} = 2\sqrt{2}$, and since $\rho((x,y),(x-2y,y)) \le 1$, we have $s_y \le 1 + \sqrt{2}$. Because $0 \le \frac{1}{2} - x \le y \le \frac{1}{2}$ and $\cos$ is decreasing on $[0, \pi/2]$, we have $\cos(\pi y) \le \cos(\frac{\pi}{2} - \pi x) = \sin(\pi x)$. By Cauchy–Schwarz,
  $$C(x, y) \le \frac{2\sqrt{2}}{4} \cos(\pi x) + \frac{1 + \sqrt{2}}{4} \sin(\pi x) \le \frac{\sqrt{(2\sqrt{2})^2 + (1 + \sqrt{2})^2}}{4} = \frac{\sqrt{11 + 2\sqrt{2}}}{4} = \lambda_0 < 0.93.$$

Since $W_m$ is real symmetric, $\max_{f \in \mathbf{1}^\perp, \|f\|_2 = 1} |\langle f, W_m f \rangle| = \max_{i \ge 2} |\lambda_i(W_m)| \le \lambda_0 < 0.93$. $\square$

### Lemma 3.2 (Bipartite double cover $B_{m, t}$ and Expander Mixing Lemma)
For integers $m \ge 2$ and $t \ge 1$, set $D_0 := 8^t$. Define the $D_0$-regular bipartite multigraph $B_{m, t} = (V_0 \sqcup V_1, E)$ with $V_0 = \mathbb{Z}_m^2 \times \{0\}$, $V_1 = \mathbb{Z}_m^2 \times \{1\}$, and edges $E = \mathbb{Z}_m^2 \times [8]^t$, where each $e = (u, w)$ (for $u \in \mathbb{Z}_m^2$ and walk $w = (w_1, \dots, w_t) \in [8]^t$) connects $(u, 0) \in V_0$ to $(v, 1) \in V_1$ with $v = \tau_{w_t} \cdots \tau_{w_1}(u)$ (where $\tau_1, \dots, \tau_8$ enumerate $T_1^{\pm 1}, \dots, T_4^{\pm 1}$). Then:
1. $B_{m, t}$ has $|E| = D_0 m^2$ edges, zero self-loops, and every vertex in $V_0 \sqcup V_1$ has degree exactly $D_0$, with incident edges bijectively indexed by $w \in [8]^t$.
2. For all subsets $A \subseteq V_0$ and $B' \subseteq V_1$, the number of edges $e(A, B')$ between $A$ and $B'$ satisfies
   $$e(A, B') \le \frac{D_0}{m^2} |A| |B'| + \lambda_0^t D_0 \sqrt{|A| |B'|}.$$

*Proof.* (1) At $(u, 0) \in V_0$, incident edges are $\{(u, w) : w \in [8]^t\}$. At $(v, 1) \in V_1$, since each $\tau_j$ is a bijection on $\mathbb{Z}_m^2$, for each $w \in [8]^t$ there is a unique $u = \tau_{w_1}^{-1} \cdots \tau_{w_t}^{-1}(v)$ with $(u, w)$ incident to $(v, 1)$. (2) The biadjacency matrix of $B_{m, t}$ is $D_0 W_m^t$. Decomposing $\mathbf{1}_A = \frac{|A|}{m^2}\mathbf{1} + a_\perp$ and $\mathbf{1}_{B'} = \frac{|B'|}{m^2}\mathbf{1} + b_\perp$ with $a_\perp, b_\perp \perp \mathbf{1}$ gives $\|a_\perp\|_2 \le \sqrt{|A|}$ and $\|b_\perp\|_2 \le \sqrt{|B'|}$. Since $W_m^t \mathbf{1} = \mathbf{1}$ and $\|W_m^t|_{\mathbf{1}^\perp}\|_{\mathrm{op}} \le \lambda_0^t$ by Lemma 3.1,
$$e(A, B') = \mathbf{1}_A^T (D_0 W_m^t) \mathbf{1}_{B'} = \frac{D_0}{m^2} |A| |B'| + D_0 a_\perp^T W_m^t b_\perp \le \frac{D_0}{m^2} |A| |B'| + \lambda_0^t D_0 \sqrt{|A| |B'|}. \quad \square$$

### Lemma 3.3 (Small unique-neighbor gadget $G_0$)
Let $\beta_0 \ge 2$, $\mu_0 := \frac{1}{200 \beta_0^{3/2}}$, and let $D_0 \ge 1$ satisfy $D_0 \ge 400 \beta_0^{3/2}$. Set $R_0 := \lfloor D_0 / \beta_0 \rfloor$ and $s_0 := \lfloor \mu_0 D_0 \rfloor$. Then there exists a bipartite graph $G_0 = ([D_0], [R_0], E_0)$ of left degree $d_0 = 6$ such that every nonempty subset $S \subseteq [D_0]$ with $1 \le |S| \le s_0$ has at least one unique neighbor in $[R_0]$ (a vertex $r \in [R_0]$ with $|\{u \in S : (u, r) \in E_0\}| = 1$).

*Proof.* Since $D_0 \ge 400 \beta_0^{3/2} \ge 2\beta_0$, we have $R_0 \ge \frac{D_0}{2\beta_0} \ge 12$, $s_0 \ge 2$, and $3 s_0 \le \frac{3 D_0}{200 \beta_0^{3/2}} < \frac{D_0}{2\beta_0} \le R_0$. Choose a random map $N : [D_0] \to \binom{[R_0]}{6}$ uniformly and independently for each $u \in [D_0]$. Every singleton $S = \{u\}$ automatically has $6$ unique neighbors. If a set $S \subseteq [D_0]$ of size $s \in \{2, \dots, s_0\}$ has no unique neighbor, then every $r \in N(S)$ is hit at least twice by the $6s$ edges leaving $S$, so $|N(S)| \le 3s$, and hence $N(u) \subseteq U$ for all $u \in S$ for some subset $U \subseteq [R_0]$ of size $3s$. For fixed $S, U$, since $6 \le 3s \le R_0$ implies $\frac{3s - i}{R_0 - i} \le \frac{3s}{R_0}$ for $0 \le i \le 5$,
$$\Pr[\forall u \in S,\; N(u) \subseteq U] = \left(\frac{\binom{3s}{6}}{\binom{R_0}{6}}\right)^s \le \left(\frac{3s}{R_0}\right)^{6s}.$$
By a union bound and $\binom{a}{b} \le (ea/b)^b$, the failure probability is at most
$$\sum_{s=2}^{s_0} \binom{D_0}{s} \binom{R_0}{3s} \left(\frac{3s}{R_0}\right)^{6s} \le \sum_{s=2}^{s_0} \left(\frac{e D_0}{s}\right)^s \left(\frac{e R_0}{3s}\right)^{3s} \left(\frac{3s}{R_0}\right)^{6s} = \sum_{s=2}^{s_0} \left(\frac{27 e^4 D_0 s^2}{R_0^3}\right)^s.$$
For every $s \le s_0 \le \mu_0 D_0$, using $R_0 \ge D_0 / (2\beta_0)$,
$$\frac{27 e^4 D_0 s^2}{R_0^3} \le 216 e^4 \beta_0^3 \mu_0^2 = \frac{216 e^4}{40000} < \frac{1}{3},$$
since $e^4 < 54.6$ and $216 \times 54.6 < 11800 < 40000/3$. Thus the failure probability is $< \sum_{s=2}^\infty 3^{-s} = \frac{1}{6} < 1$, so a valid $G_0$ exists. $\square$

### Lemma 3.4 (Log-space uniform constant-degree unbalanced unique-neighbor expander $G_n$)
There exists an absolute constant $n_0 \in \mathbb{N}$ such that for every integer $n \ge n_0$, there is a bipartite graph $G_n = ([n], [M_2], E_n)$ computable in $O(\log n)$ space (given $1^n$, its full adjacency/incidence list is generated in $O(\log n)$ work-tape space) satisfying:
1. Every left vertex $j \in [n]$ has degree **exactly $12$**;
2. The number of right vertices satisfies $M_2 \le \frac{2n}{\lceil \log_2 \log_2 n \rceil}$;
3. Every nonempty subset $S \subseteq [n]$ of size
   $$1 \le |S| \le T_n := \left\lfloor \frac{n}{640000 \lceil \log_2 \log_2 n \rceil^3} \right\rfloor$$
   has at least one unique neighbor in $[M_2]$. Consequently, if $H_n \in \mathbb{F}_2^{M_2 \times n}$ is the biadjacency matrix of $G_n$ (each column of Hamming weight $12$), then $H_n x \ne 0^{M_2} \pmod 2$ for every $x \in \{0, 1\}^n$ with $1 \le |x| \le T_n$.

*Proof.* Set $b := \lceil \log_2 \log_2 n \rceil$ (with $n_0 \ge 2^{16}$ so $b \ge 4$), $\beta_0 := 2 b \ge 8$, and $\mu_0 := \frac{1}{200 \beta_0^{3/2}}$. Let $t \ge 1$ be the smallest integer satisfying the integer inequality
$$160000 \, \beta_0^3 \cdot 93^{2t} \le 100^{2t},$$
which is equivalent to $0.93^t \le \frac{1}{400 \beta_0^{3/2}} = \frac{\mu_0}{2}$ (hence $\lambda_0^t < 0.93^t \le \frac{\mu_0}{2}$). Put $D_0 := 8^t$. Since $\log_2(1/0.93) > 1/10$, we have $t \le 10 \log_2(2/\mu_0) + 1$ and hence
$$D_0 = 8^t \le 8 \left(\frac{2}{\mu_0}\right)^{30} = 8 \bigl(400 (2b)^{3/2}\bigr)^{30} = O\bigl((\log \log n)^{45}\bigr).$$
Also $D_0 = 8^t > (100/93)^t \ge 2/\mu_0 = 400 \beta_0^{3/2}$, so Lemma 3.3 applies with $R_0 := \lfloor D_0 / \beta_0 \rfloor$ and $s_0 := \lfloor \mu_0 D_0 \rfloor$ (equivalently, the largest integer with $40000 \beta_0^3 s_0^2 \le D_0^2$). Let $G_0 = ([D_0], [R_0], E_0)$ be the lexicographically first valid gadget of Lemma 3.3.

Choose $m := \lceil \sqrt{n / D_0} \rceil$ (the smallest integer with $D_0 m^2 \ge n$) and $N := D_0 m^2$. For $n \ge 10 D_0$ (which holds for $n \ge n_0$ since $D_0 = o(\log n)$), we have $m \ge 4$ and $n \le N = D_0 m^2 < D_0(\sqrt{n/D_0} + 1)^2 < 2n$. Let $B_{m, t} = (V_0 \sqcup V_1, E(B_{m,t}))$ be the $D_0$-regular bipartite double cover of Lemma 3.2, with $|E(B_{m,t})| = N$.

Define the routed product $G = (L(G), R(G), E(G))$ by:
- $L(G) := E(B_{m,t}) = \mathbb{Z}_m^2 \times [8]^t$ (of size $N$, ordered lexicographically),
- $R(G) := (V_0 \sqcup V_1) \times [R_0]$ (of size $M_2 := 2 m^2 R_0$),
- Identifying $[8]^t$ with $[D_0]$, connect each edge $e = (u, w) \in L(G)$ (whose endpoints in $B_{m,t}$ are $(u, 0) \in V_0$ and $(v, 1) \in V_1$ with $v = \tau_{w_t}\cdots\tau_{w_1}(u)$) to the $6$ vertices $\{((u, 0), r) : r \in N_{G_0}(w)\}$ and the $6$ vertices $\{((v, 1), r) : r \in N_{G_0}(w)\}$.

Finally, define $G_n$ by restricting the left vertex set $L(G)$ to its first $n$ vertices (dropping the last $N - n$ left vertices). We verify all four properties:
1. **Left degree:** For every $e = (u, w)$, the sets $\{(u, 0)\} \times [R_0]$ and $\{(v, 1)\} \times [R_0]$ are disjoint and $|N_{G_0}(w)| = 6$, so $\deg_{G_n}(e) = 12$.
2. **Right size:** $M_2 = 2 m^2 R_0 \le 2 m^2 (D_0 / \beta_0) = \frac{2}{\beta_0} N = \frac{N}{b} < \frac{2n}{\lceil \log_2 \log_2 n \rceil}$.
3. **Unique-neighbor expansion:** Let $S \subseteq [n] \subseteq L(G)$ be nonempty with $|S| \le T_n$. Note that $T_n = \left\lfloor \frac{n}{640000 b^3} \right\rfloor = \left\lfloor \frac{n}{80000 \beta_0^3} \right\rfloor = \left\lfloor \frac{\mu_0^2}{2} n \right\rfloor \le \frac{\mu_0^2}{2} N$.
   - If some vertex $z \in V_0 \sqcup V_1$ is incident to $d_S(z)$ edges of $S$ with $1 \le d_S(z) \le s_0$, then the port labels $W_z \subseteq [D_0]$ of those $d_S(z)$ edges form a nonempty subset of size $\le s_0$ (by Lemma 3.2(1), distinct edges incident to $z$ have distinct port labels $w \in [8]^t$). By Lemma 3.3, $W_z$ has a unique neighbor $r^* \in [R_0]$ in $G_0$. Since $(z, r^*) \in R(G)$ receives edges exclusively from edges of $B_{m,t}$ incident to $z$, the vertex $(z, r^*)$ is a unique neighbor of $S$ in $G_n$.
   - Otherwise, every $z \in V_0 \sqcup V_1$ incident to at least one edge of $S$ satisfies $d_S(z) \ge s_0 + 1 > \mu_0 D_0$. Let $A := \{ z \in V_0 : d_S(z) > \mu_0 D_0 \}$ and $B' := \{ z \in V_1 : d_S(z) > \mu_0 D_0 \}$. Every edge of $S$ runs between $A$ and $B'$, so $|S| \le e_{B_{m,t}}(A, B')$, while $|A| \cdot \mu_0 D_0 < |S|$ and $|B'| \cdot \mu_0 D_0 < |S|$. By Lemma 3.2(2),
     $$|S| \le e_{B_{m,t}}(A, B') \le \frac{D_0}{m^2} |A||B'| + \lambda_0^t D_0 \sqrt{|A||B'|} < \frac{D_0}{m^2} \frac{|S|^2}{\mu_0^2 D_0^2} + \lambda_0^t D_0 \frac{|S|}{\mu_0 D_0} = \frac{|S|}{\mu_0} \left( \frac{|S|}{\mu_0 N} + \lambda_0^t \right).$$
     Dividing by $|S| > 0$ yields $\frac{|S|}{\mu_0 N} + \lambda_0^t > \mu_0$. However, $\frac{|S|}{\mu_0 N} \le \frac{\mu_0}{2}$ and $\lambda_0^t \le \frac{\mu_0}{2}$, a contradiction.
   If $x \in \{0, 1\}^n$ has $1 \le |x| \le T_n$, then $S = \mathrm{supp}(x)$ has a unique neighbor $v \in [M_2]$, so $(H_n x)_v = 1 \pmod 2$ and hence $H_n x \ne 0^{M_2}$.
4. **Log-space uniformity:** A candidate gadget $G_0 : [D_0] \to \binom{[R_0]}{6}$ occupies $6 D_0 \lceil \log_2 R_0 \rceil = O((\log\log n)^{45} \log^{(3)} n) = o(\log n)$ bits; testing all subsets $S \subseteq [D_0]$ of size $\le s_0$ takes an additional $D_0 + O(\log D_0) = o(\log n)$ bits of work space. Thus the lexicographically first valid $G_0$ is found in $o(\log n)$ space for all $n \ge n_0$. Given $G_0$, computing $v = \tau_{w_t}\cdots\tau_{w_1}(u)$ or $u = \tau_{w_1}^{-1}\cdots\tau_{w_t}^{-1}(v)$ mod $m$ operates in-place on two $\lceil\log_2 m\rceil$-bit integers plus a $3t$-bit walk index, taking $O(\log n)$ space. Therefore, both the $12$ right neighbors of any $e \in [n]$ and the exact list of left neighbors of any right vertex $(z, r) \in R(G)$ are generated in $O(\log n)$ space. $\square$

---

## 4. Main Theorem: Constant-Depth Linear-Size Clean Unitary $\mathrm{OR}_n$

### Theorem 4.1 (Affirmative Resolution of Høyer–Špalek Open Problem 2 & Takahashi–Tani Open Problem 1 [Approximate])
There exists a log-space uniform family $\{C_n\}_{n \ge 1}$ of quantum circuits over $\{H, X, S, S^\dagger, T, T^\dagger, \mathrm{CNOT}, \mathrm{FO}, Z(\pm\pi/2^r)\}$ (with $r \le \lceil \log_2(n+1) \rceil$) of **constant depth $O(1)$**, **linear size $O(n)$**, and **$A_n = O(n)$ clean ancilla qubits** such that:
1. *(Exactness on $0^n$ and sparse inputs)* For every $x \in \{0, 1\}^n$ with $|x| = 0$ or $1 \le |x| \le T_n = \Omega(n / (\log \log n)^3)$ and every $y \in \{0, 1\}$,
   $$C_n |x\rangle |y\rangle |0^{A_n}\rangle = |x\rangle |y \oplus \mathrm{OR}_n(x)\rangle |0^{A_n}\rangle.$$
2. *(Near-exponentially small clean unitary error on all quantum inputs)* For every unit state $|\Psi\rangle_{XYE}$ (on input $X$, target $Y$, and an arbitrary reference system $E$),
   $$\bigl\| (C_n \otimes I_E)(|\Psi\rangle_{XYE} \otimes |0^{A_n}\rangle) - ((U_{\mathrm{OR}_n} \otimes I_E)|\Psi\rangle_{XYE}) \otimes |0^{A_n}\rangle \bigr\|_2 \le 2^{-\Omega\!\left(\frac{n}{(\log \log n)^4}\right)}.$$
   In particular, on every computational basis input $|x\rangle |y\rangle |0^{A_n}\rangle$, measuring $Y$ outputs $y \oplus \mathrm{OR}_n(x)$ with one-sided error $0$ if $x = 0^n$ and error $\le 2^{-\Omega(n / (\log \log n)^4)}$ if $x \ne 0^n$.

*Proof.* For $n < n_0$ (the constant from Lemma 3.4), output the exact clean circuit of Lemma 2.1 on $n$ qubits (constant depth and $O(n_0 \log n_0) = O(1)$ size). Now fix $n \ge n_0$ and let $b := \lceil \log_2 \log_2 n \rceil \ge 4$.

**Subroutine $U_1$ (Branch 1 — Dense-Input Random Block Parity):**
Partition $[n]$ deterministically into $M_1 := \lceil n / b \rceil \le 2n / b$ contiguous blocks $B_1, \dots, B_{M_1}$, each of size $|B_i| \le b$. Acting on input register $X$ ($n$ qubits), randomness register $R$ ($n$ ancillas), flag qubit $b_1$, and work ancillas $\mathrm{anc}_1$:
1. Apply $H^{\otimes n}$ to $R$, creating $\frac{1}{\sqrt{2^n}} \sum_{r \in \{0,1\}^n} |r\rangle_R$ (depth $1$, size $n$).
2. Compute $w_j := r_j \land x_j$ into $n$ work ancillas using $n$ parallel $\mathrm{CCX}$ gates (depth $O(1)$, size $O(n)$).
3. For each block $i \in [M_1]$ in parallel, apply $\mathrm{PA}_{|B_i|}$ on $\{w_j : j \in B_i\}$ into work qubit $z_i$, storing $z_i = \bigoplus_{j \in B_i} r_j x_j$ (depth $\le 3$, size $\le \sum_{i=1}^{M_1} 3(|B_i| + 1) \le 6n$).
4. Uncompute $w_1, \dots, w_n$ using $n$ parallel $\mathrm{CCX}$ gates (depth $O(1)$, size $O(n)$).
5. Apply the exact clean $k = 2$ circuit of Lemma 2.2 on $(z_1, \dots, z_{M_1})$ into $b_1$ (depth $O(1)$, size $O(M_1 \log_2 \log_2 M_1) = O(n)$ since $M_1 \le 2n / \log_2 \log_2 n$).
6. Uncompute $z_1, \dots, z_{M_1}$ by repeating Steps 2–4 (depth $O(1)$, size $O(n)$).

For every $x \in \{0, 1\}^n$, $U_1$ has depth $O(1)$, size $O(n)$, restores $\mathrm{anc}_1$ exactly to $|0\rangle$, and produces
$$U_1 |x\rangle_X |0^n\rangle_R |0\rangle_{b_1} |0\rangle_{\mathrm{anc}_1} = |x\rangle_X \left(\frac{1}{\sqrt{2^n}} \sum_{r \in \{0,1\}^n} |r\rangle_R |f_1(x, r)\rangle_{b_1}\right) |0\rangle_{\mathrm{anc}_1},$$
where $f_1(x, r) := \mathrm{OR}_{M_1}\!\left(\bigoplus_{j \in B_1} r_j x_j, \dots, \bigoplus_{j \in B_{M_1}} r_j x_j\right)$. Let $S(x) := \{ r \in \{0, 1\}^n : f_1(x, r) = 1 \}$ and $\delta(x) := 1 - |S(x)|/2^n$. If $x = 0^n$, then $f_1(0^n, r) = 0$ for all $r$. If $x \ne 0^n$ has $t(x)$ blocks $B_i$ with $x|_{B_i} \ne 0$, then for a uniform random $r \in \{0, 1\}^n$, the $t(x)$ parities $\bigoplus_{j \in B_i} r_j x_j$ on nonzero blocks are independent uniform bits (since the blocks $B_i$ are pairwise disjoint), so $\delta(x) = 2^{-t(x)}$. In particular, whenever $|x| > T_n$,
$$t(x) \ge \frac{|x|}{b} > \frac{T_n}{b} = \frac{\lfloor n / (640000 b^3) \rfloor}{b} = \Omega\!\left(\frac{n}{(\log \log n)^4}\right).$$

**Subroutine $U_2$ (Branch 2 — Sparse-Input Exact Expander Check):**
Let $G_n = ([n], [M_2], E_n)$ and $H_n \in \mathbb{F}_2^{M_2 \times n}$ be the log-space uniform unique-neighbor expander of Lemma 3.4, with left degree $12$ and $M_2 \le 2n / b$. Acting on a copy register $X'$ ($n$ qubits), flag qubit $b_2$, and work ancillas $\mathrm{anc}_2$:
1. Fan out each $x'_j$ ($j \in [n]$) to $12$ copies in parallel using $n$ disjoint $\mathrm{FO}_{11}$ gates (depth $1$, size $12n$).
2. For each right vertex $v \in [M_2]$ with $\deg_{G_n}(v) \ge 1$, apply $\mathrm{PA}_{\deg_{G_n}(v)}$ to the $\deg_{G_n}(v)$ copies corresponding to the edges incident to $v$, writing $q_v := (H_n x')_v \bmod 2$ into work qubit $q_v$ (for $\deg_{G_n}(v) = 0$, leave $q_v = |0\rangle$). Because each of the $12n$ copies belongs to a unique edge $(j, v)$, all parity gates act on pairwise disjoint qubits and run in parallel (depth $\le 3$, size $\le 3(12n + M_2) = O(n)$).
3. Apply the exact clean $k = 2$ circuit of Lemma 2.2 on $(q_1, \dots, q_{M_2})$ into $b_2$ (depth $O(1)$, size $O(M_2 \log_2 \log_2 M_2) = O(n)$).
4. Reverse Steps 2 and 1 to restore $q_1, \dots, q_{M_2}$ and the fanout copies cleanly to $|0\rangle$ (depth $4$, size $O(n)$).

For every $x \in \{0, 1\}^n$, $U_2$ has depth $O(1)$, size $O(n)$, restores $\mathrm{anc}_2$ exactly to $|0\rangle$, and outputs
$$U_2 |x\rangle_{X'} |0\rangle_{b_2} |0\rangle_{\mathrm{anc}_2} = |x\rangle_{X'} |f_2(x)\rangle_{b_2} |0\rangle_{\mathrm{anc}_2},$$
where $f_2(x) := \mathrm{OR}_{M_2}(H_n x \bmod 2)$ satisfies $f_2(0^n) = 0$ and, by Lemma 3.4, $f_2(x) = 1$ for **every** $x \in \{0, 1\}^n$ with $1 \le |x| \le T_n$.

**Combined Circuit $C_n$:**
On registers $(X, Y, X', R, b_1, b_2, \mathrm{anc}_1, \mathrm{anc}_2)$ initialized to $|x\rangle_X |y\rangle_Y |0^{A_n}\rangle$:
- **Stage 1:** Copy $X$ into $X'$ via $n$ parallel $\mathrm{CNOT}$ gates (depth $1$, size $2n$).
- **Stage 2:** Apply $U_1$ on $(X, R, b_1, \mathrm{anc}_1)$ and $U_2$ on $(X', b_2, \mathrm{anc}_2)$ in parallel (depth $O(1)$, size $O(n)$).
- **Stage 3:** Compute $Y \leftarrow Y \oplus (b_1 \lor b_2)$ via $X_{b_1} X_{b_2} \cdot \mathrm{CCX}(b_1, b_2 \to Y) \cdot X_{b_1} X_{b_2} X_Y$ (depth $O(1)$, size $O(1)$). Notice Stage 3 leaves $X, X', R, b_1, b_2, \mathrm{anc}_1, \mathrm{anc}_2$ completely unmodified in the computational basis.
- **Stage 4:** Apply $U_1^\dagger$ and $U_2^\dagger$ in parallel, then uncopy $X'$ via $n$ parallel $\mathrm{CNOT}$ gates from $X$ to $X'$ (depth $O(1)$, size $O(n)$).

**Exactness & Error Analysis:**
Clearly $\mathrm{depth}(C_n) = O(1)$, $\mathrm{size}(C_n) = O(n)$, $A_n = O(n)$, and $C_n$ is log-space uniform (by Lemmas 2.2 and 3.4). Fix any computational basis state $|x\rangle_X |y\rangle_Y |0^{A_n}\rangle$:
- **Case A ($x = 0^n$):** $f_2(0^n) = 0$ and $f_1(0^n, r) = 0$ for all $r$, so $b_1 \lor b_2 = 0$ on every branch. Stage 3 acts as the identity on $Y$, and Stage 4 applies $(U_1^\dagger \otimes U_2^\dagger)(U_1 \otimes U_2) = I$ and uncopies $X'$, yielding $|0^n\rangle_X |y\rangle_Y |0^{A_n}\rangle$ with **zero error**.
- **Case B ($x \ne 0^n$ and $f_2(x) = 1$, which includes ALL $1 \le |x| \le T_n$):** Since $b_2 = |1\rangle$ deterministically, $b_1 \lor b_2 = b_1 \lor 1 = 1$ for **every** $r \in \{0, 1\}^n$ regardless of $b_1$. Thus Stage 3 applies $X_Y$ uniformly across all branches without creating any entanglement between $Y$ and $(R, b_1)$, and Stage 4 applies $(U_1^\dagger \otimes U_2^\dagger)(U_1 \otimes U_2) = I$ and uncopies $X'$, yielding $|x\rangle_X |y \oplus 1\rangle_Y |0^{A_n}\rangle$ with **zero error**.
- **Case C ($x \ne 0^n$ and $f_2(x) = 0$, hence $|x| > T_n$):** Write $|\Psi_{\mathrm{good}}(x)\rangle := \frac{1}{\sqrt{2^n}} \sum_{r \in S(x)} |r\rangle_R |1\rangle_{b_1} |0\rangle_{\mathrm{anc}_1}$ and $|\Psi_{\mathrm{bad}}(x)\rangle := \frac{1}{\sqrt{2^n}} \sum_{r \notin S(x)} |r\rangle_R |0\rangle_{b_1} |0\rangle_{\mathrm{anc}_1}$, so $\| |\Psi_{\mathrm{bad}}(x)\rangle \|_2^2 = \delta(x) = 2^{-t(x)}$. After Stage 3, since $b_2 = |0\rangle$, the state is
  $$|x\rangle_X |x\rangle_{X'} |0\rangle_{b_2} |0\rangle_{\mathrm{anc}_2} \otimes \Bigl( |y \oplus 1\rangle_Y |\Psi_{\mathrm{good}}(x)\rangle + |y\rangle_Y |\Psi_{\mathrm{bad}}(x)\rangle \Bigr)$$
  $$= |x\rangle_X |x\rangle_{X'} |0\rangle_{b_2} |0\rangle_{\mathrm{anc}_2} \otimes \Bigl( |y \oplus 1\rangle_Y \bigl(|\Psi_{\mathrm{good}}(x)\rangle + |\Psi_{\mathrm{bad}}(x)\rangle\bigr) + \bigl(|y\rangle_Y - |y \oplus 1\rangle_Y\bigr) |\Psi_{\mathrm{bad}}(x)\rangle \Bigr).$$
  Because $b_2 = |0\rangle$ and $X = |x\rangle$ are unchanged across both terms, Stage 4 cleanly uncomputes $U_2^\dagger$ and $X' \to |0^n\rangle$ on both terms, maps $|\Psi_{\mathrm{good}}(x)\rangle + |\Psi_{\mathrm{bad}}(x)\rangle \mapsto |0\rangle_{R, b_1, \mathrm{anc}_1}$, and maps $|\Psi_{\mathrm{bad}}(x)\rangle \mapsto |\eta_x\rangle_{R, b_1, \mathrm{anc}_1}$ with $\| |\eta_x\rangle \|_2^2 = \delta(x)$. Hence
  $$C_n |x\rangle_X |y\rangle_Y |0^{A_n}\rangle = |x\rangle_X |y \oplus 1\rangle_Y |0^{A_n}\rangle + |x\rangle_X (|y\rangle_Y - |y \oplus 1\rangle_Y) \otimes |\tilde{\eta}_x\rangle_A,$$
  where $\| |\tilde{\eta}_x\rangle \|_2^2 = \delta(x) = 2^{-t(x)}$. (In particular, measuring $Y$ gives the wrong outcome $y$ with probability exactly $\delta(x) \le 2^{-\Omega(n / (\log \log n)^4)}$.)

Finally, let $|\Psi\rangle_{XYE} = \sum_{x \in \{0,1\}^n} \sum_{y \in \{0,1\}} \sum_e \alpha_{x,y,e} |x\rangle_X |y\rangle_Y |e\rangle_E$ be any unit state with an arbitrary reference system $E$. Since the error vectors for distinct $(x, e)$ lie in pairwise orthogonal subspaces of $X \otimes E$,
$$\bigl\| (C_n \otimes I_E)(|\Psi\rangle_{XYE} |0^{A_n}\rangle) - ((U_{\mathrm{OR}_n} \otimes I_E)|\Psi\rangle_{XYE}) |0^{A_n}\rangle \bigr\|_2^2 = \sum_{\substack{x \ne 0^n \\ f_2(x) = 0}} \sum_e \bigl\| (\alpha_{x,0,e} - \alpha_{x,1,e})(|0\rangle - |1\rangle) \otimes |\tilde{\eta}_x\rangle \bigr\|_2^2$$
$$= \sum_{\substack{x \ne 0^n \\ f_2(x) = 0}} \sum_e 2 |\alpha_{x,0,e} - \alpha_{x,1,e}|^2 \delta(x) \le \sum_{x, e} 4 \bigl(|\alpha_{x,0,e}|^2 + |\alpha_{x,1,e}|^2\bigr) \max_{|x'| > T_n} \delta(x') = 4 \max_{|x'| > T_n} \delta(x').$$
Taking square roots yields state-vector error at most $\varepsilon_n := 2 \cdot 2^{-\frac{1}{2} \lfloor T_n / b \rfloor} = 2^{-\Omega(n / (\log \log n)^4)}$. Since tracing out ancillas $A$ is a trace-norm contraction and $\bigl\| |\phi\rangle\langle\phi| - |\psi\rangle\langle\psi| \bigr\|_1 \le 2\||\phi\rangle - |\psi\rangle\|_2$ for unit states, the induced channel diamond-norm error on $XY$ (and jointly with clean ancillas) is at most $2 \varepsilon_n = 2^{-\Omega(n / (\log \log n)^4)}$. $\square$

### Remark 4.2 (Iterated-logarithm refinement and $\mathrm{AND}_n$)
1. For any fixed integer $k \ge 2$, setting $b := \lceil \log^{(k)} n \rceil$ and using Lemma 2.2 at level $k$ in Steps 5 and 3 of $U_1$ and $U_2$ preserves log-space uniformity (since $D_0 = O((\log^{(k)} n)^{45}) = o(\log n)$), depth $O(k)$, and size $O_k(n)$, while sharpening the error bound to $2^{-\Omega(n / (\log^{(k)} n)^4)}$.
2. Conjugating all input qubits $X$ by $X^{\otimes n}$ and applying a single $X_Y$ gate on the output qubit $Y$, namely $(X^{\otimes n} \otimes X_Y) C_n (X^{\otimes n} \otimes I_Y)$, yields the identical theorem for $U_{\mathrm{AND}_n}$ (generalized Toffoli, using $\mathrm{AND}_n(x) = 1 \oplus \mathrm{OR}_n(\bar{x})$) with zero error on $1^n$ and on all inputs of Hamming weight $\ge n - T_n$.

---

## 5. Fixed-Basis Linear-Size Corollary (Non-Uniform)

### Corollary 5.1 (Constant-depth linear-size $\mathrm{OR}_n$ over the fixed finite basis $\{H, S, T, \mathrm{CNOT}, \mathrm{FO}\}$)
For every constant $c \ge 1$, there exists a non-uniform family of constant-depth, **linear-size $O(n)$** clean-ancilla quantum circuits over the fixed finite basis $\{H, S, T, \mathrm{CNOT}, \mathrm{FO}\}$ approximating $U_{\mathrm{OR}_n}$ to diamond-norm error at most $1/n^c$.

*Proof.* Replace the log-space graph $G_n$ of Lemma 3.4 with a probabilistic left-$6$-regular bipartite graph $G'_n = ([n], [M], E'_n)$ having $M := \lfloor n^{3/4} \rfloor$ right vertices and threshold $T' := \lceil n^{1/2} \rceil$. By the exact union bound in the proof of Lemma 3.3, the probability that some $S \subseteq [n]$ of size $2 \le |S| \le T'$ fails to have a unique neighbor is at most
$$\sum_{s=2}^{T'} \binom{n}{s} \binom{M}{3s} \left(\frac{3s}{M}\right)^{6s} \le \sum_{s=2}^{T'} \left(\frac{27 e^4 \, n \, s^2}{M^3}\right)^s \le \sum_{s=2}^{T'} \left(\frac{27 e^4 \, n^2}{n^{9/4} (1 - o(1))}\right)^s = O(n^{-1/2}) < 1$$
for all sufficiently large $n \ge n_1(c)$. Thus a valid left-$6$-regular graph $G'_n$ exists. In Branch 1, partition $[n]$ into $M_1 := \lceil n / \lceil n^{1/4} \rceil \rceil \le n^{3/4} + 1$ contiguous blocks of size $\le \lceil n^{1/4} \rceil$ (covering all $n$ input bits for every $n \ge 1$), so every $|x| > T' = \lceil n^{1/2} \rceil$ activates $t(x) \ge |x| / \lceil n^{1/4} \rceil = \Omega(n^{1/4})$ blocks and gives Branch-1 state-vector error $2 \cdot 2^{-t(x)/2} = 2^{-\Omega(n^{1/4})} \ll n^{-c}/4$ (diamond-norm error $\le n^{-c}/2$).

Observe that all gates in $C_n$ outside the two subroutines $\mathrm{OR}_{M_1}$ (Branch 1) and $\mathrm{OR}_M$ (Branch 2) — each called once in Stage 2 and once in Stage 4, with $M, M_1 \le n^{3/4} + 1$ — already compile directly with $O(1)$ overhead into the fixed finite basis $\{H, S, T, \mathrm{CNOT}, \mathrm{FO}\}$ via the exact identities $X = H S^2 H$, $S^\dagger = S^3$, and $T^\dagger = S^3 T$ (giving depth $O(1)$ and size $O(n)$ for Stages 1, 3, and all fan-out/parity/$\mathrm{CCX}$ layers). Each exact $\mathrm{OR}_{M'}$ circuit ($M' \in \{M, M_1\}$) of Lemma 2.1 has constant depth $D_{\mathrm{OR}} = O(1)$ and size $O(M' \log M') = O(n^{3/4} \log n)$, containing $s = O(M' \log M')$ uncontrolled single-qubit phase gates $Z(\pm\pi/2^r)$. By Folkertsma–Speelman (`arXiv:2612.02413`, Lemma 6.1 and §2 `lem:vas-bounded`, using Vasconcelos `arXiv:2609.34659`), each single-qubit gate $g$ can be replaced (up to a harmless global phase, which cancels on uncontrolled gates and in diamond norm) by a bounded-arity Clifford+$T$ module $M_g$ of depth $O(\log\log(1/\varepsilon')) = O(\log\log n)$ on $O(\log n)$ clean ancillas (restored to $|0\rangle$ up to $\varepsilon'$) with operator-norm error at most $\varepsilon' := n^{-c} / (20 s)$. Applying the ordinary-depth bound of Folkertsma–Speelman (`arXiv:2612.02413`, Theorem 1.1) independently to each module $M_g$ compiles $M_g$ **exact**ly and cleanly over $\{H, S, T, \mathrm{CNOT}, \mathrm{FO}\}$ to fixed depth $h_* \le 10^4$ and width $\mathrm{poly}(\log n) \cdot 2^{O((\log\log n)^2)} = 2^{O((\log\log n)^2)} = n^{o(1)}$. Substituting these compiled modules in place for each of the $D_{\mathrm{OR}}$ layers of $\mathrm{OR}_{M'}$ (running all modules within a layer in parallel on fresh clean ancillas) yields an implementation of $\mathrm{OR}_{M'}$ over $\{H, S, T, \mathrm{CNOT}, \mathrm{FO}\}$ of constant depth at most $D_{\mathrm{OR}} h_* = O(1)$, total width and size $O(s \cdot n^{o(1)}) = O(n^{3/4 + o(1)}) = o(n)$, and diamond-norm error at most $2 s \varepsilon' = n^{-c} / 10$. Across the four calls ($\mathrm{OR}_{M_1}, \mathrm{OR}_{M_1}^\dagger, \mathrm{OR}_M, \mathrm{OR}_M^\dagger$) in Stages 2 and 4 plus Branch 1's error, total depth is $O(1)$, total size is $O(n) + o(n) = O(n)$, and total diamond-norm error is at most $4(n^{-c}/10) + 2^{-\Omega(n^{1/4})} \le n^{-c}$ for all $n \ge n_1(c)$. For the finitely many base cases $1 \le n < n_1(c)$, compiling the exact Lemma 2.1 circuit on $n$ qubits via the same Lemma 6.1 + Theorem 1.1 pipeline yields diamond-norm error $\le n^{-c}$ in constant depth $O(1)$ and constant size $O_c(1) = O(n)$. $\square$

---

## 6. Status of the Remaining Exact Sub-Questions (Exact Item 2 & Item 3)

1. **Exact (zero-error) constant-depth linear-size $\mathrm{OR}_n$ (exact sub-case of Item 2):**
   Theorem 4.1 achieves zero error on $0^n$ and all inputs of Hamming weight $\le \Omega(n / (\log \log n)^3)$, and error $2^{-\Omega(n / (\log \log n)^4)}$ on dense inputs. Eliminating the residual $2^{-\Omega(n / (\log \log n)^4)}$ error on dense codewords $x \in \ker(H_n) \setminus \{0^n\}$ remains open. Conversely, Theorem 4.1 establishes a strong lower-bound barrier: no approximate-degree, Fourier-concentration, or Pauli-localization argument that tolerates error $2^{-\Omega(n / (\log \log n)^4)}$ can prove an $\omega(n)$ size lower bound for exact constant-depth $\mathrm{OR}_n$.
2. **Exact constant-depth polynomial-size $\mathrm{OR}_n$ over a fixed finite basis (Item 3):**
   By Folkertsma–Speelman (`arXiv:2612.02413`, Corollary 6.5), over $\{H, S, T, \mathrm{CNOT}, \mathrm{FO}\}$, exact constant-depth polynomial-size $\mathrm{OR}_n$ is equivalent to exact constant $T$-depth, polynomial-width Clifford+$T$ circuits for $\mathrm{OR}_n$, and exact fixed-depth ($h_*$) circuits already exist at quasipolynomial width $2^{O(\log^2 n)}$ (`arXiv:2612.02413`, Corollary 6.4(ii)). We also note that any single-layer linear-phase reduction over a fixed modulus $q$ (such as $q = 8$ for $T$-gates) cannot even compress $n$ bits to $o(n)$ qubits: avoiding $A x \equiv 0 \pmod q$ on $\{0, 1\}^n \setminus \{0^n\}$ requires $n < D((\mathbb{Z}/q\mathbb{Z})^m)$ (the Davenport constant of $(\mathbb{Z}/q\mathbb{Z})^m$), which for $q = p^r$ equals $m(p^r - 1) + 1$ by Olson's theorem, forcing $m = \Omega_q(n)$. Thus Item 3 (polynomial width, exact, fixed basis) remains open.

---

## 7. Independent Computational Verification

The companion pure-stdlib exact-arithmetic script `verify.py` (zero `float`, `complex`, `numpy`, `random`, `/`, `**`, or `pow()`, running cleanly under `.venv/bin/python -B -W error -u`) verifies:
- **Lemma 3.1:** Exact integer proofs of $\lambda_0^2 = (11 + 2\sqrt{2})/16 < (93/100)^2$, Case 1 inequalities, and $(100/93)^{10} > 2$; exact integer matrix-trace certificates $\mathrm{Tr}((W_m - J_m/m^2)^{32}) < (93/100)^{32}$ proving $\max_{i \ge 2} |\lambda_i(\mathrm{MGG}_m)| < 93/100$ for $m = 2, \dots, 7$; and exhaustive exact rational checks of all Case 1 and Case 2 potential inequalities on denominator $q = 48$.
- **Lemma 3.2:** Exact bijection verification for all 8 generators of $\mathrm{MGG}_m$ ($m = 2, \dots, 5$) on both sides $V_0, V_1$ of $B_{m,t}$, and exact squared Bipartite Expander Mixing Lemma verification on $B_{4,2}$ across deterministic subset pairs.
- **Lemmas 3.3 & 3.4:** Exact rational proof that $e^4 < 55$ and $216 e^4 / 40000 < 1/3$, exact verification of $\binom{3s}{6}/\binom{R_0}{6} \le (3s/R_0)^6$, and exact integer log-space parameter inequalities ($160000 \beta_0^3 \cdot 93^{2t} \le 100^{2t}$, $s_0$, $R_0$, union bound $< 1/6 < 1$) for $b \in \{4, 8, 16, 32\}$.
- **Lemmas 2.1 & 2.2:** Exact cyclotomic-ring $\mathbb{Q}(\zeta_{2^{r+1}})$ verification of the 5-gate $\mathrm{CZ}(\pi/2^k)$ identity ($k = 0, \dots, 4$), Takahashi–Tani Lemma 1 ($r = 2, \dots, 6$), and Høyer–Špalek exact OR-reduction orthogonality ($m = 2, \dots, 6$).
- **Theorem 4.1:** Exact dyadic-rational (pure integer / `Fraction`) full quantum state-vector simulation of the combined Branch 1 + Branch 2 circuit $C_n$ on concrete instances $n = 6$ ($[6, 3, 3]$ code) and $n = 8$ ($[8, 4, 4]$ extended Hamming code) across all $2^{n+1}$ computational basis states and deterministic quantum superpositions (including the sharp adversarial state $|x^*\rangle |-\rangle$ attaining exact squared error $4 \max \delta(x)$).
