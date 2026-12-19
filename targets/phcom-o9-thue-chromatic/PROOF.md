# Proof of $\Sigma_2^p$-Completeness of Thue Chromatic Number (`[*O9]`)

- **Target:** `targets/phcom-o9-thue-chromatic` (`phcom.pdf`, Open Problem `[*O9]`, p. 30; Alon–Grytczuk–Hałuszczak–Riordan 2002)
- **Label:** Written proof, internally audited pending; all key lemmas and end-to-end instances verified by exact zero-float computation (`verify.py`)
- **Author:** `attack2-4`

---

## 1. Exact Problem Statement & Main Theorem

From Marcus Schaefer and Christopher Umans, *"Completeness in the Polynomial-Time Hierarchy: A Compendium"* (2002/2008, `phcom.pdf`, Open Problem `[*O9]`, p. 30), introduced in N. Alon, J. Grytczuk, M. Hałuszczak, and O. Riordan, *"Nonrepetitive colorings of graphs"*, *Random Structures & Algorithms* 21(3–4):336–346, 2002:

> **`[*O9]` THUE CHROMATIC NUMBER**
>
> **Given:** A graph $G = (V, E)$, integer $k$. A word $w$ is *square-free* (or *non-repetitive*) if there are no $u, v, w'$ such that $w = uvvw'$ (with $v$ not the empty word). A *non-repetitive $k$-(vertex) coloring* of $G$ is a $k$-coloring $c : V \to \{1, \dots, k\}$ of $G$ such that for any (simple) path in $G$, the sequence of colors along the path is square-free. The smallest $k$ such that $G$ has a non-repetitive $k$-coloring is called the *Thue chromatic number* $\pi(G)$ of $G$.
>
> **Question:** Is the Thue chromatic number of $G$ at most $k$ (i.e., $\pi(G) \le k$)?

Equivalently, a coloring $c : V(G) \to \{1, \dots, k\}$ is *non-repetitive* if there is no simple path $(v_1, v_2, \dots, v_{2h})$ ($h \ge 1$, all $v_s$ distinct) in $G$ such that $c(v_s) = c(v_{h+s})$ for all $s \in \{1, \dots, h\}$. Notice in particular:
- $h = 1$ requires $c$ to be a proper vertex coloring ($c(u) \neq c(v)$ for every edge $uv \in E(G)$);
- $h = 2$ requires $c$ to have no bicolored $P_4$ (i.e., $c$ is a *star coloring*).

**Theorem 1.** *`THUE CHROMATIC NUMBER` (`[*O9]`) is $\Sigma_2^p$-complete.*

*Membership in $\Sigma_2^p$.* Given $(G, k)$ (if $k \ge |V(G)|$ the answer is trivially YES, since assigning distinct colors to all vertices is non-repetitive; thus we may assume $k < |V(G)|$), $\pi(G) \le k$ holds iff
$$\exists\, c : V(G) \to \{1, \dots, k\}\;\; \forall\, P = (v_1, \dots, v_{2h})\;\; \big(P \text{ is a simple path in } G \implies \exists s \in [h],\; c(v_s) \neq c(v_{h+s})\big).$$
Both $c$ and $P$ have description length polynomial in $|V(G)|$, and the inner predicate is decidable in polynomial time. Hence `THUE CHROMATIC NUMBER` $\in \Sigma_2^p$.

To prove $\Sigma_2^p$-hardness, we give a polynomial-time many-one reduction from the canonical $\Sigma_2^p$-complete problem $\text{co-}\forall\exists\text{-3SAT}$ (equivalently $\exists\forall\text{-3DNF}$):
- **Input:** A 3-CNF formula $\varphi(x, y) = C_1 \wedge C_2 \wedge \dots \wedge C_m$ over existential variables $x = (x_1, \dots, x_p)$ and universal variables $y = (y_1, \dots, y_q)$.
- **Question:** Does there exist $x \in \{0, 1\}^p$ such that for all $y \in \{0, 1\}^q$, $\varphi(x, y) = \text{False}$ (i.e., $\exists x \forall y\,\neg\varphi(x, y)$)?

By standard polynomial-time preprocessing (deduplicating repeated literals within a clause, removing tautological clauses containing $z \vee \neg z$, padding clauses of size $< 3$ via fresh universal dummy variables $d$ as $(C \vee d) \wedge (C \vee \neg d)$, and handling trivial edge cases with $p = 0$, $q = 0$, or $m = 0$ directly), we may assume without loss of generality that $p \ge 1$, $q \ge 1$, $m \ge 1$, and every clause $C_j$ is a disjunction of $3$ literals over $3$ pairwise distinct variables among $z_1, \dots, z_n$ ($n = p + q$, where $z_r = x_r$ for $1 \le r \le p$ and $z_{p+s} = y_s$ for $1 \le s \le q$).

Our reduction constructs $(G, k)$ with $|V(G)| = O((n + m)^2)$, $|E(G)| = O((n + m)^3)$, and $k = O(n + m)$, in two clean layers:
1. **Layer 1 (Base Graph $H$):** An undirected connected graph $H$ with vertex color classes $U_1, \dots, U_M$ (each of size $\ge 3$) and $p$ existential choice vertices $v_{x_1}, \dots, v_{x_p}$ such that assigning $U_\ell \mapsto \ell$ and $v_{x_r} \mapsto a_{r, x_r}$ yields a non-repetitive coloring of $H$ iff $\forall y\,\neg\varphi(x, y)$.
2. **Layer 2 (List Elimination via 1-Subdivision & Consistency Cliques):** Replacing $H$ by its 1-subdivision $H'$ and attaching (i) a clique $Q_\ell \cong K_{k-2}$ to each regular class $U_\ell$, (ii) a shared choice clique $(Q_{x_r}, t_r, f_r)$ to each existential triple $(U_{r,0}, U_{r,1}, v_{x_r})$, and (iii) a single bipartite gadget $B_0 = (X_0, W_0) \cong K_{k-2, \max(k, 2|E(H)|)}$ to the subdivision vertices $E(H')$.

---

## 2. Preliminaries: Square-Free Thue Word and Periodic Intervals

**Lemma 1 (Thue–Morse Derived Square-Free Word).** *Let $M_0 M_1 M_2 \dots \in \{0, 1\}^\omega$ be the Thue–Morse word defined by $M_r = s_2(r) \bmod 2$ (where $s_2(r)$ is the binary digit sum of $r$). Let $n_0 < n_1 < n_2 < \dots$ be the indices with $M_{n_j} = 0$, and set $t_j = n_{j+1} - n_j - 1$ for $j \ge 0$. Then:*
1. *$t_j \in \{0, 1, 2\}$ for all $j \ge 0$;*
2. *the infinite word $t = t_0 t_1 t_2 \dots$ is square-free;*
3. *for every $N \ge 12$, the prefix $t_0 t_1 \dots t_{N-1}$ contains each symbol $0, 1, 2$ at least $3$ times, and is computable in $O(N \log N)$ time.*

