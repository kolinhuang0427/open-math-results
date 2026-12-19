# Proof: Commutator-Ideal Nilpotency and Radical Hardness Conditions for the Noncommutative Determinant

- **Target:** [`targets/chien-1101.1169-radical-det-hardness/TARGET.md`](TARGET.md)
- **Primary Source:** Steve Chien, Prahladh Harsha, Alistair Sinclair, and Srikanth Srinivasan, *"Almost Settling the Hardness of Noncommutative Determinant"*, `arXiv:1101.1169v1` (*STOC 2011*), `smalldet.tex`, Section 6 (*Discussion*, ll. 866–874) and Appendix B (*Computing the determinant over a given algebra*, ll. 968–1031).
- **Exact Verbatim Problem Addressed:**
  > *"Theorem `thm_det_algo` shows that even when given the algebra $A$ as input, the determinant remains efficiently computable as long as $A/R(A)$ is commutative and $A$ has bounded nilpotence index. How close is this to being a characterization of algebras over which the determinant is polynomial-time computable (under reasonable complexity assumptions) when the algebra is part of the input? More generally, can one come up with suitable conditions on the radical $R(A)$ under which computing the determinant over $A$ is hard even when $A/R(A)$ is commutative?"*
- **Explicit Scope, Prior-Art Contrast, & Non-Claims:**
  - This work settles the **input-algebra radical problem** (`smalldet.tex` §6 ll. 866–874 and Appendix B ll. 968–1031) and closes the follow-up upper-bound gap left open in **Bläser (`ECCC TR12-142` / *ICALP 2013*, `doi:10.1007/978-3-642-39206-1_15`, §1 & §6)**:
    - *Prior art contrasted explicitly:* Bläser `TR12-142` Theorem 5 (*ICALP 2013*) already proved `#P`-hardness (char $0$) / `Mod_p P`-hardness (char $p$) when the commutator ideal $\mathrm{com}(A) = I(A)$ has nilpotency index $\ge 3m/2$ (and hence also for $\Theta(n^\epsilon)$ via trivial diagonal-$1$ padding), while Bläser `TR12-142` Theorem 7 gave an $n^{O(r)}$ algorithm **over perfect fields** using Wedderburn–Malcev $A = B \oplus \mathrm{rad}(A)$ and a strictly larger *complete ideal of noncommuting elements* $J$ ($B + Z(A) + J = A$), explicitly leaving open in §6 whether $J$ can be replaced by $\mathrm{com}(A)$ itself (noting *"there is no analogue of Wedderburn's theorem for the radical"*).
    - *New contributions:* (i) **Theorem 1** bypasses the non-existence of a Wedderburn complement for the radical via an exact cocycle-defect telescoping identity over $C^{\otimes (t+1)}$, removing **both** Bläser Theorem 7's perfect-field requirement and its larger ideal $J$ to achieve $(n D)^{O(k(A))}$ directly for $k(A) = \mathrm{nil}(I(A))$ over *every* field $\mathbb{F}$, strictly separating $k(A) = 2$ from $\mathrm{nil}(J) \ge d \to \infty$ on the explicit local algebra $W_d(\mathbb{F})$ (Corollary 1.3); (ii) **Theorem 2** establishes `#W[1]`-hardness, **`W[1]`-hardness and `NP`-hardness even for decision $\det_A(M') \neq 0$**, and an **$(n D)^{\Omega(k/\log k)}$ ETH lower bound** matching Theorem 1 up to a $\log k$ factor; (iii) **Theorem 3** provides a direct subquotient-lifting $M_2$-chain reduction complementing Bläser `TR12-142` Theorem 5 across three concrete local families ($A/R(A) \cong \mathbb{F}$, including linear-dimension $L_{m+1}$ and 2-generator quantum plane $Q_{m+1}$); and (iv) **Theorem 4** gives a 100% self-contained `#k-CLIQUE` / `#PartHom(H, G)` full-algebra identity (all signs $+1$).
  - **Not claimed:** The fixed-dimension characteristic-$0$ ($\mathbb{Q}$) dichotomy (`smalldet.tex` §6 ll. 859–864) was previously resolved by Bläser (`ECCC TR12-142` / *ICALP 2013*) and Gentry (`ECCC TR14-105` / *CCC 2014*), and is explicitly outside our scope. Modifications of Godsil–Gutman permanent estimators for matrix algebras (`smalldet.tex` §6 ll. 851–857) and a complete dichotomy for all intermediate input-algebra families with unbounded $k(A)$ lacking a distinguished chain are not claimed.
- **Exact Zero-Float Verification:** [`verify.py`](verify.py) (`PASS` under `.venv/bin/python -B -W error -u`; AST confirms zero `float`/`complex` constants and zero `/` operators).

---

## 1. Preliminaries & Definitions

Let $\mathbb{F}$ be an arbitrary field, and let $A$ be a finite-dimensional associative $\mathbb{F}$-algebra of dimension $D = \dim_{\mathbb{F}} A$, presented as input via a basis $\{a_1, \dots, a_D\}$ and structure constants $a_i a_j = \sum_{\ell=1}^D \gamma_{ij}^\ell a_\ell$ ($\gamma_{ij}^\ell \in \mathbb{F}$). For an $n \times n$ matrix $M = (M_{ij}) \in M_n(A)$, its **Cayley determinant** is
$$\det_A(M) \;:=\; \sum_{\sigma \in S_n} \mathrm{sgn}(\sigma)\, M_{1, \sigma(1)} M_{2, \sigma(2)} \cdots M_{n, \sigma(n)} \;\in\; A.$$

If $A$ is unital, set $\tilde A := A$ (with $1_{\tilde A} = 1_A$). If $A$ is non-unital, define its **unitization** $\tilde A := \mathbb{F} \cdot 1_{\tilde A} \oplus A$ of dimension $D + 1$ with $(\alpha \cdot 1 + x)(\beta \cdot 1 + y) = \alpha\beta \cdot 1 + (\alpha y + \beta x + xy)$. Note that $\det_{\tilde A}(M) = \det_A(M) \in A \subseteq \tilde A$ for every $M \in M_n(A)$.

**Definition 1.1 (Commutator Ideal and Commutator-Ideal Nilpotency Index).**
Let $[a, b] := ab - ba$ for $a, b \in A$. The **commutator ideal** of $A$ is the two-sided ideal
$$I(A) \;:=\; \langle [A, A] \rangle_A \;=\; \tilde A [A, A] \tilde A \;\subseteq\; A.$$
(When $A$ is unital, $I(A) = A [A, A] A$; when $A$ is non-unital, $[\tilde A, \tilde A] = [A, A]$, so $I(\tilde A) = I(A)$.)
The **commutator-ideal nilpotency index** $k(A) \in \{1, 2, \dots, D\} \cup \{\infty\}$ is the least integer $k \ge 1$ such that $I(A)^k = \{0\}$, or $k(A) = \infty$ if $I(A)$ is not nilpotent. (By convention $I(A)^1 = I(A)$, so $k(A) = 1 \iff A$ is commutative.)

**Proposition 1.2 (Comparison with Radical Nilpotency Index $d(A)$).**
Let $R(A)$ be the Jacobson radical of $A$ and $d(A)$ the least $d \ge 1$ with $R(A)^d = \{0\}$.
1. $k(A) < \infty$ if and only if $A / R(A)$ is commutative.
2. Whenever $A / R(A)$ is commutative, $I(A) \subseteq R(A)$ and therefore $k(A) \le d(A)$.
3. Given structure constants of $A$, a basis of $I(A)$ and the exact value $k(A)$ are computable by pure linear algebra over $\mathbb{F}$ in $O(D^5)$ field operations (and bit-polynomial time $\mathrm{poly}(D, b)$ over $\mathbb{Q}$ or $\mathbb{F}_q$), without computing $R(A)$ or a Wedderburn–Malcev decomposition.

