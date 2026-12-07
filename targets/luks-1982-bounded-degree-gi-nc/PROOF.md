# Parallel Complexity of Setwise Stabilizer, Coset Intersection, and Unipotent Vector Stabilizer in Nilpotent and Metabelian $p$-Groups

- **Target:** `targets/luks-1982-bounded-degree-gi-nc`
- **Primary Sources:**
  - E. M. Luks, *"Isomorphism of graphs of bounded valence can be tested in polynomial time"*, *J. Comput. System Sci.* 25(1) (1982), 42–65 (`10.1016/0022-0000(82)90009-5`).
  - E. M. Luks, *"Parallel algorithms for permutation groups and graph isomorphism"*, *Proc. 27th FOCS* (1986), 292–302 (`10.1109/SFCS.1986.39`).
  - L. Babai, E. M. Luks, and Á. Seress, *"Permutation groups in NC"*, *Proc. 19th STOC* (1987), 409–420 (`10.1145/28395.28439`); Univ. Oregon Tech. Report TR-1987-002.
  - P. McKenzie and S. A. Cook, *"The parallel complexity of abelian permutation group problems"*, *SIAM J. Comput.* 16(5) (1987), 880–909 (`10.1137/0216058`).
  - E. M. Luks and P. McKenzie, *"Parallel algorithms for solvable permutation groups"*, *J. Comput. System Sci.* 37(1) (1988), 39–62 (`10.1016/0022-0000(88)90044-X`).
  - K. Mulmuley, *"A fast parallel algorithm to compute the rank of a matrix over an arbitrary field"*, *Combinatorica* 7(1) (1987), 101–104 (`10.1007/BF02579205`).
  - E. M. Luks, *"Computing in solvable matrix groups"*, *Proc. 33rd FOCS* (1992), 111–120 (Univ. Oregon TR-1992-017).
  - V. Arvind and J. Köbler, *"The parallel complexity of graph canonization under abelian group action"*, *Algorithmica* 67(2) (2013), 247–276.
  - I. Komargodski, M. Naor, and E. Yogev, *"Secret-sharing for NP"* (graph isomorphism / parallel complexity context), IACR ePrint 2015/281.
- **Label:** Written proof, verified by exact pure-Python standard-library computation ([`verify.py`](verify.py), zero external dependencies, exact finite-field arithmetic and exact permutation group verification against exhaustive brute force). Note: this is an internal mathematical proof and mechanical verification, not external peer review.

---

## 1. Problem Statement, Main Theorems, and Honest Scope

### 1.1 Exact Problem Statements from the Primary Sources

In Luks (1982) and Luks (1986, Section 7), trivalent graph isomorphism ($\mathrm{GI}_3$) is placed in $\mathsf{P}$ and $\mathsf{NC}$-Turing reduced to finding setwise stabilizers in $2$-groups. Babai, Luks, and Seress (1987, Section 9, Open Problems 2 and 3) state explicitly:

> **Open Problem 2 (BLS 1987):** *"Find, in $\mathsf{NC}$, set-stabilizers in $2$-groups. By [Lu86], this would put trivalent graph isomorphism in $\mathsf{NC}$."*
>
> **Open Problem 3 (BLS 1987):** *"Find the descending central series of a nilpotent [permutation group in $\mathsf{NC}$]."*

While membership testing, order, center, normal closure, kernel of an action, derived series, composition series, pointwise stabilizers, and normalizer-guarded intersection $G \cap H$ / factorization $GH$ for arbitrary permutation groups $G \le S_n$ are all in $\mathsf{NC}$ (Babai–Luks–Seress 1987, Theorems 1.1–1.3 and 7.1), setwise stabilizer $\mathrm{Stab}_G(\Delta)$ and arbitrary subgroup/coset intersection $H_1 x \cap H_2$ were previously known to lie in $\mathsf{NC}$ only for **abelian** permutation groups (McKenzie–Cook 1987; Arvind–Köbler 2013 for abelian graph canonization) and permutation groups whose orbit constituents have polynomial size (Luks 1986, Section 7).

### 1.2 Main Theorems

We establish five new structural and algorithmic theorems that substantially advance the $\mathsf{NC}$ frontier for $2$-group (and $p$-group / nilpotent) setwise stabilizer, string isomorphism, subgroup intersection, coset intersection, and unipotent vector stabilizer:

> **Lemma 1 (Generalized Jordan-Block Nilpotency Lemma).**
> Let $\mathbb{F}$ be an arbitrary field, let $e \ge 2$ be an integer, and let $J$ be a finite-dimensional commutative associative $\mathbb{F}$-algebra (without identity) such that $z^e = 0$ for every $z \in J$. Put $D := \dim_{\mathbb{F}}(J) + 1$. Then:
> 1. For every integer $r \ge 1$ with $J^r \neq 0$,
>    $$\dim_{\mathbb{F}}(J) \ge \left(\frac{e}{e - 1}\right)^{r - 1},$$
>    and consequently $J^{\lceil e \ln D \rceil + 1} = 0$.
> 2. When $e = 2$, the bound sharpens to $\dim_{\mathbb{F}}(J) \ge 2^r - 1$ whenever $J^r \neq 0$, and consequently $J^{\lfloor \log_2 D \rfloor + 1} = 0$, which is **exact** for every $D = 2^k$ when $\operatorname{char}(\mathbb{F}) = 2$ (attained by $\mathbb{F}[x_1,\dots,x_k]/(x_1^2,\dots,x_k^2)$), while whenever $\operatorname{char}(\mathbb{F}) \neq 2$ the hypothesis $z^2 = 0$ ($\forall z \in J$) forces $J^2 = 0$.

> **Theorem 1 (Frobenius–Logarithm Filtration and Abelian Unipotent Vector Transporter in $\mathsf{NC}$).**
> Let $p$ be a prime and let $R = \mathbb{F}_p \cdot 1 \oplus \mathfrak{m}$ be a finite-dimensional commutative local $\mathbb{F}_p$-algebra of dimension $D = \dim_{\mathbb{F}_p}(R) \ge 2$ with nilpotent maximal ideal $\mathfrak{m}$.
> 1. Define the Frobenius ideal chain $I_0 := \mathfrak{m}$, $I_{t+1} := R \cdot \{z^p : z \in I_t\}$ for $0 \le t < L := \lceil \log_p D \rceil$ (so $I_L = 0$), and refine each interval $[I_t, I_{t+1}]$ by $K_{t,0} := I_t$, $K_{t,s+1} := (K_{t,s})^p + I_{t+1} = I_t^{p^{s+1}} + I_{t+1}$. Then this flattened chain $\mathfrak{m} = J_0 \supset J_1 \supset \dots \supset J_M = 0$ has total length
>    $$M \le \lceil \log_p D \rceil \cdot \bigl(1 + \lceil \log_p(\ln D + 2) \rceil\bigr) = O(\log D \cdot \log \log D)$$
>    uniformly over all primes $p \ge 2$, satisfies $(J_r)^p \subseteq J_{r+1}$ at every step, and the truncated logarithm $L_p(z) := \sum_{k=1}^{p-1} \frac{(-1)^{k-1}}{k} z^k$ induces a group isomorphism $(1 + J_r)/(1 + J_{r+1}) \xrightarrow{\sim} (J_r / J_{r+1}, +)$ for every $0 \le r < M$.
> 2. Consequently, given a permutation group $H \le S_n$, a prime $p \le \mathrm{poly}(n)$, a homomorphism $\rho : H \to \mathrm{GL}_d(\mathbb{F}_p)$ ($d \le \mathrm{poly}(n)$) whose image $\rho(H)$ is an **abelian unipotent** $p$-group (given by matrices on generators of $H$), and vectors $u_1, u_2 \in \mathbb{F}_p^d$, computing the right coset $\mathrm{Trans}_H(u_1, u_2) = \{h \in H : u_1 \cdot \rho(h) = u_2\}$ (and in particular the vector stabilizer $\mathrm{Stab}_H(u_1)$) is in **$\mathsf{NC}$**.

> **Theorem 2 (Metabelian $p$-Groups and Metabelian Nilpotent Groups in $\mathsf{NC}$).**
> Let $G \le \mathrm{Sym}(\Omega)$ ($|\Omega| = n$) be an arbitrary **metabelian $p$-group** (i.e., derived length $\le 2$: $G'' = 1$, for any prime $p \le n$, with **no** restriction on exponent, nilpotency class, orbit size, or group order). Then the following problems are all in **$\mathsf{NC}$**:
> 1. **Subgroup Intersection** ($H_1 \cap H_2$ for arbitrary $H_1, H_2 \le G$) and **Coset Intersection** ($H_1 x \cap H_2$ for $x \in G$).
> 2. **Setwise Stabilizer** ($\mathrm{Stab}_G(\Delta)$), **Set Transporter** ($\mathrm{Trans}_G(\Delta_1, \Delta_2)$), and **String Isomorphism** ($\mathrm{Iso}_G(x, y)$ for colorings $x, y : \Omega \to \Sigma$).
> 3. More generally, for any **metabelian nilpotent** permutation group $G \le \mathrm{Sym}(\Omega)$ (arbitrary mixed primes, including **all nilpotent permutation groups of nilpotency class $\le 3$**), Subgroup Intersection, Coset Intersection, and Setwise Stabilizer $\mathrm{Stab}_G(\Delta)$ are in **$\mathsf{NC}$**.

> **Corollary 2.1 (Graph and $k$-Uniform Hypergraph Isomorphism under Metabelian $p$-Group Action).**
> For any fixed $k \ge 2$, computing $\mathrm{Iso}_G(\mathcal{H}_1, \mathcal{H}_2)$ and $\mathrm{Aut}_G(\mathcal{H}_1)$ for $k$-uniform hypergraphs (in particular, ordinary graphs for $k = 2$) on $n$ vertices under the induced action of any metabelian $p$-group $G \le S_n$ (acting faithfully on $V \sqcup \binom{V}{k}$) is in **$\mathsf{NC}$** (and $\mathrm{Aut}_G(\mathcal{H}_1)$ is in $\mathsf{NC}$ for any metabelian nilpotent group $G \le S_n$, including all nilpotent groups of class $\le 3$). This strictly extends McKenzie–Cook (1987) and Arvind–Köbler (2013) from abelian groups (derived length $1$) to metabelian nilpotent/$p$-groups (derived length $2$, which include groups of exponential order $2^{\Omega(n)}$ and linear nilpotency class $\Theta(n)$ such as $\mathbb{Z}_2 \wr \mathbb{Z}_{2^k}$ and $\mathbb{F}_2^{2d} \rtimes \mathbb{F}_2^{d^2}$).

> **Theorem 3 (Bounded-Derived-Length $p$-Groups with Polylogarithmic Commutator-Factor Exponents in $\mathsf{NC}$).**
> Let $G \le S_n$ be a $p$-group ($p \le \mathrm{poly}(n)$) of derived length $\ell$ whose derived series $G = G^{(0)} \triangleright G^{(1)} \triangleright \dots \triangleright G^{(\ell)} = 1$ has factor exponents $e_i := \exp(G^{(i)} / G^{(i+1)})$ for $1 \le i \le \ell - 1$ (with **no** bound on $e_0 = \exp(G / G^{(1)})$).
> 1. For any unipotent linear representation $\rho : G \to \mathrm{GL}_d(\mathbb{F}_p)$ ($d \le \mathrm{poly}(n)$) and vectors $u_1, u_2 \in \mathbb{F}_p^d$, computing $\mathrm{Trans}_G(u_1, u_2)$ (and $\mathrm{Stab}_G(u_1)$) takes polynomial processors and parallel depth
>    $$\left(\prod_{i=1}^{\ell - 1} \bigl(\lceil e_i \ln((d + \ell)^2) \rceil + 1\bigr)\right) \cdot \mathrm{polylog}(n).$$
> 2. Consequently, for every fixed derived length $\ell = O(1)$ and polylogarithmic commutator-factor exponents $e_1, \dots, e_{\ell - 1} = \mathrm{polylog}(n)$ (in particular, every subgroup of the $\ell$-fold wreath product $W_\ell(H) = \mathbb{Z}_2 \wr (\mathbb{Z}_2 \wr \dots \wr H)$ with arbitrary abelian $2$-group top $H$, which achieves exponential order $2^{(1 - 2^{1-\ell})n}$ and linear nilpotency class $\Theta(n)$), **Vector Stabilizer / Transporter** over $\mathbb{F}_p$, **Setwise Stabilizer / Set Transporter**, **String Isomorphism**, **Subgroup Intersection**, and **Coset Intersection** are all in **$\mathsf{NC}$**.
> 3. Moreover, if $e_1, \dots, e_{\ell - 1} = O(1)$ and $\ell = o(\log n / \log \log n)$, all of these problems admit polynomial-processor parallel algorithms of **subpolynomial depth $n^{o(1)}$**.

> **Theorem 4 (Nilpotency-Class-$c$ Subgroup and Coset Intersection in Depth $O(c \cdot \mathrm{polylog}(n))$).**
> Let $G \le S_n$ be an arbitrary nilpotent permutation group of nilpotency class $c$ (with **no** restriction on derived length, exponent, or primes). Given $H_1, H_2 \le G$ and $x \in G$, computing $H_1 \cap H_2$ and $H_1 x \cap H_2$ takes polynomial processors and parallel depth $O(c \cdot \mathrm{polylog}(n))$. In particular, for all nilpotent permutation groups of **polylogarithmic nilpotency class $c = \mathrm{polylog}(n)$**, Subgroup Intersection and Coset Intersection lie in **$\mathsf{NC}$**.

