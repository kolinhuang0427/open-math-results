# Proof: `COALITION-BETTER-ALWAYS` with Ties is `NP`-Complete

## 1. Theorem Statement

Let $G = (\mathcal{A} \cup \mathcal{P}, E)$ be a one-sided preference instance where preference lists may contain ties, augmented as in `[AIKM07]` and Nasre (`full-version.tex` L254–257) with a unique last-resort post $\ell(a)$ at the end of each agent $a$'s list so that every agent is matched in every popular matching. Recall the partition $\mathcal{A} = \mathcal{A}_f \cup \mathcal{A}_s \cup \mathcal{A}_{f/s}$ from `cheating-prelims.tex`:
- $\mathcal{A}_f$: matched to a true rank-1 post in every popular matching of $G$;
- $\mathcal{A}_s$: matched to a non-rank-1 post (specifically in $s_G(a)$) in every popular matching of $G$;
- $\mathcal{A}_{f/s}$: matched to a true rank-1 post in some popular matching of $G$ and to a non-rank-1 post in another.

Define **`COALITION-BETTER-ALWAYS`** (with ties): given an instance $G$ admitting a popular matching and a coalition $K \subseteq \mathcal{A}$ with $|K| \ge 2$, decide whether there exists a profile of falsified preference lists $(L'_a)_{a \in K}$ (with $L_b$ unchanged for all $b \in \mathcal{A} \setminus K$) yielding an instance $H$ such that:
0. $H$ admits at least one popular matching;
1. *(condition (i))* for every $a \in K$ and every popular matching $M$ in $H$, $M(a) \succeq_a p_a^*$, where $p_a^*$ is any most-preferred post $a$ receives in a popular matching of $G$;
2. *(condition (ii))* for every $a \in K$ whose $p_a^*$ is not in $a$'s true rank-1 tier, some popular matching $M_a$ in $H$ satisfies $M_a(a) \succ_a p_a^*$.

Note that for $a \in \mathcal{A}_{f/s}$, condition (i) requires every popular matching in $H$ to match $a$ to a true rank-1 post (strictly improving over $G$, where some popular matching did not); for $a \in \mathcal{A}_s$, conditions (i)–(ii) require every popular matching in $H$ to match $a$ at least as well as $s_G(a)$ and some popular matching in $H$ to match $a$ strictly better than $s_G(a)$.

**Theorem 1.** `COALITION-BETTER-ALWAYS` with ties is **`NP`-complete**. Moreover, `NP`-hardness holds even when:
- every member of $K$ belongs to $\mathcal{A}_s \cup \mathcal{A}_{f/s}$ (no $\mathcal{A}_f$ helpers),
- in YES-instances, every $a \in K$ uses a strict preference list of length $2$ containing only posts from $a$'s true preference list, and
- in NO-instances, no valid falsification exists even if coalition members may submit arbitrary preference lists with arbitrary ties over all of $\mathcal{P} \cup \{\ell(a)\}$.

---

## 2. Preliminaries and Exact Popularity Oracle (`NP` Membership)

Let $H = (\mathcal{A} \cup \mathcal{P}, E_H)$ be any instance (with unique last-resort posts $\ell(a)$ appended to each list). Let $H_1 = (\mathcal{A} \cup \mathcal{P}, E_1(H))$ be the bipartite graph on rank-1 edges of $H$, and let $(\mathcal{O}_1(H), \mathcal{E}_1(H), \mathcal{U}_1(H))$ be its Dulmage–Mendelsohn partition (`full-version.tex` Lemma 1, `[GGL95new]`, `[IKMMP04]`):
- **DM(a):** $\mathcal{E}_1, \mathcal{O}_1, \mathcal{U}_1$ are pairwise disjoint and independent of the maximum matching $M_1$ of $H_1$.
- **DM(b):** In every maximum matching of $H_1$, every vertex in $\mathcal{O}_1$ is matched to a vertex in $\mathcal{E}_1$, and every vertex in $\mathcal{U}_1$ is matched to a vertex in $\mathcal{U}_1$. The size of a maximum matching is $|\mathcal{O}_1| + |\mathcal{U}_1|/2$.
- **DM(c):** No edge of $H_1$ joins a vertex in $\mathcal{E}_1$ to a vertex in $\mathcal{E}_1 \cup \mathcal{U}_1$.

For each $a \in \mathcal{A}$, $f_H(a)$ is $a$'s rank-1 tier in $H$ and $s_H(a)$ is $a$'s most-preferred tier in $H$ having non-empty intersection with $\mathcal{E}_1(H)$, intersected with $\mathcal{E}_1(H)$ (always non-empty because $\ell(a)$ is isolated in $H_1$ and hence in $\mathcal{E}_1(H)$, unless $f_H(a) = \{\ell(a)\}$ in which case $s_H(a) = \{\ell(a)\}$). By `[AIKM07]` Theorem 1 (`full-version.tex` L265–273), a matching $M$ is popular in $H$ iff:
1. $M \cap E_1(H)$ is a maximum matching of $H_1$, and
2. for every $a \in \mathcal{A}$, $M(a) \in f_H(a) \cup s_H(a)$.

**Lemma 1 (Exact constrained popularity test in polynomial time).** Let $H$ be an instance with partition $(\mathcal{O}_1, \mathcal{E}_1, \mathcal{U}_1)$ of $H_1$, and write $\mathcal{O}_A = \mathcal{O}_1 \cap \mathcal{A}$, $\mathcal{E}_A = \mathcal{E}_1 \cap \mathcal{A}$, $\mathcal{U}_A = \mathcal{U}_1 \cap \mathcal{A}$, and similarly $\mathcal{O}_P, \mathcal{E}_P, \mathcal{U}_P$. Define the reduced bipartite graph $H^* = (\mathcal{A} \cup \mathcal{P}, E^*)$ with neighborhoods:
- for $a \in \mathcal{O}_A$: $N_{H^*}(a) = f_H(a) \cap \mathcal{E}_P$;
- for $a \in \mathcal{U}_A$: $N_{H^*}(a) = f_H(a) \cap \mathcal{U}_P$;
- for $a \in \mathcal{E}_A$: $N_{H^*}(a) = (f_H(a) \cap \mathcal{O}_P) \cup s_H(a)$.

For any subset of agents with allowed-post constraints $F \subseteq E^*$ (writing $H^*_F = (\mathcal{A} \cup \mathcal{P}, F)$), there exists a popular matching $M \subseteq F$ in $H$ iff:
(a) $H^*_F$ has an $\mathcal{A}$-complete matching, AND
(b) the subgraph of $H^*_F$ on $(\mathcal{E}_A, \mathcal{O}_P)$ (which uses only rank-1 edges, since $s_H(a) \subseteq \mathcal{E}_P$ is disjoint from $\mathcal{O}_P$) has an $\mathcal{O}_P$-complete matching.

*Proof.* First observe that a matching $M$ in $H$ is popular iff $M \subseteq E^*$ and $M$ covers both $\mathcal{A}$ and $\mathcal{O}_P$. Indeed, by DM(b) and DM(c), an $\mathcal{A}$-complete matching $M$ has $M \cap E_1(H)$ maximum in $H_1$ iff every $a \in \mathcal{O}_A$ is matched in $H_1$ to $\mathcal{E}_P$, every $a \in \mathcal{U}_A$ is matched in $H_1$ to $\mathcal{U}_P$ (which forces $|\mathcal{U}_A| = |\mathcal{U}_P|$ and saturates $\mathcal{U}_P$), and every $p \in \mathcal{O}_P$ is matched in $H_1$ to $\mathcal{E}_A$. (Note that for $a \in \mathcal{O}_A \cup \mathcal{U}_A$, matching $a$ to $s_H(a)$ cannot occur in a maximum matching of $H_1$ unless $s_H(a) \subseteq f_H(a) \cap \mathcal{E}_P$, which is already included in $f_H(a) \cap \mathcal{E}_P$.) Conversely, any matching $M \subseteq E^*$ covering $\mathcal{A} \cup \mathcal{O}_P$ matches all of $\mathcal{O}_A$, $\mathcal{U}_A$, and $\mathcal{O}_P$ along $E_1(H)$-edges (since $N_{H^*}(\mathcal{O}_P) \subseteq \mathcal{E}_A$ uses only $f_H$-edges). Because DM(b) matches $\mathcal{U}_1$ perfectly in $H_1$ (a bipartite graph), $|\mathcal{U}_A| = |\mathcal{U}_P| = |\mathcal{U}_1|/2$. Thus $|M \cap E_1(H)| \ge |\mathcal{O}_A| + |\mathcal{O}_P| + |\mathcal{U}_A| = |\mathcal{O}_1| + |\mathcal{U}_1|/2$, so $M \cap E_1(H)$ is a maximum matching of $H_1$, and $M$ satisfies both (1) and (2) of `[AIKM07]` Theorem 1.

Now, for any $F \subseteq E^*$, by the Mendelsohn–Dulmage theorem, a bipartite graph $H^*_F$ on $(\mathcal{A}, \mathcal{P})$ has a matching covering both $\mathcal{A}$ and $\mathcal{O}_P$ iff it has a matching covering $\mathcal{A}$ and a matching covering $\mathcal{O}_P$. Since $N_{H^*}(\mathcal{O}_P) \subseteq \mathcal{E}_A$, the latter is exactly condition (b). $\blacksquare$

**Corollary (`NP` membership).** `COALITION-BETTER-ALWAYS` (both with ties and with strict lists) lies in `NP`.
*Proof.* First compute the partition $\mathcal{A}_f, \mathcal{A}_s, \mathcal{A}_{f/s}$ and $p_a^*$ for each $a \in K$ in polynomial time using Lemma 1 (or Nasre's $O(\sqrt{n}m)$ switching graph): $a$ can match to $p \in \mathcal{P}$ in some popular matching of $G$ iff Lemma 1 returns YES with $a$'s allowed set restricted to $\{p\}$. Given a witness profile $(L'_a)_{a \in K}$ (polynomial size: each list orders a subset of $\mathcal{P} \cup \{\ell(a)\}$), construct $H$ and apply Lemma 1 in polynomial time to verify:
- (0) $H$ admits a popular matching ($F = E^*$);
- (i) for each $a \in K$, Lemma 1 returns NO when $a$'s allowed set is restricted to $\{p : p \prec_a p_a^*\}$;
- (ii) for each $a \in K$ whose $p_a^*$ is not in $a$'s true rank-1 tier, Lemma 1 returns YES when $a$'s allowed set is restricted to $\{p : p \succ_a p_a^*\}$.
All checks run in polynomial time (via Hopcroft–Karp). $\blacksquare$

---

## 3. Polynomial-Time Reduction from `3-SAT`

Let $\phi$ be a `3-SAT` formula on variables $x_1, \dots, x_n$ ($n \ge 1$) and clauses $C_1, \dots, C_m$ ($m \ge 1$), where each clause $C_j = (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$ has $3$ literals (the construction works verbatim for any clause size $\ge 1$).

Set the coalition size $k := 5n + m \ge 6$ and the blocker padding parameter
$$B := k + 1.$$

We write a preference list as a sequence of tiers separated by commas, with tied posts inside braces $\{ \dots \}$ and singleton tiers written without braces. Unique last-resort posts $\ell(u)$ are implicitly appended at the end of every agent's list.

### 3.1 Unbreakable Blocker Gadget

Given a tag $\tau$ and a dominant post $d_\tau$, an **unbreakable blocker** $\mathrm{Blk}(\tau, d_\tau)$ creates $B$ fresh posts $\mathrm{by}_{\tau,0}, \dots, \mathrm{by}_{\tau,B-1}$ and two truthful agents $u^1_\tau, u^2_\tau$ with the **strict** preference list:
$$u^1_\tau, u^2_\tau : d_\tau,\; \mathrm{by}_{\tau,0},\; \mathrm{by}_{\tau,1},\; \dots,\; \mathrm{by}_{\tau,B-1}.$$

**Lemma 2 (Unbreakable Blocker Lemma).** Let $H$ be any instance obtained from $G$ by modifying only the preference lists of agents in $K$ (arbitrarily, including arbitrary ties over all of $\mathcal{P} \cup \{\ell(a)\}$). For every blocker $\mathrm{Blk}(\tau, d_\tau)$:
1. $d_\tau \in \mathcal{O}_1(H)$ and $u^1_\tau, u^2_\tau \in \mathcal{E}_1(H)$.
2. There exists a unique minimum index $t^*_\tau \in \{0, \dots, B-1\}$ such that $\mathrm{by}_{\tau, t^*_\tau} \in \mathcal{E}_1(H)$, and $s_H(u^1_\tau) = s_H(u^2_\tau) = \{\mathrm{by}_{\tau, t^*_\tau}\}$.
3. In every popular matching $M$ of $H$, $M$ maps $\{u^1_\tau, u^2_\tau\}$ bijectively onto $\{d_\tau, \mathrm{by}_{\tau, t^*_\tau}\}$. Consequently, no agent outside $\{u^1_\tau, u^2_\tau\}$ can be matched to $d_\tau$ or to $\mathrm{by}_{\tau, t^*_\tau}$ in $M$.

*Proof.*
1. In $H_1$, both $u^1_\tau$ and $u^2_\tau$ have degree $1$, incident only to $d_\tau$. In any maximum matching $M_1$ of $H_1$, at least one of $u^1_\tau, u^2_\tau$ is unmatched and hence lies in $\mathcal{E}_1(H)$. By DM(c), its neighbor $d_\tau$ must lie in $\mathcal{O}_1(H)$. By DM(b), $d_\tau$ is matched in $M_1$; the other of $\{u^1_\tau, u^2_\tau\}$ (if matched to $d_\tau$) has an alternating path of length $2$ from the unmatched one, so both $u^1_\tau, u^2_\tau \in \mathcal{E}_1(H)$.
2. None of the $B$ posts $S_\tau := \{\mathrm{by}_{\tau,0}, \dots, \mathrm{by}_{\tau,B-1}\}$ appears in the rank-1 tier of any truthful agent $a \in \mathcal{A} \setminus K$. Thus in $H_1$, every edge incident to $S_\tau$ is incident to some agent in $K$. Since $|S_\tau| = B = |K| + 1 > |K|$, in any maximum matching $M_1$ of $H_1$ at least one post in $S_\tau$ is unmatched and therefore belongs to $\mathcal{E}_1(H)$. Let $t^*_\tau$ be the smallest index with $\mathrm{by}_{\tau, t^*_\tau} \in \mathcal{E}_1(H)$. Because the list of $u^1_\tau, u^2_\tau$ is strictly ordered, $s_H(u^1_\tau) = s_H(u^2_\tau) = \{\mathrm{by}_{\tau, t^*_\tau}\}$.
3. By `[AIKM07]` Theorem 1, every popular matching $M$ of $H$ satisfies $M(u^1_\tau), M(u^2_\tau) \in \{d_\tau, \mathrm{by}_{\tau, t^*_\tau}\}$. Since $|\{u^1_\tau, u^2_\tau\}| = |\{d_\tau, \mathrm{by}_{\tau, t^*_\tau}\}| = 2$, $M$ matches $\{u^1_\tau, u^2_\tau\}$ bijectively onto $\{d_\tau, \mathrm{by}_{\tau, t^*_\tau}\}$. $\blacksquare$

### 3.2 Variable Gadgets

For each variable $i \in \{1, \dots, n\}$, create:
- Literal posts: for each $s \in \{T, F\}$, five fresh posts $x_{i,s}, x'_{i,s}, p_{i,s}, g^t_{i,s}, g^s_{i,s}$, and two truthful agents:
  $$t_{i,s} : \{x_{i,s}, x'_{i,s}, p_{i,s}\},\; g^t_{i,s} \qquad s_{i,s} : \{x_{i,s}, x'_{i,s}\},\; g^s_{i,s}.$$
  Write $P_i := \{x_{i,T}, x'_{i,T}, x_{i,F}, x'_{i,F}\}$ and $Q_i := P_i \cup \{p_{i,T}, p_{i,F}\}$.
- Enforcer posts and blocker: fresh posts $m_i, m'_i, d^z_i, d'^{z}_i, \mathrm{pr}_i$ and an unbreakable blocker $\mathrm{Blk}(r_i, \mathrm{pr}_i)$ with blocking posts $\mathrm{by}_{r_i,0}, \dots, \mathrm{by}_{r_i,B-1}$.
- One truthful enforcer agent:
  $$r_i : \{m_i, m'_i\},\; \{x_{i,T}, x_{i,F}\},\; \mathrm{by}_{r_i,0},\; \mathrm{by}_{r_i,1},\; \dots,\; \mathrm{by}_{r_i,B-1}.$$
- Two coalition enforcer-triggers ($a''_i, a'''_i \in K$):
  $$a''_i : m_i,\; d^z_i,\; \mathrm{by}_{r_i,0} \qquad a'''_i : m'_i,\; d'^z_i,\; \mathrm{by}_{r_i,0}.$$
- Helper-free $\mathcal{A}_{f/s}$ posts and truthful anchor: fresh posts $\mathrm{fa}_i, g^w_i, g^b_i, g^a_i, g^{a'}_i$, one truthful agent:
  $$w_i : \mathrm{fa}_i,\; g^w_i,$$
  and three coalition variable-selector agents ($a_i, a'_i, b_i \in K$):
  $$b_i : \{\mathrm{fa}_i\} \cup P_i,\; g^b_i,\; \mathrm{by}_{r_i,0} \qquad a_i : P_i,\; g^a_i,\; \mathrm{by}_{r_i,0} \qquad a'_i : P_i,\; g^{a'}_i,\; \mathrm{by}_{r_i,0}.$$

### 3.3 Clause Gadgets

For each clause $j \in \{1, \dots, m\}$ with literals $\ell_{j,1}, \dots, \ell_{j,r}$ ($r = 3$):
- For each occurrence $\ell_{j,\iota}$ ($\iota \in \{1, \dots, r\}$), let $i = \mathrm{var}(\ell_{j,\iota})$ and let $s = T$ if $\ell_{j,\iota} = x_i$ and $s = F$ if $\ell_{j,\iota} = \bar{x}_i$. Create two fresh posts $q_{j,\iota}, g^e_{j,\iota}$ and one truthful agent:
  $$e_{j,\iota} : \{q_{j,\iota}, p_{i,s}\},\; g^e_{j,\iota}.$$
- Create fresh posts $\mathrm{dc}_j, z^c_j$ and an unbreakable blocker $\mathrm{Blk}(c_j, \mathrm{dc}_j)$.
- Create one coalition clause agent ($c_j \in K$):
  $$c_j : \mathrm{dc}_j,\; \{q_{j,1}, \dots, q_{j,r}\},\; z^c_j.$$

### 3.4 Coalition and Size

The coalition is
$$K := \bigcup_{i=1}^n \{a_i, a'_i, b_i, a''_i, a'''_i\} \;\cup\; \{c_1, \dots, c_m\},$$
of size $|K| = 5n + m = k$. The number of agents and posts is $O((n+m)^2)$, and every preference list has length $O(n+m)$, so $G$ and $K$ are constructed in polynomial time.

---

## 4. Properties of the Truthful Instance $G$

We verify that $G$ admits a popular matching and determine the exact classification of every agent in $K$:

1. **Blockers:** For every $\tau \in \{r_1,\dots,r_n, c_1,\dots,c_m\}$, all $\mathrm{by}_{\tau,t}$ are isolated in $G_1$ and thus in $\mathcal{E}_1(G)$. Hence $t^*_\tau = 0$, $d_\tau \in \mathcal{O}_1(G)$, $u^1_\tau, u^2_\tau \in \mathcal{E}_1(G)$, and $s_G(u^1_\tau) = s_G(u^2_\tau) = \{\mathrm{by}_{\tau,0}\}$.
2. **Enforcer component $\{r_i, a''_i, a'''_i\}$:** In $G_1$ this is a path $a''_i - m_i - r_i - m'_i - a'''_i$, so $m_i, m'_i \in \mathcal{O}_1(G)$ and $r_i, a''_i, a'''_i \in \mathcal{E}_1(G)$. The posts $d^z_i, d'^z_i$ are isolated ($\in \mathcal{E}_1(G)$), so $s_G(a''_i) = \{d^z_i\}$, $s_G(a'''_i) = \{d'^z_i\}$, and $s_G(r_i) \subseteq \{x_{i,T}, x_{i,F}, \mathrm{by}_{r_i,0}\}$ (in fact $s_G(r_i) = \{\mathrm{by}_{r_i,0}\}$ by item 3 below).
3. **Variable-clause component for variable $i$:** Consider the connected component $\Gamma_i$ of $G_1$ containing $Q_i \cup \{\mathrm{fa}_i\}$. Its agents are $\{w_i, b_i, a_i, a'_i, s_{i,T}, s_{i,F}, t_{i,T}, t_{i,F}\}$ plus the $d_i$ agents $e_{j,\iota}$ referencing variable $i$; its posts are $Q_i \cup \{\mathrm{fa}_i\}$ ($7$ posts) plus the $d_i$ corresponding posts $q_{j,\iota}$.
   Consider the matching $M^{(i)}_1$ of size $7 + d_i$:
   $$b_i - \mathrm{fa}_i,\quad a_i - x_{i,T},\quad s_{i,T} - x'_{i,T},\quad t_{i,T} - p_{i,T},\quad a'_i - x_{i,F},\quad s_{i,F} - x'_{i,F},\quad t_{i,F} - p_{i,F},$$
   and $e_{j,\iota} - q_{j,\iota}$ for all $d_i$ occurrences. This is a maximum matching of $\Gamma_i$: every post in $\Gamma_i$ is matched, leaving only $w_i$ unmatched!
   - Starting from $w_i$, alternating paths reach precisely the $6$ agents $S_i := \{w_i, b_i, a_i, a'_i, s_{i,T}, s_{i,F}\}$ (which can each be left unmatched by rearranging inside $P_i \cup \{\mathrm{fa}_i\}$) and the $5$ posts $P_i \cup \{\mathrm{fa}_i\}$: e.g., $w_i - \mathrm{fa}_i = b_i - x_{i,T} = a_i - x'_{i,T} = s_{i,T}$ and similarly $b_i - x_{i,F} = a'_i - x'_{i,F} = s_{i,F}$.
   - None of $\{t_{i,T}, t_{i,F}, p_{i,T}, p_{i,F}\}$ or the $d_i$ pairs $\{e_{j,\iota}, q_{j,\iota}\}$ is reachable from $w_i$ by an alternating path in $M^{(i)}_1$ (their only edges to $P_i$ enter $\mathcal{O}_1(G)$ via $t_{i,s}$, and the $M^{(i)}_1$-partner of $t_{i,s}$ is $p_{i,s}$, which has no edges to $P_i$).
   - To confirm there is no other unmatched vertex or alternating path: since $M^{(i)}_1$ saturates all posts in $\Gamma_i$ and leaves only $w_i$ unmatched, the reachable set from $w_i$ is closed under taking all $G_1$-neighbors of an $\mathcal{A}$-vertex and the $M^{(i)}_1$-partner of a $\mathcal{P}$-vertex. From $S_i$, all $G_1$-neighbors are $P_i \cup \{\mathrm{fa}_i\}$, whose $M^{(i)}_1$-partners are $\{b_i, a_i, s_{i,T}, a'_i, s_{i,F}\} \subseteq S_i$. Hence:
     $$\mathcal{E}_1(G) \cap \Gamma_i = S_i, \qquad \mathcal{O}_1(G) \cap \Gamma_i = P_i \cup \{\mathrm{fa}_i\},$$
     $$\mathcal{U}_1(G) \cap \Gamma_i = \{t_{i,T}, t_{i,F}, p_{i,T}, p_{i,F}\} \cup \bigcup_{\text{var}=i} \{e_{j,\iota}, q_{j,\iota}\}.$$
   - Consequently, $s_G(r_i) = \{\mathrm{by}_{r_i,0}\}$, $s_G(w_i) = \{g^w_i\}$, $s_G(b_i) = \{g^b_i\}$, $s_G(a_i) = \{g^a_i\}$, $s_G(a'_i) = \{g^{a'}_i\}$, $s_G(s_{i,s}) = \{g^s_{i,s}\}$.
4. **Clause agents:** Since every $q_{j,\iota} \in \mathcal{U}_1(G)$ and $z^c_j$ is isolated ($\in \mathcal{E}_1(G)$), we have $s_G(c_j) = \{z^c_j\}$ for every $j$. Also $\mathrm{dc}_j \in \mathcal{O}_1(G)$ is saturated by $\{u^1_{c_j}, u^2_{c_j}\}$ (Lemma 2), so $c_j$ can never receive $\mathrm{dc}_j$ in $G$.
5. **Popular matchings in $G$ and agent classification:**
   - Every base matching matches $u^1_\tau - d_\tau$, $u^2_\tau - \mathrm{by}_{\tau,0}$, $c_j - z^c_j$, $t_{i,s} - p_{i,s}$, $e_{j,\iota} - q_{j,\iota}$, and on each enforcer/variable component picks one agent of $\{r_i, a''_i, a'''_i\}$ (resp. $S_i$) to receive its $s_G$-post:
     - On $\{r_i, a''_i, a'''_i\}$: both $(r_i - m_i, a''_i - d^z_i, a'''_i - m'_i)$ and $(r_i - m'_i, a''_i - m_i, a'''_i - d'^z_i)$ are valid, so **$a''_i, a'''_i \in \mathcal{A}_{f/s}$** with $p^*_{a''_i} = m_i$ and $p^*_{a'''_i} = m'_i$.
     - On $S_i$:
       - $(w_i - g^w_i, b_i - \mathrm{fa}_i, a_i - x_{i,T}, s_{i,T} - x'_{i,T}, a'_i - x_{i,F}, s_{i,F} - x'_{i,F})$ gives $b_i, a_i, a'_i$ rank-1 posts;
       - $(w_i - \mathrm{fa}_i, b_i - g^b_i, a_i - x_{i,T}, s_{i,T} - x'_{i,T}, a'_i - x_{i,F}, s_{i,F} - x'_{i,F})$ gives $b_i$ its non-rank-1 post $g^b_i$;
       - $(w_i - \mathrm{fa}_i, b_i - x_{i,T}, a_i - g^a_i, s_{i,T} - x'_{i,T}, a'_i - x_{i,F}, s_{i,F} - x'_{i,F})$ gives $a_i$ its non-rank-1 post $g^a_i$;
       - $(w_i - \mathrm{fa}_i, b_i - x_{i,F}, a_i - x_{i,T}, s_{i,T} - x'_{i,T}, a'_i - g^{a'}_i, s_{i,F} - x'_{i,F})$ gives $a'_i$ its non-rank-1 post $g^{a'}_i$.
       Hence **$a_i, a'_i, b_i \in \mathcal{A}_{f/s}$** with $p^*_{a_i} = p^*_{a'_i} = P_i$ and $p^*_{b_i} = \{\mathrm{fa}_i\} \cup P_i$.
     - Since $c_j$ can never match to $\mathrm{dc}_j$ and matches to $z^c_j$ in all of the above matchings, **$c_j \in \mathcal{A}_s$** with $p^*_{c_j} = z^c_j$.

Thus $G$ admits a popular matching, and $K \subseteq \mathcal{A}_{f/s} \cup \mathcal{A}_s$ (zero $\mathcal{A}_f$ helpers).

---

## 5. Completeness ($\phi$ satisfiable $\implies$ YES-instance)

Suppose $\alpha : \{x_1,\dots,x_n\} \to \{T, F\}$ satisfies $\phi$. For each clause $C_j$, fix one literal index $\iota_j$ such that $\ell_{j,\iota_j}$ evaluates to $T$ under $\alpha$. Define the falsified strict length-2 preference lists for $K$ (using only posts from each agent's true list in $G$):
- For each $i \in \{1,\dots,n\}$, letting $s_i := \alpha(x_i) \in \{T, F\}$:
  $$a_i : x_{i,s_i},\; \mathrm{by}_{r_i,0}, \qquad a'_i : x'_{i,s_i},\; \mathrm{by}_{r_i,0}, \qquad b_i : \mathrm{fa}_i,\; \mathrm{by}_{r_i,0},$$
  $$a''_i : m_i,\; \mathrm{by}_{r_i,0}, \qquad a'''_i : m'_i,\; \mathrm{by}_{r_i,0}.$$
- For each $j \in \{1,\dots,m\}$:
  $$c_j : q_{j,\iota_j},\; z^c_j.$$

Let $H$ be the resulting instance.

### 5.1 Partition $(\mathcal{O}_1(H), \mathcal{E}_1(H), \mathcal{U}_1(H))$ of $H_1$

The rank-1 graph $H_1$ decomposes into pairwise disjoint connected components:
1. **Isolated posts:** all $g^t_{i,s}, g^s_{i,s}, g^w_i, g^e_{j,\iota}, z^c_j, \mathrm{by}_{\tau,t}$, plus unused $d^z_i, d'^z_i, g^a_i, g^{a'}_i, g^b_i$. All lie in $\mathcal{E}_1(H)$.
2. **Blockers:** $\{u^1_\tau, u^2_\tau, d_\tau\}$ with $d_\tau \in \mathcal{O}_1(H)$, $u^1_\tau, u^2_\tau \in \mathcal{E}_1(H)$, and $s_H(u^1_\tau) = s_H(u^2_\tau) = \{\mathrm{by}_{\tau,0}\}$.
3. **Anchors:** $\{w_i, b_i, \mathrm{fa}_i\}$ with $\mathrm{fa}_i \in \mathcal{O}_1(H)$, $w_i, b_i \in \mathcal{E}_1(H)$, $s_H(w_i) = \{g^w_i\}$, $s_H(b_i) = \{\mathrm{by}_{r_i,0}\}$.
4. **Enforcers:** $\{a''_i, a'''_i, r_i, m_i, m'_i\}$ with $m_i, m'_i \in \mathcal{O}_1(H)$, $a''_i, a'''_i, r_i \in \mathcal{E}_1(H)$, $s_H(a''_i) = s_H(a'''_i) = \{\mathrm{by}_{r_i,0}\}$.
5. **False-literal component $\Phi_{i,\bar{s}_i}$** (where $\bar{s}_i$ is the negation of $s_i = \alpha(x_i)$): consists of $t_{i,\bar{s}_i}, s_{i,\bar{s}_i}$, posts $\{x_{i,\bar{s}_i}, x'_{i,\bar{s}_i}, p_{i,\bar{s}_i}\}$, and all occurrences $e_{j,\iota}, q_{j,\iota}$ referencing $(i, \bar{s}_i)$ (note NO $c_j$ is adjacent to any such $q_{j,\iota}$, because $\ell_{j,\iota_j}$ evaluates to $T$ under $\alpha$).
   The matching $s_{i,\bar{s}_i} - x'_{i,\bar{s}_i}$, $t_{i,\bar{s}_i} - p_{i,\bar{s}_i}$, and $e_{j,\iota} - q_{j,\iota}$ leaves only $x_{i,\bar{s}_i}$ unmatched and covers all agents. Alternating paths from $x_{i,\bar{s}_i}$ reach $s_{i,\bar{s}_i} - x'_{i,\bar{s}_i}$ and $t_{i,\bar{s}_i} - p_{i,\bar{s}_i} - e_{j,\iota} - q_{j,\iota}$. Hence every post of $\Phi_{i,\bar{s}_i}$ (including $x_{i,\bar{s}_i}$) lies in $\mathcal{E}_1(H)$, and every agent of $\Phi_{i,\bar{s}_i}$ lies in $\mathcal{O}_1(H)$.
6. **True-literal component $\Theta_{i,s_i}$:** consists of $a_i, a'_i, t_{i,s_i}, s_{i,s_i}$, posts $\{x_{i,s_i}, x'_{i,s_i}, p_{i,s_i}\}$, all occurrences $e_{j,\iota}, q_{j,\iota}$ referencing $(i, s_i)$, and the set $W_i := \{c_j : \mathrm{var}(\ell_{j,\iota_j}) = i\}$ of clause agents whose chosen literal is $(i, s_i)$.
   The matching $M_1^{\Theta}$ given by $a_i - x_{i,s_i}$, $a'_i - x'_{i,s_i}$, $t_{i,s_i} - p_{i,s_i}$, and $e_{j,\iota} - q_{j,\iota}$ covers all posts of $\Theta_{i,s_i}$ and leaves $s_{i,s_i}$ and all $c_j \in W_i$ unmatched.
   - If $W_i = \emptyset$: alternating paths from $s_{i,s_i}$ reach $\{x_{i,s_i}, x'_{i,s_i}\} \subseteq \mathcal{O}_1(H)$ and $\{s_{i,s_i}, a_i, a'_i\} \subseteq \mathcal{E}_1(H)$, while $\{t_{i,s_i}, p_{i,s_i}\}$ and all $\{e_{j,\iota}, q_{j,\iota}\}$ in $\Theta_{i,s_i}$ lie in $\mathcal{U}_1(H)$.
   - If $W_i \ne \emptyset$: alternating paths from any $c_j \in W_i$ reach $q_{j,\iota_j} - e_{j,\iota_j} - p_{i,s_i} - t_{i,s_i} - \{x_{i,s_i}, x'_{i,s_i}\} - \{a_i, a'_i\}$ and from $p_{i,s_i}$ reach all other $e_{j',\iota'} - q_{j',\iota'}$ in $\Theta_{i,s_i}$. Thus every post of $\Theta_{i,s_i}$ lies in $\mathcal{O}_1(H)$ and every agent of $\Theta_{i,s_i}$ lies in $\mathcal{E}_1(H)$.
   In both cases, $x_{i,s_i} \in \mathcal{O}_1(H)$ and $x_{i,\bar{s}_i} \in \mathcal{E}_1(H)$, so **$s_H(r_i) = \{x_{i,\bar{s}_i}\}$**. Also $s_H(a_i) = s_H(a'_i) = \{\mathrm{by}_{r_i,0}\}$, $s_H(s_{i,s_i}) = \{g^s_{i,s_i}\}$, $s_H(t_{i,s_i}) = \{g^t_{i,s_i}\}$, and $s_H(c_j) = \{z^c_j\}$ for all $c_j \in W_i$.

### 5.2 Verification of Conditions (0), (i), and (ii)

Define the base matching $M_0$ of $H$:
- Blockers: $u^1_\tau - d_\tau$, $u^2_\tau - \mathrm{by}_{\tau,0}$.
- Anchors: $b_i - \mathrm{fa}_i$, $w_i - g^w_i$.
- Enforcers: $a''_i - m_i$, $a'''_i - m'_i$, $r_i - x_{i,\bar{s}_i}$.
- False-literal components $\Phi_{i,\bar{s}_i}$: $s_{i,\bar{s}_i} - x'_{i,\bar{s}_i}$, $t_{i,\bar{s}_i} - p_{i,\bar{s}_i}$, $e_{j,\iota} - q_{j,\iota}$.
- True-literal components $\Theta_{i,s_i}$: $a_i - x_{i,s_i}$, $a'_i - x'_{i,s_i}$, $s_{i,s_i} - g^s_{i,s_i}$, $t_{i,s_i} - p_{i,s_i}$, $e_{j,\iota} - q_{j,\iota}$, and $c_j - z^c_j$ for all $c_j \in W_i$.

Every agent is matched to a post in $f_H(a) \cup s_H(a)$, and $M_0 \cap E_1(H)$ matches every post in $\mathcal{O}_1(H)$ and every vertex in $\mathcal{U}_1(H)$ (it equals the union of the maximum matchings on each component above), so $M_0$ is popular in $H$ by `[AIKM07]` Theorem 1. This proves **(0)**.

For **(i)**: By Lemma 2, in every popular matching $M$ of $H$, the posts $\mathrm{by}_{r_i,0}$ are occupied by $u^2_{r_i}$. Since $f_H(a) \cup s_H(a) = \{\text{chosen rank-1}, \mathrm{by}_{r_i,0}\}$ for each $a \in \{a_i, a'_i, b_i, a''_i, a'''_i\}$, every popular matching $M$ of $H$ matches $a_i - x_{i,s_i}$, $a'_i - x'_{i,s_i}$, $b_i - \mathrm{fa}_i$, $a''_i - m_i$, and $a'''_i - m'_i$ — all true rank-1 posts (strictly improving over $G$, since all five lie in $\mathcal{A}_{f/s}$). For each $c_j$, $f_H(c_j) \cup s_H(c_j) = \{q_{j,\iota_j}, z^c_j\}$, both at least as good as $p^*_{c_j} = z^c_j$. This proves **(i)**.

For **(ii)**: For each $j \in \{1,\dots,m\}$, let $i = \mathrm{var}(\ell_{j,\iota_j})$ (so $c_j \in W_i$, hence $W_i \ne \emptyset$ and all of $t_{i,s_i}, p_{i,s_i}, e_{j,\iota_j}, q_{j,\iota_j}, c_j$ lie in $\mathcal{E}_1(H) \cup \mathcal{O}_1(H)$). Obtain $M_j$ from $M_0$ by replacing
$$\{c_j - z^c_j,\; e_{j,\iota_j} - q_{j,\iota_j},\; t_{i,s_i} - p_{i,s_i}\} \quad\longmapsto\quad \{c_j - q_{j,\iota_j},\; e_{j,\iota_j} - p_{i,s_i},\; t_{i,s_i} - g^t_{i,s_i}\}.$$
All replaced edges match agents to $f_H(a) \cup s_H(a)$, the set of endpoints stays disjoint (since $g^t_{i,s_i}$ is unused in $M_0$), and $|M_j \cap E_1(H)| = |M_0 \cap E_1(H)|$ (two $E_1(H)$-edges replaced by two $E_1(H)$-edges). By `[AIKM07]` Theorem 1, $M_j$ is popular in $H$, and $M_j(c_j) = q_{j,\iota_j} \succ_{c_j} z^c_j = p^*_{c_j}$. This proves **(ii)**.

---

## 6. Soundness (YES-instance $\implies$ $\phi$ satisfiable)

Suppose there exists a falsification profile $(L'_a)_{a \in K}$ (allowing arbitrary preference lists with arbitrary ties over all of $\mathcal{P} \cup \{\ell(a)\}$) yielding an instance $H$ that satisfies (0), (i), and (ii).

Fix any popular matching $M^*$ of $H$ (which exists by (0)). By condition (i) and Section 4, for every $i \in \{1,\dots,n\}$ and every popular matching $M$ of $H$:
- $M(a_i) \in P_i$ and $M(a'_i) \in P_i$,
- $M(a''_i) = m_i$ and $M(a'''_i) = m'_i$.

### 6.1 Extracting a Well-Defined Truth Assignment $\alpha$

Fix $i \in \{1,\dots,n\}$. Since $r_i \notin K$, $f_H(r_i) = \{m_i, m'_i\}$. In any popular matching $M$ of $H$, both $m_i$ and $m'_i$ are matched to $a''_i, a'''_i$, so $M(r_i)$ must lie in $s_H(r_i)$.

By Lemma 2(2), $t^*_{r_i} = \min\{t : \mathrm{by}_{r_i,t} \in \mathcal{E}_1(H)\}$ exists, and by Lemma 2(3), $\mathrm{by}_{r_i, t^*_{r_i}}$ is matched to $\{u^1_{r_i}, u^2_{r_i}\}$ in $M$. Since $r_i$'s true list ranks $\{x_{i,T}, x_{i,F}\}$ immediately before $\mathrm{by}_{r_i,0}, \dots, \mathrm{by}_{r_i,B-1}$, if neither $x_{i,T}$ nor $x_{i,F}$ belonged to $\mathcal{E}_1(H)$, we would have $s_H(r_i) = \{\mathrm{by}_{r_i, t^*_{r_i}}\}$, contradicting $M(r_i) \in s_H(r_i)$. Therefore, at least one of $x_{i,T}, x_{i,F}$ lies in $\mathcal{E}_1(H)$, and
$$s_H(r_i) = \{x_{i,T}, x_{i,F}\} \cap \mathcal{E}_1(H) \ne \emptyset.$$

We claim that **at most one** of $x_{i,T}, x_{i,F}$ lies in $\mathcal{E}_1(H)$. Suppose for contradiction that both $x_{i,T} \in \mathcal{E}_1(H)$ and $x_{i,F} \in \mathcal{E}_1(H)$. Since $t_{i,s}, s_{i,s} \notin K$ are adjacent in $H_1$ to $x_{i,s}$ for both $s \in \{T, F\}$, DM(c) implies
$$t_{i,T},\; s_{i,T},\; t_{i,F},\; s_{i,F} \in \mathcal{O}_1(H).$$
By `[AIKM07]` Theorem 1 and DM(b), in the popular matching $M^*$ every agent in $\mathcal{O}_1(H)$ is matched along an $H_1$-edge (into $\mathcal{E}_1(H)$). Since the rank-1 neighborhoods of $t_{i,s}, s_{i,s}$ are subsets of $\{x_{i,s}, x'_{i,s}, p_{i,s}\} \subseteq Q_i$, all four agents $t_{i,T}, s_{i,T}, t_{i,F}, s_{i,F}$ are matched by $M^*$ into $Q_i$. Together with $M^*(a_i), M^*(a'_i) \in P_i \subseteq Q_i$ and $M^*(r_i) \in \{x_{i,T}, x_{i,F}\} \subseteq Q_i$, the $7$ distinct agents
$$\{a_i,\; a'_i,\; r_i,\; t_{i,T},\; s_{i,T},\; t_{i,F},\; s_{i,F}\}$$
are all matched by $M^*$ into the $6$-element set $Q_i$ — a contradiction.

Thus $|\{x_{i,T}, x_{i,F}\} \cap \mathcal{E}_1(H)| = 1$ for every $i \in \{1,\dots,n\}$. Define $\alpha : \{x_1,\dots,x_n\} \to \{T, F\}$ by setting $\alpha(x_i) := T$ if $x_{i,F} \in \mathcal{E}_1(H)$ (so $x_{i,T} \notin \mathcal{E}_1(H)$), and $\alpha(x_i) := F$ if $x_{i,T} \in \mathcal{E}_1(H)$ (so $x_{i,F} \notin \mathcal{E}_1(H)$). Writing $\bar{s}_i$ for the negation of $\alpha(x_i)$, we have
$$x_{i,\bar{s}_i} \in \mathcal{E}_1(H), \qquad x_{i,\alpha(x_i)} \notin \mathcal{E}_1(H), \qquad s_H(r_i) = \{x_{i,\bar{s}_i}\}.$$

### 6.2 Every Clause Is Satisfied by $\alpha$

Fix any clause $C_j$ ($j \in \{1,\dots,m\}$). Since $c_j \in \mathcal{A}_s$ with $p^*_{c_j} = z^c_j$, condition (ii) guarantees a popular matching $M_j$ of $H$ such that $M_j(c_j) \succ_{c_j} z^c_j$, i.e., $M_j(c_j) \in \{\mathrm{dc}_j, q_{j,1}, \dots, q_{j,r}\}$. By Lemma 2(3) applied to $\mathrm{Blk}(c_j, \mathrm{dc}_j)$, $M_j(c_j) \ne \mathrm{dc}_j$. Therefore $M_j(c_j) = q_{j,\iota}$ for some $\iota \in \{1,\dots,r\}$.

Let $i := \mathrm{var}(\ell_{j,\iota})$ and let $s \in \{T, F\}$ be the polarity of $\ell_{j,\iota}$ ($s = T$ if $\ell_{j,\iota} = x_i$, $s = F$ if $\ell_{j,\iota} = \bar{x}_i$), so $e_{j,\iota} \notin K$ has $f_H(e_{j,\iota}) = \{q_{j,\iota}, p_{i,s}\}$.

Suppose for contradiction that $\ell_{j,\iota}$ evaluates to $F$ under $\alpha$, i.e., $s = \bar{s}_i$. Then $x_{i,s} \in \mathcal{E}_1(H)$ and $s_H(r_i) = \{x_{i,s}\}$. Look at the matching $M_j$ itself:
1. Since $a''_i, a'''_i$ occupy $m_i, m'_i$ in $M_j$, we have $M_j(r_i) = x_{i,s}$.
2. Since $x_{i,s} \in \mathcal{E}_1(H)$ is adjacent in $H_1$ to $t_{i,s}$ and $s_{i,s}$, DM(c) implies $t_{i,s}, s_{i,s} \in \mathcal{O}_1(H)$.
3. By `[AIKM07]` Theorem 1 and DM(b), in $M_j$ both $t_{i,s}$ and $s_{i,s}$ are matched along $H_1$-edges into $\{x_{i,s}, x'_{i,s}, p_{i,s}\} \cap \mathcal{E}_1(H)$. Since $M_j(r_i) = x_{i,s}$ and $f_H(s_{i,s}) = \{x_{i,s}, x'_{i,s}\}$, we must have $M_j(s_{i,s}) = x'_{i,s}$ and consequently $M_j(t_{i,s}) = p_{i,s}$, which forces both $x'_{i,s} \in \mathcal{E}_1(H)$ and $p_{i,s} \in \mathcal{E}_1(H)$, and in particular occupies $p_{i,s}$.
4. Since $p_{i,s} \in \mathcal{E}_1(H)$ is adjacent in $H_1$ to $e_{j,\iota}$, DM(c) implies $e_{j,\iota} \in \mathcal{O}_1(H)$.
5. By `[AIKM07]` Theorem 1 and DM(b), in $M_j$ the agent $e_{j,\iota}$ must be matched along an $H_1$-edge to a post in $f_H(e_{j,\iota}) = \{q_{j,\iota}, p_{i,s}\}$. Yet $M_j(c_j) = q_{j,\iota}$ and $p_{i,s}$ is matched to one of $\{t_{i,s}, s_{i,s}\}$ — a contradiction.

Therefore $\ell_{j,\iota}$ evaluates to $T$ under $\alpha$, so $\alpha$ satisfies $C_j$. Since $j$ was arbitrary, $\phi$ is satisfiable. $\blacksquare$

---

## 7. Remarks on Strict Lists (Non-Claimed Context)

For context only (not part of the Theorem 1 claim): when all preference lists are strict, the rank-1 graph $H_1$ is a disjoint union of stars centered at $F_H := \{f_H(a) : a \in \mathcal{A}\}$, so $\mathcal{E}_1(H) \cap \mathcal{P} = \mathcal{P} \setminus F_H$ and $s_H(b) = \mathrm{first}(L_b \setminus F_H)$. This immediately gives a polynomial-time $O(n^{2|K|}(m+n))$ algorithm for any constant $|K|$ (by enumerating $(f_H(a), s_H(a))_{a \in K}$), and an $O(\sqrt{n}m)$ algorithm when $K \subseteq \mathcal{A}_s$ for arbitrary $|K|$ (since every $p \in F_G$ must stay in $F_H$, forcing $F_H = F_G$ and reducing to a single $\mathcal{A}$-complete bipartite matching). The general strict-list case with arbitrary $|K|$ and $\mathcal{A}_f$/$\mathcal{A}_{f/s}$ members, the fixed-$|K|$ case with ties, and the existential coalition variant (without $K$ given) are not addressed by Theorem 1.

---

## References

- **[AIKM07]** D. J. Abraham, R. W. Irving, T. Kavitha, and K. Mehlhorn. *Popular matchings.* SIAM Journal on Computing, 37(4):1030–1045, 2007.
- **[GGL95new]** W. R. Pulleyblank. *Matchings and Extensions.* In Handbook of Combinatorics (Vol. 1), pp. 179–232, MIT Press, 1995.
- **[IKMMP04]** R. W. Irving, T. Kavitha, K. Mehlhorn, D. Michail, and K. Paluch. *Rank-maximal matchings.* ACM Transactions on Algorithms, 2(4):602–610, 2006.
- **[Nas13/14]** M. Nasre. *Popular Matchings -- structure and cheating strategies.* arXiv:1301.0902v1, 2013. Published as *Popular Matchings: Structure and Strategic Issues*, SIAM Journal on Discrete Mathematics, 28(3):1423–1448, 2014 (`doi:10.1137/130926249`).
