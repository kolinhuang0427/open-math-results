# Proof: Slany's Graph Ramsey Games Remain $\mathsf{PSPACE}$-complete on Bipartite (and, for Achievement, Bounded-Degree) Game Graphs

This settles **Open Problem 4** of Wolfgang Slany, *Graph Ramsey games* (`arXiv:cs/9911004v1`, `dbai-tr-99-34.tex:L2427–2431`; *CG 2000*, LNCS 2063).

## Main Theorems

- **Theorem 1 (All six games on bipartite $G$).** Theorems~\ref{theo:gramsey}--\ref{theo:gachieveramsey} of Slany (`cs/9911004v1:L781–841`) — namely `\gramsey`, `\gmisereramsey`, `\gramseyplus`, `\gweakachieveramsey`, `\gachieveramseynt`, and `\gachieveramsey` (all understood as the first-player-win decision problem per `dbai-tr-99-34.tex:L379–381`) — all remain $\mathsf{PSPACE}$-complete when the game graph $G$ is restricted to **bipartite** simple graphs (and simultaneously the target graph $A$ is fixed and bipartite: $A = B_{3,3}$ with $|V|=11, |E|=18, \Delta=6$ for the three avoidance games, and $A = A_{12}$ with $|V|=140, |E|=192, \Delta=4$ for the three achievement games).
- **Theorem 2 (Achievement games on bipartite, bounded-degree $G$).** The three achievement decision problems `\gweakachieveramsey`, `\gachieveramseynt`, and `\gachieveramsey` (deciding whether Red has a winning strategy, `dbai-tr-99-34.tex:L379–381, L731–760`) remain $\mathsf{PSPACE}$-complete when the game graph $G$ is simultaneously **bipartite** and has maximum degree **$\Delta(G) \le 11$**, with $E^g = \emptyset$, and with the single fixed, connected, bipartite target graph $A_{12}$ ($|V|=140, |E|=192, \Delta(A_{12})=4$). *(Outcome disclosure: under $E^g = \emptyset$, Green can never build $A_{12}$, so on NO-instances Green wins `\gweakachieveramsey` and `\gachieveramseynt` while `\gachieveramsey` ends in a tie; see Section II.4 for the exact comparison with Slany's `L1581–1592` decisive-winner proof of `theo:gachieveramsey`.)*

Membership in $\mathsf{PSPACE}$ for all five single-edge games follows from Slany's `Lemma~\ref{lemma:membership}` (`dbai-tr-99-34.tex:L860–881`), since each game lasts at most $|E(G)| - |E^r| - |E^g|$ moves and checking for a monochromatic copy of a fixed graph $A$ takes polynomial time ($O(|V(G)|^{|V(A)|})$ time and $O(\log |V(G)|)$ space). For `\gramseyplus`, each move selects a nonempty subset $S \subseteq U$ encoded in at most $|E(G)|$ bits across at most $|E(G)|$ plies, so depth-first minimax recursion uses $O(|E(G)|^2)$ stack space plus $O(\log |V(G)|)$ space per leaf check, establishing `\gramseyplus \in \mathsf{PSPACE}` as well.

---

## Part I: `\gramsey`, `\gmisereramsey`, and `\gramseyplus` on Bipartite $G$

### I.1. The Fixed Bipartite Bow-Tie $B_{3,3}$
Define $B_{3,3}$ to be the simple graph obtained by taking two vertex-disjoint copies of $K_{3,3}$ and identifying one vertex from each copy into a single cut-vertex $c$. Then:
- $|V(B_{3,3})| = 11$, $|E(B_{3,3})| = 18$,
- $B_{3,3}$ is connected and bipartite,
- $\Delta(B_{3,3}) = 6$ (the cut-vertex $c$ has degree $6$; the other $10$ vertices have degree $3$).

### I.2. Polynomial-Time (Logspace) Reduction from `G_POS`
We reduce from `\gpos`$(F)$ on positive CNF formulas $F = C_1 \land \dots \land C_m$ over variables $x_1, \dots, x_n$: Player I starts, players alternate claiming unclaimed variables, and Player I wins iff Player I claims at least one variable from every conjunct $C_j$ (equivalently, Player II wins iff Player II claims all variables of at least one conjunct $C_j$). This is $\mathsf{PSPACE}$-complete by Schaefer (*J. Comput. Syst. Sci.* 16(2):185–225, 1978, Theorem 3.6 & Corollary 3.7, as cited in `cs/9911004v1:L905–934`).

Deduplicate repeated literals within each conjunct $C_j$.
- **Trivial cases:**
  - If $m = 0$ (or $n = 0$ with $m = 0$), Player I wins immediately. For `\gramsey` and `\gramseyplus`, output $G = K_2, E^r = E^g = \emptyset, A = B_{3,3}$ (Red colors the unique edge and Green has no move). For `\gmisereramsey`, output $G = (B_{3,3} - e_1) \sqcup K_2$ with $E^g = E(B_{3,3} - e_1)$, $E^r = \emptyset$, $A = B_{3,3}$ (Red colors the isolated $K_2$, forcing Green to color $e_1$ and complete a green $B_{3,3}$). Both graphs are bipartite and initially $B_{3,3}$-free.
  - If some $C_j$ is empty ($|C_j| = 0$), Player II wins immediately. For all three games `\gramsey`, `\gramseyplus`, and `\gmisereramsey`, output $G = B_{3,3}$ with $|E(B_{3,3})| - 1 = 17$ edges precolored in $E^r$ and $E^g = \emptyset$ (leaving a single uncolored edge $e_1$), with $A = B_{3,3}$. Then $G$ is simple, bipartite, and initially $B_{3,3}$-free; on Turn 1, Red's unique nonempty subset choice $\{e_1\}$ completes a red $B_{3,3}$, so Red has $0$ legal moves in `\gramsey` and `\gramseyplus` (losing immediately) and is forced to complete a red $B_{3,3}$ in `\gmisereramsey` (immediate Red loss, with no tie).
- **General case:** Assume $n \ge 1$, $m \ge 1$, and every $C_j \subseteq \{1, \dots, n\}$ is nonempty.

Define two bipartite precoloring primitives (all newly added vertices are pairwise distinct, with explicit $2$-coloring $\chi : V(G) \to \{0,1\}$):
- **`block`$(c, h, e)$** (for color $c \in \{r, g\}$, hub vertex $h$ with $\chi(h)=0$, and uncolored edge $e = \alpha_e \beta_e$ with $\chi(\alpha_e)=0, \chi(\beta_e)=1$): add $3$ fresh internal vertices $z_0$ ($\chi=0$) and $z_1, z_2$ ($\chi=1$), and add all $8$ edges of $K_{3,3}(\{h, \alpha_e, z_0\}, \{\beta_e, z_1, z_2\}) \setminus \{\alpha_e \beta_e\}$ to $E^c$.
- **`anchor`$(c, h)$** (for color $c \in \{r, g\}$ and hub vertex $h$ with $\chi(h)=0$): add $2$ fresh vertices in color $0$ and $3$ fresh vertices in color $1$, and add all $9$ edges of that $K_{3,3}$ to $E^c$.

Construct $(G, B_{3,3}, E^r, E^g)$ as follows:
1. **Uncolored edges $U = E(G) \setminus (E^r \cup E^g)$** (pairwise vertex-disjoint edges $\alpha_e \beta_e$ with $\chi(\alpha_e)=0, \chi(\beta_e)=1$):
   - $r_0$;
   - $r_i, y_i, g_i$ for each $1 \le i \le n$;
   - $d_j$ for each $1 \le j \le m$.
   Thus $|U| = 3n + m + 1$.
2. **Hubs (pairwise distinct, all assigned $\chi = 0$) and attached blocks/anchors:**
   - $u_{0,2}$: `anchor`$(g, u_{0,2})$ and `block`$(g, u_{0,2}, r_0)$.
   - For each $1 \le j \le m$: $u_{j,2}$: `anchor`$(r, u_{j,2})$ and `block`$(r, u_{j,2}, d_j)$.
   - For each $1 \le p < j \le m$: $w_{j,p}$: `block`$(g, w_{j,p}, d_p)$ and `block`$(g, w_{j,p}, d_j)$.
   - For each $1 \le j \le m$ and each $i \in C_j$: $f_{j,i}$: `block`$(g, f_{j,i}, d_j)$ and `block`$(g, f_{j,i}, g_i)$.
   - For each $1 \le i \le n$:
     - $v_{i,2}$: `anchor`$(g, v_{i,2})$ and `block`$(g, v_{i,2}, r_i)$;
     - $v_{i,3}$: `block`$(r, v_{i,3}, r_i)$ and `block`$(r, v_{i,3}, y_i)$;
     - $v_{i,4}$: `block`$(g, v_{i,4}, y_i)$ and `block`$(g, v_{i,4}, g_i)$;
     - $v_{i,5}$: `anchor`$(r, v_{i,5})$ and `block`$(r, v_{i,5}, g_i)$.

Every edge of $G$ (both in $U$ and in every `block` and `anchor`) joins a vertex of $\chi$-color $0$ to a vertex of $\chi$-color $1$, so **$G$ is simple and bipartite**. Note that $G$ has size $O(n + m^2 + \sum_j |C_j|)$ and is constructed in polynomial time (indeed logspace).

### I.3. Exact Conflict Characterization
**Claim I.1 ($K_{3,3}$-rigidity and $B_{3,3}$-conflicts).**
1. Every subgraph of $G$ isomorphic to $K_{3,3}$ is either one of the permanent `anchor` copies or one of the `block`$(c, h, e)$ copies together with its edge $e$.
2. For any color $c \in \{r, g\}$ and any subset $S \subseteq U$, the subgraph $G[E^c \cup S]$ contains $B_{3,3}$ if and only if at least one of the following holds:
   - For $c = r$: (i) $S$ contains some $d_j$ or some $g_i$; or (ii) $S$ contains both $r_i$ and $y_i$ for some $i \in \{1,\dots,n\}$.
   - For $c = g$: (i) $S$ contains $r_0$ or some $r_i$; (ii) $S$ contains both $y_i$ and $g_i$ for some $i$; (iii) $S$ contains both $d_p$ and $d_j$ for some $1 \le p < j \le m$; or (iv) $S$ contains both $d_j$ and $g_i$ for some $j \in \{1,\dots,m\}$ and $i \in C_j$.
3. In particular, neither $G[E^r]$ nor $G[E^g]$ contains $B_{3,3}$ initially.

*Proof.*
(1) Let $H \subseteq G$ be isomorphic to $K_{3,3}$. Every internal vertex $z_0, z_1, z_2$ of any `block`$(c, h, e)$ has degree exactly $3$ in $G$, with $N_G(z_0) = \{\beta_e, z_1, z_2\}$ and $N_G(z_1) = N_G(z_2) = \{h, \alpha_e, z_0\}$. Hence if $H$ contains any of $\{z_0, z_1, z_2\}$, $3$-regularity forces $H$ to contain all neighbors of that vertex and then all $6$ vertices $\{h, \alpha_e, \beta_e, z_0, z_1, z_2\}$; since $G$ is simple, $H$ is precisely `block`$(c, h, e) \cup \{e\}$. Similarly, every non-hub vertex of any `anchor`$(c, h)$ has degree exactly $3$ inside that anchor, so if $H$ contains any non-hub vertex of an anchor, $H$ equals that anchor.

Suppose $H$ contains no internal vertex of any block and no non-hub vertex of any anchor. Deleting all such vertices leaves only the edges $e = \alpha_e \beta_e \in U$ together with the edges $h \beta_e$ from each `block`$(c, h, e)$ (there are no edges $h \alpha_e$ since $h$ and $\alpha_e$ lie in the same color class $\chi=0$). Every hub $h$ belongs to at most $2$ blocks, so every hub has remaining degree at most $2$; every $\alpha_e$ has remaining degree $1$. Deleting all vertices of degree $\le 2$ removes every hub and every $\alpha_e$, leaving isolated vertices $\beta_e$. Hence this subgraph contains no $3$-regular subgraph, contradicting $H \cong K_{3,3}$.

(2) By (1), the $K_{3,3}$ subgraphs of $G[E^c \cup S]$ are precisely the color-$c$ anchors and the color-$c$ blocks whose edge $e$ belongs to $S$. Since $B_{3,3}$ consists of two $K_{3,3}$ subgraphs sharing exactly $1$ vertex (total $11$ vertices), $G[E^c \cup S]$ contains $B_{3,3}$ iff two distinct $K_{3,3}$ subgraphs of $G[E^c \cup S]$ intersect in exactly $1$ vertex. (Two distinct blocks on the same edge $e$ have distinct hubs and intersect in $\{\alpha_e, \beta_e\}$ of size $2$, so their union has only $10 < 11$ vertices and contains no $B_{3,3}$.) By construction, two distinct anchors/blocks intersect in exactly $1$ vertex iff they share a hub $h$; listing the $8$ hub families yields (i)–(ii) for $c=r$ and (i)–(iv) for $c=g$.
(3) Take $S = \emptyset$ in (2). $\square$

### I.4. Correctness for `\gramsey` and `\gramseyplus`
Notice that `\gramsey` is simply `\gramseyplus` restricted to single-edge moves ($|S|=1$). We prove directly that:
- Player I wins `\gpos`$(F)$ $\implies$ Red wins `\gramseyplus`$(G, B_{3,3}, E^r, E^g)$ by playing **1 edge per move** (hence Red also wins `\gramsey`);
- Player II wins `\gpos`$(F)$ $\implies$ Green wins `\gramseyplus`$(G, B_{3,3}, E^r, E^g)$ by playing **1 edge per move** (hence Green also wins `\gramsey`).

This simultaneously proves correctness for **both** `\gramsey` and `\gramseyplus`!

**Monotonicity lemma for `G_POS`$(F)$.** If Player I has a winning strategy $\sigma_I$ from a state $(R, G)$ (with Player II to move) and $i \in \{1,\dots,n\} \setminus (R \cup G)$, then Player I also has a winning strategy from $(R \cup \{i\}, G)$ (with Player II to move): pretend $i$ is still unplayed and follow $\sigma_I$; if $\sigma_I$ ever prescribes $i$, pick any other unplayed variable $w$ instead (if none remains, $R \cup \{i\}$ already contains all variables not in $G$, hence hits every $C_j$).

**Move-budget bounds.** By Claim I.1(2):
- Red can color at most $1$ edge in each of the $n+1$ sets $\{r_0\}, \{r_1, y_1\}, \dots, \{r_n, y_n\}$, and never any $g_i$ or $d_j$; total at most $n+1$ edges over the entire game. Moreover, in any triple $i$ where Red has not yet colored $r_i$ or $y_i$, the edge $r_i$ is always uncolored and safe for Red (Green can never color $r_i$), and $r_0$ is always safe for Red until colored. Thus if Red has played $t$ single-edge moves, Red always has at least $n + 1 - t$ safe single-edge moves remaining.
- Green can color at most $1$ edge in each of the $n$ sets $\{y_1, g_1\}, \dots, \{y_n, g_n\}$, plus at most $1$ edge in $\{d_1, \dots, d_m\}$, and never $r_0$ or any $r_i$; total at most $n+1$ edges over the entire game. Moreover, in any triple $i$ where Green has not yet colored $y_i$ or $g_i$, if Green has colored no $d_j$, then at least one of $\{y_i, g_i\}$ is uncolored and safe for Green ($y_i$ if $y_i$ is uncolored, else $g_i$).

#### ($\Rightarrow$) Player I wins `\gpos`$(F)$ $\implies$ Red wins `\gramseyplus` (and `\gramsey`)
Red always colors exactly $1$ edge per turn. Call Red in **Mode WIN** after Red's $t$-th turn (so $|E_{\text{red}}| = t$) if Green has **at most $n + 1 - t$** total legal edges left in the rest of the game. In Mode WIN, Red simply picks any safe edge from $\{r_0\} \cup \{r_i : i \text{ untouched by Red}\}$ on each subsequent turn: if Green makes $s \ge 1$ further turns (coloring $\ge s$ edges, so $s \le n+1-t$), after Green's $s$-th turn Red still has $\ge (n+1-t)-(s-1) \ge 1$ safe move; once Red plays all $n+1-t$ safe moves, Green has $0$ moves left and loses.

Otherwise Red is in **Normal Mode** and maintains a simulated `\gpos`$(F)$ state $(R_{\text{sim}}, G_{\text{sim}})$ over $\{1,\dots,n\}$ satisfying after every Red move ($t$ Red moves, $t-1$ Green moves, $|E_{\text{green}}| = t-1$):
1. $R_{\text{sim}} \cap G_{\text{sim}} = \emptyset$, and Player I has a winning strategy from $(R_{\text{sim}}, G_{\text{sim}})$ with Player II to move (or $R_{\text{sim}}$ already hits every conjunct $C_j$).
2. For each $i \in R_{\text{sim}}$, either $y_i \in E_{\text{red}}$, or ($r_i \in E_{\text{red}}$ and $g_i \in E_{\text{green}}$).
3. For each $i \in G_{\text{sim}}$, $y_i \in E_{\text{green}}$ (and $g_i$ is uncolored).
4. For each $i \notin R_{\text{sim}} \cup G_{\text{sim}}$, all three edges $r_i, y_i, g_i$ are uncolored.
5. Red has colored only $y_i$ ($i \in R_{\text{sim}}$), $r_i$ ($i \in R_{\text{sim}}$ with $g_i \in E_{\text{green}}$, or $i \in G_{\text{sim}}$), and possibly $r_0$ (only if $R_{\text{sim}}$ already hits every $C_j$).
6. Green has colored only $y_i$ ($i \in G_{\text{sim}}$) and $g_i$ ($i \in R_{\text{sim}}$) — in particular, **no $d_j$ is green**.

*Opening move ($t=1$):* Red plays $y_{i^*}$ where $i^* = \sigma_I(\emptyset)$ and sets $R_{\text{sim}} = \{i^*\}, G_{\text{sim}} = \emptyset$. All invariants (1)–(6) hold.

*Response to Green's $t$-th move $S_G$ ($|S_G| \ge 1$):*
- **Case 1 ($|S_G| \ge 2$):** After $S_G$, $|E_{\text{green}}| \ge (t-1)+2 = t+1$. Since Green can color at most $n+1$ edges total, Green has at most $n - t$ remaining legal moves. Red plays any safe $r_i$ or $r_0$ (move $t+1$); Green then has $\le n-t = n+1-(t+1)$ remaining moves, entering **Mode WIN**.
- **Case 2 ($|S_G| = 1$, $S_G = \{d_j\}$):** By (1), $C_j$ is not a subset of $G_{\text{sim}}$ (otherwise Player II would already have won `\gpos`$(F)$).
  - If $C_j \cap R_{\text{sim}} \neq \emptyset$, pick $i^* \in C_j \cap R_{\text{sim}}$. Since Green legally colored $d_j$, $g_{i^*}$ is uncolored, so by (2) $y_{i^*} \in E_{\text{red}}$; thus Green has colored $0$ edges in triple $i^*$ and can never color either $y_{i^*}$ or $g_{i^*}$ (since $g_{i^*}$ conflicts with $d_j$). Consequently Green can color at most $(n - 1) + 1 = n$ edges total across the entire game (at most $1$ in each triple $i \neq i^*$, plus $d_j$), so $|E_{\text{green}}| = t$ leaves Green with at most $n - t$ remaining moves. Red plays any safe $r_i$ or $r_0$ (move $t+1$), entering **Mode WIN**.
  - If $C_j \cap R_{\text{sim}} = \emptyset$, since $C_j \not\subseteq G_{\text{sim}}$, there exists $i^* \in C_j \setminus (R_{\text{sim}} \cup G_{\text{sim}})$. By (4), $y_{i^*}$ is uncolored and safe for Red. Red plays $y_{i^*}$ (move $t+1$), permanently preventing Green from coloring either $y_{i^*}$ or $g_{i^*}$ (as $g_{i^*}$ conflicts with $d_j$). Again Green can color at most $(n - 1) + 1 = n$ edges total across the game, leaving at most $n - t = n + 1 - (t+1)$ remaining moves, entering **Mode WIN**!
- **Case 3 ($|S_G| = 1$, $S_G = \{y_i\}$):** By (2)–(4) and Claim I.1(2), $i \notin R_{\text{sim}} \cup G_{\text{sim}}$. Set $G_{\text{sim}} \leftarrow G_{\text{sim}} \cup \{i\}$.
  - If $R_{\text{sim}}$ already hits every $C_j$ or $R_{\text{sim}} \cup G_{\text{sim}} = \{1,\dots,n\}$ (which implies $R_{\text{sim}}$ hits every $C_j$ by (1)), Red plays any safe $r_k$ ($k \in G_{\text{sim}}$) or $r_0$, preserving (1)–(6). (Notice $r_i$ is now uncolored and safe!)
  - Otherwise, by (1), Player I has a winning response $i' \notin R_{\text{sim}} \cup G_{\text{sim}}$; by (4), $y_{i'}$ is uncolored and safe. Red plays $y_{i'}$ and sets $R_{\text{sim}} \leftarrow R_{\text{sim}} \cup \{i'\}$, preserving (1)–(6).
