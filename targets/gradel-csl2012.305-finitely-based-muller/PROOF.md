# Proof: Every Finitely Based Muller Condition Guarantees Positional Determinacy on All Game Graphs

We resolve the open problem in Section 3.2 of Grädel and Leßenich, *Banach-Mazur Games with Simple Winning Strategies* (*CSL 2012*, *LIPIcs* 16:305–319, printed p. 313, `doi:10.4230/LIPIcs.CSL.2012.305`).

## Theorem

**Theorem.** *Let $C$ be a countable set of colours (finite or countably infinite), and let $(\mathcal{F}_0, \mathcal{F}_1)$ be a finitely based Muller condition on $C$ (i.e., $\mathcal{F}_1 = \mathcal{P}(C) \setminus \mathcal{F}_0$ and both $\mathcal{F}_0$ and $\mathcal{F}_1$ are finitely based in the sense of Definition 3.8). Then $(\mathcal{F}_0, \mathcal{F}_1)$ guarantees (uniform) positional determinacy for Banach-Mazur games on all game graphs $G = (V, E, \Omega : V \to C)$ without terminal vertices.*

---

## Notation and Conventions

For a directed graph $G = (V, E)$ without terminal vertices and vertices $u, w \in V$, write $u \to^+ w$ if there is a nonempty finite path (at least one edge) from $u$ to $w$ in $G$, and $u \to^* w$ if $u = w$ or $u \to^+ w$. We write $\mathrm{FinPaths}(G)$ for the set of nonempty finite paths in $G$. Given an infinite path $\alpha = v_0 v_1 v_2 \cdots$ and a colouring $\Omega : V \to C$, write
$$\mathrm{Inf}(\alpha) := \{ c \in C : \Omega(v_n) = c \text{ for infinitely many } n \in \omega \}.$$
For any sets $X \subseteq Z \subseteq C$, denote the Boolean interval by
$$[X, Z] := \{ Y \subseteq C : X \subseteq Y \subseteq Z \}.$$
We say that a finite set $B \subseteq Z$ is a *$\sigma$-basis for $Z$* (for $\sigma \in \{0, 1\}$) if $[B, Z] \subseteq \mathcal{F}_\sigma$.

**Remark (finite and infinite sets).** If $Z \in \mathcal{F}_\sigma$, then $Z$ admits a finite $\sigma$-basis: if $Z$ is infinite this holds by Definition 3.8, and if $Z$ is finite we may take $B := Z$ (since $[Z, Z] = \{Z\} \subseteq \mathcal{F}_\sigma$).

Note that $C \neq \emptyset$ whenever a colouring $\Omega : V \to C$ on a nonempty arena exists. Fix an enumeration $(c_i)_{i < |C|}$ of $C$ (indexed by an initial segment of $\omega$, either $\{0, \dots, m-1\}$ or $\omega$) and an enumeration $(B_j)_{j < |[C]^{<\omega}|}$ of the countable set $[C]^{<\omega}$ of all finite subsets of $C$ (indexed by an initial segment of $\omega$).

*(The argument works in standard `ZFC`, matching Propositions 3.2 and 3.10 of the paper.)*

---

## Lemma 1: Determinacy (Borelness of Finitely Based Muller Conditions)

**Lemma 1.** *Every Banach-Mazur game on any arena $(G, v, \Omega : V \to C)$ (possibly uncountable) with a finitely based Muller condition $(\mathcal{F}_0, \mathcal{F}_1)$ over countable $C$ is determined.*

*Proof.* Endow $\mathcal{P}(C) \cong 2^C$ with the product topology, whose subbasic clopen sets are $U_c^+ := \{Z \subseteq C : c \in Z\}$ and $U_c^- := \{Z \subseteq C : c \notin Z\}$ for $c \in C$. For each finite set $B \in [C]^{<\omega}$, define
$$E_B := \{ Z \subseteq C : B \subseteq Z \text{ and } \forall F \in [C]^{<\omega}\,(B \subseteq F \subseteq Z \implies F \in \mathcal{F}_0) \}.$$
Equivalently,
$$E_B = \Bigl(\bigcap_{c \in B} U_c^+\Bigr) \cap \bigcap_{\substack{F \in [C]^{<\omega} \\ B \subseteq F,\; F \notin \mathcal{F}_0}} \Bigl(\bigcup_{c \in F} U_c^-\Bigr).$$
(When $F = \emptyset$ and $\emptyset \notin \mathcal{F}_0$, the empty union $\bigcup_{c \in \emptyset} U_c^-$ is $\emptyset$, which is clopen.) Each finite intersection or finite union of clopen sets is clopen, and $[C]^{<\omega}$ is countable, so each $E_B$ is closed ($\Pi^0_1$) in $2^C$. Hence $E := \bigcup_{B \in [C]^{<\omega}} E_B$ is $\Sigma^0_2$ ($F_\sigma$) in $2^C$.

