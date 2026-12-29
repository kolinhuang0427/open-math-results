# Proof that Deciding Membership in $\mathrm{SYMM}$ is NP-Hard

This settles Question 2 (the unnumbered `\begin{question}` in `dbai-tr-2001-42.tex`, lines 1037–1042, `arXiv:cs/0110049v1`) of F. Harary, W. Slany, and O. Verbitsky, *A Symmetric Strategy in Graph Avoidance Games* (*More Games of No Chance*, MSRI Vol. 42, CUP 2002).

## Theorem
Deciding whether a given finite simple undirected graph $G = (V, E)$ belongs to $\mathrm{SYMM}$ is **NP-hard** under polynomial-time many-one reductions ($\le_m^p$). In fact, there is a polynomial-time computable mapping $\Phi \mapsto G_\Phi$ from 3-SAT formulas to **connected** simple graphs with even edge count such that:
1. If $\Phi$ is satisfiable, then $G_\Phi \in \mathrm{AUTO} \subseteq \mathrm{SYMM}$.
2. If $\Phi$ is unsatisfiable, then $G_\Phi \notin \mathrm{SYMM}$.

(Consequently, every graph property $L$ with $\mathrm{AUTO} \subseteq L \subseteq \mathrm{SYMM}$ is NP-hard.)

---

## 1. Preliminaries & Preprocessing
In `cs/0110049v1`, players I and II alternately color uncolored edges of a simple undirected graph $G = (V, E)$ red and blue respectively, Player I moving first. After the $r$-th round ($1 \le r \le \lfloor |E(G)|/2 \rfloor$), let $A_r$ and $B_r$ denote the edge-induced subgraphs formed by the $r$ red and $r$ blue edges respectively (no isolated vertices). Player II follows a *symmetric strategy* on $G$ if $A_r \cong B_r$ after every round $r \le \lfloor |E(G)|/2 \rfloor$ regardless of Player I's moves. We have $G \in \mathrm{SYMM}$ iff such a strategy exists, and $G \in \mathrm{AUTO} \subseteq \mathrm{SYMM}$ if $G$ admits an involutory automorphism $\sigma : V(G) \to V(G)$ ($\sigma^2 = \mathrm{id}$) with $\sigma(e) \neq e$ for every edge $e \in E(G)$.

Let $\Phi$ be a 3-SAT formula on variables $x_1, \dots, x_n$ and clauses $C_1, \dots, C_m$. By standard polynomial-time preprocessing (handling trivial formulas containing an empty clause or consisting solely of tautologies by outputting a fixed constant-size YES/NO instance, removing tautological clauses, removing duplicate literals within a clause, padding 1- and 2-literal clauses using fresh dummy variables, and deduplicating identical clauses as unordered sets of literals), assume w.l.o.g.:
- $n \ge 1$ and $m \ge 1$;
- each clause $C_j = (\ell_{j,1} \vee \ell_{j,2} \vee \ell_{j,3})$ has 3 literals on 3 pairwise distinct variables;
- the clauses $C_1, \dots, C_m$ are pairwise distinct as 3-element subsets of the $2n$ literals.

(To additionally guarantee that $G_\Phi$ is **connected**, introduce 3 fresh variables $t, d_1, d_2$, add the 4 clauses $(t \vee d_1 \vee d_2)$, $(t \vee d_1 \vee \bar{d}_2)$, $(t \vee \bar{d}_1 \vee d_2)$, $(t \vee \bar{d}_1 \vee \bar{d}_2)$, and for each $k \in [n]$ add $(t \vee d_1 \vee x_k)$. This preserves all assumptions above and equisatisfiability—extend any satisfying assignment by $t=1, d_1=d_2=0$, and restrict back to $x_1,\dots,x_n$. Connectedness is verified in Section 5.)

---

## 2. Construction of $G_\Phi$
Index the $2n$ literals as $\mathcal{L} = \{\ell_1, \dots, \ell_{2n}\}$ with $\ell_{2k-1} = x_k$ and $\ell_{2k} = \bar{x}_k$. Set linear odd-star parameters:
$$d_i := 10(n + m) + 4i \qquad (1 \le i \le 2n).$$

Construct the simple undirected graph $G_\Phi = (V, E)$ as follows:

1. **Literal hubs, odd-leaf stars, and literal vertices ($1 \le i \le 2n$).**
   - Create two hub vertices $h_i, \bar{h}_i$, and four literal vertices $a_i^0, a_i^1, \bar{a}_i^0, \bar{a}_i^1$.
   - Add the $4$ hub-to-literal edges $\{h_i, a_i^0\}, \{h_i, a_i^1\}, \{\bar{h}_i, \bar{a}_i^0\}, \{\bar{h}_i, \bar{a}_i^1\}$.
   - Attach $2d_i + 1$ (**odd**) new private degree-1 leaves to $h_i$, and $2d_i + 1$ (**odd**) new private degree-1 leaves to $\bar{h}_i$.

