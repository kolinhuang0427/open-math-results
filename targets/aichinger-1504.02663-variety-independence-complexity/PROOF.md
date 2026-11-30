# $\mathsf{EXPTIME}$-Completeness of Deciding Independence of Two Finite Algebras

**Target:** [`TARGET.md`](TARGET.md)  
**Primary Source:** Erhard Aichinger and Peter Mayr, *"Independence of algebras with edge term"*, `arXiv:1504.02663` (`dp13.tex`, Section 7 `Algorithms`, `L954–986`; *Internat. J. Algebra Comput.* **25**(7):1145–1157, 2015, `DOI:10.1142/S0218196715500344`).

> **Scope & Framing Note:** As verified in [`notes/scout-5-prior-art.md`](notes/scout-5-prior-art.md), Aichinger and Mayr (`dp13.tex` `L957–986`) prove that deciding independence of two arbitrary finite algebras of fixed finite type is in $\mathsf{EXPTIME}$ (`L964–966`), and improve this to $\mathsf{P}$ when both belong to a variety with a $k$-edge term (`Theorem 7.1` / `thm:algedge`, `L971–986`). While the paper does not state a formal `\begin{openproblem}`, the exact computational complexity of deciding independence of two arbitrary finite algebras of fixed finite type (without an edge term) remained open and unpublished through Nov 2026.

**Main Result:** Deciding whether two finite algebras $\mathbf{A}, \mathbf{B}$ of a fixed finite type generate independent varieties is **$\mathsf{EXPTIME}$-complete** (under logspace and polynomial-time many-one reductions), even when the signature consists of four binary operations $\mathcal{F} = \{\mathrm{init}_0, \mathrm{init}_1, \sigma, \mathrm{check}\}$ and $\mathbf{B}$ is fixed to a $2$-element projection algebra ($|B| = 2$).

---

## 1. Preliminaries & Upper Bound (`dp13.tex` `L206–212`, `L957–967`)

Two algebras $\mathbf{A}, \mathbf{B}$ of the same finite signature $\mathcal{F}$ generate *independent varieties* (equivalently, are *independent*) iff there exists a binary $\mathcal{F}$-term $t(x, y)$ such that
$$\mathbf{A} \models t(x,y) \approx x \qquad\text{and}\qquad \mathbf{B} \models t(x,y) \approx y.$$
Writing $e_i^{\mathbf{A}} \in A^{A^2}$ ($e_i^{\mathbf{A}}(a_1, a_2) = a_i$) and $f_i^{\mathbf{B}} \in B^{B^2}$ ($f_i^{\mathbf{B}}(b_1, b_2) = b_i$) for $i \in \{1, 2\}$, Aichinger and Mayr (`dp13.tex` `L960–966`) observe that $\mathbf{A}, \mathbf{B}$ are independent iff
$$(e_1^{\mathbf{A}}, f_2^{\mathbf{B}}) \in \big\langle (e_1^{\mathbf{A}}, f_1^{\mathbf{B}}),\; (e_2^{\mathbf{A}}, f_2^{\mathbf{B}}) \big\rangle \le \mathbf{A}^{A^2} \times \mathbf{B}^{B^2}.$$

### Proposition 1 ($\mathsf{EXPTIME}$ Membership)
For any fixed finite signature $\mathcal{F}$ of maximum arity $r$, `VarietyIndependence(F)` is in $\mathsf{EXPTIME}$.

*Proof.* The product power $\mathbf{A}^{A^2} \times \mathbf{B}^{B^2}$ has cardinality $N = |A|^{|A|^2} |B|^{|B|^2} = 2^{O(|A|^2 \log |A| + |B|^2 \log |B|)}$. Breadth-first closure from $\{(e_1^{\mathbf{A}}, f_1^{\mathbf{B}}), (e_2^{\mathbf{A}}, f_2^{\mathbf{B}})\}$ under the $|\mathcal{F}| = O(1)$ basic operations applies each operation to at most $N^r$ tuples in time $O(N^r \cdot \mathrm{poly}(|A|+|B|)) = 2^{\mathrm{poly}(|A|+|B|)}$. $\square$

---

## 2. Self-Contained `EXPTIME`-Hardness of `k-DBTA-INT` over $\{c_0, c_1, \sigma\}$

