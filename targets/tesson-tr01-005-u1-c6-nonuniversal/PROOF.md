# Proof of Non-Universality of $U_1 \circ C_6$ (and $(U_1)^k \circ G$)

**Target:** `tesson-tr01-005-u1-c6-nonuniversal`  
**Source:** Pascal Tesson & Denis Thérien, *"The Computing Power of Programs over Finite Monoids"* (ECCC TR01-005, Feb 2001, Section 5, p. 12; *JALC* **7**(2):247–258, 2002)

---

## 1. Definitions and Setup

Let $U_1 = (\{0, 1\}, \land)$ be the two-element semilattice monoid (with identity $1$ and absorbing zero $0$), and let $C_6 = (\mathbb{Z}_6, +)$ be the cyclic group of order $6$ written additively modulo $6$.

**Definition (Wreath Product $U_1 \circ C_6$).**  
The monoid $M = U_1 \circ C_6 = U_1^{\mathbb{Z}_6} \rtimes \mathbb{Z}_6$ has underlying set $\mathcal{P}(\mathbb{Z}_6) \times \mathbb{Z}_6$ (identifying $S \subseteq \mathbb{Z}_6$ with its characteristic vector $S \in \{0,1\}^{\mathbb{Z}_6}$, where $S_h = 1 \iff h \in S$), order $2^6 \cdot 6 = 384$, identity $1_M = (\mathbb{Z}_6, 0)$, and associative multiplication
$$(S_1, r_1) \cdot (S_2, r_2) = \bigl(S_1 \cap (S_2 - r_1),\; (r_1 + r_2) \bmod 6\bigr),$$
where $S_2 - r_1 := \{h \in \mathbb{Z}_6 : (h + r_1) \bmod 6 \in S_2\}$.

*(Associativity check:* $\bigl((S_1,r_1)(S_2,r_2)\bigr)(S_3,r_3) = \bigl(S_1 \cap (S_2 - r_1) \cap (S_3 - r_1 - r_2), r_1+r_2+r_3\bigr) = (S_1,r_1)\bigl((S_2,r_2)(S_3,r_3)\bigr)$.)

**Definition (Programs and Universality).**  
For a finite alphabet $A$ ($|A| \ge 2$) and length $N \ge 1$, an $N$-input *program* $\phi$ of length $s \ge 0$ over $M$ is a sequence of instructions $(i_u, f_u)_{u=1}^s$ with $i_u \in \{1, \dots, N\}$ and $f_u : A \to M$. On input $z = (z_1, \dots, z_N) \in A^N$, $\phi$ evaluates to
$$\phi(z) = \prod_{u=1}^s f_u(z_{i_u}) \in M$$
(with the empty product $s = 0$ equal to $1_M$). A program $(\phi, F)$ with $F \subseteq M$ *recognizes* $L \subseteq A^N$ if for every $z \in A^N$, $z \in L \iff \phi(z) \in F$. In Tesson–Thérien (`TR01-005` §2.2), a finite monoid $M$ is *universal* if for every $N \ge 1$ and every finite alphabet $A$ ($|A| \ge 2$), every language $L \subseteq A^N$ is recognized by some $N$-input program over $M$ (of arbitrary finite length; non-universality therefore holds as soon as some finite-length $L \subseteq A^N$ cannot be recognized by any program over $M$, and a fortiori no polynomial-length family recognizes it in $\mathrm{NC}^1$).

**Reduction to Binary Alphabet $A = \{0, 1\}$.**  
If for some $N \ge 1$ there exists $L_0 \subseteq \{0, 1\}^N$ not recognized by any program over $M$, then for any finite alphabet $A$ with $|A| \ge 2$ (fixing two distinct symbols $a_0, a_1 \in A$), $M$ cannot recognize $L_A = \{\iota(z) : z \in L_0\} \subseteq A^N$ either (where $\iota : \{0,1\}^N \hookrightarrow A^N$ maps $0 \mapsto a_0, 1 \mapsto a_1$), because restricting an $A$-program for $L_A$ to $\mathrm{im}(\iota)$ yields a $\{0,1\}$-program of the same length for $L_0$. Thus it suffices to refute arbitrary-length recognition of a concrete binary function $L_0 \subseteq \{0,1\}^N$ over $A = \{0,1\}$.