2. **Paired negation (`XOR`) gadgets ($1 \le k \le n$, with $\ell_p = x_k, \ell_q = \bar{x}_k, p = 2k-1, q = 2k$).**
   - Create eight vertices $u_{k,ab}, \bar{u}_{k,ab}$ for $(a, b) \in \{0, 1\}^2$.
   - Add the $16$ literal-incidence edges $\{u_{k,ab}, a_p^a\}, \{u_{k,ab}, a_q^b\}, \{\bar{u}_{k,ab}, \bar{a}_p^a\}, \{\bar{u}_{k,ab}, \bar{a}_q^b\}$ for all $(a, b) \in \{0, 1\}^2$.
   - Add the $8$ cross edges $\{u_{k,ab}, \bar{u}_{k,ab}\}$ and $\{u_{k,ab}, \bar{u}_{k, (1-a)(1-b)}\}$ for all $(a, b) \in \{0, 1\}^2$.
   - Call this 24-edge subgraph $U_k$.

3. **Paired clause gadgets ($1 \le j \le m$, with $C_j = (\ell_{j,1} \vee \ell_{j,2} \vee \ell_{j,3})$, literal indices $i_1, i_2, i_3$).**
   - Create sixteen vertices $v_{j,s}, \bar{v}_{j,s}$ for $s = (s_1, s_2, s_3) \in \{0, 1\}^3$.
   - Add the $48$ literal-incidence edges $\{v_{j,s}, a_{i_r}^{s_r}\}$ and $\{\bar{v}_{j,s}, \bar{a}_{i_r}^{s_r}\}$ for all $s \in \{0, 1\}^3$ and $r \in \{1, 2, 3\}$.
   - Add the $8$ cross edges $\{v_{j,s}, \bar{v}_{j,s}\}$ for all $s \in \{0, 1\}^3$.
   - Call this 56-edge subgraph $V_j$.

**Size, parity, and exact degree separation.**
- Leaf edges: $2\sum_{i=1}^{2n}(2d_i + 1) = 4\sum_{i=1}^{2n} d_i + 4n$ (even).
- Non-leaf edges (call this subgraph $H$): $8n + 24n + 56m = 32n + 56m$ (even).
- Total $|E(G_\Phi)| = 4\sum_{i=1}^{2n} d_i + 36n + 56m$ (even), $|V(G_\Phi)| = 4\sum_{i=1}^{2n} d_i + 24n + 16m$, both $O(n^2 + nm)$.
- Exact non-leaf degrees:
  - $\deg_H(h_i) = \deg_H(\bar{h}_i) = 2$ for all $i \in [2n]$;
  - $\deg_H(a_i^b) = \deg_H(\bar{a}_i^b) = 3 + 4\,\mathrm{occ}(\ell_i) \le 4m + 3 < 10(n+m) < d_1$ for all $i \in [2n], b \in \{0, 1\}$;
  - $\deg_H(u_{k,ab}) = \deg_H(\bar{u}_{k,ab}) = 4$ and $\deg_H(v_{j,s}) = \deg_H(\bar{v}_{j,s}) = 4$.
- Strict anchor-star separation (every pair of intervals is strictly disjoint!):
  - For all $2 \le i \le 2n$: $2d_i + 1 > 2d_{i-1} + 3 = \deg_G(h_{i-1}) = \deg_G(\bar{h}_{i-1})$ (since $2d_i - 2d_{i-1} = 8 > 2$).
  - $2d_1 + 1 > 4m + 3 \ge \deg_G(w)$ for every non-hub vertex $w$.

---

## 3. Completeness: $\Phi$ Satisfiable $\implies G_\Phi \in \mathrm{AUTO} \subseteq \mathrm{SYMM}$
Let $\phi : \{x_1, \dots, x_n\} \to \{0, 1\}$ satisfy $\Phi$, extended to $\mathcal{L}$ by $\phi(\bar{x}_k) = 1 - \phi(x_k)$. Define $\sigma : V(G_\Phi) \to V(G_\Phi)$ (with $\oplus$ denoting addition mod $2$):
1. For each $i \in [2n]$: swap $h_i \leftrightarrow \bar{h}_i$, bijectively swap the $2d_i+1$ leaves of $h_i$ with those of $\bar{h}_i$, and swap $a_i^b \leftrightarrow \bar{a}_i^{b \oplus \phi(\ell_i)}$ for $b \in \{0, 1\}$.
2. For each $k \in [n]$ ($t_k = \phi(x_k)$, $\phi(\bar{x}_k) = 1 - t_k$): swap $u_{k,ab} \leftrightarrow \bar{u}_{k, (a \oplus t_k)(b \oplus (1-t_k))}$ for all $(a, b) \in \{0, 1\}^2$.
3. For each $j \in [m]$ ($s_j = (\phi(\ell_{j,1}), \phi(\ell_{j,2}), \phi(\ell_{j,3}))$): swap $v_{j,s} \leftrightarrow \bar{v}_{j, s \oplus s_j}$ for all $s \in \{0, 1\}^3$.