*Proof.* Observe that $M_{2r} = M_r$ and $M_{2r+1} = 1 - M_r$ for all $r \ge 0$, so every aligned block $M_{2r} M_{2r+1}$ is either $01$ or $10$. Consequently, $M$ contains neither $000$ nor $111$, and every occurrence of $00$ or $11$ starts at an odd index.

We first prove that $M$ is *overlap-free* (contains no factor $a u a u a$ with $a \in \{0, 1\}$ and $u \in \{0, 1\}^*$). Suppose for contradiction that $M$ has an overlap $M_i \dots M_{i+2d}$ of minimum half-period $d = |au| \ge 1$.
- If $d = 1$, then $M_i M_{i+1} M_{i+2} = aaa$, impossible since $M$ avoids $000$ and $111$.
- If $d \ge 3$ is odd, then $M_i \dots M_{i+d}$ cannot contain any $00$ or $11$ (otherwise that equal pair would occur at indices of opposite parity at offset $0$ and offset $d$, contradicting that $00, 11$ only start at odd indices). Hence $M_i \dots M_{i+d}$ strictly alternates $0$ and $1$, forcing $M_{i+d} = 1 - M_i \neq M_i$ (as $d$ is odd), contradiction.
- Thus $d = 2d'$ is even ($d' \ge 1$). If $i$ is even, taking the even-indexed entries $M_{i+2s} = M_{i/2 + s}$ for $0 \le s \le 2d'$ gives an overlap in $M$ of half-period $d' < d$, contradicting minimality. If $i$ is odd, then $i - 1$ is even and $M_{i-1} = 1 - M_i = 1 - M_{i+2d'} = M_{i+2d'-1} = 1 - M_{i+4d'} = M_{i+4d'-1}$, so shifting left by $1$ produces an overlap starting at even index $i - 1$ with half-period $2d'$, whose even-indexed subsequence again has half-period $d' < d$, contradiction.

Now, since $M$ avoids $111$, the number $t_j$ of $1$'s between consecutive $0$'s lies in $\{0, 1, 2\}$. If $t$ contained a square $t_r \dots t_{r+h-1} = t_{r+h} \dots t_{r+2h-1}$ ($h \ge 1$), then the factor of $M$ from index $n_r$ to $n_{r+2h}$ would be
$$0\,1^{t_r}\,0\,\cdots\,0\,1^{t_{r+h-1}}\,0\,1^{t_{r+h}}\,\cdots\,0\,1^{t_{r+2h-1}}\,0 = 0\,w\,0\,w\,0,$$
an overlap in $M$, contradiction. Finally, direct computation yields $n_0, \dots, n_{12} = 0, 3, 5, 6, 9, 10, 12, 15, 17, 18, 20, 23, 24$, so $t_0 \dots t_{11} = 2, 1, 0, 2, 0, 1, 2, 1, 0, 1, 2, 0$, which contains each of $0, 1, 2$ four times ($\ge 3$). Since $n_j \le 3j$, computing $t_0 \dots t_{N-1}$ takes $O(N \log N)$ time. $\blacksquare$

**Lemma 2 (Periodic Interval Lemma).** *Let $h \ge 1$, and let $S = [I, J] \subseteq \{1, 2, \dots, 2h\}$ be a non-empty contiguous interval of integers such that for every $s \in \{1, \dots, h\}$, $s \in S \iff s + h \in S$. Then $S = \{1, 2, \dots, 2h\}$.*

*Proof.* Since $S \neq \emptyset$ and is closed under $s \leftrightarrow s \pm h$ within $\{1, \dots, 2h\}$, $S$ intersects both $[1, h]$ and $[h+1, 2h]$. Because $S = [I, J]$ is contiguous, $S \cap [1, h] = [I, h]$ and $S \cap [h+1, 2h] = [h+1, J]$. By periodicity, $(S \cap [1, h]) + h = S \cap [h+1, 2h]$, i.e., $[I + h, 2h] = [h + 1, J]$. Comparing endpoints gives $I = 1$ and $J = 2h$. $\blacksquare$

---

## 3. Layer 1: Construction and Analysis of the Base Graph $H$

Given a 3-CNF formula $\varphi(x_1, \dots, x_p, y_1, \dots, y_q) = C_1 \wedge \dots \wedge C_m$ ($n = p + q$, $z_1 = x_1, \dots, z_p = x_p$, $z_{p+1} = y_1, \dots, z_n = y_q$), let $J_i = (j_{i, 1} < j_{i, 2} < \dots < j_{i, d_i}) \subseteq \{1, \dots, m\}$ be the sorted list of clause indices in which variable $z_i$ occurs ($d_i = |J_i| \ge 0$).

We construct an undirected graph $H$ whose vertices are partitioned into named **fixed color classes** $U_\ell$ ($\ell \in \{1, \dots, M\}$) plus $p$ **choice vertices** $v_{x_1}, \dots, v_{x_p}$:

1. **Variable gadgets ($1 \le i \le n$):**
   Create junction vertices $b_1, \dots, b_{n+1}$ with classes $\text{B}_1, \dots, \text{B}_{n+1}$.
   For each $i \in \{1, \dots, n\}$ and each bit $\beta \in \{0, 1\}$, construct a branch path $P_i^\beta$ from $b_i$ to $b_{i+1}$:
   - Start with a branch-entry vertex $u_{i, \beta}$ adjacent to $b_i$. Its class is $A_{i, \beta}$ if $i \le p$ (existential), and $A_i$ if $i > p$ (universal).
   - For each $j \in J_i$ in increasing order, append a 3-vertex segment $l_{i, j}^\beta - m_{i, j}^\beta - r_{i, j}^\beta$ with classes $L_{i, j}, C_j, R_{i, j}$ respectively.
   - Connect the last vertex of $P_i^\beta$ ($r_{i, j_{i, d_i}}^\beta$, or $u_{i, \beta}$ if $J_i = \emptyset$) to $b_{i+1}$.
   *Interpretation:* Traversing $P_i^\beta$ represents assigning $z_i = \beta$, leaving the opposite branch $P_i^{1-\beta}$ unused (free for clauses).

