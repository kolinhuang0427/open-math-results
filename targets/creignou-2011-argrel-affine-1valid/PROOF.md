# Proof: `Arg-Rel(B)` for $1$-Reproducing Affine Clones ($[B] \in \{\mathrm{L}_1, \mathrm{L}_2\}$) is in $\mathrm{P}$ (and $\oplus\mathrm{L}$-Complete)

**Theorem.** Let $B$ be a finite set of Boolean functions such that $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}_1$. Then the argument-relevance problem $\mathrm{Arg\text{-}Rel}(B)$ is solvable in deterministic polynomial time $O_B((\|\Delta\| + |\alpha| + |\psi|)n + m^2 n)$ (where $\|\Delta\| := \sum_{\phi \in \Delta} |\phi|$ is total syntactic length, $m = |\Delta| + 1$ is formula count, and $n = |\mathrm{Vars}(\Delta \cup \{\alpha, \psi\})|$), and is $\oplus\mathrm{L}$-complete under logspace many-one reductions.

This settles the open `L_1, L_2` column entry for `Arg-Rel(B)` in Table 3.4 / Theorem 3.4.9 of Creignou–Schmidt–Thomas–Woltran (2011) and Schmidt (2012).

---

## 1. Reduction to Homogeneous $\mathbb{F}_2$-Linear Equations via the $\mathbf{1}$-Shift

Since $[B] \subseteq \mathrm{L}_1 = \mathrm{L} \cap \mathrm{R}_1$, every $k$-ary connective $f \in B$ is both affine and $1$-reproducing ($f(1,\dots,1) = 1$). Consequently, every $B$-formula $\varphi \in \mathcal{L}(B)$ over variables $x_1, \dots, x_n$ computes an affine Boolean function
$$\varphi(x_1,\dots,x_n) = c_\varphi \oplus \bigoplus_{i=1}^n a_{\varphi,i} x_i \pmod 2$$
satisfying $\varphi(1,\dots,1) = 1$, which forces $c_\varphi = 1 \oplus \bigoplus_{i=1}^n a_{\varphi,i} \pmod 2$.

- **Formula parsing.** Because $B$ is finite, each $f \in B$ has fixed arity $k_f$ and fixed representation $f(u_1,\dots,u_{k_f}) = c_{f,0} \oplus \bigoplus_{j=1}^{k_f} c_{f,j} u_j \pmod 2$. Structural evaluation over the syntax tree of $\varphi$ computes the vector $a_\varphi \in \mathbb{F}_2^n$ in $O_B(|\varphi|\, n)$ deterministic time (and in $O_B(\log |\varphi|)$ space via pointer-free tree traversal: iterate over leaf positions labeled $x_i$ and walk upward to the root using an $O(\log |\varphi|)$-bit parenthesis-depth counter to test whether every ancestor wire along the path is active with $c_{f,j} = 1$, accumulating the count mod $2$).

- **The $\mathbf{1}$-shift.** Introduce shifted variables $y_i := 1 \oplus x_i$ ($1 \le i \le n$). Then
  $$\varphi(x) = 1 \iff c_\varphi \oplus \bigoplus_{i=1}^n a_{\varphi,i}(1 \oplus y_i) = 1 \iff \bigoplus_{i=1}^n a_{\varphi,i} y_i = 0 \pmod 2.$$
  Thus $\varphi(x) = 1 \iff a_\varphi \cdot y = 0$ over $\mathbb{F}_2$.