Notice $\sigma$ swaps **every** unbarred vertex with a barred vertex, so $\sigma$ is a bijection with $\sigma^2 = \mathrm{id}$. Any edge joining two unbarred vertices maps to an edge joining two barred vertices (and vice versa), so it cannot be fixed; a cross edge $\{u, \bar{v}\}$ maps to $\{\sigma(u), \sigma(\bar{v})\}$, which equals $\{u, \bar{v}\}$ iff $\sigma(u) = \bar{v}$ (checked below for every cross edge):
- **Hub/leaf/hub-literal edges:** $\{h_i, \text{leaf}\} \leftrightarrow \{\bar{h}_i, \text{leaf}'\}$ and $\{h_i, a_i^b\} \leftrightarrow \{\bar{h}_i, \bar{a}_i^{b \oplus \phi(\ell_i)}\}$ (all valid, none fixed since $h_i \neq \bar{h}_i$).
- **Negation literal edges:** $\{u_{k,ab}, a_p^a\} \leftrightarrow \{\bar{u}_{k,(a\oplus t_k)(b\oplus(1-t_k))}, \bar{a}_p^{a\oplus t_k}\}$ and $\{u_{k,ab}, a_q^b\} \leftrightarrow \{\bar{u}_{k,(a\oplus t_k)(b\oplus(1-t_k))}, \bar{a}_q^{b\oplus(1-t_k)}\}$ (valid, none fixed).
- **Negation cross edges:** Let $\delta_k = (t_k, 1 - t_k) \in \{(0,1), (1,0)\}$. Then $\{u_{k,ab}, \bar{u}_{k,ab}\} \leftrightarrow \{\bar{u}_{k,ab\oplus\delta_k}, u_{k,ab\oplus\delta_k}\}$ (valid, none fixed since $\delta_k \neq (0,0)$), and $\{u_{k,ab}, \bar{u}_{k,ab\oplus 11}\} \leftrightarrow \{\bar{u}_{k,ab\oplus\delta_k}, u_{k,ab\oplus 11\oplus\delta_k}\}$ (valid since $\delta_k \oplus (11\oplus\delta_k) = 11$, and none fixed since $\delta_k \neq (1,1)$).
- **Clause literal & cross edges:** $\{v_{j,s}, a_{i_r}^{s_r}\} \leftrightarrow \{\bar{v}_{j,s\oplus s_j}, \bar{a}_{i_r}^{s_r\oplus (s_j)_r}\}$ (valid, none fixed), and $\{v_{j,s}, \bar{v}_{j,s}\} \leftrightarrow \{\bar{v}_{j,s\oplus s_j}, v_{j,s\oplus s_j}\}$ (valid, none fixed since $\phi$ satisfies $C_j$ so $s_j \neq (0,0,0)$).

Thus $\sigma$ is a fixed-edge-free involutory automorphism of $G_\Phi$, so $G_\Phi \in \mathrm{AUTO} \subseteq \mathrm{SYMM}$. $\square$

---

## 4. Soundness: $G_\Phi \in \mathrm{SYMM} \implies \Phi$ Satisfiable
Suppose Player II has a symmetric strategy $S_2$ on $G_\Phi$. We exhibit a Player I strategy stopping well before round $\frac{1}{2}|E(G_\Phi)|$ (in fact using at most $R_{\mathrm{P1}} + 2n + (4n + 4) + 4m = R_{\mathrm{P1}} + 6n + 4m + 4 < R_{\mathrm{P1}} + 16n + 28m = \frac{1}{2}|E(G_\Phi)|$ moves!). Since $S_2$ is symmetric, $A_r \cong B_r$ holds after **every** round $r$.

### Phase 1: Forcing All Odd Hub Stars ($i = 2n, 2n-1, \dots, 1$)
Maintain the inductive invariant that before step $i$:
1. For every $i' > i$: all $2d_{i'} + 1$ leaves of $h_{i'}$ are red (0 blue, 0 active edges at $h_{i'}$); at $\bar{h}_{i'}$, exactly $2d_{i'} + 1 - s_{i'}$ leaves and $s_{i'} \in \{0, 1, 2\}$ hub-to-literal edges $\{\bar{h}_{i'}, \bar{a}_{i'}^b\}$ are blue (so $\deg_B(\bar{h}_{i'}) = 2d_{i'} + 1$, and $s_{i'}$ leaves of $\bar{h}_{i'}$ remain uncolored).
2. All other edges of $G_\Phi$ (including all leaves of $h_i, \bar{h}_i$, all smaller hubs, and all literal/negation/clause edges) are uncolored.

*Step $i$:* Player I repeatedly colors any uncolored leaf edge of $h_i$ red until all $2d_i + 1$ leaves of $h_i$ are colored. Let $t$ be the number colored blue by Player II, and $r = 2d_i + 1 - t$ the number colored red by Player I (ending at round $\Delta + r$, where $\Delta$ is the total red count before step $i$).
- First, $t \le d_i$: if Player II ever colored a $(d_i+1)$-th leaf of $h_i$ blue while Player I had colored $r_0 \le d_i$ leaves of $h_i$ red, then $B$ would contain a component of maximum degree $\ge d_i + 1$ containing $h_i$. Since $\deg_G(h_i) = 2d_i + 3 < 2d_{i'} + 1$ for every $i' > i$, this component cannot match any prior star $K_{1, 2d_{i'}+1}$; hence it must match a new star in $A$ of degree $\le r_0 \le d_i$, impossible.
- Hence $r = 2d_i + 1 - t \ge d_i + 1$. Since $A_{\Delta + r}$ is the disjoint union of the prior stars $\{K_{1, 2d_{i'}+1} : i' > i\}$ and a new star $K_{1, r}$ at $h_i$, $B_{\Delta + r}$ must likewise be a disjoint union of those prior stars (still at $\bar{h}_{i'}$ by downward induction on $i' = 2n, \dots, i+1$, since $\deg_B(\bar{h}_{i'}) \ge 2d_{i'}+1$, no vertex outside $\{h_{i''}, \bar{h}_{i''} : i'' \ge i'\}$ has degree $\ge 2d_{i'}+1$ in $G$, and each prior $h_{i'}$ has $0$ uncolored leaves and $\deg_H(h_{i'}) = 2 < d_i + 1 \le r$) and a new star $K_{1, r}$ centered at some vertex $w$ (zero leftover blue edges!).
- **If $t \ge 1$:** Any blue leaf of $h_i$ is only incident to $h_i$, forcing $w = h_i$. Since all $2d_i + 1$ leaves of $h_i$ are exhausted, $h_i$ must absorb $s = r - t = 2d_i + 1 - 2t$ blue hub-to-literal edges. As $s$ is **odd** and $\deg_H(h_i) = 2$:
  - $s \ge 3$ is impossible.
  - If $s = 1$ ($t = d_i, r = d_i + 1$), then one hub-to-literal edge at $h_i$ is blue and the other edge $e$ at $h_i$ is uncolored. Player I immediately colors $e$ red! Now $A_{\Delta+r+1}$ has a star $K_{1, d_i+2}$ at $h_i$, whereas in $B_{\Delta+r+1}$ the prior stars still occupy $\bar{h}_{i'}$ ($i' > i$), the vertex $h_i$ is maxed out at degree $d_i + 1$ (no uncolored edges left), and $d_i$ of the $d_i + 2$ new blue edges are trapped as leaves of $h_i$ — leaving only $2$ new blue edges outside $h_i$'s leaves (so any other vertex has blue degree $\le 2 < d_i + 2$ as $d_i \ge 10$), impossible!
- **Therefore $t = 0$**, so $r = 2d_i + 1$. By strict degree separation ($2d_i + 1 > \deg_G(v)$ for every $v \notin \{h_i, \bar{h}_i\}$ with remaining capacity, while $h_i$ has $0$ uncolored leaves and $\deg_H(h_i) = 2$), the unique possible center is $w = \bar{h}_i$!
- Thus $\bar{h}_i$ acquires $2d_i + 1 - s_i$ blue leaves and $s_i \in \{0, 1, 2\}$ blue hub-to-literal edges $\{\bar{h}_i, \bar{a}_i^b\}$, and **no** other edge is colored. Invariant (1)–(2) holds for $i - 1$.

At the end of Phase 1 (round $R_{\mathrm{P1}} = \sum_{i=1}^{2n}(2d_i + 1)$):
- $A_{R_{\mathrm{P1}}}$ and $B_{R_{\mathrm{P1}}}$ are strictly disjoint unions of stars of unique sizes $2d_i + 1$ centered at $h_i$ (red) and $\bar{h}_i$ (blue), with $s_i \in \{0, 1, 2\}$ blue edges $\{\bar{h}_i, \bar{a}_i^b\}$ and $s_i$ uncolored leaves at $\bar{h}_i$.
- **All** unbarred hub-to-literal edges $\{h_i, a_i^b\}$, **all** negation gadget edges $U_k$, and **all** clause gadget edges $V_j$ are **100% uncolored**!

### Phase 2: Turn-by-Turn Probing (Hubs, Negations, Clauses)
For every round $r \ge R_{\mathrm{P1}}$, every hub $h_i$ already has red degree $\ge 2d_i + 1$ and every $\bar{h}_i$ already has blue degree $\ge 2d_i + 1$ (and $0$ red degree), while every non-hub vertex has total degree $\le 4m + 3 < d_1$. Thus **every** isomorphism $\pi_r : A_r \xrightarrow{\sim} B_r$ satisfies **$\pi_r(h_i) = \bar{h}_i$** for all $i \in [2n]$, and preserves $\deg_{B_r}(\bar{h}_i) = \deg_{A_r}(h_i)$!

**Hub-Degree Conservation:** Since every edge incident to any $h_i$ (resp. $\bar{h}_i$) is incident to no other hub, if Player I colors an edge incident to $h_i$ (increasing $\deg_A(h_i)$ by $1$ and leaving all other $\deg_A(h_{i'})$ unchanged), Player II's single blue response **must** be incident to $\bar{h}_i$ (either an uncolored leaf of $\bar{h}_i$ or a hub-to-literal edge $\{\bar{h}_i, \bar{a}_i^b\}$). Likewise, if Player I colors an edge **not** incident to any hub, Player II's response **cannot** be incident to any hub $\bar{h}_i$!

**Stage 2a (Activating the $2n$ literal hubs, $i = 1, \dots, 2n$).**
Player I colors $\{h_i, a_i^0\}$ red for each $i = 1, \dots, 2n$ ($2n$ moves, all uncolored). By Hub-Degree Conservation, each blue response is at $\bar{h}_i$ (leaf or $\{\bar{h}_i, \bar{a}_i^b\}$). Thus after Stage 2a:
- $\deg_A(h_i) = \deg_B(\bar{h}_i) = 2d_i + 2$ for every $i \in [2n]$;
- each $h_i$ has exactly one red non-leaf edge $\{h_i, a_i^0\}$, so every $\bar{h}_i$ has at least one blue edge $\{\bar{h}_i, \bar{a}_i^b\}$ (and at most $2$);
- **zero** edges in any $U_k$ or $V_j$ have been colored (red or blue)!

*(Indeed, before any edge of $U_k$ or $V_j$ is colored, every vertex in $U_k$ and $V_j$ has degree $0$ in $A$; since $B \cong A$ and every hub $\bar{h}_i$'s non-leaf neighbors are in $\{\bar{a}_i^0, \bar{a}_i^1\}$, no edge of $U_k$ or $V_j$ can be in $B$!)*

**Stage 2b (Negation gadgets, $k = 1, \dots, n$; let $\ell_p = x_k, \ell_q = \bar{x}_k$, $p = 2k-1, q = 2k$).**
*Invariant before variable $k$:* No edge in $\bigcup_{k' \ge k} U_{k'} \cup \bigcup_{j=1}^m V_j$ is colored (red or blue), and for every $i \ge 2k - 1$, $a_i^0$ has degree $1$ in $A$ (only $\{h_i, a_i^0\}$) and $a_i^1$ has degree $0$ in $A$ (and likewise $\bar{a}_i^0, \bar{a}_i^1$ have $0$ blue edges in $\bigcup U_{k'} \cup \bigcup V_j$).
- **Move $(k,1)$:** Player I colors $\{u_{k,00}, a_p^0\}$ red *(uncolored by invariant)*. Since it is not incident to any hub, Player II's blue response $b_1$ is not incident to any hub. For every $i \in [2n]$, $\pi(h_i) = \bar{h}_i$ preserves the neighbor-degree sum $\sum_{v \in N(h_i)} \deg(v)$ (which increases by $1$ only for $i = p$). Hence $b_1$ must join some already-blue literal neighbor $\bar{a}_p^a$ ($a \in \{0,1\}$) of $\bar{h}_p$ to a barred neighbor $w \in N_{G_\Phi}(\bar{a}_p^a) \setminus \{\bar{h}_p\}$ (in $\bar{U}_k \cup \bigcup_j \bar{V}_j$). In particular, $b_1$ is disjoint from $\{u_{k,00}, a_q^0\}$, $\{u_{k,00}, \bar{u}_{k,00}\}$, $\{u_{k,00}, \bar{u}_{k,11}\}$, and all fallback edges!
- **Move $(k,2)$:** Player I colors $\{u_{k,00}, a_q^0\}$ red *(uncolored by invariant and $b_1$)*. By the exact same neighbor-degree sum at $\bar{h}_q$, Player II's blue response $b_2$ must join some blue neighbor $\bar{a}_q^b$ ($b \in \{0,1\}$) of $\bar{h}_q$ to a barred vertex $w' \in \bar{U}_k \cup \bigcup_j \bar{V}_j$, disjoint from $\{u_{k,00}, \bar{u}_{k,00}\}$, $\{u_{k,00}, \bar{u}_{k,11}\}$, and all fallback edges.
  *(Also, right after Move $(k,2)$, $a_p^0$ and $a_q^0$ are the unique neighbors of $h_p, h_q$ of degree $2$ in $A$, so $\pi(a_p^0) = \bar{a}_p^{a_k}$ and $\pi(a_q^0) = \bar{a}_q^{b_k}$ for unique $a_k, b_k \in \{0,1\}$. Their common neighbor $u_{k,00}$ maps to a blue common neighbor of $\bar{a}_p^{a_k}$ and $\bar{a}_q^{b_k}$ in $B$. Since no clause contains both $x_k$ and $\bar{x}_k$, the only common neighbors in $G_\Phi$ of $\{\bar{a}_p^0, \bar{a}_p^1\}$ and $\{\bar{a}_q^0, \bar{a}_q^1\}$ are $\{\bar{u}_{k,ab}\}$, uniquely forcing $\pi(u_{k,00}) = \bar{u}_{k, a_k b_k}$. Thus both $\{\bar{a}_p^{a_k}, \bar{u}_{k, a_k b_k}\}$ and $\{\bar{a}_q^{b_k}, \bar{u}_{k, a_k b_k}\}$ are blue — accounting for both $b_1$ and $b_2$!)*
- **Move $(k,3)$:** Player I colors $\{u_{k,00}, \bar{u}_{k,00}\}$ red *(uncolored!)*. This move touches no hub and leaves $\sum_{v \in N_A(h_i)} \deg_A(v)$ unchanged for every $i \in [2n]$, and $A$ has no isolated $K_2$ component; so $b_3$ cannot touch any hub or any $\bar{a}_i^b$. Moreover, every completed gadget component $\mathrm{comp}_B(\{\bar{h}_{2k'-1}, \bar{h}_{2k'}\})$ ($k' < k$) must retain its exact edge count, and $b_3$ cannot create a $K_2$, so $b_3$ must attach to the unique remaining non-hub non-literal blue vertex $\bar{u}_{k, a_k b_k}$! Hence $b_3 \in \{\{\bar{u}_{k, a_k b_k}, u_{k, a_k b_k}\}, \{\bar{u}_{k, a_k b_k}, u_{k, (1-a_k)(1-b_k)}\}\}$.
  - **Fallback case ($b_3 = \{\bar{u}_{k,11}, u_{k,00}\}$):** *(Note this implies $(a_k, b_k) = (1, 1)$, so $\bar{u}_{k,11}$ already has blue degree $\ge 3$ from $b_1, b_2, b_3$.)* Player I plays the 5 uncolored edges (in order):
    1. $\{h_p, a_p^1\}$ *(blue reply must stay at $\bar{h}_p$)*,
    2. $\{h_q, a_q^1\}$ *(blue reply must stay at $\bar{h}_q$)*,
    3. $\{u_{k,11}, a_p^1\}$ *(by neighbor-degree sum at $\bar{h}_p$, blue reply joins $\bar{a}_p^a$ to a barred vertex — not hitting $u_{k,11}$ or $\bar{u}_{k,00}$)*,
    4. $\{u_{k,11}, a_q^1\}$ *(by neighbor-degree sum at $\bar{h}_q$, blue reply joins $\bar{a}_q^b$ to a barred vertex — not hitting $u_{k,11}$ or $\bar{u}_{k,00}$)*,
    5. $\{u_{k,11}, \bar{u}_{k,00}\}$ *(uncolored: $b_3 = \{\bar{u}_{k,11}, u_{k,00}\}$ is a different edge!)*.
    Let $\pi : A \xrightarrow{\sim} B$ witness symmetry after move 5! Since $\deg_A(h_p) = 2d_p + 3$ and $\deg_A(h_q) = 2d_q + 3$, both $\bar{a}_p^0, \bar{a}_p^1$ are blue at $\bar{h}_p$ and both $\bar{a}_q^0, \bar{a}_q^1$ are blue at $\bar{h}_q$ (as $\deg_G(\bar{h}_i) = 2d_i + 3$!). Thus $\pi(\{a_p^0, a_p^1\}) = \{\bar{a}_p^0, \bar{a}_p^1\}$ and $\pi(\{a_q^0, a_q^1\}) = \{\bar{a}_q^0, \bar{a}_q^1\}$, with each $\bar{a}_p^a, \bar{a}_q^b$ having degree exactly $2$ in $B$ (so each has exactly $1$ non-hub blue edge). In $A$, the two vertices $u_{k,00}, u_{k,11}$ are the only degree-3 vertices in $U_k$ (adjacent to $\{a_p^0, a_q^0\}$ and $\{a_p^1, a_q^1\}$ respectively) and share the common neighbor $\bar{u}_{k,00}$. Hence $\pi(u_{k,00}), \pi(u_{k,11})$ must be two opposite vertices in $\{\bar{u}_{k,ab}\}$ that exhaust all $4$ non-hub blue edges of $\bar{a}_p^0, \bar{a}_p^1, \bar{a}_q^0, \bar{a}_q^1$ — meaning no other vertex in $\bar{U}_k$ can have any blue edge! Since $\bar{u}_{k,11}$ already has blue edges $b_1, b_2, b_3$, we must have $\bar{u}_{k,11} \in \{\pi(u_{k,00}), \pi(u_{k,11})\}$, forcing $\{\pi(u_{k,00}), \pi(u_{k,11})\} = \{\bar{u}_{k,11}, \bar{u}_{k,00}\}$. Therefore $\pi(\bar{u}_{k,00})$ must be a common neighbor of $\bar{u}_{k,11}$ and $\bar{u}_{k,00}$ in $G_\Phi$. The exact intersection $N_{G_\Phi}(\bar{u}_{k,11}) \cap N_{G_\Phi}(\bar{u}_{k,00})$ is $\{u_{k,00}, u_{k,11}\}$! In either case ($\pi(\bar{u}_{k,00}) = u_{k,00}$ or $u_{k,11}$), the corresponding edge ($\{u_{k,00}, \bar{u}_{k,00}\}$ or $\{u_{k,11}, \bar{u}_{k,00}\}$) lies in $E(A) \cap E(B)$! **Contradiction!**
  - **Normal case ($b_3 \neq \{\bar{u}_{k,11}, u_{k,00}\}$):** Player I plays **Move $(k,4)$:** $\{u_{k,00}, \bar{u}_{k,11}\}$ red *(uncolored!)*.
    Let $\pi : A \xrightarrow{\sim} B$ witness symmetry after Move $(k,4)$. Again $\pi(h_p) = \bar{h}_p, \pi(h_q) = \bar{h}_q$, so $\pi(a_p^0) = \bar{a}_p^{a_k}$ and $\pi(a_q^0) = \bar{a}_q^{b_k}$ for unique bits $a_k, b_k \in \{0, 1\}$, forcing $\pi(u_{k,00}) = \bar{u}_{k, a_k b_k}$. Since $\deg_A(u_{k,00}) = 4 = \deg_G(\bar{u}_{k, a_k b_k})$, **all 4** edges incident to $\bar{u}_{k, a_k b_k}$ are blue — including both cross edges $\{\bar{u}_{k, a_k b_k}, u_{k, a_k b_k}\}$ and $\{\bar{u}_{k, a_k b_k}, u_{k, (1-a_k)(1-b_k)}\}$!
    - If $(a_k, b_k) = (0, 0)$: $\{u_{k,00}, \bar{u}_{k,00}\} \in E(A) \cap E(B)$, contradiction!
    - If $(a_k, b_k) = (1, 1)$: $\{u_{k,00}, \bar{u}_{k,11}\} \in E(A) \cap E(B)$, contradiction!
    Hence $(a_k, b_k) \in \{(0, 1), (1, 0)\}$, and all $4$ new blue edges lie strictly inside $U_k$ (matching the $4$ red edges of $U_k$), preserving the invariant for $k + 1$!

*(Total moves in Stage 2b: at most $4n$ in the normal path, or $4(k-1) + 8 \le 4n + 4$ if a fallback ends the game immediately!)*

**Stage 2c (Clause gadgets, $j = 1, \dots, m$; $C_j = (\ell_{j,1} \vee \ell_{j,2} \vee \ell_{j,3})$, distinct literal indices $i_1, i_2, i_3$).**
*Invariant before clause $j$:* Every red edge in $\bigcup U_k \cup \bigcup V_{j'}$ is accounted for by the completed gadgets $U_1, \dots, U_n$ and $V_1, \dots, V_{j-1}$, and **zero** edges (red or blue) lie in $\bigcup_{j' \ge j} V_{j'}$.
- **Moves $(j,1), (j,2), (j,3)$:** Player I colors $\{v_{j,000}, a_{i_1}^0\}$, $\{v_{j,000}, a_{i_2}^0\}$, $\{v_{j,000}, a_{i_3}^0\}$ red in order.
  *Why uncolored?* By the invariant, $V_j$ is initially empty. After Move $(j, r)$ ($r \in \{1, 2, 3\}$), by $\pi(h_i) = \bar{h}_i$ and Hub-Degree Conservation, the neighbor-degree sum $\sum_{v \in N_B(\bar{h}_i)} \deg_B(v)$ increases by $1$ solely for $i = i_r$, so Player II's response $b_r$ must join some blue literal neighbor $\bar{a}_{i_r}^{b}$ of $\bar{h}_{i_r}$ to a barred neighbor in $N_{G_\Phi}(\bar{a}_{i_r}^b) \setminus \{\bar{h}_{i_r}\}$ (it cannot hit the unbarred vertex $v_{j,000}$, nor any $a_{i_{r'}}^0$ for $r' > r$, nor the cross edge $\{v_{j,000}, \bar{v}_{j,000}\}$!).
- After Move $(j,3)$, let $\pi : A \xrightarrow{\sim} B$ witness symmetry. Each $\pi(h_i) = \bar{h}_i$ maps $a_i^0$ (the unique neighbor of $h_i$ of degree $\ge 2$ in $A$) to a unique blue neighbor $\bar{a}_i^{\tau_j(\ell_i)}$ ($\tau_j(\ell_i) \in \{0, 1\}$) of $\bar{h}_i$ in $B$. For each $k \in [n]$, $\pi(u_{k,00}) = \bar{u}_{k, \tau_j(\ell_p)\tau_j(\ell_q)}$ forces all $4$ incident edges of $\bar{u}_{k, \tau_j(\ell_p)\tau_j(\ell_q)}$ to be blue (and forces $\tau_j(\bar{x}_k) = 1 - \tau_j(x_k)$). For each $j' \le j$, $\pi(v_{j',000})$ must be a common neighbor in $G_\Phi$ of $\bar{a}_{j',1}^{\tau_j(\ell_{j',1})}, \bar{a}_{j',2}^{\tau_j(\ell_{j',2})}, \bar{a}_{j',3}^{\tau_j(\ell_{j',3})}$. Since no hub or negation vertex has 3 literal neighbors and the clauses $C_1, \dots, C_m$ are pairwise distinct as 3-literal sets, the unique common neighbor is $\bar{v}_{j', s^*_{j'}}$ where $s^*_{j'} = (\tau_j(\ell_{j',1}), \tau_j(\ell_{j',2}), \tau_j(\ell_{j',3}))$. Thus all $4n + 4(j-1) + 3$ blue edges in $\bigcup U_k \cup \bigcup V_{j'}$ are exactly accounted for (the $4n$ edges at $\bar{u}_{k,\tau_j(\ell_p)\tau_j(\ell_q)}$, the $4(j-1)$ edges at $\bar{v}_{j',s^*_{j'}}$ for $j' < j$, and the $3$ literal edges at $\bar{v}_{j,s^*_j}$), leaving **zero** edges in $\bigcup_{j' > j} V_{j'}$!
- **Move $(j,4)$:** Player I colors $\{v_{j,000}, \bar{v}_{j,000}\}$ red *(uncolored!)*.
  Let $\pi : A \xrightarrow{\sim} B$ witness symmetry after Move $(j,4)$. By the exact same uniqueness argument, $\pi(v_{j,000}) = \bar{v}_{j, s^*_j}$ has degree $4$ in $B$ (and each prior $\bar{u}_{k,\tau_j(\ell_p)\tau_j(\ell_q)}$ and $\bar{v}_{j',s^*_{j'}}$ for $j' < j$ also has degree $4$ in $B$), so its unique cross edge $\{\bar{v}_{j, s^*_j}, v_{j, s^*_j}\}$ must be **blue**! This accounts for all $4n + 4j$ blue edges in $\bigcup U_k \cup \bigcup V_{j'}$, keeping $\bigcup_{j' > j} V_{j'}$ completely empty for clause $j + 1$!
  - If $s^*_j = (0, 0, 0)$, then $\{v_{j,000}, \bar{v}_{j,000}\} \in E(A) \cap E(B)$, contradiction!
  - Hence $s^*_j \neq (0, 0, 0)$.

### Extracting a Satisfying Assignment at Round $R^* = R_{\mathrm{P1}} + 6n + 4m$
*(Note $R^* = R_{\mathrm{P1}} + 6n + 4m < R_{\mathrm{P1}} + 16n + 28m = \frac{1}{2}|E(G_\Phi)|$.)*
From $\pi : A_{R^*} \xrightarrow{\sim} B_{R^*}$ at round $R^*$, define $\tau(\ell_i) \in \{0, 1\}$ by $\pi(a_i^0) = \bar{a}_i^{\tau(\ell_i)}$ for every $i \in [2n]$. As proven above:
1. $\tau(\bar{x}_k) = 1 - \tau(x_k)$ for every $k \in [n]$ (from Move $(k,4)$);
2. $(\tau(\ell_{j,1}), \tau(\ell_{j,2}), \tau(\ell_{j,3})) \neq (0, 0, 0)$ for every $j \in [m]$ (from Move $(j,4)$).

Setting $\phi(x_k) := \tau(x_k)$ for all $k \in [n]$ satisfies every clause of $\Phi$. $\square$

---

## 5. Connectedness Remark
Under the preprocessing in Section 1 (fresh variables $t, d_1, d_2$, clauses $(t \vee d_1 \vee d_2), (t \vee d_1 \vee \bar{d}_2), (t \vee \bar{d}_1 \vee d_2), (t \vee \bar{d}_1 \vee \bar{d}_2)$, and $(t \vee d_1 \vee x_k)$ for each $k \in [n]$):
- For every variable $v$, $U_v$ connects $a_v^0 - u_{v,00} - \bar{u}_{v,00} - \bar{a}_v^0$, $a_v^1 - u_{v,11} - \bar{u}_{v,11} - \bar{a}_v^1$, $a_v^0 - u_{v,01} - \bar{u}_{v,01} - \bar{a}_v^1$, $a_v^1 - u_{v,10} - \bar{u}_{v,10} - \bar{a}_v^0$, and $a_{\bar{v}}^0 - u_{v,00} - a_v^0$, while hubs $h_v, \bar{h}_v, h_{\bar{v}}, \bar{h}_{\bar{v}}$ join the `0` and `1` copies of each literal and all private leaves. Thus all vertices of literal/hub/negation gadgets for $v$ lie in a single component $K_v$.
- For each $k \in [n]$, $v_{k^*,000}$ of clause $(t \vee d_1 \vee x_k)$ is adjacent to $a_t^0, a_{d_1}^0, a_{x_k}^0$, merging $K_{x_k}$ with $K_t$ and $K_{d_1}$.
- Vertex $v_{000}$ of clause $(t \vee d_1 \vee d_2)$ is adjacent to $a_t^0, a_{d_1}^0, a_{d_2}^0$, merging $K_{d_2}$ with $K_t$.
- Every clause vertex $v_{j,s}, \bar{v}_{j,s}$ connects to three literal vertices, hence lies in $K_t$.

Therefore $G_{\Phi'}$ is connected.