*Proof.*
(1)–(2) If $A/R(A)$ is commutative, then $[A, A] \subseteq R(A)$; since $R(A)$ is a two-sided ideal, $I(A) = \tilde A [A, A] \tilde A \subseteq R(A)$, so $I(A)^{d(A)} \subseteq R(A)^{d(A)} = \{0\}$ and $k(A) \le d(A) < \infty$. Conversely, if $I(A)^k = \{0\}$, then $I(A)$ is a nilpotent two-sided ideal, hence $I(A) \subseteq R(A)$; thus $A/R(A)$ is a quotient of the commutative algebra $A/I(A)$, hence commutative.
(3) Form the span of all $\binom{D}{2}$ commutators $[a_i, a_j]$ and repeatedly close under left and right multiplication by $a_1, \dots, a_D$ via Gaussian elimination (at most $D$ dimension increments, each multiplying $\le D$ basis vectors by $D$ generators in $O(D^4)$ ops $\implies O(D^5)$ total). Then compute bases of $I(A)^2, I(A)^3, \dots$ until either $I(A)^k = \{0\}$ (stopping at $k \le D$) or $I(A)^{r+1} = I(A)^r \neq \{0\}$ ($k(A) = \infty$). Over $\mathbb{Q}$, Bareiss/Edmonds Gaussian elimination keeps all intermediate bit-lengths $\mathrm{poly}(D, b)$. $\square$

---

## 2. Theorem 1: Polynomial-Time Determinant Algorithm for Bounded $k(A)$

We first prove an exact noncommutative product expansion that holds in *every* unital associative algebra over *every* field $\mathbb{F}$ (arbitrary characteristic, no subalgebra complement $B \subseteq A$ required).

### Lemma 1.1 (Exact Left-to-Right Cocycle-Defect Telescoping Identity)
Let $\tilde A$ be a unital associative $\mathbb{F}$-algebra and $I \trianglelefteq \tilde A$ a two-sided ideal such that $C := \tilde A / I$ is commutative and $I^k = \{0\}$ ($k \ge 1$). Fix any $\mathbb{F}$-linear section $\iota : C \to \tilde A$ with $\iota(1_C) = 1_{\tilde A}$ (so $\tilde A = \iota(C) \oplus I$), and define the $\mathbb{F}$-bilinear **2-cocycle**
$$\omega(u, v) \;:=\; \iota(u)\,\iota(v) - \iota(uv) \;\in\; I \qquad (u, v \in C).$$
Given $a_1, \dots, a_n \in \tilde A$, write $a_j = \iota(u_j) + r_j$ with $u_j \in C$ and $r_j \in I$. For $1 \le p \le q \le n$, set $P(p, q) := a_p a_{p+1} \cdots a_q$, $S(p, q) := \iota(u_p u_{p+1} \cdots u_q)$ (with $P(p, p-1) = S(p, p-1) := 1_{\tilde A}$), and for $1 \le p \le j \le n$, define
$$E(p, j) \;:=\; \omega(u_p \cdots u_{j-1},\; u_j) \;+\; \iota(u_p \cdots u_{j-1})\, r_j \;\in\; I.$$
Then:
1. For every $1 \le p \le n$,
   $$P(p, n) \;=\; S(p, n) \;+\; \sum_{j = p}^{n} E(p, j)\, P(j + 1, n).$$
2. Iterating (1) $k$ times yields the exact closed-form identity
   $$P(1, n) \;=\; \sum_{t = 0}^{k - 1} \;\; \sum_{1 \le j_1 < j_2 < \dots < j_t \le n} E(1, j_1)\, E(j_1 + 1, j_2) \cdots E(j_{t-1} + 1, j_t)\, S(j_t + 1, n),$$
   where the $t = 0$ summand is $S(1, n)$ and $j_0 := 0$.

*Proof.*
(1) For each $j \in \{p - 1, p, \dots, n\}$, set $T_j := S(p, j)\, P(j + 1, n)$. Then $T_{p-1} = 1_{\tilde A} \cdot P(p, n) = P(p, n)$ and $T_n = S(p, n) \cdot 1_{\tilde A} = S(p, n)$. For every $j \in \{p, \dots, n\}$, letting $w := u_p \cdots u_{j-1} \in C$ (so $w = 1_C$ when $j = p$ and $S(p, j-1) = \iota(w)$):
$$\begin{aligned}
T_{j-1} - T_j
&= S(p, j-1)\, a_j\, P(j+1, n) - S(p, j)\, P(j+1, n) \\
&= \Big(\iota(w)\,\big(\iota(u_j) + r_j\big) - \iota(w u_j)\Big)\, P(j+1, n) \\
&= \Big(\omega(w, u_j) + \iota(w)\, r_j\Big)\, P(j+1, n)
= E(p, j)\, P(j+1, n).
\end{aligned}$$
Summing $T_{j-1} - T_j$ from $j = p$ to $n$ telescopes to $P(p, n) - S(p, n) = \sum_{j=p}^n E(p, j)\, P(j+1, n)$.

(2) By induction on $r \ge 1$, iterating (1) gives
$$P(1, n) = \sum_{t = 0}^{r - 1} \sum_{1 \le j_1 < \dots < j_t \le n} \left(\prod_{q=1}^t E(j_{q-1}+1, j_q)\right) S(j_t + 1, n) \;+\; \sum_{1 \le j_1 < \dots < j_r \le n} \left(\prod_{q=1}^r E(j_{q-1}+1, j_q)\right) P(j_r + 1, n).$$
Indeed, $r = 1$ is (1) at $p = 1$, and substituting (1) at $p = j_r + 1$ into $P(j_r + 1, n)$ (noting $P(n + 1, n) = 1_{\tilde A} = S(n + 1, n)$ produces empty sum for $j_r = n$) advances $r$ to $r + 1$. Setting $r = k$, each factor $E(j_{q-1}+1, j_q)$ belongs to $I$, so every $k$-fold product lies in $I^k = \{0\}$, killing the remainder identically. $\square$

### Theorem 1.2 (Deterministic Division-Free Algorithm in $(n D)^{O(k(A))}$ Time)
There exists a deterministic algorithm which, given the structure constants of an arbitrary finite-dimensional associative algebra $A$ of dimension $D$ over any field $\mathbb{F}$ (arbitrary characteristic) with finite commutator-ideal nilpotency index $k = k(A)$ and an $n \times n$ matrix $M \in M_n(A)$, computes $\det_A(M)$ using
$$O\!\left(k \cdot n^{2k + 2} \cdot (D + 1)^{2k}\right) \;=\; (n D)^{O(k)}$$
field operations (and bit-polynomial time $\mathrm{poly}((n D)^k, b)$ when $\mathbb{F} = \mathbb{Q}$ or $\mathbb{F} = \mathbb{F}_q$ with input bit-length $b$). In particular, for every constant $k = O(1)$, $\det_A(M)$ is computable in deterministic polynomial time $\mathrm{poly}(n, D, b)$, regardless of the radical nilpotency index $d(A) \le D$ or the nilpotency index of any Bläser complete ideal $J \supseteq I(A)$.

*Proof.*
Adjoin $1_{\tilde A}$ if $A$ is non-unital (so $\tilde D := \dim \tilde A \le D + 1$, $I := I(\tilde A) = I(A)$, $I^k = 0$). Compute a basis of $I$ and exact $k$ via Proposition 1.2(3). Extend a basis of $I$ to a basis $\{v_0, v_1, \dots, v_{c-1}\}$ of a vector-space complement with $v_0 := 1_{\tilde A}$ (possible unless $1_{\tilde A} \in I$, which implies $I = \tilde A$ and $\tilde A = 0$ since $I^k = 0$), defining the linear section $\iota : C = \tilde A / I \to \tilde A$ with $\iota(1_C) = 1_{\tilde A}$ ($c := \dim C \le \tilde D$). Invert the $\tilde D \times \tilde D$ change-of-basis matrix once to precompute the commutative multiplication table of $C$, the bilinear cocycle $\omega(e_a, e_b) \in I$, and the unique decompositions $M_{i, j} = \iota(u_{i, j}) + r_{i, j}$ ($u_{i, j} \in C, r_{i, j} \in I$).

For each $(j, c_0) \in [n]^2$ and basis vector $e_a \in C$ ($0 \le a < c$), precompute the element
$$E_{j, c_0}(e_a) \;:=\; \omega(e_a, u_{j, c_0}) + \iota(e_a)\, r_{j, c_0} \;\in\; I.$$
By $\mathbb{F}$-linearity, $E(p, j)$ along a permutation $\sigma$ with $\sigma(j) = c_0$ equals $E_{j, c_0}\!\left(\prod_{i = p}^{j-1} u_{i, \sigma(i)}\right)$.

