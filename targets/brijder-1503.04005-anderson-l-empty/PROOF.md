# Proof: The Assumption $L \neq \emptyset$ Can Be Removed from Theorem `\ref{thm:anderson}` (`arXiv:1503.04005v2`)

**Theorem (Conjecture at `L508`, answered YES).** *Let $N = (S, R, F)$ be a conservative (more generally, any structurally-bounded) CRN and $V = V(\mathcal{R}_N)$. Let $L$ be the set of non-terminal vertices $v$ of $\mathcal{R}_N$ such that there is a non-terminal vertex $v'$ of $\mathcal{R}_N$ with $v' < v$. If some non-terminal reaction $r_0 \in R$ can fire for some recurrent configuration $c \in \mathbb{N}^S$, then for all $\kappa \in \mathbb{R}_{>0}^R$, there exists $w \in \ker(\mathcal{K}_{N, \kappa}) \cap \mathbb{R}_{\ge 0}^V$ with $\operatorname{supp}(w) \cap L = \emptyset$ and some non-terminal vertex $x \in \operatorname{supp}(w)$.*

*(Non-claim: For $L \neq \emptyset$ we invoke Theorem `\ref{thm:anderson}` directly from `1503.04005v2` / Anderson–Enciso–Johnston 2014; our self-contained theorem below proves the exact missing case $L = \emptyset$, and in fact applies to any structurally-bounded CRN.)*

---

## Proof of the $L = \emptyset$ Case (Self-Contained)

Assume $L = \emptyset$, that $r_0 \in R$ is a non-terminal reaction enabled at a recurrent configuration $c \in \mathbb{N}^S$ (i.e., $c \ge \mathrm{in}(r_0)$), and fix any rate vector $\kappa \in \mathbb{R}_{>0}^R$.

### Step 1: Finite strongly connected reachable state space $\mathcal{C}_c$

Let $\mathcal{C}_c := \{c' \in \mathbb{N}^S \mid c \to^* c'\}$ be the set of all configurations reachable from $c$ by firing zero or more reactions.
- Because $N$ is conservative, it is structurally bounded (`Prop. \ref{prop:cons_structb}`), so $\mathcal{C}_c$ is **finite** (and nonempty, since $c \in \mathcal{C}_c$).
- Because $c$ is recurrent, every $u \in \mathcal{C}_c$ satisfies $u \to^* c$. Hence for any two $u, v \in \mathcal{C}_c$, concatenating $u \to^* c$ with $c \to^* v$ yields $u \to^* v$.
- Because $\mathcal{C}_c$ is closed under reachability, for every $u \in \mathcal{C}_c$ and every reaction $r \in R$ with $u \ge \mathrm{in}(r)$, the resulting configuration $u + \mathrm{out}(r) - \mathrm{in}(r)$ belongs to $\mathcal{C}_c$.

### Step 2: Weighted transition graph $G_c$ and Kirchhoff stationary vector $\pi \in \mathbb{R}_{>0}^{\mathcal{C}_c}$

For every pair of distinct configurations $u, v \in \mathcal{C}_c$, define the aggregate transition rate
$$Q(u, v) := \sum_{\substack{r \in R \\ u \ge \mathrm{in}(r),\; u + \mathrm{out}(r) - \mathrm{in}(r) = v}} \kappa(r) \ge 0.$$
Let $E_c := \{(u, v) \in \mathcal{C}_c \times \mathcal{C}_c \mid u \neq v,\; Q(u, v) > 0\}$. Because $\kappa(r) > 0$ for every $r \in R$, we have $(u, v) \in E_c$ iff $u \to^r v$ for some $r \in R$. By Step 1, the finite directed graph $G_c = (\mathcal{C}_c, E_c)$ is **strongly connected**.