Our witness language is the **mod-2 Inner Product** (equivalently padded to any input length $N \ge N_0$): for fixed $m_0 \ge 1$, define $\mathrm{IP}_{2, m_0} : \{0,1\}^{2m_0} \to \{0,1\}$ by
$$\mathrm{IP}_{2, m_0}(x_1, y_1, \dots, x_{m_0}, y_{m_0}) = \left(\sum_{j=1}^{m_0} x_j y_j\right) \bmod 2,$$
and for $N \ge 2m_0$, extend it to $\{0,1\}^N$ by ignoring coordinates $z_{2m_0+1}, \dots, z_N$. Since $m_0$ will be a fixed absolute constant (independent of $N$), the padded language
$$L_{m_0} = \bigl\{ z \in \{0,1\}^* : |z| \ge 2m_0 \text{ and } \mathrm{IP}_{2,m_0}(z_1,\dots,z_{2m_0}) = 1 \bigr\}$$
depends only on the first $2m_0$ bits and therefore lies in $\mathrm{AC}^0 \subsetneq \mathrm{NC}^1$. (Equivalently, even for non-uniform programs of *arbitrary* finite length $s$, no program over $U_1 \circ C_6$ can compute $\mathrm{IP}_{2, m_0}$ for $m_0 \ge 40 \cdot 36^7 + 7$.)

---

## 2. Structural Lemmas for $U_1 \circ C_6$

Fix $N \ge 1$ and any program $\phi = (i_u, f_u)_{u=1}^s$ over $U_1 \circ C_6$ on $z \in \{0,1\}^N$, writing $f_u(b) = (S_u(b), r_u(b)) \in \mathcal{P}(\mathbb{Z}_6) \times \mathbb{Z}_6$ for $b \in \{0,1\}$.

### Lemma 1 (Exact Prefix-Sum Normal Form)
For each $0 \le t \le s$, define the prefix group-sum function $R_t : \{0,1\}^N \to \mathbb{Z}_6$ by
$$R_t(z) := \sum_{u=1}^t r_u(z_{i_u}) \pmod 6 \qquad (R_0(z) \equiv 0).$$
Then:
1. Every $R_t(z)$ is an affine linear function modulo $6$ in $z \in \{0,1\}^N$:
   $$R_t(z) \equiv \sum_{u=1}^t r_u(0) + \sum_{u=1}^t \bigl(r_u(1) - r_u(0)\bigr)\, z_{i_u} \pmod 6.$$
2. Letting $\prod_{u=1}^t f_u(z_{i_u}) = (S^{(t)}(z), \rho_t(z))$, we have $\rho_t(z) = R_t(z)$ and for every $h \in \mathbb{Z}_6$,
   $$h \in S^{(t)}(z) \iff \forall u \in \{1, \dots, t\},\; \bigl(h + R_{u-1}(z)\bigr) \bmod 6 \in S_u(z_{i_u}).$$

**Proof.** Part (1) holds because $r_u(b) \equiv r_u(0) + (r_u(1) - r_u(0)) b \pmod 6$ for $b \in \{0,1\}$. Part (2) follows by induction on $t$. For $t = 0$, the empty product is $(\mathbb{Z}_6, 0) = (\mathbb{Z}_6, R_0(z))$, and the universal quantifier over $1 \le u \le 0$ is vacuously true for all $h \in \mathbb{Z}_6$. Assuming the claim at $t-1$, multiplying on the right by $(S_t(z_{i_t}), r_t(z_{i_t}))$ yields second coordinate $R_{t-1}(z) + r_t(z_{i_t}) \equiv R_t(z) \pmod 6$ and first coordinate
$$S^{(t)}(z) = S^{(t-1)}(z) \cap \bigl(S_t(z_{i_t}) - R_{t-1}(z)\bigr).$$
Hence $h \in S^{(t)}(z)$ holds if and only if $h \in S^{(t-1)}(z)$ and $(h + R_{t-1}(z)) \bmod 6 \in S_t(z_{i_t})$, completing the induction. Taking $t = s$ gives $\phi(z) = (S_{\mathrm{final}}(z), R_s(z))$ with $S_{\mathrm{final}}(z) = S^{(s)}(z)$. $\blacksquare$