2. **Clause gadgets ($1 \le j \le m$) and sink:**
   For each $j \in \{1, \dots, m\}$, create an entry vertex $p_j$ (class $P_j$) and an exit vertex $q_j$ (class $Q_j$). Add edges $b_{n+1} - p_1$, $q_j - p_{j+1}$ for $1 \le j < m$, and $q_m - v_{\text{sink}}$ where $v_{\text{sink}}$ has class $\text{SINK}$.
   For each literal in clause $C_j$:
   - if the literal is $+z_i$, connect $p_j - m_{i, j}^0 - q_j$ (free when $z_i = 1$);
   - if the literal is $\neg z_i$, connect $p_j - m_{i, j}^1 - q_j$ (free when $z_i = 0$).

3. **Snout $S$ and bypass vertices $g_1, \dots, g_p$:**
   Let $\mathcal{W} = (\mathcal{W}_1, \dots, \mathcal{W}_L)$ be the exact sequence of vertex classes encountered along any canonical traversal from $b_1$ to $q_m$:
   - for $i = 1, \dots, n$: $\text{B}_i$, then $(\text{CHOICE}, i)$ if $i \le p$ else $A_i$, then $(L_{i, j}, C_j, R_{i, j})_{j \in J_i}$;
   - then $\text{B}_{n+1}$;
   - then $(P_j, C_j, Q_j)_{j=1}^m$.
   Note $L = 2n + 12m + 1$. Create a path $S = (s_1 - s_2 - \dots - s_L)$ where vertex $s_t$ receives class $\mathcal{W}_t$ (so for each $r \in \{1, \dots, p\}$, the unique snout vertex with $\mathcal{W}_t = (\text{CHOICE}, r)$ is the choice vertex $v_{x_r}$). Add the bridge edge $s_L - b_1$.
   For each $r \in \{1, \dots, p\}$, note that $v_{x_r} = s_{t_r}$ satisfies $1 < t_r < L$ (as $s_1$ has class $\text{B}_1$ and $s_L$ has class $Q_m$) and no two choice vertices are adjacent (separated by at least $\text{B}_{r+1}$). Add a **bypass vertex** $g_r$ of fresh class $G_r$ adjacent to $s_{t_r - 1}$ and $s_{t_r + 1}$.
   Call the subgraph constructed in Steps 1–3 $H_0$.

4. **Thue tail $A$, separation 2-paths, and class-size padding:**
   We plan a list $\mathcal{L}$ of attachments to ensure that every fixed class has size $\ge 3$ and every existential pair $(A_{r, 0}, A_{r, 1})$ has an edge between them:
   - First, for each $r \in \{1, \dots, p\}$, include one **2-path attachment** $(d_{r, 0} - d_{r, 1})$ with $d_{r, 0} \in A_{r, 0}$ and $d_{r, 1} \in A_{r, 1}$.
   - Next, for every fixed class $\mathcal{C}$ in $H_0$ whose total count (in $H_0$ plus the 2-path attachments above) is $c < 3$, include $3 - c$ **pendant leaf attachments** of class $\mathcal{C}$.
   Set $N = \max(12, |\mathcal{L}| + 2)$, and let $t_0 t_1 \dots t_{N-1} \in \{0, 1, 2\}^N$ be the Thue square-free prefix from Lemma 1. Create a path $A = (a_0 - a_1 - \dots - a_{N-1})$ where $a_s$ has fresh class $T_{t_s} \in \{T_0, T_1, T_2\}$, and attach $a_0$ to $v_{\text{sink}}$ by the single bridge edge $v_{\text{sink}} - a_0$. For the $s$-th attachment in $\mathcal{L}$ ($1 \le s \le |\mathcal{L}|$), attach its root ($d_{r, 0}$ for a 2-path, or the leaf itself) by a single edge to $a_s$.

Call the resulting graph $H$, and let $U_1, \dots, U_M$ be all fixed color classes of $H$ (indexed bijectively by $\{1, \dots, M\}$). By construction:
- **(P1)** $H^- := H \setminus \{v_{x_1}, \dots, v_{x_p}\}$ is **connected** (because each $v_{x_r}$ is bypassed by $s_{t_r-1} - g_r - s_{t_r+1}$).
- **(P2)** Every fixed color class $U_\ell$ ($\ell \in [M]$) has size **$|U_\ell| \ge 3$** (including $T_0, T_1, T_2$ by Lemma 1(3)).
- **(P3)** For every $r \in \{1, \dots, p\}$, there is a path $a_s - d_{r, 0} - d_{r, 1}$ in $H$ with $d_{r, 0} \in U_{A_{r, 0}}$ and $d_{r, 1} \in U_{A_{r, 1}}$.

For any truth assignment $x = (x_1, \dots, x_p) \in \{0, 1\}^p$, define the vertex coloring $c_H^{(x)} : V(H) \to \{1, \dots, M\}$ by assigning each $u \in U_\ell$ color $\ell$, and assigning each choice vertex $v_{x_r}$ the color of class $A_{r, x_r}$.

**Lemma 3 (Layer 1 Correctness).** *For every $x \in \{0, 1\}^p$, the coloring $c_H^{(x)}$ of $H$ is non-repetitive if and only if $\forall y \in \{0, 1\}^q,\; \neg\varphi(x, y)$.*

*Proof.*
$(\Rightarrow)$ If there exists $y \in \{0, 1\}^q$ satisfying $\varphi(x, y)$, let $\sigma = (\sigma_1, \dots, \sigma_L)$ be the path in $H_0 \setminus S$ starting at $b_1$, traversing $P_i^{x_i}$ for $1 \le i \le p$ and $P_{p+s}^{y_s}$ for $1 \le s \le q$, and then traversing $p_j - m_{i_j, j}^{\text{free}} - q_j$ for each clause $C_j$ using a true literal of $C_j$ under $(x, y)$. Since each true literal's vertex $m_{i_j, j}^{\text{free}}$ lies on the untraversed branch of $z_{i_j}$ and distinct clauses use distinct $m$-vertices, $\sigma$ is a simple path disjoint from $S$. Together with the bridge edge $s_L - b_1$, $(s_1, \dots, s_L, \sigma_1, \dots, \sigma_L)$ is a simple square path in $H$ under $c_H^{(x)}$.

