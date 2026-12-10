# Complete Complexity Classification of 2-Occurrence Weighted Max Ones for $IS_{12}^3$ and $IS_{10}^3$, Exact Structure of $\Delta$-Matroids in $IS_{10}$ and $IS_{12}$, and Linear-Matroid Extensions

**Primary Source:** Fredrik Kuivinen, *"Approximability of Bounded Occurrence Max Ones"*, `arXiv:cs/0606057v1` [cs.CC] (13 Jun 2006); *MFCS 2006*, LNCS 4162, pp. 622–633, `DOI:10.1007/11821069_54` (`konf.tex`, §4.4 `\subsection{$IE_2$, $IS_{12}$ and $IS_{10}$}`, L913–922, and §6 `\section{Conclusions}`, L989–998).

---

## 1. Exact Problem Statement, Definitions, and Main Theorems

### 1.1 Verbatim Open Problems from Kuivinen (2006)

In `konf.tex` §4.4 (L914–922), Kuivinen writes:

> "The structure of the $\Delta$-matroids do not seem to be as simple in $IS_{12}$ and $IS_{10}$ as they are in $ID_2$ and $IL_2$. There exists relations in $IS_{12}$ which are $\Delta$-matroid relations but for which we do not know of any polynomial time algorithm. One such relation is $R(x, y, z, w) \iff NAND^3(y,z,w) \land NAND^3(x,z,w) \land NAND^2(x, y)$. However, we get tractability results for some relations with the algorithm for `ILP-2`. In particular if the constraint language is a subset of $\{NAND^m \mid m \in \mathbb{N}\} \cup \{IMPL\}$ then `W-Max Ones(\cdot)-2` is in **PO**."

And in §6 Conclusions (L989–998):

> "Except for the $IS_{12}$ and $IS_{10}$ chains the open questions in the two occurrence case are certain constraint languages $\Gamma$ such that $\Gamma$ only contains $\Delta$-matroid relations and $\mathrm{Pol}(\Gamma) = \mathrm{Pol}(BR)$. It would be very interesting to find out the complexity of `W-Max Ones(\cdot)-2` for some of the classes of $\Delta$-matroid relations which have been proved to be tractable for `Csp(\cdot)-2` in [Feder 2001; Dalmau–Ford 2003; Istrate 1997; Feder–Ford 2005]. Instead of trying to classify the entire $IS_{12}$ or $IS_{10}$ chain one could start with $IS_{12}^3$ or $IS_{10}^3$."

### 1.2 Primary Definitions (`konf.tex` §§1–2 & §4.1)

- **Constraint languages and `W-Max Ones(\Gamma)-k` (`konf.tex` L143–199):**
  A *relation* of arity $r$ is a subset $R \subseteq \{0, 1\}^r$. A *constraint language* $\Gamma$ is a finite set of Boolean relations; $\Gamma$ is *conservative* if $c_0 := \{(0)\}$ and $c_1 := \{(1)\}$ belong to $\Gamma$.
  An instance of `W-Max Ones(\Gamma)-k` is a triple $I = (V, C, w)$, where $V$ is a finite set of Boolean variables, $C$ is a finite list (multiset) of constraints $c = (R_c, s_c)$ with $R_c \in \Gamma$ of arity $r_c$ and scope $s_c = (v_1, \dots, v_{r_c}) \in V^{r_c}$ (repetitions of a variable within $s_c$ are permitted and each position counts as one occurrence), such that every variable $v \in V$ occurs at most $k$ times in total across all constraint scopes in $C$, and $w : V \to \mathbb{N}$ is a weight function (note $\mathbb{N} = \{0, 1, 2, \dots\}$, as Kuivinen assigns zero weight to auxiliary variables in Lemma `lem:k-repr`, L417; our tractability algorithms in Theorems 3 and 5 work verbatim for arbitrary signed integer weights $w : V \to \mathbb{Z}$).
  A *feasible solution* is an assignment $f : V \to \{0, 1\}$ satisfying $(f(v_1), \dots, f(v_{r_c})) \in R_c$ for every $c \in C$; its measure is $m(I, f) = \sum_{v \in V} w(v) f(v)$, and $\mathrm{opt}(I) = \max_f m(I, f)$. The unweighted variant `Max Ones(\Gamma)-k` restricts $w \equiv 1$.
- **Basic relations and Boolean operations (`konf.tex` L273–288, Table `tab:bases` L500–545):**
  - $N_m = \mathrm{NAND}^m := \{0, 1\}^m \setminus \{(1, \dots, 1)\}$ (note $N_1 = c_0$).
  - $EQ^m := \{(0, \dots, 0), (1, \dots, 1)\} \subseteq \{0, 1\}^m$; $\mathrm{IMPL} := \{(0, 0), (0, 1), (1, 1)\}$.
  - For $m \ge 1$, $h_m(x_1, \dots, x_{m+1}) := \bigvee_{i=1}^{m+1} \bigwedge_{j \neq i} x_j$ (equals $1$ iff at least $m$ inputs are $1$).
  - For $R \subseteq \{0, 1\}^r$ and $I \subseteq [r]$, $R|_{I}$ denotes the projection onto coordinates $I$.
  - For $x, y \in \{0, 1\}^r$, $d_H(x, y) := |\{i \in [r] : x[i] \neq y[i]\}|$ is the Hamming distance, and for $A \subseteq [r]$, $x \oplus A$ flips coordinates in $A$ (writing $x \oplus i$ for $x \oplus \{i\}$).
- **Co-clones (`konf.tex` §2.2 L430–545):**
  - $IE_2 = \mathrm{Inv}(\land)$, $IV_2 = \mathrm{Inv}(\lor)$, $IM_2 = \mathrm{Inv}(\land, \lor) = IE_2 \cap IV_2$, $IR_2 = \mathrm{Inv}(\lor, x \land (y \oplus z \oplus 1)) = IS_{12} \cap IV_2$.
  - $IS_{10} = \mathrm{Inv}(f_{10})$ where $f_{10}(x, y, z) := x \land (y \lor z)$; for $m \ge 2$, $IS_{10}^m = \mathrm{Inv}(f_{10}, h_m)$.
  - $IS_{12} = \mathrm{Inv}(f_{12})$ where $f_{12}(x, y, z) := x \land (y \lor \lnot z)$; for $m \ge 2$, $IS_{12}^m = \mathrm{Inv}(f_{12}, h_m)$.
  - Note the inclusions $IR_2 \subseteq IS_{12}^2 \subseteq IS_{12}^3 \subseteq \dots \subseteq IS_{12} \subseteq IS_{10} \subseteq IE_2$ and $IM_2 \subseteq IS_{10}^2 \subseteq IS_{10}^3 \subseteq \dots \subseteq IS_{10}$, with $IS_{12}^m \subseteq IS_{10}^m$ for every $m \ge 2$.
- **$\Delta$-matroid relations (`konf.tex` §4.1 L728–738):**
  A relation $R \subseteq \{0, 1\}^r$ is a *$\Delta$-matroid relation* if it satisfies the *two-step (symmetric exchange) axiom*: for all $x, y \in R$ and every $i \in [r]$ with $x[i] \neq y[i]$, either $x \oplus i \in R$ or there exists $j \in [r] \setminus \{i\}$ with $x[j] \neq y[j]$ such that $x \oplus \{i, j\} \in R$. (Equivalently, viewing $R$ as a set system $\mathcal{F} = \{\mathrm{supp}(x) : x \in R\}$ on $[r]$, for all $X, Y \in \mathcal{F}$ and $u \in X \triangle Y$, there exists $v \in X \triangle Y$—possibly $v = u$—such that $X \triangle \{u, v\} \in \mathcal{F}$.) A constraint language $\Gamma$ is *$\Delta$-matroid* if every $R \in \Gamma$ is a $\Delta$-matroid relation.
- **$k$-representability and approximation classes (`konf.tex` §2.1 L296–428):**
  $R$ is *$k$-representable* by $\Gamma$ if $R(\mathbf{x}) \iff \exists \mathbf{y} \bigwedge_{\ell=1}^t C_\ell(\mathbf{x}, \mathbf{y})$ with each $C_\ell$ from $\Gamma$, each primary variable $x_i$ occurring at most once, and each auxiliary variable $y_j$ occurring at most $k$ times. By Kuivinen's Lemma `lem:k-repr`, if every relation in $\Gamma_1$ is $k$-representable by $\Gamma_2$, then `W-Max Ones(\Gamma_1)-k` $\le_S$ `W-Max Ones(\Gamma_2)-k`. Here $\mathbf{PO}$, $\mathbf{APX}$, and $\mathbf{poly\text{-}APX}$ denote exact polynomial-time solvability, constant-factor approximability, and polynomial-factor approximability, with completeness under $AP$-reductions (for which $S$- and $L$-reductions suffice).
- **Implication stars and matroid relations:**
  For $r \ge 2$, define the $r$-ary *implication star* relation
  $$Q_r(x_1, \dots, x_{r-1}, y) \iff \sum_{i=1}^{r-1} x_i + (1 - y) \le 1,$$
  equivalently $Q_r = \{\mathbf{0}, \mathbf{e}_r\} \cup \{\mathbf{e}_i + \mathbf{e}_r \mid i \in [r-1]\}$ (in particular $Q_2 = \mathrm{IMPL}$).
  For a matroid $M = (E, \mathcal{I})$ on a finite ground set $E$, define its *independent-set relation* $I(M) := \{\chi_S \in \{0, 1\}^E \mid S \in \mathcal{I}\}$. A matroid $M$ is *loopless* if $\{e\} \in \mathcal{I}$ for every $e \in E$, and *connected* if $E$ cannot be partitioned into two nonempty subsets $E_1 \sqcup E_2$ with $M = (M|_{E_1}) \oplus (M|_{E_2})$ (equivalently, every two distinct elements lie in a common circuit; any 1-element matroid is trivially connected).

### 1.3 Main Theorems

**Theorem 1 (Structure Theorem for ALL $\Delta$-Matroids in $IS_{10}$ and $IS_{12}$).**
Let $R \subseteq \{0, 1\}^n$ be a nonempty relation with $R \in IS_{10}$ (respectively, $R \in IS_{10}^m$ for $m \ge 2$). Then $R$ is a $\Delta$-matroid relation **if and only if** there exists a partition $[n] = B_1 \sqcup \dots \sqcup B_t$ into nonempty blocks such that, up to coordinate permutation,
$$R \cong \prod_{j=1}^t R|_{B_j},$$
where each factor $R|_{B_j}$ is (up to coordinate permutation) one of:
1. a unary constant $c_0$ or $c_1$ ($|B_j| = 1$);
2. the binary equality $EQ^2$ ($|B_j| = 2$);
3. an implication star $Q_r$ for some $r \ge 2$ ($|B_j| = r$); or
4. the independent-set relation $I(M_j)$ of a connected loopless matroid $M_j$ on $B_j$ (and if $R \in IS_{10}^m$, every circuit of $M_j$ has size at most $m$).

Moreover, $R \in IS_{12}$ (respectively, $R \in IS_{12}^m$) is a $\Delta$-matroid relation **if and only if** the same decomposition holds with **no** factors of type (3) ($Q_r$).

**Theorem 2 (Rank-2 Collapse for $IS_{10}^3$ and $IS_{12}^3$).**
Every connected loopless matroid $M = (E, \mathcal{I})$ on a nonempty ground set $E$ in which every circuit has size at most $3$ has rank at most $2$. Consequently, $M$ is either:
- a rank-$1$ uniform matroid $U_{1, d}$ ($d = |E| \ge 1$), whose independent-set relation is $\{\mathbf{x} \in \{0, 1\}^d : \sum_{i=1}^d x_i \le 1\}$; or
- a connected rank-$2$ loopless matroid $M(P_1, \dots, P_k)$ determined by a partition $E = P_1 \sqcup \dots \sqcup P_k$ into $k \ge 3$ nonempty parallel classes, whose independent-set relation is
  $$I(M(P_1, \dots, P_k)) = \Big\{\mathbf{x} \in \{0, 1\}^E : \sum_{e \in E} x_e \le 2 \;\text{ and }\; \sum_{e \in P_i} x_e \le 1 \text{ for all } i \in [k]\Big\}.$$

In particular, Kuivinen's explicit 4-ary relation $R(x, y, z, w) \iff N_3(y, z, w) \land N_3(x, z, w) \land N_2(x, y)$ is precisely $I(M(\{x, y\}, \{z\}, \{w\}))$ (a rank-$2$ loopless matroid on $4$ elements with $3$ parallel classes and $10$ tuples).