Let $\Sigma_{\mathrm{tree}} = \{c_0, c_1, \sigma\}$ be the fixed ranked alphabet with nullary leaf symbols $c_0, c_1$ and a single binary symbol $\sigma$. A *deterministic bottom-up tree automaton* (DBTA) over $\Sigma_{\mathrm{tree}}$ is $T = (Q, q_0, q_1, \delta, F)$ where $Q$ is a finite state set, $q_0, q_1 \in Q$ are the leaf states for $c_0, c_1$, $\delta : Q^2 \to Q$ is the transition function, and $F \subseteq Q$ is the set of accepting states. Its evaluation map $\mathrm{eval}_T : \mathcal{T}(\Sigma_{\mathrm{tree}}) \to Q$ satisfies $\mathrm{eval}_T(c_d) = q_d$ and $\mathrm{eval}_T(\sigma(\tau_1, \tau_2)) = \delta(\mathrm{eval}_T(\tau_1), \mathrm{eval}_T(\tau_2))$, and $L(T) = \{\tau : \mathrm{eval}_T(\tau) \in F\}$.

**Problem (`k-DBTA-INT`):** Given $k \ge 2$ DBTAs $T_1, \dots, T_k$ over $\Sigma_{\mathrm{tree}}$, decide whether $\bigcap_{i=1}^k L(T_i) \neq \emptyset$.

### Lemma 1 ($\mathsf{EXPTIME}$-Completeness of `k-DBTA-INT`)
`k-DBTA-INT` over $\Sigma_{\mathrm{tree}} = \{c_0, c_1, \sigma\}$ is $\mathsf{EXPTIME}$-hard under logspace reductions (see also Seidl 1990/1994; Veanes 1997).