- **Characterization of `(C1)–(C3)`.** Let $I = (\Delta, \alpha, \psi)$ be an instance of $\mathrm{Arg\text{-}Rel}(B)$, and for any $\Phi \subseteq \Delta$ let $A_\Phi := \{a_\phi : \phi \in \Phi\} \subseteq \mathbb{F}_2^n$:
  1. **(C1) Consistency:** Every $\Phi \subseteq \Delta$ is satisfied by $x = \mathbf{1}$ ($y = \mathbf{0}$), so `(C1)` holds unconditionally.
  2. **(C2) Entailment:** $\Phi \models \alpha$ iff $\bigcap_{\phi \in \Phi} \ker(a_\phi^\top) \subseteq \ker(a_\alpha^\top)$. Over the finite-dimensional $\mathbb{F}_2$-vector space $\mathbb{F}_2^n$, orthogonal duality $(S^\perp)^\perp = \mathrm{span}_{\mathbb{F}_2}(S)$ yields
     $$\Phi \models \alpha \iff a_\alpha \in \mathrm{span}_{\mathbb{F}_2}(A_\Phi).$$
  3. **(C3) Subset minimality:** $\Phi$ is subset-minimal with $\Phi \models \alpha$ iff $a_\alpha \in \mathrm{span}_{\mathbb{F}_2}(A_\Phi)$ and $a_\alpha \notin \mathrm{span}_{\mathbb{F}_2}\{a_\phi : \phi \in \Phi \setminus \{\chi\}\}$ for every $\chi \in \Phi$.

---

## 2. Binary-Matroid Circuit Equivalence

Handle the syntactic membership and tautology edge cases first:
- If $\psi \notin \Delta$, no subset $\Phi \subseteq \Delta$ can contain $\psi$, so the answer is **NO**.
- If $a_\alpha = \mathbf{0}$ ($\alpha \equiv 1$), then $\emptyset \models \alpha$, so $\Phi = \emptyset$ is the unique minimal support; hence $\psi \notin \Phi$ and the answer is **NO**.
- If $a_\psi = \mathbf{0}$ ($\psi \equiv 1$), removing $\psi$ from any $\Phi \ni \psi$ preserves $\mathrm{span}_{\mathbb{F}_2}$, violating `(C3)`; hence the answer is **NO**.