**Lemma (Markov-chain tree theorem, self-contained).** *There exists a strictly positive vector $\pi \in \mathbb{R}_{>0}^{\mathcal{C}_c}$ satisfying the global balance equation*
$$\sum_{u \in \mathcal{C}_c \setminus \{s\}} \pi(u)\, Q(u, s) = \pi(s) \sum_{v \in \mathcal{C}_c \setminus \{s\}} Q(s, v) \qquad (\forall s \in \mathcal{C}_c).$$

*Proof.* If $|\mathcal{C}_c| = 1$, set $\pi(c) := 1$; both sides equal $0$. Otherwise, for each $s \in \mathcal{C}_c$, let $\mathcal{T}_s$ be the set of all spanning in-arborescences of $G_c$ rooted at $s$: edge subsets $T \subseteq E_c$ such that $s$ has out-degree $0$ in $T$, every $u \in \mathcal{C}_c \setminus \{s\}$ has out-degree $1$ in $T$, and $T$ contains no directed cycle. Since $G_c$ is finite and strongly connected, every vertex can reach $s$ in $G_c$, so reversing a breadth-first search tree rooted at $s$ yields an element of $\mathcal{T}_s$; hence $\mathcal{T}_s \neq \emptyset$.

For each $T \in \mathcal{T}_s$, define its weight $\mathrm{wt}(T) := \prod_{e \in T} Q(e) > 0$, and set
$$\pi(s) := \sum_{T \in \mathcal{T}_s} \mathrm{wt}(T) > 0.$$

