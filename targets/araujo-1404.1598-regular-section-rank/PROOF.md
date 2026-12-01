# Proof of Exact Rank of Every Regular Semigroup $T(X, \mathcal{P}, S)$ (Problem 5.3, `arXiv:1404.1598v1`)

## 1. Classification of Regular $T(X, \mathcal{P}, S)$ and Structure

By `main.tex` `L941–946`, $T(X, \mathcal{P}, S)$ is regular if and only if either **(a)** every part of $\mathcal{P}$ has size $\le 2$, or **(b)** at most one part of $\mathcal{P}$ has size $> 1$. Functions act on the right and compose left-to-right (`x(fg) = (xf)g`), and $\mathrm{rank}$ denotes semigroup generating rank (`L78–81, L102–106`).

The uniform subcases — $b \ge 1$ singletons ($T_b$, rank $1, 2, 3$), $a \ge 1$ size-$2$ parts ($T_2^{(0)} \wr T_a$, rank $2, 3, 4$), and $1$ part of size $k \ge 3$ ($PT_{k-1}$, rank $3, 4$) — are completely proved in [`targets/araujo-1404.1598-uniform-section-rank/PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/araujo-1404.1598-uniform-section-rank/PROOF.md). It remains to settle the two non-uniform regular families.

### Lemma 1 (Uniform 2-Generation of $S_m \times S_n$)
*For all integers $m, n \ge 1$, the direct product $S_m \times S_n$ has semigroup rank:*
$$\mathrm{rank}(S_m \times S_n) = \begin{cases} 1 & m = n = 1 \text{ or } \{m, n\} = \{1, 2\}, \\ 2 & \text{otherwise ($m \ge 3$, $n \ge 3$, or $m, n \ge 2$).} \end{cases}$$

*Proof.* When $m=1$ or $n=1$, $S_m \times S_n \cong S_{\max(m,n)}$, which has rank $1$ for $\le 2$ and $2$ for $\ge 3$. When $m, n \ge 2$, the quotient via $(\mathrm{sgn}, \mathrm{sgn}) : S_m \times S_n \twoheadrightarrow C_2 \times C_2$ gives $\mathrm{rank}(S_m \times S_n) \ge 2$. Conversely, for any $r \ge 2$, set:
- $\alpha_2 := \mathrm{id}$ (odd order $d_2 = 1$), $\beta_2 := (1\,2)$ (order $2$);
- for $r \ge 3$ odd: $\alpha_r := (1\,2\,\dots\,r)$ (odd order $d_r = r$), $\beta_r := (1\,2)$;
- for $r \ge 4$ even: $\alpha_r := (1\,2\,\dots\,r-1)$ (odd order $d_r = r-1$), $\beta_r := (r-1\,r)$, noting under left-to-right composition $\beta_r \alpha_r = (1\,2\,\dots\,r)$ so $\langle \alpha_r, \beta_r \rangle = S_r$.
Then $g_1 := (\alpha_m, \beta_n)$ and $g_2 := (\beta_m, \alpha_n)$ satisfy $g_1^{d_m} = (\mathrm{id}, \beta_n)$, $g_1^{d_m + 1} = (\alpha_m, \mathrm{id})$ (as $d_m + 1$ is even), $g_2^{d_n} = (\beta_m, \mathrm{id})$, and $g_2^{d_n + 1} = (\mathrm{id}, \alpha_n)$, so $\langle g_1, g_2 \rangle = S_m \times S_n$. $\square$

---

## 2. Case (a): $a \ge 1$ Parts of Size $2$ and $b \ge 1$ Parts of Size $1$

Identify $X$ with $\bigl(\bigcup_{i=1}^a A_i\bigr) \cup \bigl(\bigcup_{j=1}^b B_j\bigr)$, where $A_i = \{(i, 0), (i, 1)\}$, $B_j = \{(a+j, 0)\}$, and $S$ consists of all $(t, 0)$ ($1 \le t \le a+b$). Let $A := \bigcup_{i=1}^a A_i$ ($|A| = 2a$) and $B := \bigcup_{j=1}^b B_j$ ($|B| = b$). Every $f \in M(a, b) := T(X, \mathcal{P}, S)$ is uniquely specified by its block map $\bar{f} \in T_{a+b}$ together with, for each $i \in [a]$ with $i\bar{f} \in [a]$, a fiber map $\phi_i \in T_2^{(0)} = \{\mathrm{id}_2, c_0\}$ (since if $i\bar{f} > a$, $P_i f \subseteq B_{i\bar{f}-a}$ forces $(i, 1)f = (i\bar{f}, 0)$). Hence $|M(a, b)| = (2a + b)^a (a + b)^b$, and its group of units is $G(a, b) \cong S_a \times S_b$ (all maps preserving both $A$ and $B$ bijectively).

**Theorem 1.** *For all $a \ge 1, b \ge 1$, $\mathrm{rank}(M(a, b)) = \mathrm{rank}(S_a \times S_b) + 2 + \mathbf{1}_{a \ge 2} + \mathbf{1}_{b \ge 2}$.*

### 2.1. Lower Bound
In $M(a, b)$, define the following **pairwise disjoint** ambient layers:
- $G(a, b)$ (the group of units, $f|_A \in \mathrm{Sym}(A)$ and $f|_B \in \mathrm{Sym}(B)$);
- $L_{BA} := \{f \in M(a, b) : f|_A \in \mathrm{Sym}(A) \text{ and } f(B) \not\subseteq B\}$;
- (when $a \ge 2$:) $L_{AA}^* := \{f \in M(a, b) : \forall i \in [a],\, |A_i f| = 2 \text{ and } A_i f \subseteq A;\; |\bar{f}([a])| < a;\; |B f| = b\}$;
- (when $b \ge 2$:) $L_{BB} := \{f \in M(a, b) : f|_A \in \mathrm{Sym}(A),\; f(B) \subseteq B,\; |B f| < b\}$;
- $L_{AB}^* := \{f \in M(a, b) : \exists i \in [a],\, |A_i f| = 1 \text{ or } A_i f \not\subseteq A\}$.

Check pairwise disjointness: elements of $G(a, b), L_{BA}, L_{BB}$ satisfy $f|_A \in \mathrm{Sym}(A)$ (disjoint from $L_{AA}^*$ which has $|\bar{f}([a])| < a$, and from $L_{AB}^*$ which fails fiber-bijectivity into $A$), and differ on $B$ ($f(B) = B$, $f(B) \not\subseteq B$, and $f(B) \subseteq B$ with $|Bf| < b$); $L_{AA}^*$ has all $|A_i f| = 2, A_i f \subseteq A$, disjoint from $L_{AB}^*$. Now let $U \subseteq M(a, b)$ be any generating set, and set $U_0 := U \cap G(a, b)$, $U_{BA} := U \cap L_{BA}$, $U_{AA}^* := U \cap L_{AA}^*$, $U_{BB} := U \cap L_{BB}$, $U_{AB}^* := U \cap L_{AB}^*$. Verify each lower bound:

1. **Units $U_0$:** $M(a, b) \setminus G(a, b)$ is an ideal, so $U_0$ generates $G(a, b) \cong S_a \times S_b$; by Lemma 1 (and finite-group equivalence of semigroup and group generation), $|U_0| \ge \mathrm{rank}(S_a \times S_b)$.
2. **$U_{BA}$ ($|U_{BA}| \ge 1$):** Target $t_{BA} \in L_{BA}$ sends $B_1 \to (1, 0) \in A$ and fixes $A$ and $B_2, \dots, B_b$ pointwise. Since $|A t_{BA}| = 2a$ and $|A(xy)| \le |Ax|$, every factor $u_t$ in any word $u_1 \cdots u_r = t_{BA}$ satisfies $|A u_t| = 2a$, hence $u_t|_A \in \mathrm{Sym}(A)$. The submonoid $\{f \in M(a,b) : f|_A \in \mathrm{Sym}(A),\, f(B) \subseteq B\}$ does not contain $t_{BA}$, so at least one factor lies in $U \cap L_{BA} = U_{BA}$.
3. **$U_{AA}^*$ ($a \ge 2$, $|U_{AA}^*| \ge 1$):** Target $t_{AA} \in L_{AA}^*$ maps $A_2 \to A_1$ fiber-bijectively and fixes $A \setminus A_2$ and $B$ pointwise. For any word $w = u_1 \cdots u_r = t_{AA}$ over $U$, let $t_0 \in \{1, \dots, r\}$ be the **first** index with $u_{t_0} \notin G(a, b)$ (existing since $t_{AA} \notin G(a, b)$). Because $v := u_1 \cdots u_{t_0-1} \in G(a, b)$ permutes $A$-blocks bijectively and $B$-blocks bijectively, $u_{t_0} z$ (with $z = u_{t_0+1}\cdots u_r$) satisfies the same image conditions as $t_{AA}$: every $A_i$ maps fiber-bijectively into $A$ (`|A_i(u_{t_0} z)| = 2`), $B$ maps injectively into $B$ (`|B(u_{t_0} z)| = b`), and $(u_{t_0} z)(A) \cap (u_{t_0} z)(B) = \emptyset$. Since $u_{t_0}$ acts first, every $A_i$ satisfies $|A_i u_{t_0}| = 2$ and $A_i u_{t_0} \subseteq A$, and $|B u_{t_0}| = b$. Could $|\bar{u}_{t_0}([a])| = a$? If $|\bar{u}_{t_0}([a])| = a$, then $u_{t_0}(A) = A$; since $u_{t_0} \notin G(a, b)$ and $|B u_{t_0}| = b$, some $B_j$ must satisfy $u_{t_0}(B_j) \in A = u_{t_0}(A)$, colliding $B_j$ with an element of $A$ and contradicting $(u_{t_0} z)(A) \cap (u_{t_0} z)(B) = \emptyset$. Thus $|\bar{u}_{t_0}([a])| < a$, so $u_{t_0} \in U \cap L_{AA}^* = U_{AA}^*$. *(Crucial note: $u_{t_0}$ is allowed to park a $B$-block in a vacated $A$-block while $B$ stays injective, e.g. $(0,1,0,1,2,4)\cdot(0,1,4,4,5,0) = t_{AA}$ for $a=b=2$; requiring only $|B f| = b$ in $L_{AA}^*$ handles this seamlessly.)*
4. **$U_{BB}$ ($b \ge 2$, $|U_{BB}| \ge 1$):** Target $t_{BB} \in L_{BB}$ fixes $A$ and $B_1, \dots, B_{b-1}$ pointwise and maps $B_b \to B_1$. Since $|A t_{BB}| = 2a$, every factor $u_t$ in any word $w = u_1 \cdots u_r = t_{BB}$ over $U$ satisfies $|A u_t| = 2a$, hence $u_t|_A \in \mathrm{Sym}(A)$, confining every factor to $G(a, b) \cup L_{BA} \cup L_{BB}$. Since $t_{BB} \notin G(a, b)$, pick the **first** index $t_0$ with $u_{t_0} \notin G(a, b)$; then $u_1 \cdots u_{t_0 - 1} \in G(a, b)$ maps $B$ bijectively onto $B$. If $u_{t_0} \in L_{BA}$, then some element of $B$ enters $A$ at step $t_0$ and remains in $A$ under all subsequent factors (as every factor maps $A$ onto $A$), contradicting $t_{BB}(B) \subseteq B$. Hence $u_{t_0} \in U \cap L_{BB} = U_{BB}$.
5. **$U_{AB}^*$ ($|U_{AB}^*| \ge 1$):** Every element in $G(a, b) \cup L_{BA} \cup L_{AA}^* \cup L_{BB}$ maps every $A_i$ fiber-bijectively into $A$, a property closed under composition, so no word without $U_{AB}^*$ can hit $\mathrm{swap}(A_1, B_1) \in L_{AB}^*$.

Summing gives $\mathrm{rank}(M(a, b)) \ge \mathrm{rank}(S_a \times S_b) + 2 + \mathbf{1}_{a \ge 2} + \mathbf{1}_{b \ge 2}$.

### 2.2. Upper Bound
Let $V \subseteq M(a, b)$ be generated by:
- $\mathrm{rank}(S_a \times S_b)$ generators of $G(a, b)$ (Lemma 1);
- $m_{BA}$: maps $B_1 \to (1, 0) \in A_1$, fixing $A$ and $B \setminus B_1$ pointwise;
- $m_{\mathrm{sw}} := \mathrm{swap}(A_1, B_1)$: maps $A_1 \to B_1$, $B_1 \to (1, 0) \in A_1$, fixing $(A \setminus A_1) \cup (B \setminus B_1)$ pointwise;
- (if $a \ge 2$:) $m_{AA}$: maps $A_2 \to A_1$ fiber-bijectively, fixing $(A \setminus A_2) \cup B$ pointwise;
- (if $b \ge 2$:) $m_{BB}$: maps $B_2 \to B_1$, fixing $A \cup (B \setminus B_2)$ pointwise.

Verify $V = M(a, b)$:
1. $G(a, b) \subseteq V$. Conjugating $m_{\mathrm{sw}}$ by $G(a, b)$ gives $\mathrm{swap}(A_i, B_j)$ for all $i \in [a], j \in [b]$. Note $m_{\mathrm{sw}}^2$ deletes $(1, 1) \mapsto (1, 0)$ while fixing everything else, so combining $G(a, b)$, $m_{AA}$ (if $a \ge 2$), and $m_{\mathrm{sw}}^2$ yields all of $(T_2^{(0)} \wr T_a) \times \{\mathrm{id}_B\} \subseteq V$. Similarly, $G(a, b)$ and $m_{BB}$ (if $b \ge 2$) yield $\{\mathrm{id}_A\} \times T_b \subseteq V$.
2. Conjugating $m_{BA}$ by $G(a, b)$ yields $p_{j \to i}^{BA} := (B_j \to (i, 0)$, rest fixed$)$ for all $j, i$. And $p_{j \to i}^{BA} \cdot \mathrm{swap}(A_i, B_j) = p_{i \to j}^{AB} := (A_i \to B_j$, rest fixed$)$ lies in $V$.
3. Now take arbitrary $f \in M(a, b)$. Partition $[a] = I_A \sqcup I_B$ where $I_B := \{i \in [a] : i\bar{f} > a\}$, and $[b] = J_A \sqcup J_B$ where $J_A := \{j \in [b] : (a+j)\bar{f} \le a\}$. Let $r := |I_B|$ and $s := |J_A|$.
   - **If $s \ge r$:** Choose $J_A' \subseteq J_A$ with $|J_A'| = r$ and set $J_A'' := J_A \setminus J_A'$.
     - *Pre-merge colliding $J_A''$:* Partition $J_A'' = J_{A,1}'' \sqcup J_{A,2}'' \sqcup J_{A,3}''$, where for $j \in J_{A,1}''$, $(a+j)\bar{f} = (a+j')\bar{f}$ for some $j' \in J_A'$ (apply $B_j \to B_{j'}$ inside $T_b$); for $j \in J_{A,2}''$, $(a+j)\bar{f} = i\bar{f}$ for some $i \in I_A$ (apply $p_{j \to i}^{BA}$, so $j$ rides inside $A_i$'s section without disturbing $A_i$); and $J_{A,3}''$ consists of those $j \in J_A''$ whose target $(a+j)\bar{f}$ is disjoint from $\bar{f}(I_A \cup J_A')$.
     - *Swap:* Apply the commuting product $\prod_{t=1}^r \mathrm{swap}(A_{i_t}, B_{j_t'})$ pairing $I_B = \{i_1, \dots, i_r\}$ with $J_A' = \{j_1', \dots, j_r'\}$.
     - *Execute $A$-map:* Apply $(f_A, \mathrm{id}_B) \in (T_2^{(0)} \wr T_a) \times \{\mathrm{id}_B\}$ sending $I_A$ (with original fibers $\phi_i$) and the $I_B$-slots (now holding $J_A'$) to their final $A$-targets in $\bar{f}(I_A \cup J_A')$, leaving $B$ untouched.
     - *Move fresh $J_{A,3}''$:* Apply $\prod_{j \in J_{A,3}''} p_{j \to (a+j)\bar{f}}^{BA}$; since their targets lie outside $\bar{f}(I_A \cup J_A')$, this places them at their final $A$-targets without touching anything already placed in $A$ or $B$.
     - *Execute $B$-map:* Apply $(\mathrm{id}_A, f_B) \in \{\mathrm{id}_A\} \times T_b$ mapping $J_A'$ (now holding $I_B$) and $J_B$ to their final $B$-targets while leaving $A$ untouched.
   - **If $s < r$:** Symmetrically choose $I_B' \subseteq I_B$ of size $s$, partition $I_B'' := I_B \setminus I_B'$ into $I_{B,1}''$ (targets hitting $\bar{f}(I_B')$, merged into $I_B'$ inside $T_a$), $I_{B,2}''$ (targets hitting $\bar{f}(J_B)$, moved via $p_{i \to j'}^{AB}$ onto $J_B$), and $I_{B,3}''$ (targets outside $\bar{f}(I_B' \cup J_B)$); apply the $s$ swaps $I_B' \leftrightarrow J_A$; execute $(\mathrm{id}_A, f_B)$ on $I_B' \cup J_B$; apply $\prod_{i \in I_{B,3}''} p_{i \to i\bar{f}-a}^{AB}$; and finally execute $(f_A, \mathrm{id}_B)$ on $I_A \cup I_B'$.

In both cases the product equals $f \in V$, proving $\mathrm{rank}(M(a, b)) = \mathrm{rank}(S_a \times S_b) + 2 + \mathbf{1}_{a \ge 2} + \mathbf{1}_{b \ge 2}$. $\blacksquare$

---

## 3. Case (b): $1$ Part of Size $k \ge 3$ and $b \ge 1$ Parts of Size $1$

Let $A = \{0, 1, \dots, k-1\}$ ($S \cap A = \{0\}$) and $B = \{B_1, \dots, B_b\}$ be the $b \ge 1$ singletons. Every $f \in M_b(k) := T(X, \mathcal{P}, S)$ sends $A$ either into $A$ (fixing $0$, so $k^{k-1}$ maps) or to one singleton $B_j$ ($b$ maps), and sends each $B_j$ to $0 \in A$ or some $B_{j'} \in B$ ($1 + b$ maps). Thus $|M_b(k)| = (k^{k-1} + b)(1 + b)^b$, and its group of units is $G_b(k) \cong S_{k-1} \times S_b$.

**Theorem 2.** *For all $k \ge 3, b \ge 1$, $\mathrm{rank}(M_b(k)) = \mathrm{rank}(S_{k-1} \times S_b) + 4 + \mathbf{1}_{b \ge 2} \in \{5, 6, 7\}$.*

### 3.1. Lower Bound
In $M_b(k)$, define the **pairwise disjoint** ambient layers:
- $G_b(k)$ (the group of units, $f|_A \in \mathrm{Sym}(A)$ and $f|_B \in \mathrm{Sym}(B)$);
- $L_{A1} := \{f \in M_b(k) : f(A) \subseteq A,\; |Af| < k,\; \exists j \in \{1, \dots, k-1\} \text{ with } jf = 0,\; |Bf| = b\}$;
- $L_{A2} := \{f \in M_b(k) : f(A) \subseteq A,\; |Af| < k,\; \forall j \in \{1, \dots, k-1\},\, jf \neq 0,\; |Bf| = b\}$;
- $L_{BA} := \{f \in M_b(k) : f|_A \in \mathrm{Sym}(A),\; f(B) \not\subseteq B\}$;
- (when $b \ge 2$:) $L_{BB} := \{f \in M_b(k) : f|_A \in \mathrm{Sym}(A),\; f(B) \subseteq B,\; |Bf| < b\}$;
- $L_{AB} := \{f \in M_b(k) : f(A) \subseteq B\}$.

Disjointness is immediate (`f|_A \in \mathrm{Sym}(A)` vs `f(A) \subseteq A, |Af|<k` vs `f(A) \subseteq B`; within the second, `0` hit vs not; within the first, `B=B` vs `f(B) \not\subseteq B` vs `f(B) \subseteq B, |Bf|<b`). Let $U \subseteq M_b(k)$ be any generating set and set $U_0 := U \cap G_b(k)$ and $U_? := U \cap L_?$ for each layer above. For each class:

1. **$U_0$:** $M_b(k) \setminus G_b(k)$ is an ideal, so $|U_0| \ge \mathrm{rank}(S_{k-1} \times S_b)$ (Lemma 1).
2. **$U_{A1}$ & $U_{A2}$ ($|U_{A1}| \ge 1$, $|U_{A2}| \ge 1$):** Consider $t_{A1} \in L_{A1}$ ($1 \mapsto 0$, rest fixed) and $t_{A2} \in L_{A2}$ ($2 \mapsto 1$, rest fixed). Because $|A t_{A1}| = |A t_{A2}| = k - 1 \ge 2$ and any map with $f(A) \subseteq B$ has $|Af| = 1$, every factor $u_t$ in a word for $t_{A1}$ or $t_{A2}$ satisfies $u_t(A) \subseteq A$. Because $A$ is a single block, no factor ever maps $A$ to $B$, so any factor mapping some $B_j \to 0 \in A$ would trap $B_j$ in $A$ forever, contradicting $t_{A1}(B) = t_{A2}(B) = B$; hence every factor also maps $B$ bijectively onto $B$ ($|B u_t| = b$), confining every factor to $G_b(k) \cup L_{A1} \cup L_{A2}$. Within this submonoid, $G_b(k) \cup L_{A2}$ maps $\{1, \dots, k-1\}$ into $\{1, \dots, k-1\}$ (hence $|U_{A1}| \ge 1$ for $t_{A1}$), and for any word $w = u_1 \cdots u_r = t_{A2}$, the first non-$G_b(k)$ factor $u_{t_0}$ cannot lie in $L_{A1}$ because $0$ is absorbing and $u_1 \cdots u_{t_0-1} \in G_b(k)$ permutes $A \setminus \{0\}$ bijectively, forcing $u_{t_0} \in U \cap L_{A2} = U_{A2}$ ($|U_{A2}| \ge 1$).
3. **$U_{BA}$ ($|U_{BA}| \ge 1$):** Target $t_{BA} \in L_{BA}$ ($B_1 \to 0 \in A$, rest fixed) satisfies $|A t_{BA}| = k$, forcing every factor to satisfy $f|_A \in \mathrm{Sym}(A)$; the submonoid with $f|_A \in \mathrm{Sym}(A), f(B) \subseteq B$ cannot hit $t_{BA}$.
4. **$U_{BB}$ ($b \ge 2$, $|U_{BB}| \ge 1$):** Target $t_{BB} \in L_{BB}$ ($B_2 \to B_1$, rest fixed) satisfies $|A t_{BB}| = k$, so every factor $u_t$ in any word $w = u_1 \cdots u_r = t_{BB}$ over $U$ satisfies $u_t|_A \in \mathrm{Sym}(A)$ (hence $u_t(A) = A$), confining every factor to $G_b(k) \cup L_{BA} \cup L_{BB}$. Since $t_{BB} \notin G_b(k)$, let $t_0$ be the **first** index with $u_{t_0} \notin G_b(k)$; then $u_1 \cdots u_{t_0-1} \in G_b(k)$ maps $B$ bijectively onto $B$. If $u_{t_0} \in L_{BA}$, then some element of $B$ enters $0 \in A$ at step $t_0$ and remains in $A$ thereafter (as every factor maps $A$ onto $A$), contradicting $t_{BB}(B) \subseteq B$. Hence $u_{t_0} \in U \cap L_{BB} = U_{BB}$.
5. **$U_{AB}$ ($|U_{AB}| \ge 1$):** Every element of $G_b(k) \cup L_{A1} \cup L_{A2} \cup L_{BA} \cup L_{BB}$ maps $A$ into $A$ (closed under composition), so at least one generator maps $A$ into $B$.

Summing gives $\mathrm{rank}(M_b(k)) \ge \mathrm{rank}(S_{k-1} \times S_b) + 4 + \mathbf{1}_{b \ge 2}$.

### 3.2. Upper Bound
Take $V \subseteq M_b(k)$ generated by:
- $\mathrm{rank}(S_{k-1} \times S_b)$ generators of $G_b(k)$ (Lemma 1);
- $t_{A1}$ ($1 \mapsto 0$, rest fixed) and $t_{A2}$ ($2 \mapsto 1$, rest fixed);
- $t_{BA}$ ($B_1 \to 0$, rest fixed);
- $t_{\mathrm{sw}} := \mathrm{swap}(A, B_1)$ ($A \to B_1$, $B_1 \to 0$, $B \setminus B_1$ fixed);
- (when $b \ge 2$:) $t_{BB}$ ($B_2 \to B_1$, rest fixed).

Together with $G_b(k)$, $\{t_{A1}, t_{A2}\}$ generates $PT_{k-1} \times \{\mathrm{id}_B\} \subseteq V$, and $t_{BB}$ (if $b \ge 2$) generates $\{\mathrm{id}_A\} \times T_b \subseteq V$; conjugation by $G_b(k)$ yields $B_j \to 0$ (rest fixed) and $\mathrm{swap}(A, B_j)$ for all $j \in [b]$, and $p_{j \to j}^{BA} \cdot \mathrm{swap}(A, B_j)$ sends $A \to B_j$ while fixing $B$. Now for any $f \in M_b(k)$:
- If $f(A) \subseteq A$: compose $(f|_A, \mathrm{id}_B) \in PT_{k-1} \times \{\mathrm{id}_B\}$ followed by $(\mathrm{id}_A, f|_B)$ (using $B$-to-$B$ maps in $T_b$ and $B_j \to 0$ maps, fixing $A$).
- If $f(A) = \{B_{j_0}\}$ and $J_A := \{j \in [b] : B_j f = 0\} = \emptyset$: compose $(\mathrm{id}_A, f|_B) \in \{\mathrm{id}_A\} \times T_b$ followed by $(A \to B_{j_0}, \mathrm{id}_B)$.
- If $f(A) = \{B_{j_0}\}$ and $J_A \neq \emptyset$: pick $j_1 \in J_A$; merge all $j \in J_A$ onto $B_{j_1}$ inside $T_b$, apply $\mathrm{swap}(A, B_{j_1})$ (putting $J_A$ at $0 \in A$ and $A$ at $B_{j_1}$), then apply $T_b$ (fixing $A$) sending $B_{j_1} \to B_{j_0}$ and $B \setminus J_A$ to $f(B \setminus J_A)$.

Hence $V = M_b(k)$, completely settling **Problem 5.3** (`arXiv:1404.1598v1` `L966–968`) for every regular semigroup $T(X, \mathcal{P}, S)$. $\blacksquare$