Otherwise, assume $\psi \in \Delta$, $a_\alpha \neq \mathbf{0}$, and $a_\psi \neq \mathbf{0}$. Let $\Delta' := \{\phi \in \Delta : a_\phi \neq \mathbf{0}\}$ (no tautological formula can belong to a minimal support $\Phi$). Form the disjoint index set
$$E := \Delta' \sqcup \{\alpha^\ast\}$$
(keeping distinct occurrences for syntactically distinct formulas in $\Delta'$ even if their coefficient vectors coincide, and taking $\alpha^\ast$ as a distinct formal element representing $\alpha$). Let $M$ be the binary ($\mathbb{F}_2$-linear) matroid on ground set $E$ whose elements are represented by the vectors $\{a_e : e \in E\} \subseteq \mathbb{F}_2^n$ (with $a_{\alpha^\ast} := a_\alpha$).

**Lemma 1 (Circuit Equivalence).** For any subset $\Phi \subseteq \Delta'$, $(\Phi, \alpha)$ is a valid argument in $\Delta$ (`(C1)–(C3)`) if and only if $C := \Phi \sqcup \{\alpha^\ast\}$ is a circuit (minimal dependent set) of $M$.

*Proof.*
$(\Rightarrow)$ Suppose $(\Phi, \alpha)$ satisfies `(C1)–(C3)`. Since $a_\alpha \in \mathrm{span}_{\mathbb{F}_2}\{a_\phi : \phi \in \Phi\}$, there is a subset $\Phi_0 \subseteq \Phi$ with $a_\alpha = \sum_{\phi \in \Phi_0} a_\phi$. By `(C3)`, $\Phi_0 = \Phi$, so $\sum_{\phi \in \Phi} a_\phi + a_{\alpha^\ast} = \mathbf{0}$ over $\mathbb{F}_2$, meaning $C$ is dependent. Suppose for contradiction that a proper subset of $C$ is dependent; choose a **minimal** nonempty dependent subset $D \subsetneq C$, so $\sum_{e \in D} a_e = \mathbf{0}$:
- If $\alpha^\ast \in D$, then $D \setminus \{\alpha^\ast\} \subsetneq \Phi$ satisfies $a_\alpha = \sum_{\phi \in D \setminus \{\alpha^\ast\}} a_\phi$, contradicting `(C3)`.
- If $\alpha^\ast \notin D$, then $\emptyset \neq D \subseteq \Phi$ satisfies $\sum_{\phi \in D} a_\phi = \mathbf{0}$, so adding to $\sum_{\phi \in \Phi} a_\phi = a_\alpha$ over $\mathbb{F}_2$ yields $\sum_{\phi \in \Phi \setminus D} a_\phi = a_\alpha$ with $\Phi \setminus D \subsetneq \Phi$, again contradicting `(C3)`.

Hence $C$ is minimal dependent, i.e., a circuit of $M$.

$(\Leftarrow)$ Conversely, suppose $C = \Phi \sqcup \{\alpha^\ast\}$ is a circuit of $M$. Since $C$ is minimal dependent over $\mathbb{F}_2$, the only nontrivial linear relation among $\{a_e : e \in C\}$ has full support $C$: $\sum_{\phi \in \Phi} a_\phi = a_\alpha$, giving `(C2)`. If some $\chi \in \Phi$ satisfied $a_\alpha \in \mathrm{span}_{\mathbb{F}_2}\{a_\phi : \phi \in \Phi \setminus \{\chi\}\}$, then $(\Phi \setminus \{\chi\}) \sqcup \{\alpha^\ast\} \subsetneq C$ would be dependent, contradicting circuit minimality of $C$. Thus `(C3)` holds, and `(C1)` holds unconditionally. $\square$

**Corollary.** When $\psi \in \Delta$, $a_\psi \neq \mathbf{0}$, and $a_\alpha \neq \mathbf{0}$, $(\Delta, \alpha, \psi) \in \mathrm{Arg\text{-}Rel}(B)$ if and only if $\psi$ and $\alpha^\ast$ lie in a common circuit of the binary matroid $M$.

*(Note: Even when $\Delta'$ contains another formula $\chi \neq \psi$ with $a_\chi = a_\alpha$, `Arg-Rel(B)` can still be YES — e.g., $a_\psi = (1,0), a_\chi = (0,1), a_\theta = (1,1), a_\alpha = (0,1)$ has the valid circuit $\{\psi, \theta, \alpha^\ast\}$. Likewise if $a_\psi = a_\alpha$, $\{\psi, \alpha^\ast\}$ is already a $2$-circuit.)*

---

## 3. Polynomial-Time Algorithm & Constructive Witness

Let $B_0 \subseteq E$ be any basis of $M$ (maximal linearly independent subset of $\{a_e : e \in E\}$). For each non-basis element $f \in E \setminus B_0$, $a_f$ has a unique $\mathbb{F}_2$-expansion $a_f = \sum_{b \in S_f} a_b$ with $S_f \subseteq B_0$; its **fundamental circuit** is $C(B_0, f) := \{f\} \cup S_f$. Form the undirected bipartite **fundamental-circuit graph**
$$G_{B_0} := (B_0 \sqcup (E \setminus B_0),\, \mathcal{E}), \qquad \mathcal{E} := \{\{b, f\} : f \in E \setminus B_0,\; b \in C(B_0, f) \cap B_0\}.$$

**Lemma 2 (Connectivity $\iff$ Common Circuit, with Explicit Witness).** Elements $\psi \neq \alpha^\ast \in E$ lie in a common circuit of $M$ if and only if they belong to the same connected component of $G_{B_0}$. Moreover, if $P = (v_0, v_1, \dots, v_t)$ ($v_0 = \psi$, $v_t = \alpha^\ast$) is any shortest path in $G_{B_0}$, then
$$D := \triangle_{f \in P \setminus B_0} C(B_0, f)$$
is a circuit of $M$ containing both $\psi$ and $\alpha^\ast$.

*Proof.*
$(\Rightarrow)$ Suppose $C$ is a circuit of $M$ containing $\psi$ and $\alpha^\ast$, and let $K \subseteq E$ be the connected component of $\psi$ in $G_{B_0}$. For every $f \in C \setminus B_0$, either $f \in K$ (forcing $C(B_0, f) \subseteq K$) or $f \notin K$ (forcing $C(B_0, f) \cap K = \emptyset$). Because $C$ is dependent over $\mathbb{F}_2$, decomposing $C$ in basis $B_0$ gives $C = \triangle_{f \in C \setminus B_0} C(B_0, f)$ (since $\sum_{e \in C} a_e = \mathbf{0}$ iff $C \cap B_0 = \triangle_{f \in C \setminus B_0} S_f$). Restricting to $K$ yields
$$C \cap K = \triangle_{f \in (C \setminus B_0) \cap K} C(B_0, f),$$
so $\sum_{e \in C \cap K} a_e = \mathbf{0}$, i.e., $C \cap K$ is dependent. Since $\psi \in C \cap K$, circuit minimality of $C$ forces $C \cap K = C$, hence $\alpha^\ast \in K$.

$(\Leftarrow)$ Suppose $P = (v_0, v_1, \dots, v_t)$ ($v_0 = \psi$, $v_t = \alpha^\ast$, $t \ge 1$) is a shortest $\psi$–$\alpha^\ast$ path in $G_{B_0}$. Let $S := P \setminus B_0$ and $D := \triangle_{f \in S} C(B_0, f)$.
1. *Endpoints lie in $D$:* Each $f \in S$ appears in $C(B_0, f)$ and in no other $C(B_0, f')$ ($f' \in S \setminus \{f\}$), so $S \subseteq D$. If $v_0 \in B_0$ (resp. $v_t \in B_0$), then because $P$ is a shortest path in $G_{B_0}$, $v_0$ is adjacent in $G_{B_0}$ to $v_1 \in S$ and to no other $f \in S$ (otherwise $(v_0, f)$ would shortcut $P$). Thus $v_0$ occurs an odd number of times ($1$) in $\bigsqcup_{f \in S} C(B_0, f)$, so $v_0 \in D$ (and similarly $v_t \in D$). Hence $\psi, \alpha^\ast \in D$.
2. *Internal $B_0$-vertices cancel:* Every internal vertex $v_r \in P \cap B_0$ ($0 < r < t$) has exactly two neighbors $v_{r-1}, v_{r+1} \in S$ in $P$, and by chordlessness of the shortest path $P$ has no other neighbor in $S$. Thus $v_r$ occurs twice and cancels out: $(P \cap B_0 \setminus \{v_0, v_t\}) \cap D = \emptyset$.
3. *Dependence and minimality of $D$:* Since each $C(B_0, f)$ sums to $\mathbf{0}$ over $\mathbb{F}_2$, $\sum_{e \in D} a_e = \mathbf{0}$. Let $D' \subseteq D$ be any **minimal** nonempty dependent subset (so $\sum_{e \in D'} a_e = \mathbf{0}$), and set $S' := D' \setminus B_0$. Because $B_0$ is independent and $D' \neq \emptyset$, $S' \neq \emptyset$, and uniqueness of $B_0$-expansion over $\mathbb{F}_2$ gives $D' = \triangle_{f \in S'} C(B_0, f)$. Consider any two consecutive $S$-vertices $f, f' \in S$ along $P$ (separated by an internal $B_0$-vertex $b \in P \cap B_0$). Because $b \notin D \supseteq D'$, yet $b \in C(B_0, f)$ and $b \in C(B_0, f')$ and $b \notin C(B_0, g)$ for any $g \in S \setminus \{f, f'\}$, we have $f \in S' \iff f' \in S'$. Since $S$ is connected along $P$ and $S' \neq \emptyset$, it follows that $S' = S$ and hence $D' = D$ (so $D$ has no proper nonempty dependent subset, i.e., $D$ is a circuit).