We claim that for every infinite $Z \subseteq C$, $Z \in \mathcal{F}_0 \iff Z \in E$:
- ($\Rightarrow$) If $Z \in \mathcal{F}_0$ is infinite, Definition 3.8 gives a finite $B \subseteq Z$ with $[B, Z] \subseteq \mathcal{F}_0$. In particular, every finite $F \in [B, Z]$ belongs to $\mathcal{F}_0$, so $Z \in E_B \subseteq E$.
- ($\Leftarrow$) Suppose $Z \notin \mathcal{F}_0$ (so $Z \in \mathcal{F}_1$) is infinite. Definition 3.8 applied to $\mathcal{F}_1$ gives a finite $B' \subseteq Z$ with $[B', Z] \subseteq \mathcal{F}_1$. For any finite $B \subseteq Z$, the set $F := B \cup B'$ is finite and satisfies $B \subseteq F \subseteq Z$ and $B' \subseteq F \subseteq Z$, whence $F \in \mathcal{F}_1$, i.e., $F \notin \mathcal{F}_0$. Therefore $Z \notin E_B$ for all $B \in [C]^{<\omega}$, so $Z \notin E$.

Let $\mathrm{Fin} := \{ Z \subseteq C : Z \text{ is finite} \}$ and $\mathrm{InfSets} := \mathcal{P}(C) \setminus \mathrm{Fin}$. If $C$ is finite then $\mathcal{P}(C)$ is finite and discrete, so $\mathcal{F}_0$ is clopen. If $C$ is countably infinite, then $\mathrm{Fin} = \bigcup_{n \in \omega} \bigcap_{i \ge n} U_{c_i}^-$ is $\Sigma^0_2$ and $\mathrm{InfSets}$ is $\Pi^0_2$; moreover each singleton $\{Z\} = (\bigcap_{c \in Z} U_c^+) \cap (\bigcap_{c \notin Z} U_c^-)$ is closed, so $\mathcal{F}_0 \cap \mathrm{Fin}$ is $\Sigma^0_2$. Thus $\mathcal{F}_0 = (\mathcal{F}_0 \cap \mathrm{Fin}) \cup (E \cap \mathrm{InfSets})$ is Borel in $2^C$ (indeed $\Delta^0_3$, as $\mathcal{F}_1$ admits the symmetric representation).

Now consider the map $\Phi : \mathrm{Paths}(G, v) \to 2^C$ given by $\Phi(\alpha) := \mathrm{Inf}(\alpha)$, where $\mathrm{Paths}(G, v)$ carries the basic open sets $O(x)$ of infinite prolongations of finite paths $x$ from $v$. For each $c \in C$,
$$\Phi^{-1}(U_c^+) = \bigcap_{n \in \omega} \bigcup_{m \ge n} \{ \alpha \in \mathrm{Paths}(G, v) : \Omega(\alpha_m) = c \}.$$
Each set $\{\alpha : \Omega(\alpha_m) = c\}$ is open (a union of basic open sets $O(\alpha_0 \cdots \alpha_m)$), so $\Phi^{-1}(U_c^+)$ is $\Pi^0_2$ and $\Phi^{-1}(U_c^-) = \mathrm{Paths}(G, v) \setminus \Phi^{-1}(U_c^+)$ is $\Sigma^0_2$ (hence both are Borel, regardless of the cardinality of $G$). Since $C$ is countable, $\{U_c^+, U_c^- : c \in C\}$ generates the Borel $\sigma$-algebra of $2^C$, so the collection of subsets $A \subseteq 2^C$ with $\Phi^{-1}(A)$ Borel is a $\sigma$-algebra containing all Borel sets. Therefore $\mathrm{Win}_0 = \Phi^{-1}(\mathcal{F}_0)$ is Borel in $\mathrm{Paths}(G, v)$ (explicitly $\Delta^0_5$). By Corollary 1.2 (the Banach-Mazur Theorem for sets with the Baire property, which includes all Borel sets in any topological space), the game is determined. $\square$