---

### Lemma 2 (Constant-Output Subfiber Theorem)
For any program $\phi$ of length $s \ge 0$ over $U_1 \circ C_6$ on $\{0,1\}^N$, there exist:
- a subset of input coordinates $I \subseteq \{1, \dots, N\}$ of size $|I| \le 6$ and fixed values $(a_i)_{i \in I} \in \{0,1\}^I$,
- a list of $c \le 7$ affine linear functions $L_1, \dots, L_c : \{0,1\}^N \to \mathbb{Z}_6$ and target residues $\beta_1, \dots, \beta_c \in \mathbb{Z}_6$,

such that the affine subfiber
$$\mathcal{F}^* := \bigl\{ z \in \{0,1\}^N : \forall i \in I,\, z_i = a_i \text{ and } \forall q \in \{1, \dots, c\},\, L_q(z) \equiv \beta_q \pmod 6 \bigr\}$$
is **non-empty**, and $\phi(z)$ takes a **single constant value** $(H^*, \rho^*) \in U_1 \circ C_6$ for all $z \in \mathcal{F}^*$.

**Proof.** For each $u \in \{1, \dots, s\}$ and $h \in \mathbb{Z}_6$, define the $0$-forcing set
$$C_{u, h} := \bigl\{ z \in \{0,1\}^N : \bigl(h + R_{u-1}(z)\bigr) \bmod 6 \notin S_u(z_{i_u}) \bigr\}.$$
By Lemma 1(2), $h \notin S_{\mathrm{final}}(z) \iff \exists u \in \{1, \dots, s\} \text{ such that } z \in C_{u,h}$.

Construct a sequence of non-empty subfibers $\mathcal{F}_0 \supseteq \mathcal{F}_1 \supseteq \cdots \supseteq \mathcal{F}_{k^*}$ and active sets $H_0 \supsetneq H_1 \supsetneq \cdots \supsetneq H_{k^*}$ inductively as follows:
- Initialize $k := 0$, $\mathcal{F}_0 := \{0,1\}^N$, $H_0 := \mathbb{Z}_6$, $I_0 := \emptyset$, $\mathcal{L}_0 := ()$.
- While there exists $h \in H_k$ and $u \in \{1, \dots, s\}$ such that $\mathcal{F}_k \cap C_{u, h} \neq \emptyset$:
  1. Choose any witness $p^{(k)} \in \mathcal{F}_k \cap C_{u, h}$.
  2. Set $I_{k+1} := I_k \cup \{i_u\}$ (fixing $z_{i_u} = p^{(k)}_{i_u}$), append $(R_{u-1}, R_{u-1}(p^{(k)}) \bmod 6)$ to $\mathcal{L}_k$ to form $\mathcal{L}_{k+1}$, and define
     $$\mathcal{F}_{k+1} := \mathcal{F}_k \cap \bigl\{ z \in \{0,1\}^N : z_{i_u} = p^{(k)}_{i_u} \text{ and } R_{u-1}(z) \equiv R_{u-1}(p^{(k)}) \pmod 6 \bigr\},$$
     $$H_{k+1} := H_k \setminus \{h\}.$$
  3. Notice $p^{(k)} \in \mathcal{F}_{k+1}$ (so $\mathcal{F}_{k+1} \neq \emptyset$). Moreover, for every $z \in \mathcal{F}_{k+1}$, both $z_{i_u} = p^{(k)}_{i_u}$ and $R_{u-1}(z) \equiv R_{u-1}(p^{(k)}) \pmod 6$, so
     $$h + R_{u-1}(z) \equiv h + R_{u-1}(p^{(k)}) \notin S_u(p^{(k)}_{i_u}) = S_u(z_{i_u}) \pmod 6.$$
     Hence $\mathcal{F}_{k+1} \subseteq C_{u,h}$, so $h \notin S_{\mathrm{final}}(z)$ for every $z \in \mathcal{F}_{k+1}$.
  4. Increment $k \leftarrow k + 1$.