$(\Leftarrow)$ Suppose $\forall y\,\neg\varphi(x, y)$, and assume for contradiction that $P = (\pi_1, \dots, \pi_h, \sigma_1, \dots, \sigma_h)$ ($h \ge 1$) is a simple square path in $H$ under $c_H^{(x)}$.
1. *Avoiding the Thue tail $A$:* Suppose $P \cap A \neq \emptyset$. Every connected component of $H \setminus A$ (namely $H_0$ and each attached leaf or 2-path) connects to $A$ by a single edge; hence $P \cap A$ is a single non-empty contiguous interval of vertices along $P$. Since the colors $\{T_0, T_1, T_2\}$ appear *exclusively* on $A$, the set of indices in $\{1, \dots, 2h\}$ whose color lies in $\{T_0, T_1, T_2\}$ is a non-empty contiguous interval periodic with period $h$. By Lemma 2, all $2h$ vertices of $P$ lie in $A$, contradicting Lemma 1(2). Thus $P \cap A = \emptyset$.
2. *Staying in $H_0$ and avoiding $v_{\text{sink}}, g_1, \dots, g_p$:* Every component of $H \setminus A$ other than $H_0$ has at most $2$ vertices of distinct colors ($A_{r, 0} \neq A_{r, 1}$), so $P \subseteq H_0$. Inside $H_0$, each of the colors $\text{SINK}, G_1, \dots, G_p$ appears **only once** (their other copies are leaves on $A$). Since every color in a square appears at least twice, $P$ avoids $v_{\text{sink}}$ and all $g_1, \dots, g_p$.
3. *Neither wholly in $S$ nor wholly in $H_0 \setminus S$:*
   - In $S$, every color outside $\{C_1, \dots, C_m\}$ appears at most once; since no two $C_j$-colored vertices are adjacent in $S$, no square path lies wholly in $S$.
   - In $H_0 \setminus (S \cup \{v_{\text{sink}}\})$, every color in $\{\text{B}_1, \dots, \text{B}_{n+1}, P_1, \dots, P_m, Q_1, \dots, Q_m, A_{1, 0}, A_{1, 1}, \dots, A_{p, 0}, A_{p, 1}\}$ appears only once; hence $P$ cannot lie wholly in $H_0 \setminus S$ while visiting any of $b_i, p_j, q_j, u_{r, 0}, u_{r, 1}$. Removing those vertices from $H_0 \setminus (S \cup \{v_{\text{sink}}\})$ leaves disjoint induced subpaths of individual branches $P_i^\beta$, on each of which all vertex colors are pairwise distinct. Hence $P \not\subseteq H_0 \setminus S$.
4. *Crossing the bridge $s_L - b_1$:* Because $P$ avoids $g_1, \dots, g_p$, $S$ is a simple path $s_1 - \dots - s_L$ separated from $H_0 \setminus S$ by the single bridge edge $s_L - b_1$. Thus $P$ crosses $s_L - b_1$ exactly once. Reversing $P$ if necessary (the reversal of a square is a square), assume $s_L$ immediately precedes $b_1$ in $P$, so all vertices of $P$ up to $s_L$ lie in $S$ and all vertices from $b_1$ onward lie in $H_0 \setminus S$.
   Color $Q_m$ appears only twice in $H_0$: at $s_L \in S$ and at $q_m \in H_0 \setminus S$. Thus $s_L = \pi_t$ and $q_m = \sigma_t$ for some $t \in [h]$. If $t < h$, then $\pi_{t+1} = b_1$ (color $\text{B}_1$), forcing $\sigma_{t+1}$ to be a neighbor of $q_m$ of color $\text{B}_1$; impossible, as $N_{H_0}(q_m)$ contains only colors $C_m$ and $\text{SINK}$. Therefore $t = h$, so $\pi_h = s_L$, $\sigma_h = q_m$, and $\sigma_1 = b_1$.
   Since $\sigma_1 = b_1$ has color $\text{B}_1$ and the unique vertex of color $\text{B}_1$ in $S$ is $s_1$, we have $\pi_1 = s_1$. Because $S$ is a simple path from $s_1$ to $s_L$, $\pi_1 \dots \pi_h = (s_1, \dots, s_L)$ and $h = L$.
5. *Extracting a satisfying assignment $y$:* Now $(\sigma_1, \dots, \sigma_L)$ is a simple path in $H_0 \setminus S$ starting at $b_1$ with color sequence $\mathcal{W}^{(x)}_1 \dots \mathcal{W}^{(x)}_L$.
   - *Variable phase ($1 \le i \le n$):* Inductively arriving at $b_i$, the next required color is $A_{i, x_i}$ (if $i \le p$), whose unique neighbor of $b_i$ is $u_{i, x_i}$, or $A_i$ (if $i > p$), forcing a step to $u_{i, y_{i-p}}$ for a unique bit $y_{i-p} \in \{0, 1\}$. Thereafter, from $u_{i, \beta}$ through each segment $(L_{i, j}, C_j, R_{i, j})_{j \in J_i}$ to $\text{B}_{i+1}$, every vertex along $P_i^\beta$ has a **unique** neighbor of the next required color (in particular, at $m_{i, j}^\beta$, its neighbors have distinct colors $L_{i, j}, R_{i, j}, P_j, Q_j$, so $R_{i, j}$ forces stepping to $r_{i, j}^\beta$). Thus $\sigma$ traverses the entire branch $P_i^{\beta_i}$ ($\beta_i = x_i$ for $i \le p$, $\beta_i = y_{i-p}$ for $i > p$) and arrives at $b_{n+1}$.
   - *Clause phase ($1 \le j \le m$):* From $b_{n+1}$ (resp. $q_{j-1}$), the unique neighbor of color $P_j$ is $p_j$. From $p_j$, the neighbors of color $C_j$ are precisely the vertices $m_{i, j}^{\text{free}}$ for the literals of $C_j$. Since $\sigma$ is simple, it must visit some $m_{i, j}^{\text{free}}$ not traversed in the variable phase, which holds iff that literal is true under $(x, y)$. Then the unique neighbor of color $Q_j$ is $q_j$.
   Hence $(x, y)$ satisfies every clause $C_1, \dots, C_m$, contradicting $\forall y\,\neg\varphi(x, y)$. $\blacksquare$

---

## 4. Layer 2: Construction of $(G, k)$

Let $M$ be the number of fixed color classes $U_1, \dots, U_M$ of $H$, and set
$$k := M + 2.$$
(Since $M \ge 3$, we have $k \ge 5$.) We construct the uncolored simple graph $G$ from $H$ as follows:

