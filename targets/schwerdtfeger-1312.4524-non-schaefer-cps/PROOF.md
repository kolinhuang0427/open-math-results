# Proof: Exact Classification of Constraint-Projection Separating Sets of Boolean Relations

**Target:** `schwerdtfeger-1312.4524-non-schaefer-cps`
**Primary source:** Konrad W. Schwerdtfeger, *"A Computational Trichotomy for Connectivity of Boolean Satisfiability"*, `arXiv:1312.4524v6` (*J. Satisf. Boolean Model. Comput.* 8(3/4):173–195, 2014), Section 6, lines 1641–1645 (also `arXiv:1510.06700v1`, Ch. 1 §8, lines 2402–2405).
**Label:** written proof, mechanically checked for finite bases/gadgets (not peer-reviewed; not yet Lean-checked).

---

## Theorem

Let $\mathcal{S}$ be any (finite or infinite) set of Boolean relations (each a subset of $\{0,1\}^n$ for some integer $n \ge 1$). Then $\mathcal{S}$ is *constraint-projection separating* (CPS, Definition `dcp` of `arXiv:1312.4524v6`) **if and only if** at least one of the following holds:

1. every $R \in \mathcal{S}$ is safely componentwise bijunctive (note: every affine relation is safely componentwise bijunctive),
2. every $R \in \mathcal{S}$ is safely componentwise IHSB$-$,
3. every $R \in \mathcal{S}$ is safely componentwise IHSB$+$.

In particular, the answer to Schwerdtfeger's open question (`arXiv:1312.4524v6` §6, lines 1644–1645) is **NO**: there are no constraint-projection separating sets (Schaefer or non-Schaefer) other than those listed in Lemma `lem:prjs b-1`.

---

## Preliminaries and Notation

For $u, v \in \{0,1\}^n$:
- $|u|$ is the Hamming weight (number of $1$-coordinates of $u$), and $\mathrm{supp}(u) = \{i \in [n] : u_i = 1\}$.
- $u \le v$ means $u_i \le v_i$ for all $i \in [n]$; $u \wedge v$ and $u \vee v$ are coordinatewise AND and OR; $\mathrm{Maj}(u,v,w)$ is coordinatewise majority.
- For $S \subseteq [n]$, $u \setminus S$ sets coordinates in $S$ to $0$ (and $u \setminus \{i\}$ writes $u \setminus i$); $e_i \in \{0,1\}^n$ is the $i$-th standard basis vector and $\oplus$ is coordinatewise XOR.
- $\mathbf{0} = 0^n$ and $\mathbf{1} = 1^n$.
- A *minor* of $R \subseteq \{0,1\}^n$ is any relation obtained from $R$ by a sequence of coordinate permutations, variable identifications (restricting to tuples equal on a block of coordinates and collapsing the block to one coordinate), and constant substitutions (fixing a coordinate to $0$ or $1$ and deleting that coordinate). Note that we also allow empty relations (every closure condition holds vacuously on $\emptyset$).
- For a formula $\phi$ over variables $V$ and a subset $U \subseteq V$, the *projection* $\phi_U$ is the relation $\{a|_U : a \in [\phi]\}$.

### Lemma 1 (Closure of CPS under subsets and minors)
Let $\mathcal{S}$ be a set of Boolean relations.
1. If $\mathcal{S}' \subseteq \mathcal{S}$ and $\mathcal{S}'$ is not CPS, then $\mathcal{S}$ is not CPS.
2. If $R'$ is a minor of $R \in \mathcal{S}$ and $\{R'\}$ is not CPS, then $\mathcal{S}$ is not CPS.