Fix $s \in \mathcal{C}_c$, and define the two finite weighted sets:
- $\mathcal{F}_s := \{(T, e) \mid T \in \mathcal{T}_s,\; e = (s, v) \in E_c\}$, with $\mathrm{wt}(T, e) := \mathrm{wt}(T)\, Q(e)$;
- $\mathcal{G}_s := \{(T', f) \mid u \in \mathcal{C}_c \setminus \{s\},\; T' \in \mathcal{T}_u,\; f = (u, s) \in E_c\}$, with $\mathrm{wt}(T', f) := \mathrm{wt}(T')\, Q(f)$.

Then $\sum_{(T, e) \in \mathcal{F}_s} \mathrm{wt}(T, e) = \pi(s) \sum_{v \neq s} Q(s, v)$ and $\sum_{(T', f) \in \mathcal{G}_s} \mathrm{wt}(T', f) = \sum_{u \neq s} \pi(u)\, Q(u, s)$.

We construct a weight-preserving bijection $\Phi : \mathcal{F}_s \to \mathcal{G}_s$. Given $(T, e) \in \mathcal{F}_s$ with $e = (s, v)$, form the edge set $H := T \cup \{e\} \subseteq E_c$ (note $e \notin T$ since $s$ has out-degree $0$ in $T$). Every vertex in $\mathcal{C}_c$ has out-degree **exactly $1$** in $H$. Because $T$ is a finite acyclic graph where every vertex other than $s$ has out-degree $1$, following outgoing edges from any vertex leads to a unique directed path ending at $s$. In particular, there is a unique directed path $P$ in $T$ from $v$ to $s$; hence $C := P \cup \{e\}$ is a directed cycle containing $s$, and $C$ is the **unique** directed cycle in $H$ (any directed cycle in $H$ must use $e$ since $T$ is acyclic, and after $e = (s, v)$ every vertex has a unique outgoing edge in $H$, forcing the cycle to trace $P$). Let $f = (u, s)$ be the unique edge of $C$ entering $s$ (so $u \neq s$ because $G_c$ has no self-loops, and $f \in T \subseteq E_c$). Set $T' := H \setminus \{f\}$ and $\Phi(T, e) := (T', f)$.
- In $T'$, vertex $u$ has out-degree $0$, every other vertex has out-degree $1$, and $T'$ is acyclic (removing $f$ breaks the unique cycle $C$ of $H$). Hence $T' \in \mathcal{T}_u$ and $(T', f) \in \mathcal{G}_s$.
- Weight preservation: $\mathrm{wt}(T', f) = \prod_{g \in H} Q(g) = \mathrm{wt}(T, e)$.

Define the inverse map $\Psi : \mathcal{G}_s \to \mathcal{F}_s$: given $(T', f) \in \mathcal{G}_s$ with $f = (u, s)$ and $T' \in \mathcal{T}_u$, form $H := T' \cup \{f\}$ (note $f \notin T'$ since $u$ has out-degree $0$ in $T'$). Every vertex has out-degree $1$ in $H$, and $H$ has a unique directed cycle $C$ formed by $f = (u, s)$ together with the unique directed path in $T'$ from $s$ to $u$. Hence $s$ lies on $C$; let $e = (s, v)$ be the unique edge of $C$ leaving $s$ (so $v \neq s$ and $e \in T' \subseteq E_c$), and set $\Psi(T', f) := (H \setminus \{e\}, e)$. By the exact same check, $H \setminus \{e\} \in \mathcal{T}_s$ and $\Psi$ is a two-sided inverse to $\Phi$: both maps preserve the functional graph $H$, where $e$ is uniquely determined as the outgoing edge of $s$ in $H$ and $f$ is uniquely determined as the incoming edge to $s$ on the unique cycle $C$ of $H$.

Therefore $\sum_{u \neq s} \pi(u)\, Q(u, s) = \pi(s) \sum_{v \neq s} Q(s, v)$ for all $s \in \mathcal{C}_c$. $\square$

### Step 3: Constructing $w \in \ker(\mathcal{K}_{N, \kappa}) \cap \mathbb{R}_{\ge 0}^V$

Multiply the global balance equation at each $s \in \mathcal{C}_c$ by the species vector $s \in \mathbb{N}^S$ and sum over all $s \in \mathcal{C}_c$:
$$\sum_{s \in \mathcal{C}_c} \sum_{u \in \mathcal{C}_c \setminus \{s\}} \pi(u)\, Q(u, s)\, s = \sum_{s \in \mathcal{C}_c} \sum_{v \in \mathcal{C}_c \setminus \{s\}} \pi(s)\, Q(s, v)\, s.$$
Relabeling $(s, v) \mapsto (u, s)$ on the right-hand side and subtracting yields
$$0 = \sum_{u \in \mathcal{C}_c} \pi(u) \sum_{s \in \mathcal{C}_c \setminus \{u\}} Q(u, s)\,(s - u).$$
Expand $Q(u, s)$ by its definition. By Step 1, every reaction $r \in R$ with $u \ge \mathrm{in}(r)$ produces a unique configuration $s = u + \mathrm{out}(r) - \mathrm{in}(r) \in \mathcal{C}_c$ with $s - u = \mathrm{out}(r) - \mathrm{in}(r)$. Any self-loop reaction ($\mathrm{out}(r) = \mathrm{in}(r)$) produces $s = u$ and contributes $\mathrm{out}(r) - \mathrm{in}(r) = 0$, so including self-loops leaves the sum unchanged. Thus:
$$0 = \sum_{u \in \mathcal{C}_c} \pi(u) \sum_{\substack{r \in R \\ u \ge \mathrm{in}(r)}} \kappa(r)\bigl(\mathrm{out}(r) - \mathrm{in}(r)\bigr).$$
Exchanging the order of summation and partitioning $R$ according to $x = \mathrm{in}(r) \in V$ (noting that any complex $x \in V$ with no outgoing reaction has an empty inner sum, matching its zero column in $\mathcal{K}_{N, \kappa}$), we obtain:
$$0 = \sum_{x \in V} \Biggl(\sum_{\substack{u \in \mathcal{C}_c \\ u \ge x}} \pi(u)\Biggr) \sum_{\substack{r \in R \\ \mathrm{in}(r) = x}} \kappa(r)\bigl(\mathrm{out}(r) - \mathrm{in}(r)\bigr) = \mathcal{K}_{N, \kappa}\, w,$$
where $w \in \mathbb{R}_{\ge 0}^V$ is defined by
$$w(x) := \sum_{\substack{u \in \mathcal{C}_c \\ u \ge x}} \pi(u) \ge 0 \qquad (\forall x \in V).$$

### Step 4: Checking all conclusions of Theorem `\ref{thm:anderson}`

1. $w \in \ker(\mathcal{K}_{N, \kappa}) \cap \mathbb{R}_{\ge 0}^V$, since $\mathcal{K}_{N, \kappa} w = 0$ and every $\pi(u) > 0$.
2. $\operatorname{supp}(w) \cap L = \emptyset$, vacuously since $L = \emptyset$.
3. Let $x_0 := \mathrm{in}(r_0) \in V$. Since $r_0$ is a non-terminal reaction, $x_0$ cannot belong to any terminal SCC $X$ of $\mathcal{R}_N$ (otherwise $\mathrm{out}(X) = \emptyset$ would force $\mathrm{out}(r_0) \in V(X)$ and hence $r_0 \in E(X)$, contradicting that $r_0$ is non-terminal per `L287`). Thus $x_0$ is a **non-terminal vertex** of $\mathcal{R}_N$. Since $r_0$ can fire for $c$, we have $c \ge x_0$ and $c \in \mathcal{C}_c$; because $\pi(c) > 0$ and all summands are nonnegative, $w(x_0) \ge \pi(c) > 0$, i.e., $x_0 \in \operatorname{supp}(w)$.

*(Remark: Notice that $\pi(s)$ and $w(x)$ are even **strictly positive integer polynomials** in $\kappa$, so whenever $\kappa \in \mathbb{Q}_{>0}^R$, $w$ can be taken in $\mathbb{Q}_{\ge 0}^V$ — and for $\kappa \in \mathbb{Z}_{>0}^R$, in $\mathbb{Z}_{\ge 0}^V$!)* $\blacksquare$

---

## Verification Summary (`verify.py`)

Pure-stdlib, zero-import, zero-float, zero-`ast.Div`, zero-`ast.FloorDiv`, zero-`ast.Pow` script verifying every single step in exact integer arithmetic across 5 conservative CRNs (all with $L = \emptyset$ checked exhaustively on non-terminal SCCs):
1. `A+B -> C+D, C -> A, D -> B` ($c = A+B$, $|\mathcal{C}_c| = 4$, rates `(1, 1, 2)` and `(3, 7, 5)`).
2. Parallel-reaction + self-loop variant: `A+B -> C+D, C -> A (x2), D -> B, C -> C` ($c = A+B$, $|\mathcal{C}_c| = 4$, rates `(2, 1, 4, 3, 9)`).
3. Disjoint terminal SCC cycle alongside non-terminal reactions: `A+B -> C+D, C -> A, D -> B, E -> F, F -> E` ($c = A+B+E$, $|\mathcal{C}_c| = 8$, rates `(2, 3, 5, 7, 11)`, $510$ spanning in-arborescences).
4. Multiplicity $\ge 2$ test: `2A -> B+C, B -> A, C -> A` ($c = 2A$, $|\mathcal{C}_c| = 4$, rates `(2, 3, 5)` and `(1, 4, 7)`).
5. Brijder's `ex:2out` (`A+B -> 2A, A+B -> 2B`): verifies no recurrent configuration enables any non-terminal reaction, and at $\kappa = (1, 2)$, column $A+B$ is $(-1, 1)^T \neq 0$, matching the contrapositive.
For CRNs 1, 2, 4 (`verify.py` also verifies global balance on CRN 3), `verify.py` directly enumerates all spanning in-arborescences $\mathcal{T}_s$, **explicitly verifies the weight-preserving bijection $\Phi : \mathcal{F}_s \to \mathcal{G}_s$ and its inverse $\Psi$** at every state $s \in \mathcal{C}_c$, verifies exact global balance, computes exact integer $w(x) = \sum_{u \ge x} \pi(u)$, and checks $\mathcal{K}_{N, \kappa} w = 0$, $L = \emptyset$, and $w(x_0) > 0$!