**Theorem 3 (Complete Complexity Dichotomy for $IS_{10}^3$ and $IS_{12}^3$, and Tractability of Kuivinen's $R$).**
1. *(Matching reduction for all $\Delta$-matroids in $IS_{10}^3$.)* Let $\Gamma \subseteq IS_{10}^3$ be a finite constraint language (not necessarily conservative) such that every relation in $\Gamma$ is a $\Delta$-matroid relation. Then `W-Max Ones(\Gamma)-2`—even with arbitrary signed integer weights $w : V \to \mathbb{Z}$ and repeated variables within constraint scopes—reduces in polynomial time to **Maximum-Weight Matching** in a simple undirected graph, and hence lies in **PO** (via Edmonds' blossom algorithm).
2. *(Kuivinen's explicit relation $R$.)* In particular, `W-Max Ones({c_0, c_1, R})-2`, `W-Max Ones({R})-2`, and unweighted `Max Ones({R})-2` are all in **PO**.
3. *(Complete conservative dichotomy for $IS_{10}^3$ and $IS_{12}^3$.)* Let $\Gamma \subseteq IS_{10}^3$ (which includes all $\Gamma \subseteq IS_{12}^3$) be a finite conservative constraint language.
   - If $\Gamma \subseteq IV_2$ (equivalently $\Gamma \subseteq IM_2$, or $\Gamma \subseteq IR_2$ when $\Gamma \subseteq IS_{12}^3$) **or** every relation in $\Gamma$ is a $\Delta$-matroid relation, then `W-Max Ones(\Gamma)-2` is in **PO**.
   - Otherwise, `W-Max Ones(\Gamma)-2` is **APX**-hard (and lies in **poly-APX**).
4. *(Complete non-conservative dichotomy for $IS_{10}^3$ and $IS_{12}^3$.)* Let $\Gamma \subseteq IS_{10}^3$ be any finite (not necessarily conservative) constraint language. If $\Gamma$ is $1$-valid (every relation contains $(1, \dots, 1)$), or $\Gamma \subseteq IV_2$, or every relation in $\Gamma$ is a $\Delta$-matroid relation, then `W-Max Ones(\Gamma)-2` is in **PO**; otherwise it is **NP**-hard.

**Theorem 4 (Exact Approximability Trichotomy for $IS_{12}^3$ and All Non-$\Delta$-Matroid Languages in $IS_{12}$).**
For any nonempty relation $R \in IS_{12}$ of arity $r$, let $U_R \subseteq [r]$ be its non-constant coordinates, let $\mathcal{E}(R)$ be the partition of $U_R$ into equality equivalence classes ($i \equiv_R j \iff \forall t \in R, t[i] = t[j]$), and let $\mathcal{F}(R)$ be the family of minimal forbidden subsets $K \subseteq \mathcal{E}(R)$ of the quotient relation $\overline{R}$ on $\mathcal{E}(R)$. Say that $R$ is **fan-out coupled** (condition ($\star$)) if either:
- ($\star$a) there exists $E \in \mathcal{E}(R)$ with $|E| \ge 3$; or
- ($\star$b) there exists $K \in \mathcal{F}(R)$ containing at least two distinct classes $E_1, E_2 \in K$ with $|E_1| \ge 2$ and $|E_2| \ge 2$.

Let $\Gamma \subseteq IS_{12}$ be a finite conservative constraint language with $M := \max_{R \in \Gamma} \mathrm{arity}(R)$.
- If $\Gamma \subseteq IR_2$ ($= IS_{12} \cap IV_2$), or if $\Gamma \subseteq IS_{12}^3$ and every $R \in \Gamma$ is a $\Delta$-matroid relation, then `W-Max Ones(\Gamma)-2` is in **PO**.
- If $\Gamma \not\subseteq IR_2$ and $\Gamma$ contains at least one non-$\Delta$-matroid relation:
  1. If **no** nonempty $R \in \Gamma$ satisfies ($\star$), then `W-Max Ones(\Gamma)-2` admits a deterministic polynomial-time $(4M - 3)$-approximation algorithm, and is therefore **APX**-complete.
  2. If **some** nonempty $R \in \Gamma$ satisfies ($\star$), then `W-Max Ones(\Gamma)-2` is **poly-APX**-complete.

In particular, for every finite conservative $\Gamma \subseteq IS_{12}^3$, `W-Max Ones(\Gamma)-2` is completely classified as **PO**, **APX**-complete, or **poly-APX**-complete.

**Theorem 5 (Linear-Matroid Chain Extension for All of $IS_{10}$ and $IS_{12}$, and All Arity-$\le 6$ Languages).**
Let $\Gamma \subseteq IS_{10}$ be a finite $\Delta$-matroid constraint language (not necessarily conservative), and let $\mathcal{M}(\Gamma)$ be the finite family of all connected loopless matroid factors appearing in the Theorem 1 decompositions of nonempty relations in $\Gamma$.
1. If there exists a field $\mathbb{F}$ over which every matroid $M \in \mathcal{M}(\Gamma)$ is linearly representable, then there exists a fixed finite field $\mathbb{F}_q$ (depending only on $\Gamma$) over which every $M \in \mathcal{M}(\Gamma)$ is simultaneously linearly representable, and `W-Max Ones(\Gamma)-2` (even with arbitrary signed integer weights $w : V \to \mathbb{Z}$ and repeated variables in scopes) reduces in deterministic polynomial time to the **Minimum-Weight Linear Matroid Parity Base** problem over $\mathbb{F}_q$. By the deterministic strongly polynomial-time algorithm of Iwata and Kobayashi (*STOC 2017* / `arXiv:1905.13371` / *SIAM J. Comput.* **51**(2):STOC17-238–STOC17-280, 2022), `W-Max Ones(\Gamma)-2` is in **PO**.
2. **(Corollary 5.1 — Complete Arity-$\le 6$ Tractability in $IS_{10}$ and $IS_{12}$.)** Every loopless matroid on at most $6$ elements is linearly representable over the fixed $5$-element field $\mathbb{F}_5$. Consequently, for **every** finite $\Delta$-matroid constraint language $\Gamma \subseteq IS_{10}$ whose relations all have arity at most $6$, `W-Max Ones(\Gamma)-2` is in **PO**.

---

## 2. Self-Contained Plain-Basis Lemma for $IS_{10}$, $IS_{10}^m$, $IS_{12}$, and $IS_{12}^m$

Kuivinen (`konf.tex` Table `tab:bases`, L507–510 & footnote 5 L539–545, citing Creignou–Kolaitis–Zanuttini [CKZ05]) lists the plain bases of $IS_{10}, IS_{10}^m, IS_{12}, IS_{12}^m$. To eliminate any ambiguity between existential pp-definitions and quantifier-free conjunctions, we include a short, self-contained proof directly from the polymorphisms $f_{10}, f_{12}, h_m$.

**Lemma 2.1 (Plain Bases).**
Let $R \subseteq \{0, 1\}^n$ be a nonempty relation and let $m \ge 2$.
1. $R \in IS_{10} = \mathrm{Inv}(f_{10})$ if and only if $R$ is defined by a quantifier-free conjunction of constraints from $\{c_1, \mathrm{IMPL}\} \cup \{N_k \mid 1 \le k \le n\}$.
2. $R \in IS_{10}^m = \mathrm{Inv}(f_{10}, h_m)$ if and only if $R$ is defined by a quantifier-free conjunction of constraints from $\{c_1, \mathrm{IMPL}\} \cup \{N_k \mid 1 \le k \le m\}$.
3. $R \in IS_{12} = \mathrm{Inv}(f_{12})$ (resp. $R \in IS_{12}^m = \mathrm{Inv}(f_{12}, h_m)$) if and only if $R$ is defined by a quantifier-free conjunction of constraints from $\{c_1, EQ^2\} \cup \{N_k \mid 1 \le k \le n\}$ (resp. $\{c_1, EQ^2\} \cup \{N_k \mid 1 \le k \le m\}$).

*Proof.*
For the "if" directions, one checks directly on tuples that $c_1$, $EQ^2$, and $N_k$ ($k \ge 1$) are invariant under $f_{12}(x, y, z) = x \land (y \lor \lnot z)$ and $f_{10}(x, y, z) = x \land (y \lor z)$; $\mathrm{IMPL}$ is invariant under $f_{10}$; and $c_1, EQ^2, \mathrm{IMPL}$, and $N_k$ for $1 \le k \le m$ are invariant under $h_m$ (for $N_k$ with $k \le m$, if $m + 1$ tuples each have at least one $0$ among $k$ coordinates, then by the pigeonhole principle some coordinate has at least two $0$'s, so $h_m$ outputs $0$ at that coordinate). Conjunction preserves all polymorphisms.

For (1) ("only if"): assume $R \in \mathrm{Inv}(f_{10})$ is nonempty. Note that $f_{10}(x, y, y) = x \land y$, so $R$ is closed under coordinatewise $\land$. Let $\Phi$ be the conjunction of all clauses of types $c_1(x_i)$, $\mathrm{IMPL}(x_i, x_j)$ ($i \neq j$), and $N_k(x_{i_1}, \dots, x_{i_k})$ ($1 \le k \le n$) that hold on every tuple of $R$. Clearly $R \subseteq \mathrm{Sol}(\Phi)$. Take any $v \in \mathrm{Sol}(\Phi)$ and let $S := \{i \in [n] : v[i] = 1\}$.
- First, there exists $u \in R$ with $v \le u$ coordinatewise (i.e., $u[i] = 1$ for all $i \in S$): if $S = \emptyset$, take any $u \in R$; if $S \neq \emptyset$ and no such $u$ existed, then $N_{|S|}$ on $S$ would hold on all of $R$, contradicting $v \in \mathrm{Sol}(\Phi)$.
- Second, fix any $j \in [n] \setminus S$ (so $v[j] = 0$). We construct $w_j \in R$ with $w_j[j] = 0$ and $w_j[i] = 1$ for all $i \in S$.
  - If $S = \emptyset$, then since $c_1(x_j)$ does not hold on $v$, it cannot hold on all of $R$, so there exists $w_j \in R$ with $w_j[j] = 0$.
  - If $S = \{i_1, \dots, i_p\}$ with $p \ge 1$, then for each $r \in [p]$, since $v[i_r] = 1$ and $v[j] = 0$, the clause $\mathrm{IMPL}(x_{i_r}, x_j)$ fails on $v$ and therefore fails on some tuple $t_r \in R$, meaning $t_r[i_r] = 1$ and $t_r[j] = 0$. Define $w^{(1)} := t_1 \in R$ and recursively $w^{(r+1)} := f_{10}(u, w^{(r)}, t_{r+1}) = u \land (w^{(r)} \lor t_{r+1}) \in R$ for $r = 1, \dots, p-1$. By induction on $r$, $w^{(r)}[j] = 0$ (as $w^{(1)}[j] = t_{r+1}[j] = 0$) and $w^{(r)}[i_s] = 1$ for all $1 \le s \le r$ (as $u[i_s] = 1$). Set $w_j := w^{(p)} \in R$.
- Finally, because $R$ is closed under coordinatewise $\land$, the tuple $u \land \bigwedge_{j \notin S} w_j$ lies in $R$; it equals $1$ on $S$ and $0$ on $[n] \setminus S$, so it equals $v$. Hence $v \in R$, proving $R = \mathrm{Sol}(\Phi)$.

For (2) ("only if"): assume $R \in \mathrm{Inv}(f_{10}, h_m)$ and restrict $\Phi$ to use only $N_k$ with $1 \le k \le m$. Repeating the proof of (1), the only step requiring $N_k$ for $k > m$ was finding $u \in R$ with $u[i] = 1$ for all $i \in S$. We prove by induction on $|S|$ that every $S \subseteq [n]$ satisfying all valid $N_k$ ($1 \le k \le m$) admits $u_S \in R$ equal to $1$ on $S$. For $|S| \le m$, this holds because $N_{|S|}$ on $S$ is not valid on $R$. For $|S| > m$, pick $m + 1$ distinct indices $a_1, \dots, a_{m+1} \in S$. By induction, for each $r \in [m+1]$ there exists $u_r \in R$ equal to $1$ on $S \setminus \{a_r\}$. Then $u_S := h_m(u_1, \dots, u_{m+1}) \in R$ equals $1$ on every $i \in S$ (every $i \in S$ has $u_r[i] = 1$ for at least $m$ indices $r \in [m+1]$).

For (3) ("only if"): observe the Boolean identity
$$f_{12}\big(x, y, f_{12}(x, y, z)\big) = x \land \big(y \lor \lnot(x \land (y \lor \lnot z))\big) = x \land (y \lor z) = f_{10}(x, y, z).$$
(Check: if $x = 0$, both sides are $0$; if $x = 1, y = 1$, both sides are $1$; if $x = 1, y = 0$, $f_{12}(1, 0, z) = \lnot z$, so $f_{12}(1, 0, \lnot z) = z$.) Hence $IS_{12} \subseteq IS_{10}$ and $IS_{12}^m \subseteq IS_{10}^m$. Now let $R \in IS_{12}$ and suppose $\mathrm{IMPL}(x_i, x_j)$ holds on $R$ ($i \neq j$) while neither $x_i$ nor $x_j$ is constant on $R$. We claim $EQ^2(x_i, x_j)$ holds on $R$. Indeed, if some $t_2 \in R$ had $(t_2[i], t_2[j]) = (0, 1)$, then choosing $t_1 \in R$ with $t_1[i] = 1$ (hence $t_1[j] = 1$) and $t_3 \in R$ with $t_3[j] = 0$ (hence $t_3[i] = 0$), the tuple $w := f_{12}(t_1, t_3, t_2) \in R$ satisfies $w[i] = f_{12}(1, 0, 0) = 1$ and $w[j] = f_{12}(1, 0, 1) = 0$, contradicting $\mathrm{IMPL}(x_i, x_j)$. On constant coordinates, $\mathrm{IMPL}(x_i, x_j)$ is redundant given $c_0 = N_1$ and $c_1$. Thus every $\mathrm{IMPL}$ in $\Phi$ can be replaced by $EQ^2$, $c_0$, or $c_1$. $\square$

---

## 3. Proof of Theorem 1 (Structure Theorem for ALL $\Delta$-Matroids in $IS_{10}$ and $IS_{12}$)

### 3.1 Sufficiency (All Factors Are $\Delta$-Matroids in $IS_{10}$)

First verify that a Cartesian product $R_1 \times R_2$ is a $\Delta$-matroid relation iff both $R_1$ and $R_2$ are $\Delta$-matroid relations (every step flips a coordinate in either factor independently). Clearly $c_0$, $c_1$, and $EQ^2$ are $\Delta$-matroids in $IS_{12}^2 \subseteq IS_{10}^2$.

- **Implication stars $Q_r$ ($r \ge 2$):** Recall $Q_r = \{\mathbf{0}, \mathbf{e}_r\} \cup \{\mathbf{e}_i + \mathbf{e}_r : i \in [r-1]\}$. Note that $Q_r(x_1, \dots, x_{r-1}, y) \iff \bigwedge_{i=1}^{r-1} \mathrm{IMPL}(x_i, y) \land \bigwedge_{1 \le i < j \le r-1} N_2(x_i, x_j) \in IS_{10}^2 \subseteq IS_{10}^m$ (and $Q_r \notin IS_{12}$ because $x_1 \le y$ strictly). To verify the two-step axiom, let $x, y \in Q_r$ be distinct:
  - If $d_H(x, y) = 1$, the single step $x \oplus i = y \in Q_r$ succeeds immediately.
  - If $d_H(x, y) = 2$, the two differing coordinates $\{i, j\}$ satisfy $x \oplus \{i, j\} = y \in Q_r$, so every step $x \oplus i$ is completed by $j$.
  - Can $d_H(x, y) \ge 3$? Every tuple of $Q_r$ differs from $\mathbf{e}_r$ in at most $1$ coordinate, so by the triangle inequality $d_H(x, y) \le d_H(x, \mathbf{e}_r) + d_H(\mathbf{e}_r, y) \le 2$ for ALL $x, y \in Q_r$!
  Hence $Q_r$ is always a $\Delta$-matroid relation.
- **Matroid independence systems $I(M)$:** Let $M = (E, \mathcal{I})$ be a matroid. First, $I(M) = \bigwedge_{C \in \mathcal{C}(M)} N_{|C|}(C)$ where $\mathcal{C}(M)$ is the set of circuits of $M$, so $I(M) \in IS_{12}$ (and $I(M) \in IS_{12}^m$ whenever every circuit has size $\le m$). Second, let $X, Y \in \mathcal{I}$ and $u \in X \triangle Y$:
  - If $u \in X \setminus Y$, then $X \triangle \{u\} = X \setminus \{u\} \in \mathcal{I}$ by downward closure (a 1-step move!).
  - If $u \in Y \setminus X$: if $X \cup \{u\} \in \mathcal{I}$, a 1-step move works. Otherwise $X \cup \{u\}$ contains a unique fundamental circuit $C$ with $u \in C \subseteq X \cup \{u\}$. Since $Y \in \mathcal{I}$, $C \not\subseteq Y$, so there exists $v \in C \setminus Y \subseteq X \setminus Y \subseteq X \triangle Y$ with $v \neq u$. Removing $v$ breaks the unique circuit $C$ in $X \cup \{u\}$, so $X \triangle \{u, v\} = (X \cup \{u\}) \setminus \{v\} \in \mathcal{I}$!
  Hence $I(M)$ is a $\Delta$-matroid relation.

### 3.2 Necessity (Decomposition of Any Nonempty $\Delta$-Matroid $R \in IS_{10}$)

Let $R \subseteq \{0, 1\}^n$ be a nonempty $\Delta$-matroid relation in $IS_{10}$ (or $IS_{10}^m$).

**Lemma 3.1 (Removal of Constant Coordinates).**
Let $C_0 := \{i \in [n] : \forall t \in R, t[i] = 0\}$, $C_1 := \{i \in [n] : \forall t \in R, t[i] = 1\}$, and $U := [n] \setminus (C_0 \cup C_1)$. Then $R \cong \big(\prod_{i \in C_0} c_0\big) \times \big(\prod_{i \in C_1} c_1\big) \times R|_{U}$, where $R_U := R|_{U}$ is a nonempty $\Delta$-matroid relation on $U$ with no constant coordinates, defined by a quantifier-free conjunction of $\mathrm{IMPL}(x_i, x_j)$ ($i, j \in U$ distinct) and $N_k(x_{i_1}, \dots, x_{i_k})$ ($i_1, \dots, i_k \in U$ distinct, $k \ge 2$, and $k \le m$ if $R \in IS_{10}^m$). In particular:
- $\mathbf{0}_U \in R_U$; and
- if $t \in R_U$ and $t' \le t$ (coordinatewise) satisfies every $\mathrm{IMPL}$ valid on $R_U$, then $t' \in R_U$.

*Proof.*
Since $R \neq \emptyset$, $C_0 \cap C_1 = \emptyset$ and the Cartesian factorization is immediate; $R_U$ inherits the two-step axiom because tuples in $R$ agree on $C_0 \cup C_1$. By Lemma 2.1, $R$ is defined by a conjunction $\Phi$ of $c_1$, $\mathrm{IMPL}$, and $N_k$ ($k \ge 1$; $k \le m$ if $R \in IS_{10}^m$). Substituting $x_i = 0$ for $i \in C_0$ and $x_i = 1$ for $i \in C_1$ into $\Phi$:
- $c_1(x_i)$ and $N_1(x_i)$ only affect $C_0 \cup C_1$ (by definition of $U$);
- $\mathrm{IMPL}(x_i, x_j)$ with $i \in C_0$ or $j \in C_1$ becomes trivially true; if $i \in C_1$ then $j \in C_1$; if $j \in C_0$ then $i \in C_0$; so every surviving $\mathrm{IMPL}$ lies entirely in $U$;
- $N_k$ touching $C_0$ becomes trivially true; $N_k$ on $C_1 \cup U$ shrinks to $N_{k'}$ on $U$ with $k' \le k$, and necessarily $k' \ge 2$ (as $k' = 0$ contradicts $R \neq \emptyset$ and $k' = 1$ contradicts $U \cap C_0 = \emptyset$).
Because every surviving clause is $\mathrm{IMPL}$ or $N_{k'}$ ($k' \ge 2$), $\mathbf{0}_U$ satisfies every clause (so $\mathbf{0}_U \in R_U$), and decreasing any coordinates of $t \in R_U$ preserves every $N_{k'}$, so any $t' \le t$ obeying all valid $\mathrm{IMPL}$s lies in $R_U$. $\square$

If $U = \emptyset$, Theorem 1 holds trivially. Assume $U \neq \emptyset$, and define the **implication digraph** $D = (U, A)$ by
$$(i, j) \in A \iff i \neq j \;\text{ and }\; \forall t \in R_U,\; t[i] \le t[j].$$
Note that $D$ is transitive: if $(i, j), (j, k) \in A$ with $i \neq k$, then $(i, k) \in A$.

**Lemma 3.2 (Structure of the Implication Digraph $D$).**
Every vertex $i \in U$ has out-degree $\deg_D^+(i) \le 1$. Consequently, every weakly connected component of $D$ is one of:
(a) an isolated vertex $\{v\}$ (no incident arcs);
(b) a $2$-cycle $\{a, b\}$ with arcs $(a, b), (b, a) \in A$ and no other arcs incident to $\{a, b\}$; or
(c) an in-star $S_b = A_b \cup \{b\}$ with $|A_b| \ge 1$, arcs $\{(a, b) : a \in A_b\}$, and no other arcs incident to $S_b$.

*Proof.*
Suppose for contradiction that $(i, j), (i, k) \in A$ with $j \neq k$ (and $i \notin \{j, k\}$). Since $i \notin C_0$, there exists $t \in R_U$ with $t[i] = 1$, which forces $t[j] = t[k] = 1$. Since $\mathbf{0}_U \in R_U$ (Lemma 3.1), $s := \mathbf{0}_U \oplus i$ is a step from $\mathbf{0}_U$ to $t$. Because $s[i] = 1$ and $s[j] = s[k] = 0$, we have $s \notin R_U$. For any second step $s \oplus l$ ($l \in \mathrm{supp}(t) \setminus \{i\}$) from $s$ to $t$, at least one of $j, k$ differs from $l$, so $(s \oplus l)[i] = 1$ while at least one of $(s \oplus l)[j], (s \oplus l)[k]$ remains $0$; thus $s \oplus l \notin R_U$ for every $l$, violating the two-step axiom. Hence $\deg_D^+(i) \le 1$ for all $i \in U$.

Now consider any weakly connected component $K$ of $D$:
- If $K$ contains a directed cycle, the cycle must have length $2$, say $\{a, b\}$ with $(a, b), (b, a) \in A$ (a cycle of length $\ge 3$ contains $a \to b \to c$ with distinct $a, b, c$, giving $a \to c$ by transitivity and $\deg_D^+(a) \ge 2$, impossible). No arc can leave $\{a, b\}$ since $\deg_D^+(a) = \deg_D^+(b) = 1$; and no arc $(c, a)$ with $c \notin \{a, b\}$ can enter $\{a, b\}$, since transitivity with $(a, b)$ would yield $(c, b)$ and $\deg_D^+(c) \ge 2$. Thus $K = \{a, b\}$ is of type (b).
- Otherwise $K$ is acyclic. Then $K$ has no directed path $x \to y \to z$ of length $2$ (else transitivity gives $x \to z$ and $\deg_D^+(x) \ge 2$). Hence every vertex in $K$ has either out-degree $0$ (a sink) or in-degree $0$ and out-degree $1$ (a leaf pointing to a unique sink). Since $K$ is weakly connected, $K$ has a unique sink $b$ (either isolated, type (a), or an in-star $A_b \cup \{b\}$ with $|A_b| \ge 1$, type (c)). $\square$

**Lemma 3.3 (Factorization of $2$-Cycles and In-Stars).**
1. Every $2$-cycle component $\{a, b\}$ of $D$ factors out of $R_U$: $R_U \cong EQ^2 \times R_U|_{U \setminus \{a, b\}}$.
2. Every in-star component $S_b = A_b \cup \{b\}$ of $D$ factors out of $R_U$: $R_U \cong Q_{|S_b|} \times R_U|_{U \setminus S_b}$.

*Proof.*
For (1): since $a \in U$, pick $t^* \in R_U$ with $t^*[a] = 1$ (hence $t^*[b] = 1$). Let $u := \mathbf{e}_a + \mathbf{e}_b \le t^*$. Because no arc of $D$ leaves $\{a, b\}$, $u$ satisfies every arc of $D$; by Lemma 3.1, $u \in R_U$. Now let $t \in R_U$ be arbitrary:
- If $t[a] = t[b] = 1$, then $t \oplus \{a, b\} \le t$ satisfies every arc of $D$ (no arc enters $\{a, b\}$ from outside), so $t \oplus \{a, b\} \in R_U$.
- If $t[a] = t[b] = 0$, consider the step $s := t \oplus a$ from $t$ to $u$. Since $s[a] = 1 \neq 0 = s[b]$, $s \notin R_U$. Any second step $s \oplus l$ from $s$ to $u$ with $l \neq b$ still has $[a] = 1$ and $[b] = 0$, hence $\notin R_U$. By the two-step axiom, $l = b$ must succeed, so $t \oplus \{a, b\} \in R_U$.
Thus $t$ can flip $\{a, b\}$ freely between $(0, 0)$ and $(1, 1)$ independently of $U \setminus \{a, b\}$, giving $R_U \cong EQ^2 \times R_U|_{U \setminus \{a, b\}}$.

For (2): first we prove that for any distinct $a_1, a_2 \in A_b$, no $t \in R_U$ satisfies $t[a_1] = t[a_2] = 1$. Suppose otherwise; then $t[b] = 1$ as well. Consider the step $s := t \oplus b$ from $t$ to $\mathbf{0}_U \in R_U$. Since $s[a_1] = s[a_2] = 1$ and $s[b] = 0$, $s \notin R_U$, and any single flip $s \oplus l$ towards $\mathbf{0}_U$ leaves at least one of $a_1, a_2$ at $1$ while $b$ remains $0$, so $s \oplus l \notin R_U$, contradicting the two-step axiom. Hence for every $t \in R_U$, $t|_{S_b} \in Q_{S_b} := \{\mathbf{0}_{S_b}, \mathbf{e}_b\} \cup \{\mathbf{e}_a + \mathbf{e}_b : a \in A_b\}$.

Next, for each $a \in A_b$, pick $t^* \in R_U$ with $t^*[a] = 1$ (so $t^*[b] = 1$). Then $u_a := \mathbf{e}_a + \mathbf{e}_b \le t^*$ satisfies every arc of $D$ (the only arc leaving $\{a, b\}$ is $(a, b)$), so $u_a \in R_U$ by Lemma 3.1. Now let $t \in R_U$ be arbitrary, and let $t_0 \le t$ be obtained by setting every coordinate of $S_b$ to $0$. Because no arc of $D$ enters $S_b$ from $U \setminus S_b$, $t_0$ satisfies every arc of $D$, so $t_0 \in R_U$.
- For every $a \in A_b$, $s := t_0 \oplus a$ is a step from $t_0$ to $u_a$ with $s[a] = 1, s[b] = 0$, so $s \notin R_U$. Any second step $s \oplus l$ towards $u_a$ with $l \neq b$ keeps $[a] = 1, [b] = 0$, hence $\notin R_U$. By the two-step axiom, $t_0 \oplus \{a, b\} \in R_U$.
- Picking any $a \in A_b$ (as $|A_b| \ge 1$) and setting coordinate $a$ to $0$ in $t_0 \oplus \{a, b\}$ yields $t_0 \oplus b \le t_0 \oplus \{a, b\}$, which satisfies every arc of $D$ (since $a$ has in-degree $0$ in $D$), so $t_0 \oplus b \in R_U$.
Therefore, every $q \in Q_{S_b}$ combines freely with $t|_{U \setminus S_b}$ inside $R_U$, proving $R_U \cong Q_{|S_b|} \times R_U|_{U \setminus S_b}$. $\square$

**Lemma 3.4 (Isolated Vertices Form a Loopless Matroid).**
Let $W \subseteq U$ be the set of isolated vertices of $D$. Then $R_W := R_U|_{W}$ is the independent-set relation $I(M)$ of a loopless matroid $M = (W, \mathcal{I})$ (and if $R \in IS_{10}^m$, every circuit of $M$ has size at most $m$).

*Proof.*
By repeated application of Lemma 3.3, $R_U \cong F \times R_W$, where $F$ is a Cartesian product of $EQ^2$ and $Q_r$ factors, so $\mathbf{0}_{U \setminus W} \in F$. Consequently, $x \in R_W \iff (\mathbf{0}_{U \setminus W}, x) \in R_U$. Substituting $0$ for every coordinate in $U \setminus W$ into the defining conjunction of $R_U$ from Lemma 3.1:
- every $\mathrm{IMPL}(i, j)$ in that conjunction belongs to $A$, so $i, j \notin W$ (as $W$ consists of isolated vertices of $D$), hence becomes $0 \le 0$ (trivially true);
- every $N_k$ touching $U \setminus W$ becomes trivially true;
- the surviving clauses are purely $N_k$ clauses on $W$ ($k \ge 2$, and $k \le m$ if $R \in IS_{10}^m$).

Define $\mathcal{I} := \{S \subseteq W : \chi_S \in R_W\}$. We verify the matroid independence axioms:
- **(I1) Nonemptiness:** $\emptyset \in \mathcal{I}$ since $\mathbf{0}_W \in R_W$.
- **(I2) Hereditary (downward closure):** Since $R_W$ is a conjunction of $N_k$ clauses, $A \subseteq B \in \mathcal{I} \implies A \in \mathcal{I}$. Also $M$ is loopless because $W \cap C_0 = \emptyset$ and (I2) implies $\{e\} \in \mathcal{I}$ for all $e \in W$.
- **(I3) Augmentation:** Let $I, J \in \mathcal{I}$ with $|I| < |J|$. Consider the family
  $$\mathcal{J} := \{J' \in \mathcal{I} : J' \subseteq I \cup J \;\text{ and }\; |J'| = |I| + 1\}.$$
  By (I2), any $(|I| + 1)$-element subset of $J$ lies in $\mathcal{J}$, so $\mathcal{J} \neq \emptyset$. Choose $J^* \in \mathcal{J}$ maximizing $|I \cap J^*|$.
  - If $I \subsetneq J^*$, then $J^* = I \cup \{y\}$ where $y \in J^* \setminus I \subseteq (I \cup J) \setminus I = J \setminus I$, and we are done.
  - Suppose for contradiction that $I \not\subseteq J^*$, and pick $x \in I \setminus J^*$. Since $R_W$ is a $\Delta$-matroid relation, consider stepping from $J^*$ to $I$ at $x \in I \triangle J^*$:
    - If $J^* \cup \{x\} \in \mathcal{I}$: since $|J^*| = |I| + 1 > |I|$, pick any $w \in J^* \setminus I$; then $J^{**} := (J^* \cup \{x\}) \setminus \{w\} \in \mathcal{I}$ by (I2), satisfies $J^{**} \subseteq I \cup J$ and $|J^{**}| = |I| + 1$, and has $|I \cap J^{**}| = |I \cap J^*| + 1$, contradicting maximality of $|I \cap J^*|$.
    - If $J^* \cup \{x\} \notin \mathcal{I}$: by the two-step axiom from $J^*$ to $I$, there exists $y \in (J^* \cup \{x\}) \triangle I = \big(I \setminus (J^* \cup \{x\})\big) \cup (J^* \setminus I)$ such that $(J^* \cup \{x\}) \triangle \{y\} \in \mathcal{I}$. If $y \in I \setminus (J^* \cup \{x\})$, then $J^* \cup \{x, y\} \in \mathcal{I}$, so $J^* \cup \{x\} \in \mathcal{I}$ by (I2), contradiction. Hence $y \in J^* \setminus I$, so $J^{**} := (J^* \cup \{x\}) \setminus \{y\} \in \mathcal{I}$ satisfies $J^{**} \subseteq I \cup J$, $|J^{**}| = |I| + 1$, and $|I \cap J^{**}| = |I \cap J^*| + 1$, again contradicting maximality.

Thus $M = (W, \mathcal{I})$ is a loopless matroid. Every circuit $C$ of $M$ is a minimal dependent set; since $R_W$ is defined by $N_k$ clauses ($k \le m$ if $R \in IS_{10}^m$), $C$ violates some defining clause $N_k(S)$, so $S \subseteq C$ is dependent and by minimality $C = S$, giving $|C| = k \le m$. Finally, decomposing $M = M_1 \oplus \dots \oplus M_q$ into its connected components decomposes $R_W = I(M) \cong \prod_{j=1}^q I(M_j)$. If $R \in IS_{12}$, then by Lemma 2.1(3) no strict implications exist on $U$, so $D$ has no in-star components and no $Q_r$ factors appear. This completes the proof of Theorem 1. $\square$

---

## 4. Proof of Theorem 2 (Rank-2 Collapse for $IS_{10}^3$ and $IS_{12}^3$)

Let $M = (E, \mathcal{I})$ be a connected loopless matroid with rank function $r : 2^E \to \mathbb{N}$ and closure operator $\mathrm{cl}(X) := \{e \in E : r(X \cup \{e\}) = r(X)\}$, such that every circuit of $M$ has size at most $3$.

Suppose for contradiction that $r(M) \ge 3$, and let $B \subseteq E$ be a basis of $M$ ($|B| = r(M) \ge 3$). For each $f \in E \setminus B$, let $C(f, B)$ denote the unique fundamental circuit of $f$ with respect to $B$. Because $M$ is loopless and every circuit has size at most $3$, we have $|C(f, B)| \in \{2, 3\}$ for every $f \in E \setminus B$.

Define the undirected graph $G_B = (B, E_B)$ on vertex set $B$ where $\{b_1, b_2\} \in E_B$ ($b_1 \neq b_2$) if and only if there exists $f \in E \setminus B$ with $C(f, B) = \{f, b_1, b_2\}$.

**Claim 4.1.** *The graph $G_B$ is connected.*

*Proof.*
Suppose $B = B_1 \sqcup B_2$ is a bipartition into nonempty sets $B_1, B_2$ with no edges of $G_B$ crossing between $B_1$ and $B_2$. Set
$$E_1 := B_1 \cup \{f \in E \setminus B : C(f, B) \subseteq B_1 \cup \{f\}\}, \qquad E_2 := B_2 \cup \{f \in E \setminus B : C(f, B) \subseteq B_2 \cup \{f\}\}.$$
For every $f \in E \setminus B$: if $|C(f, B)| = 2$, then $C(f, B) \cap B$ is a singleton lying in either $B_1$ or $B_2$; if $|C(f, B)| = 3$, then $C(f, B) \cap B = \{b_1, b_2\}$ is an edge of $G_B$, so $b_1$ and $b_2$ lie in the same part $B_1$ or $B_2$. Since $C(f, B)$ is unique, $E = E_1 \sqcup E_2$ is a partition into nonempty sets with $E_1 \subseteq \mathrm{cl}(B_1)$ and $E_2 \subseteq \mathrm{cl}(B_2)$, so $r(E_1) = |B_1|$, $r(E_2) = |B_2|$, and $r(E_1) + r(E_2) = |B| = r(E)$.

We show $r(X \cup Y) = r(X) + r(Y)$ for all $X \subseteq E_1$ and $Y \subseteq E_2$:
- By submodularity on $E_1 \cup Y$ and $E_2$: $r(E_1 \cup Y) + r(E_2) \ge r(E_1 \cup E_2) + r(Y) = r(E_1) + r(E_2) + r(Y)$, so $r(E_1 \cup Y) \ge r(E_1) + r(Y)$.
- By submodularity on $X \cup Y$ and $E_1$: $r(X \cup Y) + r(E_1) \ge r(E_1 \cup Y) + r(X) \ge r(E_1) + r(Y) + r(X)$, hence $r(X \cup Y) \ge r(X) + r(Y)$.
- Subadditivity gives $r(X \cup Y) \le r(X) + r(Y)$, so $r(X \cup Y) = r(X) + r(Y)$.
Hence $M = (M|_{E_1}) \oplus (M|_{E_2})$, contradicting that $M$ is connected. $\square$

Since $G_B$ is connected and $|B| \ge 3$, $G_B$ contains a $2$-edge path $b_1 - b_2 - b_3$ on three distinct elements $b_1, b_2, b_3 \in B$. Thus there exist $f_1, f_2 \in E \setminus B$ with
$$C_1 := C(f_1, B) = \{f_1, b_1, b_2\}, \qquad C_2 := C(f_2, B) = \{f_2, b_2, b_3\}.$$
Note $f_1 \neq f_2$ because $C(f, B)$ is uniquely determined by $f$ and $\{b_1, b_2\} \neq \{b_2, b_3\}$. Applying the matroid circuit elimination axiom to $C_1, C_2$ at $b_2 \in C_1 \cap C_2$, there exists a circuit $C_3 \subseteq (C_1 \cup C_2) \setminus \{b_2\} = \{f_1, f_2, b_1, b_3\}$. We verify that all four $3$-element subsets of $\{f_1, f_2, b_1, b_3\}$ are independent:
1. $\{f_1, b_1, b_3\} \subseteq B \cup \{f_1\}$: the unique circuit in $B \cup \{f_1\}$ is $\{f_1, b_1, b_2\} \not\subseteq \{f_1, b_1, b_3\}$, so $\{f_1, b_1, b_3\} \in \mathcal{I}$.
2. $\{f_2, b_1, b_3\} \subseteq B \cup \{f_2\}$: symmetrically, $\{f_2, b_1, b_3\} \in \mathcal{I}$.
3. $\{f_1, f_2, b_1\}$: suppose dependent. Since $\{f_1, b_1\} \subseteq \{f_1, b_1, b_3\} \in \mathcal{I}$, we have $f_2 \in \mathrm{cl}(\{f_1, b_1\})$. Because $f_1 \in \mathrm{cl}(\{b_1, b_2\})$, this implies $f_2 \in \mathrm{cl}(\{b_1, b_2\})$. Since $C_2 = \{f_2, b_2, b_3\}$ is a circuit, $b_3 \in \mathrm{cl}(\{f_2, b_2\}) \subseteq \mathrm{cl}(\{b_1, b_2\})$, contradicting the independence of $\{b_1, b_2, b_3\} \subseteq B$.
4. $\{f_1, f_2, b_3\}$: symmetric to (3) upon swapping $(f_1, b_1) \leftrightarrow (f_2, b_3)$.

Therefore $C_3 = \{f_1, f_2, b_1, b_3\}$ is a circuit of size $4$, contradicting the hypothesis that all circuits have size $\le 3$. Thus $r(M) \le 2$.

Finally, classify connected loopless matroids of rank $\le 2$:
- Since $M$ is loopless and $E \neq \emptyset$, $r(M) \in \{1, 2\}$.
- If $r(M) = 1$: every singleton is independent and every pair is dependent, so $M = U_{1, |E|}$.
- If $r(M) = 2$: define $e \sim f \iff (e = f \text{ or } \{e, f\} \notin \mathcal{I})$. Since $M$ is loopless, circuit elimination makes $\sim$ an equivalence relation on $E$; let $P_1, \dots, P_k$ be its equivalence classes (parallel classes). Because $r(M) = 2$, $k \ge 2$; if $k = 2$, then $M = U_{1, |P_1|} \oplus U_{1, |P_2|}$ would be disconnected, so $k \ge 3$. A subset $S \subseteq E$ is independent iff $|S| \le 2$ and no two elements of $S$ lie in the same $P_i$, i.e., $M = M(P_1, \dots, P_k)$.

For Kuivinen's relation $R(x, y, z, w) \iff N_3(y, z, w) \land N_3(x, z, w) \land N_2(x, y)$: the forbidden sets are precisely $\{x, y\}$ and every triple not already containing $\{x, y\}$ (namely $\{x, z, w\}$ and $\{y, z, w\}$), so $S \subseteq \{x, y, z, w\}$ is allowed iff $|S| \le 2$ and $|S \cap \{x, y\}| \le 1$, which is $I(M(\{x, y\}, \{z\}, \{w\}))$ ($1 + 4 + (2 \cdot 1 + 2 \cdot 1 + 1 \cdot 1) = 10$ tuples). This completes the proof of Theorem 2. $\square$

---

## 5. Proof of Theorem 3 (Exact Matching Reduction & Dichotomy for $IS_{10}^3$ and $IS_{12}^3$)

### 5.1 Uniform Port Interface and Simple-Graph Matching Gadgets

Let $\Gamma \subseteq IS_{10}^3$ be a finite $\Delta$-matroid constraint language, and let $I = (V, C, w)$ be an instance of `W-Max Ones(\Gamma)-2` with arbitrary integer weights $w : V \to \mathbb{Z}$ (generalizing $w : V \to \mathbb{N}$).

1. **Empty relation check:** If any constraint $(R_c, s_c) \in C$ has $R_c = \emptyset$, return **INFEASIBLE**.
2. **Factor decomposition:** Since $\Gamma$ is finite, precompute for every nonempty $R \in \Gamma$ its Theorem 1–2 Cartesian decomposition into factors from the six families $c_0, c_1, EQ^2, U_{1, d}$ ($d \ge 1$), $Q_r$ ($r \ge 2$), and $M(P_1, \dots, P_k)$ ($k \ge 3$). Replace each constraint $(R_c, s_c) \in C$ by the corresponding list of factor constraints on the respective sub-tuples of $s_c$, obtaining an equivalent instance $(V, C', w)$. Because each scope position $j \in [\mathrm{arity}(R_c)]$ lands in exactly one Cartesian factor, the total occurrence count $\mathrm{occ}(v)$ of every variable $v \in V$ in $C'$ equals its occurrence count in $C$ (hence $\mathrm{occ}(v) \le 2$). Repeated variables inside a single constraint scope are preserved as distinct scope positions.
3. **Zero-occurrence variables:** For each $v \in V$ with $\mathrm{occ}(v) = 0$, set $s^*(v) = 1$ if $w(v) > 0$ and $s^*(v) = 0$ if $w(v) \le 0$; record $W_0 := \sum_{v : \mathrm{occ}(v) = 0} \max(0, w(v))$, and set $V_+ := \{v \in V : \mathrm{occ}(v) \in \{1, 2\}\}$.

We now construct a **simple undirected weighted graph** $G = (V(G), E(G), \omega)$ together with a subset $R_{\mathrm{req}} \subseteq V(G)$ of *required* vertices.

**Port and Gadget Specification.** For each factor constraint $c \in C'$ of arity $r_c$, create $r_c$ distinct **port vertices** $P_c = \{p_{c, 1}, \dots, p_{c, r_c}\}$ (one per scope position of $c$, even if the same variable occupies two positions of $c$), and place all of $P_c$ into $R_{\mathrm{req}}$. Construct a disjoint internal gadget $H_c = (P_c \sqcup I_c, E_c)$ with required internal subset $R_c \subseteq I_c$ (added to $R_{\mathrm{req}}$) as follows:

| Factor Type | Internal Vertices $I_c$ | Required Internal $R_c$ | Internal Edges $E_c$ |
| :--- | :--- | :--- | :--- |
| $c_0(x_1)$ | $\emptyset$ | $\emptyset$ | $\emptyset$ |
| $c_1(x_1)$ | $\{a_c\}$ | $\{a_c\}$ | $\{(p_{c,1}, a_c)\}$ |
| $EQ^2(x_1, x_2)$ | $\{a_c, b_c\}$ | $\{a_c, b_c\}$ | $\{(p_{c,1}, a_c), (a_c, b_c), (b_c, p_{c,2})\}$ |
| $U_{1, d}(x_1, \dots, x_d)$ | $\{a_c\}$ | $\emptyset$ | $\{(p_{c,i}, a_c) : i \in [d]\}$ |
| $Q_r(x_1, \dots, x_{r-1}, y)$ | $\{a_c, b_c\}$ | $\{b_c\}$ | $\{(p_{c,i}, a_c) : i \in [r-1]\} \cup \{(a_c, b_c), (b_c, p_{c,r})\}$ |
| $M(P_1, \dots, P_k)$ ($k \ge 3$) | $A_c \sqcup D_c$, $|A_c| = k$, $|D_c| = k - 2$ | $D_c$ | $\{(p_{c,j}, a_{c,i}) : i \in [k], j \in P_i\} \cup (A_c \times D_c)$ |

**Lemma 5.1 (Exact Gadget Realizability).**
For each of the six factor types with factor relation $R_{\mathrm{fac}} \subseteq \{0, 1\}^{r_c}$, a subset $S \subseteq P_c$ satisfies $\chi_S \in R_{\mathrm{fac}}$ **if and only if** there exists a matching $M_c \subseteq E_c$ such that $V(M_c) \cap P_c = S$ and $R_c \subseteq V(M_c)$. Moreover, every edge in $E_c$ has at least one endpoint in $I_c$ (no direct port-to-port edges).

*Proof.*
- $c_0$: $E_c = \emptyset$, so $M_c = \emptyset$ and $S = \emptyset$ uniquely ($\chi_\emptyset = (0)$).
- $c_1$: $a_c \in R_c$ has unique neighbor $p_{c,1}$, so $M_c = \{(p_{c,1}, a_c)\}$ and $S = \{p_{c,1}\}$ uniquely ($\chi_S = (1)$).
- $EQ^2$: to saturate $R_c = \{a_c, b_c\}$ in the path $p_{c,1} - a_c - b_c - p_{c,2}$, either $(a_c, b_c) \in M_c$ (forcing $S = \emptyset$) or $(a_c, b_c) \notin M_c$, forcing $(p_{c,1}, a_c), (b_c, p_{c,2}) \in M_c$ ($S = \{p_{c,1}, p_{c,2}\}$).
- $U_{1, d}$: $E_c$ is a star centered at optional vertex $a_c$, so matchings saturate $\emptyset$ or any single port $\{p_{c,i}\}$.
- $Q_r$: to saturate $b_c \in R_c$, either $(a_c, b_c) \in M_c$ (occupying $a_c$ and leaving $p_{c, r}$ unmatched, so $S = \emptyset$) or $(b_c, p_{c, r}) \in M_c$ (matching $p_{c, r}$ and leaving optional vertex $a_c$ free to match either nothing or one $p_{c, i}$ with $i \in [r-1]$, giving $S = \{p_{c, r}\}$ or $S = \{p_{c, i}, p_{c, r}\}$). These are precisely the tuples of $Q_r$.
- $M(P_1, \dots, P_k)$ ($k \ge 3$): write $A_c = \{a_{c,1}, \dots, a_{c,k}\}$ and $D_c = \{d_{c,1}, \dots, d_{c,k-2}\}$. Because every port $p_{c,j}$ with $j \in P_i$ has unique neighbor $a_{c,i}$ in $E_c$, any matching $M_c \subseteq E_c$ with $V(M_c) \cap P_c = S$ must satisfy $|S \cap P_i| \le 1$ for every $i \in [k]$, and matches $|S|$ distinct vertices of $A_c$ to $S$. The remaining $k - |S|$ vertices of $A_c$ are available to saturate $D_c$. Since $A_c \times D_c$ is complete bipartite with $|D_c| = k - 2$, $D_c$ can be matched into the remaining vertices of $A_c$ iff $k - |S| \ge k - 2 \iff |S| \le 2$.

No edge of $E_c$ connects two ports in any of the six gadgets. $\square$

*(Remark: for Kuivinen's $4$-ary relation $R = M(\{x, y\}, \{z\}, \{w\})$, the general construction uses $|A_c| = 3$ and $|D_c| = 1$, i.e., $4$ internal vertices and $7$ internal edges.)*

**Variable Edges and Weights.** For every $v \in V_+$:
- If $\mathrm{occ}(v) = 2$, let $p_1(v), p_2(v)$ be its two distinct port vertices (even if both belong to the same constraint $c$, they correspond to distinct scope positions so $p_1(v) \neq p_2(v)$); add the *variable edge* $e_v := (p_1(v), p_2(v))$.
- If $\mathrm{occ}(v) = 1$, let $p_1(v)$ be its unique port vertex; introduce a fresh optional vertex $q_v \notin R_{\mathrm{req}}$, and add the *variable edge* $e_v := (p_1(v), q_v)$.

Because every internal edge in $E_{\mathrm{int}} := \bigsqcup_{c \in C'} E_c$ has an endpoint in $\bigsqcup_c I_c$ whereas variable edges connect disjoint pairs of ports / $q_v$'s, **$G$ is strictly a simple undirected graph** (zero self-loops and zero parallel edges). Its size is $|V(G)| \le (2M + 1)|C'| + |V|$ and $|E(G)| \le M^2 |C'| + |V|$, polynomial (in fact linear) in the input size since $M = \max_{R \in \Gamma} \mathrm{arity}(R)$ is constant.

Set
$$S_{\mathrm{abs}} := \sum_{v \in V_+} |w(v)|, \qquad B := 1 + 2 S_{\mathrm{abs}} \ge 1.$$
Define a vertex bonus $\beta : V(G) \to \mathbb{Z}$ by $\beta(p_1(v)) := w(v)$ for every $v \in V_+$, and $\beta(u) := 0$ for all other vertices (including $p_2(v)$, $q_v$, and all internal vertices). Assign integer edge weights $\omega : E(G) \to \mathbb{Z}$ by:
$$\omega(e) := \begin{cases} B \cdot (\mathbf{1}_{u \in R_{\mathrm{req}}} + \mathbf{1}_{z \in R_{\mathrm{req}}}) + \beta(u) + \beta(z) & \text{if } e = (u, z) \in E_{\mathrm{int}}, \\ B \cdot (\mathbf{1}_{u \in R_{\mathrm{req}}} + \mathbf{1}_{z \in R_{\mathrm{req}}}) & \text{if } e = e_v = (u, z) \text{ for some } v \in V_+. \end{cases}$$
(Note that every edge weight is non-negative: if $e \in E_{\mathrm{int}}$ is incident to $p_1(v) \in R_{\mathrm{req}}$, then $\omega(e) \ge B - |w(v)| \ge 1 + S_{\mathrm{abs}} > 0$; all other edges have $\omega(e) \ge 0$.)

**Lemma 5.2 (Exact Correspondence Between Matchings and Solutions).**
Let $\omega^*$ be the maximum weight of a matching in $(G, \omega)$.
1. $I$ is feasible **if and only if** $\omega^* \ge B |R_{\mathrm{req}}| - S_{\mathrm{abs}}$.
2. When $I$ is feasible, every maximum-weight matching $M^*$ of $(G, \omega)$ saturates all of $R_{\mathrm{req}}$, induces an optimal feasible solution $s^*$ of $I$ via
   $$s^*(v) := \begin{cases} \mathbf{1}[e_v \notin M^*] & \text{if } v \in V_+, \\ \mathbf{1}[w(v) > 0] & \text{if } \mathrm{occ}(v) = 0, \end{cases}$$
   and satisfies $\mathrm{opt}(I) = W_0 + (\omega^* - B |R_{\mathrm{req}}|)$.

*Proof.*
Because each vertex is incident to at most one edge of any matching $M \subseteq E(G)$, and each internal edge contains at most one port,
$$\omega(M) = B \cdot |V(M) \cap R_{\mathrm{req}}| + \sum_{\substack{v \in V_+ \\ p_1(v) \in V(M \cap E_{\mathrm{int}})}} w(v).$$
Since the second term lies in $[-S_{\mathrm{abs}}, +S_{\mathrm{abs}}]$ and $B = 1 + 2 S_{\mathrm{abs}}$:
- if $M$ saturates all of $R_{\mathrm{req}}$, then $\omega(M) \ge B|R_{\mathrm{req}}| - S_{\mathrm{abs}}$;
- if $M$ fails to saturate at least one vertex of $R_{\mathrm{req}}$, then $\omega(M) \le B(|R_{\mathrm{req}}| - 1) + S_{\mathrm{abs}} = (B|R_{\mathrm{req}}| - S_{\mathrm{abs}}) - 1 < B|R_{\mathrm{req}}| - S_{\mathrm{abs}}$.

Hence a matching $M$ satisfies $\omega(M) \ge B|R_{\mathrm{req}}| - S_{\mathrm{abs}}$ **if and only if** $R_{\mathrm{req}} \subseteq V(M)$.

Now suppose $R_{\mathrm{req}} \subseteq V(M)$. For every $v \in V_+$:
- If $\mathrm{occ}(v) = 2$: both $p_1(v), p_2(v) \in R_{\mathrm{req}}$ are matched by $M$. Since the only non-internal edge incident to $p_1(v)$ or $p_2(v)$ is $e_v = (p_1(v), p_2(v))$, either $e_v \in M$ (so neither $p_1(v)$ nor $p_2(v)$ is matched internally, and $s(v) = 0$) or $e_v \notin M$ (so both $p_1(v)$ and $p_2(v)$ are matched internally, and $s(v) = 1$).
- If $\mathrm{occ}(v) = 1$: $p_1(v) \in R_{\mathrm{req}}$ is matched either by $e_v = (p_1(v), q_v)$ ($s(v) = 0$) or internally ($s(v) = 1$).
Thus for every $c \in C'$, the internally matched port set $S_c = V(M \cap E_c) \cap P_c$ has characteristic vector equal to $s$ evaluated on $c$'s scope, and $R_c \subseteq V(M \cap E_c)$; by Lemma 5.1, $s$ satisfies every constraint in $C'$. Conversely, any satisfying assignment $s : V_+ \to \{0, 1\}$ gives a matching $M$ saturating $R_{\mathrm{req}}$ by taking $e_v \in M \iff s(v) = 0$ and selecting the matching $M_c \subseteq E_c$ guaranteed by Lemma 5.1 for each $c \in C'$. In all cases, $p_1(v) \in V(M \cap E_{\mathrm{int}}) \iff s(v) = 1$, so $\omega(M) = B|R_{\mathrm{req}}| + \sum_{v \in V_+} w(v) s(v)$. Both claims follow immediately. $\square$

### 5.2 Proof of Theorem 3 (All Four Parts)

- **Part 1:** Computing $\omega^*$ and $M^*$ on $(G, \omega)$ via Edmonds' maximum-weight matching algorithm [Edm65, Gab90] runs in strongly polynomial time $O(|V(G)|^3)$ arithmetic operations on integers of bit-length $O(\log |V| + \max_v \log(1 + |w(v)|))$, placing `W-Max Ones(\Gamma)-2` in **PO**.
- **Part 2:** Immediate from Part 1 and Theorem 2 (since $R = I(M(\{x, y\}, \{z\}, \{w\}))$ is a $\Delta$-matroid in $IS_{12}^3 \subseteq IS_{10}^3$, and `Max Ones({R})-2` is the $w \equiv 1$ restriction).
- **Part 3 (Conservative dichotomy for $IS_{10}^3$ and $IS_{12}^3$):** Let $\Gamma \subseteq IS_{10}^3$ be finite and conservative. If $\Gamma \subseteq IV_2$, then `W-Max Ones(\Gamma)-2` is in **PO** by Kuivinen Theorem `th:classification-2`(1) (from [KSTW00]). If $\Gamma$ is $\Delta$-matroid, it is in **PO** by Part 1. Otherwise, $\Gamma \subseteq IS_{10}^3 \subseteq IE_2$, $\Gamma \not\subseteq IV_2$, and $\Gamma$ contains a non-$\Delta$-matroid relation $R$. By Kuivinen's Corollary `cor:ie-implements-nand` (from [Fed01]), $\Gamma$ $2$-represents $N_2$, so Kuivinen's Lemma `lem:delta-hard` (`konf.tex` L1851–1959, which applies directly to every conservative non-$\Delta$-matroid $\Gamma \subseteq IE_2$ with $\Gamma \not\subseteq IV_2$—including $\Gamma \subseteq IS_{12}^2 \subseteq ID_2$, where Kuivinen's Lemma `lem:id2-hard` applies only under the stronger hypothesis $\mathrm{Pol}(\Gamma) = \mathrm{Pol}(ID_2)$) establishes that `W-Max Ones(\Gamma)-2` is **APX**-hard. Containment in **poly-APX** follows from Lemma 6.3 below.
- **Part 4 (Non-conservative dichotomy for $IS_{10}^3$):** If $\Gamma$ is $1$-valid, the all-ones assignment is always feasible and optimal (for $w : V \to \mathbb{N}$), hence in **PO**. If $\Gamma \subseteq IV_2$ or $\Gamma$ is $\Delta$-matroid, then `W-Max Ones(\Gamma)-2` is a restriction of `W-Max Ones(\Gamma \cup \{c_0, c_1\})-2` $\in \mathbf{PO}$, hence in **PO**. Otherwise, $\Gamma$ is not $1$-valid and $\Gamma \cup \{c_0, c_1\}$ is neither in $IV_2$ nor $\Delta$-matroid, so `W-Max Ones(\Gamma \cup \{c_0, c_1\})-2` is **APX**-hard (hence **NP**-hard) by Part 3; by Kuivinen's Theorem `th:non-cons` (L954–958), `W-Max Ones(\Gamma)-2` is **NP**-hard. $\square$

---

## 6. Proof of Theorem 4 (Exact Approximability Trichotomy for $IS_{12}^3$ and Non-$\Delta$-Matroid $IS_{12}$)

Let $\Gamma \subseteq IS_{12}$ be a finite conservative constraint language with $M := \max_{R \in \Gamma} \mathrm{arity}(R)$. Note that if $\Gamma \subseteq IR_2 = IS_{12} \cap IV_2$, then `W-Max Ones(\Gamma)-2` $\in \mathbf{PO}$; and if $\Gamma \subseteq IS_{12}^3$ is $\Delta$-matroid, then `W-Max Ones(\Gamma)-2` $\in \mathbf{PO}$ by Theorem 3. Suppose now that $\Gamma \not\subseteq IR_2$ and $\Gamma$ contains a non-$\Delta$-matroid relation. Since $\Gamma \subseteq IS_{12} \subseteq IE_2$ and $\Gamma \not\subseteq IV_2$ (as $IS_{12} \cap IV_2 = IR_2$), Kuivinen's Corollary `cor:ie-implements-nand` + Lemma `lem:delta-hard` (`konf.tex` L1851–1959) directly establish that `W-Max Ones(\Gamma)-2` is **APX**-hard. (Note $\Gamma \not\subseteq IR_2$ implies $M \ge 2$.)

For each nonempty $R \in \Gamma$, recall from §1.3 the constant sets $C_0(R), C_1(R)$, the non-constant set $U_R$, the equality partition $\mathcal{E}(R)$ of $U_R$, the downward-closed quotient relation $\overline{R}$ on $\mathcal{E}(R)$, and its minimal forbidden family $\mathcal{F}(R)$ (every $K \in \mathcal{F}(R)$ has $|K| \ge 2$). By Lemma 2.1(3), $R$ is precisely the conjunction of $c_0(i)$ ($i \in C_0(R)$), $c_1(i)$ ($i \in C_1(R)$), $x_i = x_j$ (for $i, j$ in the same class $E \in \mathcal{E}(R)$), and $N_{|K|}(K)$ for $K \in \mathcal{F}(R)$.

### 6.1 Deterministic $(4M - 3)$-Approximation When Condition ($\star$) Fails

**Lemma 6.1.** *If no nonempty $R \in \Gamma \subseteq IS_{12}$ satisfies condition ($\star$), then `W-Max Ones(\Gamma)-2` is in **APX** (admitting a deterministic polynomial-time $(4M - 3)$-approximation algorithm).*

*Proof.*
Let $I = (V, C, w)$ be an instance of `W-Max Ones(\Gamma)-2` with $w : V \to \mathbb{N}$. If any constraint uses $\emptyset$, report INFEASIBLE. For every constraint $c = (R_c, s_c) \in C$, because $R_c$ fails ($\star$a), every equality class $E \in \mathcal{E}(R_c)$ has $|E| \in \{1, 2\}$. Call a position $j \in U_{R_c}$ of $c$ a **paired slot** if its class $E \in \mathcal{E}(R_c)$ has $|E| = 2$, and a **singleton slot** if $|E| = 1$.

**Step 1 (Unit propagation).** Initialize $F_0, F_1 \subseteq V$ with all variables appearing at positions in $C_0(R_c)$ and $C_1(R_c)$ respectively across all $c \in C$. Repeat until convergence:
- If $F_0 \cap F_1 \neq \emptyset$, return **INFEASIBLE**.
- For every constraint $c$ and every size-$2$ class $E = \{j_1, j_2\} \in \mathcal{E}(R_c)$: if $s_c[j_1] \in F_0$ (resp. $F_1$), add $s_c[j_2]$ to $F_0$ (resp. $F_1$), and symmetrically.
- For every constraint $c$ and every $K \in \mathcal{F}(R_c)$: if no position in $\bigcup_{E \in K} E$ carries a variable in $F_0$, let $V_K := \{s_c[j] : j \in \bigcup_{E \in K} E\} \setminus F_1$. If $V_K = \emptyset$, return **INFEASIBLE**; if $|V_K| = 1$, add the unique variable in $V_K$ to $F_0$.

Clearly every assignment satisfying $I$ must set $F_0$ to $0$ and $F_1$ to $1$. Conversely, if Step 1 does not return INFEASIBLE, setting $F_1$ to $1$ and $V \setminus F_1$ to $0$ satisfies every constraint (every remaining $K$ has $|V_K| \ge 2$ variables outside $F_0 \cup F_1$, all set to $0$), so $I$ is feasible. Set $V' := V \setminus (F_0 \cup F_1)$. Observe that for every size-$2$ class $E = \{j_1, j_2\}$ of any constraint $c$, either both $s_c[j_1], s_c[j_2]$ lie in $F_0 \cup F_1$ or both lie in $V'$.

**Step 2 (Global equality contraction & component singleton-slot bound).** Build the undirected multigraph $G_{\mathrm{eq}} = (V', E_{\mathrm{eq}})$ by adding one edge $(s_c[j_1], s_c[j_2])$ for each constraint $c \in C$ and each size-$2$ class $E = \{j_1, j_2\} \in \mathcal{E}(R_c)$ with $s_c[j_1], s_c[j_2] \in V'$ (if $s_c[j_1] = s_c[j_2] = v$, this is a self-loop contributing $2$ to $\deg_{G_{\mathrm{eq}}}(v)$). For every $v \in V'$, each incident half-edge in $G_{\mathrm{eq}}$ uses one occurrence of $v$ as a paired slot, and each occurrence of $v$ as a singleton slot uses another distinct occurrence of $v$. Because every variable occurs at most twice in $C$:
$$\deg_{G_{\mathrm{eq}}}(v) + \mathrm{sing}(v) \le 2 \qquad \text{for every } v \in V',$$
where $\mathrm{sing}(v)$ is the number of singleton-slot positions across all constraints in $C$ occupied by $v$.

Let $\mathcal{C}_0$ be the set of connected components of $G_{\mathrm{eq}}$. For any component $C \in \mathcal{C}_0$:
- Since every $v \in C$ has $\deg_{G_{\mathrm{eq}}}(v) \le 2$, the multigraph $G_{\mathrm{eq}}[C]$ is either an isolated vertex (no self-loop: $\sum_{v \in C} (2 - \deg(v)) = 2$; with self-loop: $0$), a cycle ($\sum_{v \in C} (2 - \deg(v)) = 0$), or a path of $\ge 2$ vertices (two endpoints of degree $1$, internal vertices of degree $2$: $\sum_{v \in C} (2 - \deg(v)) = 2$).
- Therefore, **every connected component $C \in \mathcal{C}_0$ satisfies**
  $$\sum_{v \in C} \mathrm{sing}(v) \le \sum_{v \in C} (2 - \deg_{G_{\mathrm{eq}}}(v)) \le 2.$$
In other words, $C$ occupies a singleton slot at most twice across the entire instance!

**Step 3 (Component-level forced-zero propagation).** In any feasible solution of $I$, all variables in a component $C \in \mathcal{C}_0$ must receive a common Boolean value $x(C) \in \{0, 1\}$. Initialize $\mathcal{C}_{\mathrm{zero}} := \emptyset$. Repeat until convergence: for every $c \in C$ and $K \in \mathcal{F}(R_c)$ not already containing a class mapped to $F_0$ or $\mathcal{C}_{\mathrm{zero}}$, let $\mathcal{U}(c, K) \subseteq \mathcal{C}_0 \setminus \mathcal{C}_{\mathrm{zero}}$ be the set of components of variables in $\bigcup_{E \in K} E$ lying outside $F_1$. (Note $|\mathcal{U}(c, K)| \ge 1$ because Step 1 eliminated empty $V_K$.) If $|\mathcal{U}(c, K)| = 1$, add that unique component to $\mathcal{C}_{\mathrm{zero}}$ (any solution setting it to $1$ would violate $K$). Let $\mathcal{C} := \mathcal{C}_0 \setminus \mathcal{C}_{\mathrm{zero}}$.

**Step 4 (Directed conflict graph and degeneracy coloring).** Construct a directed graph $D = (\mathcal{C}, A)$ as follows. Consider every constraint $c \in C$ and every $K \in \mathcal{F}(R_c)$ whose classes avoid $F_0$ and $\mathcal{C}_{\mathrm{zero}}$; by Step 3, $|\mathcal{U}(c, K)| \ge 2$. Let $K' := \{E \in K : s_c[j] \in V' \text{ for } j \in E\}$ be the surviving classes of $K$. Because $R_c$ fails ($\star$b), $K$ (and hence $K'$) contains **at most one** class of size $2$. Since the classes in $K'$ map to at least two distinct components in $\mathcal{C}$, there exists a **singleton-slot** class $E_y = \{j_y\} \in K'$ (mapping to a component $C_y \in \mathcal{C}$) and another class $E_z \in K'$ mapping to a distinct component $C_z \in \mathcal{C} \setminus \{C_y\}$. Add the directed arc $(C_z, C_y)$ to $A$ (ignoring duplicate arcs).

Bound the in-degree of every $C \in \mathcal{C}$ in $D$: every incoming arc $(C_z, C) \in A$ arises from a constraint $c$ in which $C$ occupies a singleton slot $j_y$, with $C_z$ occupying one of the at most $M - 1$ other positions of $c$. Because $C$ occupies at most $2$ singleton slots across the entire instance,
$$\deg_D^-(C) \le 2(M - 1) \qquad \text{for every } C \in \mathcal{C}.$$
Let $H = (\mathcal{C}, E_H)$ be the underlying simple undirected graph of $D$. For every nonempty subset $S \subseteq \mathcal{C}$,
$$|E(H[S])| \le \sum_{C \in S} \deg_D^-(C) \le 2(M - 1)|S|,$$
so the average degree of $H[S]$ is at most $4(M - 1)$, and $H[S]$ contains a vertex of degree at most $4(M - 1)$. Repeatedly removing a minimum-degree vertex and greedily coloring in reverse order produces in polynomial time a proper coloring of $H$ using at most $q := 4(M - 1) + 1 = 4M - 3$ colors (note $M \ge 2 \implies q \ge 5$).

**Step 5 (Solution extraction and approximation ratio).** For each $C \in \mathcal{C}$, set $W(C) := \sum_{v \in C} w(v)$, and pick a color class $S^* \subseteq \mathcal{C}$ maximizing $\sum_{C \in S^*} W(C)$. Define $s : V \to \{0, 1\}$ by $s(v) = 1$ iff $v \in F_1 \cup \bigcup_{C \in S^*} C$.
- *Feasibility:* $s$ agrees with $F_0, F_1$, is constant on every equality component $C \in \mathcal{C}_0$ (zero on $\mathcal{C}_{\mathrm{zero}}$), and for every remaining forbidden clause $(c, K)$, the edge $\{C_z, C_y\} \in E_H$ prevents both $C_z$ and $C_y$ from lying in the independent set $S^*$, so $K$ is satisfied.
- *Ratio:* Every feasible solution of $I$ sets $F_0$ and $\mathcal{C}_{\mathrm{zero}}$ to $0$, so $\mathrm{opt}(I) \le W(F_1) + \sum_{C \in \mathcal{C}} W(C)$. By averaging over the $q = 4M - 3$ color classes,
  $$m(I, s) = W(F_1) + \sum_{C \in S^*} W(C) \ge W(F_1) + \frac{1}{4M - 3}\sum_{C \in \mathcal{C}} W(C) \ge \frac{1}{4M - 3}\mathrm{opt}(I).$$
Hence `W-Max Ones(\Gamma)-2` $\in \mathbf{APX}$. $\square$

### 6.2 `poly-APX`-Completeness When Condition ($\star$) Holds

**Lemma 6.2.** *If $\Gamma \subseteq IS_{12}$ is conservative, $\Gamma \not\subseteq IR_2$, and some nonempty $R \in \Gamma$ satisfies condition ($\star$), then `W-Max Ones(\Gamma)-2` is **poly-APX**-hard.*

*Proof.*
Because $\Gamma \subseteq IS_{12} \subseteq IE_2$ and $\Gamma \not\subseteq IV_2$ (as $IS_{12} \cap IV_2 = IR_2$), Kuivinen's Corollary `cor:ie-implements-nand` (from Feder [Fed01]) ensures that $N_2$ is $2$-representable by $\Gamma$. Let $R \in \Gamma$ be nonempty and satisfy ($\star$), with arity $r$, constant sets $C_0, C_1$, equality classes $\mathcal{E}(R)$, and minimal forbidden sets $\mathcal{F}(R)$.

**Case ($\star$a): some $E \in \mathcal{E}(R)$ has $|E| \ge 3$.**
Pick three distinct indices $i_1, i_2, i_3 \in E$, and consider the $2$-representation
$$P(x_1, x_2, x_3) \iff \exists \mathbf{y}\; \Big(R(\dots) \land \bigwedge_{j \in C_1} c_1(y_j) \land \bigwedge_{j \in [r] \setminus (C_1 \cup E)} c_0(y_j)\Big),$$
where $x_1, x_2, x_3$ occupy positions $i_1, i_2, i_3$, the positions in $E \setminus \{i_1, i_2, i_3\}$ are existentially quantified (each occurring once), and all other positions are constrained by $c_1$ or $c_0$ (auxiliary variables occurring twice). On $P$: every tuple satisfies $x_1 = x_2 = x_3$ (as $i_1, i_2, i_3 \in E$); $(0, 0, 0) \in P$ because $\mathbf{0}_{U_R} \in R|_{U_R}$; and $(1, 1, 1) \in P$ because $E \not\subseteq C_0$ gives some $t \in R$ with $t|_E \equiv 1$, and zeroing $U_R \setminus E$ preserves all $EQ^2$ and $N_k$ clauses of $R$. Thus $P = EQ^3$ is $2$-representable by $\Gamma$.

By Lemma `lem:k-repr`, it suffices to $S$-reduce unbounded-degree `MIS` (which is **poly-APX**-complete [KMSV98]) to `W-Max Ones({EQ^3, N_2})-2`. Given any graph $G = (V, E)$:
- For each vertex $v \in V$ of degree $d_v = 0$, create one variable $v_0$ with weight $1$ ($0$ occurrences).
- For $d_v = 1$, create one variable $v_1$ with weight $1$ (used once in its unique edge constraint).
- For $d_v \ge 2$, build a rooted binary tree of $d_v - 1$ constraints $EQ^3(u, u_L, u_R)$ with root $v_0$ and $d_v$ distinct leaves $v_1, \dots, v_{d_v}$: the root $v_0$ occurs once (weight $1$), each internal non-root node occurs twice (once as child, once as parent; weight $0$), and each leaf $v_i$ occurs once in the tree (weight $0$).
- For each edge $e = (u, v) \in E$, add one constraint $N_2(u_a, v_b)$ pairing a dedicated leaf of $u$ with a dedicated leaf of $v$.
Every variable occurs at most twice, all variables of $v$'s tree are forced equal to $v_0$, and feasible solutions correspond measure-preservingly to independent sets of $G$. Hence `MIS` $\le_S$ `W-Max Ones(\Gamma)-2`.

**Case ($\star$b): some $K = \{E_1, E_2, E_3, \dots, E_k\} \in \mathcal{F}(R)$ ($k \ge 2$) has $|E_1| \ge 2$ and $|E_2| \ge 2$.**
Pick distinct $i_1, i_2 \in E_1$ and distinct $j_1, j_2 \in E_2$. Define the $4$-ary relation $R_4(x_1, x_2, y_1, y_2) \iff (x_1 = x_2) \land (y_1 = y_2) \land N_2(x_1, y_1)$. Consider the $2$-representation from $R, c_0, c_1$:
- place primary variables $x_1, x_2, y_1, y_2$ at positions $i_1, i_2, j_1, j_2$;
- constrain every position in $C_1 \cup E_3 \cup \dots \cup E_k$ by $c_1$;
- constrain every position in $[r] \setminus (C_1 \cup E_1 \cup \dots \cup E_k)$ by $c_0$;
- existentially quantify $(E_1 \setminus \{i_1, i_2\}) \cup (E_2 \setminus \{j_1, j_2\})$ (each occurring once).
Every tuple in the represented relation $P$ satisfies $x_1 = x_2$ and $y_1 = y_2$. Because $K \in \mathcal{F}(R)$ is a *minimal* forbidden set of $\overline{R}$:
- $\{E_3, \dots, E_k\} \subsetneq K$ is feasible $\implies (0, 0, 0, 0) \in P$;
- $\{E_1, E_3, \dots, E_k\} \subsetneq K$ is feasible $\implies (1, 1, 0, 0) \in P$;
- $\{E_2, E_3, \dots, E_k\} \subsetneq K$ is feasible $\implies (0, 0, 1, 1) \in P$;
- $K$ is forbidden $\implies (1, 1, 1, 1) \notin P$.
Hence $P = R_4$ is $2$-representable by $\Gamma$.

By Lemma `lem:k-repr`, we give an exact $S$-reduction from unbounded `MIS` on any graph $G = (V, E)$ to `W-Max Ones({R_4})-2`:
- For each isolated vertex $v \in V$ ($d_v = 0$), introduce one variable $v_1$ with $w(v_1) = 1$ ($0$ occurrences).
- For each vertex $v \in V$ with $d_v = 1$, introduce two variables $v_1, v_2$ with $w(v_1) = 1, w(v_2) = 0$.
- For each vertex $v \in V$ with $d_v \ge 2$, introduce $d_v$ distinct variables $v_1, \dots, v_{d_v}$ with $w(v_1) = 1$ and $w(v_2) = \dots = w(v_{d_v}) = 0$, and index $v$'s incident edges as $e_{v, 1}, \dots, e_{v, d_v}$.
- For each edge $e = (u, v) \in E$: if $e = e_{u, a} = e_{v, b}$, let $u' := u_2$ if $d_u = 1$ else $u_{(a \bmod d_u) + 1}$, and similarly $v' := v_2$ if $d_v = 1$ else $v_{(b \bmod d_v) + 1}$, and add the single constraint
  $$R_4(u_a, u', v_b, v').$$
Check occurrences and distinctness: for $d_v = 1$, $v_1$ and $v_2$ each occur once; for $d_v \ge 2$, each $v_a$ occurs once in the first slot (for $e_{v, a}$) and once in the second slot (for $e_{v, a-1}$), so every variable occurs at most twice (and all four variables in each $R_4$ scope are distinct). The $R_4$ constraints force $v_1 = \dots = v_{\max(2, d_v)}$ for every non-isolated $v \in V$ and $N_2(u_1, v_1)$ for every $(u, v) \in E$, with objective $\sum_{v \in V} s(v_1)$. Thus `MIS` $\le_S$ `W-Max Ones({R_4})-2` $\le_S$ `W-Max Ones(\Gamma)-2`. $\square$

*(Remark: Notice that $R_4 \in IS_{12}^2$ cannot $2$-represent $EQ^3$, yet `W-Max Ones({c_0, c_1, R_4})-2` is **poly-APX**-complete, whereas `A3` $(x, y, z) \equiv (x = z) \land N_2(x, y)$ in Kuivinen's Table `tab:non-d-sum` fails ($\star$) and is **APX**-complete by Lemma 6.1.)*

**Lemma 6.3 (Containment in `poly-APX` for All $\Gamma \subseteq IE_2$).**
*For every finite constraint language $\Gamma \subseteq IE_2$, `W-Max Ones(\Gamma)-2` is in **poly-APX**.*

*Proof.*
Because $\Gamma \subseteq IE_2$, every relation is Horn-definable, so feasibility of any instance $I = (V, C, w)$ (and of $I \land (v = 1)$ for each $v \in V$) is decidable in polynomial time (Schaefer [Sch78]). Let $V_{\mathrm{sat}} := \{v \in V : I \land (v = 1) \text{ is satisfiable}\}$. If $V_{\mathrm{sat}} = \emptyset$, any feasible solution has measure $0 = \mathrm{opt}(I)$. Otherwise, choose $v^* \in \arg\max_{v \in V_{\mathrm{sat}}} w(v)$ and return any feasible solution $s^*$ of $I \land (v^* = 1)$; then $m(I, s^*) \ge w(v^*) \ge \frac{1}{|V_{\mathrm{sat}}|}\sum_{v \in V_{\mathrm{sat}}} w(v) \ge \frac{1}{|V|} \mathrm{opt}(I)$. $\square$

Combining Theorem 3, Lemma 6.1, Lemma 6.2, and Lemma 6.3 proves Theorem 4. $\square$

---

## 7. Proof of Theorem 5 (Linear-Matroid Chain Extension for All of $IS_{10}$ and $IS_{12}$)

Let $\Gamma \subseteq IS_{10}$ be a finite $\Delta$-matroid constraint language, and let $\mathcal{M}(\Gamma) = \{M_1, \dots, M_s\}$ be the finite family of connected loopless matroid factors occurring in the Theorem 1 decompositions of nonempty relations in $\Gamma$.

### 7.1 Simultaneous Representation Over a Fixed Finite Field $\mathbb{F}_q$

**Lemma 7.1 (Finite-Field Specialization).**
If every matroid $M_1, \dots, M_s$ is linearly representable over a common field $\mathbb{F}$, then there exists a finite field $\mathbb{F}_q$ (depending only on $\Gamma$) over which $M_1, \dots, M_s$ are all simultaneously linearly representable.

*Proof.*
Let $A_1, \dots, A_s$ be matrices over $\mathbb{F}$ representing $M_1, \dots, M_s$ (where $A_\ell \in \mathbb{F}^{r_\ell \times n_\ell}$ has full row rank $r_\ell = \mathrm{rank}(M_\ell)$). Let $\mathbb{P} \subseteq \mathbb{F}$ be the prime subring ($\mathbb{Z}$ if $\mathrm{char}(\mathbb{F}) = 0$, or $\mathbb{F}_p$ if $\mathrm{char}(\mathbb{F}) = p > 0$). Let $\mathcal{D}$ be the finite set of all **nonzero** $r_\ell \times r_\ell$ minors $\det(A_\ell[\cdot, B])$ across all $\ell \in [s]$ and all bases $B$ of $M_\ell$. Consider the finitely generated $\mathbb{Z}$-subalgebra
$$R := \mathbb{P}\big[\{\text{entries of } A_1, \dots, A_s\} \cup \{d^{-1} : d \in \mathcal{D}\}\big] \subseteq \mathbb{F}.$$
Since $1 \neq 0$ in $R$, $R$ possesses a maximal ideal $\mathfrak{m} \subset R$. By Zariski's Lemma for finitely generated $\mathbb{Z}$-algebras (the algebraic Nullstellensatz), the quotient field $K := R / \mathfrak{m}$ is a **finite field** $\mathbb{F}_q$. Let $\varphi : R \to R / \mathfrak{m} = \mathbb{F}_q$ be the canonical ring homomorphism, applied entrywise to $A_1, \dots, A_s$. Because $\varphi$ is a ring homomorphism, for every $\ell \in [s]$ and every $r_\ell$-subset $S \subseteq [n_\ell]$, $\det(\varphi(A_\ell)[\cdot, S]) = \varphi(\det(A_\ell[\cdot, S]))$.
- If $S$ is dependent in $M_\ell$, then $\det(A_\ell[\cdot, S]) = 0$, so $\det(\varphi(A_\ell)[\cdot, S]) = 0$.
- If $S$ is a basis of $M_\ell$, then $d := \det(A_\ell[\cdot, S]) \in \mathcal{D}$ is a unit in $R$, so $\varphi(d) \varphi(d^{-1}) = 1$ in $\mathbb{F}_q$, whence $\det(\varphi(A_\ell)[\cdot, S]) \neq 0$.
Thus $\varphi(A_1), \dots, \varphi(A_s)$ represent $M_1, \dots, M_s$ simultaneously over the fixed finite field $\mathbb{F}_q$. *(In the common special case $\mathbb{F} = \mathbb{Q}$, clearing denominators yields integer matrices $A_\ell \in \mathbb{Z}^{r_\ell \times n_\ell}$ and choosing any prime $p$ not dividing $\prod_{d \in \mathcal{D}} d$ directly gives representations over $\mathbb{F}_p$ without invoking Zariski's Lemma.)* $\square$

### 7.2 Exact Reduction to Maximum-Weight Independent Parity Set Over $\mathbb{F}_q$

Fix the finite field $\mathbb{F}_q$ and precomputed full-row-rank matrices $A_M \in \mathbb{F}_q^{r_M \times |E(M)|}$ for every $M \in \mathcal{M}(\Gamma)$. Given an instance $I = (V, C, w)$ of `W-Max Ones(\Gamma)-2` with signed integer weights $w : V \to \mathbb{Z}$:
1. If any constraint uses $\emptyset$, return **INFEASIBLE**.
2. Decompose each constraint into its Theorem 1 factors, splitting the resulting list $C'$ into:
   - $C'_{\mathrm{match}}$: all factors of types $c_0, c_1, EQ^2, Q_r$ ($r \ge 2$); and
   - $C'_{\mathrm{mat}}$: all connected loopless matroid factors $I(M_c)$ ($M_c \in \mathcal{M}(\Gamma)$).
   Handle $0$-occurrence variables via $W_0 = \sum_{\mathrm{occ}(v) = 0} \max(0, w(v))$ and let $V_+ = \{v \in V : \mathrm{occ}(v) \in \{1, 2\}\}$.
3. Build the matching gadgets $H_c = (P_c \sqcup I_c, E_c)$ with required vertex sets $R_c \subseteq I_c$ for all $c \in C'_{\mathrm{match}}$ exactly as in §5.1, and let $H_{\mathrm{match}} = (V_{\mathrm{match}}, E_{\mathrm{match}})$ be their disjoint union, with $R_{\mathrm{match}} := \bigsqcup_{c \in C'_{\mathrm{match}}} (P_c \cup R_c)$.
4. Define the global linear matroid $\mathcal{M}$ over $\mathbb{F}_q$ as the direct sum
   $$\mathcal{M} := \Big(\bigoplus_{c \in C'_{\mathrm{mat}}} M_c\Big) \;\oplus\; \mathcal{M}_{\mathrm{part}} \;\oplus\; \mathcal{M}_{\mathrm{coloop}},$$
   represented in $\mathbb{F}_q^d$ by a block-diagonal matrix whose coordinate blocks are:
   - for each $c \in C'_{\mathrm{mat}}$, an $r_{M_c}$-dimensional block carrying the column vectors of $A_{M_c}$ (one element $e_{c, j}$ per scope position $(c, j)$ of $c$);
   - for $\mathcal{M}_{\mathrm{part}}$, one $1$-dimensional coordinate (basis vector $\mathbf{e}_u$) for every vertex $u \in V_{\mathrm{match}}$, plus one $1$-dimensional coordinate (basis vector $\mathbf{e}_{D_v}$) for each *mixed* variable $v \in V_+$ (occurring once in $C'_{\mathrm{match}}$ and once in $C'_{\mathrm{mat}}$);
   - for $\mathcal{M}_{\mathrm{coloop}}$, one fresh $1$-dimensional coordinate (basis vector $\mathbf{e}_{f_v}$) for each $1$-occurrence variable $v \in V_+$.
   Note that in $\mathcal{M}_{\mathrm{part}}$, two copies of the same basis vector $\mathbf{e}_u$ are parallel (rank $1$), enforcing that at most one pair touching vertex/block $u$ can be selected!

Let $R_{\mathrm{all}} := R_{\mathrm{match}} \cup \{D_v : v \in V_+ \text{ is mixed}\}$ be the set of all required rank-$1$ blocks, $S_{\mathrm{abs}} := \sum_{v \in V_+} |w(v)|$, and $B := 1 + 2 S_{\mathrm{abs}}$. Partition $V_+$ into five cases according to $(\mathrm{occ}_{\mathrm{mat}}(v), \mathrm{occ}_{\mathrm{match}}(v))$ and define the weighted parity pairs $\Pi$ (each a pair of vectors in $\mathbb{F}_q^d$ with integer weight $\tilde{w}$) and bonus $\beta : V_{\mathrm{match}} \to \mathbb{Z}$ (initially $0$):
1. **Pure matching, $1$ occurrence** ($(0, 1)$, port $p_1(v)$): set $\beta(p_1(v)) := w(v)$, and add pair $\pi_v := (\mathbf{e}_{p_1(v)}, \mathbf{e}_{f_v})$ with weight $B$.
2. **Pure matching, $2$ occurrences** ($(0, 2)$, ports $p_1(v), p_2(v)$): set $\beta(p_1(v)) := w(v)$, and add pair $\pi_v := (\mathbf{e}_{p_1(v)}, \mathbf{e}_{p_2(v)})$ with weight $2B$.
3. **Pure matroid, $1$ occurrence** ($(1, 0)$, matroid element $e_1$): add pair $\pi_v := (v(e_1), \mathbf{e}_{f_v})$ with weight $w(v)$.
4. **Pure matroid, $2$ occurrences** ($(2, 0)$, matroid elements $e_1, e_2$): if $v(e_1)$ and $v(e_2)$ are linearly independent in $\mathbb{F}_q^d$, add pair $\pi_v := (v(e_1), v(e_2))$ with weight $w(v)$. *(If $v(e_1), v(e_2)$ are linearly dependent—which occurs iff $e_1, e_2$ are parallel elements in the same matroid factor $M_c$—then $s(v) = 1$ is forbidden by $M_c$, so omitting $\pi_v$ preserves exact equivalence while ensuring every pair in $\Pi$ spans a genuine $2$-dimensional line!)*
5. **Mixed variable** ($(1, 1)$, port $p \in V_{\mathrm{match}}$ and matroid element $e$): leave $\beta(p) = 0$ and add TWO pairs sharing the required coupling block $D_v$:
   $$\pi_{v, 0} := (\mathbf{e}_p, \mathbf{e}_{D_v}) \quad \text{of weight } 2B, \qquad \pi_{v, 1} := (v(e), \mathbf{e}_{D_v}) \quad \text{of weight } B + w(v).$$
   *(Since every $M_c$ is loopless, $v(e) \neq 0$, and $v(e)$ lies in the matroid block orthogonal to $\mathbf{e}_{D_v}$, so both pairs span $2$-dimensional lines!)*
6. **Internal gadget edges:** For every $e = (u, z) \in E_{\mathrm{match}}$, add pair $\pi_e := (\mathbf{e}_u, \mathbf{e}_z)$ with weight $B(\mathbf{1}_{u \in R_{\mathrm{all}}} + \mathbf{1}_{z \in R_{\mathrm{all}}}) + \beta(u) + \beta(z)$.

**Lemma 7.2 (Exact Coupling Correctness).**
Every pair in $\Pi$ spans a $2$-dimensional subspace of $\mathbb{F}_q^d$. Let $\tilde{w}^*$ be the maximum weight of a linearly independent subset of pairs $J \subseteq \Pi$ (i.e., the $2|J|$ vectors in $\bigcup_{\pi \in J} \pi$ are linearly independent over $\mathbb{F}_q$). Then $I$ is feasible **if and only if** $\tilde{w}^* \ge B|R_{\mathrm{all}}| - S_{\mathrm{abs}}$, and when feasible $\mathrm{opt}(I) = W_0 + (\tilde{w}^* - B|R_{\mathrm{all}}|)$.

*Proof.*
Because each required block $u \in R_{\mathrm{all}}$ has dimension $1$ in $\mathcal{M}_{\mathrm{part}}$, any independent parity set $J \subseteq \Pi$ uses at most one vector from each coordinate $u \in R_{\mathrm{all}}$. Summing the $B$-coefficients across $J$ yields $B \cdot k(J)$ where $k(J) \le |R_{\mathrm{all}}|$ is the number of required blocks touched by $J$. Moreover, the non-$B$ weight contribution of $J$ is a sum of at most one $w(v)$ per $v \in V_+$, hence lies in $[-S_{\mathrm{abs}}, +S_{\mathrm{abs}}]$. Since $B = 1 + 2 S_{\mathrm{abs}}$, we have $\tilde{w}(J) \ge B|R_{\mathrm{all}}| - S_{\mathrm{abs}} \iff k(J) = |R_{\mathrm{all}}|$.

Suppose $k(J) = |R_{\mathrm{all}}|$ (every required block in $R_{\mathrm{all}}$ is saturated by $J$):
- For every pure-matching variable $v$, $s(v) := \mathbf{1}[\pi_v \notin J]$ matches the internal saturation of its port(s) in $H_{\mathrm{match}}$ (exactly as in Lemma 5.2) and contributes $w(v) s(v)$ via $\beta(p_1(v))$.
- For every pure-matroid variable $v$, $s(v) := \mathbf{1}[\pi_v \in J]$ (or $0$ if $\pi_v$ was discarded due to parallelism) selects its element(s) in $\mathcal{M}_{\mathrm{mat}}$ iff $s(v) = 1$, contributing $w(v) s(v)$.
- For every mixed variable $v$, because $D_v \in R_{\mathrm{all}}$ is saturated and only $\pi_{v, 0}, \pi_{v, 1}$ touch $D_v$, **exactly one** of $\pi_{v, 0}, \pi_{v, 1}$ belongs to $J$.
  - If $\pi_{v, 0} \in J$ and $\pi_{v, 1} \notin J$: port $p$ is saturated externally by $\pi_{v, 0}$ (so cannot be matched internally in $H_{\mathrm{match}}$) and $e$ is not selected in $\mathcal{M}_{\mathrm{mat}}$; set $s(v) = 0$ (non-$B$ weight $0$).
  - If $\pi_{v, 1} \in J$ and $\pi_{v, 0} \notin J$: $e$ is selected in $\mathcal{M}_{\mathrm{mat}}$, and because $p \in R_{\mathrm{all}}$ must be saturated, $p$ must be matched internally in $H_{\mathrm{match}}$; set $s(v) = 1$ (non-$B$ weight $w(v)$).
Because $\mathcal{M}$ is the direct sum of all $M_c$ ($c \in C'_{\mathrm{mat}}$) and $\mathcal{M}_{\mathrm{part}} \oplus \mathcal{M}_{\mathrm{coloop}}$, linear independence of $J$ holds iff the selected edges in $H_{\mathrm{match}}$ form a valid matching saturating $R_{\mathrm{match}}$ (satisfying $C'_{\mathrm{match}}$ by Lemma 5.1) AND for each $c \in C'_{\mathrm{mat}}$ the elements of $M_c$ with $s = 1$ are independent in $M_c$ (satisfying $C'_{\mathrm{mat}}$). Conversely, every satisfying assignment $s$ constructs an $R_{\mathrm{all}}$-saturating independent parity set $J$ with $\tilde{w}(J) = B|R_{\mathrm{all}}| + \sum_{v \in V_+} w(v) s(v)$, even when individual matroid factors or $\sum s(v)$ have odd cardinality. $\square$

### 7.3 Exact Reduction to Minimum-Weight Parity Base Over $\mathbb{F}_q$

Iwata and Kobayashi (*STOC 2017* / `arXiv:1905.13371` / *SIAM J. Comput.* **51**(2):STOC17-238–STOC17-280, 2022) give a deterministic strongly polynomial-time algorithm over any fixed finite field $\mathbb{F}_q$ for the **Minimum-Weight Parity Base** problem: given $2$-dimensional lines $\mathcal{L}$ in $\mathbb{F}_q^{2r}$ and line costs $c : \mathcal{L} \to \mathbb{R}$, find a subset $B \subseteq \mathcal{L}$ of $r$ lines spanning $\mathbb{F}_q^{2r}$ of minimum total cost.

**Lemma 7.3 (Independent Parity Set $\to$ Parity Base).**
Let $\Pi = \{\{u_\ell, v_\ell\}\}_{\ell=1}^m$ be $2$-dimensional lines in $\mathbb{F}_q^d$ (for any integer $d \ge 1$, even or odd) with weights $\tilde{w} : [m] \to \mathbb{Z}$. Define lines $\mathcal{L}$ in $\mathbb{F}_q^{2d}$ (always even-dimensional!) with integer costs $c : \mathcal{L} \to \mathbb{Z}$ as follows:
1. Original lines: $\tilde{\pi}_\ell := \{(u_\ell, \mathbf{0}), (v_\ell, \mathbf{0})\}$ for $\ell \in [m]$, with cost $c(\tilde{\pi}_\ell) := -\tilde{w}(\ell)$.
2. Bridge lines: $\beta_i := \{(\mathbf{e}_i, \mathbf{0}), (\mathbf{0}, \mathbf{e}_i)\}$ for $i \in [d]$, with cost $0$.
3. Filler lines: $\phi_{i, j} := \{(\mathbf{0}, \mathbf{e}_i), (\mathbf{0}, \mathbf{e}_j)\}$ for $1 \le i < j \le d$, with cost $0$.

Then $\mathcal{L}$ always admits a parity base (e.g., $\{\beta_1, \dots, \beta_d\}$ of cost $0$), and the minimum cost of a parity base in $(\mathcal{L}, c)$ equals $-\tilde{w}^*$, where $\tilde{w}^*$ is the maximum weight of an independent parity set in $(\Pi, \tilde{w})$.

*Proof.*
- ($\le$) Let $J \subseteq [m]$ be any independent parity set of $(\Pi, \tilde{w})$. Then $U_J := \{u_\ell, v_\ell : \ell \in J\}$ consists of $2|J| \le d$ linearly independent vectors in $\mathbb{F}_q^d$. Extend $U_J$ to a basis of $\mathbb{F}_q^d$ by adjoining $\{\mathbf{e}_i : i \in K\}$ for a subset $K \subseteq [d]$ of size $d - 2|J|$. The complement $[d] \setminus K$ has even size $2|J|$; partition it into $|J|$ disjoint pairs $\{i_1, j_1\}, \dots, \{i_{|J|}, j_{|J|}\}$ ($i_t < j_t$). Set
  $$B_J := \{\tilde{\pi}_\ell : \ell \in J\} \cup \{\beta_i : i \in K\} \cup \{\phi_{i_t, j_t} : t \in [|J|]\}.$$
  Then $|B_J| = |J| + (d - 2|J|) + |J| = d$. Its $2d$ vectors are linearly independent: the $d$ vectors in $\mathbb{F}_q^d \times \{\mathbf{0}\}$ from $\{\tilde{\pi}_\ell : \ell \in J\}$ and the first halves of $\{\beta_i : i \in K\}$ form a basis of $\mathbb{F}_q^d \times \{\mathbf{0}\}$, and projecting the remaining $d$ vectors onto $\{\mathbf{0}\} \times \mathbb{F}_q^d$ recovers the entire standard basis $\{(\mathbf{0}, \mathbf{e}_i) : i \in [d]\}$. Hence $B_J$ is a parity base of cost $c(B_J) = -\tilde{w}(J)$.
- ($\ge$) Conversely, let $B \subseteq \mathcal{L}$ be any parity base, and let $J := \{\ell \in [m] : \tilde{\pi}_\ell \in B\}$. Since the vectors of $B$ are linearly independent in $\mathbb{F}_q^{2d}$, the subset $\{(u_\ell, \mathbf{0}), (v_\ell, \mathbf{0}) : \ell \in J\}$ is linearly independent, so $J$ is an independent parity set of $(\Pi, \tilde{w})$ with $-\tilde{w}(J) = c(B)$ (as all bridge and filler lines have cost $0$). $\square$

When $d = 0$ (which occurs only if $C' = \emptyset$, so $V_+ = \emptyset$), the reduced problem is vacuous with optimal value $W_0$ (achieved by the already-fixed variables). For $d \ge 1$, since $d = O(|V| + |C|)$, $|\mathcal{L}| = O(m + d^2) = O((|V| + |C|)^2)$, and $\mathbb{F}_q$ is fixed for $\Gamma$, applying Lemma 7.3 and invoking Iwata–Kobayashi's deterministic strongly polynomial-time algorithm over $\mathbb{F}_q$ solves `W-Max Ones(\Gamma)-2` in deterministic polynomial time, proving Theorem 5(1).

### 7.4 Proof of Corollary 5.1 (Every Loopless Matroid on $\le 6$ Elements Is $\mathbb{F}_5$-Representable)

Let $M = (E, \mathcal{I})$ be any loopless matroid with $|E| \le 6$. Replacing each parallel class by a single representative yields its simplification $N := \mathrm{si}(M)$, which is a **simple** matroid on $n \le 6$ elements. Repeating a column vector in a linear representation adds a parallel element, so $M$ is $\mathbb{F}_5$-representable iff $N$ is $\mathbb{F}_5$-representable. We verify by rank $r := \mathrm{rank}(N) \in \{0, 1, \dots, n\}$ that every simple matroid $N$ on $n \le 6$ elements is $\mathbb{F}_5$-representable:

- **$r = 0$ or $r = 1$:** $n = 0$ or $N = U_{1, 1}$, trivially represented over $\mathbb{F}_5$ by $[1]$.
- **$r = 2$ ($2 \le n \le 6$):** Since $N$ is simple of rank $2$, $N = U_{2, n}$. The projective line $\mathbb{P}^1(\mathbb{F}_5)$ contains $5 + 1 = 6$ distinct points—explicitly the columns $\binom{1}{0}, \binom{0}{1}, \binom{1}{1}, \binom{1}{2}, \binom{1}{3}, \binom{1}{4} \in \mathbb{F}_5^2$—any two of which are linearly independent. Selecting any $n \le 6$ of them represents $U_{2, n}$ over $\mathbb{F}_5$.
- **$r = 3$ ($3 \le n \le 6$):** Every simple rank-$3$ matroid $N$ on $n$ elements is uniquely determined by its family of non-trivial flats of rank $2$ (*lines* $L_i \subseteq [n]$ of size $3 \le |L_i| \le n - 1$ with $|L_i \cap L_j| \le 1$ for $i \neq j$), where a triple is a basis iff it is not contained in any line.
  - $n = 3$: $U_{3, 3}$, represented by $I_3$.
  - $n = 4$: Exactly **2 isomorphism classes** (at most one $3$-line since two distinct $3$-subsets of $[4]$ intersect in $2$ points):
    1. `lines = [[0,1,2]]` ($U_{2,3} \oplus U_{1,1}$): columns $(1,0,0), (0,1,0), (1,1,0), (0,0,1)$ over $\mathbb{F}_5$.
    2. `lines = []` ($U_{3,4}$): columns $(1,0,0), (0,1,0), (0,0,1), (1,1,1)$ over $\mathbb{F}_5$.
  - $n = 5$: If a $4$-point line exists, no other line can exist (unique class $U_{2,4} \oplus U_{1,1}$). Otherwise all lines have size $3$; any two $3$-lines on $5$ points intersect, and three pairwise-intersecting $3$-lines require $\ge 6$ points (as each point lies on $\le \lfloor 4/2 \rfloor = 2$ lines), so there are $0, 1,$ or $2$ lines, yielding exactly **4 isomorphism classes**, all explicitly represented over $\mathbb{F}_5$:
    1. `lines = [[0,1,2,3]]` ($U_{2,4} \oplus U_{1,1}$): columns $(1,0,0), (0,1,0), (1,1,0), (1,2,0), (0,0,1)$.
    2. `lines = [[0,1,2], [0,3,4]]`: columns $(1,0,0), (0,1,0), (1,1,0), (0,0,1), (1,0,1)$.
    3. `lines = [[0,1,2]]`: columns $(1,0,0), (0,1,0), (1,1,0), (0,0,1), (1,2,1)$.
    4. `lines = []` ($U_{3,5}$): columns $(1,0,0), (0,1,0), (0,0,1), (1,1,1), (1,2,3)$.
  - $n = 6$: Classify by maximum line size:
    - Size $5$: unique class `[[0,1,2,3,4]]` ($U_{2,5} \oplus U_{1,1}$).
    - Max size $4$: only $2$ points remain outside the $4$-line, so at most one $3$-line can exist (containing both exterior points and one point on the $4$-line), giving $2$ classes: `[[0,1,2,3]]` and `[[0,1,2], [0,3,4,5]]`.
    - All lines of size $3$: each point lies on at most $\lfloor 5/2 \rfloor = 2$ lines, so the number of lines satisfies $3\ell \le 6 \cdot 2 = 12 \implies \ell \le 4$. For $\ell = 0, 1$, unique classes `[]` ($U_{3,6}$) and `[[0,1,2]]` ($P_6$). For $\ell = 2$, two classes: disjoint `[[0,1,2],[3,4,5]]` ($R_6$) or intersecting `[[0,1,2],[0,3,4]]` ($Q_6$). For $\ell = 3$, by pigeonhole no two lines can be disjoint (any third $3$-subset would hit one of them in $\ge 2$ points) and no point has degree $3$, so the $3$ lines form a triangle, uniquely giving `[[0,1,2],[0,3,4],[1,3,5]]` ($\mathcal{W}^3$). For $\ell = 4$, every point has degree $2$, uniquely forcing the $4$th line `{2,4,5}` to give `[[0,1,2],[0,3,4],[1,3,5],[2,4,5]]` ($M(K_4)$).
    All **9 isomorphism classes** are explicitly represented over $\mathbb{F}_5$:
    1. `[[0,1,2,3,4]]`: $(1,0,0), (0,1,0), (1,1,0), (1,2,0), (1,3,0), (0,0,1)$.
    2. `[[0,1,2], [0,3,4,5]]`: $(1,0,0), (0,1,0), (1,1,0), (0,0,1), (1,0,1), (1,0,2)$.
    3. `[[0,1,2], [0,3,4], [1,3,5], [2,4,5]]` ($M(K_4)$): $(1,0,0), (0,1,0), (1,1,0), (0,0,1), (1,0,1), (0,1,4)$.
    4. `[[0,1,2,3]]`: $(1,0,0), (0,1,0), (1,1,0), (1,2,0), (0,0,1), (1,3,1)$.
    5. `[[0,1,2], [0,3,4], [1,3,5]]` ($\mathcal{W}^3$): $(1,0,0), (0,1,0), (1,1,0), (0,0,1), (1,0,1), (0,1,1)$.
    6. `[[0,1,2], [0,3,4]]` ($Q_6$): $(1,0,0), (0,1,0), (1,1,0), (0,0,1), (1,0,1), (1,2,2)$.
    7. `[[0,1,2], [3,4,5]]` ($R_6$): $(1,0,0), (0,1,0), (1,1,0), (0,0,1), (1,2,1), (1,2,2)$.
    8. `[[0,1,2]]` ($P_6$): $(1,0,0), (0,1,0), (1,1,0), (0,0,1), (1,2,1), (1,3,3)$.
    9. `[]` ($U_{3,6}$): $(1,0,0), (0,1,0), (0,0,1), (1,1,1), (1,2,3), (1,3,4)$.
- **$r \in \{4, 5\}$ ($n \le 6$):** Consider the dual matroid $N^*$ of rank $r^* := n - r \in \{0, 1, 2\}$ on $n \le 6$ elements (which may have loops):
  - $r^* = 0$ ($n = r \in \{4, 5\}$): $N = U_{n, n}$, represented over $\mathbb{F}_5$ by the $n \times n$ identity matrix $I_n$.
  - $r^* = 1$ ($(n, r) \in \{(5, 4), (6, 5)\}$): $N^*$ is represented over $\mathbb{F}_5$ by a $1 \times n$ matrix in standard form $[I_1 \mid A]$ assigning the $1$-dimensional column $(0)$ to each loop and $(1)$ to each non-loop (giving $3$ simple classes for $(5, 4)$ and $4$ for $(6, 5)$, corresponding to $n - L \ge 3$ non-loops); its dual $[-A^T \mid I_r]$ represents $N$ over $\mathbb{F}_5$.
  - $r^* = 2$ ($(n, r) = (6, 4)$): $N^*$ has at most $6$ parallel classes of non-loops plus $L \in \{0, 1, 2\}$ loops (yielding $11$ simple isomorphism classes of $N$, namely $7$ with $L=0$, $3$ with $L=1$, and $1$ with $L=2$). Assigning $(0, 0)^T$ to loops and distinct points of $\mathbb{P}^1(\mathbb{F}_5)$ to the non-loop parallel classes (putting $(1, 0)^T$ and $(0, 1)^T$ in the first two columns) gives a $2 \times 6$ standard-form matrix $[I_2 \mid A]$ representing $N^*$ over $\mathbb{F}_5$, and its dual $[-A^T \mid I_4]$ represents $N$ over $\mathbb{F}_5$.
- **$r = 6$:** $n = 6$ and $N = U_{6, 6}$, represented by $I_6$ over $\mathbb{F}_5$.

Thus EVERY loopless matroid on $\le 6$ elements is simultaneously representable over $\mathbb{F}_5$, and Theorem 5(1) yields Corollary 5.1. $\square$

---

## 8. Scope Disclosure & Remaining Open Questions

Our results completely resolve both concrete open questions raised by Kuivinen (`konf.tex` §4.4 L916–919 and §6 L997–998): the explicit 4-ary $\Delta$-matroid relation $R$ (`W-Max Ones({c_0, c_1, R})-2` $\in \mathbf{PO}$), the complete complexity dichotomy for $IS_{12}^3$ and $IS_{10}^3$ (both conservative and non-conservative), the exact approximability trichotomy for $IS_{12}^3$ (and all non-$\Delta$-matroid languages in $IS_{12}$), the complete structural classification of $\Delta$-matroids in the entire $IS_{10}$ and $IS_{12}$ chains, and tractability for all simultaneously linearly representable $\Delta$-matroid languages in $IS_{10}$ (including all arity-$\le 6$ languages).

The following broader questions beyond $IS_{12}^3$ / $IS_{10}^3$ remain open:
1. **Non-simultaneously-representable and non-linear matroids of arity $\ge 7$ in $IS_{12}^m$ / $IS_{10}^m$ ($m \ge 4$):** For example, the complexity of `W-Max Ones(\Gamma)-2` when $\Gamma \subseteq IS_{12}^4$ combines matroids with disjoint characteristic sets such as $\{c_0, c_1, I(F_7), I(F_7^-)\}$ (arity $7$; Fano $F_7$ is representable only in characteristic $2$, non-Fano $F_7^-$ only in characteristic $\neq 2$), or contains a non-linear matroid such as the Vámos matroid $V_8$ (arity $8$, in $IS_{12}^5$) or the non-Pappus matroid $M_9$ (arity $9$, in $IS_{12}^4$). This directly corresponds to the complexity of weighted matroid parity on direct sums of copies of a fixed non-linear matroid (or incompatible-characteristic matroids).
2. **Exact `APX`-complete vs. `poly-APX`-complete split inside non-$\Delta$-matroid $IS_{10} \setminus IS_{12}$:** Theorem 3(3) establishes `PO` vs. `APX`-hard for all of $IS_{10}^3$, while Theorem 4 resolves the finer `APX`-complete vs. `poly-APX`-complete split across all of $IS_{12}$. Extending the finer `APX` vs. `poly-APX` boundary to non-$\Delta$-matroid languages in $IS_{10} \setminus IS_{12}$ remains open.
3. **$\Delta$-matroids outside $IS_{10}$:** Weighted 2-occurrence `Max Ones` for $\Delta$-matroid languages in $IE_2 \setminus IS_{10}$ and $\mathrm{Pol}(\Gamma) = \mathrm{Pol}(BR)$ (equivalently, weighted Boolean edge-CSPs on general/even $\Delta$-matroids; cf. [SZ23]).

---

## References

- **[CKZ05]** N. Creignou, P. Kolaitis, and B. Zanuttini, *"Preferred representations of Boolean relations"*, ECCC TR05-119 (2005).
- **[DF03]** V. Dalmau and D. Ford, *"Generalized satisfiability with limited occurrences per variable: A study through delta-matroid parity"*, *MFCS 2003*, LNCS 2747, pp. 358–367 (2003).
- **[Edm65]** J. Edmonds, *"Maximum matching and a polyhedron with $0, 1$-vertices"*, *J. Res. Nat. Bur. Standards Sect. B* **69B**:125–130 (1965).
- **[Fed01]** T. Feder, *"Fanout limitations on constraint systems"*, *Theoret. Comput. Sci.* **255**(1–2):281–293 (2001).
- **[FF05]** T. Feder and D. Ford, *"Classification of bipartite Boolean constraint satisfaction through delta-matroid intersection"*, ECCC TR05-016 (2005) / *SIAM J. Discrete Math.* **20**(2):372–394 (2006).
- **[Gab90]** H. N. Gabow, *"Data structures for weighted matching and nearest common ancestors with linking"*, *SODA 1990*, pp. 434–443 (1990).
- **[IK22]** S. Iwata and Y. Kobayashi, *"A Weighted Linear Matroid Parity Algorithm"*, *STOC 2017* / `arXiv:1905.13371` / *SIAM J. Comput.* **51**(2):STOC17-238–STOC17-280 (2022), `DOI:10.1137/17M1141709`.
- **[KMSV98]** S. Khanna, R. Motwani, M. Sudan, and U. V. Vazirani, *"On syntactic versus computational views of approximability"*, *SIAM J. Comput.* **28**(1):164–191 (1998).
- **[KSTW00]** S. Khanna, M. Sudan, L. Trevisan, and D. P. Williamson, *"The approximability of constraint satisfaction problems"*, *SIAM J. Comput.* **30**(6):1863–1920 (2000).
- **[Kui06]** F. Kuivinen, *"Approximability of Bounded Occurrence Max Ones"*, `arXiv:cs/0606057v1` (2006) / *MFCS 2006*, LNCS 4162, pp. 622–633, `DOI:10.1007/11821069_54`.
- **[Sch78]** T. J. Schaefer, *"The complexity of satisfiability problems"*, *STOC 1978*, pp. 216–226 (1978).
- **[SZ23]** S. Shao and S. Živný, *"A Strongly Polynomial-Time Algorithm for Weighted General Factors with Three Feasible Degrees"*, *ISAAC 2023*, LIPIcs 283:57 (`DOI:10.4230/LIPIcs.ISAAC.2023.57`) / `arXiv:2301.11761` (2023/2024).