**Proof.** (1) Every $\mathrm{CNF}_{\mathrm{C}}(\mathcal{S}')$-formula is a $\mathrm{CNF}_{\mathrm{C}}(\mathcal{S})$-formula.
(2) Suppose $\psi$ is a $\mathrm{CNF}_{\mathrm{C}}(\{R'\})$-formula with $G(\psi)$ disconnected and every constraint projection connected. Since $R'(x_1,\dots,x_m) \equiv R(\xi_1,\dots,\xi_n)$ for some tuple $\xi \in \{0,1,x_1,\dots,x_m\}^n$ containing all of $x_1,\dots,x_m$ (via permutation, identification, and constant substitution), replacing every constraint $C_i = R'(\alpha_1,\dots,\alpha_m)$ in $\psi$ by $C_i' = R(\xi_1[\alpha],\dots,\xi_n[\alpha])$ yields a $\mathrm{CNF}_{\mathrm{C}}(\{R\})$-formula $\psi'$ with $[\psi'] = [\psi]$ (hence $G(\psi') = G(\psi)$ disconnected) and $\mathrm{Var}(C_i') = \mathrm{Var}(C_i)$ for every $i$ (because constants are excluded from $\mathrm{Var}(C_i')$ and duplicates are ignored in the set $\mathrm{Var}(C_i')$). Thus every constraint projection of $\psi'$ equals the corresponding projection of $\psi$ and is connected. Hence $\{R\}$ (and thus $\mathcal{S}$) is not CPS. $\square$

### Observation 2 (Monotonicity of projection connectivity)
If $G(\phi)$ is connected on variable set $V$ and $U \subseteq V$, then $G(\phi_U)$ is connected.

**Proof.** Restricting any Hamming-distance-$1$ path in $G(\phi)$ to coordinates in $U$ produces a sequence in $\phi_U$ in which consecutive tuples either are equal or differ in one coordinate; deleting repeats gives a path in $G(\phi_U)$. $\square$

### Observation 3 (Sufficiency — "if" direction)
By Schwerdtfeger's Lemma `lem:prjs b-1` (`arXiv:1312.4524v6`, §6, lines 1603–1606), every set $\mathcal{S}$ satisfying (1), (2), or (3) is CPS. (Every affine relation is safely componentwise bijunctive, as noted in `arXiv:1312.4524v6` line 1609 citing GKMP Lemma 4.2: variable identification preserves affinity, and any connected component of an affine subspace of $\mathbb{F}_2^n$ is a subcube — if $a, a\oplus e_i, a\oplus e_j$ belong to the affine subspace, then so does $a\oplus e_i\oplus e_j$ — hence closed under $\mathrm{Maj}$.)

Note also that Lemma `lem:prjs b-1` holds for infinite sets $\mathcal{S}$ as well, because any single $\mathrm{CNF}_{\mathrm{C}}(\mathcal{S})$-formula $\phi$ is finite and uses only finitely many constraints.

---

## Proof of Necessity ("only if" direction)

Suppose $\mathcal{S}$ violates all three conditions (1), (2), (3). Recall that $\mathcal{S}$ is *safely tight* if at least one of the following holds:
- (T1) every $R \in \mathcal{S}$ is safely componentwise bijunctive,
- (T2) every $R \in \mathcal{S}$ is safely OR-free,
- (T3) every $R \in \mathcal{S}$ is safely NAND-free.

Since (1) fails, (T1) fails. Thus either $\mathcal{S}$ is **not safely tight** (Case 1), or $\mathcal{S}$ satisfies (T2) while failing (2) (Case 2), or $\mathcal{S}$ satisfies (T3) while failing (3) (Case 3). Notice Case 3 follows from Case 2 by the global Boolean automorphism swapping $0 \leftrightarrow 1$ on all relations (which preserves CPS, swaps safely OR-free $\leftrightarrow$ safely NAND-free, and swaps safely componentwise IHSB$-$ $\leftrightarrow$ safely componentwise IHSB$+$).

---

### Case 1: $\mathcal{S}$ is not safely tight

We prove unconditionally (without any complexity assumption) that $\mathcal{S}$ is not CPS. Our argument packages Schwerdtfeger's structural expressibility reduction (`arXiv:1510.06700v1`, Ch. 1, Lemmas `lem:l32` and `lem:l34`, adapted from Gopalan et al. 2006/2009) and shows that structural expressibility preserves non-CPS-ness.

**Definition (Structural expressibility).** A $k$-ary Boolean relation $R$ is *structurally expressible* from $\mathcal{S}$ if there is a $\mathrm{CNF}_{\mathrm{C}}(\mathcal{S})$-formula $\varphi(\boldsymbol{x}, \boldsymbol{y})$ (with $\boldsymbol{x} = (x_1,\dots,x_k)$ and disjoint auxiliary variables $\boldsymbol{y}$) such that:
1. $\boldsymbol{a} \in R \iff \exists \boldsymbol{w}\, (\boldsymbol{a}, \boldsymbol{w}) \in [\varphi]$;
2. for every $\boldsymbol{a} \in R$, the fiber $\{\boldsymbol{w} : (\boldsymbol{a}, \boldsymbol{w}) \in [\varphi]\}$ induces a connected subgraph of the hypercube;
3. for every edge $\{\boldsymbol{a}, \boldsymbol{b}\}$ of $G(R)$, there exists a witness $\boldsymbol{w}$ such that both $(\boldsymbol{a}, \boldsymbol{w})$ and $(\boldsymbol{b}, \boldsymbol{w})$ belong to $[\varphi]$.

**Lemma 2 (Structural expressibility preserves non-CPS-ness).**
Let $\mathcal{S}'$ be a set of Boolean relations each structurally expressible from $\mathcal{S}$. Let $\psi(\boldsymbol{x}) = C_1 \wedge \cdots \wedge C_m$ be a $\mathrm{CNF}(\mathcal{S}')$-formula in which no constraint repeats any variable (and no constants occur). If $G(\psi)$ is disconnected and for every $j \in [m]$ the projection $\psi_j$ of $\psi$ onto $\mathrm{Var}(C_j)$ has connected $G(\psi_j)$, then $\mathcal{S}$ is not CPS.

**Proof.** For each $j \in [m]$, write $C_j = R_j(\boldsymbol{x}_j)$ where the variables in $\boldsymbol{x}_j$ are pairwise distinct, and let $\varphi_j(\boldsymbol{x}_j, \boldsymbol{y}_j)$ be a $\mathrm{CNF}_{\mathrm{C}}(\mathcal{S})$-formula structurally expressing $R_j$, choosing the auxiliary variable tuples $\boldsymbol{y}_1, \dots, \boldsymbol{y}_m$ pairwise disjoint and disjoint from $\boldsymbol{x}$. Set $\varphi(\boldsymbol{x}, \boldsymbol{y}) := \bigwedge_{j=1}^m \varphi_j(\boldsymbol{x}_j, \boldsymbol{y}_j)$.

- *$G(\varphi)$ is disconnected:* Since $G(\psi)$ is disconnected, pick $\boldsymbol{s}, \boldsymbol{t} \in [\psi]$ in distinct connected components of $G(\psi)$. By condition (1), there exist $\boldsymbol{w}^s, \boldsymbol{w}^t$ such that $(\boldsymbol{s}, \boldsymbol{w}^s), (\boldsymbol{t}, \boldsymbol{w}^t) \in [\varphi]$. Any path between them in $G(\varphi)$ restricts on $\boldsymbol{x}$ to a walk (after dropping repeated vertices) between $\boldsymbol{s}$ and $\boldsymbol{t}$ in $G(\psi)$, a contradiction.
- *Every constraint projection of $\varphi$ is connected:* Let $C$ be any constraint of $\varphi$. Then $C$ belongs to $\varphi_j(\boldsymbol{x}_j, \boldsymbol{y}_j)$ for a unique $j$, so $\mathrm{Var}(C) \subseteq \boldsymbol{x}_j \cup \boldsymbol{y}_j$. By Observation 2, it suffices to prove that the projection $\pi_j$ of $\varphi$ onto $\boldsymbol{x}_j \cup \boldsymbol{y}_j$ has connected $G(\pi_j)$.
  By condition (1) and disjointness of $\boldsymbol{y}_1,\dots,\boldsymbol{y}_m$, we have
  $$[\pi_j] = \{(\boldsymbol{a}, \boldsymbol{w}) : \boldsymbol{a} \in [\psi_j] \text{ and } (\boldsymbol{a}, \boldsymbol{w}) \in [\varphi_j]\}.$$
  Take any $(\boldsymbol{a}, \boldsymbol{w}), (\boldsymbol{a}', \boldsymbol{w}') \in [\pi_j]$. Since $G(\psi_j)$ is connected, there is a path $\boldsymbol{a} = \boldsymbol{u}^0 \to \boldsymbol{u}^1 \to \cdots \to \boldsymbol{u}^r = \boldsymbol{a}'$ in $G(\psi_j)$. Because $[\psi_j] \subseteq R_j$, each $\boldsymbol{u}^i \in R_j$ and each $\{\boldsymbol{u}^i, \boldsymbol{u}^{i+1}\}$ is an edge of $G(R_j)$. By condition (3), for each $i \in \{0,\dots,r-1\}$ there exists $\boldsymbol{w}^i$ with $(\boldsymbol{u}^i, \boldsymbol{w}^i), (\boldsymbol{u}^{i+1}, \boldsymbol{w}^i) \in [\varphi_j]$, hence in $[\pi_j]$. By condition (2), for each $i \in \{0,\dots,r\}$ the fiber $\{\boldsymbol{v} : (\boldsymbol{u}^i, \boldsymbol{v}) \in [\varphi_j]\} \subseteq [\pi_j]$ is connected. Concatenating fiber paths with the edges $(\boldsymbol{u}^i, \boldsymbol{w}^i) \to (\boldsymbol{u}^{i+1}, \boldsymbol{w}^i)$ connects $(\boldsymbol{a}, \boldsymbol{w})$ to $(\boldsymbol{a}', \boldsymbol{w}')$ in $G(\pi_j)$. $\square$

**Lemma 3 (Composition of structural expressions).**
Suppose $\mathcal{S}'$ consists of relations structurally expressible from $\mathcal{S}$, and $\chi(\boldsymbol{x}, \boldsymbol{z}) = R(\boldsymbol{\sigma}) \wedge \bigwedge_{t=1}^s C_t(\boldsymbol{u}_t)$ where $R \in \mathcal{S}$ (possibly with repeated variables and constants in $\boldsymbol{\sigma}$), each $C_t \in \mathcal{S}'$ uses pairwise distinct variables $\boldsymbol{u}_t$, and $\boldsymbol{x}, \boldsymbol{z}$ partition all variables appearing in $\chi$. Then $\exists \boldsymbol{z}\, \chi(\boldsymbol{x}, \boldsymbol{z})$ yields a relation structurally expressible from $\mathcal{S}$, provided $\exists \boldsymbol{z}\, \chi(\boldsymbol{x}, \boldsymbol{z})$ itself satisfies conditions (2) and (3) with respect to $\boldsymbol{z}$.

**Proof.** Replace each $C_t(\boldsymbol{u}_t)$ by its $\mathrm{CNF}_{\mathrm{C}}(\mathcal{S})$ structural expression $\varphi_t(\boldsymbol{u}_t, \boldsymbol{y}_t)$ with pairwise disjoint fresh variables $\boldsymbol{y}_t$, giving $\Phi(\boldsymbol{x}, \boldsymbol{z}, \boldsymbol{y})$. Condition (1) is immediate. For (2), given $\boldsymbol{a}$, the fiber $\{(\boldsymbol{c}, \boldsymbol{w}) : (\boldsymbol{a}, \boldsymbol{c}, \boldsymbol{w}) \in [\Phi]\}$ is connected because for any two $(\boldsymbol{c}, \boldsymbol{w}), (\boldsymbol{c}', \boldsymbol{w}')$ in it, connect $\boldsymbol{c}$ to $\boldsymbol{c}'$ in the connected $\boldsymbol{z}$-fiber of $\chi$ over $\boldsymbol{a}$, lifting each edge via condition (3) of the $\varphi_t$ (if $\boldsymbol{u}_t$ does not flip, keep any witness from condition (1)) and moving within the product of connected $\boldsymbol{y}_t$-fibers at each vertex. For (3), given an edge $\{\boldsymbol{a}, \boldsymbol{b}\}$ of $\exists \boldsymbol{z}\, \chi$, pick $\boldsymbol{c}$ with $(\boldsymbol{a}, \boldsymbol{c}), (\boldsymbol{b}, \boldsymbol{c}) \in [\chi]$, and for each $t$ pick $\boldsymbol{w}_t$ witnessing both $(\boldsymbol{a}, \boldsymbol{c})|_{\boldsymbol{u}_t}$ and $(\boldsymbol{b}, \boldsymbol{c})|_{\boldsymbol{u}_t}$ in $\varphi_t$; then $(\boldsymbol{c}, \boldsymbol{w})$ witnesses $\{\boldsymbol{a}, \boldsymbol{b}\}$ in $\Phi$. (When $R(\boldsymbol{\sigma})$ is absent, the same proof applies.) $\square$

**Lemma 4 (Non-safely-tight sets structurally express all 2-clauses and $M$).**
If $\mathcal{S}$ is not safely tight, then every $1$-clause, every $2$-clause, and every literal-signed version of $M(x_1, x_2, x_3) = (x_1 \vee x_2 \vee x_3) \wedge (\bar{x}_1 \vee \bar{x}_3)$ is structurally expressible from $\mathcal{S}$.

**Proof.** Pick $R_1, R_2, R_3 \in \mathcal{S}$ such that $R_1$ is not safely componentwise bijunctive, $R_2$ is not safely OR-free, and $R_3$ is not safely NAND-free.
1. *All $1$- and $2$-clauses:* By variable identification and constant substitution in $R_2$, we obtain $\mathrm{OR} = \{01, 10, 11\}$ as a single constraint of $\mathcal{S}$ (no auxiliary variables, trivially structural). Substituting $0$ for one argument yields $(x)$. Similarly, $R_3$ yields $(\bar{x}_1 \vee \bar{x}_2)$ and $(\bar{x})$ as single constraints of $\mathcal{S}$. Finally, $(x_1 \vee \bar{x}_2) \equiv \exists y\, (x_1 \vee y) \wedge (\bar{y} \vee \bar{x}_2)$ is a structural expression (verified exhaustively in `verify.py`: fibers over $00, 11, 10$ are $\{1\}, \{0\}, \{0,1\}$, and edges $00$–$10$, $10$–$11$ have witnesses $y=1$, $y=0$ respectively).
2. *A relation with expanding distance (Step 1 of `lem:l34`):* By variable identification in $R_1$, obtain a relation $R$ (arity $n$) that is not componentwise bijunctive, realized by a single constraint $R(\boldsymbol{\sigma})$ of $\mathcal{S}$. Define graph distance $d_R(\boldsymbol{a}, \boldsymbol{b})$ in $G(R)$ (for same-component pairs). We say the distance between $\boldsymbol{a}, \boldsymbol{b} \in R$ *expands* if they lie in the same component of $G(R)$ and $d_R(\boldsymbol{a}, \boldsymbol{b}) > |\boldsymbol{a} - \boldsymbol{b}|$.
   - If some pair in $R$ expands, set $Q := R$.
   - Otherwise, $d_R(\boldsymbol{a}, \boldsymbol{b}) = |\boldsymbol{a} - \boldsymbol{b}|$ for all same-component pairs in $R$. Since $R$ is not componentwise bijunctive, by `arXiv:1312.4524v6` Lemma `lem:cl` some connected component $C$ of $G(R)$ is not closed under $\mathrm{Maj}$. Choose $\boldsymbol{a}, \boldsymbol{b}, \boldsymbol{c} \in C$ with $\mathrm{Maj}(\boldsymbol{a}, \boldsymbol{b}, \boldsymbol{c}) \notin C$ minimizing $d_R(\boldsymbol{a}, \boldsymbol{b}) + d_R(\boldsymbol{b}, \boldsymbol{c}) + d_R(\boldsymbol{c}, \boldsymbol{a})$. Let $U = \{i : a_i \neq b_i\}$, $V = \{i : b_i \neq c_i\}$, $W = \{i : c_i \neq a_i\}$. Then:
     - Each $i \in U \cup V \cup W$ lies in exactly two of $U, V, W$ (among three Boolean values not all equal, one differs from the other two).
     - Each of $U \cap V$, $V \cap W$, $W \cap U$ is nonempty: if $U \cap W = \emptyset$, then for every $i \in U$ we have $a_i = c_i$ (so $\mathrm{Maj}(a_i,b_i,c_i) = a_i$) and for every $i \notin U$ we have $a_i = b_i$ (so $\mathrm{Maj}(a_i,b_i,c_i) = a_i$), giving $\mathrm{Maj}(\boldsymbol{a},\boldsymbol{b},\boldsymbol{c}) = \boldsymbol{a} \in C$, a contradiction; symmetrically $U \cap V \neq \emptyset$ and $V \cap W \neq \emptyset$.
     - For every $i \in U \cap W$, $\boldsymbol{a}' := \boldsymbol{a} \oplus e_i \notin R$: otherwise $\boldsymbol{a}' \in C$ (adjacent to $\boldsymbol{a}$), $\mathrm{Maj}(\boldsymbol{a}', \boldsymbol{b}, \boldsymbol{c}) = \mathrm{Maj}(\boldsymbol{a}, \boldsymbol{b}, \boldsymbol{c}) \notin C$ (since $b_i = c_i = \bar{a}_i$), and $d_R(\boldsymbol{a}', \boldsymbol{b}) = |\boldsymbol{a}-\boldsymbol{b}| - 1$, $d_R(\boldsymbol{a}', \boldsymbol{c}) = |\boldsymbol{a}-\boldsymbol{c}| - 1$, contradicting minimality.
     - For each $(i, j) \in (U \cap W) \times (U \cap V)$ (note $i \neq j$, $a_i = \bar{c}_i = \bar{b}_i$, $a_j = c_j = \bar{b}_j$), let $C_{ij}$ be the distinct-variable $2$-clause forbidding $(x_i, x_j) = (a_i, \bar{a}_j)$ (allowing $(a_i, a_j), (\bar{a}_i, a_j), (\bar{a}_i, \bar{a}_j)$). Set $Q := R \wedge \bigwedge_{(i,j) \in (U \cap W) \times (U \cap V)} C_{ij}$.
     - Any shortest path $\boldsymbol{a} \to \boldsymbol{c}$ in $G(R)$ flips only coordinates in $W$ (leaving $U \cap V$ fixed at $\boldsymbol{a}|_{U \cap V}$), so every vertex has $(x_i, x_j) \in \{(a_i, a_j), (\bar{a}_i, a_j)\}$ and lies in $Q$. Any shortest path $\boldsymbol{c} \to \boldsymbol{b}$ in $G(R)$ flips only coordinates in $V$ (leaving $U \cap W$ fixed at $\boldsymbol{c}|_{U \cap W} = \bar{\boldsymbol{a}}|_{U \cap W}$), so every vertex has $(x_i, x_j) \in \{(\bar{a}_i, a_j), (\bar{a}_i, \bar{a}_j)\}$ and lies in $Q$. Thus $\boldsymbol{a}, \boldsymbol{b}$ lie in the same component of $G(Q)$.
     - Any path in $Q \subseteq R$ of length $|\boldsymbol{a} - \boldsymbol{b}|$ from $\boldsymbol{a}$ to $\boldsymbol{b}$ flips only coordinates in $U = (U \cap W) \cup (U \cap V)$; its first step $\boldsymbol{a} \oplus e_k$ cannot lie in $Q$ (if $k \in U \cap W$, $\boldsymbol{a} \oplus e_k \notin R$; if $k \in U \cap V$, pick any $i \in U \cap W$ and observe $C_{ik}$ is violated). Hence $d_Q(\boldsymbol{a}, \boldsymbol{b}) > |\boldsymbol{a} - \boldsymbol{b}|$.
3. *Isolating an induced path of length $r+2$ with endpoints at Hamming distance $r \ge 2$ (Step 2 of `lem:l34`):* Among all same-component pairs in $Q$ whose distance expands, choose $\boldsymbol{a}, \boldsymbol{b}$ minimizing $L := d_Q(\boldsymbol{a}, \boldsymbol{b})$. Set $U := \{i : a_i \neq b_i\}$ and $r := |U|$. Since $L > r$, we have $r \ge 2$ ($r=0$ gives $\boldsymbol{a}=\boldsymbol{b}$; $r=1$ gives $d_Q(\boldsymbol{a},\boldsymbol{b}) = 1 = r$). Fix a shortest path $\boldsymbol{a} = p_0, p_1, \dots, p_L = \boldsymbol{b}$ in $G(Q)$.
   - Each $j \in U$ flips once along the path: it must flip an odd number of times; if it flips at least thrice, let $\boldsymbol{b}'$ be the vertex right after the second flip of $j$. Then the subpath $\boldsymbol{a} \rightsquigarrow \boldsymbol{b}'$ has length $d_Q(\boldsymbol{a}, \boldsymbol{b}') < L$ and flips $j$ twice (while $a_j = b'_j$), so $d_Q(\boldsymbol{a}, \boldsymbol{b}') \ge |\boldsymbol{a} - \boldsymbol{b}'| + 2 > |\boldsymbol{a} - \boldsymbol{b}'|$, contradicting minimality of $L$.
   - Since $L > r$, at least one index $i \notin U$ flips along the path (an even number of times, $\ge 2$). If the first vertex $\boldsymbol{b}'$ reached after the second flip of the first index $i \notin U$ to flip twice is not $\boldsymbol{b}$, then $d_Q(\boldsymbol{a}, \boldsymbol{b}') < L$ and $d_Q(\boldsymbol{a}, \boldsymbol{b}') \ge |\boldsymbol{a} - \boldsymbol{b}'| + 2 > |\boldsymbol{a} - \boldsymbol{b}'|$, contradiction. Thus $\boldsymbol{b}' = \boldsymbol{b}$, meaning exactly one $i \notin U$ flips (twice), and its second flip is the last step of the path. Symmetrically, its first flip is the first step of the path.
   - Permute coordinates so $U = \{1,\dots,r\}$ flips in order $1, 2, \dots, r$ and $i = r+1$ flips first and last. Write the path as $\boldsymbol{a} \to \boldsymbol{u}^0 \to \boldsymbol{u}^1 \to \cdots \to \boldsymbol{u}^r \to \boldsymbol{b}$, with $L = r + 2$.
   - For every $1 \le j \le r - 1$, $\boldsymbol{c} := \boldsymbol{u}^j \oplus e_{r+1} \notin Q$: otherwise $\boldsymbol{c}$ lies in the same component of $Q$ (adjacent to $\boldsymbol{u}^j$), satisfies $d_Q(\boldsymbol{a}, \boldsymbol{c}) \le d_Q(\boldsymbol{a}, \boldsymbol{u}^j) + 1 = j + 2 \le r + 1 < L$ and $d_Q(\boldsymbol{c}, \boldsymbol{b}) \le (r - j + 1) + 1 = r - j + 2 \le r + 1 < L$, so by minimality of $L$ we get $d_Q(\boldsymbol{a}, \boldsymbol{c}) = |\boldsymbol{a} - \boldsymbol{c}| = j$ and $d_Q(\boldsymbol{c}, \boldsymbol{b}) = |\boldsymbol{c} - \boldsymbol{b}| = r - j$, giving $d_Q(\boldsymbol{a}, \boldsymbol{b}) \le r < L$, contradiction.
   - Now substitute $x_t = a_t$ for all $t \ge r+2$ into $Q$ (in the single constraint $R(\boldsymbol{\sigma})$ this is direct constant substitution; any $2$-clause $C_{ij}$ from Step 1 containing a fixed variable either becomes tautologous and is dropped, or becomes a unary clause represented directly as a single constraint of $\mathcal{S}$ with no auxiliary variables). Also conjoin for every $1 \le p < q \le r$ the distinct-variable $2$-clause $D_{pq}$ forbidding $(x_p, x_q) = (a_p, \bar{a}_q)$. Call the resulting relation $T(x_1,\dots,x_{r+1})$.
   - Every vertex on $\{\boldsymbol{a}, \boldsymbol{u}^0, \dots, \boldsymbol{u}^r, \boldsymbol{b}\}$ (restricted to coordinates $1,\dots,r+1$) satisfies $T$. Conversely, any $\boldsymbol{c} \in T$ satisfies $D_{pq}$ for all $p < q$, so $(c_1,\dots,c_r) = (\bar{a}_1,\dots,\bar{a}_j, a_{j+1},\dots,a_r)$ for some $0 \le j \le r$. If $c_{r+1} = \bar{a}_{r+1}$, then $\boldsymbol{c} = \boldsymbol{u}^j$; if $c_{r+1} = a_{r+1}$, then $\boldsymbol{c} = \boldsymbol{u}^j \oplus e_{r+1}$, which lies in $Q$ iff $j \in \{0, r\}$ (giving $\boldsymbol{a}$ and $\boldsymbol{b}$). Thus $T = \{\boldsymbol{a}, \boldsymbol{u}^0, \dots, \boldsymbol{u}^r, \boldsymbol{b}\}$ (projected to $1,\dots,r+1$).
4. *Structurally expressing one signed version of $M$ (Step 3 of `lem:l34`):* Define
   $$P(x_1, x_{r+1}, x_2) := \exists x_3 \dots x_r\, T(x_1,\dots,x_{r+1}).$$
   (When $r = 2$, no variables are quantified out.) The five tuples of $P$ and their exact $(x_3,\dots,x_r)$-fibers are:
   - $(a_1, a_{r+1}, a_2)$: $\{a_3\dots a_r\}$;
   - $(a_1, \bar{a}_{r+1}, a_2)$: $\{a_3\dots a_r\}$;
   - $(\bar{a}_1, \bar{a}_{r+1}, a_2)$: $\{a_3\dots a_r\}$;
   - $(\bar{a}_1, \bar{a}_{r+1}, \bar{a}_2)$: $\{a_3\dots a_r,\ \bar{a}_3 a_4\dots a_r,\ \dots,\ \bar{a}_3\dots \bar{a}_r\}$ (a path, hence connected);
   - $(\bar{a}_1, a_{r+1}, \bar{a}_2)$: $\{\bar{a}_3\dots \bar{a}_r\}$.
   Every consecutive pair shares a witness ($a_3\dots a_r$ for the first three edges, $\bar{a}_3\dots \bar{a}_r$ for the fourth), and there are no other edges in $G(P)$ (the endpoints $(a_1, a_{r+1}, a_2)$ and $(\bar{a}_1, a_{r+1}, \bar{a}_2)$ have Hamming distance $2$). Setting $l_1 = x_1$ if $a_1=1$ else $\bar{x}_1$, $l_2 = x_{r+1}$ if $a_{r+1}=0$ else $\bar{x}_{r+1}$, and $l_3 = x_2$ if $a_2=0$ else $\bar{x}_2$, we have $P(x_1, x_{r+1}, x_2) = M(l_1, l_2, l_3)$ (the five tuples are $100, 110, 010, 011, 001$ in $(l_1, l_2, l_3)$). By Lemma 3, $M(l_1, l_2, l_3)$ is structurally expressible from $\mathcal{S}$.
5. *Structurally expressing all signed versions of $M$:* Since $M(l_1, l_2, l_3) = M(l_3, l_2, l_1)$, it suffices to flip the first and second arguments using a fresh variable $y$:
   - To negate $l_1$, let $\lambda = \bar{y}$ if $l_1 = \bar{x}_1$ else $y$; then
     $$M(\bar{l}_1, l_2, l_3) \equiv \exists y\, (\bar{l}_1 \vee \bar{\lambda}) \wedge (l_1 \vee \bar{l}_3) \wedge M(\lambda, l_2, l_3).$$
   - To negate $l_2$, let $\lambda = \bar{y}$ if $l_2 = \bar{x}_2$ else $y$; then
     $$M(l_1, \bar{l}_2, l_3) \equiv \exists y\, (\bar{\lambda} \vee \bar{l}_2) \wedge M(l_1, \lambda, l_3).$$
   Both formulas use pairwise distinct variables in every conjunct and satisfy all three conditions of structural expressibility (verified exhaustively in `verify.py` for all $8$ sign patterns; see also `arXiv:1510.06700v1`, lines 1491–1511). By Lemma 3, every signed version of $M$ is structurally expressible from $\mathcal{S}$. $\square$

**Completion of Case 1.** Consider the $\mathrm{CNF}$-formula (no constants, no repeated variables in any clause):
$$\psi(u, v, w, x, y, z) := M(u, \bar{v}, \bar{w}) \wedge M(x, \bar{y}, \bar{z}) \wedge (y \vee \bar{w}) \wedge (v \vee \bar{z}).$$
Recall $M(u, \bar{v}, \bar{w}) = (u \vee \bar{v} \vee \bar{w}) \wedge (\bar{u} \vee w)$, so $\psi$ is identical as a Boolean function to Schwerdtfeger's formula $T(u,v,w,x,y,z)$ (`arXiv:1312.4524v6`, line 1658). As verified exactly by `verify.py`:
- $|[\psi]| = 11$ and $G(\psi)$ is **disconnected** ($111111$ is an isolated vertex: flipping $w$ breaks $\bar{u}\vee w$, flipping $z$ breaks $\bar{x}\vee z$, flipping $v$ breaks $v\vee\bar{z}$, flipping $y$ breaks $y\vee\bar{w}$, flipping $u$ breaks $u\vee\bar{v}\vee\bar{w}$, and flipping $x$ breaks $x\vee\bar{y}\vee\bar{z}$, while $000000 \in [\psi]$).
- Projections to each of the four conjunct variable sets $\{u,v,w\}$, $\{x,y,z\}$, $\{y,w\}$, $\{v,z\}$ have sizes $5, 5, 3, 3$ respectively and are **all connected**.

By Lemmas 2 and 4, $\mathcal{S}$ is not CPS. $\square$

---

### Case 2: $\mathcal{S}$ is safely OR-free, and some $R \in \mathcal{S}$ is not safely componentwise IHSB$-$

We define five explicit $3$-ary Boolean relations (bit order $(x_1, x_2, x_3)$):
$$\begin{aligned}
B_1 &= \{000, 001, 010, 101, 110\}, \\
B_2 &= \{000, 001, 010, 101, 111\} \quad (\text{i.e. } (x_1 \vee \bar{x}_2 \vee \bar{x}_3) \wedge (\bar{x}_1 \vee x_3)), \\
B_3 &= \{000, 001, 010, 011, 100, 111\} \quad (\text{i.e. } x_1 \to (x_2 = x_3)), \\
B_4 &= \{000, 001, 010, 011, 101, 110\} \quad (\text{i.e. } x_1 \to (x_2 \neq x_3)), \\
B_5 &= \{000, 001, 010, 011, 100, 101, 111\} \quad (\text{i.e. } x_3 \vee \bar{x}_1 \vee \bar{x}_2).
\end{aligned}$$

**Lemma 5 (None of $B_1,\dots,B_5$ is CPS).**
For every $i \in \{1,2,3,4,5\}$, $\{B_i\}$ is not CPS.

**Proof.**
- For $i \in \{1, 3, 4\}$, take the $2$-constraint, $4$-variable formula $F_i(x_0, x_1, x_2, x_3) := B_i(x_0, x_1, x_2) \wedge B_i(x_1, x_0, x_3)$. Let $c = 1$ if $i = 3$ and $c = 0$ if $i \in \{1, 4\}$. In all three cases, $11c \in B_i$, $11(1-c) \notin B_i$, $10c \notin B_i$, $10(1-c) \in B_i$, $01c \in B_i$, and $000 \in B_i$. Hence $(1,1,c,c)$ is an isolated solution of $F_i$ (flipping $x_0$ violates $B_i(x_1,x_0,x_3) = 10c$; flipping $x_1$ violates $B_i(x_0,x_1,x_2) = 10c$; flipping $x_2$ or $x_3$ gives $11(1-c)$), while $(0,0,0,0) \in [F_i]$ is distinct, so $G(F_i)$ is disconnected. Yet the projection to $\{x_0, x_1, x_2\}$ contains $(1,1,c)$ adjacent to $(0,1,c)$ (witnessed by $x_3 = 1-c$) and connects to $(0,0,0)$ via $(0,1,0)$ or $(0,0,1)$ (exact full check for all $i \in \{1,3,4\}$ passes in `verify.py`); by symmetry the projection to $\{x_1, x_0, x_3\}$ is also connected.
- For $i = 2$, $B_2$ is Schwerdtfeger's relation $M = (x_1 \vee \bar{x}_2 \vee \bar{x}_3) \wedge (\bar{x}_1 \vee x_3)$, and $T(u,v,w,x,y,z) = B_2(u,v,w) \wedge B_2(x,y,z) \wedge B_2(w,w,y) \wedge B_2(z,z,v)$ is disconnected ($11$ solutions) while all four constraint projections are connected (`verify.py`; `arXiv:1312.4524v6` lines 1656–1668).
- For $i = 5$, note $B_5(x, x, z) = (z \vee \bar{x})$ and $B_5(y, z, x) = (x \vee \bar{y} \vee \bar{z})$, so $B_2(x, y, z) \equiv B_5(y, z, x) \wedge B_5(x, x, z)$ (exact check in `verify.py`). Replacing each $B_2$-constraint in $T$ by these two $B_5$-constraints yields a $\mathrm{CNF}_{\mathrm{C}}(\{B_5\})$-formula with the same disconnected solution graph, and every constraint's variable set is a subset of one of the four variable sets of $T$, so by Observation 2 every constraint projection is connected. $\square$

**Lemma 6 (Forbidden-minor characterization of safely componentwise IHSB$-$ inside safely OR-free).**
Every safely OR-free relation $R \subseteq \{0,1\}^n$ ($n \ge 1$) that is not safely componentwise IHSB$-$ has a $3$-ary minor coordinate-permutation equivalent to one of $B_1, B_2, B_3, B_4, B_5$.

**Proof.** Note first that every minor of a safely OR-free relation is safely OR-free, and being componentwise IHSB$-$ is equivalent to every connected component being closed under $f(a,b,c) = a \wedge (b \vee c)$ (`arXiv:1312.4524v6`, Lemma `lem:cl`). We proceed by strong induction on $n$.

- **Base cases $n = 1, 2$:** Every subset of $\{0,1\}$ is IHSB$-$. Every OR-free subset of $\{0,1\}^2$ is either $\emptyset$, a singleton, a pair (either an edge — closed under $f$ — or $\{01,10\}/\{00,11\}$ — two singleton components), or $\{00,01,10\}$ (NAND, closed under $f$). All are safely componentwise IHSB$-$ (since identifying the two variables gives a $1$-ary relation). Verified exhaustively in `verify.py`.
- **Base case $n = 3$:** Exhaustive inspection of all $2^8 = 256$ subsets of $\{0,1\}^3$ (performed by `verify.py`) confirms that every safely OR-free $3$-ary relation that is not safely componentwise IHSB$-$ is permutation-equivalent to one of $B_1, B_2, B_3, B_4, B_5$.
- **Inductive step ($n \ge 4$):** Assume the lemma holds for all arities $< n$, and let $R \subseteq \{0,1\}^n$ be safely OR-free and not safely componentwise IHSB$-$. If any proper minor of $R$ (arity $< n$) is not safely componentwise IHSB$-$, then by the induction hypothesis that minor — and hence $R$ — has a minor permutation-equivalent to some $B_i$, and we are done.

  Therefore, assume **every proper minor of $R$ is safely componentwise IHSB$-$**. In particular, $R$ itself cannot be componentwise IHSB$-$, so some connected component $C$ of $G(R)$ is not closed under $f(a,b,c) = a \wedge (b \vee c)$.

  **Claim A (Unique minimum & monotone descent).** $C$ has a unique minimum element $\mathbf{m}_C \in C$ (with $\mathbf{m}_C \le u$ for all $u \in C$), and every $u \in C$ has a monotonically decreasing path in $G(C)$ from $u$ to $\mathbf{m}_C$.
  *Proof of Claim A.* For any $u, v \in C$, choose a path $u = p_0, p_1, \dots, p_k = v$ in $G(C)$ minimizing $\sum_{t=0}^k |p_t|$. Suppose there is an index $1 \le t \le k-1$ with $|p_{t-1}| = |p_{t+1}| = |p_t| - 1$. Then $p_{t-1} = p_t \setminus \{i\}$ and $p_{t+1} = p_t \setminus \{j\}$ for distinct $i, j \in [n]$ (if $i = j$, deleting $p_t, p_{t+1}$ strictly reduces the sum). Fixing all coordinates outside $\{i, j\}$ to $p_t$, the tuples $p_{t-1}, p_{t+1}, p_t$ yield $\{01, 10, 11\}$ on $(i, j)$. Since $R$ is OR-free, $p_t \setminus \{i, j\} \in R$, and since it is adjacent to $p_{t-1} \in C$, it lies in $C$. Replacing $p_t$ by $p_t \setminus \{i, j\}$ strictly reduces $\sum |p_t|$, a contradiction. Hence the path consists of a strictly decreasing segment from $u$ to some $w \in C$ followed by a strictly increasing segment from $w$ to $v$, so $w \le u$ and $w \le v$. Applying this to two minimal elements of $C$ proves uniqueness of $\mathbf{m}_C$; applying it to $u$ and $v = \mathbf{m}_C$ gives a monotonically decreasing path from $u$ to $\mathbf{m}_C$ (as the increasing segment from $w \le \mathbf{m}_C$ has length $0$, so $w = \mathbf{m}_C$). $\blacksquare$

  **Claim B ($\mathbf{m}_C = \mathbf{0}$ and every proper $0$-slice of $C$ is IHSB$-$).**
  *Proof of Claim B.* If $(\mathbf{m}_C)_i = 1$ for some $i \in [n]$, then every $u \in C$ satisfies $u_i = 1$, so deleting coordinate $i$ turns $C$ into a connected component of the $(n-1)$-ary minor $R|_{x_i=1}$ (still not closed under $f$), contradicting our assumption on proper minors. Thus $\mathbf{m}_C = \mathbf{0} \in C$.
  Now fix any $i \in [n]$ and consider $C_i^0 := \{u \in C : u_i = 0\}$. Every $u \in C_i^0$ has a monotonically decreasing path in $G(C)$ to $\mathbf{0}$ (Claim A), which keeps coordinate $i$ equal to $0$ and therefore stays in $C_i^0$. Hence $C_i^0$ (with coordinate $i$ deleted) is a single connected component of the $(n-1)$-ary minor $R|_{x_i=0}$, so by our assumption on proper minors, $C_i^0$ is IHSB$-$ (closed under $f$, and in particular Horn, closed under $\wedge$). $\blacksquare$

  **Subcase 2.1: $C$ is not Horn.**
  Choose $(u, v) \in C^2$ with $u \wedge v \notin C$ minimizing $|u| + |v|$. Define the disjoint sets
  $$X := \mathrm{supp}(u) \cap \mathrm{supp}(v), \qquad Y := \mathrm{supp}(u) \setminus \mathrm{supp}(v), \qquad Z := \mathrm{supp}(v) \setminus \mathrm{supp}(u).$$
  - If some $i \notin X \cup Y \cup Z$, then $u, v \in C_i^0$; since $C_i^0$ is Horn (Claim B), $u \wedge v \in C_i^0 \subseteq C$, contradiction. Thus $X \cup Y \cup Z = [n]$.
  - Clearly $Y \neq \emptyset$ (else $u \wedge v = u \in C$), $Z \neq \emptyset$ (else $u \wedge v = v \in C$), and $X \neq \emptyset$ (else $u \wedge v = \mathbf{0} \in C$).
  - Since $u \neq \mathbf{0}$, Claim A gives a downward neighbor $u' = u \setminus \{k\} \in C$ for some $k \in \mathrm{supp}(u)$. By minimality of $|u| + |v|$, $u' \wedge v \in C$. Since $u \wedge v \notin C$, we must have $u' \wedge v \neq u \wedge v$, so $k \in X$ and $w_1 := u' \wedge v = (u \wedge v) \setminus \{k\} \in C$.
  - **Crucial observation:** $w_1 \in C$ and $u \wedge v$ differ in only the single coordinate $k$. Since $u \wedge v \notin C$, we have **$u \wedge v \notin R$**.
  - Symmetrically, $v$ has a downward neighbor $v' = v \setminus \{\ell\} \in C$ for some $\ell \in X$, and $w_2 := u \wedge v' = (u \wedge v) \setminus \{\ell\} \in C$.

  *If $k = \ell$:* Obtain a $3$-ary minor $R_3(x, y, z)$ from $R$ by fixing every coordinate in $X \setminus \{k\}$ to $1$, setting $x = x_k$, identifying all coordinates in $Y$ into $y$, and identifying all coordinates in $Z$ into $z$. The tuples $w_1, u', v', u, v \in C$ yield $000, 010, 001, 110, 101 \in R_3$. The unique preimage of $100$ in $\{0,1\}^n$ is $u \wedge v \notin R$, so $100 \notin R_3$. Since $R_3$ is OR-free, $111 \notin R_3$ (otherwise fixing $x = 1$ yields $\mathrm{OR} = \{01, 10, 11\}$ on $(y, z)$). Hence $R_3$ is either $B_1$ (if $011 \notin R_3$) or $B_4$ (if $011 \in R_3$).

  *If $k \neq \ell$:* Since $|u'| + |v'| = |u| + |v| - 2 < |u| + |v|$, minimality gives $w_{12} := u' \wedge v' = (u \wedge v) \setminus \{k, \ell\} \in C$. Obtain a $4$-ary minor $R_4(x_1, x_2, y, z)$ from $R$ by fixing every coordinate in $X \setminus \{k, \ell\}$ to $1$, setting $x_1 = x_k$, $x_2 = x_\ell$, identifying $Y$ into $y$, and identifying $Z$ into $z$. Then $w_{12}, w_1, w_2, u', v', u, v \in C$ yield
  $$0000,\ 0100,\ 1000,\ 0110,\ 1001,\ 1110,\ 1101 \in R_4,$$
  and the unique preimage of $1100$ is $u \wedge v \notin R$, so $1100 \notin R_4$. Also $R_4$ is safely OR-free, so $1111 \notin R_4$ (fixing $x_1 = x_2 = 1$ would give $\mathrm{OR}(y, z)$). Now check three tiny cases:
  - If $1010 \in R_4$, then the $3$-ary minor $R_4|_{x_1=1}$ (order $(x_2, y, z)$) contains $000, 001, 010, 101, 110$ and omits $100, 111$; thus it is $B_1$ (if $1011 \notin R_4$) or $B_4$ (if $1011 \in R_4$).
  - If $0101 \in R_4$, then symmetrically $R_4|_{x_2=1}$ (order $(x_1, z, y)$) is $B_1$ or $B_4$.
  - Otherwise $1010 \notin R_4$ and $0101 \notin R_4$. Consider the $3$-ary minor $R_4|_{z=0}$ (order $(x_1, x_2, y)$): it contains $000, 010, 100, 011, 111$ (from $0000, 0100, 1000, 0110, 1110$) and omits $110$ (from $1100$) and $101$ (from $1010$). If $0010 \notin R_4$, then $R_4|_{z=0} = \{000, 010, 100, 011, 111\}$, which becomes $B_2$ under coordinate order $(y, x_1, x_2)$. If $0010 \in R_4$, then $R_4|_{z=0} = \{000, 001, 010, 011, 100, 111\} = B_3$.

  *(Note: we could also conclude for $n > 4$ from $R_4$ being a proper minor that is not componentwise IHSB$-$, since $0000$–$0100$–$0110$–$1110$ and $0000$–$1000$–$1001$–$1101$ put $1110, 1101$ in the same component while $1110 \wedge 1101 = 1100 \notin R_4$; the explicit 3-case check handles $n = 4$ and $n > 4$ simultaneously!)*

  **Subcase 2.2: $C$ is Horn.**
  For any subset $A \subseteq [n]$ such that some tuple of $C$ sets all coordinates in $A$ to $1$, let $\mathrm{cl}_C(A) \in C$ denote the coordinatewise AND of all such tuples in $C$ (the unique minimum element of $C$ with $A \subseteq \mathrm{supp}(\cdot)$).

  Every Horn relation is the solution set of the conjunction of all its *prime implicates* (inclusion-minimal Horn clauses true on all of $C$). Repeatedly delete any clause implied by the remaining ones to obtain an irredundant conjunction $\phi_C$ of prime implicates with $[\phi_C] = C$. Because $C$ is not IHSB$-$, $\phi_C$ contains at least one multi-implication clause
  $$c^* = x \vee \bar{y}_1 \vee \cdots \vee \bar{y}_r \qquad (r \ge 2,\ x, y_1, \dots, y_r \text{ pairwise distinct}).$$
  Write $Y := \{y_1, \dots, y_r\}$. Observe:
  1. *Existence and value of $s := \mathrm{cl}_C(Y)$:* If no tuple in $C$ set all of $Y$ to $1$, then $\bigvee_{i=1}^r \bar{y}_i$ would hold on $C$, contradicting minimality of $c^*$. Hence $s \in C$ exists, and $c^*$ forces $s_x = 1$.
  2. *Existence and values of $t^{(j)} := \mathrm{cl}_C(Y \setminus \{y_j\})$:* For each $j \in [r]$, if no tuple in $C$ set all of $Y \setminus \{y_j\}$ to $1$, then $\bigvee_{i \neq j} \bar{y}_i$ would hold on $C$, contradicting minimality of $c^*$. Hence $t^{(j)} \in C$ exists, with $t^{(j)} \le s$ (since $s$ sets $Y \setminus \{y_j\}$ to $1$). If $t^{(j)}_{y_j} = 1$, then $Y \setminus \{y_j\}$ implies $y_j$ on $C$, so together with $c^*$ it implies $x$ on $C$, meaning $x \vee \bigvee_{i \neq j} \bar{y}_i$ holds on $C$, contradicting minimality of $c^*$. Thus $t^{(j)}_{y_j} = 0$. Similarly, if $t^{(j)}_x = 1$, then $x \vee \bigvee_{i \neq j} \bar{y}_i$ holds on $C$, contradicting minimality of $c^*$. Thus $t^{(j)}_x = 0$.
  3. *$s = \mathbf{1} \in C$:* Since $r \ge 2$, both $t^{(1)}$ and $t^{(2)}$ exist. Consider $d := s \wedge (t^{(1)} \vee t^{(2)})$. Then $d_x = 1 \wedge (0 \vee 0) = 0$, $d_{y_1} = 1 \wedge (0 \vee 1) = 1$, $d_{y_2} = 1 \wedge (1 \vee 0) = 1$, and $d_{y_i} = 1$ for all $i \ge 3$, so $d$ falsifies $c^*$ and hence $d \notin C$. If $s_i = 0$ for some $i \in [n]$, then since $t^{(1)}, t^{(2)} \le s$ we have $s, t^{(1)}, t^{(2)} \in C_i^0$ while $f(s, t^{(1)}, t^{(2)}) = d \notin C_i^0$, contradicting Claim B ($C_i^0$ is IHSB$-$). Therefore $s = \mathbf{1} \in C$. (In particular, $\mathrm{cl}_C(A) \in C$ exists for **every** $A \subseteq [n]$.)
  4. *Choosing $y \in Y$ with $\mathbf{1} \setminus \{y\} \in C$:* Since $C$ is connected and contains both $\mathbf{0}$ and $\mathbf{1}$ (with $n \ge 4$), the vertex $\mathbf{1}$ has at least one neighbor $\mathbf{1} \setminus \{y\} \in C$. Since $\mathrm{cl}_C(Y) = \mathbf{1}$, no tuple in $C \setminus \{\mathbf{1}\}$ can set all of $Y$ to $1$. Hence $y \in Y$! Relabel $Y$ so that $y = y_1$, and set $Z_0 := \{y_2, \dots, y_r\}$ (nonempty since $r \ge 2$).
  5. *Partitioning $[n]$:* Define
     $$\begin{aligned}
     U &:= \mathrm{supp}(\mathrm{cl}_C(\{y\})) \setminus \{y\}, \\
     V &:= \mathrm{supp}(\mathrm{cl}_C(U \cup Z_0)) \setminus (U \cup Z_0), \\
     W &:= [n] \setminus (\{x, y\} \cup Z_0 \cup U \cup V).
     \end{aligned}$$
     We verify that $\{x\}, \{y\}, Z_0, U, V, W$ partition $[n]$:
     - Since $x, y, Z_0$ are pairwise disjoint, we need only verify $U \cap (\{x, y\} \cup Z_0) = \emptyset$ and $V \cap (\{x, y\} \cup Z_0 \cup U) = \emptyset$.
     - For every $j \in \{2,\dots,r\}$, we have $y \in Y \setminus \{y_j\}$, so $\mathrm{cl}_C(\{y\}) \le t^{(j)}$. Since $t^{(j)}_x = 0$ and $t^{(j)}_{y_j} = 0$, we obtain $x \notin U$ and $y_j \notin U$ for all $j \in \{2,\dots,r\}$, i.e. $U \cap (\{x, y\} \cup Z_0) = \emptyset$.
     - By definition $V \cap (U \cup Z_0) = \emptyset$. Since $U \cup Z_0 \subseteq [n] \setminus \{y\}$ and $\mathbf{1} \setminus \{y\} \in C$, we have $p_z := \mathrm{cl}_C(U \cup Z_0) \le \mathbf{1} \setminus \{y\}$, so $(p_z)_y = 0$, hence $y \notin V$.
     - Finally, suppose for contradiction that $x \in V$, i.e. $(p_z)_x = 1$. Let $\psi_C := \phi_C \setminus \{c^*\}$. Since $p_y := \mathrm{cl}_C(\{y\}) \in C$ satisfies $\psi_C$, we have $u_y := \mathrm{cl}_{[\psi_C]}(\{y\}) \le p_y$; since $(p_y)_{Z_0} = \mathbf{0}$, also $(u_y)_{Z_0} = \mathbf{0}$, so $u_y$ satisfies $c^*$ vacuously, hence $u_y \in C$ and $u_y = p_y$. Thus $\psi_C$ entails $\bigwedge_{u \in U} (\bar{y} \vee u)$. Similarly, $u_z := \mathrm{cl}_{[\psi_C]}(U \cup Z_0) \le p_z$ satisfies $(u_z)_y = 0$, so $u_z$ satisfies $c^*$ vacuously, hence $u_z \in C$ and $u_z = p_z$. Thus $(p_z)_x = 1$ means $\psi_C$ entails $x \vee \bigvee_{u \in U} \bar{u} \vee \bigvee_{z \in Z_0} \bar{z}$. Combined with $\bigwedge_{u \in U} (\bar{y} \vee u)$, $\psi_C$ entails $x \vee \bar{y} \vee \bigvee_{z \in Z_0} \bar{z} = c^*$, contradicting irredundancy of $\phi_C$! Hence $x \notin V$.
  6. *Constructing the $3$-ary minor $R_3(x, y, z)$:* Obtain $R_3$ from $R$ by fixing every coordinate in $U$ to $1$, keeping $x$ and $y$, identifying all coordinates in $Z_0 \cup V$ into $z$, and identifying all coordinates in $W$ into $x$ (i.e., $W \cup \{x\}$ is identified into $x$). Check the following tuples of $C$ (note $\mathrm{cl}_C(U) \le p_y$ and $\mathrm{cl}_C(U) \le p_z$, so $\mathrm{cl}_C(U)$ is $1$ on $U$ and $0$ everywhere else):
     - $\mathrm{cl}_C(U) \in C$: $U=1$, $x=y=0$, $Z_0=V=0$, $W=0$ $\implies 000 \in R_3$.
     - $p_y = \mathrm{cl}_C(\{y\}) \in C$: $U=1$, $y=1$, $x=0$, $Z_0=V=0$, $W=0$ $\implies 010 \in R_3$.
     - $p_z = \mathrm{cl}_C(U \cup Z_0) \in C$: $U=1$, $Z_0=V=1$, $x=y=0$, $W=0$ $\implies 001 \in R_3$.
     - $\mathbf{1} \setminus \{y\} \in C$: $U=1$, $Z_0=V=1$, $W=1$, $x=1$, $y=0$ $\implies 101 \in R_3$.
     - $\mathbf{1} \in C$: all $1$ $\implies 111 \in R_3$.
     Now consider the **unique** vector $q \in \{0,1\}^n$ mapping to $011 \in \{0,1\}^3$, namely $U=1$, $Z_0=V=1$, $y=1$, $x=0$, $W=0$. Notice $q$ differs from $p_z \in C$ only in coordinate $y$! Moreover, $q$ sets all of $Y = \{y\} \cup Z_0$ to $1$ and $x$ to $0$, so $q$ falsifies $c^*$ and hence $q \notin C$. Because $q$ is adjacent to $p_z \in C$, we conclude **$q \notin R$**, and hence **$011 \notin R_3$**!
     Finally, since $R_3$ is OR-free and contains $101, 111$ while we may check $100, 110$: if $100 \notin R_3$ and $110 \in R_3$, then fixing $x = 1$ gives $\mathrm{OR} = \{01, 10, 11\}$ on $(y, z)$, impossible. Therefore, among the four subsets of $\{100, 110\}$, only three remain:
     - $\{000, 001, 010, 101, 111\} = B_2$;
     - $\{000, 001, 010, 100, 101, 111\}$, which equals $B_3$ under coordinate order $(y, x, z)$ (missing $101, 110$);
     - $\{000, 001, 010, 100, 101, 110, 111\}$, which equals $B_5$ under coordinate order $(y, z, x)$ (missing $110$).

This completes the induction and proves Lemma 6. $\square$

**Completion of Case 2.** Since $\mathcal{S}$ is safely OR-free and contains some $R \in \mathcal{S}$ that is not safely componentwise IHSB$-$, Lemma 6 gives a minor $R'$ of $R$ permutation-equivalent to some $B_i$ ($i \in \{1,\dots,5\}$). By Lemmas 1 and 5, $\mathcal{S}$ is not CPS. $\square$

---

### Case 3: $\mathcal{S}$ is safely NAND-free, and some $R \in \mathcal{S}$ is not safely componentwise IHSB$+$

Define $\overline{\mathcal{S}} := \{\overline{R} : R \in \mathcal{S}\}$ where $\overline{R} = \{\mathbf{1} \oplus a : a \in R\}$. The bijection $x \mapsto 1 - x$ maps $\mathrm{CNF}_{\mathrm{C}}(\mathcal{S})$-formulas bijectively to $\mathrm{CNF}_{\mathrm{C}}(\overline{\mathcal{S}})$-formulas, preserving hypercube distances, connectivity, and projections (up to flipping all bits), so $\mathcal{S}$ is CPS iff $\overline{\mathcal{S}}$ is CPS. Since $\overline{\mathcal{S}}$ is safely OR-free and contains some $\overline{R}$ not safely componentwise IHSB$-$, Case 2 implies $\overline{\mathcal{S}}$ is not CPS, hence $\mathcal{S}$ is not CPS. $\square$

---

## Verification Status

Exact zero-float verification in `targets/schwerdtfeger-1312.4524-non-schaefer-cps/verify.py` (run via `.venv/bin/python -B -W error -u targets/schwerdtfeger-1312.4524-non-schaefer-cps/verify.py`) independently checks:
1. All subsets of $\{0,1\}^n$ for $n = 1, 2, 3$ (base cases of Lemma 6 and exact classification into $\{B_1, B_2, B_3, B_4, B_5\}$).
2. Explicit non-CPS witnesses for $B_1, B_2, B_3, B_4, B_5$ (Lemma 5).
3. All completions in Subcase 2.1 ($R_3$ and $R_4$) and Subcase 2.2 ($R_3$) of Lemma 6.
4. All structural-expressibility gadgets in Lemma 4 (`(x_1 \vee \bar{x}_2)`, Step 1 $C_{ij}$, Step 3 projection $P$ for $r = 2, 3, 4, 5$ and all sign patterns $\boldsymbol{a} \in \{0,1\}^{r+1}$, both negation gadgets for $M$ across all $8$ sign patterns), the formula $\psi = T_{\mathrm{ni}}$, and an explicit end-to-end expanded non-CPS formula over $\{R_{\mathrm{NAE}}, \mathrm{OR}, \mathrm{NAND}\}$.

### What is not established
- This is a written proof with exact computational checks of all finite base cases and gadgets, **not** peer review and **not** yet formalized in Lean 4 (though it is short, elementary, and well-suited for Lean 4 formalization).
- This settles the *with-constants* constraint-projection separation question (`dcp` of `arXiv:1312.4524v6` §6). The *no-constants* variant (`nc-CPS`, `arXiv:1510.06700v1`, Ch. 2 §1.2) is a different notion and is not addressed here.