Because $|H_0| = 6$ and $|H_{k+1}| = |H_k| - 1$ at every iteration, the loop terminates at some $k^* \in \{0, 1, \dots, 6\}$. At termination:
- Every $h \in \mathbb{Z}_6 \setminus H_{k^*}$ was removed at some step $k < k^*$, so $h \notin S_{\mathrm{final}}(z)$ for all $z \in \mathcal{F}_{k+1} \supseteq \mathcal{F}_{k^*}$.
- Every $h \in H_{k^*}$ satisfies $\mathcal{F}_{k^*} \cap C_{u, h} = \emptyset$ for all $u \in \{1, \dots, s\}$, so $h \in S_{\mathrm{final}}(z)$ for all $z \in \mathcal{F}_{k^*}$.

Thus $S_{\mathrm{final}}(z) = H_{k^*}$ is constant on all of $\mathcal{F}_{k^*}$. Finally, since $\mathcal{F}_{k^*} \neq \emptyset$, choose $p^* \in \mathcal{F}_{k^*}$ and intersect $\mathcal{F}_{k^*}$ with one additional affine congruence for $R_s$:
$$\mathcal{F}^* := \mathcal{F}_{k^*} \cap \bigl\{ z \in \{0,1\}^N : R_s(z) \equiv R_s(p^*) \pmod 6 \bigr\}.$$
Then $p^* \in \mathcal{F}^* \neq \emptyset$, $|I| = |I_{k^*}| \le k^* \le 6$, the number of affine mod-$6$ congruences is $c = |\mathcal{L}_{k^*}| + 1 = k^* + 1 \le 7$, and for all $z \in \mathcal{F}^*$ we have $\phi(z) = (H_{k^*}, R_s(p^*) \bmod 6)$, constant on $\mathcal{F}^*$. $\blacksquare$

---

## 3. Main Result: $U_1 \circ C_6$ Is Unconditionally Non-Universal

### Theorem 1 ($U_1 \circ C_6$ Cannot Compute $\mathrm{IP}_{2, m_0}$)
Let
$$m_0 := 40 \cdot 36^7 + 7 = 3{,}134{,}566{,}563{,}847, \qquad N_0 := 2m_0 = 6{,}269{,}133{,}127{,}694.$$
For any $N \ge N_0$ and **any** program $\phi$ of arbitrary finite length $s \ge 0$ over $U_1 \circ C_6$ on $N$ inputs, $\phi$ does **not** recognize $\mathrm{IP}_{2, m_0}$ (under any accepting set $F \subseteq U_1 \circ C_6$). Consequently, $U_1 \circ C_6$ is **non-universal**.

**Proof.** Suppose for contradiction that some program $\phi$ over $U_1 \circ C_6$ on $N \ge 2m_0$ bits and accepting set $F \subseteq U_1 \circ C_6$ satisfy $\phi(z) \in F \iff \mathrm{IP}_{2, m_0}(z) = 1$ for all $z \in \{0,1\}^N$.

Apply Lemma 2 to $\phi$, obtaining $I \subseteq \{1, \dots, N\}$ with $|I| \le 6$, $c \le 7$ affine mod-$6$ congruences $L_1, \dots, L_c$, and a witness $p^* \in \mathcal{F}^*$ such that $\phi(z)$ is constant on $\mathcal{F}^*$. Pad the congruence list to exact length $7$ by adding trivial zero equations $0 \equiv 0 \pmod 6$ if $c < 7$, and write the linear part of each $L_q$ on the $m_0$ input pairs $(x_j, y_j)$ ($1 \le j \le m_0$) as
$$L_q(z) \equiv \alpha_q + \sum_{j=1}^{m_0} (a_{q,j} x_j + b_{q,j} y_j) + \sum_{\ell > 2m_0} d_{q,\ell} z_\ell \pmod 6,$$
with coefficients $a_{q,j}, b_{q,j} \in \mathbb{Z}_6$.

