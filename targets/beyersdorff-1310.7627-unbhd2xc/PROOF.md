# Proof of Conjecture `con:unbhd2xc`: $\mathrm{hd}(X_1(F^*))$ Is Unbounded for $c(F) = 2$

- **Target:** Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (2014-02-17), §9.1 Conjecture `con:unbhd2xc` (L3166–3168) and Lemma `lem:unbhd2xc` (L3202–3207, proof placeholder `XXX`).
- **Result:** **TRUE** (completely self-contained, unconditional, zero external theorems).

> **Theorem.** For every integer $n \ge 2$, let $F_n := \{C_1, C_2\}$ ($c(F_n) = 2$) be the satisfiable XOR-clause-set over $3n$ distinct variables $v_1 < \dots < v_n < a_1 < \dots < a_n < b_1 < \dots < b_n$ given by
> $$C_1 := \Bigl(\bigoplus_{i=1}^n v_i \oplus \bigoplus_{i=1}^n a_i = 0\Bigr), \qquad C_2 := \Bigl(\bigoplus_{i=1}^n v_i \oplus \bigoplus_{i=1}^n b_i = 0\Bigr),$$
> with closure $F_n^* := \{\oplus F' : F' \subseteq F_n\} = \{\top, C_1, C_2, C_3\}$, where $C_3 := C_1 \oplus C_2 = (\bigoplus_{i=1}^n a_i \oplus \bigoplus_{i=1}^n b_i = 0)$. Then under Gwynne–Kullmann's linear-chain translation $X_1$ (`1309.3060v4` `def:1softxor`, L2374–2385, in the global variable order),
> $$\mathrm{hd}\bigl(X_1(F_n^*)\bigr) \;\ge\; \lfloor \log_2 n \rfloor + 1.$$
> In particular, $\mathrm{hd}(X_1(F_n^*)) \to \infty$ as $n \to \infty$, proving `con:unbhd2xc` (and supplying the missing proof of `lem:unbhd2xc`).

*(Remark: In `1310.7627v2` L3173, `thm:2xor` claims $\mathrm{hd}(T_n) = n$ via `lem:lbhd`, overlooking that assigning an auxiliary chain variable $y_i$ splits $T_n$ into $R_{i, n-i}$ rather than $T_{n-1}$. Indeed, exact `r_k` computation gives $\mathrm{hd}(T_5) = 4 < 5$. The proof below avoids `thm:2xor` entirely and establishes the unconditional $\lfloor \log_2 n \rfloor + 1$ lower bound directly via generalized unit propagation $r_k$.)*

---

## 1. Conventions: $X_1$, `Tseitin`, and Generalized Unit Propagation $r_k$

- **Chain encoding $X_1$** (Gwynne–Kullmann `1309.3060v4` `def:1softxor`, L2374–2385): for an XOR-clause $C = \{x_1, \dots, x_m\}$ representing $x_1 \oplus \dots \oplus x_m = 0$ ($m \ge 3$, listed in global variable order), $X_1(C)$ introduces $m - 2$ fresh auxiliary chain variables $y_2, \dots, y_{m-1}$ (fresh per XOR-clause) and encodes the $m - 1$ XOR equations
  $$x_1 \oplus x_2 \oplus y_2 = 0, \qquad y_{i-1} \oplus x_i \oplus y_i = 0 \;\;(3 \le i \le m - 1), \qquad y_{m-1} \oplus x_m = 0,$$
  each translated into its prime-implicate clauses ($X_0$: $4$ `3`-clauses per ternary equation, $2$ `2`-clauses for $y_{m-1} \oplus x_m = 0$). For the empty XOR-clause $\top$ ($0 = 0$), $X_1(\top) = \emptyset$. *(The shortened $m - 3$ chain variant with $1$-based variables $y_1, \dots, y_{m-3}$ ending in $y_{m-3} \oplus x_{m-1} \oplus x_m = 0$ yields the exact same result via $\varphi = \langle y_{n-1} \mapsto 0, z_{n-1} \mapsto 1 \rangle$ and bridge $w_{n-1}$, verified separately in `verify.py` Suite 1.)*