> **Theorem 5 (Exact $\mathsf{NC}$-Turing Equivalence of $2$-Group String Automorphism and $\mathrm{2Grp\text{-}CocycleZero}$).**
> Define $\mathrm{2Grp\text{-}CocycleZero}$ to be the special case of $2$-group setwise stabilizer in which $G \le \mathbb{F}_2^m \rtimes Q$ acts on $m$ ordered pairs $\{(i, 0), (i, 1) : i \in [m]\}$ and $\Delta = \{(i, 0) : i \in [m]\}$ (equivalently, computing $\{g \in G : c(g) = 0\}$ for a $1$-cocycle $c : G \to \mathbb{F}_2^m$, an instance of unipotent vector stabilizer in $\mathrm{GL}_{m+1}(\mathbb{F}_2)$). Then $2$-group String Automorphism $\mathrm{Aut}_G(x)$ and Setwise Stabilizer $\mathrm{Stab}_G(\Delta)$ on $n$ points reduce to at most $\lfloor \log_2 n \rfloor$ sequential calls — and $2$-group String Isomorphism $\mathrm{Iso}_G(x, y)$ reduces to at most $\lfloor \log_2 n \rfloor + 1$ sequential calls — to $\mathrm{2Grp\text{-}CocycleZero}$ (with $\mathsf{NC}$ overhead between calls). By Luks (1986), $\mathrm{2Grp\text{-}CocycleZero} \in \mathsf{NC}$ if and only if $2$-group setwise stabilizer is in $\mathsf{NC}$, which implies $\mathrm{GI}_3 \in \mathsf{NC}$.

### 1.3 Honest Scope and What Remains Open

To be completely transparent about the boundary of what is proved:
- **General $2$-group setwise stabilizer and $\mathrm{GI}_3 \in \mathsf{NC}$ vs $\mathsf{P}$-completeness remain open.** Our theorems do **not** place unrestricted $2$-group setwise stabilizer (where derived length can reach $\log_2 n$, as in $\mathrm{Syl}_2(S_{2^k})$) or general $\mathrm{GI}_3$ into $\mathsf{NC}$, nor do they establish $\mathsf{P}$-completeness.
- **Exact frontier isolated by Theorems 1–5:**
  1. For $\mathrm{Syl}_2(S_{2^k})$, every derived factor $G^{(i)}/G^{(i+1)}$ has exponent $e_i = 2$, so Theorem 3's depth bound evaluates to $(O(\log n))^{\log_2 n - 1} = n^{\Theta(\log \log n)}$ — the sole barrier in Theorem 3 is the multiplicative composition of $O(\log n)$ rounds per derived-series layer across $\ell = \log_2 n$ layers.
  2. At constant derived length $\ell = 3$ (and nilpotency class $4$), Theorem 3 puts setwise stabilizer in $\mathsf{NC}$ whenever $\exp(G^{(1)}/G^{(2)}) = \mathrm{polylog}(n)$ and $\exp(G^{(2)}) = \mathrm{polylog}(n)$, whereas the case where $G^{(1)}/G^{(2)}$ has super-polylogarithmic exponent $e_1 = n^{\Omega(1)}$ (i.e., **metabelian unipotent vector stabilizer with unbounded commutator exponent**) remains the sharpest open subclass beyond Theorem 2.
  3. Theorem 4 resolves subgroup/coset intersection for all polylog-class nilpotent groups without exponent bounds, while setwise stabilizer for nilpotency class $4$ with unbounded commutator exponent remains open.

---

## 2. Preliminaries, Conventions, and Basic $\mathsf{NC}$ Subroutines

### 2.1 Permutation and Matrix Action Conventions

Throughout, permutations $g, h \in \mathrm{Sym}(\Omega)$ act on the **right**: we write $\alpha^g$ (or $g(\alpha)$ in code) for the image of $\alpha \in \Omega$, and composition satisfies $\alpha^{g h} = (\alpha^g)^h$. Under right action:
- The commutator is $[g, h] := g^{-1} h^{-1} g h$, and conjugation is $a^g := g^{-1} a g$, satisfying $(a^{g_1})^{g_2} = a^{g_1 g_2}$.
- For subsets $\Delta_1, \Delta_2 \subseteq \Omega$, the set transporter $\mathrm{Trans}_G(\Delta_1, \Delta_2) := \{g \in G : \Delta_1^g = \Delta_2\}$ is either empty or a **right coset** $\mathrm{Stab}_G(\Delta_1) \cdot g_0$.
- For subgroups $H_1, H_2 \le G$ and $x \in G$, the coset intersection $H_1 x \cap H_2$ is either empty or a **right coset** $(H_1 \cap H_2) \cdot y_0$ (if $y_0 = h_1 x \in H_2$ and $s \in H_1 \cap H_2$, then $s y_0 = (s h_1) x \in H_1 x \cap H_2$).
- Linear representations $\rho : H \to \mathrm{GL}_d(\mathbb{F}_p)$ act on **row vectors** $v \in \mathbb{F}_p^{1 \times d}$ on the right: $v \mapsto v \cdot \rho(h)$, with $\rho(g h) = \rho(g) \rho(h)$. The vector transporter $\mathrm{Trans}_H(u_1, u_2) := \{h \in H : u_1 \cdot \rho(h) = u_2\}$ is either empty or a right coset $\mathrm{Stab}_H(u_1) \cdot h_0$.
- A right $1$-cocycle $\psi : H \to V$ into a right $\mathbb{F}_p[H]$-module $V$ (with right action $v \mapsto v \cdot R(h)$) satisfies $\psi(g_1 g_2) = \psi(g_1) R(g_2) + \psi(g_2)$. Its associated affine representation $\Phi : H \to \mathrm{GL}(V \oplus \mathbb{F}_p)$ is
  $$\Phi(h) := \begin{pmatrix} R(h) & 0 \\ \psi(h) & 1 \end{pmatrix},$$
  which satisfies $\Phi(g_1 g_2) = \Phi(g_1)\Phi(g_2)$ and $(0, 1) \cdot \Phi(h) = (\psi(h), 1)$.

### 2.2 Standard $\mathsf{NC}$ Primitives