1. **1-Subdivision $H'$:** Replace every edge $uv \in E(H)$ by a 2-edge path $u - e_{uv} - v$ introducing a new subdivision vertex $e_{uv}$. Denote the set of all subdivision vertices by $E(H')$, so $V(H') = V(H) \sqcup E(H')$.
2. **Regular consistency cliques $Q_\ell$:** For every fixed class $U_\ell$ that is *not* one of the $2p$ existential classes $U_{A_{r, 0}}, U_{A_{r, 1}}$ ($1 \le r \le p$), introduce a private clique $Q_\ell \cong K_{k-2}$ ($= K_M$) and add all edges between $U_\ell$ and $Q_\ell$.
3. **Shared choice cliques $(Q_{x_r}, t_r, f_r)$ ($1 \le r \le p$):** For each existential variable $x_r$, introduce a private clique $Q_{x_r} \cong K_{k-3}$ ($= K_{M-1}$) together with two non-adjacent vertices $t_r, f_r$, both completely joined to $Q_{x_r}$. Add all edges between:
   - $U_{A_{r, 0}}$ and $Q_{x_r} \cup \{f_r\}$ (note $Q_{x_r} \cup \{f_r\} \cong K_{k-2}$);
   - $U_{A_{r, 1}}$ and $Q_{x_r} \cup \{t_r\}$ (note $Q_{x_r} \cup \{t_r\} \cong K_{k-2}$);
   - $v_{x_r}$ and $Q_{x_r}$ (and *neither* $t_r$ nor $f_r$).
