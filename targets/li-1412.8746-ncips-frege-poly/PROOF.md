# Proof: Frege $p$-Simulates Non-Commutative Formula IPS over $\mathbb{F}_2$

## Statement of Results

**Answer:** **YES.** The quasi-polynomial simulation of non-commutative formula IPS (`NCFIPS`) over $\mathbb{F}_2 = \mathrm{GF}(2)$ by propositional Frege in Li–Tzameret–Wang (`arXiv:1412.8746v4`, *CCC 2015*, *SIAM J. Comput.* 2018, `doi:10.1137/16M1107632`) improves to a deterministic **polynomial-time simulation ($p$-simulation)**.

**Theorem 1 (Polynomial-size Frege proofs of non-commutative formula identities over $\mathbb{F}_2$).**
*Let $F(\overline{x})$ be any non-commutative arithmetic formula over $\mathbb{F}_2$ (using gates $+, -$, $\times$ and leaves in $\{0, 1, x_1, \dots, x_n\}$) of size $s$ (total number of gates and leaves; not assumed balanced or homogeneous). If $F$ computes the identically zero polynomial in the free non-commutative polynomial ring $\mathbb{F}_2\langle x_1, \dots, x_n \rangle$, then there is a deterministic $\operatorname{poly}(s)$-time algorithm constructing a Frege proof of $\neg F_{\mathrm{bool}}(\overline{p})$ of size $\operatorname{poly}(s)$.*

(Concretely, in any standard Frege system—all of which are $p$-equivalent by Reckhow 1976—the proof size is at most $O(s^{10})$ using naive left-associated XOR chains, or $O(s^8)$ using balanced XOR trees; see Section 4.)

**Theorem 2 (Frege $p$-simulates `NCFIPS` over $\mathbb{F}_2$).**
*Let $\phi = \kappa_1 \wedge \dots \wedge \kappa_m$ be a CNF over variables $x_1, \dots, x_n$, and let $Q_1^\phi, \dots, Q_m^\phi$ be the clause translations (`def:trn_2`), together with the Boolean axioms $B_i = x_i(1 - x_i)$ ($1 \le i \le n$) and commutator axioms $C_{i,j} = x_i x_j - x_j x_i$ ($1 \le i < j \le n$). Given any `NCFIPS` refutation $\mathfrak{F}$ of size $s$ over $\mathbb{F}_2$, there is a deterministic algorithm running in time $\operatorname{poly}(s, |\phi|)$ that constructs a Frege proof of $\neg \phi$ of size $\operatorname{poly}(s, |\phi|)$ (indeed, $\operatorname{poly}(s) + O(|\phi|^2)$ for any fixed-$k$ CNF such as a 3CNF: the used sub-CNF $\phi'$ has a $\operatorname{poly}(s)$-size Frege proof of $\neg \phi'$, and weakening to $\neg \phi$ adds $O(|\phi|^2)$ — hence $\operatorname{poly}(s)$ whenever $|\phi| \le \operatorname{poly}(s)$).*

**Corollary 3 (Polynomial equivalence).**
*Combining Theorem 2 with Theorem `thm:intro:ncIPS_sim_Frege` of Li–Tzameret–Wang (that `NCFIPS` over $\mathbb{F}_2$ $p$-simulates Frege), propositional Frege and non-commutative formula IPS over $\mathbb{F}_2$ are **polynomially equivalent**.*

---

## Proof Overview

Li–Tzameret–Wang incurred a quasi-polynomial blowup $s^{O(\log s)}$ exclusively when homogenizing a non-commutative formula $F$ (via Raz 2013) so that they could run the Raz–Shpilka (2004/2005) PIT witness argument on a layered homogeneous formula.

We eliminate homogenization, ABPs, and formula balancing in one stroke:
1. Build the **acyclic Thompson graph** $G = (V, E)$ of $F$ in topological order ($m = |V| \le s + 1$, every edge $u \to v$ satisfies $u < v$, edge labels in $\{1, x_1, \dots, x_n\}$). Every vertex $v \in V$ corresponds to an explicit **suffix formula** $F_v$ of leaf-count at most $L(F)$ and size at most $|F|$.
2. Eliminate $\varepsilon$-edges (label $1$) by multiplying on the left by the upper-triangular matrix $U = (I - M_0)^{-1}$ over $\mathbb{F}_2$, obtaining $\mathbf{F} = c + \sum_{j=1}^n x_j N_j \mathbf{F}$ where every $N_j = U M_j$ is **strictly upper triangular**.
3. Compute the exact left annihilator $K = \{\mathbf{u} \in \mathbb{F}_2^m : \mathbf{u}^T \mathbf{F} \equiv 0 \text{ in } \mathbb{F}_2\langle \overline{x}\rangle\}$ in deterministic polynomial time as $K = W^\perp$, where $W = \operatorname{span}\{N_{j_1}\cdots N_{j_\ell} c : \ell \ge 0\}$.
4. Put a basis of $K$ in **row echelon form** $\Lambda \in \mathbb{F}_2^{r \times m}$ with strictly increasing pivots $1 = p_1 < p_2 < \dots < p_r \le m$. Because every $N_j$ is strictly upper triangular and $K$ is right-$N_j$-invariant, $\Lambda c = 0$ and $\Lambda N_j = T_j \Lambda$ where **every $T_j \in \mathbb{F}_2^{r \times r}$ is strictly upper triangular**.
5. Define the Boolean formulas $H_k := \bigoplus_{u=1}^m \Lambda_{k, u} (F_u)_{\mathrm{bool}}$ ($k = 1, \dots, r$; each of size $O(s^2)$). Frege proves $H_k \leftrightarrow \bigoplus_{j=1}^n \bigoplus_{\ell = k+1}^r (T_j)_{k, \ell} (p_j \land H_\ell)$ in $\operatorname{poly}(s)$ size, then derives $\neg H_r, \neg H_{r-1}, \dots, \neg H_1$ by **downward induction** (no cycles, no formal power series needed!), and finally derives $\neg F_1 \equiv \neg F_{\mathrm{bool}}(\overline{p})$ from $e_1^T \in K = \operatorname{rowspan}(\Lambda)$.