Therefore $D$ is a circuit containing $\{\psi, \alpha^\ast\}$, and $\Phi := D \setminus \{\alpha^\ast\}$ is a valid argument in $\Delta$ with $\psi \in \Phi$. $\square$

**Algorithm & Complexity:**
1. Return **NO** if $\psi \notin \Delta$. Parse $a_\alpha, a_\psi$, and all $a_\phi$ ($\phi \in \Delta$) in time $O_B((\|\Delta\| + |\alpha| + |\psi|)n)$. Return **NO** if $a_\alpha = \mathbf{0}$ or $a_\psi = \mathbf{0}$; keep $\Delta' := \{\phi \in \Delta : a_\phi \neq \mathbf{0}\}$ and $E := \Delta' \sqcup \{\alpha^\ast\}$ of size $m \le |\Delta| + 1$.
2. Build a greedy basis $B_0$ and compute RREF of the $n \times m$ column matrix $[B_0 \mid E \setminus B_0]$ over $\mathbb{F}_2$ in $O(m^2 n)$ time to read off all fundamental circuits $C(B_0, f)$ ($f \in E \setminus B_0$).
3. Run BFS on $G_{B_0}$ from $\psi$ to $\alpha^\ast$ in $O(m^2)$ time; if reachable, output **YES** together with witness $\Phi = (\triangle_{f \in P \setminus B_0} C(B_0, f)) \setminus \{\alpha^\ast\}$, otherwise **NO**.