Apply Lemma 1.1(2) to $a_i := M_{i, \sigma(i)}$ for every $\sigma \in S_n$ and swap the summation order:
$$\det_A(M) \;=\; \sum_{t = 0}^{k - 1} \;\; \sum_{1 \le j_1 < \dots < j_t \le n} \;\; \sum_{\substack{(c_1, \dots, c_t) \in [n]^t \\ \text{pairwise distinct}}} \;\; \sum_{\substack{\sigma \in S_n \\ \sigma(j_q) = c_q\;\forall q}} \mathrm{sgn}(\sigma) \left(\prod_{q=1}^t E_{j_q, c_q}\!\big(W_q(\sigma)\big)\right) \iota\!\big(W_{t+1}(\sigma)\big),$$
where the remaining $n - t$ rows $R_{\mathrm{rem}} = (r_1 < \dots < r_{n-t}) := [n] \setminus \{j_1, \dots, j_t\}$ are partitioned into the $t + 1$ contiguous intervals $B_q := \{i \in [n] : j_{q-1} < i < j_q\}$ ($j_0 := 0,\; j_{t+1} := n + 1$), and $W_q(\sigma) := \prod_{i \in B_q} u_{i, \sigma(i)} \in C$ (empty product $= 1_C$).

Fix $t \in \{0, \dots, k - 1\}$, $\mathbf{j} = (j_1 < \dots < j_t)$, and distinct $\mathbf{c} = (c_1, \dots, c_t)$. Let $C_{\mathrm{rem}} = (c'_1 < \dots < c'_{n-t}) := [n] \setminus \{c_1, \dots, c_t\}$. Every $\sigma \in S_n$ with $\sigma(j_q) = c_q$ ($\forall q$) corresponds bijectively to $\tau \in S_{n-t}$ via $\sigma(r_a) = c'_{\tau(a)}$. Writing $\sigma_{\mathrm{id}} \in S_n$ for the permutation with $\tau = \mathrm{id}$, we have $\sigma = \pi_\tau \circ \sigma_{\mathrm{id}}$, where $\pi_\tau \in S_n$ fixes $\{c_1, \dots, c_t\}$ pointwise and acts as $c'_a \mapsto c'_{\tau(a)}$ on $C_{\mathrm{rem}}$. Since $\pi_\tau$ is conjugate to $\tau$, $\mathrm{sgn}(\sigma) = \varepsilon(\mathbf{j}, \mathbf{c})\,\mathrm{sgn}(\tau)$ where $\varepsilon(\mathbf{j}, \mathbf{c}) := \mathrm{sgn}(\sigma_{\mathrm{id}}) \in \{\pm 1\}$.