---

## Lemma 2: Winning Traps and Persistent Colours

Fix an arena graph $G = (V, E, \Omega : V \to C)$ without terminal vertices. For each $\sigma \in \{0, 1\}$, define:
- $W_\sigma := \{ v \in V : \text{Player } \sigma \text{ has a winning strategy in } (G, v) \text{ with Player } \sigma \text{ moving first} \}$;
- $W_\sigma^{\mathrm{trap}} := \{ u \in V : \text{Player } \sigma \text{ has a winning strategy in } (G, u) \text{ with Player } 1-\sigma \text{ moving first} \}$.

By Lemma 1 (determinacy), $V = W_0 \sqcup W_1^{\mathrm{trap}} = W_1 \sqcup W_0^{\mathrm{trap}}$. (Note the game on $(G, v)$ in Definition 1.3 has Player 0 moving first, so Player 0 wins iff $v \in W_0$ and Player 1 wins iff $v \in W_1^{\mathrm{trap}}$.)

**Lemma 2 (Trap Properties).** *For each $\sigma \in \{0, 1\}$:*
1. *(Forward closure)* If $u \in W_\sigma^{\mathrm{trap}}$ and $u \to^+ u'$ in $G$, then $u' \in W_\sigma^{\mathrm{trap}}$.
2. *(Entry)* If $v \in W_\sigma$, there exists $u \in W_\sigma^{\mathrm{trap}}$ with $v \to^+ u$ in $G$.
3. *(Inclusion and disjointness)* $W_\sigma^{\mathrm{trap}} \subseteq W_\sigma$, and $W_0^{\mathrm{trap}} \cap W_1^{\mathrm{trap}} = \emptyset$.