Total deterministic time is $O_B((\|\Delta\| + |\alpha| + |\psi|)n + m^2 n) \subseteq \mathrm{P}$.

---

## 4. $\oplus\mathrm{L}$-Completeness

**Lemma 3 ($\oplus\mathrm{L}$-Hardness).** For every finite $B$ with $\mathrm{L}_2 \subseteq [B]$, $\mathrm{SPAN}_{\mathbb{F}_2} \le_m^{\mathrm{L}} \mathrm{Arg\text{-}Rel}(B)$.

*Proof.* Recall that $\mathrm{SPAN}_{\mathbb{F}_2} = \{(u_1,\dots,u_m, w) \in (\mathbb{F}_2^n)^{m+1} : w \in \mathrm{span}_{\mathbb{F}_2}(u_1,\dots,u_m)\}$ is $\oplus\mathrm{L}$-complete under logspace many-one reductions. Given $(u_1,\dots,u_m, w)$, introduce two fresh Boolean variables $z, s$ (total $n+2$ variables $x_1,\dots,x_n,z,s$). For any $v \in \mathbb{F}_2^n$, define
$$\tilde{v} := (v,\, (|v|_1 + 1) \bmod 2,\, 0) \in \mathbb{F}_2^{n+2}.$$
Then $|\tilde{v}|_1 \equiv |v|_1 + (|v|_1 + 1) \equiv 1 \pmod 2$ is always odd. Let $e_z, e_s \in \mathbb{F}_2^{n+2}$ denote the unit vectors for $z$ and $s$, and define
$$\tilde{w}' := \tilde{w} \oplus e_z \oplus e_s = (w,\, |w|_1 \bmod 2,\, 1) \in \mathbb{F}_2^{n+2},$$
which also has odd Hamming weight ($|\tilde{w}'|_1 \equiv 2|w|_1 + 1 \equiv 1 \pmod 2$).

For every odd-weight vector $c \in \mathbb{F}_2^{n+2}$, the parity sum $\varphi_c(x) := \bigoplus_{j : c_j = 1} x_j$ belongs to $\mathrm{L}_2 = [x \oplus y \oplus z] \subseteq [B]$. Using a fixed finite $B$-formula $\tau_B(x, y, z)$ computing $x \oplus y \oplus z$ (even if $\tau_B$ repeats inputs with total constant leaf count $M_B = O_B(1)$, e.g. for $B = \{\oplus_5\}$ where any $\tau_B$ has $\ge 5$ leaves), balancing the ternary tree to depth $d = \lceil \log_3(n+2) \rceil$ (since every odd $q \le 3^d$ reduces in $\le d$ balanced ternary rounds as $3^d - 1$ is even) keeps formula size $M_B^d = O(n^{\log_3 M_B}) = \mathrm{poly}(n)$ and recursion stack space $d \lceil \log_2 M_B \rceil = O_B(\log n)$, producing a polynomial-size $B$-formula in deterministic $O_B(\log(n+m))$ space (`L`). Under the $\mathbf{1}$-shift, $\varphi_c$ represents vector $c \neq \mathbf{0}$. Output the $\mathrm{Arg\text{-}Rel}(B)$ instance $(\Delta, \alpha, \psi)$ with
$$\Delta := \{\varphi_{\tilde{u}_1}, \dots, \varphi_{\tilde{u}_m}, \varphi_{e_z}, \varphi_{e_s}\}, \qquad \alpha := \varphi_{\tilde{w}'}, \qquad \psi := \varphi_{e_s}.$$

*Correctness:* Since $e_s$ is the unique vector in $\Delta$ with $s$-coordinate $1$ and $\tilde{w}'$ has $s$-coordinate $1$, any minimal subset $\Phi \subseteq \Delta$ spanning $\tilde{w}'$ must include $\varphi_{e_s}$, and $\Phi$ is a minimal support for $\alpha$ iff $J := \Phi \setminus \{\varphi_{e_s}\} \subseteq \{\varphi_{\tilde{u}_1},\dots,\varphi_{\tilde{u}_m}, \varphi_{e_z}\}$ minimally spans $\tilde{w}' \oplus e_s = (w, |w|_1 \bmod 2, 0)$. Because $e_z = (0,\dots,0,1,0)$ freely flips the $z$-coordinate, $(w, |w|_1 \bmod 2, 0) \in \mathrm{span}_{\mathbb{F}_2}(\tilde{u}_1,\dots,\tilde{u}_m, e_z)$ iff $w \in \mathrm{span}_{\mathbb{F}_2}(u_1,\dots,u_m)$, and any spanning subset contains a minimal spanning subset $J$, giving valid argument $\Phi = \{\varphi_{e_s}\} \cup J$. Thus $w \in \mathrm{span}_{\mathbb{F}_2}(u_1,\dots,u_m) \iff (\Delta,\alpha,\psi) \in \mathrm{Arg\text{-}Rel}(B)$. $\square$

**Proposition ($\oplus\mathrm{L}$-Membership).** For $[B] \in \{\mathrm{L}_1, \mathrm{L}_2\}$, $\mathrm{Arg\text{-}Rel}(B) \in \oplus\mathrm{L}$, so $\mathrm{Arg\text{-}Rel}(B)$ is $\oplus\mathrm{L}$-complete.

*Proof sketch.* Checking $\psi \in \Delta$ and extracting each coordinate $(a_\varphi)_i \in \mathbb{F}_2$ from a $B$-formula tree via pointer-free upward parenthesis-depth counting lie in $\mathrm{L}$. Computing the edges of $G_{B_0}$ without storing $B_0$ in logspace uses two composed $\mathrm{FL}^{\oplus\mathrm{L}}$ stages: Stage 1 decides $e_j \in B_0 \iff a_j \notin \mathrm{span}(a_0,\dots,a_{j-1})$ via $\mathrm{SPAN}_{\mathbb{F}_2} \in \oplus\mathrm{L}$, and Stage 2 queries $b \in C(B_0, f) \iff a_f \notin \mathrm{span}(B_0 \setminus \{b\})$ using Stage 1's output (in $\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$). Finally, Stage 3 runs Reingold's $\mathrm{SL} = \mathrm{L}$ reachability on the undirected graph $G_{B_0}$. The full three-stage composition lies in $\mathrm{L}^{\mathrm{L}^{\oplus\mathrm{L}}} = \mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$ (Buntrock–Damm–Hertrampf–Meinel 1992; Reingold 2008). $\square$