- **Case 4 ($|S_G| = 1$, $S_G = \{g_i\}$ with $i \notin R_{\text{sim}} \cup G_{\text{sim}}$):** By (4), $r_i$ is uncolored and safe. Red plays $r_i$ and sets $R_{\text{sim}} \leftarrow R_{\text{sim}} \cup \{i\}$. By the monotonicity lemma, (1) continues to hold! Invariants (2)–(6) hold.
- **Case 5 ($|S_G| = 1$, $S_G = \{g_i\}$ with $i \in R_{\text{sim}}$):**
  - If there exists some $w \notin R_{\text{sim}} \cup G_{\text{sim}}$: by (4), $y_w$ is uncolored and safe. Red plays $y_w$ and sets $R_{\text{sim}} \leftarrow R_{\text{sim}} \cup \{w\}$. By the monotonicity lemma, (1) holds, and (2)–(6) hold!
  - Otherwise $R_{\text{sim}} \cup G_{\text{sim}} = \{1,\dots,n\}$, so $R_{\text{sim}}$ hits every $C_j$ by (1). Red plays any safe $r_k$ ($k \in G_{\text{sim}}$) or $r_0$ (guaranteed to exist since Red has played $t$ moves and has $\ge n+1-t$ safe moves, while Green has played $t \le n$ moves — if $t = n$, Red plays the last remaining $r_k$ or $r_0$ and Green has $0$ moves left!). Invariants (1)–(6) hold.