*Proof.*
(1) Let $\rho$ be a winning strategy for Player $\sigma$ in $(G, u)$ when Player $1-\sigma$ moves first. In $(G, u')$ with Player $1-\sigma$ moving first, given any opening move $\pi' = (u' \to^+ w)$ of Player $1-\sigma$, the concatenation $(u \to^+ u') \cdot \pi'$ is a legal opening move of Player $1-\sigma$ in $(G, u)$. Let Player $\sigma$ respond by following $\rho$ after that prefix. Every resulting infinite play is a suffix of a play consistent with $\rho$ in $(G, u)$, hence is won by Player $\sigma$ by prefix-independence of Muller conditions. Thus $u' \in W_\sigma^{\mathrm{trap}}$.

(2) Let $\rho$ be a winning strategy for Player $\sigma$ in $(G, v)$ when Player $\sigma$ moves first, and let $\pi = (v \to^+ u)$ be the opening move prescribed by $\rho$. By prefix-independence, following $\rho$ after $\pi$ gives a winning strategy for Player $\sigma$ in $(G, u)$ when Player $1-\sigma$ moves first, so $u \in W_\sigma^{\mathrm{trap}}$.

(3) Since $G$ has no terminal vertices, any $u \in W_\sigma^{\mathrm{trap}}$ has an outgoing edge $u \to u'$; by (1), $u' \in W_\sigma^{\mathrm{trap}}$, so Player $\sigma$ wins $(G, u)$ moving first by opening with $u \to u'$. Hence $W_\sigma^{\mathrm{trap}} \subseteq W_\sigma$. Together with $W_0 \cap W_1^{\mathrm{trap}} = \emptyset$ this gives $W_0^{\mathrm{trap}} \cap W_1^{\mathrm{trap}} = \emptyset$. $\square$

For each $\sigma \in \{0, 1\}$ and each $u \in W_\sigma^{\mathrm{trap}}$, define the **reachable colours** $R(u)$ and the **persistent (unkillable) colours** $K(u)$ by
$$R(u) := \{ \Omega(w) : u \to^* w \text{ in } G \}, \qquad K(u) := \{ c \in C : \forall w,\; (u \to^* w \text{ in } G \implies c \in R(w)) \}.$$
(Because $W_\sigma^{\mathrm{trap}}$ is forward-closed in $G$, reachability from $u$ in $G$ coincides with reachability in $G[W_\sigma^{\mathrm{trap}}]$.) Immediately:
- **Monotonicity:** Whenever $u \to^* u'$ in $G$, we have $K(u) \subseteq K(u') \subseteq R(u') \subseteq R(u)$.
- **Repeated reachability:** For any $u \in W_\sigma^{\mathrm{trap}}$ and any finite subset $X \subseteq K(u)$, there exists a nonempty finite path $\pi_1 \in \mathrm{FinPaths}(G[W_\sigma^{\mathrm{trap}}])$ starting at $u$ that visits every colour in $X$ at vertices strictly after $u$. *(Proof: if $X = \emptyset$, take any outgoing edge from $u$. If $X = \{x_1, \dots, x_m\}$ with $m \ge 1$, set $y_0 := u$; for $s = 1, \dots, m$, take any outgoing edge $y_{s-1} \to y'_{s-1}$ and note $x_s \in K(u) \subseteq K(y'_{s-1}) \subseteq R(y'_{s-1})$, so there exists $y_s$ with $y'_{s-1} \to^* y_s$ and $\Omega(y_s) = x_s$, giving a nonempty path $y_{s-1} \to^+ y_s$. Concatenate these $m$ paths.)*

---

## Lemma 3: Limit Stability of Finitely Based Sets and Minimal Bases

**Lemma 3 (Chain Stabilization).** *Let $\tau \in \{0, 1\}$ and let $K_0 \subseteq K_1 \subseteq K_2 \subseteq \cdots$ be an increasing chain of subsets of $C$ with union $K_\infty := \bigcup_{k \in \omega} K_k$.*
1. *If $K_k \in \mathcal{F}_\tau$ for all $k \in \omega$, then $K_\infty \in \mathcal{F}_\tau$.*
2. *Assume $K_k \in \mathcal{F}_\tau$ for all $k \in \omega$. For each $k$, let $j_k$ be the least index such that $B_{j_k}$ is a finite $\tau$-basis for $K_k$, and let $j^*$ be the least index such that $B_{j^*}$ is a finite $\tau$-basis for $K_\infty$. Then there exists $N \in \omega$ such that $j_k = j^*$ (i.e., $B_{j_k} = B_{j^*}$) for all $k \ge N$.*

*Proof.*
(1) Suppose for contradiction that $K_\infty \in \mathcal{F}_{1-\tau}$. By the Remark above, there exists a finite $(1-\tau)$-basis $B \subseteq K_\infty$ with $[B, K_\infty] \subseteq \mathcal{F}_{1-\tau}$. Since $B$ is finite and $K_0 \subseteq K_1 \subseteq \cdots$ increases to $K_\infty$, there exists $N \in \omega$ with $B \subseteq K_N$. Then $K_N \in [B, K_\infty] \subseteq \mathcal{F}_{1-\tau}$, contradicting $K_N \in \mathcal{F}_\tau$.

(2) By (1), $K_\infty \in \mathcal{F}_\tau$, so $j^*$ is well-defined by the Remark.
- Because $B_{j^*}$ is finite and $B_{j^*} \subseteq K_\infty = \bigcup_k K_k$, there exists $N_0 \in \omega$ such that $B_{j^*} \subseteq K_k$ for all $k \ge N_0$. For every $k \ge N_0$, since $K_k \subseteq K_\infty$, we have $[B_{j^*}, K_k] \subseteq [B_{j^*}, K_\infty] \subseteq \mathcal{F}_\tau$, so $B_{j^*}$ is a finite $\tau$-basis for $K_k$. Thus $j_k \le j^*$ for all $k \ge N_0$.
- Fix any $j < j^*$.
  - If $B_j \not\subseteq K_\infty$, then $B_j \not\subseteq K_k$ for all $k \in \omega$, so $B_j$ is never a $\tau$-basis for $K_k$ (put $N_j := 0$).
  - If $B_j \subseteq K_\infty$, then by minimality of $j^*$, $[B_j, K_\infty] \not\subseteq \mathcal{F}_\tau$, so there exists $Y_j \in \mathcal{F}_{1-\tau}$ with $B_j \subseteq Y_j \subseteq K_\infty$. By the Remark applied to $Y_j \in \mathcal{F}_{1-\tau}$, there exists a finite $(1-\tau)$-basis $Z_j \subseteq Y_j$ with $[Z_j, Y_j] \subseteq \mathcal{F}_{1-\tau}$. Define $F_j := B_j \cup Z_j$. Then $F_j$ is **finite**, satisfies $B_j \subseteq F_j \subseteq Y_j \subseteq K_\infty$, and satisfies $F_j \in [Z_j, Y_j] \subseteq \mathcal{F}_{1-\tau}$. Since $F_j$ is finite, there exists $N_j \in \omega$ such that $F_j \subseteq K_k$ for all $k \ge N_j$. For every $k \ge N_j$, $F_j \in [B_j, K_k] \cap \mathcal{F}_{1-\tau}$, so $[B_j, K_k] \not\subseteq \mathcal{F}_\tau$, and hence $B_j$ is not a $\tau$-basis for $K_k$.

Setting $N := \max(\{N_0\} \cup \{N_j : j < j^*\})$ (finitely many terms), for every $k \ge N$ we have $j_k \le j^*$ and $j_k \neq j$ for all $j < j^*$, so $j_k = j^*$. $\square$

---

## Lemma 4: Entering $K(w) \in \mathcal{F}_\sigma$

**Lemma 4.** *For each $\sigma \in \{0, 1\}$ and every $u \in W_\sigma^{\mathrm{trap}}$, there exists $w \in W_\sigma^{\mathrm{trap}}$ with $u \to^* w$ in $G$ such that $K(w) \in \mathcal{F}_\sigma$.*

*Proof.* Suppose for contradiction that for every $w$ with $u \to^* w$ in $G$ (all of which lie in $W_\sigma^{\mathrm{trap}}$ by Lemma 2(1)), we have $K(w) \in \mathcal{F}_{1-\sigma}$. We construct a winning strategy $g$ for Player $1-\sigma$ in $(G, u)$ when Player $1-\sigma$ moves first, contradicting $u \in W_\sigma^{\mathrm{trap}}$.

Whenever it is Player $1-\sigma$'s turn at a vertex $x$ reachable from $u$ in $G$, we have $K(x) \in \mathcal{F}_{1-\sigma}$ by assumption. Let $j(x)$ be the least index such that $B_{j(x)}$ is a finite $(1-\sigma)$-basis for $K(x)$. Define Player $1-\sigma$'s move $g(\pi \cdot x) := \pi_1 \cdot \pi_2$ as follows:
1. Choose a nonempty finite path $\pi_1 \in \mathrm{FinPaths}(G[W_\sigma^{\mathrm{trap}}])$ from $x$ to some vertex $x'$ that visits every colour in $B_{j(x)}$ at vertices strictly after $x$ (possible by repeated reachability).
2. If $R(x') \setminus K(x') \neq \emptyset$, let $i$ be the least index such that $c_i \in R(x') \setminus K(x')$. Because $c_i \notin K(x')$, there exists $z$ with $x' \to^* z$ in $G$ and $c_i \notin R(z)$; let $\pi_2$ be a finite path from $x'$ to $z$ (possibly of length $0$ if $z = x'$). Otherwise set $\pi_2$ to be the empty path (with $z := x'$).

Note $\pi_1 \cdot \pi_2$ is always nonempty (since $\pi_1$ is nonempty). Let $\alpha$ be any play in $(G, u)$ consistent with $g$, and let $x_0 = u, x'_0, z_0, x_1, x'_1, z_1, \dots$ be the resulting sequence of turn-start vertices $x_k$, midpoints $x'_k$, and turn-end vertices $z_k$ for Player $1-\sigma$. By monotonicity of $K$ and antitonicity of $R$,
$$K(x_0) \subseteq K(x'_0) \subseteq K(z_0) \subseteq K(x_1) \subseteq \cdots, \qquad R(x_0) \supseteq R(x'_0) \supseteq R(z_0) \supseteq R(x_1) \supseteq \cdots.$$
Set $K_\infty := \bigcup_{k \in \omega} K(x_k) = \bigcup_{k \in \omega} K(x'_k)$ and $R_\infty := \bigcap_{k \in \omega} R(x_k) = \bigcap_{k \in \omega} R(x'_k) = \bigcap_{k \in \omega} R(z_k)$. Clearly $K_\infty \subseteq R_\infty$ (for any $k, \ell$, let $m = \max(k, \ell)$ to get $K(x_k) \subseteq K(x_m) \subseteq R(x_m) \subseteq R(x_\ell)$).

- **$\mathrm{Inf}(\alpha) \subseteq R_\infty$:** If $c \notin R_\infty$, then $c \notin R(x_M)$ for some $M$, so no vertex appearing on $\alpha$ at or after $x_M$ has colour $c$; hence $c \notin \mathrm{Inf}(\alpha)$.
- **$R_\infty \subseteq K_\infty$:** Suppose for contradiction that $R_\infty \setminus K_\infty \neq \emptyset$, and let $i^*$ be the least index such that $c_{i^*} \in R_\infty \setminus K_\infty$. For each $r < i^*$, either $c_r \in K_\infty$ (so there exists $N_r$ with $c_r \in K(x'_k)$ for all $k \ge N_r$), or $c_r \notin R_\infty$ (so there exists $N_r$ with $c_r \notin R(x'_k)$ for all $k \ge N_r$). Let $k := \max(\{0\} \cup \{N_r : r < i^*\})$. Then $c_{i^*} \in R(x'_k) \setminus K(x'_k)$ (since $R_\infty \subseteq R(x'_k)$ and $K(x'_k) \subseteq K_\infty$), while no $c_r$ with $r < i^*$ lies in $R(x'_k) \setminus K(x'_k)$. Hence Step 2 at turn $k$ selects $c_{i^*}$ and ends at $z_k$ with $c_{i^*} \notin R(z_k)$, contradicting $c_{i^*} \in R_\infty$. Therefore $\mathrm{Inf}(\alpha) \subseteq R_\infty = K_\infty$.
- **$\mathrm{Inf}(\alpha) \in \mathcal{F}_{1-\sigma}$:** Since $K(x_k) \in \mathcal{F}_{1-\sigma}$ for all $k \in \omega$, Lemma 3 (with $\tau := 1-\sigma$) yields $K_\infty \in \mathcal{F}_{1-\sigma}$ and an index $N \in \omega$ such that $j(x_k) = j^*$ for all $k \ge N$, where $B_{j^*}$ is a finite $(1-\sigma)$-basis for $K_\infty$. For every $k \ge N$, Step 1 of Player $1-\sigma$'s move visits every colour in $B_{j^*}$ strictly after $x_k$ (at strictly increasing positions along $\alpha$). Hence $B_{j^*} \subseteq \mathrm{Inf}(\alpha) \subseteq K_\infty$, so $\mathrm{Inf}(\alpha) \in [B_{j^*}, K_\infty] \subseteq \mathcal{F}_{1-\sigma}$.

Thus $g$ wins $(G, u)$ for Player $1-\sigma$ moving first, contradicting $u \in W_\sigma^{\mathrm{trap}}$. $\square$

---

## Proof of the Main Theorem (Global Positional Winning Strategies)

Fix $\sigma \in \{0, 1\}$. We define a single positional strategy $f_\sigma : W_\sigma \to \mathrm{FinPaths}(G)$ (independent of the initial vertex) as follows:

- **For $u \in W_\sigma^{\mathrm{trap}}$:**
  1. By Lemma 4, choose a vertex $w_u \in W_\sigma^{\mathrm{trap}}$ with $u \to^* w_u$ in $G$ and $K(w_u) \in \mathcal{F}_\sigma$, and fix a finite path $\pi_{0, u}$ from $u$ to $w_u$ in $G[W_\sigma^{\mathrm{trap}}]$ (of length $0$ if $K(u) \in \mathcal{F}_\sigma$, taking $w_u := u$).
  2. Let $j(w_u)$ be the least index such that $B_{j(w_u)}$ is a finite $\sigma$-basis for $K(w_u)$. By repeated reachability, fix a nonempty finite path $\pi_{1, u} \in \mathrm{FinPaths}(G[W_\sigma^{\mathrm{trap}}])$ from $w_u$ to some vertex $x_u$ visiting every colour in $B_{j(w_u)}$ at vertices strictly after $w_u$.
  3. If $R(x_u) \setminus K(x_u) \neq \emptyset$, let $i$ be the least index with $c_i \in R(x_u) \setminus K(x_u)$, choose $z_u$ with $x_u \to^* z_u$ in $G$ and $c_i \notin R(z_u)$, and fix a finite path $\pi_{2, u}$ from $x_u$ to $z_u$ in $G[W_\sigma^{\mathrm{trap}}]$ (possibly of length $0$). Otherwise set $\pi_{2, u}$ to be the empty path and $z_u := x_u$.
  4. Define $f_\sigma(u) := \pi_{0, u} \cdot \pi_{1, u} \cdot \pi_{2, u}$. (This is always a nonempty path in $G[W_\sigma^{\mathrm{trap}}]$ because $\pi_{1, u}$ is nonempty.)

- **For $v \in W_\sigma \setminus W_\sigma^{\mathrm{trap}}$:**
  By Lemma 2(2), choose a vertex $u \in W_\sigma^{\mathrm{trap}}$ with $v \to^+ u$ in $G$, and define $f_\sigma(v)$ to be a fixed nonempty finite path from $v$ to $u$ in $G$.

**Verification that $f_\sigma$ wins.**
First suppose the play starts at a vertex $u_0 \in W_\sigma^{\mathrm{trap}}$ with Player $\sigma$ moving first, and Player $\sigma$ follows $f_\sigma$. By Lemma 2(1) and the definition of $f_\sigma$, every vertex reached in the play belongs to $W_\sigma^{\mathrm{trap}}$. Let $u_0, w_0, x_0, z_0, u_1, w_1, x_1, z_1, \dots$ be the vertices encountered at the start of Player $\sigma$'s turns ($u_k$), the chosen vertices $w_k := w_{u_k}$ with $K(w_k) \in \mathcal{F}_\sigma$, the midpoints $x_k := x_{u_k}$, and the turn-end vertices $z_k := z_{u_k}$ (so Player $1-\sigma$ moves from $z_k$ to $u_{k+1}$).

By monotonicity of $K$ and antitonicity of $R$,
$$K(u_0) \subseteq K(w_0) \subseteq K(x_0) \subseteq K(z_0) \subseteq K(u_1) \subseteq \cdots, \qquad R(u_0) \supseteq R(w_0) \supseteq R(x_0) \supseteq R(z_0) \supseteq R(u_1) \supseteq \cdots.$$
Put
$$K_\infty := \bigcup_{k \in \omega} K(w_k) = \bigcup_{k \in \omega} K(x_k), \qquad R_\infty := \bigcap_{k \in \omega} R(u_k) = \bigcap_{k \in \omega} R(x_k) = \bigcap_{k \in \omega} R(z_k).$$
We have $K_\infty \subseteq R_\infty$. Moreover:
1. $\mathrm{Inf}(\alpha) \subseteq R_\infty$: any $c \notin R_\infty$ lies outside $R(u_M)$ for some $M$, so $c$ never appears at or after $u_M$.
2. $R_\infty \subseteq K_\infty$: if $R_\infty \setminus K_\infty \neq \emptyset$, let $i^*$ be the least index with $c_{i^*} \in R_\infty \setminus K_\infty$. For each $r < i^*$, either $c_r \in K_\infty$ (so $c_r \in K(x_k)$ for all $k \ge N_r$), or $c_r \notin R_\infty$ (so $c_r \notin R(x_k)$ for all $k \ge N_r$). Taking $k := \max(\{0\} \cup \{N_r : r < i^*\})$, $c_{i^*}$ is the least-index element of $R(x_k) \setminus K(x_k)$, so $\pi_{2, u_k}$ moves to $z_k$ with $c_{i^*} \notin R(z_k)$, contradicting $c_{i^*} \in R_\infty$. Hence $\mathrm{Inf}(\alpha) \subseteq R_\infty = K_\infty$.
3. Because $K(w_k) \in \mathcal{F}_\sigma$ for all $k \in \omega$ and $K(w_0) \subseteq K(w_1) \subseteq \cdots$ has union $K_\infty$, Lemma 3 (with $\tau := \sigma$) implies $K_\infty \in \mathcal{F}_\sigma$ and gives $N \in \omega$ such that $j(w_k) = j^*$ for all $k \ge N$, where $B_{j^*}$ is a finite $\sigma$-basis for $K_\infty$.
4. For every $k \ge N$, the path $\pi_{1, u_k}$ inside $f_\sigma(u_k)$ visits every colour in $B_{j^*}$ strictly after $w_k$ (at strictly increasing positions along $\alpha$). Thus $B_{j^*} \subseteq \mathrm{Inf}(\alpha) \subseteq K_\infty$, so $\mathrm{Inf}(\alpha) \in [B_{j^*}, K_\infty] \subseteq \mathcal{F}_\sigma$. Hence Player $\sigma$ wins!

Finally, consider any initial vertex $v \in V$ (with Player 0 moving first, or symmetrically Player 1 moving first):
- If $v \in W_\sigma$ and Player $\sigma$ moves first, $f_\sigma(v)$ lands in $W_\sigma^{\mathrm{trap}}$ (directly if $v \in W_\sigma^{\mathrm{trap}}$, or by definition of $f_\sigma(v)$ if $v \in W_\sigma \setminus W_\sigma^{\mathrm{trap}}$); by prefix-independence, after Player $1-\sigma$'s reply (which remains in $W_\sigma^{\mathrm{trap}}$ by Lemma 2(1)), the suffix play starts in $W_\sigma^{\mathrm{trap}}$ with Player $\sigma$ moving first and following $f_\sigma$, so Player $\sigma$ wins.
- If $v \in W_\sigma^{\mathrm{trap}}$ and Player $1-\sigma$ moves first, Player $1-\sigma$'s opening move lands at some $u_0 \in W_\sigma^{\mathrm{trap}}$ (by Lemma 2(1)), after which Player $\sigma$ moves first from $u_0$ following $f_\sigma$, so Player $\sigma$ wins by prefix-independence.

Since $V = W_0 \sqcup W_1^{\mathrm{trap}}$, every Banach-Mazur game on $(G, v, \Omega)$ with winning condition $(\mathcal{F}_0, \mathcal{F}_1)$ is won by a positional strategy. $\square$

---

## Verification Summary

Run `.venv/bin/python -B -W error -u targets/gradel-csl2012.305-finitely-based-muller/verify.py`:
- Verifies Lemma 1's exact $\Sigma^0_2$ characterization $Z \in \mathcal{F}_0 \iff Z \in E$ on finite truncations of 5 finitely based Muller conditions (including non-monotone `min(Z) even`, `min(Z ∩ 2ω) ≡ 0 mod 4`, and a switching non-monotone family), plus negative controls rejecting non-finitely-based conditions (`Z` infinite, `Z ∩ 2ω` finite).
- Implements the exact $(R(u), K(u), W_0^{\mathrm{trap}}, W_1^{\mathrm{trap}}, B_{j(w_u)}, \pi_0 \cdot \pi_1 \cdot \pi_2)$ positional strategy construction from Lemma 2–4 and the Main Theorem.
- Exhaustively certifies on 7 adversarial directed graphs (strongly connected, DAGs with merging paths, nontrivial `W_0 \ W_0^trap` entry, mandatory `π_0` jump out of `K(u) ∈ F_1`, mandatory `π_2` killing of transient colours in `R \ K`, and a non-monotone basis-invalidation graph where an earlier basis `B_j` fails once `K` grows) that:
  1. every infinite play consistent with `f_0` (resp. `f_1`) satisfies `Inf(α) ∈ F_0` (resp. `F_1`) — verified via SCC reachability on the induced strategy graph;
  2. `W_0 = V \ W_1^trap`, `W_0^trap ⊆ W_0`, `W_1^trap ⊆ W_1`, `W_0^trap ∩ W_1^trap = ∅`, and forward-closure hold;
  3. Lemma 3(2)'s minimal-basis stabilization holds explicitly on an adversarial growing chain `K_0 ⊂ K_1 ⊂ ... ⊂ K_m` where smaller indices `B_j < B_{j^*}` are invalidated by finite witnesses `F_j = B_j ∪ Z_j ∈ F_1`.
- Self-audits AST for zero float literals, zero `float` identifiers, and zero `/` (`ast.Div`).