Why does this NOT imply `ABP` identity testing in `poly`-size Frege? Because for a general ABP, the suffix polynomial from vertex $v$ to the sink is a sub-ABP (not known to have a polynomial-size formula). For a **formula** $F$, every suffix $F_v$ is literally a product of disjoint subformulas of $F$ of total size $\le |F|$.

---

## Detailed Proof of Theorem 1

### Preprocessing
Replace every subtraction gate $A - B$ with $A + B$ (valid over $\mathbb{F}_2$, since $-1 = 1$), and replace any constant field element mod 2 by $0$ or $1$. Let $X = \{x_j : x_j \text{ appears in } F\}$, relabeled as $x_1, \dots, x_{n'}$ with $n' \le L(F) \le s$ (where $L(F)$ is the number of leaves of $F$; since $F$ is a binary formula tree, $s = |F| = 2 L(F) - 1$). Note that $F_{\mathrm{bool}}(\overline{p})$ turns $+, \times, 0, 1, x_j$ into $\oplus, \land, \bot, \top, p_j$ respectively, with the same tree structure.

(If $n' = 0$, $F$ is constant and $\operatorname{pol}(F) = 0$ evaluates to $0$; bottom-up constant simplification in Frege derives $\neg F_{\mathrm{bool}}$ in $O(s)$ size. Thus assume $n' \ge 1$, and write $n$ for $n'$.)

### Step 1: Acyclic Thompson Graph and Suffix Formulas
We recursively construct a directed acyclic multigraph $G(F) = (V, E)$ with distinct source $v_{\mathrm{src}}$ and sink $v_{\mathrm{snk}}$, edge labels $\ell(e) \in \{1, x_1, \dots, x_n\}$, a linear ordering of $V = \{1, \dots, m\}$ with $1 = v_{\mathrm{src}}$, $m = v_{\mathrm{snk}}$, and $u < v$ for every edge $e = (u, v) \in E$, and an arithmetic formula $F_v$ (representing the suffix polynomial from $v$ to $m$) for each $v \in V$.

Define `mul1(A, B)` as $A$ if $B = 1$, $B$ if $A = 1$, and $A \times B$ otherwise. Initialize fresh vertices $v_{\mathrm{src}}, v_{\mathrm{snk}}$ with $F_{v_{\mathrm{snk}}} := 1$ and call `build(F, v_src, v_snk, 1, true)`, which returns the ordered list of newly created internal vertices between $v_{\mathrm{src}}$ and $v_{\mathrm{snk}}$:
- At entry to `build(G, s, t, S, is_fresh_s)`: if `is_fresh_s` is true, set $F_s := \mathrm{mul1}(G, S)$.
- If $G = 0$: add no edges; return $[]$.
- If $G = 1$: add edge $(s, t)$ labeled $1$; return $[]$.
- If $G = x_j$: add edge $(s, t)$ labeled $x_j$; return $[]$.
- If $G = G_1 + G_2$: let $I_1 = \mathrm{build}(G_1, s, t, S, \text{false})$ and $I_2 = \mathrm{build}(G_2, s, t, S, \text{false})$; return $I_1 \mathbin{\Vert} I_2$.
- If $G = G_1 \times G_2$: create a fresh vertex $\mathrm{mid}$, set $S' := \mathrm{mul1}(G_2, S)$, let $I_1 = \mathrm{build}(G_1, s, \mathrm{mid}, S', \text{false})$ and $I_2 = \mathrm{build}(G_2, \mathrm{mid}, t, S, \text{true})$; return $I_1 \mathbin{\Vert} [\mathrm{mid}] \mathbin{\Vert} I_2$.

Set the vertex order to $[v_{\mathrm{src}}] \mathbin{\Vert} \mathrm{build}(F, v_{\mathrm{src}}, v_{\mathrm{snk}}, 1, \text{true}) \mathbin{\Vert} [v_{\mathrm{snk}}]$, relabeled $1, \dots, m$.

**Lemma 1.1 (Structural properties).**
1. **Size of $V$:** $m \le L(F) + 1 \le s + 1$ (in fact $m = \#(\times\text{-gates}) + 2$).
2. **Strict topological order:** Every edge $(u, v) \in E$ satisfies $u < v$, and $|E| \le L(F)$.
3. **Endpoints:** $F_1 = F$ and $F_m = 1$.
4. **Formula size bound:** For every $v \in \{1, \dots, m\}$, $L(F_v) \le L(F)$ and $|F_v| \le |F| = s$.
5. **Local recursion (formal and Frege):** Define strictly upper triangular matrices $M_0, M_1, \dots, M_n \in \mathbb{F}_2^{m \times m}$ by setting $(M_0)_{u, v}$ to the parity of the number of $1$-labeled edges $(u, v) \in E$, and $(M_j)_{u, v}$ to the parity of the number of $x_j$-labeled edges $(u, v) \in E$. Then:
   - As formal identities in $\mathbb{F}_2\langle x_1, \dots, x_n \rangle$:
     $$F_m = 1, \qquad F_u = \sum_{w = u+1}^{m} \left( (M_0)_{u, w} + \sum_{j=1}^{n} (M_j)_{u, w}\, x_j \right) F_w \quad (1 \le u \le m - 1).$$
   - In Frege (writing $\widehat{F}_u := (F_u)_{\mathrm{bool}}$), there is a deterministic $\operatorname{poly}(s)$-time Frege proof of:
     $$\widehat{F}_m \leftrightarrow \top, \qquad \widehat{F}_u \leftrightarrow \bigoplus_{w = u+1}^m \left( (M_0)_{u, w} \widehat{F}_w \oplus \bigoplus_{j=1}^n (M_j)_{u, w} (p_j \land \widehat{F}_w) \right) \quad (1 \le u \le m - 1),$$
     where terms with coefficient $0$ are omitted (empty XOR denotes $\bot$).

*Proof.*
(1) Each call creates a fresh vertex only for a $\times$-gate, plus the initial two vertices $v_{\mathrm{src}}, v_{\mathrm{snk}}$; a binary tree with $L(F)$ leaves has at most $L(F) - 1$ product gates, so $m \le L(F) + 1$.
(2) Immediate by structural induction on `build(G, s, t, ...)`: all vertices in $I_1$ appear before $\mathrm{mid}$, which appears before all vertices in $I_2$; $s$ precedes all of them and $t$ follows all of them. Each leaf creates at most one edge, so $|E| \le L(F)$.
(3) At root, $F_1 = \mathrm{mul1}(F, 1) = F$ and $F_m = 1$.
(4) We show by induction on `build(G, s, t, S, _)` that every vertex $v$ created (or assigned $F_v$) inside the call satisfies $L(F_v) \le L(G) + L(S)$ if $S \neq 1$, and $L(F_v) \le L(G)$ if $S = 1$. For `is_fresh_s`, $F_s = \mathrm{mul1}(G, S)$ satisfies this directly. For $G = G_1 + G_2$, both calls have $L(G_i) < L(G)$ and the same $S$. For $G = G_1 \times G_2$, $S' = \mathrm{mul1}(G_2, S)$ has $L(S') = L(G_2) + L(S)$ (or $L(G_2)$ if $S = 1$), so $L(G_1) + L(S') = L(G) + L(S)$ (or $L(G)$ if $S = 1$); and in the second call, $L(G_2) + L(S) \le L(G) + L(S)$ (or $L(G_2) < L(G)$ if $S = 1$). Since the root call has $S = 1$, every $v \in V$ satisfies $L(F_v) \le L(F)$, and since every $F_v$ is a full binary formula tree, $|F_v| = 2 L(F_v) - 1 \le 2 L(F) - 1 = |F| = s$.
(5) For each call `build(G, s, t, S, _)`, let $\mathrm{Out}_G(s) := \bigoplus_{e = (s, w) \in E(G)} (\ell(e)_{\mathrm{bool}} \land \widehat{F}_w)$ (where $1_{\mathrm{bool}} \land A$ is written simply $A$, and $E(G)$ denotes the multiset of edges added within this recursive call). Note that every edge leaving $s$ in the entire graph $G(F)$ originates in the unique call with `is_fresh_s = true` that created $s$ (for $s = 1$, the root call; for $s = \mathrm{mid}$ in $G_1 \times G_2$, the right-child call `build(G_2, mid, t, S, true)`, since $G_1$ has only edges *entering* $\mathrm{mid}$ and disjointness prevents any other call from sharing $s$). Also note that the number of summands in $\mathrm{Out}_G(s)$ is at most $L(G) \le s$, and each summand has size at most $s + 2$.

By structural induction on `build(G, s, t, S, _)`, we prove (both formally in $\mathbb{F}_2\langle \overline{x}\rangle$ and in Frege):
$$\mathrm{Out}_G(s) \leftrightarrow (\widehat{G} \land \widehat{S}).$$
- $G = 0$: $\mathrm{Out}_G(s) = \bot$, and $\bot \leftrightarrow (\bot \land \widehat{S})$ is a tautology of size $O(|\widehat{S}|)$.
- $G = 1$: $\mathrm{Out}_G(s) = \widehat{F}_t$. Since $t$ was assigned $\widehat{F}_t = \widehat{S}$ (note: either $t = m$ with $F_m = 1 = S$, or $t = \mathrm{mid}$ of the lowest enclosing product where $t$ is the sink, whose `build(G_2, mid, ...)` assigns $F_{\mathrm{mid}} = \mathrm{mul1}(G_2, S_{\mathrm{parent}}) = S$!), we have $\widehat{F}_t = \widehat{S} \leftrightarrow (\top \land \widehat{S})$ in size $O(|\widehat{S}|)$.
- $G = x_j$: $\mathrm{Out}_G(s) = p_j \land \widehat{F}_t = p_j \land \widehat{S}$.
- $G = G_1 + G_2$: $E(G)$ outgoing from $s$ is the disjoint multiset union of those from $G_1$ and $G_2$. By IH, $\mathrm{Out}_{G_1}(s) \leftrightarrow \widehat{G}_1 \land \widehat{S}$ and $\mathrm{Out}_{G_2}(s) \leftrightarrow \widehat{G}_2 \land \widehat{S}$. Using congruence of $\oplus$ and distributivity $(A \land \widehat{S}) \oplus (B \land \widehat{S}) \leftrightarrow (A \oplus B) \land \widehat{S}$, we obtain $\mathrm{Out}_G(s) \leftrightarrow (\widehat{G}_1 \oplus \widehat{G}_2) \land \widehat{S} = \widehat{G} \land \widehat{S}$.
- $G = G_1 \times G_2$: the outgoing edges from $s$ in $E(G)$ are precisely those in $E(G_1)$ (since $G_2$'s source is $\mathrm{mid} \neq s$, and all vertices of $G_2$ are distinct from $s$). By IH on $G_1$ with $S' = \mathrm{mul1}(G_2, S)$ (using $\widehat{S'} \leftrightarrow \widehat{G}_2 \land \widehat{S}$) and associativity $\widehat{G}_1 \land (\widehat{G}_2 \land \widehat{S}) \leftrightarrow (\widehat{G}_1 \land \widehat{G}_2) \land \widehat{S}$, we get $\mathrm{Out}_G(s) \leftrightarrow \widehat{G} \land \widehat{S}$.

Applying this to the unique call with `is_fresh_s = true` for each $u \in \{1, \dots, m - 1\}$ (where $\widehat{F}_u \leftrightarrow \widehat{G} \land \widehat{S}$) gives $\widehat{F}_u \leftrightarrow \mathrm{Out}(u)$. Finally, sorting the at most $s$ summands of $\mathrm{Out}(u)$ by canonical key $(w, \ell)$ (where $\ell \in \{0, 1, \dots, n\}$) using adjacent commutativity/associativity swaps of $\oplus$ and canceling adjacent identical pairs via $A \oplus A \leftrightarrow \bot$ and $\bot \oplus B \leftrightarrow B$ yields the exact matrix-form equation for $u$ (and formally the same identity in $\mathbb{F}_2\langle \overline{x} \rangle$). Each vertex takes $\operatorname{poly}(s)$ Frege size (see Section 4). $\square$

*(Subtlety check on `t` in the base cases $G = 1, x_j$:* We verify the invariant $F_t = S$ at every recursive call `build(G, s, t, S, _)`: at root, $t = v_{\mathrm{snk}}$ and $F_{v_{\mathrm{snk}}} = 1 = S$; for $G_1 + G_2$, both children inherit $(t, S)$; for $G_1 \times G_2$, the right child inherits $(t, S)$, and creates $F_{\mathrm{mid}} := \mathrm{mul1}(G_2, S) = S'$, which is passed to the left child as $(t_{\mathrm{left}}, S_{\mathrm{left}}) = (\mathrm{mid}, S')$! Note that `build(G_2, mid, t, S, true)` assigns $F_{\mathrm{mid}} = S'$ even if $G_2 = 0$ because the assignment happens *before* branching on $G_2$. Thus $F_t = S$ holds unconditionally!)

---

### Step 2: Eliminating $\varepsilon$-Edges
Rewrite Lemma 1.1(5) in vector form (over $\mathbb{F}_2\langle \overline{x}\rangle$, and analogously as $m$ Boolean equivalences in Frege):
$$(I + M_0)\,\mathbf{F} = e_m + \sum_{j=1}^n x_j M_j \mathbf{F},$$
where $e_m = (0, \dots, 0, 1)^T \in \mathbb{F}_2^m$ and $+ = -$ over $\mathbb{F}_2$.

Since $M_0$ is strictly upper triangular, $M_0^m = 0$, so $I + M_0$ is invertible over $\mathbb{F}_2$ with upper triangular inverse (diagonal entries all $1$):
$$U := (I + M_0)^{-1} = \sum_{d=0}^{m-1} M_0^d \in \mathbb{F}_2^{m \times m}.$$
Define:
$$c := U e_m \in \mathbb{F}_2^m, \qquad N_j := U M_j \in \mathbb{F}_2^{m \times m} \quad (1 \le j \le n).$$

**Lemma 2.1.**
1. For every $j \in \{1, \dots, n\}$, $N_j$ is **strictly upper triangular**: $(N_j)_{u, w} = 0$ for all $w \le u$.
2. Both formally in $\mathbb{F}_2\langle x_1, \dots, x_n \rangle$ and provably in $\operatorname{poly}(s)$-size (and $\operatorname{poly}(s)$-time) Frege, for every $u \in \{1, \dots, m\}$:
   $$F_u = c_u + \sum_{j=1}^n \sum_{w=u+1}^m (N_j)_{u, w}\, x_j F_w, \qquad \widehat{F}_u \leftrightarrow c_u \oplus \bigoplus_{j=1}^n \bigoplus_{w=u+1}^m (N_j)_{u, w} (p_j \land \widehat{F}_w).$$

*Proof.*
(1) $U$ is upper triangular ($U_{u, v} = 0$ for $v < u$) and $M_j$ is strictly upper triangular ($(M_j)_{v, w} = 0$ for $w \le v$). Thus $(U M_j)_{u, w} = \sum_{v=1}^m U_{u, v} (M_j)_{v, w}$ can have a nonzero term only when $u \le v < w$, so $(N_j)_{u, w} = 0$ whenever $w \le u$.
(2) Formally, multiply $(I + M_0)\mathbf{F} = e_m + \sum_j x_j M_j \mathbf{F}$ on the left by $U$ and use $U(I + M_0) = I$. In Frege, for each $u \in \{1, \dots, m\}$, XOR together the $v$-th equation from Lemma 1.1(5) (rearranged to $\widehat{F}_v \oplus \bigoplus_{w>v} (M_0)_{v, w} \widehat{F}_w \leftrightarrow \delta_{v, m}\top \oplus \bigoplus_{j, w>v} (M_j)_{v, w}(p_j \land \widehat{F}_w)$) over all $v \in \{1, \dots, m\}$ with $U_{u, v} = 1$. Using the canonical slot-array XOR lemma (Lemma 4.1 below):
- On the LHS, the coefficient of each distinct non-$\bot$ syntactic formula $\varphi$ among $\{\widehat{F}_1, \dots, \widehat{F}_m\}$ mod 2 is $\sum_{w : \widehat{F}_w = \varphi} (U(I + M_0))_{u, w} = \sum_{w : \widehat{F}_w = \varphi} \delta_{u, w} \pmod 2$, so every slot with $\widehat{F}_w \neq \widehat{F}_u$ cancels to $0$ and the LHS simplifies to $\widehat{F}_u$ (or $\bot$ if $\widehat{F}_u = \bot$).
- On the RHS, the constant term is $\bigoplus_{v=1}^m U_{u, v}\delta_{v, m} = U_{u, m} = c_u$, and the coefficient of each distinct non-$\bot$ syntactic formula $\psi$ among $\{p_j \land \widehat{F}_w : j \in [n], w \in [m]\}$ mod 2 is $\sum_{(j, w) : p_j \land \widehat{F}_w = \psi} \sum_{v=1}^m U_{u, v}(M_j)_{v, w} = \sum_{(j, w) : p_j \land \widehat{F}_w = \psi} (N_j)_{u, w} \pmod 2$ (where $(N_j)_{u, w} = 0$ for $w \le u$). $\square$

---

### Step 3: Annihilator Basis in Row Echelon Form and Strictly Upper Triangular Transition Matrices

From Lemma 2.1, iterating $\mathbf{F} = c + \sum_{j=1}^n x_j N_j \mathbf{F}$ and noting that every product of $m$ strictly upper triangular $m \times m$ matrices is zero ($N_{j_1}\cdots N_{j_m} = 0$), we obtain the exact finite expansion in $\mathbb{F}_2\langle x_1, \dots, x_n \rangle$:
$$\mathbf{F} = \sum_{\ell=0}^{m-1} \sum_{(j_1, \dots, j_\ell) \in [n]^\ell} x_{j_1} \cdots x_{j_\ell}\, (N_{j_1} \cdots N_{j_\ell} c).$$
(This is also why $\operatorname{pol}(F) = F_1$ has degree at most $m - 1$.)

Define the subspace $W \subseteq \mathbb{F}_2^m$ and its orthogonal complement $K = W^\perp \subseteq \mathbb{F}_2^m$:
$$W := \operatorname{span}_{\mathbb{F}_2}\!\left\{ N_{j_1} \cdots N_{j_\ell} c : 0 \le \ell \le m - 1,\; j_1, \dots, j_\ell \in [n] \right\}, \qquad K := \{\mathbf{u} \in \mathbb{F}_2^m : \mathbf{u}^T \mathbf{v} = 0 \;\forall \mathbf{v} \in W\}.$$

**Lemma 3.1 (Exact characterization and polynomial-time computation).**
1. $K = \{\mathbf{u} \in \mathbb{F}_2^m : \mathbf{u}^T \mathbf{F} = 0 \text{ in } \mathbb{F}_2\langle x_1, \dots, x_n \rangle\}$. In particular, since $\operatorname{pol}(F) = F_1 = 0$, we have $e_1 \in K$.
2. For every $\mathbf{u} \in K$: $\mathbf{u}^T c = 0$, and $\mathbf{u}^T N_j \in K$ (i.e., $N_j^T \mathbf{u} \in K$) for every $j \in \{1, \dots, n\}$.
3. A basis of $W$, and hence a basis of $K$ in row echelon form, can be computed deterministically in $O(m^4 n) = \operatorname{poly}(s)$ time.

*Proof.*
(1) For any $\mathbf{u} \in \mathbb{F}_2^m$, the coefficient of the word $x_{j_1}\cdots x_{j_\ell}$ in $\mathbf{u}^T \mathbf{F}$ is $\mathbf{u}^T (N_{j_1}\cdots N_{j_\ell} c)$ (and $0$ for $\ell \ge m$). Hence $\mathbf{u}^T \mathbf{F} = 0 \iff \mathbf{u}^T (N_{j_1}\cdots N_{j_\ell} c) = 0$ for all words $\iff \mathbf{u} \in W^\perp = K$.
(2) Clearly $c \in W$ (taking $\ell = 0$), so $\mathbf{u}^T c = 0$. Moreover, $N_j W \subseteq W$ for every $j$ (if $\mathbf{v} = N_{j_1}\cdots N_{j_\ell} c$, then $N_j \mathbf{v}$ is a generator for $\ell + 1$, which is $0 \in W$ if $\ell + 1 = m$). Thus for any $\mathbf{u} \in K$ and $\mathbf{v} \in W$, $(\mathbf{u}^T N_j)\mathbf{v} = \mathbf{u}^T (N_j \mathbf{v}) = 0$, so $\mathbf{u}^T N_j \in W^\perp = K$.
(3) Maintain a basis $B$ of the subspace spanned so far, initialized to $B = \{c\}$ (if $c = 0$, $B = \emptyset$; note actually $c_m = U_{m, m} = 1 \neq 0$, so $c \neq 0$ always!). Repeat: for each $\mathbf{b} \in B$ and each $j \in [n]$, compute $N_j \mathbf{b}$ and test via Gaussian elimination over $\mathbb{F}_2$ whether it lies in $\operatorname{span}(B)$; if not, add it to $B$. Since $|B| \le m$, at most $m$ additions occur, and each round checks at most $m n$ vectors at cost $O(m^2)$ each, terminating in $O(m^4 n)$ time with $\operatorname{span}(B) = W$. Computing the nullspace of the matrix with rows $B$ and reducing it to row echelon form takes $O(m^3)$ time. $\square$

Let $\Lambda \in \mathbb{F}_2^{r \times m}$ ($r = \dim K \ge 1$, since $e_1 \in K$) be a basis of $K$ in **row echelon form** (with respect to column order $1, 2, \dots, m$), with rows $\Lambda_1, \dots, \Lambda_r$ and strictly increasing pivot columns $1 = p_1 < p_2 < \dots < p_r \le m$ (so $\Lambda_{k, i} = 0$ for all $i < p_k$, and $\Lambda_{k, p_k} = 1$; note $p_1 = 1$ because $e_1 \in K$).

**Lemma 3.2 (Strictly upper triangular transition matrices).**
We have $\Lambda c = 0 \in \mathbb{F}_2^r$. Moreover, for each $j \in \{1, \dots, n\}$, there exists a unique matrix $T_j \in \mathbb{F}_2^{r \times r}$ such that $\Lambda N_j = T_j \Lambda$, computable in $O(r m^2 n)$ time, and **every $T_j$ is strictly upper triangular**: $(T_j)_{k, \ell} = 0$ for all $\ell \le k$.

*Proof.*
$\Lambda c = 0$ follows directly from Lemma 3.1(2). For each $k \in \{1, \dots, r\}$ and $j \in \{1, \dots, n\}$, Lemma 3.1(2) gives $\Lambda_k N_j \in K = \operatorname{rowspan}(\Lambda)$, so there is a unique row vector $(T_j)_k = (t_1, \dots, t_r) \in \mathbb{F}_2^r$ with $\Lambda_k N_j = \sum_{\ell=1}^r t_\ell \Lambda_\ell$ (found by greedy elimination against the pivot columns $p_1, \dots, p_r$).

First observe that for every column $w \le p_k$:
$$(\Lambda_k N_j)_w = \sum_{i=1}^m \Lambda_{k, i} (N_j)_{i, w} = 0,$$
because every $i \in \{1, \dots, m\}$ satisfies either $i < p_k$ (so $\Lambda_{k, i} = 0$) or $i \ge p_k \ge w$ (so $(N_j)_{i, w} = 0$ by Lemma 2.1(1)).

Now suppose for contradiction that some $t_\ell \neq 0$ with $\ell \le k$, and let $\ell_0 \le k$ be the smallest index with $t_{\ell_0} \neq 0$. Evaluating both sides at column $w = p_{\ell_0} \le p_k$:
- For every $\ell > \ell_0$, $p_\ell > p_{\ell_0}$, so $\Lambda_{\ell, p_{\ell_0}} = 0$.
- For $\ell = \ell_0$, $\Lambda_{\ell_0, p_{\ell_0}} = 1$.
Hence $0 = (\Lambda_k N_j)_{p_{\ell_0}} = t_{\ell_0} = 1$, a contradiction. Therefore $(T_j)_{k, \ell} = 0$ for all $\ell \le k$. $\square$

---

### Step 4: Polynomial-Size Frege Proof of $\neg F_{\mathrm{bool}}(\overline{p})$

For a canonical list of slots $S = (e_1, \dots, e_K)$ (distinct formula atoms, each of size $\le \sigma$), define a *canonical XOR formula* over $S$ with bit-vector $a \in \mathbb{F}_2^K$ as $\bigoplus_{t: a_t = 1} e_t$ (left-associated, omitting zero entries; $\bot$ if $a = 0$).

**Lemma 4.1 (Canonical XOR arithmetic in Frege).**
*Fix a standard Frege system over the **primitive** complete connective basis $\{\neg, \lor, \land, \oplus, \leftrightarrow, \to, \bot, \top\}$ (matching `1412.8746` `def:bool` L1564 and `verify.py`, so $\oplus$ and $\leftrightarrow$ are native connectives of size $1$, **not** syntactic abbreviations in $\{\neg, \lor\}$ which would cause exponential blowup on deep XOR chains):*
1. **Congruence:** Given $A \leftrightarrow A'$ and $B \leftrightarrow B'$, Frege derives $(A \oplus B) \leftrightarrow (A' \oplus B')$ and $(A \land B) \leftrightarrow (A' \land B')$ in size $O(|A| + |A'| + |B| + |B'|)$.
2. **Slot-array addition:** Given canonical XOR formulas $\Phi_a$ and $\Phi_b$ over the same slot list $S = (e_1, \dots, e_K)$ (each $|e_t| \le \sigma$), Frege derives $\Phi_a \oplus \Phi_b \leftrightarrow \Phi_{a \oplus b}$ in deterministic $\operatorname{poly}(K, \sigma)$ time and size (specifically, inserting one term $e_t$ into a left-associated chain of length $\le K$ takes at most $K$ swaps of size $O(K \sigma)$ each, i.e., $O(K^2 \sigma)$, so inserting up to $K$ terms takes $O(K^3 \sigma)$ with naive left-associated chains, or $O(K^2 \sigma)$ using balanced XOR trees).
3. **Sorting/canceling:** Any left-associated XOR of $t$ terms from $S$ (possibly with duplicates and $\bot$) can be proved equivalent to its canonical XOR $\Phi_a$ in size $O(t(t + K^2)\sigma)$ (by peeling one term at a time into an accumulator $\Phi_{a'}$ using (2); this reduces to $O(t K^2 \sigma)$ whenever $t \le K^2$, as in all applications below).
4. **Distributivity:** For any formula $p$ of size $O(1)$ and any canonical XOR $\Phi_a$ over $S$, Frege proves $p \land \Phi_a \leftrightarrow \bigoplus_{t: a_t = 1} (p \land e_t)$ in size $O(K^2 \sigma)$.

(All four follow by direct repetition of a finite set of constant-size tautologies—commutativity, associativity, $A \oplus A \leftrightarrow \bot$, $\bot \oplus A \leftrightarrow A$, distributivity $p \land (A \oplus B) \leftrightarrow (p \land A) \oplus (p \land B)$, and congruence—each provable in $O(1)$ steps in this Frege system, and by Reckhow's 1976 $p$-equivalence theorem [which balances formulas via Spira's theorem before translating connectives], Theorem 2 transfers in deterministic polynomial time and size to **any** Frege system, including Schoenfield's $\{\neg, \lor\}$ system.)

Now complete the Frege proof of $\neg \widehat{F}_1 = \neg F_{\mathrm{bool}}(\overline{p})$:

1. **Define $H_k$:** For each $k \in \{1, \dots, r\}$, let
   $$H_k := \bigoplus_{u: \Lambda_{k, u} = 1} \widehat{F}_u$$
   be the canonical XOR over the deduplicated slot list of non-$\bot$ formulas among $(\widehat{F}_1, \dots, \widehat{F}_m)$. (If two distinct vertices $u_1 \neq u_2$ share syntactically identical suffix formulas $\widehat{F}_{u_1} = \widehat{F}_{u_2}$, duplicate terms cancel via $A \oplus A \leftrightarrow \bot$; if a term is $\bot$, it drops via $A \oplus \bot \leftrightarrow A$; and if the resulting $H_k$ is empty, i.e. $\bot$, then $H_k \leftrightarrow \bot$ holds trivially by reflexivity and Step 2 below is skipped for that $k$.) Since $|\widehat{F}_u| \le s$ and $m \le s + 1$, each $H_k$ has size $O(m s) = O(s^2)$.

2. **Derive the strictly upper triangular recurrence for each $k \in \{1, \dots, r\}$ (with $H_k \neq \bot$):**
   - **LHS expansion:** XOR together the equations from Lemma 2.1(2) over all $u \in \{1, \dots, m\}$ with $\Lambda_{k, u} = 1$. By Lemma 4.1(2)–(3) over the deduplicated slot list of non-$\bot$ formulas in $\{p_j \land \widehat{F}_w : j \in [n], w \in [m]\}$ (length $K \le n m \le s^2$, atom size $\sigma \le s + 2$), the constant part simplifies via $\bigoplus_u \Lambda_{k, u} c_u = (\Lambda c)_k = 0$ to $\bot$, any term $p_j \land \bot$ simplifies to $\bot$ via `AND_BOT_R`, and the remaining part simplifies to the canonical XOR whose coefficient on each distinct non-$\bot$ syntactic formula $\psi$ is $\sum_{(j, w) : p_j \land \widehat{F}_w = \psi} (\Lambda_k N_j)_w \pmod 2$:
     $$H_k \leftrightarrow \bigoplus_{\psi} \left(\sum_{(j, w) : p_j \land \widehat{F}_w = \psi} (\Lambda_k N_j)_w \bmod 2\right) \psi.$$
     (With $m$ rows per $k$, $r \le m$ rows total, and $O(K^3 \sigma)$ per naive slot-array addition, the total size of Step 2 and the LHS of Step 3 is $O(m^2 K^3 \sigma) = O(s^9)$.)
   - **RHS expansion:** Consider the formula
     $$R_k := \bigoplus_{j=1}^n \bigoplus_{\ell = k+1}^r (T_j)_{k, \ell} (p_j \land H_\ell)$$
     (omitting zero entries; $R_k = \bot$ if none exist). Applying Lemma 4.1(4) to each $p_j \land H_\ell$ (note if $H_\ell = \bot$ then `AND_BOT_R` gives $p_j \land \bot \leftrightarrow \bot$) expands it into $\bigoplus_{\varphi} \left(\sum_{w : \widehat{F}_w = \varphi} \Lambda_{\ell, w} \bmod 2\right) (p_j \land \varphi)$. Applying Lemma 4.1(2)–(3) over the same deduplicated slot list reduces $R_k$ to the canonical XOR whose coefficient on each distinct non-$\bot$ syntactic formula $\psi$ is
     $$\sum_{(j, w) : p_j \land \widehat{F}_w = \psi} \sum_{\ell = k+1}^r (T_j)_{k, \ell} \Lambda_{\ell, w} = \sum_{(j, w) : p_j \land \widehat{F}_w = \psi} (T_j \Lambda)_{k, w} = \sum_{(j, w) : p_j \land \widehat{F}_w = \psi} (\Lambda_k N_j)_w \pmod 2$$
     (by Lemma 3.2, since $(T_j)_{k, \ell} = 0$ for $\ell \le k$). With at most $r n$ summands per $k$ and $r$ rows total, the RHS expansion costs at most $O(r^2 n K^3 \sigma) = O(s^{10})$ with naive left-associated chains (or $O(s^8)$ with balanced XOR trees).
   - **Combine by transitivity of $\leftrightarrow$:** Both $H_k$ and $R_k$ are proved equivalent to the **exact same canonical XOR formula**, so Frege proves
     $$H_k \leftrightarrow R_k \qquad (1 \le k \le r).$$

3. **Downward induction on $k = r, r - 1, \dots, 1$:**
   We derive $\neg H_k$ for each $k$ from $r$ down to $1$:
   - For $k = r$: $R_r = \bot$, so $H_r \leftrightarrow \bot$ immediately yields $\neg H_r$ in size $O(|H_r|) = O(s^2)$.
   - For $k < r$: having already derived $\neg H_\ell$ for all $\ell \in \{k+1, \dots, r\}$, each active term $p_j \land H_\ell$ in $R_k$ is derived equivalent to $\bot$ (from $\neg H_\ell \to ((p_j \land H_\ell) \leftrightarrow \bot)$, size $O(|H_\ell|)$). By Lemma 4.1(1) and $\bot \oplus \bot \leftrightarrow \bot$, Frege derives $R_k \leftrightarrow \bot$ (for a left-associated XOR chain $R_k$ of $t \le r n$ terms of size $O(s^2)$, the $i$-th prefix has size $O(i s^2)$, giving $O(t^2 s^2) = O(r^2 n^2 s^2) = O(s^6)$ per $k$ and $O(r^3 n^2 s^2) = O(s^7)$ across all $k$, or $O(r^2 n s^2 \log s) = O(s^5 \log s)$ for balanced $R_k$), combines with $H_k \leftrightarrow R_k$ to get $H_k \leftrightarrow \bot$, and derives $\neg H_k$.

4. **Conclude $\neg F_{\mathrm{bool}}(\overline{p})$:**
   Since $e_1 \in K = \operatorname{rowspan}(\Lambda)$ (Lemma 3.1(1)), there is a unique $\mathbf{s} \in \mathbb{F}_2^r$ with $\mathbf{s}^T \Lambda = e_1^T$. (Since $\Lambda$ is in row echelon form with $p_1 = 1$, greedy pivot elimination computes $\mathbf{s}$ in $O(r m)$ time.)
   Now from $\neg H_k$ for all $k$ with $s_k = 1$, Frege proves $H_k \leftrightarrow \bot$, hence $\bigoplus_{k: s_k = 1} H_k \leftrightarrow \bot$. By Lemma 4.1(2)–(3) over the deduplicated slot list of non-$\bot$ formulas among $(\widehat{F}_1, \dots, \widehat{F}_m)$, the coefficient of each distinct non-$\bot$ syntactic formula $\varphi$ is $\sum_{u : \widehat{F}_u = \varphi} \sum_{k=1}^r s_k \Lambda_{k, u} = \sum_{u : \widehat{F}_u = \varphi} (e_1^T)_u \pmod 2$, which equals $1$ on $\widehat{F}_1$ and $0$ on all other slots (note $(e_1^T)_u = 0$ for all $u > 1$, so even if $\widehat{F}_1$ coincides syntactically with some $\widehat{F}_u$ for $u > 1$, its coefficient is still $1$; and if $\widehat{F}_1 = \bot$, then $\widehat{F}_1 \leftrightarrow \bot$ holds trivially). Hence Frege derives $\widehat{F}_1 \leftrightarrow \bot$ and therefore $\neg F_{\mathrm{bool}}(\overline{p})$.

### Total Size and Time Complexity
Every step—building the Thompson graph ($O(s)$), computing $U = (I + M_0)^{-1}$ and $N_j = U M_j$ ($O(m^3 n) = O(s^4)$), computing $W$, $K$, $\Lambda$, $T_j$, and $\mathbf{s}$ ($O(m^4 n) = O(s^5)$), and emitting the formal Frege lines (strictly polynomial in $m, n, r, s$, with $m \le s + 1$, $r \le m$, $n \le s$)—runs in deterministic $\operatorname{poly}(s)$ time and produces a Frege proof of size $O(s^{10})$ (or $O(s^8)$ with balanced XOR trees) in our fixed primitive-basis Frege system, and hence $\operatorname{poly}(s)$ in any Frege system whose language includes $\oplus$ (and via Reckhow's 1976 balanced translation, Theorem 2 transfers $\neg \phi$ to **any** Frege system, including Schoenfield's $\{\neg, \lor\}$ system). $\blacksquare$

*(Note on explicit verification:* `verify.py` compiles actual line-by-line formal proofs in our fixed primitive-basis Frege system over $\{\neg, \lor, \land, \oplus, \leftrightarrow, \to, \bot, \top\}$—including Schoenfield's 3 schemes plus truth-table-verified equational schemes—and checks every single line!)*

---

## Proof of Theorem 2 and Corollary 3

Let $\phi = \kappa_1 \wedge \dots \wedge \kappa_m$ be a CNF over $x_1, \dots, x_n$, with clause polynomials $Q_i^\phi = \operatorname{trn}'(\kappa_i)$ (`def:trn_2`: $\operatorname{trn}'(x_j) = 1 - x_j$, $\operatorname{trn}'(\neg x_j) = x_j$, $\operatorname{trn}'(\ell_1 \vee \dots \vee \ell_d) = \operatorname{trn}'(\ell_1) \cdots \operatorname{trn}'(\ell_d)$), Boolean axioms $B_j = x_j(1 - x_j)$ ($1 \le j \le n$), and commutator axioms $C_{j, j'} = x_j x_{j'} - x_{j'} x_j$ ($1 \le j < j' \le n$). Let $\overline{A}(\overline{x}) = (\overline{Q}^\phi(\overline{x}), \overline{B}(\overline{x}), \overline{C}(\overline{x}))$.

Suppose $\mathfrak{F}(\overline{x}, \overline{y})$ is an `NCFIPS` refutation of $\phi$ over $\mathbb{F}_2$ of size $s$. By `def:intro:non-commutative-IPS`, both:
$$F'(\overline{x}) := \mathfrak{F}(\overline{x}, \overline{0}) = 0 \qquad \text{and} \qquad F''(\overline{x}) := 1 + \mathfrak{F}(\overline{x}, \overline{A}(\overline{x})) = 0$$
are formal identities in $\mathbb{F}_2\langle x_1, \dots, x_n \rangle$.

- Drop any clause $Q_i^\phi$ whose corresponding $y$-variable does not occur in $\mathfrak{F}$, and drop any variable $x_j$ not occurring in $\mathfrak{F}$ or in the remaining clauses (replacing its unused $B_j, C_{j, j'}$ by $0$). Note that the resulting sub-CNF $\phi'$ still satisfies $\phi \to \phi'$ in $O(|\phi|^2)$ Frege size (or $O(|\phi|\log|\phi|)$ if $\phi$ is balanced), so proving $\neg \phi'$ implies $\neg \phi$ in $O(|\phi|^2)$ additional size.
- Size of $F'$ is at most $s$. Size of $F''$ is at most $2 + s \cdot \max(4, \max_i |Q_i^\phi|) = O(s \cdot w_{\max}) \le O(s \cdot |\phi|)$ (and $O(s)$ when $\phi$ is a $k$-CNF for constant $k$, e.g., a 3CNF).
- Applying **Theorem 1** to $F'$ yields a $\operatorname{poly}(s)$-time, $\operatorname{poly}(s)$-size Frege proof of $\neg \mathfrak{F}_{\mathrm{bool}}(\overline{p}, \overline{0})$.
- Applying **Theorem 1** to $F''$ yields a $\operatorname{poly}(|F''|)$-time, $\operatorname{poly}(|F''|)$-size Frege proof of $\neg(\top \oplus \mathfrak{F}_{\mathrm{bool}}(\overline{p}, \overline{A}_{\mathrm{bool}}(\overline{p})))$, and hence of $\mathfrak{F}_{\mathrm{bool}}(\overline{p}, \overline{A}_{\mathrm{bool}}(\overline{p}))$.
- For soundness (mirroring Lemma `soundness` of `1412.8746`, now handling arbitrary CNFs as well as Boolean and commutator axioms explicitly):
  1. For each Boolean axiom $B_j$: $(B_j)_{\mathrm{bool}} = p_j \land (\top \oplus p_j) \leftrightarrow \bot$ has an $O(1)$-size Frege proof.
  2. For each commutator axiom $C_{j, j'}$: $(C_{j, j'})_{\mathrm{bool}} = (p_j \land p_{j'}) \oplus (p_{j'} \land p_j) \leftrightarrow \bot$ has an $O(1)$-size Frege proof.
  3. For each used clause $\kappa_i = \ell_1 \vee \dots \vee \ell_{d_i}$: $(Q_i^\phi)_{\mathrm{bool}} = \bigwedge_{t=1}^{d_i} \operatorname{trn}'(\ell_t)_{\mathrm{bool}}$ where $\operatorname{trn}'(x_j)_{\mathrm{bool}} = \top \oplus p_j \leftrightarrow \neg p_j$ and $\operatorname{trn}'(\neg x_j)_{\mathrm{bool}} = p_j$. Thus $\kappa_i(\overline{p}) \to ((Q_i^\phi)_{\mathrm{bool}} \leftrightarrow \bot)$ has an $O(d_i^2)$-size Frege proof (or $O(d_i \log d_i)$ for matching balanced trees). (If $d_i = 0$, $\kappa_i = \bot$, so $\neg \phi'$ is proved immediately in $O(|\phi'|^2)$ size.)
  4. Combining (1)–(3) via conjunction elimination from $\phi'(\overline{p})$, Frege proves $\phi'(\overline{p}) \to (A_r)_{\mathrm{bool}} \leftrightarrow \bot$ for every $y_r$ occurring in $\mathfrak{F}$ (note at most $s$ distinct $y_r$ occur in $\mathfrak{F}$!).
  5. By structural induction on $\mathfrak{F}$ (using congruence of $\oplus$ and $\land$, Lemma 4.1(1)), replacing each occurrence of $A_r$ with $\bot$ yields a $\operatorname{poly}(s, |\phi'|)$-size Frege proof of:
     $$\phi'(\overline{p}) \to \big(\mathfrak{F}_{\mathrm{bool}}(\overline{p}, \overline{A}_{\mathrm{bool}}(\overline{p})) \leftrightarrow \mathfrak{F}_{\mathrm{bool}}(\overline{p}, \overline{0})\big).$$
  6. Combining with $\mathfrak{F}_{\mathrm{bool}}(\overline{p}, \overline{A}_{\mathrm{bool}}(\overline{p}))$ and $\neg \mathfrak{F}_{\mathrm{bool}}(\overline{p}, \overline{0})$ by propositional logic yields $\neg \phi'(\overline{p})$ in $\operatorname{poly}(s, |\phi'|)$ time and size (strictly $\operatorname{poly}(s)$ for any fixed-$k$ CNF such as a 3CNF, since then $w_{\max} = O(1)$ and $|\phi'| = O(s)$), and weakening via $\phi \to \phi'$ yields $\neg \phi(\overline{p})$ in deterministic $\operatorname{poly}(s, |\phi|)$ time and size (specifically $\operatorname{poly}(s) + O(|\phi|^2)$ for any fixed-$k$ CNF, hence $\operatorname{poly}(s)$ whenever $|\phi| \le \operatorname{poly}(s)$).

*(Remark on general CNFs:* In `1412.8746` L1047–1050, a $p$-simulation allows time polynomial in the input size, which for a refutation of $\neg \phi$ is $|\mathfrak{F}| + |\phi| = s + |\phi|$.)

Corollary 3 follows immediately by combining Theorem 2 with Theorem `thm:intro:ncIPS_sim_Frege` of `arXiv:1412.8746v4` (that `NCFIPS` over $\mathbb{F}_2$ $p$-simulates Frege). $\blacksquare$