Consider the $(t + 1)$-fold tensor power $R_t := C^{\otimes (t + 1)}$, which is a **commutative unital $\mathbb{F}$-algebra** of dimension $c^{t+1} \le \tilde D^k$. Define the $(n - t) \times (n - t)$ matrix $M^{(\mathbf{j}, \mathbf{c})} \in M_{n-t}(R_t)$ by placing $u_{r_a, c'_b}$ in tensor slot $q(r_a) \in \{1, \dots, t+1\}$ (the unique block $B_q \ni r_a$) and $1_C$ in all other slots:
$$\big(M^{(\mathbf{j}, \mathbf{c})}\big)_{a, b} \;:=\; 1_C \otimes \dots \otimes \underbrace{u_{r_a, c'_b}}_{\text{slot } q(r_a)} \otimes \dots \otimes 1_C \;\in\; R_t.$$
Because $C$ is commutative, the commutative determinant over $R_t$ evaluates exactly to
$$T_{\mathbf{j}, \mathbf{c}} \;:=\; \det_{R_t}\!\big(M^{(\mathbf{j}, \mathbf{c})}\big) \;=\; \sum_{\tau \in S_{n-t}} \mathrm{sgn}(\tau)\; W_1(\sigma_\tau) \otimes W_2(\sigma_\tau) \otimes \dots \otimes W_{t+1}(\sigma_\tau) \;\in\; R_t.$$
Since the multilinear map $(w_1, \dots, w_{t+1}) \mapsto \varepsilon(\mathbf{j}, \mathbf{c}) \big(\prod_{q=1}^t E_{j_q, c_q}(w_q)\big)\,\iota(w_{t+1})$ induces a unique $\mathbb{F}$-linear map $\Psi_{\mathbf{j}, \mathbf{c}} : R_t \to \tilde A$, we obtain the exact identity
$$\det_A(M) \;=\; \sum_{t = 0}^{k - 1} \sum_{j_1 < \dots < j_t} \sum_{\text{distinct }\mathbf{c}} \Psi_{\mathbf{j}, \mathbf{c}}\!\left(\det_{R_t}\!\big(M^{(\mathbf{j}, \mathbf{c})}\big)\right).$$

**Complexity.** For each $t \le k - 1$, there are $\binom{n}{t} \frac{n!}{(n-t)!} \le n^{2t}$ choices of $(\mathbf{j}, \mathbf{c})$. Computing $\det_{R_t}(M^{(\mathbf{j}, \mathbf{c})})$ via Berkowitz's division-free algorithm over the commutative unital ring $R_t$ performs $O(n^4)$ ring operations in $R_t$, each costing $O(c^{2(t+1)}) \le O(\tilde D^{2k})$ field operations. Applying $\Psi_{\mathbf{j}, \mathbf{c}}$ on the $c^{t+1}$ basis tensors takes $O(t c^{t+1} \tilde D^2) \le O(k \tilde D^{k+2})$ ops. Summing over $t = 0, \dots, k - 1$ gives $O(k n^{2k+2} (D+1)^{2k})$ field operations. Over $\mathbb{Q}$, preprocessing ($I, P^{-1}, C_{\mathrm{mul}}, \omega, E_{\mathrm{tab}}$) runs in bit-complexity $\mathrm{poly}(D, b)$, and Berkowitz's division-free matrix powers $A^m C$ ($m < n$) evaluate degree-$\le n$ polynomials in the preprocessed entries, keeping all intermediate bit-lengths $O(n \cdot \mathrm{poly}(D, b))$. $\square$

### Corollary 1.3 (Strict Separation from Both CHSS11 Theorem `thm_det_algo` and Bläser `TR12-142` Theorem 7)
1. **Commutative Radical over Perfect Fields ($\mathbb{Q}, \mathbb{F}_q$):** Let $A$ be a finite-dimensional associative algebra over any perfect field $\mathbb{F}$ such that $A/R(A)$ is commutative and $R(A)$ is commutative ($[R(A), R(A)] = 0$). Then $I(A) \cdot R(A) = R(A) \cdot I(A) = \{0\}$, hence $I(A)^2 = \{0\}$ ($k(A) \le 2$), and Theorem 1.2 computes $\det_A(M)$ in $O(n^6 (D + 1)^4)$ field operations for **arbitrary** radical nilpotency index $d(A) \le D$.
   *(Sharpness of perfectness: over the imperfect field $\mathbb{F} = \mathbb{F}_p(u, v)$, the $d p^2$-dimensional associative algebra $\mathbb{F}\langle x, y, z\rangle / (x^p - u, y^p - v, [x, y] - z, [x, z], [y, z], z^d)$ has commutative field quotient $A/R(A) = \mathbb{F}_p(u^{1/p}, v^{1/p})$ and commutative radical $R(A) = (z)$, yet $I(A) = (z) = R(A)$ has $k(A) = d$; Theorem 1.2 itself requires no perfectness assumption whenever $k(A) = O(1)$.)*
2. **Strict Unbounded Separation from Bläser `TR12-142` Theorem 7 (`nil(J) >= d` vs. `k(A) = 2`):**
   For every integer $d \ge 2$ and every field $\mathbb{F}$, consider the $(d^2 + 1)$-dimensional **local** associative algebra
   $$W_d(\mathbb{F}) \;:=\; \mathbb{F}\langle x, y, z \rangle \big/\; \big(xy - yx - z,\; xz,\; zx,\; yz,\; zy,\; z^2,\; x^d,\; y^d\big),$$
   with $\mathbb{F}$-basis $\{x^a y^b : 0 \le a, b < d\} \cup \{z\}$ (since $z \cdot R = R \cdot z = 0$, $x$ and $y$ commute in every monomial of total degree $\ge 3$, so $W_d(\mathbb{F})$ is associative in every characteristic!). Then $W_d(\mathbb{F}) / R(W_d(\mathbb{F})) \cong \mathbb{F}$, $[R, R] \neq 0$, $d(W_d) = 2d - 1$, and **every** Bläser complete ideal of noncommuting elements $J \subseteq R(W_d)$ satisfying $\mathbb{F}\cdot 1 + Z(W_d) + J = W_d$ has **$\mathrm{nil}(J) \ge d$** (because $x \notin Z(W_d) = \mathrm{span}\{1, z\} \oplus \mathrm{span}\{x^a y^b : a + b \ge 2\}$, so $J$ must contain an element $u = x + \beta z + \sum_{a+b \ge 2} c_{ab} x^a y^b$, whose $(d - 1)$-th power has coefficient $1$ on $x^{d-1} \neq 0$!). Hence both CHSS11 Theorem `thm_det_algo` and Bläser `TR12-142` Theorem 7 require time $n^{\Omega(d)}$ on $W_d(\mathbb{F})$, **whereas** $I(W_d) = \mathbb{F} \cdot z$ satisfies $I(W_d)^2 = \{0\}$ ($k(W_d) = 2$), so **Theorem 1.2 computes $\det_{W_d(\mathbb{F})}(M)$ in $O(n^6 d^8)$ time independent of $d$** — directly resolving the open gap in Bläser `TR12-142` §6!
   *(Likewise, $H \otimes_{\mathbb{F}} \mathbb{F}[t]/(t^d)$ and $U_r(\mathbb{F}) \otimes_{\mathbb{F}} \mathbb{F}[t]/(t^d)$ separate $k(A) = O(1)$ from CHSS11's radical nilpotency index $d(A) = \Omega(d)$.)*

*Proof of (1).* Over a perfect field $\mathbb{F}$, every finite-dimensional commutative semisimple quotient $A/R(A)$ is separable, so the Wedderburn–Malcev theorem yields a commutative subalgebra $B \subseteq A$ with $A = B \oplus' R(A)$ (adjoining $1$ if non-unital preserves $[R, R] = 0$ and $A/R$ commutative). Since $[B, B] = 0$ and $[R, R] = 0$, every commutator lies in $[B, R] \subseteq R$. For any $b \in B$ and $r, s \in R$, since $r, bs \in R$ commute and $r, s \in R$ commute:
$$[b, r]\, s \;=\; b(rs) - r(bs) \;=\; b(rs) - (bs)r \;=\; b(rs - sr) \;=\; 0,$$
and symmetrically $s [b, r] = (sb)r - (sr)b = r(sb) - (rs)b = 0$. For any $u, v \in \tilde A$ and $s \in R$, since $v s \in R$, we get $(u [b, r] v) s = u ([b, r](vs)) = 0$. Thus $I(A) \cdot R(A) = R(A) \cdot I(A) = \{0\}$, and since $I(A) \subseteq R(A)$, $I(A)^2 = \{0\}$, i.e., $k(A) \le 2$. $\square$

---

## 3. Theorem 2: Distinguished Radical Chains, `#W[1]`-Hardness, `NP`-Hardness, and Nearly Matching ETH Lower Bounds

We now prove that the $(n D)^{O(k)}$ exponent of Theorem 1 is **essentially optimal** (up to a $\log k$ factor in the exponent under ETH) and that **even deciding $\det_A(M) \neq 0$** becomes intractable as soon as $R(A)$ contains a growing *distinguished radical chain* — even for **local** algebras with $A/R(A) \cong \mathbb{F}$ and dimension independent of $N$!

### Definition 2.1 (Distinguished and Annihilated Radical Chains of Length $L$)
An associative algebra $A$ over $\mathbb{F}$ has a **distinguished radical chain of length $L$** if there exist elements $r_1, \dots, r_L \in R(A)$ and an $\mathbb{F}$-linear functional $\lambda : \tilde A \to \mathbb{F}$ such that for every integer $\ell \ge 0$ and every word $(a_1, \dots, a_\ell) \in \{1, \dots, L\}^\ell$ (with the empty word $\ell = 0$ denoting $1_{\tilde A}$),
$$\lambda(r_{a_1} r_{a_2} \cdots r_{a_\ell}) \;=\; \begin{cases} 1 & \text{if } \ell = L \text{ and } (a_1, \dots, a_L) = (1, 2, \dots, L), \\ 0 & \text{otherwise.} \end{cases}$$
It has an **annihilated radical chain of length $L$** if, in addition, there exist boundary elements $r_0, r_{L+1} \in \tilde A$ such that $r_0 r_1 \cdots r_L r_{L+1} \neq 0$ while $r_0 (r_{a_1} \cdots r_{a_\ell}) r_{L+1} = 0$ for every word $(a_1, \dots, a_\ell) \neq (1, \dots, L)$ (including $\ell = 0$, i.e., $r_0 r_{L+1} = 0$).

**Lemma 2.2 (Subquotient Lifting and Concrete Families).**
1. *(Subquotient lifting)* If $S \subseteq \tilde A$ is a unital subalgebra and $\varphi : S \twoheadrightarrow B$ is a surjective $\mathbb{F}$-algebra homomorphism onto an algebra $B$ having a distinguished radical chain $(\bar r_1, \dots, \bar r_L, \bar\lambda)$ with lifts $r_t \in R(A) \cap S$ ($\varphi(r_t) = \bar r_t$), then $A$ has a distinguished radical chain of length $L$ (extend $\bar\lambda \circ \varphi \in S^*$ to any $\lambda \in \tilde A^*$).
2. *(Concrete families)* The following families admit polynomial-time constructible distinguished radical chains of length $L = 2m$:
   - **(i) Local strictly upper-triangular $\tilde U_{2m+1}(\mathbb{F}) := \mathbb{F}\cdot I_{2m+1} \oplus N_{2m+1}(\mathbb{F})$** ($\dim = 1 + \binom{2m+1}{2} = O(m^2)$, $A/R(A) \cong \mathbb{F}$, $d = 2m + 1$, $k = m + 1$): take $r_t := E_{t, t+1}$ ($1 \le t \le 2m$) and $\lambda(X) := X_{1, 2m+1}$. In $\tilde U_{2m+3}(\mathbb{F})$ (indices $0, \dots, 2m+2$; $k = m + 2$), setting $r_0 := E_{0, 1}$ and $r_{2m+1} := E_{2m+1, 2m+2}$ yields an **annihilated** radical chain of length $2m$ (every other word $r_0 (r_{a_1} \cdots r_{a_\ell}) r_{2m+1}$ vanishes identically).
   - **(ii) Plain upper-triangular $U_{2m+1}(\mathbb{F})$** ($\dim = \binom{2m+2}{2}$, $A/R(A) \cong \mathbb{F}^{2m+1}$, $d = k = 2m + 1$): take $r_t := E_{t, t+1}$ and $r_0 := E_{1, 1}$, $r_{2m+1} := E_{2m+1, 2m+1}$ (already an **annihilated** radical chain of length $2m$).
   - **(iii) Any algebra with a non-vanishing Peirce radical chain** $f_0 R(A) f_1 R(A) \cdots R(A) f_{2m} \neq \{0\}$ for pairwise orthogonal idempotents $f_0, \dots, f_{2m} \in A$: pick $r_t \in f_{t-1} R(A) f_t$ with $r_1 \cdots r_{2m} \neq 0$, and set $r_0 := f_0$, $r_{2m+1} := f_{2m}$ and $\lambda(x) := \mu(f_0 x f_{2m})$ for any $\mu \in A^*$ with $\mu(r_1 \cdots r_{2m}) = 1$. Since $f_a f_b = \delta_{a, b} f_a$, every product $f_0 (r_{a_1} \cdots r_{a_\ell}) f_{2m}$ vanishes identically unless $(a_1, \dots, a_\ell) = (1, \dots, 2m)$, yielding an **annihilated** radical chain of length $2m$.
   - **(iv) 2-generator truncated free algebra $\mathbb{F}\langle x, y \rangle / \mathfrak{m}^{2 m r + 1}$** ($r := \lceil \log_2(2m) \rceil$, local, $A/R(A) \cong \mathbb{F}$, $\dim = 2^{2mr + 1} - 1$): take $r_1, \dots, r_{2m}$ to be $2m$ distinct binary words in $\{x, y\}^r$, and $\lambda$ to be the coefficient of the single basis monomial $r_1 r_2 \cdots r_{2m}$ of degree $2mr$; unique fixed-length factorization guarantees $\lambda(r_{a_1} \cdots r_{a_\ell}) = \mathbf{1}[(a_1, \dots, a_\ell) = (1, \dots, 2m)]$.

### Lemma 2.3 (Exact `Partitioned #PPM` Identity over Any Distinguished Radical Chain)
Given a text permutation $\sigma \in S_N$, a pattern permutation $\pi \in S_m$, and allowed-position subsets $S_1, \dots, S_m \subseteq [N]$, let $\#\mathrm{PartOcc}(\pi, \sigma, \{S_t\})$ denote the number of tuples $1 \le i_1 < i_2 < \dots < i_m \le N$ such that $i_t \in S_t$ for all $t \in [m]$ and $\sigma(i_a) < \sigma(i_b) \iff \pi(a) < \pi(b)$ for all $1 \le a < b \le m$ (equivalently, $\sigma(i_{\pi^{-1}(1)}) < \dots < \sigma(i_{\pi^{-1}(m)})$).

Let $A$ be any associative algebra over any field $\mathbb{F}$ admitting a distinguished radical chain $(r_1, \dots, r_{2m}, \lambda)$ of length $2m$. Define the $n \times n$ matrix $M \in M_n(\tilde A)$ of size $n := N + m N$ with rows and columns indexed in the following exact order:
- First $N$ indices $L = \{1, 2, \dots, N\}$ in increasing order;
- Last $m N$ indices $R = [N] \times [m]$ in lexicographic order of $(j, t)$ (increasing first by $j \in [N]$, then by $t \in [m]$).

Set the entries of $M$ to:
- $M_{u, u} := 1_{\tilde A}$ for every $u \in L \cup R$;
- $M_{i, (j, t)} := \mathbf{1}[\sigma(i) = j \land i \in S_t]\, r_t$ for $i \in L,\; (j, t) \in R$;
- $M_{(j, t), i} := \mathbf{1}[\sigma(i) = j]\, r_{m + \pi(t)}$ for $(j, t) \in R,\; i \in L$;
- $0$ everywhere else.

Then over **every** field $\mathbb{F}$:
$$\lambda\big(\det_{\tilde A}(M)\big) \;=\; (-1)^m \cdot \#\mathrm{PartOcc}\big(\pi, \sigma, \{S_t\}\big).$$
Moreover, if $(r_0, r_1, \dots, r_{2m}, r_{2m+1})$ is an **annihilated** radical chain of length $2m$, then the $(n + 2) \times (n + 2)$ block-diagonal matrix $M' := \mathrm{diag}(r_0,\, M,\, r_{2m+1}) \in M_{n+2}(\tilde A)$ satisfies the exact full-algebra identity
$$\det_{\tilde A}(M') \;=\; (-1)^m \cdot \#\mathrm{PartOcc}\big(\pi, \sigma, \{S_t\}\big) \cdot (r_0 r_1 \cdots r_{2m} r_{2m+1}).$$

*Proof.*
Let $\tau \in S_{L \cup R}$ be any permutation whose product $W(\tau) := \prod_{u \in L \cup R} M_{u, \tau(u)}$ uses only nonzero entries of $M$. Let $I = \{i_1 < i_2 < \dots < i_s\} \subseteq L$ be the set of indices in $L$ not fixed by $\tau$. For each $p \in [s]$, the only nonzero non-diagonal entries in row $i_p$ lie in columns $(\sigma(i_p), t_p) \in R$ with $i_p \in S_{t_p}$, so $\tau(i_p) = (\sigma(i_p), t_p)$ for some $t_p \in [m]$ with $i_p \in S_{t_p}$, contributing $r_{t_p}$. Because $\tau$ fixes $L \setminus I$ pointwise and maps $I$ bijectively onto $J := \{(\sigma(i_p), t_p) : p \in [s]\} \subseteq R$, every $v \in R \setminus J$ must be fixed by $\tau$ (contributing $1_{\tilde A}$), and every $(\sigma(i_p), t_p) \in J$ cannot take its self-loop so must map to its unique non-diagonal neighbor $i_p \in L$, contributing $r_{m + \pi(t_p)}$.

Therefore:
1. $\tau$ is a product of $s$ disjoint $2$-cycles $\big(i_p,\; (\sigma(i_p), t_p)\big)$, so $\mathrm{sgn}(\tau) = (-1)^s$.
2. Let $\rho \in S_s$ be the unique permutation ordering the $s$ distinct vertices of $J$ in increasing lexicographic $(j, t)$-order: $(\sigma(i_{\rho(1)}), t_{\rho(1)}) < \dots < (\sigma(i_{\rho(s)}), t_{\rho(s)})$. Multiplying the entries of $M$ in row order ($L$ then $R$) gives the exact word
   $$W(\tau) \;=\; r_{t_1} r_{t_2} \cdots r_{t_s} \cdot r_{m + \pi(t_{\rho(1)})} r_{m + \pi(t_{\rho(2)})} \cdots r_{m + \pi(t_{\rho(s)})}.$$
3. Applying $\lambda$ (respectively, left-multiplying by $r_0$ and right-multiplying by $r_{2m+1}$ from $M' = \mathrm{diag}(r_0, M, r_{2m+1})$, which preserves $\mathrm{sgn}(\tau)$ since rows $0$ and $n + 1$ are fixed!), every word $W(\tau)$ is annihilated unless:
   - $2s = 2m$ (hence $s = m$ and $\mathrm{sgn}(\tau) = (-1)^m$),
   - $(t_1, \dots, t_m) = (1, 2, \dots, m)$ (so $i_t \in S_t$ for all $t \in [m]$), and
   - $(m + \pi(\rho(1)), \dots, m + \pi(\rho(m))) = (m + 1, \dots, 2m)$, i.e., $\rho(q) = \pi^{-1}(q)$ for all $q \in [m]$.
4. Since $i_1 < \dots < i_m$ are pairwise distinct and $\sigma \in S_N$ is a bijection, the first coordinates $\sigma(i_{\pi^{-1}(1)}), \dots, \sigma(i_{\pi^{-1}(m)})$ are pairwise distinct. Hence the lexicographic inequality $(\sigma(i_{\pi^{-1}(1)}), \pi^{-1}(1)) < \dots < (\sigma(i_{\pi^{-1}(m)}), \pi^{-1}(m))$ holds **if and only if** $\sigma(i_{\pi^{-1}(1)}) < \dots < \sigma(i_{\pi^{-1}(m)})$.

Thus the surviving permutations $\tau$ are in exact bijection with $\mathrm{PartOcc}(\pi, \sigma, \{S_t\})$, each contributing sign $(-1)^m$, yielding both identities. $\square$

### Theorem 2.4 (Parameterized, ETH, and NP-Hardness for Distinguished Radical Chains over $\mathbb{Q}$)
Let $\{A_m\}_{m \ge 1}$ be any polynomial-time constructible family of unital $\mathbb{Q}$-algebras of dimension $D_m \le \mathrm{poly}(m)$ with $A_m / R(A_m)$ commutative, commutator-ideal nilpotency index $k_m = k(A_m) = \Theta(m)$, and a polynomial-time constructible distinguished radical chain of length $2m$ (explicitly realized by **local** $\tilde U_{2m+3}(\mathbb{Q})$ with $k_m = m+2, D_m = O(m^2)$, by $U_{2m+1}(\mathbb{Q})$ with $k_m = 2m+1, D_m = O(m^2)$, and by any family with a non-vanishing length-$2m$ Peirce radical chain). Then:
1. **Parameterized Counting Hardness (`#W[1]`):** Computing $\det_{A_m}(M)$ is **`#W[1]`-hard** parameterized by $k_m$, and under **ETH** cannot be solved in time $f(k_m) \cdot (n D_m)^{o(k_m / \log k_m)}$ for any computable function $f$ (matching Theorem 1.2's $(n D)^{O(k)}$ bound up to a $\log k$ factor in the exponent).
2. **Decision Hardness (`W[1]`, ETH, and `NP`) for Annihilated Chains:** Whenever $A_m$ has an annihilated radical chain of length $2m$ (in particular **local** $\tilde U_{2m+3}(\mathbb{Q})$, $U_{2m+1}(\mathbb{Q})$, and all length-$2m$ Peirce radical chains), even **deciding whether $\det_{A_m}(M') \neq 0$** is **`W[1]`-hard** parameterized by $k_m$, cannot be solved in time $f(k_m) \cdot (n D_m)^{o(k_m / \log k_m)}$ under **ETH**, and is **`NP`-hard** whenever $k_m = \Theta(n^\epsilon)$ for any fixed constant $\epsilon \in (0, 1/2)$.
3. **2-Generator Truncated Free Algebra Barrier:** For the local algebra $F_n := \mathbb{Q}\langle x, y\rangle / \mathfrak{m}^{c \log_2 n}$ ($D = O(n^c) = \mathrm{poly}(n)$ for any constant $c > 0$), computing $\det_{F_n}(M)$ cannot be done in polynomial time under **ETH**, requiring time $n^{\Omega(\log n / (\log\log n)^2)}$.

*Proof.*
Over $\mathbb{Q}$ (characteristic $0$), $\#\mathrm{PartOcc}(\pi, \sigma, \{S_t\}) \ge 0$, so there is zero cancellation in Lemma 2.3; in the annihilated case, $\det_{A_m}(M') \neq 0 \iff \#\mathrm{PartOcc}(\pi, \sigma, \{S_t\}) > 0$ since $r_0 r_1 \cdots r_{2m} r_{2m+1} \neq 0$. The matrix size is $n = (m + 1) N$ (or $n + 2$ for $M'$) and $D_m = \mathrm{poly}(m) \le \mathrm{poly}(n)$.
- For (1)–(2): By Berendsohn, Kozma, and Marx (*IPEC 2019* / *Algorithmica* **83**:2552–2577, 2021, Theorem 4 & §4), both exact counting `#PPM` (taking $S_t = [N]$) and deciding `Partitioned PPM` are `#W[1]`-hard (resp. `W[1]`-hard) parameterized by $m$ and require $f(m) \cdot N^{\Omega(m / \log m)}$ time under ETH. Since $n D_m \le \mathrm{poly}(m) \cdot N$ and $k_m = \Theta(m)$, an $f(k_m) (n D_m)^{o(k_m / \log k_m)}$ algorithm for $\det_{A_m}$ (or for deciding $\det_{A_m}(M') \neq 0$ in the annihilated case) would refute ETH. For `NP`-hardness at $k_m = \Theta(n^\epsilon)$ ($\epsilon \in (0, 1/2)$), `PPM` ($S_t = [N]$) is `NP`-complete (Bose, Buss, and Lubiw, *IPL* **67**(2):91–94, 1998) for $m \le N$; padding $M'$ with diagonal $1_{A_m}$ entries to size $n' = \Theta(m^{1/\epsilon}) \ge (m+1)N + 2$ preserves $\det_{A_m}(M')$ identically and achieves $k_m = \Theta((n')^\epsilon)$.
- For (3): In $F_n = \mathbb{Q}\langle x, y\rangle / \mathfrak{m}^{c \log_2 n}$, setting $m := \lfloor \frac{c \log_2 n}{2 \lceil \log_2 \log_2 n \rceil} \rfloor = \Theta(\log n / \log\log n)$ yields $2 m \lceil \log_2(2m) \rceil \le c \log_2 n$ (for all sufficiently large $n$), $D \le 2 n^c = \mathrm{poly}(n)$, and $N^{\Omega(m / \log m)} = n^{\Omega(\log n / (\log\log n)^2)}$ via Lemma 2.2(iv) and Lemma 2.3. $\square$

---

## 4. Theorem 3: Length-$m$ $M_2$-Chains in $R(A)$ $\implies$ `#P`-Hardness ($\mathbb{Q}$) and `Mod_p P`-Hardness ($\mathbb{F}_p$, $p > 2$) for Three Local Algebra Families

Bläser (`ECCC TR12-142` / *ICALP 2013*, Theorem 5) established `#P`-hardness (char $0$) and `Mod_p P`-hardness (char $p$) for input algebras whose commutator ideal has nilpotency index $\ge 3m/2$ (and hence also $\Theta(n^\epsilon)$ via diagonal-$1$ padding). Complementing Bläser's general commutator-ideal reduction, we isolate an elementary subquotient-lifting $2 \times 2$ radical matrix-chain criterion that yields direct $m \times m \to m \times m$ reductions from CHSS11 Theorem 3.2 (`thm:2x2`) across three canonical **local** algebra families ($A/R(A) \cong \mathbb{F}$).

### Definition 3.1 & Lemma 3.2 (Length-$m$ $M_2$-Chain Reduction)
An associative $\mathbb{F}$-algebra $A$ admits a **length-$m$ $M_2$-chain** if there exist $\mathbb{F}$-linear maps $\psi_1, \dots, \psi_m : M_2(\mathbb{F}) \to A$ and an $\mathbb{F}$-linear map $\Lambda : A \to M_2(\mathbb{F})$ such that for all $Y_1, \dots, Y_m \in M_2(\mathbb{F})$,
$$\Lambda\!\big(\psi_1(Y_1)\,\psi_2(Y_2) \cdots \psi_m(Y_m)\big) \;=\; Y_1 Y_2 \cdots Y_m.$$
1. *(Subquotient lifting)* If a subalgebra $S \subseteq A$ surjects onto an algebra $B$ admitting a length-$m$ $M_2$-chain, then $A$ admits a length-$m$ $M_2$-chain.
2. *(Exact determinant reduction)* For any $X = (X_{ij}) \in M_m(M_2(\mathbb{F}))$, define $\widetilde X \in M_m(A)$ by $\widetilde X_{ij} := \psi_i(X_{ij})$. Then
   $$\Lambda\!\big(\det_A(\widetilde X)\big) \;=\; \det_{M_2(\mathbb{F})}(X).$$

*Proof.* (1) Choose linear lifts $\hat\psi_i : M_2(\mathbb{F}) \to S$ of $\bar\psi_i$ through $\varphi : S \twoheadrightarrow B$ and extend $\bar\Lambda \circ \varphi : S \to M_2(\mathbb{F})$ linearly to $A$. (2) By linearity of $\Lambda$:
$$\Lambda\!\big(\det_A(\widetilde X)\big) = \sum_{\sigma \in S_m} \mathrm{sgn}(\sigma)\, \Lambda\!\big(\psi_1(X_{1, \sigma(1)}) \cdots \psi_m(X_{m, \sigma(m)})\big) = \sum_{\sigma \in S_m} \mathrm{sgn}(\sigma)\, X_{1, \sigma(1)} \cdots X_{m, \sigma(m)} = \det_{M_2(\mathbb{F})}(X). \;\square$$

### Theorem 3.3 (`#P`-Hardness & `Mod_p P`-Hardness for Three Local Radical Families)
For every field $\mathbb{F}$ of characteristic $0$ (resp. odd prime characteristic $p > 2$) and every constant $\epsilon \in (0, 1)$, computing $\det_{A_m}(M)$ on $n \times n$ matrices with $k(A_m) = \Theta(n^\epsilon)$ is **`#P`-hard** (resp. **`Mod_p P`-hard**) for each of the following three **local** algebra families (all satisfying $A_m / R(A_m) \cong \mathbb{F}$):

1. **Linear-Dimension Truncated Loop Algebra:**
   $$L_{m+1}(\mathbb{F}) \;:=\; \mathbb{F}\cdot I_2 \;\oplus\; t\, M_2\!\big(\mathbb{F}[t]/(t^m)\big),$$
   with $\dim L_{m+1} = 4m + 1$ (linear in $m$), $R(L_{m+1}) = t M_2(\mathbb{F}[t]/(t^m))$, $d = m + 1$, $I(L_{m+1}) = t^2 \mathfrak{sl}_2(\mathbb{F}) \oplus \bigoplus_{s=3}^m t^s M_2(\mathbb{F})$, and $k(L_{m+1}) = \lfloor m / 2 \rfloor + 1$.
   - *Length-$m$ $M_2$-chain:* $\psi_i(Y) := t Y$ ($1 \le i \le m$), $\Lambda\!\big(\alpha I_2 + \sum_{s=1}^m t^s Z_s\big) := Z_m$. Then $\psi_1(Y_1) \cdots \psi_m(Y_m) = t^m (Y_1 \cdots Y_m)$, so $\det_{L_{m+1}}(t X) = t^m \det_{M_2(\mathbb{F})}(X)$.

2. **Local Strictly Upper-Triangular Algebra:**
   $$\tilde U_{2m+2}(\mathbb{F}) \;:=\; \mathbb{F}\cdot I_{2m+2} \;\oplus\; N_{2m+2}(\mathbb{F}),$$
   with $\dim \tilde U_{2m+2} = 1 + \binom{2m+2}{2}$, $R = N_{2m+2}(\mathbb{F})$, $d = 2m + 2$, $I = N_{2m+2}(\mathbb{F})^2$, and $k(\tilde U_{2m+2}) = m + 1$.
   - *Length-$m$ $M_2$-chain:* Partition $[2m+2]$ into $m+1$ consecutive $2$-blocks $B_0, B_1, \dots, B_m$ ($B_q = \{2q+1, 2q+2\}$). Set $\psi_i(Y) := \mathrm{block}_{B_{i-1}, B_i}(Y) \in N_{2m+2}(\mathbb{F})$ and $\Lambda(Z) := Z_{B_0, B_m}$. Then $\psi_1(Y_1) \cdots \psi_m(Y_m) = \mathrm{block}_{B_0, B_m}(Y_1 \cdots Y_m)$, so $\det_{\tilde U_{2m+2}}(\widetilde X) = \mathrm{block}_{B_0, B_m}(\det_{M_2(\mathbb{F})}(X))$.

3. **2-Generator Truncated Skew-Polynomial (Quantum-Plane) Algebra ($\mathrm{char}(\mathbb{F}) \neq 2$):**
   $$Q_{m+1}(\mathbb{F}) \;:=\; \mathbb{F}\langle x, y \rangle \big/\; (xy + yx,\; x^{m+1},\; y^{m+1}),$$
   with $\dim Q_{m+1} = (m + 1)^2$, basis $\{x^a y^b : 0 \le a, b \le m\}$, $R = (x, y)$, $d = 2m + 1$, $I(Q_{m+1}) = \langle xy \rangle = \mathrm{span}\{x^a y^b : 1 \le a, b \le m\}$ (since $[x, y] = 2xy$ and $\mathrm{char}(\mathbb{F}) \neq 2$), and $k(Q_{m+1}) = m + 1$.
   - *Length-$m$ $M_2$-chain:* Over $\mathrm{char}(\mathbb{F}) \neq 2$, the four Pauli matrices $I_2$, $\sigma_z = \begin{psmallmatrix}1 & 0\\ 0 & -1\end{psmallmatrix}$, $\sigma_x = \begin{psmallmatrix}0 & 1\\ 1 & 0\end{psmallmatrix}$, and $\sigma_z \sigma_x = \begin{psmallmatrix}0 & 1\\ -1 & 0\end{psmallmatrix}$ form a basis of $M_2(\mathbb{F})$ satisfying $\sigma_z^2 = \sigma_x^2 = I_2$ and $\sigma_z \sigma_x = -\sigma_x \sigma_z$. Set $\psi_i(c_0 I_2 + c_1 \sigma_z + c_2 \sigma_x + c_3 \sigma_z \sigma_x) := c_0 + c_1 x + c_2 y + c_3 xy$ ($1 \le i \le m$), and define $\Lambda : Q_{m+1}(\mathbb{F}) \to M_2(\mathbb{F})$ on the monomial basis by $\Lambda(x^a y^b) := \sigma_z^a \sigma_x^b$. Because every product of $m$ elements of the form $c_0 + c_1 x + c_2 y + c_3 xy$ in the untruncated skew-polynomial ring $\mathbb{F}\langle x, y\rangle / (xy + yx)$ has $x$-degree $\le m$ and $y$-degree $\le m$, no monomial ever reaches the truncation ideal $(x^{m+1}, y^{m+1})$. Since the evaluation map $x \mapsto \sigma_z, y \mapsto \sigma_x$ is an algebra homomorphism $\mathbb{F}\langle x, y\rangle / (xy + yx) \to M_2(\mathbb{F})$, $\Lambda(\psi_1(Y_1) \cdots \psi_m(Y_m)) = Y_1 \cdots Y_m$ identically!

*Proof of Hardness and Nilpotency Indices.*
- For $L_{m+1}$: $[t A, t B] = t^2 [A, B]$ generates $t^2 \mathfrak{sl}_2(\mathbb{F})$; multiplying by $t M_2$ gives $t^s M_2$ for all $s \ge 3$ (as $\mathfrak{sl}_2 \cdot M_2 = M_2$ in every characteristic). Since $(\mathfrak{sl}_2)^2 = M_2$ (e.g., $E_{12} E_{21} = E_{11}$, $E_{21} E_{12} = E_{22}$, $(E_{11} - E_{22}) E_{12} = E_{12}$, $E_{21}(E_{11} - E_{22}) = E_{21}$), we have $I(L_{m+1})^r = t^{2r} M_2 \oplus \dots \oplus t^m M_2$ for $r \ge 2$, which vanishes iff $2r > m$, i.e., $k(L_{m+1}) = \lfloor m/2 \rfloor + 1$ (and $k = 1$ for $m = 1$ since $I = 0$).
- For $\tilde U_{2m+2}$: $E_{i, j} = [E_{i, i+1}, E_{i+1, j}]$ for all $j - i \ge 2$, while commutators of $N_{2m+2}$ vanish on superdiagonal $j - i = 1$; thus $I(\tilde U_{2m+2}) = N_{2m+2}^2$, so $I^r = N_{2m+2}^{2r} = 0 \iff 2r \ge 2m + 2 \iff r \ge m + 1$.
- For $Q_{m+1}$: $(xy)^m = (-1)^{\binom{m}{2}} x^m y^m \neq 0$ while $I^{m+1} \subseteq (x^{m+1}, y^{m+1}) = 0$, giving $k(Q_{m+1}) = m + 1$.
- Finally, by CHSS11 Theorem 3.2 (`thm:2x2`), computing $\det_{M_2(\mathbb{F})}(X)$ on $m \times m$ matrices is `#P`-hard (char $0$) and `Mod_p P`-hard (odd char $p > 2$). By Lemma 3.2, this reduces to an $m \times m$ determinant over $A_m$; padding $\widetilde X$ to size $n = \Theta(m^{1/\epsilon})$ via $\mathrm{diag}(\widetilde X, 1_A, \dots, 1_A)$ preserves $\det_{A_m}$ and achieves $k(A_m) = \Theta(n^\epsilon)$ for any fixed $\epsilon \in (0, 1)$. $\square$

---

## 5. Theorem 4: Self-Contained `#k-CLIQUE` and `#PartHom(H, G)` Reduction into Local Algebras

To make parameterized hardness completely self-contained directly from `#k-CLIQUE` / `k-CLIQUE` (without relying on permutation-pattern complexity), we give a direct zero-cancellation reduction (all signs $+1$!) from partitioned subgraph homomorphisms into local block-strictly-upper-triangular algebras.

### Theorem 4.1 (Self-Contained `#PartHom(H, G)` and `#k-CLIQUE` Identity)
Let $H = ([k], E_H)$ be any simple graph with $m = |E_H| \ge 1$ edges $e_1, \dots, e_m$ ($e_r = \{a_r, b_r\}$ with $a_r < b_r$) and no isolated vertices ($\deg_H(t) = \delta_t \ge 1$ for all $t \in [k]$). Let $G = (V_1 \sqcup \dots \sqcup V_k, E_G)$ be a $k$-partite graph with $|V_t| = N$ for all $t \in [k]$, and let $\#\mathrm{PartHom}(H, G) := \#\{(v_1, \dots, v_k) \in V_1 \times \dots \times V_k : \forall \{a, b\} \in E_H,\; (v_a, v_b) \in E_G\}$.

Consider the **local** block-strictly-upper-triangular algebra
$$A_{m, N} \;:=\; \mathbb{F}\cdot I \;\oplus\; \mathrm{BN}_{2m + 1}(1, N, 1, N, \dots, N, 1)$$
over $2m + 1$ consecutive blocks $F_0, M_1, F_1, M_2, \dots, M_m, F_m$ of sizes $1, N, 1, N, \dots, N, 1$ (so $\dim A_{m, N} = O(m^2 N^2)$, $A_{m, N}/R(A_{m, N}) \cong \mathbb{F}$, $d(A_{m, N}) = 2m + 1$, and $k(A_{m, N}) = m + 1$). Construct the $n \times n$ matrix $M \in M_n(A_{m, N})$ of size $n := k + 2 m N$ with rows and columns ordered as:
- First $k$ selector vertices $s_1, \dots, s_k$;
- Next $2 m N$ internal vertices ordered by $r = 1, \dots, m$: first $(r, \mathrm{L}, u)$ ($u \in V_{a_r}$), then $(r, \mathrm{R}, w)$ ($w \in V_{b_r}$).

For each color $t \in [k]$, list its $\delta_t$ incident slots as $p_{t, 1}, \dots, p_{t, \delta_t}$ (where $p_{t, q} = (r, \mathrm{L})$ if $t = a_r$ and $(r, \mathrm{R})$ if $t = b_r$). Place:
- Self-loops $M_{u, u} := I$ on all $2mN$ internal vertices (no self-loops on $s_1, \dots, s_k$);
- For each $t \in [k]$ and each $v \in V_t$, a directed $(\delta_t + 1)$-cycle $s_t \to (p_{t, 1}, v) \to (p_{t, 2}, v) \to \dots \to (p_{t, \delta_t}, v) \to s_t$, with edge weights:
  - $I$ on $s_t \to (p_{t, 1}, v)$,
  - $E_{F_{r-1},\, M_r[v]}$ on the cycle edge leaving $(r, \mathrm{L}, v)$, and
  - $\sum_{u \in V_{a_r} : (u, v) \in E_G} E_{M_r[u],\, F_r}$ on the cycle edge leaving $(r, \mathrm{R}, v)$.

Then over **every** field $\mathbb{F}$, the Cayley determinant satisfies the exact full-algebra identity (vanishing in every entry other than $(F_0, F_m)$):
$$\det_{A_{m, N}}(M) \;=\; \#\mathrm{PartHom}(H, G) \cdot E_{F_0,\, F_m}.$$
Consequently, over $\mathbb{Q}$, both computing $\det_{A_{m, N}}(M)$ and **deciding whether $\det_{A_{m, N}}(M) \neq 0$** are **`#W[1]`-hard** (resp. **`W[1]`-hard**) parameterized by $k(A_{m, N}) = m + 1$ (taking $H = K_k$, `#k-CLIQUE` / `k-CLIQUE`, Flum–Grohe 2004 / Downey–Fellows 1995), and cannot be solved in time $f(k) \cdot (n D)^{o(k / \log k)}$ unless ETH fails (taking $H = H_k$ to be 3-regular expanders with $m = \frac{3}{2} k$, Marx *ToC* 2010).

*Proof.*
The $k$ vertex sets $\{s_t\} \cup \{(p_{t, q}, v) : q \in [\delta_t], v \in V_t\}$ ($t = 1, \dots, k$) partition the $n$ vertices of $M$ into $k$ pairwise disjoint components with no edges between distinct components. In component $t$, since $s_t$ has no self-loop, any permutation $\sigma$ with nonzero weight must map $s_t \to (p_{t, 1}, v_t)$ for a unique $v_t \in V_t$; because each $(p_{t, q}, v_t)$ has out-degree $2$ (its self-loop and its unique cycle successor), $\sigma$ is forced to traverse the entire $(\delta_t + 1)$-cycle $s_t \to (p_{t, 1}, v_t) \to \dots \to (p_{t, \delta_t}, v_t) \to s_t$ and fix all $(p_{t, q}, u)$ for $u \neq v_t$. Thus valid permutations $\sigma$ are in exact bijection with tuples $(v_1, \dots, v_k) \in V_1 \times \dots \times V_k$, and every valid permutation $\sigma$ is a product of $k$ disjoint cycles of lengths $\delta_1 + 1, \dots, \delta_k + 1$, giving constant sign
$$\mathrm{sgn}(\sigma) \;=\; \prod_{t=1}^k (-1)^{\delta_t} \;=\; (-1)^{\sum_{t=1}^k \delta_t} \;=\; (-1)^{2m} \;=\; +1.$$
In row order, the first $k$ rows contribute $I$. Next, for $r = 1, \dots, m$ (with $e_r = \{a_r, b_r\}$), among the $N$ rows $(r, \mathrm{L}, u)$ only $u = v_{a_r}$ contributes non-identically ($E_{F_{r-1}, M_r[v_{a_r}]}$), and among the $N$ rows $(r, \mathrm{R}, w)$ only $w = v_{b_r}$ contributes non-identically ($\sum_{u : (u, v_{b_r}) \in E_G} E_{M_r[u], F_r}$). Their product is $\mathbf{1}[(v_{a_r}, v_{b_r}) \in E_G]\, E_{F_{r-1}, F_r}$. Multiplying across $r = 1, \dots, m$ yields $\big(\prod_{r=1}^m \mathbf{1}[(v_{a_r}, v_{b_r}) \in E_G]\big)\, E_{F_0, F_m}$ identically for every surviving permutation $\sigma$. Summing over all $(v_1, \dots, v_k)$ gives $\det_{A_{m, N}}(M) = \#\mathrm{PartHom}(H, G) \cdot E_{F_0, F_m}$. $\square$

---

## 6. Synthesis: Resolving CHSS11 §6 & Appendix B

Together, Theorems 1–4 answer both questions of Chien–Harsha–Sinclair–Srinivasan (`arXiv:1101.1169v1` §6 ll. 866–874 & Appendix B ll. 968–1031):
1. **The radical nilpotency index $d(A)$ is *not* the true complexity parameter:** it is replaced by the strictly finer **commutator-ideal nilpotency index $k(A)$** ($I(A)^{k(A)} = 0$), which gives a division-free $(n D)^{O(k(A))}$-time algorithm over *every* field $\mathbb{F}$ without Wedderburn–Malcev (Theorem 1.2) and proves $\det_A \in \mathsf{P}$ for all commutative-radical algebras over perfect fields ($k \le 2$) and noncommutative-radical families such as $H \otimes \mathbb{F}[t]/(t^d)$ ($k = 2$, arbitrary $d$; Corollary 1.3).
2. **Concrete radical hardness conditions even for local algebras ($A/R(A) \cong \mathbb{F}$):**
   - **Distinguished radical chains of length $2m$** (plain $\tilde U_{2m+1}, U_{2m+1}$, Peirce chains $f_0 R f_1 \cdots R f_{2m} \neq 0$, and 2-generator truncated free algebras) yield `#W[1]`-hardness, `W[1]`-hardness & `NP`-hardness even for decision $\det_A(M) \neq 0$, and an **$(n D)^{\Omega(k / \log k)}$ ETH lower bound** nearly matching Theorem 1.2's $(n D)^{O(k)}$ upper bound (Theorem 2.4).
   - **Length-$m$ $M_2$-chains** yield **`#P`-hardness** ($\mathbb{Q}$) and **`Mod_p P`-hardness** ($\mathbb{F}_p$, $p > 2$) for $k = \Theta(n^\epsilon)$ ($\forall \epsilon \in (0, 1)$) across three distinct local algebra families — including the **linear-dimension** loop algebra $L_{m+1}$ ($\dim = 4m+1$), local $\tilde U_{2m+2}$, and the **2-generator quantum plane** $Q_{m+1}$ (Theorem 3.3).
   - **Local block-upper-triangular chains $A_{m, N}$** yield a 100% self-contained zero-cancellation reduction from `#k-CLIQUE` and `#PartHom(H, G)` with all permutation signs $+1$ (Theorem 4.1).
