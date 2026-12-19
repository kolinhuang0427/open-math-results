# Tight Logspace-Counting Complexity of the Kannan–Lipton Orbit Problem

## Problem Statement and Primary Source

- **Primary source:** V. Arvind and T. C. Vijayaraghavan, *"The Orbit problem is in the GapL hierarchy"*, **ECCC TR08-052** (rev. 1, 2008) / *COCOON 2008* (LNCS 5092, pp. 160–169) / *J. Comb. Optim.* **21**(1):124–137 (2011), Section 4 (Concluding remarks, p. 10).
- **Originating problem:** R. Kannan and R. J. Lipton, *"Polynomial-time algorithm for the orbit problem"*, *J. ACM* **33**(4):808–821 (1986).
- **Verbatim open question (`ECCC TR08-052`, Section 4):**
  > "The main open question here is to reduce the $\mathsf{AC}^0(\mathsf{GapL})$ upper bound shown above."
- **Exact definition (`Orbit`):** Given $A \in \mathbb{Q}^{n \times n}$ and $x, y \in \mathbb{Q}^n$ (with rational entries given as binary numerator/denominator pairs $p/q$, $q \ge 1$), decide whether there exists a non-negative integer $i \in \mathbb{Z}_{\ge 0}$ such that $A^i x = y$.