(Check termination in Normal Mode: when Green has colored no $d_j$ and $R_{\text{sim}}$ hits every $C_j$, Green can color at most $n$ edges from triples without playing a $d_j$, and playing a $d_j$ triggers Case 2 = Mode WIN. Either way, Red always has a legal safe move whenever $|E_{\text{green}}| \le n$, so after Red's $(n+1)$-th move, Green has $0$ legal moves left and loses!)

#### ($\Leftarrow$) Player II wins `\gpos`$(F)$ $\implies$ Green wins `\gramseyplus` (and `\gramsey`)
Green always colors exactly $1$ edge per turn. Call Green in **Mode WIN** after Green's $t$-th turn ($|E_{\text{green}}| = t$, **no $d_j$ colored green yet**) if Red has at most $n - t$ remaining legal moves (equivalently, $|E_{\text{red}}| \ge t + 1$). In Mode WIN, it is Red's turn; Green has at least $n - t$ untouched triples, each providing a safe edge ($y_i$ if uncolored, else $g_i$). Playing $1$ safe edge per turn, Green always outlasts Red (since Red makes $s \le n-t$ further turns, leaving Green with $\ge (n-t) - (s-1) \ge 1$ safe move each time, until Red runs out).

Otherwise Green is in **Normal Mode** and maintains $(R_{\text{sim}}, G_{\text{sim}})$ over $\{1,\dots,n\}$ satisfying after every Green turn ($t$ Red moves, $t$ Green moves, $|E_{\text{red}}| = t$):
1. $R_{\text{sim}} \cap G_{\text{sim}} = \emptyset$, and Player II has a winning strategy from $(R_{\text{sim}}, G_{\text{sim}})$ with Player I to move (or $G_{\text{sim}}$ already contains some conjunct $C_j$).
2. For each $i \in G_{\text{sim}}$, $y_i \in E_{\text{green}}$ and $g_i$ is uncolored.
3. For every $i \in \{1,\dots,n\}$, if $y_i \in E_{\text{red}}$ then $i \in R_{\text{sim}}$, and if $r_i \in E_{\text{red}}$ then $i \in R_{\text{sim}} \cup G_{\text{sim}}$.
4. Green has colored only $y_i$ ($i \in G_{\text{sim}}$), and (once $G_{\text{sim}}$ contains some $C_j$) possibly one $d_j$ (for such a $C_j \subseteq G_{\text{sim}}$) and edges in $\{g_i, y_i : i \notin G_{\text{sim}}\}$.

Initially $R_{\text{sim}} = G_{\text{sim}} = \emptyset$, satisfying (1)–(4). (Observe that by (2), whenever $C_j \subseteq G_{\text{sim}}$ and no $d_{j'}$ is green yet, $d_j$ is uncolored and safe for Green! And once Green colors such a $d_j$, for every $i \notin G_{\text{sim}}$ we have $i \notin C_j$, so $g_i$ does not conflict with $d_j$ and at least one of $\{y_i, g_i\}$ remains safe for Green whenever Green has not yet moved in triple $i$. Moreover, whenever no $d_{j'}$ has been played yet, (2)–(4) guarantee that for every $w \notin R_{\text{sim}} \cup G_{\text{sim}}$, all three edges $r_w, y_w, g_w$ are uncolored.)

On Red's $t$-th move $S_R$ ($|S_R| \ge 1$):
- **Case 1 ($|S_R| \ge 2$):** Then $|E_{\text{red}}| \ge (t-1)+2 = t+1$, so Red has at most $n - t$ remaining legal moves. If Green has played no $d_j$, Green plays any safe $y_i$ or $g_i$ in an untouched triple (at least $n - (t-1) = n+1-t \ge 1$ exist), leaving Green $\ge n - t$ safe moves — entering **Mode WIN**! (If Green has already played a $d_j$ for some $C_j \subseteq G_{\text{sim}}$, Green has used $1$ move on $d_j$ and $t - 2$ moves in triples, leaving $n - (t - 2) = n + 2 - t$ remaining safe moves strictly in untouched triples outside $G_{\text{sim}}$, so playing any safe move leaves Green $\ge n + 1 - t > n - t$ safe moves, still winning!)
- **Case 2 ($|S_R| = 1$, $S_R = \{y_i\}$ or $\{r_i\}$ with $i \notin R_{\text{sim}} \cup G_{\text{sim}}$):** Set $R_{\text{sim}} \leftarrow R_{\text{sim}} \cup \{i\}$.
  - If $G_{\text{sim}}$ contains some $C_j$ or $R_{\text{sim}} \cup G_{\text{sim}} = \{1,\dots,n\}$ (which implies $G_{\text{sim}}$ contains some $C_j$ by (1)): if Green has not played any $d_{j'}$, play $d_j$; otherwise play any safe $g_k$ (if $g_k$ uncolored) or $y_k$ (if $r_k \in E_{\text{red}}$ and $y_k$ uncolored) in a triple $k \notin G_{\text{sim}}$ untouched by Green.
  - Otherwise, Player II has a winning response $w \notin R_{\text{sim}} \cup G_{\text{sim}}$; by (2)–(3), $y_w$ is uncolored and safe. Green plays $y_w$ and sets $G_{\text{sim}} \leftarrow G_{\text{sim}} \cup \{w\}$.
- **Case 3 ($|S_R| = 1$, $S_R = \{r_0\}$, or $\{r_k\}$ with $k \in G_{\text{sim}}$, or $\{r_i\}/\{y_i\}$ with $i \in R_{\text{sim}}$):**
  - If $G_{\text{sim}}$ contains some $C_j$ or $R_{\text{sim}} \cup G_{\text{sim}} = \{1,\dots,n\}$: play $d_j$ if no $d_{j'}$ is green yet, else play any safe $g_k$ or $y_k$ in a triple $k \notin G_{\text{sim}}$ untouched by Green.
  - Otherwise pick any $v \notin R_{\text{sim}} \cup G_{\text{sim}}$, set $R_{\text{sim}} \leftarrow R_{\text{sim}} \cup \{v\}$, and respond as in Case 2 (if $R_{\text{sim}} \cup G_{\text{sim}} = \{1,\dots,n\}$, then $G_{\text{sim}}$ contains some $C_j$, so play $d_j$; else play $y_w$ for Player II's winning response $w \notin R_{\text{sim}} \cup G_{\text{sim}}$ and set $G_{\text{sim}} \leftarrow G_{\text{sim}} \cup \{w\}$).

*(Check availability of safe Green moves once $C_j \subseteq G_{\text{sim}}$: for $k \in G_{\text{sim}}$, Green already colored $y_k$; for $k \notin G_{\text{sim}}$, we have $k \notin C_j$, so Green can safely play $g_k$ if $y_k \in E_{\text{red}}$, or $y_k$ if $y_k$ is uncolored. Together with $d_j$, this gives Green $n+1$ total safe moves across the game regardless of Red's choices, while Red has at most $n+1$. Since Green moves second, Green always has a legal move after Red's $t$-th turn for every $t \le n+1$, and Red loses!)*

### I.5. Correctness for `\gmisereramsey`
In the general case ($n \ge 1$), the graph $G$ contains the triple $(r_1, y_1, g_1)$ of $3$ uncolored edges. By Claim I.1(2), no player can color two edges of $\{r_1, y_1, g_1\}$ without creating a monochromatic $B_{3,3}$. Since there are only $2$ players and $3$ edges, no play of `\gmisereramsey`$(G, B_{3,3}, E^r, E^g)$ can color all edges without creating a monochromatic $B_{3,3}$; hence $(G, E^r, E^g) \to B_{3,3}$, and ties are impossible. By Slany's `Corollary~\ref{cor:misere}` (`dbai-tr-99-34.tex:L700–704`), Red wins `\gmisereramsey`$(G, B_{3,3}, E^r, E^g)$ iff Red wins `\gramsey`$(G, B_{3,3}, E^r, E^g)$ iff Player I wins `\gpos`$(F)$. $\square$

---

## Part II: `\gweakachieveramsey`, `\gachieveramseynt`, and `\gachieveramsey` on Bipartite, $\Delta(G) \le 11$ Graphs (with Fixed Bipartite $\Delta(A_{12}) = 4$ Graph $A_{12}$)

This simultaneously completes Theorem 1 (all six games on bipartite $G$) and proves Theorem 2 (all three achievement games on bipartite, $\Delta(G) \le 11$ graphs with fixed bipartite $\Delta(A_{12}) = 4$ target).

### II.1. Bounded-Degree, Bounded-Rank `G_POS-DNF`
**Lemma II.1 (cf. `arXiv:2411.10093`, Theorem `\ref{thm: MB deg 5 r12}`).** `G_POS-DNF` (equivalently, Maker-Breaker on a hypergraph $\mathcal{H} = (U, \mathcal{E})$, with Maker/Player I moving first) is $\mathsf{PSPACE}$-complete even when every hyperedge has size at most $12$ and every vertex belongs to at most $5$ hyperedges.

*(Self-contained proof from $6$-uniform Maker-Breaker of Rahman–Watson 2021, *Combinatorica* 2023, `doi:10.1007/s00493-023-00026-7`, is given in Appendix A.)*

### II.2. The Fixed Bipartite Graph $A_{12}$
Construct $A_{12}$ as follows:
1. One copy of the $3$-cube $Q_3$ ($8$ vertices, $12$ edges, $3$-regular, bipartite, $3$-vertex-connected), with distinguished vertex $s_0$.
2. A **length-$24$ spine path** $s_0 - t_1 - s_1 - t_2 - s_2 - \dots - t_{12} - s_{12}$ ($24$ new vertices, $24$ new edges).
3. For each $k \in \{1, \dots, 12\}$, a leg path $s_k - a_{k,1} - a_{k,2} - a_{k,3} - q_k$ of length $4$ ($4$ new vertices, $4$ new edges), identifying $q_k$ with one vertex of a fresh copy $B_k$ of $K_{3,3}$ ($5$ additional vertices, $9$ new edges).

**Properties of $A_{12}$:**
- $|V(A_{12})| = 8 + 24 + 12(4 + 5) = 140$, $|E(A_{12})| = 12 + 24 + 12(4 + 9) = 192$.
- Simple, connected, **bipartite** ($Q_3$ and each $K_{3,3}$ are bipartite, joined by a tree).
- **Degree multiset:** $\deg = 2$ on $t_1,\dots,t_{12}$, $s_{12}$, and $a_{k,1}, a_{k,2}, a_{k,3}$ ($12+1+36 = 49$ vertices); $\deg = 3$ on $Q_3 \setminus \{s_0\}$, $s_1,\dots,s_{11}$, and $B_k \setminus \{q_k\}$ ($7+11+60 = 78$ vertices); $\deg = 4$ on $s_0$ and $q_1,\dots,q_{12}$ ($13$ vertices). Thus $\Delta(A_{12}) = 4$.

### II.3. Reduction from Max-Degree-$5$, Rank-$12$ `G_POS-DNF`
Given a positive DNF formula $F = D_1 \lor \dots \lor D_m$ over $x_1, \dots, x_n$ with $|D_j| \le 12$ and each variable occurring in at most $5$ disjuncts (deduplicate repeated variables within each $D_j$, preserving both bounds):
- **Trivial cases:** If $m = 0$, Player II wins; output $G = K_1, E^r = E^g = \emptyset$ (bipartite, $\Delta = 0$). If some $D_j = \emptyset$, Player I wins immediately; output $G = A_{12}$ with $|E(A_{12})| - 1$ edges in $E^r$ and $E^g = \emptyset$ (bipartite, $\Delta = 4$).
- **General case:** Assume $m \ge 1$ and $1 \le r_j := |D_j| \le 12$ for all $j$, with $D_j = \{x_{i(j,1)}, \dots, x_{i(j,r_j)}\}$ pairwise distinct.

Construct $(G, A_{12}, E^r, E^g)$ with $E^g = \emptyset$ (and explicit $2$-coloring $\chi : V(G) \to \{0,1\}$):
1. **Variable edges and anchors:** For each $i \in \{1,\dots,n\}$, create vertices $p_i$ ($\chi=1$), $q_i$ ($\chi=0$), an **uncolored** edge $e_i = p_i q_i$, and a **precolored red** copy $B_i^{\text{var}}$ of $K_{3,3}$ containing $q_i$ (all $9$ edges in $E^r$). Let $V_{\text{var}} := \{e_1, \dots, e_n\}$.
2. **Clause $Q_3$ anchors and length-$24$ spines:** For each $j \in \{1,\dots,m\}$, create a **precolored red** copy $Q_j$ of $Q_3$ with distinguished vertex $s_{j,0}$ ($\chi = 0$; $12$ edges in $E^r$) and a **precolored red** spine path $s_{j,0} - t_{j,1} - s_{j,1} - \dots - t_{j,12} - s_{j,12}$ ($24$ edges in $E^r$, with $\chi(s_{j,k}) = 0$ and $\chi(t_{j,k}) = 1$).
3. **Link gadgets $Z_{2,2}^r$:** For each $j \in \{1,\dots,m\}$ and $k \in \{1,\dots,r_j\}$ (let $i = i(j,k)$), attach $4$ fresh internal vertices $x_{j,k,1}, x_{j,k,2}$ ($\chi=1$) and $y_{j,k,1}, y_{j,k,2}$ ($\chi=0$) between $s_{j,k}$ ($\chi=0$) and $p_i$ ($\chi=1$), with:
   - $4$ **precolored red** edges forming $K_{2,2}(\{x_{j,k,1}, x_{j,k,2}\}, \{y_{j,k,1}, y_{j,k,2}\}) \subseteq E^r$, and
   - $4$ **uncolored** edges in two pairs: $P_{j,k}^{(1)} = \{s_{j,k}x_{j,k,1}, s_{j,k}x_{j,k,2}\}$ and $P_{j,k}^{(2)} = \{p_i y_{j,k,1}, p_i y_{j,k,2}\}$.
4. **Padding legs:** For each $j$ and each $k \in \{r_j+1, \dots, 12\}$, attach a **precolored red** length-$4$ path $s_{j,k}(0) - w_{j,k,1}(1) - w_{j,k,2}(0) - w_{j,k,3}(1) - q_{j,k}^{\text{pad}}(0)$ and a **precolored red** copy $B_{j,k}^{\text{pad}}$ of $K_{3,3}$ containing $q_{j,k}^{\text{pad}}$ ($13$ edges in $E^r$).

**Bipartiteness and maximum degree of $G$:**
- **Bipartite:** Every edge in $Q_j$, $B_i^{\text{var}}$, $B_{j,k}^{\text{pad}}$, spines, padding legs, $Z_{j,k}$ (note $s_{j,k}(0)-x(1)-y(0)-p_i(1)$), and $V_{\text{var}}$ ($p_i(1)-q_i(0)$) joins a vertex of $\chi$-color $0$ to a vertex of $\chi$-color $1$.
- **Maximum degree $\Delta(G) \le 11$:**
  - $\deg_G(p_i) = 1 + 2 \cdot |\{(j,k) : i(j,k) = i\}| \le 1 + 2 \cdot 5 = 11$;
  - $\deg_G(q_i) = 4$, $\deg_G(q_{j,k}^{\text{pad}}) = 4$, $\deg_G(s_{j,0}) = 4$, $\deg_G(s_{j,1..11}) \le 4$ ($4$ if $k \le r_j$, $3$ if $k > r_j$), $\deg_G(s_{j,12}) \le 3$;
  - all $x_{j,k,a}, y_{j,k,b}$, $Q_j \setminus \{s_{j,0}\}$, and $B \setminus \{q\}$ vertices have degree $3$;
  - all $t_{j,k}$ and $w_{j,k,1..3}$ have degree $2$.

### II.4. Rigidity and Correctness

Let $I_{j,k} := \{x_{j,k,1}, x_{j,k,2}, y_{j,k,1}, y_{j,k,2}\}$ be the $4$ internal vertices of each link gadget $Z_{j,k}$ ($1 \le j \le m$, $1 \le k \le r_j$), and define the family of disjoint uncolored gadget pairs
$$\mathcal{P} := \big\{ P_{j,k}^{(1)},\; P_{j,k}^{(2)} \;:\; 1 \le j \le m,\; 1 \le k \le r_j \big\},$$
so the set of all uncolored edges of $G$ partitions as $U := E(G) \setminus E^r = V_{\text{var}} \sqcup \bigsqcup_{P \in \mathcal{P}} P$.

**Claim II.1 (Unique $Q_3$ and $K_{3,3}$ copies).** Every subgraph of $G$ isomorphic to $Q_3$ is one of the precolored anchors $Q_1, \dots, Q_m$, and every subgraph of $G$ isomorphic to $K_{3,3}$ is one of the precolored anchors in $\{B_1^{\text{var}}, \dots, B_n^{\text{var}}\} \cup \{B_{j,k}^{\text{pad}} : 1 \le j \le m,\, r_j < k \le 12\}$.

*Proof.* Let $H \subseteq G$ be isomorphic to $Q_3$ or $K_{3,3}$. Both $Q_3$ and $K_{3,3}$ are simple, $3$-regular, and $3$-vertex-connected (with $|V(Q_3)| = 8$ and $|V(K_{3,3})| = 6$); moreover $Q_3$ is $K_{3,3}$-free (every two distinct vertices of $Q_3$ have at most $2$ common neighbors, whereas two vertices in the same bipartition part of $K_{3,3}$ have $3$ common neighbors).
1. *No internal vertex of any $Z_{j,k}$ lies in $V(H)$:* Fix $j, k$ with $i = i(j,k)$. Every $v \in I_{j,k}$ has $\deg_G(v) = 3$, with $N_G(x_{j,k,a}) = \{s_{j,k}, y_{j,k,1}, y_{j,k,2}\}$ and $N_G(y_{j,k,b}) = \{p_i, x_{j,k,1}, x_{j,k,2}\}$. If $V(H) \cap I_{j,k} \neq \emptyset$, then $3$-regularity of $H$ forces $H$ to contain all $3$ neighbors of that vertex and iteratively all $6$ vertices $I_{j,k} \cup \{s_{j,k}, p_i\}$ together with all $8$ edges of $Z_{j,k}$. If $H \cong K_{3,3}$, then $|V(H)| = 6$ forces $V(H) = I_{j,k} \cup \{s_{j,k}, p_i\}$ and $s_{j,k} p_i \in E(G)$, impossible since $s_{j,k} p_i \notin E(G)$. If $H \cong Q_3$, then $|V(H)| = 8$, so $V(H) \setminus (I_{j,k} \cup \{s_{j,k}, p_i\})$ is nonempty of size $2$; since no edge joins $I_{j,k}$ to $V(G) \setminus (I_{j,k} \cup \{s_{j,k}, p_i\})$, the $2$-vertex set $\{s_{j,k}, p_i\}$ separates $I_{j,k}$ from the remaining $2$ vertices of $H$, contradicting $3$-vertex-connectivity of $Q_3$.
2. *Non-attachment vertices of $Q_j$, $B_i^{\text{var}}$, and $B_{j,k}^{\text{pad}}$:* For each $Q_j$, $s_{j,0}$ is a $1$-vertex cut separating $Q_j \setminus \{s_{j,0}\}$ from $V(G) \setminus Q_j$. Since $H$ is $2$-connected, $V(H) \cap (Q_j \setminus \{s_{j,0}\}) \neq \emptyset$ implies $V(H) \subseteq Q_j$; because $Q_3$ is $K_{3,3}$-free and $|V(Q_j)| = 8$, this forces $H = Q_j$ ($H \cong Q_3$). Symmetrically, for every $K_{3,3}$ anchor $B \in \{B_i^{\text{var}}\} \cup \{B_{j,k}^{\text{pad}}\}$ with attachment vertex $q_B$ ($q_i$ or $q_{j,k}^{\text{pad}}$), $q_B$ is a $1$-vertex cut separating $B \setminus \{q_B\}$ from $V(G) \setminus B$, so $V(H) \cap (B \setminus \{q_B\}) \neq \emptyset$ implies $V(H) \subseteq B$; because $|V(B)| = 6 < 8 = |V(Q_3)|$, this forces $H = B$ ($H \cong K_{3,3}$).
3. *Empty $3$-core of the remaining graph:* Deleting all $I_{j,k}$, all $Q_j \setminus \{s_{j,0}\}$, and all $B \setminus \{q_B\}$ from $G$ leaves the vertex-disjoint union of the $m$ spines with their pendant padding paths (a forest of trees, hence acyclic) and the $n$ isolated variable edges $e_i = p_i q_i$ (all vertices of degree $1$). This remaining graph contains no $3$-regular subgraph, completing the proof. $\square$

**Claim II.2 (No Green win, no initial Red win).** Because $E^g = \emptyset$ and every copy of $Q_3$ in $G$ lies entirely in $E^r$ (Claim II.1), Green can never build a green copy of $Q_3$, and hence can never build a green copy of $A_{12}$. Furthermore, in $G[E^r]$, each connected component containing $Q_j$ contains only the $12 - r_j \le 11 < 12$ padding copies $B_{j,k}^{\text{pad}}$ of $K_{3,3}$ (as $r_j \ge 1$), so $G[E^r]$ contains no copy of $A_{12}$ initially. $\square$

**Claim II.3 (Forced embedding of $A_{12}$).** Any spanning subgraph $G_R = (V(G), E_R)$ with $E^r \subseteq E_R$ contains a subgraph isomorphic to $A_{12}$ if and only if there exists $j \in \{1, \dots, m\}$ such that for every $k \in \{1, \dots, r_j\}$, we have $e_{i(j,k)} \in E_R$ and $G_R$ contains a length-$3$ path from $s_{j,k}$ to $p_{i(j,k)}$ inside $Z_{j,k}$ (equivalently, $E_R$ contains at least one edge from $P_{j,k}^{(1)}$ and at least one edge from $P_{j,k}^{(2)}$).

*Proof.* Note first that since $K_{2,2}(\{x_{j,k,1}, x_{j,k,2}\}, \{y_{j,k,1}, y_{j,k,2}\}) \subseteq E^r \subseteq E_R$, $G_R[I_{j,k} \cup \{s_{j,k}, p_{i(j,k)}\}]$ contains a length-$3$ path from $s_{j,k}$ to $p_{i(j,k)}$ iff $E_R$ contains some edge $s_{j,k} x_{j,k,a} \in P_{j,k}^{(1)}$ and some edge $p_{i(j,k)} y_{j,k,b} \in P_{j,k}^{(2)}$.
- **($\Leftarrow$)** Suppose $j$ satisfies the condition. Because $D_j$ was deduplicated, the variable indices $i(j,1), \dots, i(j,r_j)$ are **pairwise distinct**, so the variable edges $e_{i(j,k)} = p_{i(j,k)} q_{i(j,k)}$ and their $K_{3,3}$ anchors $B_{i(j,k)}^{\text{var}}$ ($1 \le k \le r_j$) are pairwise vertex-disjoint, and disjoint from $Q_j$, the spine $s_{j,0}\text{--}s_{j,12}$, the private vertices $I_{j,k}$, and the $12 - r_j$ padding legs and anchors $B_{j,k}^{\text{pad}}$. Mapping $Q_3 \mapsto Q_j$ ($s_0 \mapsto s_{j,0}$), $t_k \mapsto t_{j,k}$, $s_k \mapsto s_{j,k}$, each leg $k \le r_j$ onto $s_{j,k} - x_{j,k,a_k} - y_{j,k,b_k} - p_{i(j,k)} - q_{i(j,k)}$ with $B_k \mapsto B_{i(j,k)}^{\text{var}}$, and each leg $k > r_j$ onto the $k$-th padding leg with $B_k \mapsto B_{j,k}^{\text{pad}}$ yields an injective embedding $\phi : A_{12} \hookrightarrow G_R$.
- **($\Rightarrow$)** Let $\phi : A_{12} \hookrightarrow G_R$ be an injective homomorphism. By Claim II.1, $\phi(Q_3) = Q_j$ for a unique $j \in \{1, \dots, m\}$, and each $\phi(B_k)$ ($1 \le k \le 12$) is a distinct anchor in $\{B_i^{\text{var}}\} \cup \{B_{j',k'}^{\text{pad}}\}$. Since $\deg_{A_{12}}(s_0) = 4$ while every vertex of $Q_j \setminus \{s_{j,0}\}$ has $\deg_G = 3$, we have $\phi(s_0) = s_{j,0}$. Likewise, for each $k \in \{1, \dots, 12\}$, $\deg_{A_{12}}(q_k) = 4$ while every non-attachment vertex of every $K_{3,3}$ anchor has $\deg_G = 3$, forcing $\phi(q_k)$ to be the attachment vertex ($q_i$ or $q_{j',k'}^{\text{pad}}$) of $\phi(B_k)$.

  We prove by induction on $k = 1, \dots, 12$ that $\phi(t_k) = t_{j,k}$, $\phi(s_k) = s_{j,k}$, and (when $k \le r_j$) $e_{i(j,k)} \in E_R$ and $G_R$ contains a length-$3$ path from $s_{j,k}$ to $p_{i(j,k)}$ inside $Z_{j,k}$:
  - *Base ($k = 1$):* From $\phi(s_0) = s_{j,0}$, the unique neighbor outside $Q_j$ is $t_{j,1}$, and the unique other neighbor of $t_{j,1}$ is $s_{j,1}$, forcing $\phi(t_1) = t_{j,1}$ and $\phi(s_1) = s_{j,1}$.
  - *Leg forcing at $s_{j,k}$:* Assume $\phi(t_k) = t_{j,k}$ and $\phi(s_k) = s_{j,k}$. The image of the length-$4$ leg $L_k : s_k - a_{k,1} - a_{k,2} - a_{k,3} - q_k$ is a simple length-$4$ path in $G_R$ from $s_{j,k}$ avoiding $t_{j,k}$ to the attachment vertex $\phi(q_k)$ of a $K_{3,3}$ anchor. Stepping into $t_{j,k+1}$ (when $k < 12$) forces the next vertex to be $s_{j,k+1}$ ($2$ edges used), and from $s_{j,k+1}$ every path in $G - t_{j,k+1}$ to any $K_{3,3}$ anchor has length at least $4$, giving total length $\ge 2 + 4 = 6 > 4$. Therefore $\phi(L_k)$ cannot start with $t_{j,k+1}$:
    - if $k > r_j$, the only remaining neighbor of $s_{j,k}$ is $w_{j,k,1}$, forcing $\phi(L_k)$ onto the $k$-th padding leg;
    - if $k \le r_j$, $\phi(a_{k,1})$ must be one of $\{x_{j,k,1}, x_{j,k,2}\}$ inside $Z_{j,k}$. Because $\phi(L_k)$ is simple (avoiding $s_{j,k}$), $\phi(a_{k,2})$ must be some $y_{j,k,b}$, and $\phi(a_{k,3})$ must be $p_{i(j,k)}$ (stepping back to the other $x_{j,k,3-a}$ leaves no path of length $1$ to any $K_{3,3}$ anchor). Finally, from $p_{i(j,k)}$, the unique neighbor that is a $K_{3,3}$ anchor attachment vertex is $q_{i(j,k)}$ (every other neighbor of $p_{i(j,k)}$ is a $y$-vertex of some $Z_{j',k'}$, which lies outside all $K_{3,3}$ anchors by Claim II.1). Hence $\phi(q_k) = q_{i(j,k)}$, forcing $e_{i(j,k)} = p_{i(j,k)} q_{i(j,k)} \in E_R$ and the length-$3$ path $s_{j,k} - \phi(a_{k,1}) - \phi(a_{k,2}) - p_{i(j,k)}$ inside $Z_{j,k}$ in $G_R$.
  - *Spine step ($k < 12$):* $\phi(t_{k+1})$ is a neighbor of $s_{j,k}$ distinct from $t_{j,k}$ and $\phi(a_{k,1})$. If $k > r_j$, the unique such neighbor is $t_{j,k+1}$. If $k \le r_j$, the only other candidate is the unused vertex $x' \in \{x_{j,k,1}, x_{j,k,2}\} \setminus \{\phi(a_{k,1})\}$. However, $\{s_{j,k}, p_{i(j,k)}\}$ separates $I_{j,k}$ from all $K_{3,3}$ anchors in $G$, while $\phi(t_{k+1})$ must connect to $\phi(q_{k+1})$ in a $K_{3,3}$ anchor via the simple path $\phi(t_{k+1}) - \phi(s_{k+1}) - \phi(L_{k+1})$ avoiding both $\phi(s_k) = s_{j,k}$ and $\phi(a_{k,3}) = p_{i(j,k)}$. Hence $\phi(t_{k+1}) \neq x'$, forcing $\phi(t_{k+1}) = t_{j,k+1}$ and (since $\deg_G(t_{j,k+1}) = 2$) $\phi(s_{k+1}) = s_{j,k+1}$, completing the induction. $\square$

**Strategy simulation and decision-problem equivalence across all three achievement games:**
- **($\Rightarrow$) Player I wins `G_POS-DNF`$(F)$ $\implies$ Red has a winning strategy to build a red $A_{12}$:**
  Let $\sigma_I$ be a winning strategy for Player I in `G_POS-DNF`$(F)$ (Player I moves first). Red maintains a simulated `G_POS-DNF`$(F)$ state $(R_{\text{sim}}, G_{\text{sim}})$ over $\{1, \dots, n\}$ satisfying after every Red turn:
  1. $R_{\text{sim}} \cap G_{\text{sim}} = \emptyset$, and Player I has a winning strategy from $(R_{\text{sim}}, G_{\text{sim}})$ with Player II to move (or $R_{\text{sim}}$ already contains some full disjunct $D_j$);
  2. $e_i \in E_{\text{red}}$ for every $i \in R_{\text{sim}}$;
  3. $e_i$ is uncolored for every $i \notin R_{\text{sim}} \cup G_{\text{sim}}$;
  4. every pair $P \in \mathcal{P}$ either contains at least one red edge, or has both of its edges uncolored.

  *Turn 1:* Red claims $e_{i^*}$ where $x_{i^*} = \sigma_I(\emptyset)$, setting $R_{\text{sim}} = \{i^*\}, G_{\text{sim}} = \emptyset$ (satisfying (1)–(4)).
  *Response to Green's move $e \in U$:*
  - **Case 1 ($e \in P$ for some pair $P = \{e, e'\} \in \mathcal{P}$ and $e'$ is uncolored):** Red immediately claims $e'$, preserving (1)–(4) and ensuring $P$ has a red edge.
  - **Case 2 ($e = e_i \in V_{\text{var}}$ with $i \notin R_{\text{sim}} \cup G_{\text{sim}}$):** Set $G_{\text{sim}} \leftarrow G_{\text{sim}} \cup \{i\}$. If $R_{\text{sim}}$ does not yet contain a full disjunct $D_j$, then by (1) $R_{\text{sim}} \cup G_{\text{sim}} \neq \{1, \dots, n\}$ and $\sigma_I$ prescribes a winning reply $i' \notin R_{\text{sim}} \cup G_{\text{sim}}$ (so $e_{i'}$ is uncolored by (3)); Red claims $e_{i'}$ and sets $R_{\text{sim}} \leftarrow R_{\text{sim}} \cup \{i'\}$, preserving (1)–(4). Otherwise ($R_{\text{sim}}$ already contains some $D_j$), execute Case 3.
  - **Case 3 (Free move — $e \in P \in \mathcal{P}$ with $e'$ already colored, or $e = e_i$ with $i \in R_{\text{sim}} \cup G_{\text{sim}}$, or Case 2 fell through):**
    - *Priority 1:* If some $P \in \mathcal{P}$ contains no red edge yet (both edges uncolored by (4)), Red claims one edge of $P$ (preserving (1)–(4)).
    - *Priority 2:* Otherwise (every $P \in \mathcal{P}$ already has a red edge!), if $R_{\text{sim}}$ does not yet contain a full $D_j$, pick any $w \notin R_{\text{sim}} \cup G_{\text{sim}}$ (which exists by (1)), simulate Green claiming $w$ by setting $G_{\text{sim}} \leftarrow G_{\text{sim}} \cup \{w\}$, and claim $e_{i'}$ for $i' = \sigma_I(R_{\text{sim}}, G_{\text{sim}}) \notin R_{\text{sim}} \cup G_{\text{sim}}$ (which must exist by (1) since $R_{\text{sim}}$ does not contain any $D_j$, and is uncolored by (3)), setting $R_{\text{sim}} \leftarrow R_{\text{sim}} \cup \{i'\}$. (If Green later actually plays $e_w$, $w \in G_{\text{sim}}$ triggers another Case 3 free move.)
    - *Priority 3:* Otherwise every $P \in \mathcal{P}$ has a red edge and $R_{\text{sim}}$ contains some full $D_j$, so by (2) and Claim II.3($\Leftarrow$) Red has already built a red copy of $A_{12}$!

  Since all edges of $U$ are exhausted in finite time and invariants (1)–(4) hold at every step, once all edges of $U$ are colored (or earlier), every $P \in \mathcal{P}$ has at least one red edge (by (4)) and $R_{\text{sim}} \cup G_{\text{sim}} = \{1, \dots, n\}$ (by (3)), so $R_{\text{sim}}$ contains a full $D_j$ (by (1)) whose variable edges are all red (by (2)). By Claim II.3($\Leftarrow$) and Claim II.2, Red completes a red copy of $A_{12}$ before Green can ever build $A_{12}$.

- **($\Leftarrow$) Player II wins `G_POS-DNF`$(F)$ $\implies$ Green prevents Red from ever building $A_{12}$:**
  Let $\sigma_{II}$ be a winning strategy for Player II in `G_POS-DNF`$(F)$ (Player I moves first). Green maintains a simulated state $(R_{\text{sim}}, G_{\text{sim}})$ over $\{1, \dots, n\}$ satisfying after every Green turn: (1) $R_{\text{sim}} \cap G_{\text{sim}} = \emptyset$ and Player II has a winning strategy from $(R_{\text{sim}}, G_{\text{sim}})$ with Player I to move (so whenever $R_{\text{sim}} \cup G_{\text{sim}} = \{1, \dots, n\}$, $G_{\text{sim}}$ hits every $D_j$); (2) $e_i \in E_{\text{green}}$ for every $i \in G_{\text{sim}}$; and (3) $e_i$ is uncolored for every $i \notin R_{\text{sim}} \cup G_{\text{sim}}$ (in particular $\{i : e_i \in E_{\text{red}}\} \subseteq R_{\text{sim}}$). On each Red move $e \in U$:
  - If $e = e_i \in V_{\text{var}}$ with $i \notin R_{\text{sim}} \cup G_{\text{sim}}$, set $R_{\text{sim}} \leftarrow R_{\text{sim}} \cup \{i\}$; if $R_{\text{sim}} \cup G_{\text{sim}} \neq \{1, \dots, n\}$, Green claims $e_{i'}$ for $i' = \sigma_{II}(R_{\text{sim}}, G_{\text{sim}})$ (uncolored by (3)) and sets $G_{\text{sim}} \leftarrow G_{\text{sim}} \cup \{i'\}$, else Green claims any uncolored edge in $U$.
  - Otherwise ($e \notin V_{\text{var}}$ or $e = e_i$ with $i \in R_{\text{sim}} \cup G_{\text{sim}}$), if some $w \notin R_{\text{sim}} \cup G_{\text{sim}}$ remains, Green simulates Red claiming $w$ ($R_{\text{sim}} \leftarrow R_{\text{sim}} \cup \{w\}$) and replies with $e_{i'}$ for $i' = \sigma_{II}(R_{\text{sim}}, G_{\text{sim}})$ if $R_{\text{sim}} \cup G_{\text{sim}} \neq \{1, \dots, n\}$ (setting $G_{\text{sim}} \leftarrow G_{\text{sim}} \cup \{i'\}$), else claims any uncolored edge in $U$.

  At every stage of the game, $\{i : e_i \in E_{\text{red}}\} \subseteq R_{\text{sim}}$ contains no full disjunct $D_j$ (by (1)), so by Claim II.3($\Rightarrow$) Red can never form a red copy of $A_{12}$.

- **Decision-problem equivalence across `\gweakachieveramsey`, `\gachieveramseynt`, and `\gachieveramsey` (and Slany Theorem 8 convention):**
  Under Slany's formal definition of game complexity (`dbai-tr-99-34.tex:L379–381`: *"deciding whether the first player has a winning strategy"*, together with `L731–760`), because Green can never build a green $A_{12}$ (Claim II.2), the **first-player-win decision problem** coincides identically across all three games `\gweakachieveramsey`, `\gachieveramseynt`, and `\gachieveramsey` on these instances:
  - if Player I wins `G_POS-DNF`$(F)$, Red has a winning strategy to form a red $A_{12}$ (and Green cannot form a green $A_{12}$ first), so **Red has a winning strategy** in all three games;
  - if Player II wins `G_POS-DNF`$(F)$, Green prevents Red from ever forming a red $A_{12}$, so **Red has no winning strategy** in any of the three games.

  *Outcome disclosure:* As games with outcomes in $\{\text{Red win}, \text{Green win}, \text{Tie}\}$, `\gweakachieveramsey` and `\gachieveramseynt` coincide (Green wins on NO-instances, per `dbai-tr-99-34.tex:L757–760`), whereas under $E^g = \emptyset$ every NO-instance of `\gachieveramsey` ends in a **tie** (neither player builds $A_{12}$). Thus Theorem 2 settles the formal first-player-win decision problem of `theo:gachieveramsey` (`dbai-tr-99-34.tex:L379–381, L839–841`) directly on bipartite $\Delta(G) \le 11$ graphs with fixed $A_{12}$; unlike Slany's own proof of `theo:gachieveramsey` (`L1581–1592`, which attaches a green $3n$-topus gadget to force a decisive Green win on NO-instances), NO-instances here do not give Green a winning strategy to build a green $A_{12}$. $\square$

---

## Appendix A: Proof of Lemma II.1 (Max-Degree-$5$, Rank-$12$ Maker-Breaker is $\mathsf{PSPACE}$-complete)

We give a self-contained, corrected version of the reduction in `arXiv:2411.10093` (Theorem `\ref{thm: MB deg 5 r12}`) from $6$-uniform Maker-Breaker (Rahman–Watson 2021, *Combinatorica* 2023, `doi:10.1007/s00493-023-00026-7`).

Let $\mathcal{H} = (U, \mathcal{E})$ be a $6$-uniform hypergraph with $U = \{u_1, \dots, u_n\}$ (Maker moves first). Construct $\mathcal{H}' = (V', \mathcal{E}')$:
1. For each $u_i \in U$, create a vertex $x_i$. (If $\deg_{\mathcal{H}}(u_i) = 0$, add no further vertices or hyperedges for $u_i$.)
2. For each hyperedge $e = \{u_{i_1}, \dots, u_{i_6}\} \in \mathcal{E}$ and each $\varepsilon = (\varepsilon_1, \dots, \varepsilon_6) \in \{1,2\}^6$, create $6$ fresh vertex pairs $(v_{i_s, e, \varepsilon}, w_{i_s, e, \varepsilon})$ ($1 \le s \le 6$) and add the rank-$12$ hyperedge
   $$e^{(\varepsilon)} := \bigcup_{s=1}^6 \{v_{i_s, e, \varepsilon},\, w_{i_s, e, \varepsilon}\}.$$
   For each $u_i$ with $\deg_{\mathcal{H}}(u_i) \ge 1$ and each $\beta \in \{1, 2\}$, let $L_{i,\beta}$ be the set of all $k_{i,\beta} = 32 \deg_{\mathcal{H}}(u_i) \ge 1$ leaf pairs $(v_{i,e,\varepsilon}, w_{i,e,\varepsilon})$ created for $u_i$ with $\varepsilon_s = \beta$.
3. Build a rooted **full** binary tree $T_i^\beta$ (every internal node has **exactly $2$ children**, so $|V(T_i^\beta)| = 2 k_{i,\beta} - 1$) with exactly $k_{i,\beta}$ leaves. Assign each leaf $t$ of $T_i^\beta$ a distinct pair $(v_t, w_t) \in L_{i,\beta}$, and each internal node $t$ a fresh pair $(v_t, w_t)$. Let $r_i^\beta$ be the root of $T_i^\beta$.
4. For each tree edge $(p, c)$ in $T_i^\beta$ ($p$ parent of $c$), add fresh vertices $a_c, b_c$ and two rank-$4$ hyperedges $\{v_p, w_p, v_c, a_c\}$ and $\{v_p, w_p, w_c, b_c\}$.
5. For each $\beta \in \{1, 2\}$ (when $\deg_{\mathcal{H}}(u_i) \ge 1$), add fresh vertices $a_{r_i^\beta}, b_{r_i^\beta}$ and two rank-$3$ hyperedges $\{x_i, v_{r_i^\beta}, a_{r_i^\beta}\}$ and $\{x_i, w_{r_i^\beta}, b_{r_i^\beta}\}$.

**Size, rank, and degree:** $|\mathcal{E}'| = 64|\mathcal{E}| + O(|\mathcal{E}|) = O(|\mathcal{E}|)$ and $|V'| = O(|U| + |\mathcal{E}|)$, computable in polynomial time. Every hyperedge has size $12$, $4$, or $3$, so $\text{rank}(\mathcal{H}') \le 12$. Degrees:
- $\deg(x_i) \le 4$ ($0$ if isolated, else $2$ per subtree $\beta \in \{1,2\}$);
- $\deg(a_t) = \deg(b_t) = 1$;
- for a leaf $t$, $\deg(v_t) = \deg(w_t) = 1 + 1 = 2$ (one $e^{(\varepsilon)}$, one parent hyperedge from step 4 or 5);
- for an internal node $t$ (at most $2$ children), $\deg(v_t) = \deg(w_t) \le 1 + 2 \cdot 2 = 5$ (one parent hyperedge from step 4 or 5, plus two per child from step 4).

Let $T_i$ denote the vertex set consisting of $x_i$ together with all vertices of $T_i^1, T_i^2$ and their $a, b$ vertices. The $T_i$ partition $V'$.

**Breaker wins $\mathcal{H} \implies$ Breaker wins $\mathcal{H}'$:** Breaker maintains a simulated Maker-Breaker play $(M_{\text{sim}}, B_{\text{sim}})$ on $\mathcal{H}$ following a winning Breaker strategy $\sigma_B$, together with a subset $B_{\text{bonus}} \subseteq U \setminus (M_{\text{sim}} \cup B_{\text{sim}})$ of *bonus Breaker-owned* gadgets, preserving the following invariant after every Breaker turn:
1. $M_{\text{sim}}, B_{\text{sim}}, B_{\text{bonus}}$ are pairwise disjoint, and $(M_{\text{sim}}, B_{\text{sim}})$ is a valid reachable state of $\sigma_B$ on $\mathcal{H}$ with Maker to move (or $M_{\text{sim}} \cup B_{\text{sim}} = U$, in which case $B_{\text{sim}}$ already hits every $e \in \mathcal{E}$);
2. For every *unassigned* $u_k \in U \setminus (M_{\text{sim}} \cup B_{\text{sim}} \cup B_{\text{bonus}})$, the gadget $T_k$ is **completely untouched** by both players;
3. For every $u_i \in M_{\text{sim}}$, Breaker has installed a pairing $P_i$ of disjoint unclaimed pairs inside $T_i \setminus \{y_i\}$ (where $y_i$ was Maker's first move in $T_i$) hitting every step-4 and step-5 hyperedge of $T_i$, and every pair in $P_i$ that Maker has touched already contains a Breaker vertex;
4. For every $u_j \in B_{\text{sim}} \cup B_{\text{bonus}}$, Breaker owns $x_j$ and has installed the pairing $P_j^{\text{own}} = \{\{v_t, w_t\} : t \in V(T_j^1) \cup V(T_j^2)\}$ inside $T_j$, and every pair in $P_j^{\text{own}}$ that Maker has touched already contains a Breaker vertex.

Define the helper **`free_move()`** (called whenever Breaker has a free move):
- If any unclaimed vertex exists inside an already-touched gadget $T_k$ with $u_k \in M_{\text{sim}} \cup B_{\text{sim}} \cup B_{\text{bonus}}$, Breaker claims any such unclaimed vertex (claiming one endpoint of a pair in $P_k$ or $P_k^{\text{own}}$ immediately satisfies that pair).
- Otherwise (every $T_k$ for $u_k \in M_{\text{sim}} \cup B_{\text{sim}} \cup B_{\text{bonus}}$ is completely full), if any unassigned $u_m \in U \setminus (M_{\text{sim}} \cup B_{\text{sim}} \cup B_{\text{bonus}})$ exists, Breaker claims $x_m$ (unclaimed by (2)), installs $P_m^{\text{own}}$ on $T_m$, and adds $u_m$ to $B_{\text{bonus}}$. (If no unclaimed vertex exists anywhere in $V'$, the game has ended.)

On each Maker move $y \in T_i$:
- **Case 1 ($u_i$ is unassigned, i.e., $u_i \notin M_{\text{sim}} \cup B_{\text{sim}} \cup B_{\text{bonus}}$):** By (2), $y$ is the first vertex claimed in $T_i$. Breaker adds $u_i$ to $M_{\text{sim}}$ and installs the shifted pairing $P_i$ inside $T_i \setminus \{y\}$ (constructed below).
  - If $M_{\text{sim}} \cup B_{\text{sim}} = U$ (which happens when $n = |U|$ is odd and $u_i$ was the final unassigned vertex of $\mathcal{H}$!), then by (1) the simulated game on $\mathcal{H}$ is already won by Breaker ($B_{\text{sim}}$ hits every $e \in \mathcal{E}$), and Breaker executes **`free_move()`**.
  - Otherwise let $u_j := \sigma_B(M_{\text{sim}}, B_{\text{sim}}) \in U \setminus (M_{\text{sim}} \cup B_{\text{sim}})$ be Breaker's winning reply in $\mathcal{H}$. If $u_j \notin B_{\text{bonus}}$, then $T_j$ is completely untouched by (2), so Breaker claims $x_j$, installs $P_j^{\text{own}}$, and adds $u_j$ to $B_{\text{sim}}$. If $u_j \in B_{\text{bonus}}$, then Breaker already owns $x_j$ and $P_j^{\text{own}}$ by (4), so Breaker moves $u_j$ from $B_{\text{bonus}}$ to $B_{\text{sim}}$ and executes **`free_move()`**.
- **Case 2 ($u_i \in M_{\text{sim}} \cup B_{\text{sim}} \cup B_{\text{bonus}}$):** If $y$ belongs to a pair $\{y, y'\}$ in $P_i$ or $P_i^{\text{own}}$ whose partner $y'$ is still unclaimed, Breaker claims $y'$. Otherwise (either $y$ is unpaired—e.g., $y \in \{a_t, b_t\}$ inside a $P_i^{\text{own}}$ gadget—or $y'$ is already owned by Breaker), Breaker executes **`free_move()`**.

Invariants (1)–(4) hold after every Breaker turn (in particular, `free_move()` never partially touches an unassigned gadget without claiming its root $x_m$ and installing $P_m^{\text{own}}$).
- For $P_j^{\text{own}}$ (where Breaker owns $x_j$): every step-5 hyperedge contains $x_j$, every step-4 hyperedge contains $\{v_p, w_p\}$, and every step-2 hyperedge using a leaf of $T_j$ contains $\{v_{\text{leaf}}, w_{\text{leaf}}\}$ — all blocked!
- For $P_i$ (where Maker played $y \in T_i$ first; if $\deg_{\mathcal{H}}(u_i) = 0$ then $T_i = \{x_i\}$ has no step-4/5 hyperedges and $P_i = \emptyset$): start from $\{\{v_t, a_t\}, \{w_t, b_t\} : t \in V(T_i^1) \cup V(T_i^2)\}$, which hits every step-4 and step-5 hyperedge of $T_i$. If $y = x_i$, no change is needed. If $y \in \{v_t, a_t\}$ for some node $t \in T_i^\beta$, let $t_0 = r_i^\beta, t_1, \dots, t_p = t$ be the root-to-$t$ path in $T_i^\beta$; replace the $v$-pairs on this path by $\{x_i, a_{t_0}\}, \{v_{t_0}, a_{t_1}\}, \dots, \{v_{t_{p-2}}, a_{t_{p-1}}\}$, plus $\{v_{t_{p-1}}, a_{t_p}\}$ if $y = v_{t_p}$ or $\{v_{t_{p-1}}, v_{t_p}\}$ if $y = a_{t_p}$ (for $p=0$, replace $\{v_{t_0}, a_{t_0}\}$ by $\{x_i, a_{t_0}\}$ if $y = v_{t_0}$ or $\{x_i, v_{t_0}\}$ if $y = a_{t_0}$). Every pair consists of distinct unclaimed vertices in $T_i \setminus \{y\}$, and every step-4 and step-5 hyperedge on the path contains one of these shifted pairs (the others keep their original pairs). Handle $y \in \{w_t, b_t\}$ symmetrically.
Thus Maker can never complete any step-4 or step-5 hyperedge, and since $B_{\text{sim}}$ hits every $e \in \mathcal{E}$ with some $u_j$ where Breaker owns $x_j$ and protects $P_j^{\text{own}}$, every step-2 hyperedge $e^{(\varepsilon)}$ contains a leaf pair from that $T_j$ and is blocked. Breaker wins!

**Maker wins $\mathcal{H} \implies$ Maker wins $\mathcal{H}'$:** Maker maintains a winning strategy $\sigma_M$ on $\mathcal{H}$. First note a helper procedure **`claim_subtree`$(i, \beta)$** applicable whenever Maker owns $x_i$ and the tree $T_i^\beta$ (together with its $a, b$ vertices) is completely unclaimed: Maker walks $T_i^\beta$ in BFS/preorder from root $r_i^\beta$ to leaves; for each node $t$, Maker claims $v_t$ (creating the immediate $1$-move winning threat $\{x_i, v_t, a_t\}$ if $t = r_i^\beta$, or $\{v_p, w_p, v_t, a_t\}$ if $p$ is $t$'s parent where Maker already owns $v_p, w_p$; if Breaker fails to take $a_t$, Maker takes $a_t$ and wins immediately) and then claims $w_t$ (similarly forcing Breaker to take $b_t$). Each pair $(v_t, a_t)$ and $(w_t, b_t)$ consumes $1$ Maker move and $1$ Breaker move, so when `claim_subtree`$(i, \beta)$ finishes, Maker owns every leaf pair of $T_i^\beta$ and it is **Maker's turn**.
- **Phase 1 (while some $T_i$ is completely untouched):** On turn 1, Maker plays $x_{i^*}$ where $u_{i^*} = \sigma_M(\emptyset)$. On subsequent turns:
  - Whenever Breaker plays a vertex inside a completely untouched $T_i$, Maker simulates Breaker claiming $u_i$ in $\mathcal{H}$; if all $u_k$ are now assigned in the simulation, Maker enters Phase 2, and otherwise Maker claims $x_j$ for $u_j = \sigma_M(u_i)$.
  - Whenever Breaker plays inside a $T_i$ where Maker already owns $x_i$ and has not yet claimed a subtree of $T_i$, pick $\beta \in \{1, 2\}$ untouched by Breaker and run `claim_subtree`$(i, \beta)$ (if $\deg_{\mathcal{H}}(u_i) = 0$, $T_i$ has only $x_i$, so this case cannot occur). This returns the turn to Maker without advancing the simulation.
  - Whenever it is Maker's turn after a `claim_subtree` call (or after Breaker played a second move inside an already-handled $T_i$, i.e., one where Maker already completed a subtree or Breaker played first), if some $u_r$ is still unassigned in the simulation, Maker simulates Breaker claiming $u_r$ in $\mathcal{H}$ (and marks $T_r$ handled so a later Breaker move inside $T_r$ is not double-simulated): if all $u_k$ are now assigned (or $S_M$ already contains a hyperedge $e \in \mathcal{E}$), enter Phase 2; otherwise claim $x_j$ for $u_j = \sigma_M(u_r)$ (which is strictly favorable for Maker, since Breaker did not actually claim $u_r$, and $u_j$ is unassigned so $T_j$ is completely untouched). If no $u_r$ is unassigned, enter Phase 2.
- **Phase 2 (no untouched $T_i$ remains, or $S_M$ already contains some $e \in \mathcal{E}$):** Since Maker owns $x_i$ for every $u_i \in S_M$, $S_M$ contains some hyperedge $e = \{u_{i_1}, \dots, u_{i_6}\} \in \mathcal{E}$. Moreover, for each $s \in \{1, \dots, 6\}$, because Maker immediately executed `claim_subtree`$(i_s, \beta)$ the first time Breaker entered $T_{i_s}$, either one subtree $T_{i_s}^{\varepsilon_s}$ is already completely owned by Maker, or at least one subtree $T_{i_s}^{\varepsilon_s}$ is still completely unclaimed. On Maker's turn, Maker executes `claim_subtree`$(i_s, \varepsilon_s)$ for each remaining $s$ (note that if Breaker interferes with an unwalked $T_{i_s}^{3-\beta}$, Maker immediately switches to claiming $T_{i_s}^\beta$). Once all six $s$ have a completed subtree $T_{i_s}^{\varepsilon_s}$, Maker owns every vertex of the step-2 hyperedge $e^{(\varepsilon_1, \dots, \varepsilon_6)}$ and wins! $\square$

---

## Note on Verification
[verify.py](verify.py) checks with exact integer arithmetic (zero floats, standard library only, internal AST self-audit):
1. **Suite 1 (Part I structure & trivial cases):** $B_{3,3}$ ($11$v, $18$e, connected, bipartite, $\Delta=6$), full bipartite reduction on Slany's example formula $F = (x_1 \lor x_4) \land (x_2 \lor x_3) \land (x_2 \lor x_4)$ plus both trivial cases ($m=0$ for `\gramsey`/`\gramseyplus` and `\gmisereramsey`; empty clause $B_{3,3}$ with $17$ red edges verified across all three games including zero legal `\gramseyplus` subsets for Red), explicit $2$-coloring of $G$, exact $K_{3,3}$-rigidity (all internal/non-hub vertices have degree $3$, $3$-core after removing them is empty), zero initial $B_{3,3}$, and exact forbidden-pair matrix matching Claim I.1(2).
2. **Suite 2 (Part I exhaustive minimax & invariant check):** Exhaustive verification of Red's and Green's exact strategies in `\gramsey`, `\gmisereramsey`, and `\gramseyplus` (including all legal multi-edge moves $|S| \ge 2$ and runtime assertions of Green's Normal-Mode Invariants (1)–(4) at every reachable state) on $n=2$, $n=3$, and $n=4$ formulas (including $F = x_0 \land (x_1 \lor x_2) \land (x_1 \lor x_3) \land (x_2 \lor x_3)$).
3. **Suite 3 (Part II structure & brute-force rigidity):** Fixed $A_{12}$ ($140$v, $192$e, connected, bipartite, exact degree multiset, $\Delta = 4$), full reduction from a max-degree-$5$, rank-$12$ `G_POS-DNF` instance (including a $12$-literal disjunct, a padded $5$-literal disjunct, a variable appearing in $5$ disjuncts), explicit $2$-coloring proving **$G$ bipartite**, **$\Delta(G) = 11$**, independent brute-force enumeration of every $K_{3,3}$ and $Q_3$ subgraph in $G$ confirming Claim II.1, exact Claim II.3 distance $\ge 6 > 4$, explicit embedding $A_{12} \hookrightarrow G_R$, and negative control.
4. **Suite 4 (Appendix A degree-reduction gadget & Breaker free-move invariant):** Concrete check of the full binary-tree transformation ($2 k_{i,\beta} - 1$ nodes) from $6$-uniform Maker-Breaker on an odd-$|U|$ instance with an isolated vertex $\deg_{\mathcal{H}}(u_i) = 0$ (checking `rank <= 12`, `max degree <= 5`, exact leaf-pair counts, Breaker's shifted pairing covering every step-4 and step-5 hyperedge for every possible first Maker vertex $y \in T_i$, and adversarial simulation of Breaker's `free_move()` / `B_bonus` strategy confirming all invariants (1)–(4) hold).
5. **Suite 5 (AST self-audit):** Verifies zero `float`/`complex` constants, zero `ast.Div`, zero `ast.Pow`, and stdlib-only imports.