*Self-contained proof from $\mathsf{ASPACE}(p(n)) = \mathsf{EXPTIME}$ (Chandra–Kozen–Stockmeyer 1981).* Let $L \in \mathsf{EXPTIME}$ be decided by a single-tape Alternating Turing Machine $M = (Q_M, \Gamma_{\mathrm{tape}}, \delta_0, \delta_1, q_{\mathrm{start}}, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ using at most $m = p(n)$ tape cells on input $w$ of length $n$, where $Q_M = Q_\exists \sqcup Q_\forall \sqcup \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ and every non-halting state has exactly two transitions $\delta_0, \delta_1$. Encode each cell over $\Lambda := \Gamma_{\mathrm{tape}} \cup (Q_M \times \Gamma_{\mathrm{tape}})$ as $b := \lceil \log_2 |\Lambda| \rceil$ bits, so a configuration $C \in \Lambda^m$ together with a $1$-bit existential choice flag $\mu \in \{0,1\}$ and $1$-bit halting flag $h \in \{0,1\}$ is a bitstring $u(C, \mu, h) \in \{0,1\}^N$ of length $N = m b + 2 = O(p(n))$.

Encode an accepting computation tree of $M$ on $w$ bottom-up as a binary tree over $\Sigma_{\mathrm{tree}}$ using disjoint structural patterns:
- Leaf encodings: $\mathrm{marker} := \sigma(c_0, c_0)$, $\mathrm{bit}_0 := \sigma(c_0, c_1)$, $\mathrm{bit}_1 := \sigma(c_1, c_0)$, and $\mathrm{cfg}_0 := \sigma(c_1, c_1)$.
- Right-comb configuration gadget for $u = u_1 \cdots u_N \in \{0,1\}^N$: recursively $\mathrm{cfg}_p := \sigma(\mathrm{bit}_{u_p}, \mathrm{cfg}_{p-1})$ for $p = 1, \dots, N$.
- Computation node with configuration gadget $\gamma = \mathrm{cfg}_N$ and child pair $\pi$:
  - Halting accepting leaf: $\sigma(\gamma, \sigma(\mathrm{marker}, \mathrm{marker}))$.
  - $\exists$-node (taking branch $\mu \in \{0,1\}$): $\sigma(\gamma, \sigma(\tau_0, \mathrm{marker}))$ where $\tau_0$ encodes the $\delta_\mu(C)$ computation subtree.
  - $\forall$-node: $\sigma(\gamma, \sigma(\tau_0, \tau_1))$ where $\tau_0, \tau_1$ encode the $\delta_0(C), \delta_1(C)$ computation subtrees.

Construct $k = m + 1$ DBTAs $T_0, T_1, \dots, T_m$ over $\Sigma_{\mathrm{tree}}$ (with a sink reject state $\mathrm{rej}$ on all unlisted transitions):
1. **$T_0$ (Structure, Root Initiality, & Halting Validity):** Tracks the unambiguous role in
   $$\{\mathrm{L}_0, \mathrm{L}_1, \mathrm{marker}, \mathrm{bit}_0, \mathrm{bit}_1, \mathrm{cfg}_0, \dots, \mathrm{cfg}_N, \mathrm{pair}_{\mathrm{halt}}, \mathrm{pair}_\exists, \mathrm{pair}_\forall, \mathrm{comp}, \mathrm{comp}_{\mathrm{init}}\}$$
   (size $O(N)$), plus during $\mathrm{cfg}_0 \dots \mathrm{cfg}_N$ remembers the current cell $b$-bit block to check whether $C$ equals $C_{\mathrm{init}}(w)$ (for $\mathrm{comp}_{\mathrm{init}}$) and verifies $h = 1 \iff q(C) = q_{\mathrm{acc}}$ and $h=1$ matches $\mathrm{pair}_{\mathrm{halt}}$, $\exists$-state matches $\mathrm{pair}_\exists$, $\forall$-state matches $\mathrm{pair}_\forall$. Accepting set $F_0 = \{\mathrm{comp}_{\mathrm{init}}\}$.
2. **$T_j$ for each cell $j \in \{1, \dots, m\}$ (Local Transition Consistency):** Tracks the structural role, plus:
   - On a $\mathrm{comp}$ subtree: stores **only** the cell symbol $C[j] \in \Lambda$ at the root configuration of that subtree ($|\Lambda|$ values).
   - On $\mathrm{pair}_* = \sigma(\tau_L, \tau_R)$: stores $(C_L[j], C_R[j]) \in (\Lambda \cup \{\bot\})^2$ ($O(|\Lambda|^2)$ states).
   - While climbing $\mathrm{cfg}_0 \to \dots \to \mathrm{cfg}_N$: records the $3$-cell window $(C[j-1], C[j], C[j+1]) \in \Lambda^3$, $\mu$, and $h$ ($O(N |\Lambda|^3)$ states).
   - On $\sigma(\mathrm{cfg}_N, \mathrm{pair}_*)$: checks in $O(1)$ that if $h=0$, $(C[j-1], C[j], C[j+1])$ transitions via $\delta_\mu$ to $C_L[j]$ (for $\mathrm{pair}_\exists$) or via $\delta_0, \delta_1$ to $C_L[j], C_R[j]$ (for $\mathrm{pair}_\forall$). Accepting set $F_j$ consists of all valid $\mathrm{comp}$ states.

Because every role (`L_d`, `marker`, `bit_d`, `cfg_p`, `pair_*`, `comp`) uses disjoint transitions in $\Sigma_{\mathrm{tree}}$, every valid tree $\tau \in \bigcap_{j=0}^m L(T_j)$ uniquely decodes into a finite accepting computation tree of $M$ on $w$, and conversely every accepting computation tree yields a tree in $\bigcap_{j=0}^m L(T_j)$. Total automaton size is $O(m \cdot N |\Lambda|^3) = O(p(n)^2)$, constructible in $O(\log p(n))$ workspace. $\square$

---

## 3. Main Reduction & Completeness Theorem (`k-DBTA-INT` $\le_{\mathrm{L}}$ `VarietyIndependence`)

### Theorem 1 (`EXPTIME`-Completeness of Finite-Algebra Variety Independence)
Let $\mathcal{F} = \{\mathrm{init}_0, \mathrm{init}_1, \sigma, \mathrm{check}\}$ be the fixed signature of four binary operation symbols. Given finite $\mathcal{F}$-algebras $\mathbf{A}, \mathbf{B}$, deciding whether $\mathbf{A}$ and $\mathbf{B}$ are independent is $\mathsf{EXPTIME}$-complete, even when $\mathbf{B}$ is fixed to a $2$-element algebra.

*Proof.* Membership in $\mathsf{EXPTIME}$ is Proposition 1. For hardness, let $(T_1, \dots, T_k)$ ($k \ge 2$) be an instance of `k-DBTA-INT` over $\{c_0, c_1, \sigma\}$, with $T_i = (Q_i, q_{i,0}, q_{i,1}, \delta_i, F_i)$ having pairwise disjoint state sets $Q_1, \dots, Q_k$. Construct $\mathbf{A}, \mathbf{B}$ over $\mathcal{F}$ as follows:

- **Fixed $2$-element algebra $\mathbf{B}$:** Set $B = \{0, 1\}$ with projection operations:
  $$\mathrm{init}_0^{\mathbf{B}}(u,v) = v,\quad \mathrm{init}_1^{\mathbf{B}}(u,v) = v,\quad \sigma^{\mathbf{B}}(u,v) = u,\quad \mathrm{check}^{\mathbf{B}}(s,u) = s.$$
- **Algebra $\mathbf{A}$:** For each $i \in \{1, \dots, k\}$, introduce one fresh passthrough element $x_i \notin \bigcup_{j=1}^k Q_j$ and set $C_i := \{x_i\} \sqcup Q_i$. Take a fresh absorbing error element $\bot$ and define
  $$A := \bigsqcup_{i=1}^k C_i \sqcup \{\bot\}, \qquad |A| = 1 + \sum_{i=1}^k (1 + |Q_i|).$$
  Define the four binary operations on $\mathbf{A}$ by:
  - $\mathrm{init}_d^{\mathbf{A}}(u, v) := q_{i,d} \in Q_i$ if $u \in C_i$, and $\bot$ if $u = \bot$ ($d \in \{0,1\}$);
  - $\sigma^{\mathbf{A}}(u_1, u_2) := \delta_i(u_1, u_2) \in Q_i$ if $u_1, u_2 \in Q_i$ for the **same** $i \in \{1,\dots,k\}$, and $\bot$ otherwise;
  - $\mathrm{check}^{\mathbf{A}}(s, u) := u \in C_i$ if $s \in F_i$ and $u \in C_i$ for the **same** $i \in \{1,\dots,k\}$, and $\bot$ otherwise.

This transformation runs in logspace (polynomial time). We prove $\mathbf{A}, \mathbf{B}$ are independent $\iff \bigcap_{i=1}^k L(T_i) \neq \emptyset$.

#### ($\Leftarrow$) Completeness
Suppose $\tau \in \bigcap_{i=1}^k L(T_i)$. Define a binary $\mathcal{F}$-term $\tilde{\tau}(x,y)$ recursively by
$$\widetilde{c_d}(x,y) := \mathrm{init}_d(x, y) \quad (d \in \{0,1\}), \qquad \widetilde{\sigma(\tau_1, \tau_2)}(x,y) := \sigma(\tilde{\tau}_1(x,y), \tilde{\tau}_2(x,y)),$$
and set $t(x,y) := \mathrm{check}(\tilde{\tau}(x,y), x)$.
- **On $\mathbf{B}$:** By structural induction on $\tau$, $\tilde{\tau}^{\mathbf{B}}(b_1, b_2) = b_2$ for all $b_1, b_2 \in B$ (since $\mathrm{init}_d^{\mathbf{B}}(b_1, b_2) = b_2$ and $\sigma^{\mathbf{B}}(b_2, b_2) = b_2$). Hence $t^{\mathbf{B}}(b_1, b_2) = \mathrm{check}^{\mathbf{B}}(b_2, b_1) = b_2$.
- **On $\mathbf{A}$:** Let $(a_1, a_2) \in A^2$.
  - If $a_1 = \bot$, then $\mathrm{init}_d^{\mathbf{A}}(\bot, a_2) = \bot$ and $\sigma^{\mathbf{A}}(\bot, \bot) = \bot$, so $\tilde{\tau}^{\mathbf{A}}(\bot, a_2) = \bot$ and $t^{\mathbf{A}}(\bot, a_2) = \mathrm{check}^{\mathbf{A}}(\bot, \bot) = \bot = a_1$.
  - If $a_1 \in C_i$, then $\mathrm{init}_d^{\mathbf{A}}(a_1, a_2) = q_{i,d} = \mathrm{eval}_{T_i}(c_d)$, and by induction $\tilde{\tau}^{\mathbf{A}}(a_1, a_2) = \mathrm{eval}_{T_i}(\tau) \in F_i$. Hence $t^{\mathbf{A}}(a_1, a_2) = \mathrm{check}^{\mathbf{A}}(\mathrm{eval}_{T_i}(\tau), a_1) = a_1$.

Thus $\mathbf{A} \models t(x,y) \approx x$ and $\mathbf{B} \models t(x,y) \approx y$.

#### ($\Rightarrow$) Soundness (Tree-Extraction Lemma)
Suppose there exists a binary $\mathcal{F}$-term $t(x,y)$ such that $t^{\mathbf{A}} = e_1^{\mathbf{A}}$ and $t^{\mathbf{B}} = f_2^{\mathbf{B}}$. Since $k \ge 2$, for every $i \in \{1,\dots,k\}$ we may fix an index $i' \in \{1,\dots,k\} \setminus \{i\}$.

**Claim (Component & Passthrough Invariant):** For every subterm $r(x,y)$ of $t$ and every $i \in \{1,\dots,k\}$, $r^{\mathbf{A}}(x_i, x_{i'}) \in C_i \cup C_{i'} \cup \{\bot\}$. Moreover, if $r^{\mathbf{A}}(x_i, x_{i'}) \in Q_i$ for **all** $i \in \{1,\dots,k\}$, then there exists a single finite tree $\tau_r \in \mathcal{T}(\Sigma_{\mathrm{tree}})$ such that
$$\mathrm{eval}_{T_i}(\tau_r) = r^{\mathbf{A}}(x_i, x_{i'}) \qquad \text{for all } i \in \{1,\dots,k\}.$$

*Proof by structural induction on $r$.* The membership $r^{\mathbf{A}}(x_i, x_{i'}) \in C_i \cup C_{i'} \cup \{\bot\}$ holds for variables $x, y$ ($x_i \in C_i, x_{i'} \in C_{i'}$) and is closed under $\mathrm{init}_d^{\mathbf{A}}, \sigma^{\mathbf{A}}, \mathrm{check}^{\mathbf{A}}$ because each operation either returns $\bot$ or outputs inside the component $C_j$ of its first (and for $\sigma, \mathrm{check}$, shared) argument. Now assume $r^{\mathbf{A}}(x_i, x_{i'}) \in Q_i$ for all $i \in \{1,\dots,k\}$:
1. $r$ cannot be $x$ (since $x_i \notin Q_i$) and cannot be $y$ (since $x_{i'} \in C_{i'}$ is disjoint from $Q_i \subseteq C_i$).
2. If $r = \mathrm{init}_d(u, v)$ ($d \in \{0,1\}$), then for every $i$, $r^{\mathbf{A}}(x_i, x_{i'}) \in Q_i$ implies $u^{\mathbf{A}}(x_i, x_{i'}) \neq \bot$ and $u^{\mathbf{A}}(x_i, x_{i'}) \in C_i$, so by definition of $\mathrm{init}_d^{\mathbf{A}}$, $r^{\mathbf{A}}(x_i, x_{i'}) = q_{i,d} = \mathrm{eval}_{T_i}(c_d)$ regardless of $v^{\mathbf{A}}(x_i, x_{i'})$. Set $\tau_r := c_d$.
3. If $r = \sigma(u, v)$, then $r^{\mathbf{A}}(x_i, x_{i'}) \in Q_i$ implies by definition of $\sigma^{\mathbf{A}}$ that both $u^{\mathbf{A}}(x_i, x_{i'}) \in Q_i$ and $v^{\mathbf{A}}(x_i, x_{i'}) \in Q_i$ for every $i \in \{1,\dots,k\}$, with $r^{\mathbf{A}}(x_i, x_{i'}) = \delta_i(u^{\mathbf{A}}(x_i, x_{i'}), v^{\mathbf{A}}(x_i, x_{i'}))$. Applying the induction hypothesis to $u$ and $v$ yields trees $\tau_u, \tau_v$ such that $\tau_r := \sigma(\tau_u, \tau_v)$ satisfies $\mathrm{eval}_{T_i}(\tau_r) = r^{\mathbf{A}}(x_i, x_{i'})$ for all $i$.
4. If $r = \mathrm{check}(s, u)$, then $r^{\mathbf{A}}(x_i, x_{i'}) \in Q_i$ implies by definition of $\mathrm{check}^{\mathbf{A}}$ that $s^{\mathbf{A}}(x_i, x_{i'}) \in F_i \subseteq Q_i$ and $u^{\mathbf{A}}(x_i, x_{i'}) = r^{\mathbf{A}}(x_i, x_{i'}) \in Q_i$ for every $i \in \{1,\dots,k\}$. Applying the induction hypothesis to $u$ yields $\tau_r := \tau_u$ with $\mathrm{eval}_{T_i}(\tau_r) = r^{\mathbf{A}}(x_i, x_{i'})$ for all $i$. (In fact $\tau_s$ already witnesses $\bigcap_{i=1}^k L(T_i) \neq \emptyset$.) $\square_{\mathrm{Claim}}$

Now inspect the root of $t(x, y)$:
- $t$ cannot be the bare variable $x$, because $t^{\mathbf{B}}(0, 1) = f_2^{\mathbf{B}}(0, 1) = 1 \neq 0 = e_1^{\mathbf{B}}(0, 1)$.
- $t$ cannot be the bare variable $y$, because $t^{\mathbf{A}}(x_1, x_2) = x_1 \neq x_2$.
- $t$ cannot be $\mathrm{init}_d(u, v)$ or $\sigma(u, v)$, because $\mathrm{im}(\mathrm{init}_d^{\mathbf{A}}), \mathrm{im}(\sigma^{\mathbf{A}}) \subseteq \bigsqcup_{i=1}^k Q_i \cup \{\bot\}$, which is disjoint from $\{x_1, \dots, x_k\}$, whereas $t^{\mathbf{A}}(x_1, x_2) = x_1$.

Therefore $t(x,y) = \mathrm{check}(s(x,y), u(x,y))$. Since $t^{\mathbf{A}}(x_i, x_{i'}) = x_i$ for every $i \in \{1,\dots,k\}$, the definition of $\mathrm{check}^{\mathbf{A}}$ forces
$$s^{\mathbf{A}}(x_i, x_{i'}) \in F_i \subseteq Q_i \qquad \text{for every } i \in \{1,\dots,k\}.$$
Applying the Claim to $r = s$ produces a single tree $\tau := \tau_s \in \mathcal{T}(\Sigma_{\mathrm{tree}})$ such that $\mathrm{eval}_{T_i}(\tau) = s^{\mathbf{A}}(x_i, x_{i'}) \in F_i$ for all $i \in \{1,\dots,k\}$, i.e., $\tau \in \bigcap_{i=1}^k L(T_i)$. $\blacksquare$

---

## 4. Pure-Python Zero-Float Exact Verification (`verify.py`)

[`verify.py`](verify.py) runs cleanly in pure Python (no C compilation, no `float`, no `/` `ast.Div`, no `random`, verified by Suite 0 AST audit):
- **Suite 1 (`k-DBTA-INT` $\to (\mathbf{A}, \mathbf{B})$ exact BFS closure):** Verifies both YES and NO `k-DBTA-INT` instances (leaf $c_0$, $\sigma(c_0, c_1)$, disjoint root-left leaf, and even-vs-odd parity across all trees).
- **Suite 2 (Adversarial shortcut & Tree-Extraction Lemma verification):** Verifies leaf-only vs. height-1 and idempotent-$\delta$ disjointness (`False`), plus explicit non-canonical nested terms (`check(sigma(init_0(check(...), ...), ...), check(...))`) verifying `t^A = e_1^A`, `t^B = f_2^B`, and Claim tree extraction.
- **Suite 3 (Right-comb `QBF` / Alternating Game $\to$ `k-DBTA-INT` $\to (\mathbf{A}, \mathbf{B})$ end-to-end):** Implements the Section 2 right-comb DBTA encoder on a concrete alternating QBF instance ($\exists x_0 \forall x_1\, \phi(x_0, x_1)$), verifies exact tree recognition of WIN vs. invalid trees, and verifies exact subalgebra closure on 2-automaton WIN (`True`) and LOSE (`False`) compiled instances.