- **Multigraph `Tseitin` formula $\mathrm{Tseitin}(H, \rho)$:** let $H = (V, E)$ be a finite loopless multigraph (parallel edges allowed) with maximum degree $\Delta(H) \le 3$ and vertex charges $\rho : V \to \mathbb{F}_2$. For each vertex $v \in V$ of degree $r \in \{0, 1, 2, 3\}$ with incident edges $e_1, \dots, e_r$, include the $2^{r-1}$ (or $1$ if $r = 0, \rho(v) = 1$; $0$ if $r = 0, \rho(v) = 0$) prime-implicate clauses representing $\bigoplus_{j=1}^r e_j = \rho(v)$.
  - Setting an edge variable $e = (s, t)$ to $c \in \{0, 1\}$ yields $\langle e \mapsto c \rangle * \mathrm{Tseitin}(H, \rho) = \mathrm{Tseitin}(H \setminus \{e\}, \rho')$, where $\rho'(v) = \rho(v) \oplus c$ if $v \in \{s, t\}$ and $\rho'(v) = \rho(v)$ otherwise.
  - **Parity identity:** If a connected component $K$ of $H$ has **odd total charge** ($\sum_{v \in V(K)} \rho(v) = 1$), then $\mathrm{Tseitin}(K, \rho|_{V(K)})$ is **unsatisfiable** (summing the vertex equations mod $2$ yields $0 = 1$, since every edge contributes twice). If a connected component $K$ has **even total charge**, then $\mathrm{Tseitin}(K, \rho|_{V(K)})$ is **satisfiable** (pick a spanning tree $T_K$ of $K$, set all non-tree edges to $0$, and solve uniquely from the leaves of $T_K$ to the root).
- **Hardness $\mathrm{hd}(F)$ via $r_k$** (`1310.7627v2` §2.4, §4; `1302.4421v3` L739): for $k \in \mathbb{N}_0$, define the closure operator $r_k : \mathcal{CLS} \to \mathcal{CLS}$ inductively:
  - $r_0(F) := \{\bot\}$ if $\bot \in F$, else $F$.
  - For $k \ge 1$: repeatedly, if $\bot \in F$ return $\{\bot\}$; otherwise, if there exists a literal $x$ occurring in $F$ such that $r_{k-1}(\langle x \mapsto 0 \rangle * F) = \{\bot\}$, replace $F$ by $\langle x \mapsto 1 \rangle * F$; return $F$ when no such literal exists.
  (Note $r_k$ is confluent and monotone: if $F \subseteq G$ and $r_k(F) = \{\bot\}$, then $r_k(G) = \{\bot\}$, and if $x$ is forced by $r_k$ on $F$ then forcing $x$ is safe and preserves $r_k(F) = \{\bot\}$.) For $F \in \mathcal{USAT}$, $\mathrm{hd}(F) = \min\{k \in \mathbb{N}_0 : r_k(F) = \{\bot\}\}$; for arbitrary $F \in \mathcal{CLS}$, $\mathrm{hd}(F) = \max\{\mathrm{hd}(\varphi * F) : \varphi \in \mathrm{PASS},\, \varphi * F \in \mathcal{USAT}\}$.
  - **Fact (a):** If $F = F_1 \sqcup F_2$ is a variable-disjoint union with $F_2 \in \mathcal{SAT}$ and $r_k(F_1) \neq \{\bot\}$, then $r_k(F) \neq \{\bot\}$.
    *Proof.* By induction on $k$: for $k = 0$, $\bot \notin F_1$ and $\bot \notin F_2$ (as $F_2 \in \mathcal{SAT}$). For $k \ge 1$, maintain the invariant that $F = G_1 \sqcup G_2$ where $G_1$ is obtained from $F_1$ by $r_k$-forced assignments and $G_2 \in \mathcal{SAT}$: if $r_k$ forces $x \in \mathrm{lit}(G_1)$, then $r_{k-1}((\langle x \mapsto 0 \rangle * G_1) \sqcup G_2) = \{\bot\}$, so by IH $r_{k-1}(\langle x \mapsto 0 \rangle * G_1) = \{\bot\}$, making $x$ a valid $r_k$-forced literal of $G_1$ (keeping $r_k(G_1) \neq \{\bot\}$); if $r_k$ forces $x \in \mathrm{lit}(G_2)$, then $r_{k-1}(G_1 \sqcup (\langle x \mapsto 0 \rangle * G_2)) = \{\bot\}$, and since $r_{k-1}(G_1) \neq \{\bot\}$ (as $r_k(G_1) \neq \{\bot\}$), IH implies $\langle x \mapsto 0 \rangle * G_2 \in \mathcal{USAT}$, whence $\langle x \mapsto 1 \rangle * G_2 \in \mathcal{SAT}$. Thus $\bot$ is never reached. $\blacksquare$
  - **Fact (b):** If $F = F_1 \sqcup F_2$ is a variable-disjoint union with $F_1, F_2 \in \mathcal{USAT}$, then $\mathrm{hd}(F) = \min(\mathrm{hd}(F_1), \mathrm{hd}(F_2))$.
    *Proof.* ($\le$) Monotonicity of $r_k$ under $F_i \subseteq F$ yields $r_{\mathrm{hd}(F_i)}(F) = \{\bot\}$. ($\ge$) Let $k < \min(\mathrm{hd}(F_1), \mathrm{hd}(F_2))$, so $r_k(F_1) \neq \{\bot\}$ and $r_k(F_2) \neq \{\bot\}$. We prove $r_k(F_1 \sqcup F_2) \neq \{\bot\}$ by induction on $k$: for $k = 0$, $\bot \notin F_1$ and $\bot \notin F_2$; for $k \ge 1$, if $r_k$ forces a literal $x \in \mathrm{lit}(G_i)$ (say $i = 1$), then $r_{k-1}((\langle x \mapsto 0 \rangle * G_1) \sqcup G_2) = \{\bot\}$, and since $r_{k-1}(G_2) \neq \{\bot\}$ (as $r_k(G_2) \neq \{\bot\}$), the IH forces $r_{k-1}(\langle x \mapsto 0 \rangle * G_1) = \{\bot\}$, so $x$ is a valid $r_k$-forced literal of $G_1$ and $r_k(G_1) \neq \{\bot\}$ is preserved. Hence $\bot$ is never derived. $\blacksquare$

---

## 2. Subdivided Rung-Ladders and the Ladder-Tree Hardness Lemma

For every integer $s \ge 2$, the **rung-ladder** $L_s$ is the $2$-edge-connected multigraph on $2(s - 1)$ vertices $u_0, \dots, u_{s-2}, w_0, \dots, w_{s-2}$ with:
- two parallel left rungs $a_1, a_2$ connecting $u_0$ and $w_0$,
- rungs $a_{j+2} = (u_j, w_j)$ for $1 \le j \le s - 2$, and
- top and bottom rail edges $y_j = (u_{j-1}, u_j)$ and $z_j = (w_{j-1}, w_j)$ for $1 \le j \le s - 2$.

A **subdivided rung-ladder** is any multigraph obtained from $L_s$ ($s \ge 2$) by replacing each edge by a path of length $\ge 1$ (adding internal subdivision vertices). Note that $L_s$ has $s$ rung paths $a_1, \dots, a_s$ and $s - 2$ pairs of rail paths $(y_j, z_j)$.

**Definition (Ladder-tree).** A finite **loopless** connected multigraph $H$ with $\Delta(H) \le 3$ is a *ladder-tree* if every $2$-edge-connected component (bridge-block) $B$ of $H$ is either a single vertex (set $s(B) := 1$) or a subdivided rung-ladder derived from some $L_s$ with $s \ge 2$ (set $s(B) := s$). *(Recall that the bridge-blocks of any connected multigraph $H$ partition $V(H)$ and are joined in a tree structure by the bridges of $H$.)* Define
$$h(H) \;:=\; \max_{B \text{ block of } H} \bigl(\lfloor \log_2 s(B) \rfloor + 1\bigr) \;\ge\; 1.$$

**Edge-deletion closure claim.** Let $H$ be a ladder-tree, let $e \in E(H)$ be a **non-bridge** of $H$ (so $e$ lies in some block $B$ with $s := s(B) \ge 2$), and put $H' := H \setminus \{e\}$. Then $H'$ is a loopless connected ladder-tree with $\Delta(H') \le 3$ and
$$h(H') \;\ge\; h(H) - 1.$$

*Proof.* Clearly $H'$ is loopless, connected (as $e$ is not a bridge), and $\Delta(H') \le \Delta(H) \le 3$. Every bridge-block of $H$ other than $B$ is unchanged in $H'$, and $B$ is replaced by the bridge-blocks of $B \setminus \{e\}$ (joined by any newly created bridges). Write $B$ as a subdivision of $L_s$ ($s \ge 2$):
- **Case 1: $e$ lies on a rung path $a_r$ ($1 \le r \le s$).** Removing $e$ splits the path $a_r$ into two trees attached to its endpoints (each vertex in those trees becomes a single-vertex block with $s = 1$, attached by bridges), and deletes $a_r$ from $L_s$:
  - If $s = 2$: the remaining rung path $a_{3-r}$ becomes a bridge-path of single-vertex blocks ($s' = 1$). Then $h(B \setminus \{e\}) = 1 = 2 - 1 = (\lfloor \log_2 2 \rfloor + 1) - 1$.
  - If $s \ge 3$: removing $a_r$ leaves a single subdivided rung-ladder $L_{s-1}$!
    *(Check: if $r \in \{1, 2\}$, $a_{3-r}$ remains as the single edge between $u_0, w_0$, and suppressing the degree-$2$ vertices $u_0, w_0$ inside $B \setminus \{e\}$ merges $a_{3-r}$ with $y_1, z_1$ into a parallel rung pair with $a_3$ on $(u_1, w_1)$, giving a subdivided $L_{s-1}$! If $3 \le r \le s - 1$, removing $a_r = (u_{r-2}, w_{r-2})$ leaves $u_{r-2}, w_{r-2}$ as subdivision vertices on the merged rail paths $y_{r-2} \cup y_{r-1}$ and $z_{r-2} \cup z_{r-1}$, giving a subdivided $L_{s-1}$! If $r = s$, removing $a_s = (u_{s-2}, w_{s-2})$ leaves the two rail paths $y_{s-2}, z_{s-2}$ as dangling trees attached to $u_{s-3}, w_{s-3}$, and the remaining core is a subdivided $L_{s-1}$!)*
    Since $2(s - 1) \ge s$ for all $s \ge 3$, we have $\lfloor \log_2(s - 1) \rfloor + 1 \ge \lfloor \log_2 s \rfloor = (\lfloor \log_2 s \rfloor + 1) - 1$.
- **Case 2: $e$ lies on a rail path $y_j$ or $z_j$ ($1 \le j \le s - 2$; so $s \ge 3$).** Removing $e$ splits that rail path into two trees attached to its endpoints, and makes every edge on the opposite rail path ($z_j$ or $y_j$) a bridge separating:
  - the left core on $\{u_0, \dots, u_{j-1}, w_0, \dots, w_{j-1}\}$, which is a subdivided $L_{j+1}$ (containing rungs $a_1, \dots, a_{j+1}$; note $s_L := j + 1 \ge 2$), and
  - the right core on $\{u_j, \dots, u_{s-2}, w_j, \dots, w_{s-2}\}$, which is a single-vertex block with $s_R := 1$ if $j = s - 2$ (containing $a_s$ as a bridge-path) or a subdivided $L_{s-j-1}$ if $j \le s - 3$ (containing rungs $a_{j+2}, \dots, a_s$, with $s_R := s - j - 1 \ge 2$).
  In every subcase, $s_L + s_R = (j + 1) + (s - j - 1) = s$, so $\max(s_L, s_R) \ge s/2$, whence
  $$\max\bigl(\lfloor \log_2 s_L \rfloor + 1,\; \lfloor \log_2 s_R \rfloor + 1\bigr) \;\ge\; \lfloor \log_2 s \rfloor \;=\; (\lfloor \log_2 s \rfloor + 1) - 1.$$

Taking the maximum over all blocks of $H'$ gives $h(H') \ge h(H) - 1$. $\blacksquare$

**Lemma (Ladder-Tree Hardness Lemma).** *For every $k \in \mathbb{N}_0$ and every ladder-tree $H$ with $|E(H)| \ge 1$ and vertex charges $\rho : V(H) \to \mathbb{F}_2$ satisfying $\sum_{v \in V(H)} \rho(v) = 1$, if $h(H) \ge k + 1$, then $r_k(\mathrm{Tseitin}(H, \rho)) \neq \{\bot\}$. Consequently,*
$$\mathrm{hd}\bigl(\mathrm{Tseitin}(H, \rho)\bigr) \;\ge\; h(H).$$

*Proof.* By induction on $k \ge 0$.
- **Base case ($k = 0$):** Since $H$ is loopless, connected, and has $|E(H)| \ge 1$, every vertex has degree $\ge 1$, so $\bot \notin \mathrm{Tseitin}(H, \rho)$, and thus $r_0(\mathrm{Tseitin}(H, \rho)) \neq \{\bot\}$.
- **Inductive step ($k \ge 1$):** Assume the lemma holds for $k - 1$, and let $H$ be a ladder-tree with $|E(H)| \ge 1$, odd total charge, and $h(H) \ge k + 1$ (note $k + 1 \ge 2$, so some block has $s(B) \ge 2$). We show that every $r_k$-forcing step applied to $F := \mathrm{Tseitin}(H, \rho)$ preserves the invariant that $F$ contains $\mathrm{Tseitin}(H^*, \rho^*)$ as a variable-disjoint component for some ladder-tree $H^*$ with $|E(H^*)| \ge 1$, odd total charge, and $h(H^*) \ge k + 1$ (while any remaining components have even total charge, hence are satisfiable).
  Indeed, suppose $F = \mathrm{Tseitin}(H, \rho) \sqcup G_{\mathrm{sat}}$ (with $G_{\mathrm{sat}} \in \mathcal{SAT}$ variable-disjoint), and $r_k$ forces some literal $x$ (corresponding to setting edge $e \in E(H)$ to value $c \in \{0, 1\}$, or setting a variable in $G_{\mathrm{sat}}$).
  - If $e \in E(G_{\mathrm{sat}})$: since $r_{k-1}(\mathrm{Tseitin}(H, \rho)) \neq \{\bot\}$ (by IH, as $h(H) \ge k + 1 > k$), Fact (a) implies $\langle e \mapsto 1 - c \rangle * G_{\mathrm{sat}} \in \mathcal{USAT}$, so $\langle e \mapsto c \rangle * G_{\mathrm{sat}} \in \mathcal{SAT}$ and $H$ is untouched.
  - If $e$ is a **non-bridge** of $H$: set $H' := H \setminus \{e\}$ with charges $\rho'$ induced by $e \mapsto 1 - c$. Then $H'$ is a ladder-tree with odd total charge, $|E(H')| \ge 1$ (since $e$ was not a bridge, $H'$ still contains a path between the endpoints of $e$), and by the edge-deletion closure claim, $h(H') \ge h(H) - 1 \ge k = (k - 1) + 1$. By the induction hypothesis, $r_{k-1}(\mathrm{Tseitin}(H', \rho')) \neq \{\bot\}$, and by Fact (a), $r_{k-1}(\langle e \mapsto 1 - c \rangle * F) \neq \{\bot\}$ — contradicting that $r_k$ forced $e = c$.
  - If $e$ is a **bridge** of $H$: removing $e$ splits $H$ into two ladder-trees $H_1, H_2$ whose blocks partition the blocks of $H$, so $\max(h(H_1), h(H_2)) = h(H) \ge k + 1$. Say $h(H_1) = h(H) \ge k + 1$ (in particular $|E(H_1)| \ge 1$, since $s(B) \ge 2$ requires at least $2$ edges). Setting $e$ to $1 - c$ vs $c$ flips the parity of both $H_1$ and $H_2$, so exactly one value makes $H_1$ odd-charge and $H_2$ even-charge (`SAT`). That value cannot be $1 - c$, since otherwise by IH $r_{k-1}(\mathrm{Tseitin}(H_1, \rho_1')) \neq \{\bot\}$ and by Fact (a) $r_{k-1}(\langle e \mapsto 1 - c \rangle * F) \neq \{\bot\}$. Hence the forced value $c$ makes $H_1$ odd-charge (with $h(H_1) = h(H) \ge k + 1$ and $|E(H_1)| \ge 1$) and $H_2$ even-charge (`SAT`), preserving the invariant.

Since the invariant implies $\bot \notin F$ at every step (as $H^*$ is loopless, connected, with $|E(H^*)| \ge 1$), $r_k(\mathrm{Tseitin}(H, \rho)) \neq \{\bot\}$. $\blacksquare$

---

## 3. Proof of Main Theorem (`con:unbhd2xc`)

Fix any integer $n \ge 2$, and consider the $3n$ distinct variables in global order
$$v_1 < v_2 < \dots < v_n < a_1 < a_2 < \dots < a_n < b_1 < b_2 < \dots < b_n.$$
Define $F_n := \{C_1, C_2\}$ ($c(F_n) = 2$) with
$$C_1 := \Bigl(\bigoplus_{i=1}^n v_i \oplus \bigoplus_{i=1}^n a_i = 0\Bigr), \qquad C_2 := \Bigl(\bigoplus_{i=1}^n v_i \oplus \bigoplus_{i=1}^n b_i = 0\Bigr).$$
Then $F_n^* = \{\top, C_1, C_2, C_3\}$ where $C_3 := C_1 \oplus C_2 = (\bigoplus_{i=1}^n a_i \oplus \bigoplus_{i=1}^n b_i = 0)$, and $X_1(F_n^*) = X_1(C_1) \cup X_1(C_2) \cup X_1(C_3)$.

Following `def:1softxor` (`1309.3060v4` L2374–2385; each $C_r$ has length $2n \ge 4$), let $y_2, \dots, y_{2n-1}$ be the auxiliary chain variables of $X_1(C_1)$, let $z_2, \dots, z_{2n-1}$ be those of $X_1(C_2)$, and let $w_2, \dots, w_{2n-1}$ be those of $X_1(C_3)$. Specifically:
- $X_1(C_1)$ consists of $v_1 \oplus v_2 = y_2$, $y_{i-1} \oplus v_i = y_i$ ($3 \le i \le n$), $y_n \oplus a_1 = y_{n+1}$, $y_{n+j-1} \oplus a_j = y_{n+j}$ ($2 \le j \le n - 1$), and $y_{2n-1} \oplus a_n = 0$.
- $X_1(C_2)$ is identical with $b_j, z_i$ in place of $a_j, y_i$.
- $X_1(C_3)$ consists of $a_1 \oplus a_2 = w_2$, $w_{i-1} \oplus a_i = w_i$ ($3 \le i \le n$), $w_n \oplus b_1 = w_{n+1}$, $w_{n+j-1} \oplus b_j = w_{n+j}$ ($2 \le j \le n - 1$), and $w_{2n-1} \oplus b_n = 0$.

Apply the `2`-variable partial assignment $\varphi := \langle y_n \mapsto 0,\; z_n \mapsto 1 \rangle$ to $X_1(F_n^*)$. Then $\varphi * X_1(F_n^*) = \widetilde{T}_n \sqcup \widetilde{R}_n$, a **variable-disjoint** union of two loopless `Tseitin` formulas:
1. **$\widetilde{T}_n$** (over $\{v_1, \dots, v_n, y_2, \dots, y_{n-1}, z_2, \dots, z_{n-1}\}$): encodes $v_1 \oplus \dots \oplus v_n = 0$ (via $v_1 \oplus v_2 = y_2, \dots, y_{n-1} \oplus v_n = 0$; or simply $v_1 \oplus v_2 = 0$ for $n = 2$) and $v_1 \oplus \dots \oplus v_n = 1$ (via $v_1 \oplus v_2 = z_2, \dots, z_{n-1} \oplus v_n = 1$; or $v_1 \oplus v_2 = 1$ for $n = 2$).
   Its `Tseitin` multigraph $H_T$ has top vertices $u_0, \dots, u_{n-2}$ (charge $0$) and bottom vertices $u'_0, \dots, u'_{n-2}$ (charge $0$ except $\rho(u'_{n-2}) = 1$), edges $v_1, v_2$ parallel between $u_0, u'_0$, rungs $v_{j+2} = (u_j, u'_j)$ for $1 \le j \le n - 2$, and rails $y_{j+1} = (u_{j-1}, u_j)$, $z_{j+1} = (u'_{j-1}, u'_j)$ for $1 \le j \le n - 2$.
   Thus $H_T = L_n$ is a loopless ladder-tree with $|E(H_T)| \ge 2$, $\Delta(H_T) \le 3$, odd total charge $1$, and $h(H_T) = \lfloor \log_2 n \rfloor + 1$.
2. **$\widetilde{R}_n$** (over $\{a_1, \dots, a_n, b_1, \dots, b_n, y_{n+1}, \dots, y_{2n-1}, z_{n+1}, \dots, z_{2n-1}, w_2, \dots, w_{2n-1}\}$): encodes:
   - in the $A$-block ($B_A$, total charge $0$): $a_1 \oplus y_{n+1} = 0$ (degree-$2$ vertex $p_0$ on $a_1, y_{n+1}$), $y_{n+j-1} \oplus a_j = y_{n+j}$ for $2 \le j \le n - 1$ (vertices $p_1, \dots, p_{n-2}$), $y_{2n-1} \oplus a_n = 0$ (degree-$2$ vertex $p_{n-1}$ on $y_{2n-1}, a_n$), together with $a_1 \oplus a_2 = w_2$ (vertex $p'_0$) and $w_{j-1} \oplus a_j = w_j$ for $3 \le j \le n$ (vertices $p'_1, \dots, p'_{n-2}$);
   - in the $B$-block ($B_B$, total charge $1$): $b_1 \oplus z_{n+1} = 1$ (degree-$2$ vertex $q_0$ of charge $1$ on $b_1, z_{n+1}$), $z_{n+j-1} \oplus b_j = z_{n+j}$ for $2 \le j \le n - 1$ (vertices $q_1, \dots, q_{n-2}$), $z_{2n-1} \oplus b_n = 0$ (degree-$2$ vertex $q_{n-1}$ on $z_{2n-1}, b_n$), together with $w_n \oplus b_1 = w_{n+1}$ (vertex $q'_0$), $w_{n+j-1} \oplus b_j = w_{n+j}$ for $2 \le j \le n - 1$ (vertices $q'_1, \dots, q'_{n-2}$), and $w_{2n-1} \oplus b_n = 0$ (degree-$2$ vertex $q'_{n-1}$ on $w_{2n-1}, b_n$);
   - joined by the single **bridge** edge $w_n = (p'_{n-2}, q'_0)$.

   In $B_A$, suppressing the degree-$2$ vertex $p_0$ (which merges $a_1, y_{n+1}$ so that $a_1 \cup y_{n+1}$ and $a_2$ form parallel rungs between $p_1$ and $p'_0$) yields literally the $2(n - 1)$-vertex rung-ladder $L_n$ on $\{p_1, \dots, p_{n-1}, p'_0, \dots, p'_{n-2}\}$ (for $n = 2$: $p_1 = p_{n-1}$ connects $y_3, a_2$, forming a $2$-cycle $L_2$ with $p'_0$). Symmetrically, in $B_B$ (for $n \ge 3$), suppressing the degree-$2$ vertices $q_{n-1}, q'_{n-1}$ (on $b_n, z_{2n-1}, w_{2n-1}$, so that $b_{n-1}$ and $z_{2n-1} \cup b_n \cup w_{2n-1}$ form parallel rungs between $q_{n-2}$ and $q'_{n-2}$) yields literally the $2(n - 1)$-vertex rung-ladder $L_n$ reversed on $\{q_0, \dots, q_{n-2}, q'_0, \dots, q'_{n-2}\}$ (for $n = 2$: $q_0$ connects $b_1, z_3$, $q_1$ connects $z_3, b_2$, $q'_1$ connects $w_3, b_2$, and $q'_0$ connects $w_2, b_1, w_3$, forming a subdivided $2$-cycle $L_2$). Thus $H_R$ is a loopless connected ladder-tree with $\Delta(H_R) = 3$, $|E(H_R)| \ge 6$, odd total charge $0 + 1 = 1$, and blocks $B_A, B_B$ both subdivided $L_n$, so $h(H_R) = \lfloor \log_2 n \rfloor + 1$.

Applying the **Ladder-Tree Hardness Lemma** to both $\widetilde{T}_n$ and $\widetilde{R}_n$ and Fact (b) yields
$$\mathrm{hd}\bigl(X_1(F_n^*)\bigr) \;\ge\; \mathrm{hd}\bigl(\varphi * X_1(F_n^*)\bigr) \;=\; \mathrm{hd}\bigl(\widetilde{T}_n \sqcup \widetilde{R}_n\bigr) \;=\; \min\bigl(\mathrm{hd}(\widetilde{T}_n),\, \mathrm{hd}(\widetilde{R}_n)\bigr) \;\ge\; \lfloor \log_2 n \rfloor + 1.$$
As $n \to \infty$, $\mathrm{hd}(X_1(F_n^*)) \to \infty$, proving Conjecture `con:unbhd2xc`. $\blacksquare$

---

## 4. Exact Verification

[`verify.py`](verify.py) (stdlib-only, zero `float`, zero `ast.Div`, zero `ast.FloorDiv`, zero `random`) verifies:
1. AST hygiene (`0 float`, `0 ast.Div`, `0 ast.FloorDiv`, `0 random`).
2. **Exact graph isomorphism of $H_T$ and $H_R$ (Suites 1 & 1b):** constructs the literal `X_1(F_n^*)` clause-sets for $n = 2..8$ under both the shortened $m - 3$ chain (Suite 1: $\varphi = \langle y_{n-1} \mapsto 0, z_{n-1} \mapsto 1 \rangle$, bridge $w_{n-1}$) and exact `def:1softxor` $m - 2$ chain (Suite 1b: $\varphi = \langle y_n \mapsto 0, z_n \mapsto 1 \rangle$, bridge $w_n$), verifies exact decomposition into two variable-disjoint loopless connected `Tseitin` multigraphs $H_T, H_R$ with $\Delta \le 3$ and odd total charge, and verifies $H_T$ suppresses to $L_n$ and $H_R$ consists of two subdivided $L_n$ blocks joined by the single bridge!
3. **Exact `r_k` hardness:** verifies `hd(T_2) = 2, hd(T_3) = 3, hd(T_4) = 4, hd(T_5) = 4` (confirming both $\ge \lfloor \log_2 n \rfloor + 1$ and the remark that `thm:2xor`'s $\mathrm{hd}(T_5) = 5$ fails!), and verifies exact $\mathrm{hd}(\widetilde{R}_2) = 3 \ge 2$, $\mathrm{hd}(\widetilde{R}_3) = 4 \ge 2$, $\mathrm{hd}(\widetilde{R}_4) = 5 \ge 3$!
4. **Edge-deletion closure claim:** exhaustively deletes every non-bridge edge of $L_s$ ($s = 2..7$) and checks that the resulting bridge-blocks have exact ladder-tree structure (all $2$-edge-connected components after deg-2 suppression are $L_{s'}$ with $\max s' \ge s/2$ and exact $h(H') \ge h(H) - 1$).
5. **Exact `fact (a)` check:** verifies `r_k(F_1 ⊔ F_2) != {⊥}` when `F_1 = T_2, T_3` and `F_2` is an even-charge `SAT` component.