We invoke the following deterministic $\mathsf{NC}$ results as black-box primitives on permutation groups $G, H \le \mathrm{Sym}(\Omega)$ ($|\Omega| = n$) given by generating sets of size $\mathrm{poly}(n)$:
1. **BLS87 Strong Generating Set & Basic Operations** (Babai–Luks–Seress 1987, Theorems 1.1–1.3): computing an $\mathsf{NC}$-efficient strong generating set (SGS) of size $O(n^2)$ (keeping generator counts bounded by $O(n^2)$ after every group operation), membership testing $x \in G$, group order $|G|$, center $Z(G)$, and pointwise set stabilizer $G_{(\Delta)}$ are all in $\mathsf{NC}$.
2. **BLS87 Normal-Subgroup Operations** (Babai–Luks–Seress 1987, Theorem 7.1(1)–(6)): computing normal closure $\mathrm{NCl}_G(X)$, kernel $\ker(\pi)$ of a homomorphism $\pi : G \to \mathrm{Sym}(\Gamma)$ with $|\Gamma| \le \mathrm{poly}(n)$, derived subgroup $[G, G]$ and derived series $G^{(i)}$, intersection $G \cap H$ when $G$ normalizes $H$, and factorization $x = g h$ ($g \in G, h \in H$) for $x \in G H$ when $G$ normalizes $H$ are all in $\mathsf{NC}$.
3. **Finite-Field Linear Algebra & Matrix-Algebra Closure** (Mulmuley 1987; Borodin–von zur Gathen–Hopcroft 1982; Luks–McKenzie 1988, Theorem 1.10): over any prime field $\mathbb{F}_p$ with $p \le \mathrm{poly}(n)$, computing matrix rank, selecting a linearly independent subset (basis) of a list of vectors, solving linear systems $A x = b$, and computing a basis of the associative $\mathbb{F}_p$-subalgebra $\mathbb{F}_p[M_1, \dots, M_m] \subseteq M_d(\mathbb{F}_p)$ (via $O(\log d)$ squaring rounds $V_{k+1} = \mathrm{span}(V_k \cdot V_k)$) are all in deterministic $\mathsf{NC}$.
4. **Structure Forest and Orbit Transversals** (Luks–McKenzie 1988; BLS87): computing orbits, a Schreier-graph transversal of a subgroup of index $r \le n$ acting regularly on $r$ blocks, and a structure forest of a permutation group (in particular, a system of size-$2$ blocks on every nontrivial orbit of a $2$-group) are in $\mathsf{NC}$.
5. **Unipotent Representation Evaluation on Subgroup Generators (BLS87 §5.1, §7.1(6)):** Given $H = \langle S_H \rangle \le S_n$ and a homomorphism $\rho : H \to \mathrm{GL}_d(\mathbb{F}_p)$ ($p, d \le \mathrm{poly}(n)$) whose image $\rho(H)$ is a unipotent $p$-group (specified by matrices on $S_H$), an $\mathsf{NC}$-efficient SGS computed once on $H$ expresses any $g \in H$ as a polylog-depth, polynomial-size algebraic circuit (using multiplication, inversion, and $\mathrm{poly}(n)$-bit powering) in the initial generators $S_H$ (and for $p$-groups, Luks–McKenzie 1988's PCB factorization directly gives a canonical product of $\le n \log_2 n$ precomputed basis elements). Because every $M = I_d + N \in \rho(H)$ is unipotent over $\mathbb{F}_p$, we have $N^d = 0$ and hence $M^q = (I_d + N)^q = I_d + N^q = I_d$ for $q := p^{\lceil \log_p d \rceil} < p d \le \mathrm{poly}(n)$. Thus every powering gate $M^E$ (even for $\mathrm{poly}(n)$-bit $E$) reduces to $M^{E \bmod q}$ (computing $E \bmod q$ in $\mathsf{NC}^1$, followed by $O(\log q)$ matrix squarings in $\mathsf{NC}^2$), so evaluating the polylog-depth circuit yields $\rho(g)$ in $\mathsf{NC}$ for any $g \in H$ without accumulating depth across rounds.

### 2.3 Two Elementary $\mathsf{NC}$ Subroutines

> **Lemma 2.1 (Cycle-by-Cycle CRT Sylow Splitting of Nilpotent Permutation Groups in $\mathsf{NC}^2$).**
> Given a nilpotent permutation group $G = \langle S \rangle \le S_n$, generating sets for all nontrivial Sylow $p$-subgroups $G_p$ ($p \le n$ prime) such that $G = \prod_p G_p$, as well as the $p$-parts $x_p$ of any $x \in G$, are computable in $\mathsf{NC}^2$.

*Proof.* Every prime dividing $|G|$ is at most $n$. For a fixed $g \in S$ and a fixed prime $p \le n$, decompose $g$ into disjoint cycles in $\mathsf{NC}^2$ (via transitive closure of the functional graph of $g$). Let $p^{e_p}$ be the maximum power of $p$ dividing any cycle length of $g$, and for each prime $q \neq p$ let $q^{e_q}$ be the maximum power of $q$ dividing any cycle length of $g$. By the Chinese Remainder Theorem, there exists an integer $E$ satisfying $E \equiv 1 \pmod{p^{e_p}}$ and $E \equiv 0 \pmod{q^{e_q}}$ for every $q \neq p$; then $g_p := g^E \in \langle g \rangle$ is the unique $p$-part of $g$.

Crucially, we compute $g^E$ without forming the potentially $\Theta(n)$-bit integer $E$: on each cycle $C$ of $g$ of length $\ell = p^a u$ ($\gcd(u, p) = 1$, $\ell \le n$), the congruence $E \equiv 1 \pmod{p^a}$ and $E \equiv 0 \pmod{u}$ uniquely determines $E \bmod \ell$: if $a = 0$ then $E \equiv 0 \pmod{\ell}$ (so $g^E|_C = \mathrm{id}$), and if $a \ge 1$ then $E \equiv u \cdot (u^{-1} \bmod p^a) \pmod{\ell}$, computable in $\mathsf{NC}^1$ since $\ell \le n$. Evaluating $(g|_C)^{E \bmod \ell}$ in parallel across all cycles yields $g_p = g^E$ in $\mathsf{NC}^2$. Since $G$ is nilpotent, $G = \prod_{p \le n} G_p$ and the projection $g \mapsto g_p$ is a homomorphism, so $G_p = \langle g_p : g \in S \rangle$. $\square$

> **Lemma 2.2 (Basis and Coordinate Extraction for Elementary Abelian $p$-Quotients in $\mathsf{NC}$).**
> Let $N_{\mathrm{bot}} \triangleleft N_{\mathrm{top}} \le S_n$ be permutation groups (given by generating sets of size $\mathrm{poly}(n)$) such that the quotient $V := N_{\mathrm{top}} / N_{\mathrm{bot}}$ is an elementary abelian $p$-group ($p \le n$). Then in $\mathsf{NC}$ one can:
> 1. compute elements $b_1, \dots, b_d \in N_{\mathrm{top}}$ ($d = \dim_{\mathbb{F}_p}(V) \le n \log_2 n$) whose images form an $\mathbb{F}_p$-basis of $V$;
> 2. given any $x \in N_{\mathrm{top}}$, compute its unique coordinate vector $(c_1, \dots, c_d) \in \mathbb{F}_p^d$ such that $x \equiv b_1^{c_1} \cdots b_d^{c_d} \pmod{N_{\mathrm{bot}}}$.

*Proof.* (1) Let $g_1, \dots, g_m$ be the generators of $N_{\mathrm{top}}$ ($m \le \mathrm{poly}(n)$). In parallel for every $i \in \{1, \dots, m\}$, test whether $g_i \in \langle g_1, \dots, g_{i-1}, N_{\mathrm{bot}} \rangle$ via BLS87 membership testing in $\mathsf{NC}$, and keep those $g_i$ for which the answer is negative. Writing $W_i := \langle g_1, \dots, g_i, N_{\mathrm{bot}} \rangle / N_{\mathrm{bot}} \le V$, we have $\dim_{\mathbb{F}_p}(W_i) = \dim_{\mathbb{F}_p}(W_{i-1}) + 1$ precisely when $g_i \notin \langle g_1, \dots, g_{i-1}, N_{\mathrm{bot}} \rangle$. Hence the retained elements $B = \{b_1, \dots, b_d\}$ form an exact $\mathbb{F}_p$-basis of $V$, with $d = \log_p |V| \le \log_2(n!) \le n \log_2 n$.

(2) For each $r \in \{1, \dots, d\}$ and each $c \in \{0, 1, \dots, p-1\}$ in parallel ($d \cdot p \le n^2 \log_2 n$ parallel tests), test whether
$$x \cdot b_r^{-c} \in \bigl\langle B \setminus \{b_r\},\; N_{\mathrm{bot}} \bigr\rangle$$
via BLS87 membership testing. Because $B$ is a basis of the $\mathbb{F}_p$-vector space $V$, there is a unique $c \in \{0, \dots, p-1\}$ passing this hyperplane membership test, and it equals the $r$-th coordinate $c_r$ of $x N_{\mathrm{bot}}$. $\square$

---

## 3. Generalized Jordan-Block Nilpotency and the Frobenius–Logarithm Filtration

### 3.1 Proof of Lemma 1 (Generalized Jordan-Block Nilpotency Lemma)

*Proof of Lemma 1.* Let $d_e(r)$ denote the minimum of $\dim_{\mathbb{F}}(J)$ over all finite-dimensional commutative associative $\mathbb{F}$-algebras $J$ satisfying $z^e = 0$ for all $z \in J$ and $J^r \neq 0$.

- **Base case ($r = 1$):** If $J^1 = J \neq 0$, then $\dim_{\mathbb{F}}(J) \ge 1 = \bigl(\frac{e}{e - 1}\bigr)^0$ (and $1 = 2^1 - 1$ for $e = 2$).
- **Inductive step ($r \ge 2$):** Assume $J^r \neq 0$. Since $J^r = \mathrm{span}_{\mathbb{F}}\{x y : x \in J, y \in J^{r-1}\}$, there exists $x \in J$ such that $x \cdot J^{r - 1} \neq 0$. Consider the $\mathbb{F}$-linear multiplication endomorphism $T_x : J \to J$, $T_x(y) := x y$. By associativity and the hypothesis $x^e = 0$, we have $T_x^e(y) = x^e y = 0$ for all $y \in J$, so $T_x^e = 0$.

  Because the minimal polynomial of $T_x$ divides $t^e$ (which splits completely over $\mathbb{F}$), $T_x$ admits a Jordan normal form over $\mathbb{F}$ whose Jordan blocks have sizes $i \in \{1, 2, \dots, e\}$. Let $n_i \ge 0$ be the number of blocks of size $i$. Then
  $$\dim_{\mathbb{F}}(J) = \sum_{i=1}^{e} i \, n_i \qquad \text{and} \qquad \dim_{\mathbb{F}}(J / \ker T_x) = \mathrm{rank}(T_x) = \sum_{i=1}^{e} (i - 1) \, n_i.$$
  For every $i \in \{1, \dots, e\}$, we have $i(e - 1) - e(i - 1) = e - i \ge 0$, hence $i \ge \frac{e}{e - 1}(i - 1)$, which gives
  $$\dim_{\mathbb{F}}(J) \ge \frac{e}{e - 1} \dim_{\mathbb{F}}(J / \ker T_x).$$
  Because $J$ is commutative, $\ker T_x = \{y \in J : x y = 0\}$ is a two-sided ideal of $J$, so the quotient $\bar{J} := J / \ker T_x$ is again a commutative associative $\mathbb{F}$-algebra satisfying $z^e = 0$ for all $z \in \bar{J}$. Moreover, $x \cdot J^{r-1} \neq 0$ implies $J^{r - 1} \not\subseteq \ker T_x$, so $\bar{J}^{r - 1} \neq 0$. By the induction hypothesis,
  $$\dim_{\mathbb{F}}(J) \ge \frac{e}{e - 1} \dim_{\mathbb{F}}(\bar{J}) \ge \frac{e}{e - 1} \left(\frac{e}{e - 1}\right)^{r - 2} = \left(\frac{e}{e - 1}\right)^{r - 1}.$$

  Now suppose for contradiction that $J^r \neq 0$ for $r := \lceil e \ln D \rceil + 1$ (where $D = \dim_{\mathbb{F}}(J) + 1 \ge 2$). Using $\ln\bigl(\frac{e}{e - 1}\bigr) = \int_{e-1}^{e} \frac{dt}{t} > \frac{1}{e}$, we obtain
  $$\ln \dim_{\mathbb{F}}(J) \ge (r - 1) \ln\!\left(\frac{e}{e - 1}\right) > \lceil e \ln D \rceil \cdot \frac{1}{e} \ge \ln D > \ln(D - 1) = \ln \dim_{\mathbb{F}}(J),$$
  a contradiction. Thus $J^{\lceil e \ln D \rceil + 1} = 0$.

- **Sharp bound for $e = 2$:** When $e = 2$, $x^2 = 0$ implies $x J \subseteq \ker T_x$ and $x \in \ker T_x$. Moreover, $x \notin x J$: if $x = x y$ for some $y \in J$, then repeated substitution yields $x = x y^r = 0$ (since $y^2 = 0$ and $r \ge 2$), contradicting $x J^{r-1} \neq 0$. Therefore
  $$\dim_{\mathbb{F}}(\ker T_x) \ge \dim_{\mathbb{F}}(x J) + 1 = \dim_{\mathbb{F}}(J / \ker T_x) + 1,$$
  so $\dim_{\mathbb{F}}(J) = \dim_{\mathbb{F}}(\ker T_x) + \dim_{\mathbb{F}}(J / \ker T_x) \ge 2 \dim_{\mathbb{F}}(\bar{J}) + 1$. Inducting from $d_2(1) \ge 1 = 2^1 - 1$ gives $\dim_{\mathbb{F}}(J) \ge 2^r - 1$, i.e., $D = \dim_{\mathbb{F}}(J) + 1 \ge 2^r$, hence $r \le \lfloor \log_2 D \rfloor$ and $J^{\lfloor \log_2 D \rfloor + 1} = 0$. When $\operatorname{char}(\mathbb{F}) = 2$, sharpness at $D = 2^k$ is witnessed by $R = \mathbb{F}[x_1,\dots,x_k]/(x_1^2,\dots,x_k^2)$ with $J = (x_1,\dots,x_k)$ (where $(a + b)^2 = a^2 + b^2 = 0$ so $z^2 = 0$ for all $z \in J$, while $x_1 \cdots x_k \neq 0$ and $J^{k+1} = 0$). By contrast, when $\operatorname{char}(\mathbb{F}) \neq 2$, the hypothesis $z^2 = 0$ ($\forall z \in J$) forces $2ab = (a + b)^2 - a^2 - b^2 = 0 \implies ab = 0$ for all $a, b \in J$, so $J^2 = 0$. $\square$

### 3.2 Truncated Logarithm Isomorphism over $\mathbb{F}_p$

> **Lemma 3.1 (Truncated Logarithm Isomorphism).**
> Let $p$ be a prime, let $R$ be a commutative associative $\mathbb{F}_p$-algebra with identity $1$, and let $K \triangleleft R$ be a nilpotent ideal. Define the truncated logarithm polynomial
> $$L_p(T) := \sum_{k=1}^{p-1} \frac{(-1)^{k-1}}{k} T^k \in \mathbb{F}_p[T].$$
> Then the map $\lambda : 1 + K \to K / K^p$ given by $\lambda(1 + a) := L_p(a) + K^p$ is a surjective group homomorphism from $(1 + K, \cdot)$ onto $(K / K^p, +)$ with kernel $\ker(\lambda) = 1 + K^p$. In particular, $(1 + K)/(1 + K^p) \cong (K / K^p, +)$ is an elementary abelian $p$-group.

*Proof.* Every denominator $1 \le k \le p - 1$ is invertible in the localization $\mathbb{Z}_{(p)} = \{a/b \in \mathbb{Q} : p \nmid b\}$, so $L_p(T) \in \mathbb{Z}_{(p)}[T]$ and $E_p(T) := \sum_{k=0}^{p-1} \frac{1}{k!} T^k \in \mathbb{Z}_{(p)}[T]$ are well-defined polynomials with well-defined reductions modulo $p$. In the formal power series ring $\mathbb{Q}[[X, Y]]$, the exact identities
$$\ln\bigl((1 + X)(1 + Y)\bigr) = \ln(1 + X) + \ln(1 + Y), \qquad \exp(\ln(1 + T)) = 1 + T, \qquad \ln(\exp(T)) = T$$
imply that the polynomials
$$L_p(X + Y + XY) - L_p(X) - L_p(Y) \in \mathbb{Z}_{(p)}[X, Y], \qquad E_p(L_p(T)) - (1 + T) \in \mathbb{Z}_{(p)}[T], \qquad L_p(E_p(T) - 1) - T \in \mathbb{Z}_{(p)}[T]$$
have zero coefficients in all total degrees $\le p - 1$, and therefore lie in $(X, Y)^p \mathbb{Z}_{(p)}[X, Y]$ and $T^p \mathbb{Z}_{(p)}[T]$ respectively. Reducing modulo $p$ and evaluating at arbitrary elements $a, b \in K$ yields:
1. $L_p(a + b + ab) \equiv L_p(a) + L_p(b) \pmod{K^p}$, so $\lambda\bigl((1+a)(1+b)\bigr) = \lambda(1+a) + \lambda(1+b)$.
2. If $a \in K^p$, then $L_p(a) \in K^p$, so $1 + K^p \subseteq \ker(\lambda)$; conversely, if $L_p(a) \in K^p$, then $1 + a \equiv E_p(L_p(a)) \equiv E_p(0) = 1 \pmod{K^p}$, so $a \in K^p$ and $\ker(\lambda) = 1 + K^p$.
3. For any $b \in K$, $E_p(b) = 1 + \sum_{k=1}^{p-1} \frac{b^k}{k!} \in 1 + K$ satisfies $\lambda(E_p(b)) = L_p(E_p(b) - 1) + K^p = b + K^p$, proving surjectivity. $\square$

### 3.3 Proof of Theorem 1 (Frobenius–Logarithm Filtration and Abelian Unipotent Vector Transporter in $\mathsf{NC}$)

*Proof of Theorem 1.*

**Part 1 (Filtration length and structure).** Since $\dim_{\mathbb{F}_p}(\mathfrak{m}) = D - 1$ and $\mathfrak{m}$ is nilpotent, the chain $\mathfrak{m} \supseteq \mathfrak{m}^2 \supseteq \dots$ must strictly drop in dimension at every step until reaching $0$, so $\mathfrak{m}^D = 0$. By induction on $t$, $I_t \subseteq \mathfrak{m}^{p^t}$, hence for $L := \lceil \log_p D \rceil$ we have $p^L \ge D$ and $I_L \subseteq \mathfrak{m}^D = 0$.

Fix $0 \le t < L$, and consider the quotient algebra $R_t := R / I_{t+1}$ and its ideal $J_t := I_t / I_{t+1}$. By definition of $I_{t+1} = R \cdot \{z^p : z \in I_t\}$, every $z \in J_t$ satisfies $z^p = 0$ in $R_t$. Since $1 \notin I_t$, we have $\dim_{\mathbb{F}_p}(J_t) \le \dim_{\mathbb{F}_p}(\mathfrak{m}) = D - 1$, so by Lemma 1 (with $e = p$),
$$J_t^{\lceil p \ln D \rceil + 1} = 0 \quad \text{in } R_t, \qquad \text{i.e.,} \qquad I_t^{\lceil p \ln D \rceil + 1} \subseteq I_{t+1}.$$
Now define $K_{t,0} := I_t$ and $K_{t,s+1} := (K_{t,s})^p + I_{t+1}$ for $s \ge 0$. In any commutative ring, $(A + B)^p \subseteq A^p + B$ for ideals $A, B$, so inductively $K_{t,s} = I_t^{p^s} + I_{t+1}$. Choosing $s_0 := 1 + \lceil \log_p(\ln D + 2) \rceil$, we have
$$p^{s_0} \ge p(\ln D + 2) > \lceil p \ln D \rceil + 1,$$
so $I_t^{p^{s_0}} \subseteq I_{t+1}$ and hence $K_{t,s_0} = I_{t+1}$. Concatenating the chains $\{K_{t,s}\}_{0 \le s < s_0}$ across $0 \le t < L$ (followed by $J_M = 0$) yields a chain $\mathfrak{m} = J_0 \supset J_1 \supset \dots \supset J_M = 0$ of total length
$$M \le L \cdot s_0 \le \lceil \log_p D \rceil \cdot \bigl(1 + \lceil \log_p(\ln D + 2) \rceil\bigr) = O(\log D \cdot \log \log D).$$
At every consecutive step $(J_r, J_{r+1}) = (K_{t,s}, K_{t,s+1})$, we have $(J_r)^p = (K_{t,s})^p \subseteq (K_{t,s})^p + I_{t+1} = J_{r+1}$. Passing to $R / J_{r+1}$, Lemma 3.1 gives the group isomorphism $L_p : (1 + J_r)/(1 + J_{r+1}) \xrightarrow{\sim} (J_r / J_{r+1}, +)$.

**Part 2 ($\mathsf{NC}$ Algorithm for Abelian Unipotent Vector Transporter).** Let $H = \langle S_H \rangle \le S_n$, let $p \le \mathrm{poly}(n)$ be prime, let $\rho : H \to \mathrm{GL}_d(\mathbb{F}_p)$ have abelian unipotent image, and let $u_1, u_2 \in \mathbb{F}_p^d$. If $u_1 = 0$, return $(1, H)$ if $u_2 = 0$ and $\emptyset$ otherwise. Assume $u_1 \neq 0$.

1. **Constructing $\mathcal{A}$ and $R = \mathcal{A}/\mathfrak{a}$ in $\mathsf{NC}$:** Compute a basis of the commutative matrix algebra $\mathcal{A} := \mathbb{F}_p[\rho(S_H)] \subseteq M_d(\mathbb{F}_p)$ (including $I_d$) in $O(\log d)$ squaring rounds of $\mathbb{F}_p$-linear algebra. Each $N_g := \rho(g) - I_d$ ($g \in S_H$) is nilpotent and commutes with all others, so $\mathfrak{m}_{\mathcal{A}} := \sum_{g \in S_H} \mathcal{A} \cdot N_g$ is a nilpotent ideal with $\mathcal{A} = \mathbb{F}_p I_d \oplus \mathfrak{m}_{\mathcal{A}}$. Compute a basis $w_1, \dots, w_D$ of the cyclic submodule $W := u_1 \cdot \mathcal{A} \subseteq \mathbb{F}_p^d$ ($D \le d$), together with matrices $B_1, \dots, B_D \in \mathcal{A}$ such that $u_1 \cdot B_i = w_i$. Since $\mathcal{A}$ is commutative, $\mathfrak{a} := \{A \in \mathcal{A} : u_1 \cdot A = 0\}$ is a two-sided ideal of $\mathcal{A}$ and $R := \mathcal{A} / \mathfrak{a} \cong W$ as an $\mathcal{A}$-module, with multiplication table $B_i B_j \equiv \sum_k c_{ij}^k B_k \pmod{\mathfrak{a}}$ determined in $\mathsf{NC}$ by expressing $u_1 \cdot (B_i B_j)$ in the basis $\{w_1, \dots, w_D\}$. Writing $\pi_R : \mathcal{A} \to R$ for the canonical quotient map, we have $u_1 \cdot \rho(h) = u_1 \cdot A \iff \pi_R(\rho(h)) = \pi_R(A)$.

2. **Target reduction:** Test in $\mathsf{NC}$ whether $u_2 \in W$. If not, return $\emptyset$. Otherwise solve $u_2 = \sum_{i=1}^D \alpha_i w_i$ over $\mathbb{F}_p$ to obtain $a_0 := \sum_{i=1}^D \alpha_i \pi_R(B_i) \in R$. If $D = 1$, then $\mathfrak{m} = 0$ and $M = 0$ ($\rho(H)$ fixes $u_1$), so immediately return $H$ if $u_2 = u_1$ and $\emptyset$ otherwise. Assume $D \ge 2$. Let $\mathfrak{m} := \pi_R(\mathfrak{m}_{\mathcal{A}}) = R \cdot \{\pi_R(\rho(g)) - 1_R : g \in S_H\}$. Test whether $a_0 - 1_R \in \mathfrak{m}$; if not, return $\emptyset$ (as $\Phi(H) \subseteq 1_R + \mathfrak{m}$ where $\Phi := \pi_R \circ \rho$). Now $\mathrm{Trans}_H(u_1, u_2) = \{h \in H : \Phi(h) = a_0\}$.

3. **Computing the filtration $J_0 \supset \dots \supset J_M = 0$ in $\mathsf{NC}$:** Because $R$ is commutative of characteristic $p$, the Frobenius map $z \mapsto z^p$ is $\mathbb{F}_p$-linear on $R$ (since $(c_1 z_1 + c_2 z_2)^p = c_1^p z_1^p + c_2^p z_2^p = c_1 z_1^p + c_2 z_2^p$ for $c_i \in \mathbb{F}_p$). Thus a basis of $I_{t+1} = R \cdot \{z^p : z \in I_t\}$ is computed in $\mathsf{NC}$ by raising each basis element of $I_t$ to the $p$-th power via $O(\log p)$ squarings, multiplying by the $D$ basis elements of $R$, and extracting an $\mathbb{F}_p$-basis. Similarly, each ideal power $(K_{t,s})^p$ is computed in $O(\log p)$ repeated ideal-squaring rounds (each multiplying at most $D^2$ pairs of basis elements and extracting a basis). Total parallel depth for constructing the entire chain $J_0 \supset \dots \supset J_M = 0$ is $O(M \log p \cdot \log^2 D) = \mathrm{polylog}(n)$.

4. **Descending the chain in $M = O(\log D \cdot \log \log D)$ rounds:** Maintain a subgroup $D_r = \{h \in H : \Phi(h) \in 1_R + J_r\}$ (initially $D_0 = H$) and an element $h_0 \in H$ (initially $h_0 = 1$) such that $\Phi(h_0)^{-1} a_0 \in 1_R + J_r$. For $r = 0, 1, \dots, M - 1$ sequentially:
   - Compute a basis of the quotient vector space $W_r := J_r / J_{r+1} \cong \mathbb{F}_p^{s_r}$ ($s_r \le D \le d$).
   - By Part 1, the map $\theta_r : D_r \to W_r$, $\theta_r(h) := L_p(\Phi(h) - 1_R) \bmod J_{r+1}$ is a group homomorphism with $\ker(\theta_r) = D_{r+1}$. For every generator $g \in S_{D_r}$ in parallel, evaluate $\rho(g)$ in $\mathsf{NC}$ via Primitive 5 of Section 2.2 (from the fixed initial BLS87 SGS of $H$ and unipotent exponent $q = p^{\lceil\log_p d\rceil} < pd$), form $\Phi(g) = \pi_R(\rho(g))$, compute $z^1, \dots, z^{p-1}$ in parallel (via $O(\log p)$ squarings, since $p \le \mathrm{poly}(n)$) to evaluate $L_p(\Phi(g) - 1_R)$, and project to $W_r$.
   - Compute $w^* := L_p(\Phi(h_0^{-1}) a_0 - 1_R) \bmod J_{r+1} \in W_r$. Since $W_r$ has exponent $p$, $\theta_r(D_r) = \mathrm{span}_{\mathbb{F}_p}\{\theta_r(g) : g \in S_{D_r}\}$. Solve $\sum_{i} c_i \theta_r(g_i) = w^*$ over $\mathbb{F}_p$ ($0 \le c_i < p$). If no solution exists, then no $g \in D_r$ satisfies $\Phi(g) \equiv \Phi(h_0)^{-1} a_0 \pmod{J_{r+1}}$ and hence $\{h \in H : \Phi(h) = a_0\} = \emptyset$; return $\emptyset$.
   - Otherwise form $g^* := \prod_i g_i^{c_i} \in D_r$ via a balanced binary product tree of permutations (in $\mathsf{NC}$, since $|S_{D_r}| \le O(n^2)$ and $c_i < p \le \mathrm{poly}(n)$) and update $h_0 \leftarrow h_0 g^*$. Since $R$ is commutative and $L_p$ is an isomorphism on $(1 + J_r)/(1 + J_{r+1})$, $\Phi(h_0 g^*)^{-1} a_0 = \Phi(g^*)^{-1}(\Phi(h_0)^{-1} a_0) \in 1_R + J_{r+1}$.
   - Represent $W_r \cong \mathbb{F}_p^{s_r}$ faithfully as $s_r$ disjoint $p$-cycles on $p \cdot s_r \le \mathrm{poly}(n)$ points, and compute an $O(n^2)$-generator SGS for $D_{r+1} = \ker(\theta_r)$ via BLS87 Theorem 7.1(2) in $\mathsf{NC}$.

After $M = O(\log D \cdot \log \log D)$ rounds, $J_M = 0$, so $D_M = \{h \in H : \Phi(h) = 1_R\} = \mathrm{Stab}_H(u_1)$ and $\Phi(h_0) = a_0$. Because $\Phi(H)$ is abelian and $\ker(\Phi) \le D_M$, both $h_0 D_M$ and $D_M h_0$ equal $\mathrm{Trans}_H(u_1, u_2)$. Total parallel depth is $O(\log d \cdot \log \log d) \cdot \mathrm{polylog}(n) = \mathrm{polylog}(n)$ with $\mathrm{poly}(n)$ processors. $\square$

---

## 4. Metabelian $p$-Groups and Metabelian Nilpotent Groups in $\mathsf{NC}$ (Proof of Theorem 2)

### 4.1 Theorem 2A: Metabelian $p$-Group Subgroup and Coset Intersection in $\mathsf{NC}$

Let $G \le S_n$ be a metabelian $p$-group ($p \le n$ prime), let $H_1, H_2 \le G$, and let $x \in G$. We compute the right coset $H_1 x \cap H_2$ (which equals $H_1 \cap H_2$ when $x = 1$) in $\mathsf{NC}$.

**Step 1 (Commutator reduction to $y \in N = [G, G]$).**
Compute $N := [G, G] \triangleleft G$ via BLS87 Theorem 7.1(3). Since $G$ is metabelian, $N$ is abelian and $G / N$ is abelian. Therefore $H_1 N = \langle H_1, N \rangle$ and $H_2 N = \langle H_2, N \rangle$ are both normal in $G$, so $(H_1 N)(H_2 N) = \langle H_1, H_2, N \rangle$.
- Test $x \in \langle H_1, H_2, N \rangle$ via BLS87 membership; if false, then $x \notin H_1 H_2$ and $H_1 x \cap H_2 = \emptyset$.
- Otherwise, since $H_1 N$ normalizes $H_2 N$, apply BLS87 Theorem 7.1(6) to factor $x = u_1 u_2$ with $u_1 \in H_1 N$, $u_2 \in H_2 N$. Applying BLS87 Theorem 7.1(6) again (as $H_1$ and $H_2$ normalize $N$), factor $u_1 = a_1 n_1$ ($a_1 \in H_1, n_1 \in N$) and $u_2 = n_2 a_2$ ($n_2 \in N, a_2 \in H_2$). Set $y := n_1 n_2 \in N$, so $x = a_1 y a_2$. Then for all $h_1 \in H_1$,
  $$h_1 x \in H_2 \iff (h_1 a_1) y a_2 \in H_2 \iff (h_1 a_1) y \in H_2,$$
  so $H_1 x \cap H_2 = (H_1 y \cap H_2) \cdot a_2$.

**Step 2 (Normalizer reduction and $1$-cocycle formulation).**
Compute $L := H_1 N \cap H_2 N \triangleleft G$ via BLS87 Theorem 7.1(5) (since $H_1 N$ normalizes $H_2 N$), and then $\tilde{H}_1 := H_1 \cap L$ and $\tilde{H}_2 := H_2 \cap L$ via BLS87 Theorem 7.1(5) (since $L \triangleleft G$).
- **Claim:** $\tilde{H}_1 N = \tilde{H}_2 N = L$ and $H_1 y \cap H_2 = \tilde{H}_1 y \cap \tilde{H}_2$.
  *Proof:* If $z \in L \le H_1 N$, write $z = h_1 n$ ($h_1 \in H_1, n \in N \le L$); then $h_1 = z n^{-1} \in H_1 \cap L = \tilde{H}_1$, so $z \in \tilde{H}_1 N$. Symmetrically $\tilde{H}_2 N = L$. Moreover, if $h_1 y = h_2 \in H_2$ with $y \in N$, then $h_1 = h_2 y^{-1} \in H_1 \cap H_2 N = H_1 \cap L = \tilde{H}_1$ and $h_2 \in \tilde{H}_2$. $\square$

Compute $K_2 := \tilde{H}_2 \cap N$ via BLS87 Theorem 7.1(5). Since $\tilde{H}_2$ normalizes $\tilde{H}_2 \cap N$ and $N$ is abelian, **$K_2 \triangleleft \tilde{H}_2 N = L$**. Set $A := N / K_2$, an abelian $p$-group of exponent $\le n$ (every permutation in $N \le S_n$ has cycle lengths that are powers of $p$ at most $n$, so its order is at most $n$).

Define $\psi : \tilde{H}_1 \to A = N / K_2$ by factoring each $h_1 \in \tilde{H}_1 \le L = \tilde{H}_2 N$ as $h_1 = h_2 n$ ($h_2 \in \tilde{H}_2, n \in N$, via BLS87 Theorem 7.1(6)) and setting $\psi(h_1) := n K_2$.
- **Well-definedness:** If $h_2 n = h_2' n'$, then $(h_2')^{-1} h_2 = n' n^{-1} \in \tilde{H}_2 \cap N = K_2$, so $n K_2 = n' K_2$.
- **$1$-cocycle law:** Writing $A$ multiplicatively (with right conjugation action $a^g := g^{-1} a g$, which factors through the abelian quotient $L / N$ because $N$ is abelian), for $h_1 = h_2 n$ and $h_1' = h_2' n'$, since $(h_2')^{-1} n h_2' \in N$ commutes with $n' \in N$ we have $(h_2')^{-1} n h_2' = (n')^{-1} (h_2')^{-1} n h_2' n' = (h_1')^{-1} n h_1'$, and therefore
  $$h_1 h_1' = (h_2 h_2') \bigl((h_2')^{-1} n h_2' \cdot n'\bigr) \implies \psi(h_1 h_1') = \psi(h_1)^{h_1'} \cdot \psi(h_1').$$
- **Characterization of intersection:** For $h_1 = h_2 n \in \tilde{H}_1$, we have $h_1 y = h_2 (n y) \in \tilde{H}_2 \iff n y \in \tilde{H}_2 \cap N = K_2 \iff \psi(h_1) = y^{-1} K_2$. Setting $a^* := y^{-1} \in N$, we have
  $$H_1 y \cap H_2 = \{h_1 \in \tilde{H}_1 : \psi(h_1) = a^* K_2\} \cdot y.$$

**Step 3 (Descending the $p$-power filtration of $A = N / K_2$ in $e \le \lfloor \log_p n \rfloor$ rounds).**
Define the chain $N = N_0 \ge N_1 \ge \dots \ge N_e = K_2$ by $N_{k+1} := \langle \{g^p : g \in S_{N_k}\}, K_2 \rangle$. Because $K_2 \triangleleft L$ and $N_k / K_2 = A^{p^k}$ is characteristic in $A = N / K_2$, every $N_k$ is normal in $L$ ($N_k \triangleleft L$). Since $A$ is an abelian $p$-group of exponent $\le n$, we have $e \le \lfloor \log_p n \rfloor \le \lfloor \log_2 n \rfloor$ and every quotient $V_k := N_k / N_{k+1}$ is an elementary abelian $p$-group ($\mathbb{F}_p$-vector space of dimension $d_k \le n \log_2 n$).

We maintain a subgroup $B_k := \{h \in \tilde{H}_1 : \psi(h) \in N_k / K_2\} \le \tilde{H}_1$ and a representative $h^* \in \tilde{H}_1$ such that $\psi(h^*) \equiv a^* \pmod{N_k}$ (initially $B_0 = \tilde{H}_1$, $h^* = 1$). Notice that the set of all $h \in \tilde{H}_1$ satisfying $\psi(h) \equiv a^* \pmod{N_k}$ is the **right coset** $B_k h^*$: indeed, for $b \in B_k$,
$$\psi(b h^*) = \psi(b)^{h^*} \cdot \psi(h^*) \equiv \psi(h^*) \equiv a^* \pmod{N_k}.$$

For $k = 0, 1, \dots, e - 1$ sequentially:
1. Compute an $\mathbb{F}_p$-basis and coordinate extractor for $V_k = N_k / N_{k+1}$ via Lemma 2.2 in $\mathsf{NC}$, and let $\psi_k : B_k \to V_k$ be the induced $1$-cocycle $\psi_k(b) := \psi(b) \bmod N_{k+1}$.
2. For $b \in B_k$, we have $\psi(b h^*) \equiv a^* \pmod{N_{k+1}}$ if and only if $\psi(b)^{h^*} \equiv a^* \psi(h^*)^{-1} \pmod{N_{k+1}}$, i.e.,
   $$\psi_k(b) = v^* := \Bigl(h^* \bigl(a^* \psi(h^*)^{-1}\bigr) (h^*)^{-1}\Bigr) \bmod N_{k+1} \in V_k.$$
   (Since $a^* \psi(h^*)^{-1} \in N_k$, $N_k \triangleleft L$, and $h^* \in \tilde{H}_1 \le L$, the conjugate lies in $N_k$.)
3. Compute $B_k \cap N \triangleleft B_k$ via BLS87 Theorem 7.1(5). For every $z \in B_k \cap N$, we have $z = 1 \cdot z$ ($1 \in \tilde{H}_2$), so $\psi(z) = z K_2 \in N_k / K_2$ and hence $z \in N_k$. Let $T_k := \psi_k(B_k \cap N) \subseteq V_k$. Because $B_k \cap N \triangleleft B_k$ and $\psi_k(g^{-1} z g) = \psi_k(z) R_k(g)$ (where $R_k(g) \in \mathrm{GL}(V_k)$ is the right conjugation action of $g \in B_k$ on $V_k$), **$T_k$ is an $R_k(B_k)$-invariant subspace of $V_k$**.
4. **Step A (Commuting quotient via Theorem 1):** Form the quotient $\overline{V}_k := V_k / T_k$ (dimension $\bar{d}_k \le d_k \le n \log_2 n$), with induced right linear action $\overline{R}_k(g)$ and reduced $1$-cocycle $\overline{\psi}_k(g) := \psi_k(g) + T_k$, and affine representation
   $$\overline{\Phi}_k(g) := \begin{pmatrix} \overline{R}_k(g) & 0 \\ \overline{\psi}_k(g) & 1 \end{pmatrix} \in \mathrm{GL}_{\bar{d}_k + 1}(\mathbb{F}_p).$$
   For any $g, g' \in B_k$, we have $[g, g'] \in B_k \cap [G, G] = B_k \cap N$, so $\overline{R}_k([g, g']) = I$ (since $N$ acts trivially on $V_k$) and $\overline{\psi}_k([g, g']) = 0 \in V_k / T_k$ (since $\psi_k([g, g']) \in T_k$). Thus $\overline{\Phi}_k([g, g']) = I$, meaning **$\overline{\Phi}_k(B_k)$ is an abelian unipotent $p$-group**!
   Apply **Theorem 1** to $(B_k, \overline{\Phi}_k)$ with $u_1 = (0, \dots, 0, 1)$ and $u_2 = (\overline{v}^*, 1)$ to obtain in $\mathsf{NC}$ the coset $\{b \in B_k : \overline{\psi}_k(b) = \overline{v}^*\} = C_k b_0$ (where $C_k = \{b \in B_k : \psi_k(b) \in T_k\}$), or $\emptyset$ (in which case return $\emptyset$).
5. **Step B (Exact adjustment by $B_k \cap N$):**
   - Since $\psi_k(b_0) - v^* \in T_k = \psi_k(B_k \cap N)$ and $\psi_k|_{B_k \cap N} : B_k \cap N \to V_k$ is a linear map (as $R_k(z) = I$ for $z \in N$), solve a linear system over $\mathbb{F}_p$ to find $z_0 \in B_k \cap N$ (as a product of powers of generators of $B_k \cap N$) with $\psi_k(z_0) = v^* - \psi_k(b_0)$, and set $b^* := b_0 z_0 \in B_k$. Then
     $$\psi_k(b^*) = \psi_k(b_0) R_k(z_0) + \psi_k(z_0) = \psi_k(b_0) + (v^* - \psi_k(b_0)) = v^*.$$
     Update $h^* \leftarrow b^* h^*$, so $\psi(h^*) \equiv a^* \pmod{N_{k+1}}$.
   - Similarly, in parallel for each generator $c \in S_{C_k}$, find $z_c \in B_k \cap N$ with $\psi_k(z_c) = \psi_k(c)$, so $\psi_k(c z_c^{-1}) = 0$. Compute $Z_0 := \ker(\psi_k|_{B_k \cap N})$ via BLS87 Theorem 7.1(2), and set
     $$B_{k+1} := \bigl\langle \{c z_c^{-1} : c \in S_{C_k}\} \cup S_{Z_0} \bigr\rangle.$$
   - **Correctness of $B_{k+1}$:** Every generator of $B_{k+1}$ lies in $E := \{b \in B_k : \psi_k(b) = 0\}$, and $E$ is a subgroup of $B_k$, so $B_{k+1} \le E$. Conversely, let $b \in E \le C_k$. Write $b$ as a word in $S_{C_k}$. Since $c \equiv c z_c^{-1} \pmod{B_k \cap N}$ and $B_k \cap N \triangleleft C_k$ (as $B_k \cap N \le C_k \le B_k$ and $B_k \cap N \triangleleft B_k$), we can write $b = w \cdot z$ with $w \in \langle \{c z_c^{-1} : c \in S_{C_k}\} \rangle \le E$ and $z \in B_k \cap N$. Then $0 = \psi_k(b) = \psi_k(w) R_k(z) + \psi_k(z) = \psi_k(z)$, so $z \in Z_0$ and $b = w z \in B_{k+1}$. Hence $B_{k+1} = \{b \in B_k : \psi_k(b) = 0\}$.

After $e \le \lfloor \log_p n \rfloor$ sequential rounds, $N_e = K_2$, so $B_e = \tilde{H}_1 \cap \tilde{H}_2 = H_1 \cap H_2$ and $H_1 x \cap H_2 = B_e \cdot (h^* y a_2)$. Every round runs in $\mathsf{NC}$ and keeps generator counts $O(n^2)$ via BLS87 SGS, giving an $\mathsf{NC}$ algorithm. $\square$

### 4.2 Theorem 2B: Metabelian $p$-Group Setwise Stabilizer, Set Transporter, and String Isomorphism in $\mathsf{NC}$

Let $G \le \mathrm{Sym}(\Omega)$ ($|\Omega| = n$) be a metabelian $p$-group and $\Delta_1, \Delta_2 \subseteq \Omega$. We compute $\mathrm{Trans}_G(\Delta_1, \Delta_2)$ in $\mathsf{NC}$.

1. **Orbit decomposition:** Decompose $\Omega$ into $G$-orbits $\Omega_1, \dots, \Omega_t$ in $\mathsf{NC}$. Then $\mathrm{Trans}_G(\Delta_1, \Delta_2) = \bigcap_{j=1}^t \mathrm{Trans}_G(\Delta_1 \cap \Omega_j, \Delta_2 \cap \Omega_j)$. Once each orbit coset $C_j := \mathrm{Trans}_G(\Delta_1 \cap \Omega_j, \Delta_2 \cap \Omega_j)$ is computed in parallel, their $t$-way intersection is computed in $\lceil \log_2 t \rceil \le \lceil \log_2 n \rceil$ parallel rounds via a balanced binary tree of **Theorem 2A** (using $(H_1 g_1) \cap (H_2 g_2) = (H_1 (g_1 g_2^{-1}) \cap H_2) g_2$).
2. **Commutator block system on a single $G$-orbit $\Omega_j$:** Compute $A := [G, G] \triangleleft G$. Let $\mathcal{B}_j = \{B_1, \dots, B_r\}$ be the orbits of $A$ inside $\Omega_j$. Because $A \triangleleft G$ and $G$ is transitive on $\Omega_j$, $\mathcal{B}_j$ is a $G$-invariant block system of $r$ blocks of equal size $s = |\Omega_j|/r$. Because $A$ acts trivially on $\mathcal{B}_j$ and $G/A$ is abelian, the induced action $G|_{\mathcal{B}_j}$ is transitive and abelian, hence **regular** of order $r \le n$.
   Compute $K_j := \ker(G \to \mathrm{Sym}(\mathcal{B}_j))$ in $\mathsf{NC}$ (BLS87 Theorem 7.1(2)) and a complete set of right coset representatives $g_1, \dots, g_r \in G$ for $K_j$ in $G$ (by transitive closure on the Schreier graph of $G$ on $\mathcal{B}_j$, choosing $g_\ell$ sending $B_1 \mapsto B_\ell$).
3. **Parallel coset search:** In parallel for each $\ell \in \{1, \dots, r\}$, we compute $\{k \in K_j : (\Delta_1 \cap \Omega_j)^{k g_\ell} = \Delta_2 \cap \Omega_j\} = \{k \in K_j : (\Delta_1 \cap \Omega_j)^k = (\Delta_2 \cap \Omega_j)^{g_\ell^{-1}}\}$. Put $\Delta'_1 := \Delta_1 \cap \Omega_j$ and $\Delta'_2 := (\Delta_2 \cap \Omega_j)^{g_\ell^{-1}}$. Since $K_j$ stabilizes every block $B_i$ setwise,
   $$\{k \in K_j : (\Delta'_1)^k = \Delta'_2\} = \bigcap_{i=1}^{r} \mathrm{Trans}_{K_j}(\Delta'_1 \cap B_i,\; \Delta'_2 \cap B_i).$$
4. **Block-level transporter via Theorem 1:** Fix $i \in \{1, \dots, r\}$ (all $i$ in parallel). Pick $\alpha_i \in B_i$ and compute the point stabilizer $Q_i := (K_j)_{\alpha_i}$ via BLS87 Theorem 1.3.
   - **Key structural fact:** $A$ is transitive and abelian on $B_i$, hence $A|_{B_i}$ is regular of order $s = |B_i| \le n$, and we compute $s$ elements $a_1, \dots, a_s \in A$ sending $\alpha_i$ to all $s$ points of $B_i$. Every $k \in K_j$ satisfies $\alpha_i^k = \alpha_i^{a_m}$ for a unique $m \in \{1, \dots, s\}$, whence $q := k a_m^{-1} \in Q_i$ and $k = q a_m$.
   - **Abelianity of $Q_i|_{B_i}$:** Every $a \in Q_i \cap A$ fixes $\alpha_i \in B_i$, so by regularity of $A|_{B_i}$, $Q_i \cap A$ acts trivially on $B_i$. Hence $Q_i|_{B_i}$ is a quotient of $Q_i / (Q_i \cap A) \hookrightarrow G / A$, which is **abelian**!
   - Thus the permutation representation $\rho_i : Q_i \to \mathrm{GL}_s(\mathbb{F}_p)$ on $\mathbb{F}_p^{B_i}$ has **abelian unipotent** $p$-group image!
   - In parallel for every $m \in \{1, \dots, s\}$, apply **Theorem 1** to $(Q_i, \rho_i)$ with indicator vectors $u_1 = \mathbf{1}_{\Delta'_1 \cap B_i}$ and $u_2 = \mathbf{1}_{(\Delta'_2 \cap B_i)^{a_m^{-1}}}$ in $\mathbb{F}_p^{B_i}$ to obtain the right coset $R_m q_m = \{q \in Q_i : (\Delta'_1 \cap B_i)^{q a_m} = \Delta'_2 \cap B_i\}$ (or $\emptyset$).
   - **Exact coset merging:** By the decomposition $k = q a_m$, we have $\mathrm{Trans}_{K_j}(\Delta'_1 \cap B_i, \Delta'_2 \cap B_i) = \bigcup_{m \text{ nonempty}} R_m (q_m a_m)$, where every nonempty $R_m = \mathrm{Stab}_{Q_i}(\Delta'_1 \cap B_i)$ is the same subgroup $R$. If no $m$ is nonempty, return $\emptyset$. Otherwise fix any nonempty $m_0$ and set $k_0 := q_{m_0} a_{m_0}$; then $\{(q_m a_m) k_0^{-1} : m \text{ nonempty}\}$ is a complete set of right coset representatives of $R$ in $\mathrm{Stab}_{K_j}(\Delta'_1 \cap B_i)$, so
     $$\mathrm{Trans}_{K_j}(\Delta'_1 \cap B_i, \Delta'_2 \cap B_i) = \bigl\langle R \cup \{(q_m a_m) k_0^{-1} : m \text{ nonempty}\} \bigr\rangle \cdot k_0.$$
5. **Combining blocks and cosets:** Intersect the $r$ block cosets via a binary tree of **Theorem 2A** ($\lceil \log_2 r \rceil$ rounds) to obtain $C_{j,\ell} = \{k \in K_j : (\Delta_1 \cap \Omega_j)^{k g_\ell} = \Delta_2 \cap \Omega_j\} \cdot g_\ell$. Finally merge the nonempty cosets $C_{j,\ell}$ ($\ell = 1, \dots, r$) in the same way (every nonempty $C_{j,\ell}$ is a right coset of the same subgroup $\mathrm{Stab}_{K_j}(\Delta_1 \cap \Omega_j)$) to obtain $C_j = \mathrm{Trans}_G(\Delta_1 \cap \Omega_j, \Delta_2 \cap \Omega_j)$.
6. **String Isomorphism:** Given colorings $x, y : \Omega \to \Sigma$ ($|\Sigma| \le n$), encode colors in binary of length $b = \lceil \log_2 |\Sigma| \rceil$, let $G$ act diagonally on $\Omega \times [b]$ ($|\Omega \times [b]| \le n \lceil \log_2 n \rceil$, preserving the abstract group $G$), and set $\Delta_x := \{(\omega, j) : x(\omega)_j = 1\}$, $\Delta_y := \{(\omega, j) : y(\omega)_j = 1\}$. Then $\mathrm{Iso}_G(x, y) = \mathrm{Trans}_G(\Delta_x, \Delta_y) \in \mathsf{NC}$. $\square$

### 4.3 Theorem 2C and Corollaries (Metabelian Nilpotent Groups & Class $\le 3$)

*Proof of Theorem 2(3) and Corollary 2.1.* Let $G \le \mathrm{Sym}(\Omega)$ be any metabelian nilpotent permutation group. By Lemma 2.1, compute in $\mathsf{NC}^2$ its Sylow decomposition $G = \prod_{p \le n} G_p$, where each $G_p$ is a metabelian $p$-group.
- For subgroups $H_1, H_2 \le G$ and $x \in G$, splitting $H_1 = \prod_p H_{1,p}$, $H_2 = \prod_p H_{2,p}$, and $x = \prod_p x_p$ yields $H_1 x \cap H_2 = \prod_p (H_{1,p} x_p \cap H_{2,p})$, computed in parallel across all primes $p \le n$ by Theorem 2A.
- For any subset $\Delta \subseteq \Omega$, we claim $\mathrm{Stab}_G(\Delta) = \prod_p \mathrm{Stab}_{G_p}(\Delta)$. Indeed, $\supseteq$ is immediate; conversely, if $g = \prod_p g_p \in \mathrm{Stab}_G(\Delta)$, then by the Chinese Remainder Theorem each $g_p$ is a power $g^{E_p}$ of $g$, and since $\mathrm{Stab}_G(\Delta)$ is a subgroup, $g_p = g^{E_p} \in \mathrm{Stab}_G(\Delta) \cap G_p = \mathrm{Stab}_{G_p}(\Delta)$. Running Theorem 2B in parallel across all primes $p \le n$ computes $\mathrm{Stab}_G(\Delta)$ in $\mathsf{NC}$.
- If $G$ is nilpotent of class $\le 3$, then $[G', G'] = [\gamma_2(G), \gamma_2(G)] \le \gamma_4(G) = 1$, so $G$ is automatically metabelian nilpotent.
- For Corollary 2.1, a $k$-uniform hypergraph $\mathcal{H} = (V, \mathcal{E})$ ($|V| = n$, $k = O(1)$) is encoded by the subset $\mathcal{E} \subseteq \binom{V}{k} \subseteq V \sqcup \binom{V}{k}$ on the domain $V \sqcup \binom{V}{k}$ of size $n + \binom{n}{k} = O(n^k) = \mathrm{poly}(n)$, on which $G$ acts faithfully for every $k$ while preserving its metabelian $p$-group / nilpotent structure, so Theorem 2 directly applies. $\square$

---

## 5. Bounded-Derived-Length $p$-Groups with Polylogarithmic Commutator Exponents (Proof of Theorem 3)

*Proof of Theorem 3.* Let $G \le S_n$ be a $p$-group ($p \le \mathrm{poly}(n)$) with derived series $G = G^{(0)} \triangleright G^{(1)} \triangleright \dots \triangleright G^{(\ell)} = 1$ (computable in $\ell$ rounds of BLS87 Theorem 7.1(3)) and derived-factor exponents $e_i := \exp(G^{(i)} / G^{(i+1)})$ for $1 \le i \le \ell - 1$.

We prove by induction on $k \in \{0, 1, \dots, \ell - 1\}$ that the following problem $\mathcal{P}(k)$ is solvable with $\mathrm{poly}(n)$ processors and depth $T(k)$:

> **Problem $\mathcal{P}(k)$:** Given a subgroup $H \le G$, a unipotent linear representation $\rho : H \to \mathrm{GL}_d(\mathbb{F}_p)$ ($d \le \mathrm{poly}(n)$) satisfying $H \cap G^{(k+1)} \le \ker(\rho)$, and row vectors $u_1, u_2 \in \mathbb{F}_p^d$, compute the right coset $\mathrm{Trans}_H(u_1, u_2) = \{h \in H : u_1 \cdot \rho(h) = u_2\}$ (or $\emptyset$).

- **Base case ($k = 0$):** Since $H \cap G^{(1)} \le \ker(\rho)$ and $[H, H] \le H \cap G^{(1)}$, the image $\rho(H)$ is an **abelian unipotent** $p$-group. By Theorem 1, $\mathcal{P}(0)$ is solved in $\mathsf{NC}$, with depth $T(0) = \mathrm{polylog}(n)$ (regardless of $\exp(G / G^{(1)})$).

- **Inductive step ($1 \le k \le \ell - 1$):** Compute $N := H \cap G^{(k)} \triangleleft H$ via BLS87 Theorem 7.1(5) (since $G^{(k)} \triangleleft G$). Because $[N, N] \le H \cap G^{(k+1)} \le \ker(\rho)$, **$\rho(N)$ is an abelian unipotent $p$-group**, and its exponent divides $\exp(G^{(k)} / G^{(k+1)}) = e_k = p^{a_k}$.

  1. **Filtration of $V = \mathbb{F}_p^d$ via Lemma 1:** Compute a basis of the commutative matrix subalgebra $\mathcal{B} := \mathbb{F}_p[\rho(N)] \subseteq M_d(\mathbb{F}_p)$ ($\dim_{\mathbb{F}_p}(\mathcal{B}) \le d^2$) and its maximal ideal $\mathfrak{m}_N := \sum_{z \in S_N} \mathcal{B} \cdot (\rho(z) - I_d)$ in $\mathsf{NC}$. For every $z \in N$, $\rho(z)^{e_k} = I_d$; since $\operatorname{char}(\mathbb{F}_p) = p$ and $e_k = p^{a_k}$ is a power of $p$, $(\rho(z) - I_d)^{e_k} = \rho(z)^{e_k} - I_d = 0$, and by commutativity of $\mathcal{B}$ in characteristic $p$, every element $X \in \mathfrak{m}_N$ satisfies $X^{e_k} = 0$. Applying **Lemma 1** to the nilpotent ideal $\mathfrak{m}_N$ of $\mathcal{B}$ (with $\dim_{\mathbb{F}_p}(\mathfrak{m}_N) + 1 \le \dim_{\mathbb{F}_p}(\mathcal{B}) \le d^2$) yields
     $$\mathfrak{m}_N^L = 0 \qquad \text{for} \qquad L := \lceil e_k \ln(d^2) \rceil + 1 = O(e_k \log d)$$
     (and $L = \lfloor \log_2(d^2) \rfloor + 1$ when $e_k = 2$).
     Define the subspaces $W_s := V \cdot \mathfrak{m}_N^s$ ($0 \le s \le L$), so $V = W_0 \supseteq W_1 \supseteq \dots \supseteq W_L = 0$. Since $N \triangleleft H$, conjugation by $\rho(h)$ ($h \in H$) preserves $\mathfrak{m}_N^s$, so every $W_s$ is an **$H$-invariant subspace** of $V$, and $N$ acts **trivially** on every quotient $Q_s := W_s / W_{s+1}$ (since $W_s \cdot \mathfrak{m}_N = W_{s+1}$).

  2. **Descending $W_0 \supseteq W_1 \supseteq \dots \supseteq W_L = 0$ in $L$ sequential rounds:** Maintain a subgroup $H_s := \{h \in H : u_1 \cdot \rho(h) - u_1 \in W_s\}$ and an element $h_s \in H$ such that $u_1 \cdot \rho(h_s) - u_2 \in W_s$ (initially $H_0 = H, h_0 = 1$). Notice $\{h \in H : u_1 \cdot \rho(h) - u_2 \in W_s\} = H_s h_s$.
     For $s = 0, 1, \dots, L - 1$ sequentially:
     - For $h \in H_s$, by $H$-invariance of $W_{s+1}$:
       $$u_1 \cdot \rho(h h_s) - u_2 \in W_{s+1} \iff u_1 \cdot \rho(h) - u_2 \cdot \rho(h_s)^{-1} \in W_{s+1} \iff \psi_s(h) = v^*,$$
       where $\psi_s(h) := (u_1 \cdot \rho(h) - u_1) + W_{s+1} \in Q_s = W_s / W_{s+1}$ and $v^* := (u_2 \cdot \rho(h_s)^{-1} - u_1) + W_{s+1} \in Q_s$ (which lies in $W_s / W_{s+1}$ because $(u_2 - u_1 \cdot \rho(h_s)) \cdot \rho(h_s)^{-1} \in W_s$).
     - Let $R_s(h) \in \mathrm{GL}(Q_s)$ be the right linear action of $\rho(h)$ on $Q_s$. Then $\psi_s : H_s \to Q_s$ is a right $1$-cocycle: $\psi_s(g_1 g_2) = \psi_s(g_1) R_s(g_2) + \psi_s(g_2)$.
     - Compute $H_s \cap G^{(k)} \triangleleft H_s$ via BLS87 Theorem 7.1(5), and compute the subspace $T_s := \psi_s(H_s \cap G^{(k)}) \subseteq Q_s$. Since $H_s \cap G^{(k)} \triangleleft H_s$ and $R_s(z) = I$ for all $z \in G^{(k)}$, $T_s$ is $R_s(H_s)$-invariant.
     - **Step A (Recursive call to $\mathcal{P}(k - 1)$):** Pass to $\overline{Q}_s := Q_s / T_s$ (dimension $\bar{d}_s \le d$), and form the affine representation
       $$\overline{\Phi}_s(h) := \begin{pmatrix} \overline{R}_s(h) & 0 \\ \overline{\psi}_s(h) & 1 \end{pmatrix} \in \mathrm{GL}_{\bar{d}_s + 1}(\mathbb{F}_p).$$
       For every $z \in H_s \cap G^{(k)}$, we have $\overline{R}_s(z) = I$ and $\overline{\psi}_s(z) = 0$ in $Q_s / T_s$, so **$H_s \cap G^{(k)} \le \ker(\overline{\Phi}_s)$**! Moreover, for any $h \in H_s$, evaluating the top-level unipotent representation $\rho_{\mathrm{top}}(h)$ once in $\mathsf{NC}$ via Primitive 5 of Section 2.2 (from the fixed initial BLS87 SGS / LM88 PCB of $G$) and deriving both $\overline{R}_s(h)$ and $\overline{\psi}_s(h)$ at each recursion level from a **single** evaluation of the parent representation $\rho(h)$ by $\mathbb{F}_p$-linear projection computes $\overline{\Phi}_s(h)$ across all $\ell$ recursion levels in $O(\ell \log n)$ depth and $\mathrm{poly}(n)$ processors (avoiding any $2^\ell$ evaluation blowup even when $\ell = o(\log n / \log \log n)$). Since $H_s$ is a $p$-group acting over $\mathbb{F}_p$, $\overline{\Phi}_s(H_s)$ is a unipotent $p$-group. Invoke $\mathcal{P}(k - 1)$ on $(H_s, \overline{\Phi}_s)$ with $u_1' = (0, \dots, 0, 1)$ and $u_2' = (\overline{v}^*, 1)$ to obtain the right coset $C_s b_0 = \{h \in H_s : \psi_s(h) \equiv v^* \pmod{T_s}\}$ (or $\emptyset$, in which case return $\emptyset$).
     - **Step B (Adjustment by $H_s \cap G^{(k)}$):** Exactly as in Theorem 2A, find $z_0 \in H_s \cap G^{(k)}$ with $\psi_s(z_0) = v^* - \psi_s(b_0)$ and set $b^* := b_0 z_0$, $h_{s+1} := b^* h_s$; for each generator $c \in S_{C_s}$ in parallel, find $z_c \in H_s \cap G^{(k)}$ with $\psi_s(z_c) = \psi_s(c)$; compute $Z_0 := \ker(\psi_s|_{H_s \cap G^{(k)}})$ via BLS87 Theorem 7.1(2); and set $H_{s+1} := \langle \{c z_c^{-1} : c \in S_{C_s}\} \cup S_{Z_0} \rangle$ (reduced to $O(n^2)$ strong generators via BLS87 SGS). By the identical normality argument ($H_s \cap G^{(k)} \triangleleft C_s$), $H_{s+1} = \{h \in H_s : \psi_s(h) = 0\}$ and $u_1 \cdot \rho(h_{s+1}) - u_2 \in W_{s+1}$.

  Since the recursion makes $L \le \lceil e_k \ln((d_k)^2) \rceil + 1$ **sequential** calls to $\mathcal{P}(k - 1)$ with working dimension increasing by at most $+1$ per recursion level ($d_k \le d + (\ell - 1 - k) \le d + \ell$), the recursion is non-branching, so the total processor count remains $\mathrm{poly}(n)$ and the depth satisfies $T(k) \le (\lceil e_k \ln((d + \ell)^2) \rceil + 1) \cdot T(k - 1) + O(e_k \log(d + \ell)) \cdot \mathrm{polylog}(n)$, giving
  $$T(\ell - 1) = \left(\prod_{i=1}^{\ell - 1} \bigl(\lceil e_i \ln((d + \ell)^2) \rceil + 1\bigr)\right) \cdot \mathrm{polylog}(n).$$

**Applications (Parts 2 and 3):**
- **Setwise Stabilizer / Set Transporter / String Isomorphism:** For $G \le \mathrm{Sym}(\Omega)$ ($|\Omega| = n$), let $\rho : G \to \mathrm{GL}_n(\mathbb{F}_p)$ be the permutation-matrix representation on $\mathbb{F}_p^\Omega$. Since $G$ is a $p$-group over $\mathbb{F}_p$, $\rho(G)$ is unipotent, and $\mathrm{Trans}_G(\Delta_1, \Delta_2) = \mathrm{Trans}_G(\mathbf{1}_{\Delta_1}, \mathbf{1}_{\Delta_2})$. String isomorphism reduces to set transporter on $\Omega \times [\lceil \log_2 |\Sigma| \rceil]$ as in Section 4.2.
- **Subgroup & Coset Intersection:** Given $H_1, H_2 \le G$ and $x \in G$, consider the direct product $H_1 \times H_2 \le G \times G$ acting on $\Omega \times \Omega$ ($n^2$ points) by $(\alpha, \beta)^{(h_1, h_2)} := (\alpha^{h_1}, \beta^{h_2})$. Then $(h_1, h_2)$ maps $\Delta_1 := \{(\alpha, \alpha) : \alpha \in \Omega\}$ to $\Delta_x := \{(\alpha, \alpha^x) : \alpha \in \Omega\}$ if and only if $h_1 x = h_2$, so projecting $\mathrm{Trans}_{H_1 \times H_2}(\Delta_1, \Delta_x)$ to the second coordinate yields $H_1 x \cap H_2$! Passing the global derived series $(G \times G)^{(i)} = G^{(i)} \times G^{(i)}$ into $\mathcal{P}(\ell - 1)$ preserves both $\ell$ and all derived-factor exponents $e_i$.
- **Iterated wreath products $W_\ell(H)$:** For $W_\ell(H) := \mathbb{Z}_2 \wr (\mathbb{Z}_2 \wr \dots \wr H)$ ($\ell - 1$ wreath levels over any abelian $2$-group $H$), the kernel $K = \ker(W_\ell(H) \to H)$ is a direct product of copies of $\mathrm{Syl}_2(S_{2^{\ell - 1}})$, hence has exponent $2^{\ell - 1}$. Every subgroup $G \le W_\ell(H)$ satisfies $[G, G] \le K$, so $\mathrm{dl}(G) \le \ell$ and $e_i \le 2^{\ell - 1} = O(1)$ for fixed $\ell$, placing all of the above problems for arbitrary subgroups of $W_\ell(H)$ in $\mathsf{NC}$.
- **Subpolynomial depth:** When $e_i \le C = O(1)$ for $1 \le i \le \ell - 1$ and $\ell = o(\log n / \log \log n)$, the depth bound is $(O(\log n))^{\ell - 1} \cdot \mathrm{polylog}(n) = 2^{o(\log n)} = n^{o(1)}$. $\square$

---

## 6. Nilpotency-Class-$c$ Subgroup and Coset Intersection (Proof of Theorem 4)

*Proof of Theorem 4.* Let $G \le S_n$ be a nilpotent permutation group of nilpotency class $c$, with $H_1, H_2 \le G$ and $x \in G$. By Lemma 2.1, split $G = \prod_{p \le n} G_p$, $H_1 = \prod_p H_{1,p}$, $H_2 = \prod_p H_{2,p}$, and $x = \prod_p x_p$ in $\mathsf{NC}^2$; then $H_1 x \cap H_2 = \prod_p (H_{1,p} x_p \cap H_{2,p})$, and each $G_p$ has nilpotency class $c_p \le c$. Thus it suffices to solve the problem for a $p$-group $G \le S_n$ of nilpotency class $c$ in parallel depth $O(c \cdot \mathrm{polylog}(n))$ (and run all primes $p \le n$ in parallel).

**Step 1 (Lower central series in depth $O(c \cdot \mathrm{polylog}(n))$).**
Compute $G_0 := G$ and $G_{i+1} := \mathrm{NCl}_G(\{[g, h] : g \in S_G, h \in S_{G_i}\})$ for $i = 0, 1, \dots, c - 1$ via $c$ sequential rounds of BLS87 Theorem 7.1(1). Then $G_i = \gamma_{i+1}(G) \triangleleft G$, $[G, G_i] = G_{i+1}$, and $G_c = 1$.

**Step 2 (Top-down central-extension descent).**
For $i = 0, 1, \dots, c$, we maintain:
- $L_i := (H_1 G_i) \cap (H_2 G_i)$,
- $P_i := H_1 \cap L_i$ and $Q_i := H_2 \cap L_i$,
- elements $h_{1,i} \in H_1$ and $h_{2,i} \in H_2$ such that $y_i := h_{1,i} x h_{2,i}^{-1} \in G_i$.

Initially ($i = 0$, $G_0 = G$), $L_0 = G$, $P_0 = H_1$, $Q_0 = H_2$, $h_{1,0} = h_{2,0} = 1$, and $y_0 = x \in G_0$.

For each $i = 0, 1, \dots, c - 1$ sequentially:
1. **Normalizer property:** We claim $H_1 G_{i+1} \triangleleft H_1 G_i$. Indeed, for any $u = h_1 g \in H_1 G_i$ ($h_1 \in H_1, g \in G_i$) and $v \in H_1 G_{i+1}$, we have $u^{-1} v u = (h_1^{-1} v h_1) \cdot [h_1^{-1} v h_1, g] \in H_1 G_{i+1}$ since $h_1^{-1} v h_1 \in H_1 G_{i+1}$ and $[G, G_i] = G_{i+1} \le H_1 G_{i+1}$. Since $L_i \le H_1 G_i$, $L_i$ normalizes $H_1 G_{i+1}$ (and symmetrically $L_i$ normalizes $H_2 G_{i+1}$). Compute in $\mathsf{NC}$ via BLS87 Theorem 7.1(5):
   $$A_i := L_i \cap (H_1 G_{i+1}), \qquad B_i := L_i \cap (H_2 G_{i+1}).$$
   Observe that $A_i = P_i G_{i+1}$ (if $a = h_1 g \in L_i$ with $h_1 \in H_1, g \in G_{i+1} \le L_i$, then $h_1 = a g^{-1} \in H_1 \cap L_i = P_i$), symmetrically $B_i = Q_i G_{i+1}$, and $L_i = B_i G_i = A_i G_i$ (if $z = h_2 g \in L_i$ with $h_2 \in H_2, g \in G_i \le L_i$, then $h_2 \in Q_i \le B_i$).

2. **Central quotient homomorphism:** Compute $K_B := B_i \cap G_i$ via BLS87 Theorem 7.1(5). Since $G_{i+1} \le K_B \le G_i$, we have $[G, K_B] \le [G, G_i] = G_{i+1} \le K_B$, so $K_B \triangleleft G$ and $G_i / K_B \le Z(G / K_B)$ is a central abelian $p$-group of exponent $\le n$. Define $\psi_i : A_i \to G_i / K_B$ by factoring $a \in A_i \le L_i = B_i G_i$ as $a = b g$ ($b \in B_i, g \in G_i$, via BLS87 Theorem 7.1(6)) and setting $\psi_i(a) := g K_B$.
   - **Well-definedness:** $b g = b' g' \implies (b')^{-1} b = g' g^{-1} \in B_i \cap G_i = K_B$.
   - **Homomorphism:** $(b g)(b' g') = (b b')(g [g, b'] g')$ with $[g, b'] \in G_{i+1} \le K_B$, so $\psi_i(a a') = \psi_i(a) \psi_i(a')$.
   - **Kernels:** $a \in \ker(\psi_i) \iff g \in K_B \le B_i \iff a \in A_i \cap B_i = (H_1 G_{i+1}) \cap (H_2 G_{i+1}) = L_{i+1}$, and restricting $\psi_i$ to $P_i \le A_i$ gives $\ker(\psi_i|_{P_i}) = P_i \cap L_{i+1} = H_1 \cap L_{i+1} = P_{i+1}$!

3. **Coset feasibility and kernel computation in $\mathsf{NC}$:** Filter the abelian $p$-group $G_i / K_B$ by its $p$-power chain $G_i = M_0 \ge M_1 \ge \dots \ge M_e = K_B$ ($e \le \lfloor \log_p n \rfloor$), where $M_{k+1} = \langle \{g^p : g \in S_{M_k}\}, K_B \rangle$. Descending $k = 0, 1, \dots, e - 1$ via Lemma 2.2 (hyperplane basis/coordinates on $M_k / M_{k+1}$) and BLS87 Theorem 7.1(2) (kernels into $\mathbb{F}_p^{d_k}$), we simultaneously compute in $\mathsf{NC}$:
   - $L_{i+1} = \ker(\psi_i : A_i \to G_i / K_B)$,
   - $P_{i+1} = \ker(\psi_i|_{P_i} : P_i \to G_i / K_B)$, and
   - an element $p^* \in P_i$ satisfying $\psi_i(p^*) = y_i^{-1} K_B$ (solving a linear system over $\mathbb{F}_p$ at each layer $k = 0, \dots, e - 1$ to build $p^*$ step-by-step), or reporting that no such $p^*$ exists.
   - **Soundness of infeasibility:** Suppose $H_1 x \cap H_2 \neq \emptyset$, so $h_1 x = h_2$ for some $h_1 \in H_1, h_2 \in H_2$. Set $p := h_1 h_{1,i}^{-1} \in H_1$ and $q := h_2 h_{2,i}^{-1} \in H_2$. Then $p y_i = p (h_{1,i} x h_{2,i}^{-1}) = h_1 x h_{2,i}^{-1} = q$. Since $y_i \in G_i$, $p = q y_i^{-1} \in H_1 \cap H_2 G_i = H_1 \cap L_i = P_i$ and $q \in Q_i \le B_i$, so $\psi_i(p) = y_i^{-1} K_B$. Hence if no $p^* \in P_i$ satisfies $\psi_i(p^*) = y_i^{-1} K_B$, then $H_1 x \cap H_2 = \emptyset$ and we return $\emptyset$.
   - **Updating $(h_{1,i}, h_{2,i}, y_i)$:** Given $p^* \in P_i$ with $\psi_i(p^*) = y_i^{-1} K_B$, writing $p^* = b g$ ($b \in B_i, g \in G_i$) gives $g y_i \in K_B \le B_i$, hence $p^* y_i = b (g y_i) \in B_i = Q_i G_{i+1}$. Factor $p^* y_i = q^* y_{\mathrm{next}}$ ($q^* \in Q_i, y_{\mathrm{next}} \in G_{i+1}$) via BLS87 Theorem 7.1(6) (as $Q_i$ normalizes $G_{i+1}$). Set $h_{1,i+1} := p^* h_{1,i} \in H_1$, $h_{2,i+1} := q^* h_{2,i} \in H_2$, and $y_{i+1} := q^* y_{\mathrm{next}} (q^*)^{-1} \in G_{i+1}$; then
     $$h_{1,i+1} x h_{2,i+1}^{-1} = p^* (h_{1,i} x h_{2,i}^{-1}) (q^*)^{-1} = (p^* y_i) (q^*)^{-1} = y_{i+1} \in G_{i+1}.$$

4. **Symmetric update of $Q_{i+1}$:** Using the symmetric homomorphism $\psi_i' : B_i \to G_i / (A_i \cap G_i)$ restricted to $Q_i \le B_i$, compute $Q_{i+1} = \ker(\psi_i'|_{Q_i}) = H_2 \cap L_{i+1}$ in $\mathsf{NC}$.

After $c$ iterations, $G_c = 1$, so $y_c = 1 \implies h_{1,c} x = h_{2,c} \in H_1 x \cap H_2$ and $L_c = H_1 \cap H_2$, returning the exact right coset $L_c \cdot h_{2,c} = H_1 x \cap H_2$. Each of the $c$ iterations takes $\mathrm{polylog}(n)$ depth and $\mathrm{poly}(n)$ processors (keeping generator sets $O(n^2)$ via BLS87 SGS), so total depth is $O(c \cdot \mathrm{polylog}(n))$. $\square$

---

## 7. Exact $\mathsf{NC}$-Turing Equivalence with $\mathrm{2Grp\text{-}CocycleZero}$ and Structural Frontier (Proof of Theorem 5)

### 7.1 Proof of Theorem 5

*Proof of Theorem 5.* Clearly $\mathrm{2Grp\text{-}CocycleZero}$ is a special case of $2$-group setwise stabilizer (and of $2$-group string automorphism). Conversely, let $G \le \mathrm{Sym}(\Omega)$ ($|\Omega| = n$) be an arbitrary $2$-group and $x : \Omega \to \Sigma$ a coloring (with $|\Sigma| \le n$). We show that $\mathrm{Aut}_G(x)$ reduces to at most $h_{\max} \le \lfloor \log_2 n \rfloor$ sequential calls to $\mathrm{2Grp\text{-}CocycleZero}$ (with $\mathsf{NC}$ overhead).

Compute a structure forest $F$ of $G$ on $\Omega$ in $\mathsf{NC}$ (Luks–McKenzie 1988; BLS87). Because every primitive $2$-group is $\mathbb{Z}_2$ of degree $2$, every internal node of $F$ has degree $2$, so each $G$-orbit of size $2^h$ forms a complete binary tree of height $h \le \lfloor \log_2 n \rfloor$. Let $h_{\max} \le \lfloor \log_2 n \rfloor$ be the maximum height of a tree in $F$. We induct on $h_{\max}$:

- **Base case ($h_{\max} = 0$):** Every orbit is a singleton, so $G = \{1\}$ and $\mathrm{Aut}_G(x) = \{1\}$.
- **Inductive step ($h_{\max} \ge 1$):** Let $\mathcal{P}$ be the $G$-invariant partition of $\Omega$ consisting of all sibling leaf pairs (**cherries**) $\{u, v\}$ in trees of height $\ge 1$, together with all singleton leaves $\{\omega\}$ of height $0$. Define the induced coloring $x' : \mathcal{P} \to \Sigma'$ sending each cherry $\{u, v\}$ to the unordered pair $\{\min(x(u), x(v)), \max(x(u), x(v))\}$ and each singleton $\{\omega\}$ to $(x(\omega),)$. The induced action of $G$ on $\mathcal{P}$ has a structure forest $F'$ of maximum height $h_{\max} - 1$.
  1. Recursively compute $G_1 := \{g \in G : x'(B^g) = x'(B) \;\forall B \in \mathcal{P}\}$ using $h_{\max} - 1$ calls to $\mathrm{2Grp\text{-}CocycleZero}$ (operating directly on $G$ via its action on $\mathcal{P}$, or pulling back via BLS87 $\mathsf{NC}$-efficient SGS preimages).
  2. Let $\mathcal{A} := \{B = \{u, v\} \in \mathcal{P} : |B| = 2 \text{ and } x(u) \neq x(v)\}$ be the set of **asymmetric cherries**. Every $g \in G_1$ leaves $\mathcal{A}$ invariant and already preserves $x$ on every symmetric cherry ($x(u) = x(v)$) and singleton. Canonically orient each $B = \{u, v\} \in \mathcal{A}$ with $x(u) < x(v)$ as $((B, 0), (B, 1)) := (u, v)$. Then $g \in G_1$ preserves $x$ on $\Omega$ if and only if $g$ maps $(B, 0) \mapsto (B^g, 0)$ for all $B \in \mathcal{A}$, i.e., $g \in \mathrm{Stab}_{G_1}(\Delta_{\mathcal{A}})$ where $\Delta_{\mathcal{A}} := \{(B, 0) : B \in \mathcal{A}\}$. This is a single instance of $\mathrm{2Grp\text{-}CocycleZero}$ on $2|\mathcal{A}| \le n$ points (with $1$-cocycle $c : G_1 \to \mathbb{F}_2^{\mathcal{A}}$ recording the flips of the oriented pairs).

Finally, for $2$-group String Isomorphism $\mathrm{Iso}_G(x, y)$: form $\widetilde{G} := G \wr \mathbb{Z}_2 = (G \times G) \rtimes \langle \tau \rangle$ acting on $\Omega_1 \sqcup \Omega_2$ ($2n$ points, still a $2$-group!) where $\tau$ swaps $(\omega, 1) \leftrightarrow (\omega, 2)$, and compute $\widetilde{S} := \mathrm{Aut}_{\widetilde{G}}(x \sqcup y)$ using at most $\lfloor \log_2(2n) \rfloor = \lfloor \log_2 n \rfloor + 1$ sequential oracle calls. An element $(g_1, g_2) \tau \in \widetilde{G}$ preserves $x \sqcup y$ iff $x^{g_1} = y$ and $y^{g_2} = x$. Thus $\mathrm{Iso}_G(x, y) \neq \emptyset$ iff $\widetilde{S}$ contains a generator swapping $\Omega_1 \leftrightarrow \Omega_2$, in which case its projection $g_1$ on $\Omega_1$ lies in $\mathrm{Iso}_G(x, y)$, and we obtain $\mathrm{Aut}_G(x)$ with zero additional oracle calls by computing $\widetilde{S} \cap (G \times G) = \ker(\widetilde{S} \to \mathrm{Sym}(\{\Omega_1, \Omega_2\}))$ via BLS87 Theorem 7.1(2) and projecting onto $\Omega_1$, returning $\mathrm{Iso}_G(x, y) = \mathrm{Aut}_G(x) \cdot g_1$. $\square$

### 7.2 Structural Frontier and Why Both Directions Remain Subtle

1. **Exact quantitative bottleneck for full $2$-group setwise stabilizer:** For every $k \ge 1$, every derived factor $P_k^{(i)} / P_k^{(i+1)}$ ($0 \le i < k$) of $P_k = \mathrm{Syl}_2(S_{2^k})$ is elementary abelian of exponent $e_i = 2$. Indeed, writing $P_k = B \rtimes P_{k-1}$ with $B = \mathbb{F}_2^{2^{k-1}}$, induction on $i$ gives $P_k^{(i)} = B^{(i)} \rtimes P_{k-1}^{(i)}$ where $B^{(i+1)} = [B^{(i)}, P_{k-1}^{(i)}]$ (since $[B, B] = 1$ and $B$ is normalized by $P_{k-1}$), whence for any $(b, g) \in P_k^{(i)}$, $(b, g)^2 = (b + b^g, g^2) = ([b, g], g^2) \in B^{(i+1)} \rtimes P_{k-1}^{(i+1)} = P_k^{(i+1)}$ (also verified in `verify.py` for $k = 1, 2, 3$). Thus the commutator exponents are as small as possible ($e_i = 2$), yet the derived length $\ell = k = \log_2 n$ causes Theorem 3's sequential depth to multiply as $(O(\log n))^{\log_2 n - 1} = n^{\Theta(\log \log n)}$. Overcoming this requires either collapsing multiple derived layers simultaneously or solving $\mathrm{2Grp\text{-}CocycleZero}$ (unipotent vector stabilizer over $\mathbb{F}_2$) for non-abelian $2$-groups without peeling one derived layer at a time.
2. **Sharp open subclass at derived length $3$ / class $4$:** Theorem 2 unconditionally resolves derived length $2$ (and class $\le 3$) in $\mathsf{NC}$, and Theorem 3 resolves constant derived length $\ell \ge 3$ whenever $\exp(G^{(i)}/G^{(i+1)}) = \mathrm{polylog}(n)$ for $i \ge 1$. The first class not covered by Theorems 2–3 is **metabelian unipotent vector stabilizer in $\mathrm{GL}_d(\mathbb{F}_2)$ with super-polylogarithmic commutator exponent** (equivalently, derived-length-$3$ setwise stabilizer when $\exp(G^{(1)}/G^{(2)}) = n^{\Omega(1)}$).
3. **Why standard $\mathsf{P}$-completeness reductions stall:** While abelian $2$-groups already realize $\mathrm{Mod}_2\mathsf{L}$ (via CFI parity gadgets) and fan-out-$1$ Boolean formulas ($\mathsf{NC}^1$, via direct-product AND/OR coupling; Torán 2004), simulating fan-out $\ge 2$ circuits inside $\mathrm{Stab}_G(\Delta)$ via direct subgroup projections hits an index/kernel obstruction: any homomorphism $\phi : S_{1,1} \to \mathbb{Z}_2^2$ vanishing on two subgroups $S_{1,0}, S_{0,1} \le S_{1,1}$ vanishes on $\langle S_{1,0}, S_{0,1} \rangle$, preventing a single-bit gate from duplicating its truth witness without doubling witness rank per fan-out level.

---

## 8. Exact Mechanical Verification (`verify.py`)

The standalone pure-stdlib Python script [`verify.py`](verify.py) (imports only `random`; zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, exits `0` under `-W error`) implements every algorithm in Sections 2–7 using only exact finite-field arithmetic over $\mathbb{F}_p$ and exact permutation group operations (explicitly asserting every normalizer precondition of BLS87 Theorem 7.1(5)–(6), commutativity of $\rho(H)$ in Theorem 1, well-definedness of every homomorphism passed to BLS87 Theorem 7.1(2), and the theoretical Frobenius–logarithm step bound of Theorem 1). Every algorithmic output (coset representative + subgroup element set) is checked for **exact set equality** against exhaustive brute-force enumeration over the ambient group $G$:

1. **Lemma 1 & Lemma 3.1:** Verifies the exact integer Jordan-block dimension inequality $(D - 1)(e - 1)^{r-1} \ge e^{r-1}$ and nilpotency-index bound for $(p, e) \in \{(2, 2), (2, 4), (3, 3), (3, 9), (5, 5)\}$ (including exact sharpness $D - 1 = 2^r - 1$ at $e = 2$) and verifies the truncated logarithm homomorphism and kernel identity $\ker(L_p) = 1 + K^p$ directly in $\mathbb{F}_p[x]/(x^{p+2})$ for $p \in \{2, 3, 5\}$.
2. **Theorem 1:** Verifies `abelian_unipotent_vector_transporter` on commuting permutation actions over $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5$ ($12/12$ each) and on non-permutation commuting Jordan-block unipotent matrices in $\mathrm{GL}_8(\mathbb{F}_2)$ ($|H|=128$, $10/10$ exact coset matches).
3. **Theorem 2 (2A, 2B, 2C):** Verifies `metabelian_coset_intersection` ($6/6$ each) and `metabelian_set_transporter` ($5/5$ each) on six metabelian $p$-groups — $\mathbb{Z}_2 \wr \mathbb{Z}_4$ ($|G|=64$, class $4$), $\mathbb{Z}_2 \wr \mathbb{Z}_8$ ($|G|=2048$, class $8$), $\mathbb{Z}_4 \wr \mathbb{Z}_2$ ($|G|=32$, $\exp(G')=4$), a coupled $2$-orbit subdirect product inside $(\mathbb{Z}_2 \wr \mathbb{Z}_4)^2$ ($|G|=512$), the affine class-$2$ group $\mathbb{F}_2^4 \rtimes \mathbb{F}_2^4$ ($|G|=256$, non-abelian block stabilizer $K_j$), and the odd-prime group $\mathbb{Z}_3 \wr \mathbb{Z}_3$ ($|G|=81$, $p=3$, class $3$) — plus cycle-by-cycle CRT Sylow splitting (Lemma 2.1), setwise stabilizer ($5/5$), and coset intersection ($5/5$) on the mixed-prime metabelian nilpotent group $D_4 \times (\mathbb{Z}_3 \wr \mathbb{Z}_3)$ ($|G|=648$, primes $2$ and $3$).
4. **Theorem 3:** Verifies `bdl_vector_transporter` (setwise stabilizer and set transporter via $\mathbb{F}_p^\Omega$, $5/5$ each) on non-metabelian derived-length-$3$ $2$-groups: $\mathrm{Syl}_2(S_8)$ ($|G|=128$, $\mathrm{dl}=3$, class $4$), an $18$-vertex cubic-tree wreath gadget ($|G|=256$, $\mathrm{dl}=3$, class $4$), a coupled $2$-orbit derived-length-$3$ group ($|G|=2048$, degree $16$), a derived-length-$3$ subgroup of $D_4 \wr \mathbb{Z}_4$ ($|G|=256$, $\exp(G/G') = 4$), and $\mathbb{Z}_3 \wr \mathbb{Z}_3$ ($p=3$), plus pair-action Coset Intersection via Theorem 3 on $D_4 \times D_4$ (degree $16$, $6/6$ exact).
5. **Theorem 4:** Verifies `nilpotent_class_c_coset_intersection` ($6/6$ each) on $\mathrm{Syl}_2(S_8)$ (class $4$, $\mathrm{dl}=3$), the $18$-vertex cubic-tree wreath gadget (class $4$, $\mathrm{dl}=3$), coupled $\mathrm{Syl}_2(S_8)^2$ (class $4$, $\mathrm{dl}=3$), $D_4 \wr \mathbb{Z}_4$ subgroup (class $4$, $\mathrm{dl}=3$), $\mathbb{Z}_2 \wr \mathbb{Z}_8$ (class $8$), and $\mathbb{Z}_3 \wr \mathbb{Z}_3$ ($p=3$, class $3$).
6. **Theorem 5:** Verifies the bottom-up reduction of $2$-group String Automorphism ($8/8$ trials each with $2, 3, 4$ colors) to at most $\lfloor \log_2 n \rfloor$ sequential calls to $\mathrm{2Grp\text{-}CocycleZero}$ across all five $2$-group benchmarks, String Isomorphism $\mathrm{Iso}_G(x, y)$ via $G \wr \mathbb{Z}_2$ ($6/6$ exact), and the exponent-$2$ derived factors of $\mathrm{Syl}_2(S_{2^k})$ for $k = 1, 2, 3$.