4. **Subdivision-uniformity gadget $B_0 = (X_0, W_0)$:** Let $X_0$ be an independent set of size $k - 2 = M$ and $W_0$ be an independent set of size $W := \max(k, 2|E(H')|)$, with all edges between $X_0$ and $W_0$ (so $B_0 \cong K_{k-2, W}$). For each subdivision vertex $e \in E(H')$, join $e$ to **two private vertices** $w_{e, 1}, w_{e, 2} \in W_0$ (so each $w \in W_0$ has at most one neighbor in $E(H')$).

The output of the reduction is the pair $(G, k)$.

---

## 5. Completeness (Zero-Leakage Theorem)

**Lemma 4 (Completeness / Zero-Leakage).** *If $\exists x \in \{0, 1\}^p$ such that $\forall y \in \{0, 1\}^q,\; \neg\varphi(x, y)$, then $\pi(G) \le k$.*

*Proof.* Fix $x \in \{0, 1\}^p$ with $\forall y\,\neg\varphi(x, y)$. By Lemma 3, $c_H := c_H^{(x)} : V(H) \to \{1, \dots, M\}$ is non-repetitive on $H$. Using color set $\{0, 1, \dots, M, b_0\}$ of size $k = M + 2$ (where $0$ is the subdivision color and $b_0 := M + 1$ is the guard color), extend $c_H$ to $c : V(G) \to \{0, 1, \dots, M, b_0\}$ as follows:
- $c(e) = 0$ for all $e \in E(H')$;
- for each regular class $U_\ell$ (color $\ell \in [M]$), color $Q_\ell$ bijectively with $\{1, \dots, M, b_0\} \setminus \{\ell\}$;
- for each existential $r \in [p]$ with $a_{r, 0} := \text{color}(U_{A_{r, 0}})$ and $a_{r, 1} := \text{color}(U_{A_{r, 1}})$, color $Q_{x_r}$ bijectively with $\{1, \dots, M, b_0\} \setminus \{a_{r, 0}, a_{r, 1}\}$, set $c(t_r) = a_{r, 0}$, and set $c(f_r) = a_{r, 1}$;
- in $B_0$, color $X_0$ bijectively with $\{1, \dots, M\}$ and set $c(w) = b_0$ for all $w \in W_0$.

We prove $c$ is non-repetitive on $G$. Suppose for contradiction that $P = (p_1, \dots, p_h, q_1, \dots, q_h)$ ($h \ge 1$) is a simple square path in $G$ ($c(p_s) = c(q_s)$ for all $s \in [h]$, $p_h q_1 \in E(G)$). Let
$$Z := \{s \in [h] : c(p_s) = c(q_s) = 0\}.$$
Note that deleting the color-$0$ set $E(H')$ disconnects $G$ into pairwise disjoint connected components:
- $B_0 = X_0 \cup W_0$;
- $U_\ell \cup Q_\ell$ for each regular class $\ell$;
- $C_r := U_{A_{r, 0}} \cup U_{A_{r, 1}} \cup \{v_{x_r}\} \cup Q_{x_r} \cup \{t_r, f_r\}$ for each $r \in [p]$.

**Case 1: $Z = \emptyset$.** Then $P$ contains no vertex of $E(H')$, so $P$ lies entirely inside one component of $G \setminus E(H')$.
- In $B_0$, every color in $X_0$ appears only once and $W_0$ is monochromatic independent; hence no square path exists in $B_0$ (any square of half-length $h \ge 1$ requires $h \ge 2$ since $W_0$ is independent, forcing some color of $X_0$ to repeat).
- In $U_\ell \cup Q_\ell$, every color in $Q_\ell$ appears only once and $U_\ell$ is monochromatic independent; hence no square path exists.
- In $C_r$, every color in $Q_{x_r}$ appears only once, so $P$ cannot visit $Q_{x_r}$. Deleting $Q_{x_r}$ from $C_r$ leaves two disjoint stars (centered at $f_r$ with leaves $U_{A_{r, 0}}$, and centered at $t_r$ with leaves $U_{A_{r, 1}}$; remember $H$ was 1-subdivided so there are no direct edges between $U_{A_{r, 0}}$ and $U_{A_{r, 1}}$) plus the isolated vertex $v_{x_r}$. Every component of $C_r \setminus Q_{x_r}$ is a star whose maximum simple path has at most $3$ vertices (`a, b, a`), so no square exists.

**Case 2: $Z \neq \emptyset$.** Partition $[h] \setminus Z$ into maximal contiguous intervals $I_1, \dots, I_s$. Fix any such interval $I = [L, R] \subseteq [h] \setminus Z$. Since $Z \neq \emptyset$, $I \subsetneq [h]$, so either $L > 1$ (with $L - 1 \in Z$) or $R < h$ (with $R + 1 \in Z$). Hence there is an endpoint $t \in \{L, R\}$ such that both $p_t$ and $q_t$ have a neighbor of color $0$ (in $E(H')$) along $P$. Notice that the *only* vertices in $G$ adjacent to $E(H')$ are $W_0$ (color $b_0$) and $V(H)$ (colors in $\{1, \dots, M\}$). Let $a := c(p_t) = c(q_t) \neq 0$.

- *Subcase 2A ($a = b_0$):* Since $p_t$ and $q_t$ have color $b_0$ and are adjacent to $E(H')$, both $p_t, q_t \in W_0$ (no $q_{b_0} \in Q_\ell$ or $Q_{x_r}$ is adjacent to $E(H')$). Since $p_L \dots p_R$ and $q_L \dots q_R$ avoid $E(H')$, both lie in $B_0$.
  - If $|I| \ge 2$, then the neighbors of $p_t$ and $q_t$ inside $I$ (at index $t \pm 1$) are two distinct vertices of $X_0$ of the same color, contradicting that $X_0$ is rainbow.
  - Thus $|I| = 1$ ($L = R = t$). Because each vertex in $W_0$ has **only one** neighbor in $E(H')$, we cannot have both $t - 1 \in Z$ and $t + 1 \in Z$; hence $t = 1$ (with $2 \in Z$) or $t = h$ (with $h - 1 \in Z$).
    - If $t = 1$, then $p_1, q_1 \in W_0$ and $p_2, q_2 \in E(H')$. Look at $p_h$, which is adjacent to $q_1 \in W_0$: since $q_2$ is already the unique neighbor of $q_1$ in $E(H')$ and $p_h \neq q_2$, we must have $p_h \in X_0$. Hence $h \notin Z$. Let $I_{\text{last}} = [L', h]$ be the maximal interval of $[h] \setminus Z$ containing $h$. Since $2 \in Z$, we have $L' \ge 3$ and $L' - 1 \in Z$, so $p_{L'}$ is adjacent to $E(H')$ while lying in the same component $B_0$ as $p_h \in X_0$. Thus $p_{L'} \in W_0$ (color $b_0$). Since $p_h \in X_0$ and $p_{L'} \in W_0$, we have $|I_{\text{last}}| \ge 2$ with endpoint color $b_0$, which we just showed is impossible!
    - Symmetrically, if $t = h$, then $q_1 \in X_0$, so $1 \notin Z$ and the first interval $I_{\text{first}} = [1, R']$ has $R' + 1 \in Z$, $q_{R'} \in W_0$, and $|I_{\text{first}}| \ge 2$, contradiction.
  Hence Subcase 2A never occurs.

- *Subcase 2B ($a$ is a regular color $\ell$):* Since $p_t, q_t$ are adjacent to $E(H')$ and have color $\ell$, both lie in $U_\ell$, so $p_L \dots p_R$ and $q_L \dots q_R$ lie in $U_\ell \cup Q_\ell$. If $|I| \ge 2$, the neighbors of $p_t, q_t$ inside $I$ are two distinct vertices of $Q_\ell$ of the same color, contradicting that $Q_\ell$ is rainbow. Hence $|I| = 1$, and $p_t, q_t \in U_\ell \subseteq V(H)$.

- *Subcase 2C ($a \in \{a_{r, 0}, a_{r, 1}\}$ for some $r \in [p]$):* Since $p_t, q_t$ are adjacent to $E(H')$ and have color $a$, both lie in $U_{A_{r, 0}} \cup U_{A_{r, 1}} \cup \{v_{x_r}\} \subseteq C_r$, so $p_L \dots p_R$ and $q_L \dots q_R$ lie in $C_r$. Suppose $|I| \ge 2$, and let $p', q'$ be the neighbors of $p_t, q_t$ inside $I$ (at index $t \pm 1$), with common color $d = c(p') = c(q') \notin \{0, a\}$.
  - If $d \notin \{a_{r, 0}, a_{r, 1}\}$, then $p', q' \in Q_{x_r}$ are distinct vertices of the same color, contradicting that $Q_{x_r}$ is rainbow.
  - If $d \in \{a_{r, 0}, a_{r, 1}\} \setminus \{a\}$ (say $a = a_{r, 0}, d = a_{r, 1}$), then inside $C_r$ the vertex $v_{x_r}$ has *no* neighbor of color $a_{r, 1}$, and every vertex of $U_{A_{r, 0}}$ has *only one* neighbor of color $a_{r, 1}$, namely $f_r$. Hence $p' = f_r = q'$, contradicting $p' \neq q'$.
  Therefore $|I| = 1$, and $p_t, q_t \in V(H)$.

Combining Subcases 2A–2C, every vertex of $P$ outside $E(H')$ lies in $V(H)$; that is, $P \subseteq H'$. Since $H'$ is bipartite with sides $V(H)$ (colors $\neq 0$) and $E(H')$ (color $0$), color $0$ alternates strictly along $P$. Thus $c(p_1) = c(q_1)$ forces $h = 2h'$ ($h' \ge 1$) to be even. Deleting all color-$0$ vertices from $P$ yields a simple path of length $2h'$ in $H$ whose color sequence under $c_H$ is a square, contradicting Lemma 3. $\blacksquare$

---

## 6. Soundness (Star-Coloring Rigidity & Canonical Square Path)

**Lemma 5 (Soundness).** *If $\forall x \in \{0, 1\}^p\;\exists y \in \{0, 1\}^q,\; \varphi(x, y)$, then $\pi(G) > k$.*

*Proof.* Suppose for contradiction that $G$ admits a non-repetitive $k$-coloring $c : V(G) \to \{1, \dots, k\}$. In particular, $c$ is a proper coloring with no bicolored $P_4$. We establish five rigidity claims using **only** properness and the absence of bicolored $P_4$'s:

**Claim 5.1.** *There exists a 2-element set $P_0 = \{\alpha_0, \beta_0\} \subseteq [k]$ such that $c(e) \in P_0$ for all $e \in E(H')$.*

*Proof.* In $B_0 = K_{k-2, W}$ with $W = |W_0| \ge k$, $X_0$ uses at least $1$ color, so $W_0$ uses at most $k - 1 < W$ colors; by the pigeonhole principle, some color repeats on $W_0$. Consequently no color can repeat on $X_0$ (if $x_1, x_2 \in X_0$ shared a color and $w_1, w_2 \in W_0$ shared a color, $x_1 - w_1 - x_2 - w_2$ would be a bicolored $P_4$). Thus $|c(X_0)| = k - 2$, leaving $P_0 := [k] \setminus c(X_0) = \{\alpha_0, \beta_0\}$ of size $2$, and $c(W_0) \subseteq P_0$.
Now take any $e \in E(H')$, with its two private neighbors $w_1, w_2 \in W_0$.
- If $c(w_1) \neq c(w_2)$, then $c(e) \notin P_0$, so $c(e) = c(x)$ for some $x \in X_0$. Since $|W_0| \ge k \ge 5$, pick $w_3 \in W_0 \setminus \{w_1, w_2\}$; then $c(w_3) \in P_0 = \{c(w_1), c(w_2)\}$, say $c(w_3) = c(w_1)$, yielding the bicolored $P_4$ $e - w_1 - x - w_3$, contradiction.
- Hence $c(w_1) = c(w_2) \in P_0$. If $c(e) \notin P_0$, then $c(e) = c(x)$ for some $x \in X_0$, yielding the bicolored $P_4$ $e - w_1 - x - w_2$, contradiction.
Thus $c(e) \in P_0$ for every $e \in E(H')$. $\square$

**Claim 5.2.** *No vertex $z \in V(H^-)$ (where $H^- = H \setminus \{v_{x_1}, \dots, v_{x_p}\}$) is adjacent in $H'$ to both an $\alpha_0$-colored subdivision vertex and a $\beta_0$-colored subdivision vertex.*

*Proof.* Let $z \in U_\ell$ ($\ell \in [M]$). By construction, $U_\ell$ has size $|U_\ell| \ge 3$ (Property (P2)) and is completely joined to a clique $Q_\ell^* \cong K_{k-2}$ (namely $Q_\ell$ for regular classes, $Q_{x_r} \cup \{f_r\}$ for $U_{A_{r, 0}}$, and $Q_{x_r} \cup \{t_r\}$ for $U_{A_{r, 1}}$). Let $P_\ell := [k] \setminus c(Q_\ell^*)$ ($|P_\ell| = 2$); then $c(u) \in P_\ell$ for all $u \in U_\ell$.
Suppose for contradiction that $z$ is adjacent to $e_a, e_b \in E(H')$ with $c(e_a) = \alpha_0$ and $c(e_b) = \beta_0$. Then $c(z) \notin \{\alpha_0, \beta_0\}$.
Since $|U_\ell| \ge 3$ and $|P_\ell| = 2$, some color $\delta \in P_\ell$ appears on at least two distinct vertices $u_1, u_2 \in U_\ell$. Because $H$ is connected and $|V(H)| \ge 2$, $u_1$ has at least one neighbor $e_1 \in E(H')$, with $c(e_1) \in \{\alpha_0, \beta_0\}$ by Claim 5.1. If $c(e_1) \notin P_\ell$, then $c(e_1) = c(q)$ for some $q \in Q_\ell^*$, forming the bicolored $P_4$ $e_1 - u_1 - q - u_2$, contradiction. Hence $c(e_1) \in P_\ell$, and since $c(e_1) \neq c(u_1) = \delta$, we have $P_\ell = \{\delta, c(e_1)\}$.
Because $c(z) \in P_\ell \setminus \{\alpha_0, \beta_0\}$ and $c(e_1) \in \{\alpha_0, \beta_0\}$, we must have $c(z) = \delta$. Since at least two vertices of $U_\ell$ have color $\delta$, there exists $z' \in U_\ell \setminus \{z\}$ with $c(z') = \delta$. Let $\gamma$ be the unique color in $\{\alpha_0, \beta_0\} \setminus \{c(e_1)\}$; since $\delta \notin \{\alpha_0, \beta_0\}$, we have $\gamma \notin P_\ell$, so $\gamma = c(q')$ for some $q' \in Q_\ell^*$. Taking $e^* \in \{e_a, e_b\}$ with $c(e^*) = \gamma$ gives the bicolored $P_4$ $e^* - z - q' - z'$, contradiction. $\square$

**Claim 5.3.** *There exists a single color $c_0 \in P_0$ such that $c(e) = c_0$ for EVERY $e \in E(H')$.*

*Proof.* By Property (P1), $H^-$ is connected. By Claim 5.2, for each $z \in V(H^-)$, all subdivision vertices incident to $z$ share the same color in $\{\alpha_0, \beta_0\}$. Walking across the connected graph $H^-$, all subdivision vertices of edges in $H^-$ receive a single common color $c_0 \in \{\alpha_0, \beta_0\}$. For each $r \in [p]$, the two subdivision vertices incident to $v_{x_r}$ are also incident to $s_{t_r - 1}, s_{t_r + 1} \in V(H^-)$ (each already incident to edges of $H^-$ colored $c_0$), so by Claim 5.2 they also receive color $c_0$. $\square$

**Claim 5.4.** *For every fixed class $U_\ell$ ($\ell \in [M]$), there exists a single color $\alpha_\ell \in [k] \setminus \{c_0\}$ such that $c(u) = \alpha_\ell$ for all $u \in U_\ell$, and $[k] \setminus c(Q_\ell^*) = \{c_0, \alpha_\ell\}$.*

*Proof.* As in Claim 5.2, pick two distinct $u_1, u_2 \in U_\ell$ with the same color $\delta \in P_\ell = [k] \setminus c(Q_\ell^*)$, and let $e_1 \in E(H')$ be adjacent to $u_1$. By Claim 5.3, $c(e_1) = c_0$. If $c_0 \notin P_\ell$, then $c_0 = c(q)$ for some $q \in Q_\ell^*$, giving the bicolored $P_4$ $e_1 - u_1 - q - u_2$, contradiction. Hence $c_0 \in P_\ell$. Since every $u \in U_\ell$ has a neighbor in $E(H')$ (colored $c_0$), we have $c(u) \in P_\ell \setminus \{c_0\}$, a singleton $\{\alpha_\ell\}$. $\square$

**Claim 5.5.** *For every $r \in \{1, \dots, p\}$, letting $\alpha_{r, 0} := \alpha_{A_{r, 0}}$ and $\alpha_{r, 1} := \alpha_{A_{r, 1}}$, we have $\alpha_{r, 0} \neq \alpha_{r, 1}$ and $c(v_{x_r}) \in \{\alpha_{r, 0}, \alpha_{r, 1}\}$.*

*Proof.* By Property (P3), $H$ contains a path $a_s - d_{r, 0} - d_{r, 1}$ with $d_{r, 0} \in U_{A_{r, 0}}$ and $d_{r, 1} \in U_{A_{r, 1}}$. In $H'$, this yields the 4-vertex simple path
$$d_{r, 1} - e_{d_{r, 1}, d_{r, 0}} - d_{r, 0} - e_{d_{r, 0}, a_s}$$
whose colors by Claims 5.3–5.4 are $(\alpha_{r, 1}, c_0, \alpha_{r, 0}, c_0)$. Since $c$ avoids bicolored $P_4$'s, $\alpha_{r, 0} \neq \alpha_{r, 1}$.
Next, applying Claim 5.4 to $Q_{x_r} \cup \{f_r\}$ (for $U_{A_{r, 0}}$) and $Q_{x_r} \cup \{t_r\}$ (for $U_{A_{r, 1}}$) gives
$$[k] \setminus c(Q_{x_r}) = \{c_0, \alpha_{r, 0}, c(f_r)\} = \{c_0, \alpha_{r, 1}, c(t_r)\}.$$
Since $c_0, \alpha_{r, 0}, \alpha_{r, 1}$ are pairwise distinct, this forces $c(f_r) = \alpha_{r, 1}$, $c(t_r) = \alpha_{r, 0}$, and $[k] \setminus c(Q_{x_r}) = \{c_0, \alpha_{r, 0}, \alpha_{r, 1}\}$. Because $v_{x_r}$ is adjacent to every vertex of $Q_{x_r}$ and to a subdivision vertex of color $c_0$, we obtain $c(v_{x_r}) \in \{\alpha_{r, 0}, \alpha_{r, 1}\}$. $\square$

*Completing the proof of Lemma 5.* Define $\hat{x} = (\hat{x}_1, \dots, \hat{x}_p) \in \{0, 1\}^p$ by setting $\hat{x}_r = 0$ if $c(v_{x_r}) = \alpha_{r, 0}$ and $\hat{x}_r = 1$ if $c(v_{x_r}) = \alpha_{r, 1}$ (well-defined by Claim 5.5). By hypothesis, there exists $\hat{y} \in \{0, 1\}^q$ satisfying $\varphi(\hat{x}, \hat{y})$. Let $(s_1, \dots, s_L, \sigma_1, \dots, \sigma_L)$ be the canonical simple path of length $2L$ in $H_0$ constructed from $(\hat{x}, \hat{y})$ as in Lemma 3($\Rightarrow$), where $\sigma_1 = b_1$ and $\sigma_L = q_m$. In the 1-subdivision $H' \subseteq G$, interleave each consecutive edge with its subdivision vertex and append the subdivision vertex $e_{\text{end}} := e_{q_m, v_{\text{sink}}}$ at the end:
$$P(\hat{x}, \hat{y}) := \big(s_1,\, e_{s_1, s_2},\, s_2,\, \dots,\, s_L,\, e_{s_L, b_1},\;\; b_1,\, e_{b_1, \sigma_2},\, \sigma_2,\, \dots,\, q_m,\, e_{q_m, v_{\text{sink}}}\big).$$
Since $(s_1, \dots, s_L, \sigma_1, \dots, \sigma_L)$ is a simple path in $H_0 \setminus \{v_{\text{sink}}\}$ and $e_{q_m, v_{\text{sink}}}$ is not on any edge of that path, $P(\hat{x}, \hat{y})$ is a simple path of length $4L$ in $G$.
- Every even-indexed vertex of $P(\hat{x}, \hat{y})$ lies in $E(H')$ and therefore has color $c_0$ by Claim 5.3.
- For every $t \in \{1, \dots, L\}$, either $s_t$ and $\sigma_t$ belong to the same fixed class $U_\ell$ (hence $c(s_t) = \alpha_\ell = c(\sigma_t)$ by Claim 5.4), or $s_t = v_{x_r}$ and $\sigma_t = u_{r, \hat{x}_r} \in U_{A_{r, \hat{x}_r}}$ (hence $c(s_t) = \alpha_{r, \hat{x}_r} = c(\sigma_t)$ by definition of $\hat{x}_r$). Note this holds even if some distinct fixed classes receive the same color under $c$.

Therefore $P(\hat{x}, \hat{y})$ is a simple square path of length $4L$ in $G$, contradicting that $c$ is non-repetitive. Thus $\pi(G) > k$. $\blacksquare$

---

## 7. Polynomial-Time Complexity

For a 3-CNF formula $\varphi$ with $n = p + q$ variables and $m$ clauses ($\sum_{i=1}^n |J_i| = 3m$):
- $L = 2n + 12m + 1$.
- The number of fixed color classes of $H$ is
  $$M = (n + 1) + (2p + q) + 6m + 3m + p + 1 + 3 = 3p + 2q + 9m + 5 = O(n + m),$$
  so $k = M + 2 = 3p + 2q + 9m + 7 = O(n + m)$.
- The Thue tail has length $N = O(M) = O(n + m)$, computable in $O((n + m) \log(n + m))$ time (Lemma 1), so $|V(H)| = O(n + m)$ and $|E(H)| = O(n + m)$.
- In $G$: $|V(H')| = |V(H)| + |E(H)| = O(n + m)$; there are $M - 2p$ regular cliques of size $k - 2$ and $p$ shared choice gadgets of size $k - 1$; and $B_0$ has $(k - 2) + \max(k, 2|E(H)|) = O(n + m)$ vertices.
- Hence $|V(G)| = O((n + m)^2)$ and $|E(G)| = O((n + m)^3)$, and $(G, k)$ is constructible in deterministic polynomial time.

Combining $\Sigma_2^p$-membership with Lemmas 4 and 5 completes the proof of Theorem 1. $\blacksquare$

---

## 8. Exact Mechanical Verification

The standalone script [`verify.py`](./verify.py) uses purely exact integer/combinatorial arithmetic and SAT (zero floating point) to verify:
1. **Lemma 1:** Exact square-freeness and symbol counts of the Thue–Morse derived word $t_0 \dots t_{999}$.
2. **Layer 1 & Layer 2 Completeness + Canonical Square Paths (Lemmas 3 & 4):** Full end-to-end construction of $(G, k)$ across 8 YES and NO instances of $\exists x \forall y\,\neg\varphi(x, y)$ (2-CNF and 3-CNF, 1–2 existential and 1–2 universal variables, including an unused-variable edge case, up to $|V(G)| = 3223$, $k = 51$), exhaustively checking zero square paths of any length on $H$ and $H'$ for every UNSAT existential branch and verifying the exact simple length-$4L$ square path in $G$ for every SAT branch.
3. **Full-$G$ Zero-Leakage Exhaustive Check (Lemma 4):** Exhaustive exact square-path search over *all* simple paths of *all* lengths in a complete 90-vertex graph $G = H' \cup \bigcup Q_i \cup (Q_x, t, f) \cup B_0$ ($k = 7$) for both choices $c(v_x) \in \{a_T, a_F\}$, confirming $0$ spurious squares anywhere in $G$.
4. **PySAT Exhaustive Star-Coloring Rigidity Check (Lemma 5, Claims 5.1–5.5):** Direct SAT encoding of all proper-coloring and no-bicolored-$P_4$ constraints on the 90-vertex graph $G$ ($k = 7$), proving UNSAT for every attempted violation of Claims 5.1–5.5 (monochromaticity of $E(H')$, monochromaticity of every $U_\ell$, $\alpha_T \neq \alpha_F$, and $c(v_x) \in \{\alpha_T, \alpha_F\}$) while confirming both valid choices $c(v_x) = \alpha_T$ and $c(v_x) = \alpha_F$ are satisfiable.

Run `.venv/bin/python targets/phcom-o9-thue-chromatic/verify.py` — exits 0 and prints `PASS`.