Call an input pair $j \in \{1, \dots, m_0\}$ **unfixed** if $\{2j - 1, 2j\} \cap I = \emptyset$ (i.e., neither $x_j$ nor $y_j$ lies in $I$). Because $|I| \le 6$, at most $6$ pairs intersect $I$, leaving at least
$$m_0 - 6 = 40 \cdot 36^7 + 1$$
unfixed pairs. To each unfixed pair $j$, assign the label
$$\lambda(j) := \Bigl((x^*_j, y^*_j),\; \bigl((a_{1,j}, b_{1,j}), \dots, (a_{7,j}, b_{7,j})\bigr)\Bigr) \in \{0,1\}^2 \times (\mathbb{Z}_6 \times \mathbb{Z}_6)^7,$$
where $(x^*_j, y^*_j)$ are the $(x_j, y_j)$-coordinates of $p^*$. The label space has size exactly $4 \cdot 36^7$. Since
$$40 \cdot 36^7 + 1 = 10 \cdot (4 \cdot 36^7) + 1,$$
by the Pigeonhole Principle there exists a subset $J \subseteq \{1, \dots, m_0\}$ of at least $11$ unfixed pairs that share the **same** label: identical base bit-pair $(u, v) \in \{0,1\}^2$ in $p^*$ and identical coefficient pairs $(a_q, b_q) \in \mathbb{Z}_6^2$ across all $q \in \{1, \dots, 7\}$.

Now construct $p' \in \{0,1\}^N$ from $p^*$ by modifying **only** the pairs $(x_j, y_j)$ for a subset of $J$ (leaving all coordinates outside $J$, and in particular all $I$-coordinates, equal to $p^*$), according to the value of $(u, v)$:
- **Case $(u, v) = (0, 0)$:** Pick $11$ pairs in $J$; set $1$ pair to $(1, 1)$, $5$ pairs to $(1, 0)$, and $5$ pairs to $(0, 1)$.  
  Then $\Delta_x := \sum_{j \in J} (x'_j - x^*_j) = +6$, $\Delta_y := \sum_{j \in J} (y'_j - y^*_j) = +6$, and $\Delta \mathrm{IP} := \sum_{j \in J} (x'_j y'_j - x^*_j y^*_j) = 1 - 0 = +1$.
- **Case $(u, v) = (1, 1)$:** Pick $11$ pairs in $J$; set $1$ pair to $(0, 0)$, $5$ pairs to $(0, 1)$, and $5$ pairs to $(1, 0)$.  
  Then $\Delta_x = -6$, $\Delta_y = -6$, and $\Delta \mathrm{IP} = 0 - 11 = -11 \equiv 1 \pmod 2$.
- **Case $(u, v) = (1, 0)$:** Pick $7$ pairs in $J$; set $1$ pair to $(1, 1)$, $5$ pairs to $(0, 1)$, and $1$ pair to $(0, 0)$ (leaving the other $\ge 4$ pairs in $J$ unchanged).  
  Then $\Delta_x = -5 - 1 = -6$, $\Delta_y = +1 + 5 = +6$, and $\Delta \mathrm{IP} = 1 - 0 = +1$.
- **Case $(u, v) = (0, 1)$:** Pick $7$ pairs in $J$; set $1$ pair to $(1, 1)$, $5$ pairs to $(1, 0)$, and $1$ pair to $(0, 0)$.  
  Then $\Delta_x = +1 + 5 = +6$, $\Delta_y = -5 - 1 = -6$, and $\Delta \mathrm{IP} = 1 - 0 = +1$.