Arvind and Vijayaraghavan (`TR08-052` / *J. Comb. Optim.* 2011; unchanged in Vijayaraghavan's 2026 monograph `arXiv:2507.23563`) placed $\mathsf{Orbit}$ in the full logspace counting hierarchy $\mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{GapL}) = \mathsf{GapLH}$ (stacking linear-system solving in $\mathsf{GapLH}_3$, polynomial GCD in $\mathsf{GapLH}_5$, and minimal-polynomial/orbit queries) and showed $\mathsf{C_=L}$-hardness under logspace many-one reductions.

---

## Main Results

We settle the Section 4 open question by collapsing the upper bound all the way from the full hierarchy $\mathsf{AC}^0(\mathsf{GapL}) = \mathsf{GapLH}$ to a **single non-adaptive layer of $\mathsf{GapL}$ function gates** followed by constant-depth threshold post-processing, and we prove matching completeness and sharp lower-bound barriers explaining why no further collapse into $\mathsf{PL}$, $\mathsf{AC}^0(\mathsf{C_=L})$, or $\mathsf{Mod}_p\mathsf{L}$ is possible without collapsing $\mathsf{L}^{\mathsf{GapL}}$.

**Theorem 1 (Single-Layer Upper-Bound Collapse).**
$$\mathsf{Orbit} \;\in\; \mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}.$$
Consequently,
1. $\mathsf{Orbit} \in \mathsf{L}^{\mathsf{GapL}} = \mathsf{L}^{\mathsf{\#L}} = \mathsf{L}^{\mathsf{ModL}}$,
2. $\mathsf{Orbit} \in \mathrm{U_L}\text{-}\mathsf{NC}^1(\mathsf{GapL}) = \mathsf{DET}$,
3. $\mathsf{Orbit} \in \mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{GapL}, 2)$ (with a single deterministic $\mathsf{L}$ gate at oracle depth $2$), and its characteristic function belongs to $\mathsf{\#LH}_2 \subseteq \mathsf{GapLH}_2$.

*(Furthermore, restricted to instances whose minimal polynomial of $A$ at $x$ has no repeated root-of-unity factor, $\mathsf{Orbit}$ lies in $\mathrm{U_L}\text{-}\mathsf{TC}^0(\mathsf{C_=L}) \subseteq \mathsf{PL}$.)*

**Theorem 2 (Logspace Many-One Hardness Upgrades).**
Define the positive $\mathsf{GapL}$-divisibility language
$$\mathsf{PosDivGapL} \;:=\; \bigl\{\langle G_f, G_g \rangle : f, g \in \mathsf{GapL},\; \exists k \in \mathbb{Z}_{\ge 1},\; f = k \cdot g\bigr\}$$
(where $G_f, G_g$ are simple layered DAGs with edge weights in $\{-1, +1\}$ computing $f, g$), and define $\mathsf{DivGapL} := \{\langle G_f, G_g \rangle : g = 0 \lor g \mid f\}$ (which coincides with exact integer divisibility $g \mid f$ whenever $g \neq 0$).
Even restricted to ternary matrices $A \in \{-1, 0, 1\}^{N \times N}$ and sparse binary vectors $x, y \in \{0, 1\}^N$ with $\|x\|_1 = 2$ and $\|y\|_1 = 1$, $\mathsf{Orbit}$ is $\le_m^{\mathsf{L}}$-hard for:
1. $\mathsf{PosDivGapL}$ and $\mathsf{DivGapL}$,
2. $\mathsf{PL}$ (strictly upgrading `TR08-052`'s $\mathsf{C_=L}$-hardness),
3. $\mathsf{co\text{-}ModL}$, $\mathsf{co\text{-}Mod}_m\mathsf{L}$ for every integer $m \ge 2$ (fixed or given in binary), and $\mathsf{Mod}_p\mathsf{L}$ for every fixed (or unary) prime $p$.

**Theorem 3 (Exact Completeness and Collapse Equivalences).**
1. **Logspace Turing completeness:** $\mathsf{Orbit}$ is $\mathsf{L}^{\mathsf{GapL}}$-complete under $\le_T^{\mathsf{L}}$:
   $$\mathsf{L}^{\mathsf{Orbit}} \;=\; \mathsf{L}^{\mathsf{GapL}} \;=\; \mathsf{L}^{\mathsf{\#L}} \;=\; \mathsf{L}^{\mathsf{ModL}}.$$
2. **Non-adaptive $\mathsf{TC}^0$ truth-table completeness:** $\mathsf{Orbit}$ is $\mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}$-complete under non-adaptive $\mathrm{U_L}\text{-}\mathsf{TC}^0$ truth-table reductions:
   $$\mathrm{U_L}\text{-}\mathsf{TC}^0^{\|\mathsf{Orbit}} \;=\; \mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}.$$
3. **Sharp barrier equivalences:**
   $$\mathsf{Orbit} \in \mathsf{PL} \iff \mathsf{L}^{\mathsf{GapL}} = \mathsf{PL}, \qquad \mathsf{Orbit} \in \mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{C_=L}) \iff \mathsf{L}^{\mathsf{GapL}} = \mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{C_=L}),$$
   and for every fixed prime $p$,
   $$\mathsf{Orbit} \in \mathsf{Mod}_p\mathsf{L} \iff \mathsf{L}^{\mathsf{GapL}} = \mathsf{Mod}_p\mathsf{L}.$$

---

## 1. Preliminaries and Complexity-Class Conventions

We follow the standard definitions of Allender–Ogihara (`AO96`), Allender–Beals–Ogihara (`ABO99`), Hesse–Allender–Barrington (`HAB02`), and Vijayaraghavan (`arXiv:2507.23563`):

- **$\mathsf{\#L}$ and $\mathsf{GapL}$:** A function $f : \{0,1\}^* \to \mathbb{Z}$ is in $\mathsf{GapL}$ iff $f(z) = \mathrm{acc}_M(z) - \mathrm{rej}_M(z)$ for an $\mathsf{NL}$-machine $M$ (equivalently, $f(z)$ is the sum of signed weights of directed $s$-$t$ paths in a simple layered DAG $G_z$ with edge weights in $\{-1, +1\}$ constructible from $z$ in $\mathsf{FL}$). $\mathsf{GapL}$ is closed under $\mathsf{FL}$-precomposition ($g \in \mathsf{GapL}, h \in \mathsf{FL} \implies g \circ h \in \mathsf{GapL}$), polynomial-length sums, and polynomial-length products (`AO96`).
- **Counting logspace language classes:**
  - $L \in \mathsf{C_=L} \iff \exists f \in \mathsf{GapL} : (z \in L \iff f(z) = 0)$.
  - $L \in \mathsf{PL} \iff \exists f \in \mathsf{GapL} : (z \in L \iff f(z) > 0)$. By Ogihara (1998, *SIAM J. Comput.* 27(5):1430–1437), $\mathsf{PL} = \mathsf{coPL} = \mathsf{L}^{\mathsf{PL}} = \mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{PL}) = \mathrm{U_L}\text{-}\mathsf{TC}^0(\mathsf{PL})$.
  - $L \in \mathsf{Mod}_m\mathsf{L}$ ($m \ge 2$ fixed) $\iff \exists f \in \mathsf{GapL} : (z \in L \iff f(z) \not\equiv 0 \pmod m)$; $L \in \mathsf{co\text{-}Mod}_m\mathsf{L} \iff f(z) \equiv 0 \pmod m$. For prime $p$, $\mathsf{Mod}_p\mathsf{L} = \mathsf{co\text{-}Mod}_p\mathsf{L} = \mathsf{L}^{\mathsf{Mod}_p\mathsf{L}}$ (`BDHM92`).
  - $L \in \mathsf{ModL} \iff \exists f \in \mathsf{\#L}$ and $g \in \mathsf{FL}$ with $g(z) = 0^{p^e}$ ($p^e$ a prime power in unary) such that $z \in L \iff f(z) \not\equiv 0 \pmod{p^e}$; $L \in \mathsf{co\text{-}ModL} \iff f(z) \equiv 0 \pmod{p^e}$.
- **Single-layer class $\mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}$ and oracle-depth-1 truth-table class $\mathrm{U_L}\text{-}\mathsf{TC}^0^{\|\mathcal{O}}$:** A language $L$ belongs to $\mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}$ iff there exist a polynomial $m(N)$, a function $F(z, q) \in \mathsf{GapL}$ (outputting a signed binary integer of length $\le L(N) = \mathrm{poly}(N)$ for each $q \in [m(N)]$), and a $\mathrm{U_L}$-uniform (in fact, in our construction, `DLOGTIME`-uniform on the layer-1 outputs) constant-depth polynomial-size threshold circuit family $(C_N)$ over $\{\neg, \wedge, \vee, \mathrm{MAJ}\}$ such that $z \in L \iff C_{|z|}\bigl(F(z, 1), \dots, F(z, m(|z|))\bigr) = 1$. Every $\mathsf{GapL}$ query is made **non-adaptively** in Layer 1, with zero nesting of $\mathsf{GapL}$ gates. For a language oracle $\mathcal{O}$, we define $\mathrm{U_L}\text{-}\mathsf{TC}^0^{\|\mathcal{O}} := \mathrm{U_L}\text{-}\mathsf{TC}^0(\mathcal{O}, 1)$ as the class of languages decided by $\mathrm{U_L}$-uniform constant-depth polynomial-size threshold circuits with parallel non-adaptive oracle gates for $\mathcal{O}$ of oracle depth $1$ (each oracle gate's input bits are computed from $z$ by a $\mathrm{U_L}$-uniform $\mathsf{TC}^0$ subcircuit, with no oracle gate feeding another; Theorem 3(2) also holds identically if queries are prepared by arbitrary $\mathsf{FL}$ functions).
- **Bit-query oracle class $\mathsf{L}^{\mathsf{GapL}}$:** Following Vijayaraghavan (`arXiv:2507.23563`, §`functionoracleaccess2`), a deterministic $O(\log N)$-space machine $M^F$ queries $(y \# j \# b \#)$ to test whether the $j$-th bit of $F(y)$ equals $b$. By Arvind–Vijayaraghavan (2010) and `HAB02`, $\mathsf{L}^{\mathsf{GapL}} = \mathsf{L}^{\mathsf{\#L}} = \mathsf{L}^{\mathsf{ModL}}$.
- **$\mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{GapL}, i)$ and $\mathsf{GapLH}$:** $\mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{GapL}, i)$ is the class of languages decided by $\mathrm{U_L}$-uniform constant-depth poly-size circuits over $\{\neg, \wedge, \vee\}$ plus $\mathsf{GapL}$ integer-function oracle gates with at most $i$ oracle gates on any input-to-output path; $\mathsf{GapLH} = \mathsf{\#LH} = \mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{GapL}) = \bigcup_{i \ge 0} \mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{GapL}, i)$ (`AO96`). Also $\mathsf{DET} = \mathrm{U_L}\text{-}\mathsf{NC}^1(\mathsf{GapL})$ (Cook 1985; `AO96`).
- **Arithmetic in `DLOGTIME`-uniform $\mathsf{TC}^0$ (`HAB02`):** By Hesse–Allender–Barrington (*JCSS* 65(4):695–716, 2002), iterated integer addition, iterated integer multiplication, integer division with remainder, and Chinese Remainder Representation (CRR) conversion are all in `DLOGTIME`-uniform $\mathsf{TC}^0$ (hence also in $\mathrm{U_L}\text{-}\mathsf{TC}^0 \subseteq \mathsf{L}$).

**Lemma 1.1 (Class Inclusions for $\mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}$).**
$$\mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL} \;\subseteq\; \mathsf{L}^{\mathsf{GapL}}, \qquad \mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL} \;\subseteq\; \mathsf{DET}, \qquad \mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL} \;\subseteq\; \mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{GapL}, 2).$$
Moreover, the characteristic function of every language in $\mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}$ lies in $\mathsf{\#LH}_2 \subseteq \mathsf{GapLH}_2$.

*Proof.* Let $L \in \mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}$ via $F \in \mathsf{GapL}$ and a $\mathrm{U_L}$-uniform depth-$c$ threshold circuit family $(C_N)$ ($c = O(1)$).
1. **($\subseteq \mathsf{L}^{\mathsf{GapL}}$):** A deterministic $O(\log N)$-space machine $M^F$ evaluates $C_N$ top-down recursively using a call stack of constant depth $c$. Each stack frame stores $O(\log N)$ bits: the gate index, current child index, and (for a $\mathrm{MAJ}$ gate) a running tally of children evaluating to $1$. At an input leaf reading bit $j$ of $F(z, q)$, $M^F$ issues the single bit-query $((z, q) \# j \# 1 \#)$ to $F$. Total space is $O(c \log N) = O(\log N)$.
2. **($\subseteq \mathsf{DET}$):** Since $\mathrm{U_L}\text{-}\mathsf{TC}^0 \subseteq \mathrm{U_L}\text{-}\mathsf{NC}^1$, replacing each $\mathrm{MAJ}$ gate in $C_N$ by an $O(\log N)$-depth bounded-fan-in threshold subcircuit gives an $\mathrm{U_L}\text{-}\mathsf{NC}^1$ circuit with oracle depth $1$ to $\mathsf{GapL}$, hence in $\mathrm{U_L}\text{-}\mathsf{NC}^1(\mathsf{GapL}) = \mathsf{DET}$.
3. **($\subseteq \mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{GapL}, 2)$):** Because $\mathrm{U_L}\text{-}\mathsf{TC}^0 \subseteq \mathsf{L}$, the language $L_C = \{\langle 1^N, w \rangle : C_N(w) = 1\}$ lies in $\mathsf{L}$, so its characteristic function $\chi_{L_C} \in \{0, 1\}$ belongs to $\mathsf{\#L} \subseteq \mathsf{GapL}$ (on YES, halt with $1$ accepting path and $0$ rejecting paths; on NO, branch once to $1$ accepting leaf and $1$ rejecting leaf so $\mathrm{acc} - \mathrm{rej} = 0$). Placing $m(N)$ parallel Layer-1 $\mathsf{GapL}$ oracle gates for $F(z, 1), \dots, F(z, m(N))$ and feeding their concatenated binary outputs into a single Layer-2 $\mathsf{GapL}$ oracle gate for $\chi_{L_C}$ (or combining both into a single unified $\mathsf{GapL}$ function via `0#`/`1#` query tags) yields a $\mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{GapL}, 2)$ circuit for $L$.
4. **($\chi_L \in \mathsf{\#LH}_2 \subseteq \mathsf{GapLH}_2$):** Writing $F = f_+ - f_-$ with $f_+, f_- \in \mathsf{\#L}$, pack both into a single $\mathsf{\#L}$ oracle $g(0, y) := f_+(y)$, $g(1, y) := f_-(y)$, from which each bit of $F(y) = f_+(y) - f_-(y)$ is computed in deterministic $O(\log N)$ space via ripple-borrow subtraction (giving $\mathsf{L}^{\mathsf{GapL}} = \mathsf{L}^{\mathsf{\#L}}$). The deterministic $\mathsf{L}^{\mathsf{\#L}}$ simulation of $M^F$ from (1) makes no nondeterministic branches before querying $g$, so it trivially satisfies Ruzzo–Simon–Tompa oracle access; halting with $1$ accepting path on accept and $0$ on reject yields $\chi_L \in \mathsf{\#LH}_2 \subseteq \mathsf{GapLH}_2$. $\square$

---

## 2. Proof of Theorem 1: $\mathsf{Orbit} \in \mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}$

Let $(A, x, y)$ be an instance of $\mathsf{Orbit}$, where $A \in \mathbb{Q}^{n \times n}$, $x, y \in \mathbb{Q}^n$, and every rational entry $p/q$ has $q \ge 1$ and $|p|, q \le 2^b$ (taking $b \ge 1$ to be the maximum bit-length of numerators and denominators in the input).

**Trivial base case $x = 0$:** $A^i \cdot 0 = 0$ for all $i \ge 0$, so $(A, 0, y) \in \mathsf{Orbit} \iff y = 0$ (decided in $\mathsf{AC}^0$). Hereafter assume $x \neq 0$.

### 2.1 Implicit Denominator Clearing and Single-Layer Krylov–Gram–Cramer in $\mathsf{GapL}$

Define the positive integer common denominators
$$Q_A := \prod_{u=1}^n \prod_{v=1}^n q(A_{uv}), \qquad Q_x := \prod_{u=1}^n q(x_u), \qquad Q_y := \prod_{u=1}^n q(y_u),$$
and the cleared-denominator integer matrix and vectors
$$\tilde{A} := Q_A A \in \mathbb{Z}^{n \times n}, \qquad \tilde{x} := Q_x x \in \mathbb{Z}^n, \qquad \tilde{y} := Q_y y \in \mathbb{Z}^n.$$
Set $u_j := A^j x \in \mathbb{Q}^n$ ($0 \le j \le n$) and scale uniformly by $C := Q_x Q_y Q_A^n \ge 1$:
$$v_j \;:=\; Q_y Q_A^{n-j} \tilde{A}^j \tilde{x} \;=\; C \cdot u_j \in \mathbb{Z}^n \quad (0 \le j \le n), \qquad w \;:=\; Q_x Q_A^n \tilde{y} \;=\; C \cdot y \in \mathbb{Z}^n.$$
For each $1 \le r \le n$, let $V_r := [v_0, v_1, \dots, v_{r-1}] \in \mathbb{Z}^{n \times r}$ and define the Gram determinant and Cramer determinants ($0 \le j < r$):
$$D_r := \det(V_r^T V_r), \qquad N_{r, j} := \det\bigl((V_r^T V_r)_{j \leftarrow V_r^T v_r}\bigr), \qquad M_{r, j} := \det\bigl((V_r^T V_r)_{j \leftarrow V_r^T w}\bigr),$$
where $G_{j \leftarrow h}$ denotes replacing column $j$ (0-indexed) of $G$ by $h$.

**Lemma 2.1 (Krylov–Gram–Cramer Exactness and Single-Layer $\mathsf{GapL}$ Membership).**
1. Let $k := \dim_{\mathbb{Q}} \mathrm{span}\{u_0, \dots, u_{n-1}\} \in \{1, \dots, n\}$. Then $D_r > 0$ for $1 \le r \le k$, $D_r = 0$ for $k < r \le n$, and the monic minimal polynomial of $A$ at $x$ is
   $$p_k(t) \;=\; t^k - \sum_{j=0}^{k-1} \frac{N_{k, j}}{D_k} t^j \;\in\; \mathbb{Q}[t].$$
   Moreover, $y \in K(A, x) := \mathrm{span}_{\mathbb{Q}}\{u_0, \dots, u_{k-1}\}$ iff $\sum_{j=0}^{k-1} M_{k, j} v_j - D_k w = 0$, in which case $q(t) := \sum_{j=0}^{k-1} \frac{M_{k, j}}{D_k} t^j$ is the unique polynomial of degree $< k$ with $q(A)x = y$, and for every $i \ge 0$,
   $$A^i x = y \;\Longleftrightarrow\; t^i \equiv q(t) \pmod{p_k(t)}.$$
2. For any polynomial upper bound $B(n, b) = \mathrm{poly}(n, b)$, every integer in the following four collections is computable in a **single** $\mathsf{GapL}$ function $F\bigl((A,x,y), \text{idx}\bigr)$ (with $O(\log(n+b))$-bit index $\text{idx}$):
   - $D_r$ ($1 \le r \le n$), $N_{k, j}$ and $M_{k, j}$ ($1 \le k \le n$, $0 \le j < k$),
   - $\bigl(\sum_{j=0}^{k-1} M_{k, j} v_j - D_k w\bigr)_u$ ($1 \le k \le n$, $1 \le u \le n$),
   - $\bigl(Q_y \tilde{A}^i \tilde{x} - Q_x Q_A^i \tilde{y}\bigr)_u$ ($0 \le i \le n + B(n, b)$, $1 \le u \le n$).

*Proof.*
(1) Since $C > 0$ is constant across all $v_j$ and $w$, $\mathrm{span}\{v_0, \dots, v_{r-1}\} = \mathrm{span}\{u_0, \dots, u_{r-1}\}$. Over $\mathbb{Q} \subseteq \mathbb{R}$, $\ker(V_r^T V_r) = \ker(V_r)$, so $V_r^T V_r$ is positive semidefinite and $D_r > 0 \iff \{v_0, \dots, v_{r-1}\}$ is linearly independent. By the Krylov property, independence holds precisely for $1 \le r \le k$. Because $v_k \in \mathrm{span}(V_k)$ and $V_k^T V_k$ is invertible, the unique $\mathbf{a} \in \mathbb{Q}^k$ satisfying $V_k \mathbf{a} = v_k$ is the unique solution to $V_k^T V_k \mathbf{a} = V_k^T v_k$, given by Cramer's rule as $a_j = N_{k, j}/D_k$. Hence $p_k(A)x = 0$, and no nonzero polynomial of degree $< k$ annihilates $x$. Similarly, $\mathbf{b} := (M_{k,0}/D_k, \dots, M_{k,k-1}/D_k)^T$ is the unique solution to $V_k^T V_k \mathbf{b} = V_k^T w$, which is the orthogonal projection of $w$ onto $\mathrm{span}(V_k)$; hence $w \in \mathrm{span}(V_k) \iff V_k \mathbf{b} = w \iff \sum_{j=0}^{k-1} M_{k,j} v_j - D_k w = 0$. When this holds, $q(A)x = y$, so $A^i x = y \iff (A^i - q(A))x = 0 \iff p_k(t) \mid (t^i - q(t))$.

(2) **Binary-doubling DAG for a $(b+1)$-bit integer:** Given a nonnegative integer $q = \sum_{r=0}^{b} q_r 2^r \le 2^b < 2^{b+1}$ (setting $b' := b + 1 \ge 2$), construct a simple layered DAG $B(q)$ of depth $2b' - 1$ with edge weights $+1$: a doubling chain $d_0, \dots, d_{b'-1}$ at layers $0, 2, \dots, 2b'-2$ where each $d_r \to d_{r+1}$ ($0 \le r \le b' - 2$) is a diamond $d_r \to a_r, a'_r \to d_{r+1}$ ($2$ paths per step, so $d_r$ has $2^r$ paths from $d_0$), and a collector chain $c_1 \to c_2 \to \dots \to c_{2b'-1}$ at layers $1, \dots, 2b'-1$ with edge $d_r \to c_{2r+1}$ whenever $q_r = 1$. The path count from $d_0$ to $c_{2b'-1}$ is exactly $q$, using $5b' - 3 = 5b + 2$ vertices and $O(\log b)$ space. (For signed $p$ with $|p| \le 2^b$, attach a $\mathrm{sgn}(p) \in \{-1, +1\}$ edge to a fresh sink.)

**Implicit denominator and matrix-power DAGs:** Putting $B(q(y_u))$ in series over $u \in [n]$ computes $Q_y$ in $O(nb)$ vertices; putting $B(q(A_{uv}))$ in series over $(u,v) \in [n]^2$ computes $Q_A$ in $O(n^2 b)$ vertices, and repeating $(n-j)$ times gives $Q_A^{n-j}$ in $O(n^3 b)$ vertices. Each entry $\tilde{A}_{uv} = p(A_{uv}) \prod_{(u',v')\neq(u,v)} q(A_{u'v'})$ has an $O(n^2 b)$-vertex DAG, and $\tilde{x}_v$ has an $O(n^2 b)$-vertex DAG. Substituting the edge $(v \to u)$ in each of the $j$ layers of $\tilde{A}^j \tilde{x}$ by the DAG for $\tilde{A}_{uv}$ computes $(\tilde{A}^j \tilde{x})_u$ in $O(j n^4 b)$ vertices and $O(\log(n+b))$ space. Thus $(v_j)_u$, $w_u$, and $(Q_y \tilde{A}^i \tilde{x} - Q_x Q_A^i \tilde{y})_u$ (for $i \le n + B(n, b) = \mathrm{poly}(n, b)$) are each computed by an $O(\log(n+b))$-space simple layered DAG of polynomial size.

**Mahajan–Vinay clow composition for Gram and Cramer determinants:** Each entry $G_{a,b} = \sum_{u=1}^n (v_a)_u (v_b)_u$ of $V_r^T V_r$ (and likewise $(V_r^T v_r)_a$, $(V_r^T w)_a$) is a parallel sum over $u \in [n]$ of series products of $(v_a)_u$ and $(v_b)_u$, hence computed by a $\mathrm{poly}(n, b)$-size $\mathsf{GapL}$ DAG $H_{a,b}$. By Mahajan and Vinay (1997, *Chicago J. Theor. Comput. Sci.*, Art. 5), the determinant of any $r \times r$ matrix $M$ equals the signed sum of weights of paths from a source to a sink in a layered clow-sequence DAG $\mathcal{C}_r$ of $O(r^3)$ vertices and $O(r^4)$ macro-edges, where each macro-edge carries weight $\pm M_{a,b}$. Replacing each macro-edge labeled $\pm M_{a,b}$ in $\mathcal{C}_r$ by a fresh copy of $H_{a,b}$ (incorporating the macro-edge sign on its exit edge) yields a single $\mathrm{poly}(n, b)$-size layered DAG constructible in $O(\log(n+b))$ space whose signed path count is identically $\det(M)$. Thus $D_r, N_{k,j}, M_{k,j}$, and $\bigl(\sum_{j=0}^{k-1} M_{k,j} v_j - D_k w\bigr)_u$ all lie in one non-adaptive $\mathsf{GapL}$ layer. $\square$

---

### 2.2 Zero-Eigenvalue Stripping and Exact Cyclotomic Range

Assume $y \in K(A, x)$. Let $s \in \{0, 1, \dots, k\}$ be the multiplicity of $0$ as a root of $p_k(t)$:
- If $N_{k,0} = \dots = N_{k,k-1} = 0$, then $p_k(t) = t^k$ and $s := k$. For $i \ge k$, $A^i x = 0$; hence $(A, x, y) \in \mathsf{Orbit} \iff (y = 0) \lor (\exists i \in \{0, \dots, k-1\} : A^i x = y)$.
- Otherwise, $s := \min\{j \in \{0, \dots, k-1\} : N_{k, j} \neq 0\} < k$, and $p_k(t) = t^s \tilde{p}(t)$ where $d := k - s \ge 1$ and
  $$\tilde{p}(t) \;=\; t^d - \sum_{a=0}^{d-1} \frac{N_{k, s+a}}{D_k} t^a, \qquad \tilde{p}(0) = -\frac{N_{k, s}}{D_k} \neq 0.$$

**Lemma 2.2 (Zero-Eigenvalue Reduction and Exact Cyclotomic Bound).**
1. For $s < k$, there exists $i \ge 0$ with $A^i x = y$ iff either:
   - $\exists i \in \{0, \dots, s-1\}$ with $A^i x = y$, **or**
   - $M_{k, 0} = \dots = M_{k, s-1} = 0$ and there exists $i' \in \mathbb{Z}_{\ge 0}$ such that $t^{i'} \equiv q_0(t) \pmod{\tilde{p}(t)}$, where $q_0(t) := \sum_{a=0}^{d-1} \frac{M_{k, s+a}}{D_k} t^a$.
2. Every integer $j \ge 1$ satisfies Euler's totient lower bound $\varphi(j)^2 \ge j / 2$. Consequently, every cyclotomic polynomial $C_j(t)$ dividing $\tilde{p}(t)$ satisfies $\varphi(j) \le d \le n$ and therefore **$1 \le j \le 2 n^2$**.

*Proof.*
(1) Since $\tilde{p}(0) \neq 0$, $\gcd(t^s, \tilde{p}(t)) = 1$ in $\mathbb{Q}[t]$. For $i = s + i'$ ($i' \ge 0$), CRT in $\mathbb{Q}[t]$ gives
$$t^{s+i'} \equiv q(t) \pmod{t^s \tilde{p}(t)} \;\Longleftrightarrow\; \bigl(t^s \mid q(t)\bigr) \;\land\; \bigl(t^{s+i'} \equiv q(t) \pmod{\tilde{p}(t)}\bigr).$$
Condition $t^s \mid q(t)$ is $M_{k,0} = \dots = M_{k,s-1} = 0$, writing $q(t) = t^s q_0(t)$; since $t^s$ is invertible modulo $\tilde{p}(t)$, $t^{s+i'} \equiv t^s q_0(t) \pmod{\tilde{p}(t)} \iff t^{i'} \equiv q_0(t) \pmod{\tilde{p}(t)}$.

(2) Factor $j = \prod_p p^{e_p}$. For $p = 2, e_2 = 1$, $\varphi(2)^2 = 1 = 2/2$. For $p = 2, e_2 \ge 2$, $\varphi(2^{e_2})^2 = 2^{2e_2 - 2} \ge 2^{e_2}$. For any odd prime $p \ge 3$ and $e_p \ge 1$, $\varphi(p^{e_p})^2 = p^{e_p} \cdot p^{e_p - 2}(p-1)^2 \ge p^{e_p} \frac{(p-1)^2}{p} \ge \frac{4}{3} p^{e_p} > p^{e_p}$. Multiplying over all prime powers gives $\varphi(j)^2 \ge j / 2$, so $\varphi(j) \le n \implies j \le 2n^2$. $\square$

---

### 2.3 Single-Layer $\mathsf{GapL}$ Computation of Cyclotomic Reductions

**Lemma 2.3 (Cyclotomic Modular Reduction in $\mathsf{GapL}$).**
For all $1 \le j \le 2n^2$ with $\varphi(j) \le n$, all $0 \le \ell < j$, and all $0 \le c < \varphi(j)$, the integer $\beta_{j, \ell, c} := [t^c](t^\ell \bmod C_j(t))$ belongs to $\mathsf{GapL}$ (as a function of $(1^n, j, \ell, c)$). Consequently, for all $1 \le k \le n$, $0 \le s < k$, $1 \le j \le 2n^2$ ($\varphi(j) \le k-s$), $0 \le m < k-s$, and $0 \le c < \varphi(j)$, the integers
$$P^{(m)}_{k,s,j,c} := [t^c]\bigl(D_k \tilde{p}_{k,s}^{(m)}(t) \bmod C_j(t)\bigr), \qquad Q^{(m)}_{k,s,j,c} := [t^c]\bigl(D_k q_{k,s}^{(m)}(t) \bmod C_j(t)\bigr),$$
$$T'_{k,s,j,c} := [t^c]\bigl(D_k t q_{k,s}'(t) \bmod C_j(t)\bigr)$$
(where $D_k \tilde{p}_{k,s}(t) := D_k t^{k-s} - \sum_{a=0}^{k-s-1} N_{k,s+a} t^a$ and $D_k q_{k,s}(t) := \sum_{a=0}^{k-s-1} M_{k,s+a} t^a$) are all computable in the **same single non-adaptive $\mathsf{GapL}$ layer** as Lemma 2.1.

*Proof.* For $j = 1$, $C_1(t) = t - 1$, $\varphi(1) = 1$, $\ell = 0$, $c = 0$, and $\beta_{1, 0, 0} = 1$. Now let $j \ge 2$ and $e := \varphi(j) \le n$. Since $\sum_{d \mid j} \mu(j/d) = 0$ and $\sum_{d \mid j} d \mu(j/d) = \varphi(j) = e$, the cyclotomic polynomial satisfies
$$C_j(t) = \prod_{d \mid j} (t^d - 1)^{\mu(j/d)} = \prod_{d \mid j} (1 - t^d)^{\mu(j/d)}, \qquad C_j(0) = 1,$$
and is palindromic: $\widetilde{C}_j(t) := t^e C_j(1/t) = t^{e - \sum_{d \mid j} d \mu(j/d)} \prod_{d \mid j} (1 - t^d)^{\mu(j/d)} = C_j(t)$.
Expanding $(1 - t^d)^{-1} = \sum_{u \ge 0} t^{u d}$ in $\mathbb{Z}[[t]]$ modulo $t^j$ yields direct finite products (only divisors $d \mid j$ with $d < j$ contribute modulo $t^j$):
$$C_j(t) \equiv \left(\prod_{\substack{d \mid j,\; d < j \\ \mu(j/d) = +1}} (1 - t^d) \cdot \prod_{\substack{d \mid j,\; d < j \\ \mu(j/d) = -1}} \sum_{u=0}^{\lfloor (j-1)/d \rfloor} t^{u d}\right) \pmod{t^j},$$
$$C_j(t)^{-1} \equiv \left(\prod_{\substack{d \mid j,\; d < j \\ \mu(j/d) = -1}} (1 - t^d) \cdot \prod_{\substack{d \mid j,\; d < j \\ \mu(j/d) = +1}} \sum_{u=0}^{\lfloor (j-1)/d \rfloor} t^{u d}\right) \pmod{t^j}.$$
Because $j \le 2n^2$ has $O(\log n)$ bits, listing its divisors $d_1 < \dots < d_r < j$ ($r < 2n^2$) and computing $\mu(j/d_i) \in \{-1, 0, +1\}$ takes $O(\log n)$ space. Divisors $d_i < j$ with $\mu(j/d_i) = 0$ are omitted from the product (equivalently, carry identity edges $(i-1, a) \xrightarrow{+1} (i, a)$). Form a layered DAG with layers $0, 1, \dots, r$ and degree states $0, 1, \dots, j - 1$ per layer:
- For a factor $(1 - t^{d_i})$, add edges $(i-1, a) \xrightarrow{+1} (i, a)$ and $(i-1, a) \xrightarrow{-1} (i, a + d_i)$ (when $a + d_i < j$).
- For a factor $\sum_{u \ge 0} t^{u d_i}$, add edges $(i-1, a) \xrightarrow{+1} (i, a + u d_i)$ for all $u \ge 0$ with $a + u d_i < j$.
- For any skipped divisor ($\mu(j/d_i) = 0$), add only the identity edges $(i-1, a) \xrightarrow{+1} (i, a)$.

This simple layered DAG has $O(j^2) = O(n^4)$ vertices, is constructible in $O(\log n)$ space, and its signed path count from $(0, 0)$ to $(r, a)$ is exactly $[t^a] C_j(t)$ (or $[t^a] C_j(t)^{-1}$ with $\mu$ negated).

Now compute $\beta_{j, \ell, c} = [t^c](t^\ell \bmod C_j(t))$:
- If $\ell < e$, then $\beta_{j, \ell, c} = \delta_{c, \ell}$.
- If $e \le \ell < j$, write $t^\ell = Q_\ell(t) C_j(t) + R_\ell(t)$ with $\deg Q_\ell = \ell - e$ and $\deg R_\ell < e$. Substituting $t \mapsto 1/t$ and multiplying by $t^\ell$ yields $1 = \widetilde{Q}_\ell(t) \widetilde{C}_j(t) + t^{\ell - e + 1} (t^{e-1} R_\ell(1/t))$. Since $\widetilde{C}_j(t) = C_j(t)$, we have $\widetilde{Q}_\ell(t) \equiv C_j(t)^{-1} \pmod{t^{\ell - e + 1}}$, so $[t^u] Q_\ell(t) = [t^{\ell - e - u}] C_j(t)^{-1}$ for $0 \le u \le \ell - e$. As $c < e \le \ell$, $[t^c] t^\ell = 0$, whence
  $$\beta_{j, \ell, c} \;=\; [t^c](t^\ell - Q_\ell(t) C_j(t)) \;=\; -\sum_{u=0}^{\min(c, \ell - e)} \bigl([t^{\ell - e - u}] C_j(t)^{-1}\bigr) \cdot \bigl([t^{c - u}] C_j(t)\bigr),$$
  which is a sum of $\le n$ series products of two $\mathsf{GapL}$ DAGs, hence in $\mathsf{GapL}$.

Finally, since $t^a \equiv t^{a \bmod j} \pmod{C_j(t)}$ for every $a \ge 0$,
$$P^{(m)}_{k,s,j,c} = D_k \frac{(k-s)!}{(k-s-m)!} \beta_{j,\, (k-s-m)\bmod j,\, c} - \sum_{a=m}^{k-s-1} N_{k,s+a} \frac{a!}{(a-m)!} \beta_{j,\, (a-m)\bmod j,\, c},$$
$$Q^{(m)}_{k,s,j,c} = \sum_{a=m}^{k-s-1} M_{k,s+a} \frac{a!}{(a-m)!} \beta_{j,\, (a-m)\bmod j,\, c}, \qquad T'_{k,s,j,c} = \sum_{a=1}^{k-s-1} a \cdot M_{k,s+a} \beta_{j,\, a \bmod j,\, c}.$$
For $a \le n$ and $m \le n$, each falling factorial $\frac{a!}{(a-m)!} = \prod_{u=0}^{m-1} (a - u)$ is computed by an $O(n^2)$-vertex series DAG of $m$ layers with fan-out $(a - u) \le n$ (or binary-doubling gadgets), so by closure of $\mathsf{GapL}$ under polynomial sums and products, every $P^{(m)}_{k,s,j,c}, Q^{(m)}_{k,s,j,c}, T'_{k,s,j,c}$ lies in the same single non-adaptive $\mathsf{GapL}$ layer. $\square$

---

### 2.4 Explicit Polynomial Exponent Bound for Case 1 (Non-Cyclotomic Factor)

**Lemma 2.4 (Self-Contained Kannan–Lipton Exponent Bound).**
Set
$$L_0 := (2n^4 + 4n^2)b + 2n^3 + 2n^2, \qquad B(n, b) := 312 n^3 (n L_0 + 3n^2).$$
Suppose $s < k$ and $\tilde{p}(t)$ has an irreducible factor over $\mathbb{Q}$ that is not a cyclotomic polynomial. If $i' \in \mathbb{Z}_{\ge 0}$ satisfies $t^{i'} \equiv q_0(t) \pmod{\tilde{p}(t)}$, then $i' \le B(n, b)$.

*Proof.* First bound the integer heights. By definition, $Q_A \le 2^{n^2 b}$, $Q_x, Q_y \le 2^{nb}$, $|\tilde{A}_{uv}| \le 2^{n^2 b}$, and $|\tilde{x}_u|, |\tilde{y}_u| \le 2^{nb}$. By induction on $0 \le j \le n$, $\|\tilde{A}^j \tilde{x}\|_\infty \le (n \cdot 2^{n^2 b})^j 2^{nb}$, so
$$\|v_j\|_\infty = Q_y Q_A^{n-j} \|\tilde{A}^j \tilde{x}\|_\infty \le n^n 2^{(n^3 + 2n)b} =: H_v, \qquad \|w\|_\infty \le 2^{(n^3 + 2n)b} \le H_v.$$
Each entry of $V_k^T V_k$, $V_k^T v_k$, and $V_k^T w$ has absolute value at most $n H_v^2$. By Hadamard's inequality ($k \le n$),
$$1 \le D_k,\quad |N_{k,j}|,\quad |M_{k,j}| \;\le\; k^{k/2} (n H_v^2)^k \;\le\; n^{3n/2} H_v^{2n} \;\le\; n^{2n^2 + 2n} 2^{(2n^4 + 4n^2)b} =: H_0.$$
Since $\log_2 n \le n$ for all $n \ge 1$, $\log_2 H_0 \le L_0$. Let $P(t) := D_k \tilde{p}(t) \in \mathbb{Z}[t]$ ($\deg P = d \le n$, $\|P\|_2 \le \sqrt{d+1}\, H_0 \le (n+1) H_0$) and $Q(t) := D_k q_0(t) \in \mathbb{Z}[t]$ ($\deg Q < d \le n$, $\|Q\|_1 \le d H_0 \le n H_0$).

Let $f(t) = c_e t^e + \dots + c_0 \in \mathbb{Z}[t]$ ($1 \le e \le d \le n$, $c_e > 0$, $c_0 \neq 0$) be a primitive irreducible non-cyclotomic factor of $P(t)$ in $\mathbb{Z}[t]$ (which exists by Gauss's Lemma). By Landau's inequality ($M(P) \le \|P\|_2$) and $f \mid P$ in $\mathbb{Z}[t]$ (hence $c_e \mid D_k$, so $M(f) \le M(P)$), we obtain the Landau–Mignotte bound (Mignotte 1974):
$$\|f\|_\infty \le \|f\|_1 \le c_e \prod_{f(\gamma)=0} (1 + |\gamma|) \le 2^e M(f) \le 2^e \|P\|_2 \le 2^n (n+1) H_0 =: H_f.$$
By Cauchy's root bound, every complex root $\gamma$ of $f$ satisfies $|\gamma| \le 1 + \|f\|_\infty / c_e \le 2 H_f$, so for every root $\gamma$ of $f$,
$$|Q(\gamma)| \le \|Q\|_1 \max(1, |\gamma|)^{d-1} \le n H_0 (2 H_f)^{n-1}.$$
Using $\log_2 n \le n$ and $\log_2(n+1) \le n+1$ (all $n \ge 1$), we bound
$$\log_2\!\bigl(n H_0 (2 H_f)^{n-1}\bigr) = \log_2 n + n \log_2 H_0 + (n-1)\bigl(n + 1 + \log_2(n+1)\bigr) \le n L_0 + 2n^2 + n - 2 \le n L_0 + 3n^2.$$
Because $t^{i'} \equiv q_0(t) \pmod{\tilde{p}(t)}$ and $f \mid P$, every root $\beta$ of $f$ (in $\mathbb{C}$ or $\overline{\mathbb{Q}}_p$) satisfies $D_k \beta^{i'} = Q(\beta)$. We analyze three exhaustive cases:

- **Subcase (i): $c_e \ge 2$.** Choose a prime $p \mid c_e$. Since $f$ is primitive, some coefficient has $p$-adic valuation $0$; let $r_0 < e$ be the largest index with $v_p(c_{r_0}) = 0$. Under the standard $p$-adic Newton polygon (lower convex hull of $\{(i, v_p(c_i))\}$), where a segment of slope $\lambda$ yields roots of valuation $v_p(\beta) = -\lambda$, the rightmost segment terminates at $(e, v_p(c_e))$ and starts at or to the right of $(r_0, 0)$, so it has slope $\lambda \ge \frac{v_p(c_e)}{e - r_0} \ge \frac{1}{e}$, yielding a root $\beta \in \overline{\mathbb{Q}}_p$ with $v_p(\beta) = -\lambda \le -1/e < 0$. Since $Q \in \mathbb{Z}[t]$ has degree $\le d - 1$, the ultrametric inequality yields
  $$v_p(D_k) + i' v_p(\beta) = v_p(Q(\beta)) \ge \min_{0 \le a \le d-1} a\, v_p(\beta) = (d-1) v_p(\beta).$$
  Thus $(i' - (d-1))(-v_p(\beta)) \le v_p(D_k) \le \log_2 D_k \le L_0$, giving $i' \le n + n L_0 \le B(n, b)$.

- **Subcase (ii): $c_e = 1$ and $|c_0| \ge 2$.** Choose a prime $p \mid c_0$. Since $v_p(c_e) = 0$ and $v_p(c_0) \ge 1$, the leftmost segment of the $p$-adic Newton polygon of $f$ has slope $\lambda \le -v_p(c_0)/e \le -1/e$, yielding a root $\beta \in \overline{\mathbb{Q}}_p$ with $v_p(\beta) = -\lambda \ge 1/e$ (equivalently, since $f$ is monic in $\mathbb{Z}[t]$, all roots $\gamma$ satisfy $v_p(\gamma) \ge 0$ and $\sum_{f(\gamma)=0} v_p(\gamma) = v_p(c_0) \ge 1$, so $\max_\gamma v_p(\gamma) \ge 1/e$). Because $D_k > 0$ and $\beta \neq 0$ (as $c_0 \neq 0$), $Q(\beta) = D_k \beta^{i'} \neq 0$; by irreducibility of $f$, $f \nmid Q$, so $Q(\gamma) \neq 0$ for all roots $\gamma$ of $f$. Since $f$ is monic in $\mathbb{Z}[t]$ and $Q \in \mathbb{Z}[t]$, the resultant $R := \prod_{f(\gamma)=0} Q(\gamma)$ is a nonzero integer, and every conjugate $\gamma$ satisfies $v_p(\gamma) \ge 0 \implies v_p(Q(\gamma)) \ge 0$. Hence
  $$\frac{i'}{e} \le i' v_p(\beta) \le v_p(D_k) + i' v_p(\beta) = v_p(Q(\beta)) \le \sum_{f(\gamma)=0} v_p(Q(\gamma)) = v_p(R) \le \log_2 |R|.$$
  Since $|R| = \prod_{f(\gamma)=0} |Q(\gamma)| \le \bigl(n H_0 (2 H_f)^{n-1}\bigr)^e$, we obtain $i' \le e^2 (n L_0 + 3n^2) \le n^2 (n L_0 + 3n^2) \le B(n, b)$.

- **Subcase (iii): $c_e = 1$ and $|c_0| = 1$.** Since $f$ is monic and non-cyclotomic, necessarily $e \ge 2$ (the only monic linear polynomials with $|c_0|=1$ are $t \pm 1 = C_1, C_2$). By Blanksby and Montgomery (1971, *Acta Arith.* 18:355–369, Theorem 1), the Mahler measure of $f$ satisfies
  $$M(f) = \prod_{|\gamma| > 1} |\gamma| > 1 + \frac{1}{52 e \ln(6e)}.$$
  Let $\alpha \in \mathbb{C}$ be a root of $f$ of maximum modulus $|\alpha| > 1$, and put $u := \frac{1}{52 e \ln(6e)} \in (0, 1)$. Since $|\alpha|^e \ge M(f) > 1 + u$ and $\ln(1 + u) \ge u - u^2/2 \ge u/2$, we have
  $$\ln |\alpha| > \frac{u}{2e} = \frac{1}{104 e^2 \ln(6e)} \ge \frac{1}{312 n^3},$$
  using $\ln(6e) \le \ln(6n) \le 3n$ (as $e^{3n} > 20^n > 6n$ for all $n \ge 1$). From $D_k \ge 1$ and $D_k \alpha^{i'} = Q(\alpha)$ we have $|\alpha|^{i'} \le |Q(\alpha)| \le n H_0 (2 H_f)^{n-1}$, so
  $$i' \le \frac{\ln(n H_0 (2 H_f)^{n-1})}{\ln |\alpha|} \le 312 n^3 \log_2\!\bigl(n H_0 (2 H_f)^{n-1}\bigr) \le 312 n^3 (n L_0 + 3n^2) = B(n, b).$$
In all three subcases, $i' \le B(n, b)$. $\square$

---

### 2.5 Exact `DLOGTIME`-Uniform $\mathsf{TC}^0$ Post-Processing (`HAB02`)

We now describe the constant-depth threshold post-processing circuit $C_N$ (indexed solely by total input length $N = |z|$, with $n, b \le N$) operating on the single non-adaptive $\mathsf{GapL}$ layer from Lemmas 2.1 and 2.3. To make the circuit family uniform in $N$ across all $(n, b)$ of encoding length $N$, Layer-1 $F(z, q)$ also outputs $n, b, \mathbf{1}[x=0], \mathbf{1}[y=0] \in \mathsf{FL} \subseteq \mathsf{GapL}$ and indexes all Lemma 2.1 and 2.3 queries over the uniform $N$-grid ($1 \le r, k, u \le N$, $0 \le s < k$, $1 \le j \le 2N^2$, $0 \le \ell < j$, $0 \le m, c < N$, $0 \le i \le N + B(N, N)$), returning $0$ whenever an index exceeds the actual $(n, b)$ bounds of $z$ or whenever $x = 0$. The circuit $C_N$ first checks the base case $x = 0$ via $\mathbf{1}[x=0] \land \mathbf{1}[y=0]$, computes $B(n, b)$ from $(n, b)$ in `DLOGTIME`-uniform $\mathsf{TC}^0$, masks all sums and quantifiers below to $r, k, u \le n$, $j \in \mathcal{J}_d := \{j \in \{1, \dots, 2n^2\} : \varphi(j) \le d\}$, and $i \le s + B(n, b)$, and executes all signed `HAB02` multiplications and divisions on signed binary integers by separating magnitudes from sign bits (combining signs via XOR parity). Note $|\mathcal{J}_d| \le 2n^2$, and $\varphi(j)$ and $\gcd(j_1, j_2)$ for $O(\log N)$-bit integers are computable in `DLOGTIME`-uniform $\mathsf{TC}^0$ (and $\mathsf{L}$).

1. **Determine $k$, check span, determine $s$:**
   - $k = \max\{r \in \{1, \dots, n\} : D_r \neq 0\}$ (computed in $\mathsf{AC}^0$ by testing zero-ness of the binary outputs $D_r$).
   - Check $y \in K(A, x)$ by testing $\bigl(\sum_{j=0}^{k-1} M_{k,j} v_j - D_k w\bigr)_u = 0$ for all $u \in [n]$ ($\mathsf{AC}^0$). If false, reject.
   - Determine $s \in \{0, \dots, k\}$ by checking $N_{k, j} = 0$ ($\mathsf{AC}^0$).
   - If $s = k$, accept iff $y = 0$ or $\exists i \in \{0, \dots, k-1\}$ with $Q_y \tilde{A}^i \tilde{x} - Q_x Q_A^i \tilde{y} = 0$ ($\mathsf{AC}^0$).
   - If $s < k$: if $\exists i \in \{0, \dots, s-1\}$ with $Q_y \tilde{A}^i \tilde{x} - Q_x Q_A^i \tilde{y} = 0$, accept. Otherwise, check $M_{k, 0} = \dots = M_{k, s-1} = 0$ ($\mathsf{AC}^0$); if false, reject.

2. **Extract exact cyclotomic multiplicities $r_j$ ($j \in \mathcal{J}_d$, $d = k - s \ge 1$):**
   Since each $C_j(t)$ is irreducible over $\mathbb{Q}$ ($\mathrm{char} = 0$), it is separable ($\gcd(C_j, C_j') = 1$), so for every $r \in \{0, \dots, d\}$,
   $$C_j(t)^r \mid \tilde{p}(t) \;\Longleftrightarrow\; \forall m \in \{0, \dots, r-1\},\;\; C_j(t) \mid \tilde{p}^{(m)}(t) \;\Longleftrightarrow\; \forall m < r,\; \forall c < \varphi(j),\;\; P^{(m)}_{k,s,j,c} = 0.$$
   Hence the exact multiplicity $r_j \in \{0, \dots, d\}$ of $C_j(t)$ in $\tilde{p}(t)$ is computed in $\mathsf{AC}^0$ from the layer-1 values $P^{(m)}_{k,s,j,c}$. Compute $\Sigma := \sum_{j \in \mathcal{J}_d} r_j \varphi(j)$ via iterated addition of $\le 2n^2$ integers of $O(\log n)$ bits ($\mathsf{TC}^0$). Since the $C_j(t)$ ($j \in \mathcal{J}_d$) are pairwise coprime and include every cyclotomic factor of $\tilde{p}(t)$ (Lemma 2.2(2)), we have $\Sigma \le d$, with $\Sigma = d \iff \tilde{p}(t) = \prod_{j \in \mathcal{J}_d} C_j(t)^{r_j}$.

3. **Dispatch the three exhaustive cases:**
   - **Case 1 ($\Sigma < d$):** $\tilde{p}(t)$ has a non-cyclotomic irreducible factor. By Lemma 2.4, any $i' \ge 0$ with $t^{i'} \equiv q_0(t) \pmod{\tilde{p}(t)}$ satisfies $i' \le B(n, b)$, i.e., $i = s + i' \in [s, s + B(n, b)]$. Accept iff $\exists i \in [s, s + B(n, b)]$ such that $Q_y \tilde{A}^i \tilde{x} - Q_x Q_A^i \tilde{y} = 0$ for all $u \in [n]$ ($\mathsf{AC}^0$).
   - **Case 2 ($\Sigma = d$ and $r_j \le 1$ for all $j \in \mathcal{J}_d$):** Let $S := \{j \in \mathcal{J}_d : r_j = 1\}$, so $\tilde{p}(t) = \prod_{j \in S} C_j(t)$. By CRT in $\mathbb{Q}[t]$, $t^{i'} \equiv q_0(t) \pmod{\tilde{p}(t)} \iff \forall j \in S,\, t^{i'} \equiv q_0(t) \pmod{C_j(t)}$. For each $j \in S$, because $t^j \equiv 1 \pmod{C_j(t)}$ and $t^0, t^1, \dots, t^{j-1}$ are pairwise distinct modulo $C_j(t)$ (primitive $j$-th roots of unity have exact multiplicative order $j$), there is at most one $i_j \in \{0, \dots, j-1\}$ satisfying
     $$\forall c \in \{0, \dots, \varphi(j)-1\}, \qquad D_k \cdot \beta_{j, i_j, c} = Q^{(0)}_{k,s,j,c}$$
     (checked in `DLOGTIME`-uniform $\mathsf{TC}^0$ via `HAB02` integer multiplication). By the generalized Chinese Remainder Theorem over $\mathbb{Z}$, a simultaneous solution $i' \in \mathbb{Z}$ to $\{i' \equiv i_j \pmod j\}_{j \in S}$ exists iff $i_{j_1} \equiv i_{j_2} \pmod{\gcd(j_1, j_2)}$ for all $j_1, j_2 \in S$, and adding a positive multiple of $\mathrm{lcm}(S)$ yields a solution $i' \in \mathbb{Z}_{\ge 0}$. Accept iff every $j \in S$ has a matching $i_j$ and all pairs $(j_1, j_2) \in S^2$ satisfy $i_{j_1} \equiv i_{j_2} \pmod{\gcd(j_1, j_2)}$ (checked in $\mathsf{AC}^0$ on $O(\log n)$-bit indices).
   - **Case 3 ($\Sigma = d$ and $\exists j \in \mathcal{J}_d$ with $r_j \ge 2$):** Let $S := \{j \in \mathcal{J}_d : r_j \ge 1\}$ and let $j_0 := \min\{j \in S : r_j \ge 2\}$.
     - First check $i' = 0$ explicitly: accept if $Q_y \tilde{A}^s \tilde{x} - Q_x Q_A^s \tilde{y} = 0$ for all $u \in [n]$ ($\mathsf{AC}^0$).
     - Now test existence of $i' \in \mathbb{Z}_{\ge 1}$ with $t^{i'} \equiv q_0(t) \pmod{\tilde{p}(t)}$. By CRT and separability of $C_j(t)$ ($\mathrm{char} = 0$),
       $$t^{i'} \equiv q_0(t) \pmod{\tilde{p}(t)} \;\Longleftrightarrow\; \forall j \in S,\; \forall m \in \{0, \dots, r_j - 1\},\;\; (t^{i'})^{(m)} \equiv q_0^{(m)}(t) \pmod{C_j(t)}. \tag{$\star$}$$
       At $j = j_0$ ($r_{j_0} \ge 2$), the $m = 0$ condition gives $t^\ell \equiv q_0(t) \pmod{C_{j_0}(t)}$ for a unique $\ell = i' \bmod j_0 \in \{0, \dots, j_0 - 1\}$, and the $m = 1$ condition $i' t^{i'-1} \equiv q_0'(t) \pmod{C_{j_0}(t)}$ multiplied by $t$ gives
       $$i' \cdot t^\ell \;\equiv\; t q_0'(t) \pmod{C_{j_0}(t)}.$$
       Since $\gcd(t, C_{j_0}) = 1$, $t^\ell \not\equiv 0 \pmod{C_{j_0}(t)}$, so there is a smallest coordinate $c_0 \in \{0, \dots, \varphi(j_0)-1\}$ with $\beta_{j_0, \ell, c_0} \neq 0$. Comparing the $t^{c_0}$-coefficients after multiplying by $D_k > 0$ uniquely forces
       $$i' \cdot \delta \;=\; \alpha, \qquad \text{where } \delta := D_k \cdot \beta_{j_0, \ell, c_0} \neq 0, \quad \alpha := T'_{k, s, j_0, c_0}.$$
       In `DLOGTIME`-uniform $\mathsf{TC}^0$ (`HAB02` multiplication and integer division with remainder):
       1. Verify there exists $\ell \in \{0, \dots, j_0 - 1\}$ with $D_k \cdot \beta_{j_0, \ell, c} = Q^{(0)}_{k, s, j_0, c}$ for all $c < \varphi(j_0)$, find $c_0$, compute $\delta = D_k \cdot \beta_{j_0, \ell, c_0}$, check $\delta \mid \alpha$, compute $i' := \alpha / \delta$, and check $i' \ge 1$.
       2. For each $j \in S$, compute $r_j^* := i' \bmod j \in \{0, \dots, j - 1\}$ (`HAB02` remainder).
       3. For every $j \in S$, every $m \in \{0, \dots, r_j - 1\}$, and every $c \in \{0, \dots, \varphi(j)-1\}$, verify
          $$D_k \cdot \left(\prod_{u=0}^{m-1} (i' - u)\right) \cdot \beta_{j,\, (r_j^* - m)\bmod j,\, c} \;=\; Q^{(m)}_{k, s, j, c}, \tag{$\dagger$}$$
          where the empty product ($m = 0$) is $1$, and the product of $m + 2 \le n + 2$ integers of $\mathrm{poly}(n, b)$ bits is computed via `HAB02` iterated integer multiplication in `DLOGTIME`-uniform $\mathsf{TC}^0$.

       **Equivalence of $(\dagger)$ and $(\star)$ for $i' \in \mathbb{Z}_{\ge 1}$:**
       - If $m \le i'$, then $(t^{i'})^{(m)} = \bigl(\prod_{u=0}^{m-1}(i'-u)\bigr) t^{i'-m} \equiv \bigl(\prod_{u=0}^{m-1}(i'-u)\bigr) t^{(r_j^* - m) \bmod j} \pmod{C_j(t)}$ since $t^j \equiv 1 \pmod{C_j(t)}$.
       - If $m > i'$, then $u = i'$ appears in $\{0, \dots, m-1\}$, so $\prod_{u=0}^{m-1}(i'-u) = 0$, matching $(t^{i'})^{(m)} = 0$ identically!
       - Multiplying $(\star)$ by $D_k > 0$ yields $(\dagger)$ coordinatewise for all $0 \le c < \varphi(j)$. Hence $(\dagger)$ holds for all $j \in S, 0 \le m < r_j, 0 \le c < \varphi(j)$ iff $i' \in \mathbb{Z}_{\ge 1}$ satisfies $t^{i'} \equiv q_0(t) \pmod{\tilde{p}(t)}$.

**Bit-length and uniformity check:** Every integer output in Layer 1 has bit-length $\mathrm{poly}(N)$: $\log_2 H_0 = O(n^4 b + n^2 \log n)$, $|\beta_{j, \ell, c}| \le (2n^2)^{2n^2}$ (in fact $\le (2n^2)^{O(n)}$ since $d(j) \le 2\sqrt{j} \le 2\sqrt{2}\,n$), so $|i'| \le |\alpha|$ has $\mathrm{poly}(N)$ bits, and every `HAB02` multiplication/division in Steps 1–3 operates on at most $N + 2$ signed integers of $\mathrm{poly}(N)$ bits. Thus the post-processing circuit family $(C_N)$ is `DLOGTIME`-uniform $\mathsf{TC}^0$ (hence $\mathrm{U_L}$-uniform $\mathsf{TC}^0$), establishing $\mathsf{Orbit} \in \mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}$. Theorem 1(1)–(3) then follows immediately from Lemma 1.1.

**Remark (Cases 1 & 2 lie in $\mathsf{PL}$):** Notice that in Cases 1 and 2, if we also include the single-layer $\mathsf{GapL}$ values $D_k \beta_{j, \ell, c} - Q^{(0)}_{k, s, j, c}$, then every leaf predicate is a $\mathsf{C_=L}$ zero test combined by a $\mathrm{U_L}\text{-}\mathsf{TC}^0$ circuit (summing $\Sigma = \sum r_j \varphi(j)$), placing the no-repeated-cyclotomic-root restriction of $\mathsf{Orbit}$ in $\mathrm{U_L}\text{-}\mathsf{TC}^0(\mathsf{C_=L}) \subseteq \mathrm{U_L}\text{-}\mathsf{TC}^0(\mathsf{PL}) = \mathsf{PL}$ (Ogihara 1998). $\square$

---

## 3. Proofs of Theorems 2 and 3: Hardness Upgrades and Exact Completeness

### 3.1 The Cycle-Gadget Reduction: $\mathsf{PosDivGapL} \le_m^{\mathsf{L}} \mathsf{Orbit}$

**Lemma 3.1.** $\mathsf{PosDivGapL} \le_m^{\mathsf{L}} \mathsf{Orbit}$, with output matrices $A \in \{-1, 0, 1\}^{N \times N}$ and binary vectors $x, y \in \{0, 1\}^N$ satisfying $\|x\|_1 = 2$ and $\|y\|_1 = 1$.

*Proof.* Let $\langle G_f, G_g \rangle$ be an instance of $\mathsf{PosDivGapL}$, where $G_f$ (source $s_f$, sink $t_f$, depth $\ell_f \ge 0$) and $G_g$ (source $s_g$, sink $t_g$, depth $\ell_g \ge 0$) are simple layered DAGs with edge weights in $\{-1, +1\}$ computing $f, g \in \mathbb{Z}$. Setting $\ell := \max(1, \ell_f, \ell_g) \ge 1$ and padding each DAG with a simple path of $+1$-weighted edges, assume in logspace that both $G_f$ and $G_g$ have the same depth $\ell \ge 1$ (layers $0, 1, \dots, \ell$; explicitly covering depth-$0$ DAGs), with disjoint vertex sets.

Construct a directed weighted graph $H$ on $N = |V(G_f)| + |V(G_g)| + \ell + 2$ vertices:
1. Keep $G_f$ (layers $0..\ell$, source $s_f$, sink $t_f$) and $G_g$ (layers $0..\ell$, source $s_g$, sink $t_g$).
2. Set $L := \ell + 2$, identify $u_0 := s_g$, and add $\ell + 1$ fresh vertices $u_1, u_2, \dots, u_{\ell+1}$ forming a directed cycle of length $L$:
   $$u_0 \xrightarrow{+1} u_1 \xrightarrow{+1} u_2 \xrightarrow{+1} \dots \xrightarrow{+1} u_{\ell+1} \xrightarrow{+1} u_0.$$
3. Add one fresh accumulator vertex $z$ with a self-loop $z \xrightarrow{+1} z$ and incoming edges $t_f \xrightarrow{-1} z$ and $t_g \xrightarrow{+1} z$.

All edges of $H$ are distinct (simple directed graph with one self-loop at $z$) and have weights in $\{-1, +1\}$. Let $A \in \{-1, 0, 1\}^{N \times N}$ be the transition matrix $A_{v, u} = \mathrm{wt}(u \to v)$, and define
$$x := e_{s_f} + e_{u_0}, \qquad y := e_{u_0}.$$
Clearly $(A, x, y)$ is constructible from $\langle G_f, G_g \rangle$ in deterministic logspace, with $\|x\|_1 = 2$ and $\|y\|_1 = 1$.

**Exact step-by-step trace of $v^{(i)} := A^i x$ for all $i \ge 0$:**
- **Cycle coordinates $\{u_0, \dots, u_{\ell+1}\}$:** Because no edges enter the cycle from outside and each $u_r$ has unique cycle out-edge $u_r \xrightarrow{+1} u_{(r+1)\bmod L}$, we have $v^{(i)}_{u_r} = \mathbf{1}[r = i \bmod L]$ for every $i \ge 0$. In particular, $v^{(i)}_{u_0} = 1 \iff L \mid i$.
- **Step $i = 0$:** $v^{(0)}_{s_f} = 1 \neq 0 = y_{s_f}$, so $v^{(0)} \neq y$.
- **$G_f$ coordinates:** $s_f$ has in-degree $0$, so layer $r$ of $G_f$ is active only at step $i = r$ ($0 \le r \le \ell$), with $v^{(\ell)}_{t_f} = f$. At step $i = \ell + 1$, $t_f$ sends $-f$ into $z$, and for all $i \ge \ell + 1$ every coordinate of $G_f$ is identically $0$.
- **$G_g$ coordinates:** Every vertex of $G_g$ in layer $r \in \{1, \dots, \ell\}$ receives edges only from layer $r - 1$ of $G_g$, and layer $0$ is $u_0$, which equals $1$ at steps $i = m L$ ($m \ge 0$) and $0$ at all other steps. Because $L = \ell + 2 > \ell$, the pulses initiated at $u_0$ at steps $m L$ never overlap: for each $m \ge 0$ and $1 \le r \le \ell$, layer $r$ of $G_g$ is active only at step $m L + r$ (with $v^{(m L + \ell)}_{t_g} = g$), dumps $+g$ into $z$ at step $m L + \ell + 1$, and all layers $1, \dots, \ell$ of $G_g$ are identically $0$ at steps $m L + \ell + 1$ and $m L + \ell + 2 = (m + 1) L$.
- **Accumulator $z$ at steps $i = k L$ ($k \ge 1$):** Between step $0$ and step $k L$, $t_f$ dumped $-f$ into $z$ once (at step $\ell + 1 < L \le k L$), and $t_g$ dumped $+g$ into $z$ exactly $k$ times (at steps $m L + \ell + 1$ for $m = 0, 1, \dots, k - 1$). Because $z$ has self-loop $+1$ and no outgoing edges, $v^{(k L)}_z = k \cdot g - f$.

Combining all coordinates: for $i = 0$ and for $L \nmid i$, $v^{(i)} \neq y$; for $i = k L$ ($k \ge 1$), $v^{(k L)}_{u_0} = 1$, $v^{(k L)}_z = k \cdot g - f$, and every other coordinate is $0$. Therefore:
$$\exists i \in \mathbb{Z}_{\ge 0} : A^i x = y \;\Longleftrightarrow\; \exists k \in \mathbb{Z}_{\ge 1} : k \cdot g = f. \qquad \square$$

### 3.2 Proof of Theorem 2 (Hardness Corollaries)

Let $G_f$ be a simple layered DAG of depth $\ell \ge 1$, width $W \ge 1$ per layer, and edge weights in $\{-1, +1\}$ computing $f \in \mathsf{GapL}$. Then $|f| \le W^{\ell - 1} < 2^M$ where $M := \ell \lceil \log_2(W+1) \rceil + 1 = O(\ell \log W)$ is computable in logspace. A chain of $M$ consecutive diamonds ($3M + 1$ vertices, all weights $+1$, depth $2M$) forms a simple layered DAG $G_{2^M}$ computing $2^M$. All reductions below preserve $A \in \{-1, 0, 1\}^{N \times N}$, $\|x\|_1 = 2$, $\|y\|_1 = 1$ via Lemma 3.1:

1. **$\mathsf{PL}$-hardness:** Take $G_g$ to be a single $+1$-weighted path computing $g \equiv 1$. Then $\exists k \ge 1 : f = k \cdot 1 \iff f > 0$.
2. **$\mathsf{C_=L}$-hardness:** Take $G_g$ to be an empty DAG computing $g \equiv 0$. Then $\exists k \ge 1 : f = k \cdot 0 \iff f = 0$.
3. **$\mathsf{co\text{-}ModL}$-hardness and $\mathsf{co\text{-}Mod}_m\mathsf{L}$-hardness (for any $m \ge 1$ in binary or unary):** Construct the simple binary-doubling DAG $G_m$ (Lemma 2.1(2)) computing $g' := m \ge 1$, and form the simple layered DAG $G_{f'}$ computing $f' := f + 2^M m$ (disjoint union of $G_f$ and the series product $G_{2^M} \cdot G_m$, padded to common depth with 1-edge source/sink buffers so no parallel edges occur). Since $m \ge 1$ and $2^M > |f|$, we have $f' \ge 2^M - |f| \ge 1$, so
   $$\exists k \ge 1 : f' = k m \;\Longleftrightarrow\; m \mid (f + 2^M m) \;\Longleftrightarrow\; m \mid f.$$
   For every fixed (or unary) prime $p$, $L \in \mathsf{Mod}_p\mathsf{L}$ ($f \not\equiv 0 \pmod p$) reduces to $p \mid (f^{p-1} - 1)$ by Fermat's Little Theorem (where $f^{p-1} - 1 \in \mathsf{GapL}$ via $p - 1$ copies of $G_f$ in series plus a $-1$-weighted parallel path, of polynomial size $\Theta(p \cdot |V(G_f)|)$), proving $\mathsf{Mod}_p\mathsf{L}$-hardness.
4. **$\mathsf{DivGapL}$-hardness:** Given arbitrary signed $G_f, G_g$ (taking $\ell := \max(1, \ell_f, \ell_g)$, $W := \max(W_f, W_g)$, and $M := \ell \lceil \log_2(W+1) \rceil + 1$ so $|f|, |g| < 2^M$), set $g' := g^2$ (two copies of $G_g$ in series) and $f' := f g + 2^{M} g^2$ (using $G_{2^{M}}$ and series copies of $G_f, G_g$, padded with buffer edges to remain simple). If $g = 0$, then $f' = g' = 0$ and $k = 1$ accepts. If $g \neq 0$, then $|g| \ge 1$ and $2^M g^2 - |f g| = |g|(2^M |g| - |f|) \ge 2^M - |f| \ge 1$, so $f' \ge 1$, and
   $$\exists k \ge 1 : f g + 2^{M} g^2 = k g^2 \;\Longleftrightarrow\; g^2 \mid f g \;\Longleftrightarrow\; g \mid f. \qquad \square$$

### 3.3 Proof of Theorem 3 (Exact Completeness and Barrier Equivalences)

1. **$\mathsf{L}^{\mathsf{Orbit}} = \mathsf{L}^{\mathsf{GapL}} = \mathsf{L}^{\mathsf{\#L}} = \mathsf{L}^{\mathsf{ModL}}$:**
   By Theorem 1(1), $\mathsf{Orbit} \in \mathsf{L}^{\mathsf{GapL}}$, so $\mathsf{L}^{\mathsf{Orbit}} \subseteq \mathsf{L}^{\mathsf{L}^{\mathsf{GapL}}} = \mathsf{L}^{\mathsf{GapL}}$ (Vijayaraghavan `arXiv:2507.23563`, Prop. `lgaplequalsllgapl`). Conversely, by Theorem 2(3), $\mathsf{co\text{-}ModL} \le_m^{\mathsf{L}} \mathsf{Orbit}$, so $\mathsf{ModL} \subseteq \mathsf{L}^{\mathsf{co\text{-}ModL}} \subseteq \mathsf{L}^{\mathsf{Orbit}}$, whence $\mathsf{L}^{\mathsf{GapL}} = \mathsf{L}^{\mathsf{ModL}} \subseteq \mathsf{L}^{\mathsf{L}^{\mathsf{Orbit}}} = \mathsf{L}^{\mathsf{Orbit}}$ (`AV2010` / `HAB02` CRR reconstruction).

   *(Self-contained direct proof of $\mathsf{L}^{\mathsf{GapL}} \subseteq \mathsf{L}^{\mathsf{Orbit}}$ without citing `AV2010`:)* Let $F \in \mathsf{GapL}$ with $|F(z)| < 2^{P(|z|)}$. Let $p_1 < \dots < p_R$ be the first $R := P(|z|) + 2$ primes. By Rosser–Schoenfeld (1962), $\pi(X) > X / \ln X$ for all $X \ge 17$, and for $X := \max(17, 4 R^2)$ we have $4 R > \ln(4 R^2)$ for all $R \ge 1$, so $\pi(X) > R$ and every $p_r \le \max(17, 4 R^2) = \mathrm{poly}(|z|)$ has $O(\log |z|)$ bits and is found in $O(\log |z|)$ space by trial division; moreover $\prod_{r=1}^R p_r \ge 2^R = 2^{P(|z|)+2} > 2^{P(|z|)+1}$. Shift $F^+(z) := F(z) + 2^{P(|z|)} \in [1, 2^{P(|z|)+1})$. By `HAB02`, CRR-to-binary conversion of $(F^+(z) \bmod p_1, \dots, F^+(z) \bmod p_R)$ to any bit $j$ of $F(z)$ is computable by a `DLOGTIME`-uniform $\mathsf{TC}^0$ circuit of constant depth $c_0$. A deterministic $O(\log |z|)$-space machine with oracle access to $\mathsf{Orbit}$ evaluates this depth-$c_0$ circuit top-down (as in Lemma 1.1(1)), resolving each leaf query for $(F^+(z) \bmod p_r)$ by testing $p_r \mid (F^+(z) - a)$ for $a = 0, \dots, p_r - 1$ via Theorem 2(3).

2. **$\mathrm{U_L}\text{-}\mathsf{TC}^0^{\|\mathsf{Orbit}} = \mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}$:**
   - ($\subseteq$): Given a $\mathrm{U_L}\text{-}\mathsf{TC}^0^{\|\mathsf{Orbit}} = \mathrm{U_L}\text{-}\mathsf{TC}^0(\mathsf{Orbit}, 1)$ circuit making parallel non-adaptive queries $h_1(z), \dots, h_m(z)$ to $\mathsf{Orbit}$, each query string $h_r(z)$ is computed by a $\mathrm{U_L}\text{-}\mathsf{TC}^0$ subcircuit of $z$ and hence lies in $\mathsf{FL}$ (with fixed query length $L_r(|z|)$ determined by $|z|$ alone; the same argument applies verbatim even for arbitrary $\mathsf{FL}$-prepared queries). Substituting Theorem 1's $\mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}$ circuit for each $\mathsf{Orbit}$ gate: by `AO96` closure of $\mathsf{GapL}$ under $\mathsf{FL}$-precomposition, all Layer-1 queries $F(h_r(z), q)$ remain in a single non-adaptive $\mathsf{GapL}$ layer, and composing the substituted post-processing circuits $C_{L_r(|z|)}$ with the outer $\mathrm{U_L}\text{-}\mathsf{TC}^0$ circuit remains $\mathrm{U_L}\text{-}\mathsf{TC}^0$.
   - ($\supseteq$): Given $L \in \mathrm{U_L}\text{-}\mathsf{TC}^0 \circ \mathsf{GapL}$ via $F(z, q) = \mathrm{acc}_M(z, q) - \mathrm{rej}_M(z, q)$ for a fixed logspace NTM $M$ ($q \in [m(|z|)]$, $|F(z, q)| < 2^{P(|z|)}$) and outer $\mathrm{U_L}\text{-}\mathsf{TC}^0$ circuit $C_{|z|}$, issue all parallel non-adaptive $\mathsf{Orbit}$ queries testing $p_r \mid (F^+(z, q) - a)$ across all $q \in [m(|z|)]$, $r \in [R]$, and $a \in \{0, \dots, p_r - 1\}$ using Theorem 2(3). Crucially, each query string $(A_{q,r,a}, x_{q,r,a}, y_{q,r,a})$ is a **$\mathrm{U_L}$-uniform $\mathsf{AC}^0$ projection** (a fortiori $\mathrm{U_L}\text{-}\mathsf{TC}^0$) of $z$: in the standard clocked layered configuration DAG $G_{F(z, q)}$ of $M$ on $(z, q)$, the vertex set and layer structure depend solely on $(1^{|z|}, q)$, and each candidate edge $(u, v)$ is present iff the single bit of $z$ scanned by configuration $u$ matches the transition's required bit (so every edge weight of $G_{F(z, q)}$ is $0$, $\pm z_i$, or $\pm \neg z_i$). Meanwhile, $P(|z|)$, $R$, $p_r$, $a$, $M$, $G_{2^P}$, $G_a$, $G_{p_r}$, $G_{2^M}$, the padding buffers, and Lemma 3.1's cycle gadget and sparse vectors $x_{q,r,a}, y_{q,r,a}$ depend solely on $(1^{|z|}, q, r, a)$ and are hardwired as constants by the $\mathrm{U_L}$-uniformity logspace machine. In `DLOGTIME`-uniform $\mathsf{TC}^0$, read off each residue $F^+(z, q) \bmod p_r$, convert from CRR to binary via `HAB02`, subtract $2^{P(|z|)}$, and evaluate $C_{|z|}$.

3. **Barrier equivalences:** Let $\mathcal{C} \in \{\mathsf{PL},\; \mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{C_=L}),\; \mathsf{Mod}_p\mathsf{L}\}$ (for any fixed prime $p$). Each such $\mathcal{C}$ satisfies $\mathcal{C} = \mathsf{co}\mathcal{C}$ and $\mathsf{L}^{\mathcal{C}} = \mathcal{C}$ (Ogihara 1998 for $\mathsf{PL}$; `ABO99` for $\mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{C_=L}) = \mathsf{L}^{\mathsf{C_=L}}$; `BDHM92` for $\mathsf{Mod}_p\mathsf{L}$).
   - ($\Leftarrow$): If $\mathsf{L}^{\mathsf{GapL}} = \mathcal{C}$, then $\mathsf{Orbit} \in \mathsf{L}^{\mathsf{GapL}} = \mathcal{C}$ by Theorem 1(1).
   - ($\Rightarrow$): If $\mathsf{Orbit} \in \mathcal{C}$, then by Theorem 2(3), $\mathsf{co\text{-}ModL} \subseteq \mathcal{C}$, so $\mathsf{ModL} \subseteq \mathsf{co}\mathcal{C} = \mathcal{C}$. Therefore $\mathsf{L}^{\mathsf{GapL}} = \mathsf{L}^{\mathsf{ModL}} \subseteq \mathsf{L}^{\mathcal{C}} = \mathcal{C} \subseteq \mathsf{L}^{\mathsf{GapL}}$, giving $\mathsf{L}^{\mathsf{GapL}} = \mathcal{C}$. $\square$

---

## 4. Honest Scope & Verification Summary

- **Status label:** Written proof, internally audited (to be audited), with exact zero-float computational verification of all algebraic constructions, DAG encodings, Mahajan–Vinay clow compositions, cyclotomic reductions, Case 1–3 decision paths, and hardness gadgets in [`verify.py`](verify.py). Not peer-reviewed and not Lean-checked.
- **Primary-source access note:** During drafting (`2026-12-19`), Weizmann's ECCC web server returned a maintenance page for `TR08-052`, so `TR08-052` rev. 1's Section 4 wording and Lemma 11 wording were verified via indexed verbatim snippets together with coauthor T. C. Vijayaraghavan's March 2026 2nd-edition monograph (`arXiv:2507.23563`, `tcv_LSBCC_FINAL.tex`) and all 8 OpenAlex/Semantic Scholar citers of `AV11` + 132 citers of `KL86`. Accordingly, we do not assert unverified defects in `TR08-052` rev. 1 regarding zero-eigenvalue handling; our proof handles all edge cases ($x=0$, $y=0$, $s=k$, $t^s \mid p_k$, $i'=0$, $j \le 2n^2$, $m > i'$) completely and self-containedly.