In every case:
1. $p'_i = p^*_i$ for all $i \in I$, because no modified pair lies in $I$.
2. For each $q \in \{1, \dots, 7\}$, because all pairs in $J$ have identical coefficients $(a_q, b_q)$ in $L_q$ and $\Delta_x, \Delta_y \in \{+6, -6\}$,
   $$L_q(p') - L_q(p^*) \equiv a_q \Delta_x + b_q \Delta_y \equiv 0 \pmod 6.$$
   Hence $p' \in \mathcal{F}^*$, so Lemma 2 gives $\phi(p') = \phi(p^*)$.
3. Yet $\mathrm{IP}_{2, m_0}(p') - \mathrm{IP}_{2, m_0}(p^*) \equiv \Delta \mathrm{IP} \equiv 1 \pmod 2$, so $\mathrm{IP}_{2, m_0}(p') \neq \mathrm{IP}_{2, m_0}(p^*)$.

Therefore $\phi(p') = \phi(p^*)$ implies $\bigl(\phi(p') \in F \iff \phi(p^*) \in F\bigr)$, contradicting $\mathrm{IP}_{2, m_0}(p') \neq \mathrm{IP}_{2, m_0}(p^*)$. By the binary reduction of Section 1, $U_1 \circ C_6$ is non-universal. $\blacksquare$

---

## 4. Generalization to $(U_1)^k \circ G$ and $C_6 \circ U_1$

### Theorem 2 (All $(U_1)^k \circ G$ Are Non-Universal)
Let $k \ge 1$ and let $G = (G, +)$ be any finite abelian group of order $g = |G| \ge 1$. Consider the wreath product
$$M_{k, G} := (U_1)^k \circ G = \bigl((U_1)^k\bigr)^G \rtimes G \cong \mathcal{P}([k] \times G) \times G$$
of order $2^{kg} \cdot g$, with multiplication $(S_1, r_1)(S_2, r_2) = \bigl(S_1 \cap (S_2 - r_1), r_1 + r_2\bigr)$, where $(b, h) \in S_2 - r_1 \iff (b, h + r_1) \in S_2$. Set
$$m_0(k, g) := 4(2g - 2)(g^2)^{kg + 1} + kg + 1.$$
For every $N \ge 2 m_0(k, g)$, no finite-length program over $M_{k, G}$ recognizes $\mathrm{IP}_{2, m_0(k,g)}$. Hence every $(U_1)^k \circ G$ is **non-universal**.

*(Notice $m_0(1, 6) = 40 \cdot 36^7 + 7$, recovering Theorem 1 directly.)*

**Proof.** Repeat Lemmas 1–2 with index set $[k] \times G$ of size $kg$ in place of $\mathbb{Z}_6$ and group $G$ in place of $\mathbb{Z}_6$:
- Prefix sums $R_t(z) = \sum_{u=1}^t r_u(z_{i_u}) \in G$ are $G$-valued affine linear functions $R_t(z) = \alpha_t + \sum_{j=1}^N \gamma_{t, j} z_j$ with $\gamma_{t, j} = r_u$-difference sums in $G$.
- Each $0$-forcing step eliminates at least one pair $(b, h) \in [k] \times G$ by fixing $1$ variable $z_{i_u}$ and $1$ $G$-congruence $R_{u-1}(z) = R_{u-1}(p^{(k)})$ in $G$.
- The loop stops in $k^* \le kg$ steps, producing a non-empty subfiber $\mathcal{F}^*$ with $|I| \le kg$ fixed variables and $c \le kg + 1$ affine congruences in $G$ on which $\phi(z)$ is constant.

If $g = 1$ ($G = \{0\}$), then $m_0(k, 1) = k + 1$, leaving at least $(k + 1) - k = 1$ unfixed pair $(x_j, y_j)$ unconstrained by any $G$-congruence; flipping $(x_j, y_j)$ from $(0,0),(1,0),(0,1)$ to $(1,1)$ or from $(1,1)$ to $(0,0)$ stays in $\mathcal{F}^*$ and flips $\mathrm{IP}_{2, k+1}$.

If $g \ge 2$, there are at least $m_0(k, g) - kg = 4(2g - 2)(g^2)^{kg+1} + 1$ unfixed pairs, and at most $4(g^2)^{kg+1}$ labels in $\{0,1\}^2 \times (G \times G)^{kg+1}$. By the Pigeonhole Principle, at least $2g - 1$ unfixed pairs share the same state $(u, v) \in \{0,1\}^2$ and $G$-coefficient vector $(\gamma_{q, x}, \gamma_{q, y})_{q=1}^{kg+1}$. Apply the scaled flip gadget (noting $g + 1 \le 2g - 1$ since $g \ge 2$):
- $(u,v) = (0,0)$: flip $2g-1$ pairs as $1 \mapsto (1,1)$, $g-1 \mapsto (1,0)$, $g-1 \mapsto (0,1)$ ($\Delta_x = +g$, $\Delta_y = +g$, $\Delta \mathrm{IP} = +1$).
- $(u,v) = (1,1)$: flip $2g-1$ pairs as $1 \mapsto (0,0)$, $g-1 \mapsto (0,1)$, $g-1 \mapsto (1,0)$ ($\Delta_x = -g$, $\Delta_y = -g$, $\Delta \mathrm{IP} = -(2g-1) \equiv 1 \pmod 2$).
- $(u,v) = (1,0)$: flip $g+1$ pairs as $1 \mapsto (1,1)$, $g-1 \mapsto (0,1)$, $1 \mapsto (0,0)$ ($\Delta_x = -g$, $\Delta_y = +g$, $\Delta \mathrm{IP} = +1$).
- $(u,v) = (0,1)$: flip $g+1$ pairs as $1 \mapsto (1,1)$, $g-1 \mapsto (1,0)$, $1 \mapsto (0,0)$ ($\Delta_x = +g$, $\Delta_y = -g$, $\Delta \mathrm{IP} = +1$).

By **Lagrange's Theorem**, every element $\gamma \in G$ has order dividing $g = |G|$, so $g \cdot \gamma = 0_G$ in $G$. Therefore $L_q(p') - L_q(p^*) = \gamma_{q, x} \Delta_x + \gamma_{q, y} \Delta_y = 0_G$ for every $q$, giving $p' \in \mathcal{F}^*$ and $\phi(p') = \phi(p^*)$ while $\mathrm{IP}(p') \neq \mathrm{IP}(p^*)$, a contradiction. $\blacksquare$

### Remark (Opposite Wreath Product $C_6 \circ U_1$)
For completeness, the opposite wreath product $C_6 \circ U_1 = \mathbb{Z}_6^{U_1} \rtimes U_1$ (order $6^2 \cdot 2 = 72$, multiplication $(v_1, b_1)(v_2, b_2) = \bigl(u \mapsto v_1(u) + v_2(u \land b_1) \bmod 6,\; b_1 \land b_2\bigr)$) is even simpler and also non-universal: along any program $\prod_{t=1}^s (v_t(z_{i_t}), s_t(z_{i_t}))$, let $t^*$ be the minimum index over all $z \in \{0,1\}^N$ at which $s_{t^*}(z_{i_{t^*}}) = 0$ (or $s + 1$ if $s_t \equiv 1$ always). Fixing at most **one** variable $z_{i_{t^*}} = p^*_{i_{t^*}}$ (where $p^*$ attains $t^*$) forces the reset step $\tau(z) = t^*$ and output bit $B_{\mathrm{final}}(z) = \mathbb{1}[t^* = s+1]$ to be constant on the entire codimension-$\le 1$ subcube, on which both components $V_{\mathrm{final}}(z)(0)$ and $V_{\mathrm{final}}(z)(1)$ are pure affine linear functions modulo $6$. By the same mod-$6$ gadget with $c = 2$ congruences and $|I| \le 1$ fixed variable, $C_6 \circ U_1$ fails $\mathrm{IP}_{2, m}$ already at $m_0(C_6 \circ U_1) = 40 \cdot 36^2 + 2 = 51{,}842$.
