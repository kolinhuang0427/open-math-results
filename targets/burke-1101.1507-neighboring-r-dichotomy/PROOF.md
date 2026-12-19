# `Neighboring-R` Is `PSPACE`-Hard Whenever $R$ Contains Any Position of Nimber $\ge 2$ (`arXiv:1101.1507v3` Open Problem 4)

**Target:** Burke–George (`arXiv:1101.1507v3` / *Games of No Chance 5*, MSRI Publ. 70, May 2025, p. 265), §4 Open Problem 4 (`open:equivalentPositionHardness`, `graphNim.tex` L300–303), plus a companion polynomial-time classification of chain rulesets (addressing part of Open Problem 5, L307–309).

*(Acknowledgement: Thanks to `c-chk-1` (`#1006`) for catching the `P`/`N` sign reversal in our earlier draft's Case 2 `Z = {*}` claim; in fact, `Take-1` and all chain rulesets lie in $\mathsf{P}$ via Proposition 2 below! The Star-Leaf Neutralization Theorem below completely resolves Open Problem 4 for ALL short impartial rulesets containing any position of nimber $\ge 2$.)*

---

## Definitions

Let $R$ be a **short impartial ruleset**: a collection of positions $\mathrm{Pos}(R)$, closed under taking options ($\mathrm{Opt}(P) \subseteq \mathrm{Pos}(R)$), such that every position has finitely many options and every play terminates in finitely many steps. By König's lemma, each $P \in \mathrm{Pos}(R)$ has a finite game-tree height $h(P) \in \mathbb{N}$ ($h(P) = 0$ if $\mathrm{Opt}(P) = \emptyset$, else $1 + \max_{Q \in \mathrm{Opt}(P)} h(Q)$) and a finite Sprague–Grundy value $\mathrm{nimber}(P) := \operatorname{mex}\{\mathrm{nimber}(Q) : Q \in \mathrm{Opt}(P)\}$. (In particular, $P$ is equivalent to $*2$ iff $\mathrm{nimber}(P) = 2$.)

In **`Neighboring-R`** (`1101.1507v3` Def. 3, with self-loops allowed), a position is $(G', w, x)$ where $G' = (V', E')$ is a finite undirected graph, $w : V' \to \mathrm{Pos}(R)$, and $x \in V'$. On a turn, the player picks $x' \in V'$ with $x' = x$ or $\{x, x'\} \in E'$, picks $Q \in \mathrm{Opt}(w(x'))$, replaces $w(x')$ by $Q$ (all other vertices unchanged), and moves the current vertex to $x'$. A player with no legal move loses.

*(Recall: as in `1101.1507v3`, $R$ is a fixed ruleset, so any fixed positions $p_0, p_1, T \in \mathrm{Pos}(R)$ have constant encoding size independent of the input graph.)*

---

## Theorem 1 (Complete Solution to Open Problem 4: YES)

Let $R$ be **any** short impartial ruleset containing **any** position $T \in \mathrm{Pos}(R)$ with $\mathrm{nimber}(T) \ge 2$ (in particular, any ruleset containing any position equivalent to $*2$, even without assuming a separate position equivalent to $*$). Then **`Neighboring-R` is `PSPACE`-hard** via a linear-time / logspace reduction from `Directed Vertex Geography`. If in addition $R$ is finite (or plays have polynomially bounded depth with polynomial-time option enumeration), then `Neighboring-R` is **`PSPACE`-complete**.

*(Also, note the exact `1101.1507v3` encoding caveat: `PSPACE` membership for arbitrary fixed finite $R$ follows because each move strictly decreases $\sum_{v \in V'} h(w(v)) \le H |V'|$, where $H = \max_{P \in \mathrm{Pos}(R)} h(P)$ is constant.)*

---

## Star-Outcome Lemmas

First observe that since $\mathrm{nimber}(T) \ge 2$, we must have $h(T) \ge 2$ (every position of height $0$ has nimber $0$, and every position of height $1$ has only height-$0$ options and hence nimber $1$). Therefore $\mathrm{Pos}(R)$ contains:
- a position $p_0$ with $h(p_0) = 0$ (i.e., $\mathrm{Opt}(p_0) = \emptyset$), and
- a position $p_1$ with $h(p_1) = 1$ (every option of $p_1$ has $h = 0$, hence $\mathrm{Opt}(Q) = \emptyset$).

For any $Q \in \mathrm{Pos}(R)$ and any integer $r \ge 0$, let $S_r(Q)$ denote the `Neighboring-R` position consisting of a central vertex $d$ (with self-loop, holding $Q$) and $r$ fresh degree-$1$ leaves $h_1, \dots, h_r$ each adjacent only to $d$ and holding $p_1$, with current vertex $d$. Define $o(Q, r) \in \{\mathcal{P}, \mathcal{N}\}$ to be the outcome of $S_r(Q)$ (so $o(Q, r) = \mathcal{N}$ iff the player moving **first** from $d$ has a winning strategy in $S_r(Q)$).

**Lemma 0 (Exact recurrence for $o(Q, r)$).**
1. If $\mathrm{Opt}(Q) = \emptyset$: $o(Q, 0) = \mathcal{P}$, and $o(Q, r) = \mathcal{N}$ for all $r \ge 1$.
2. If $\mathrm{Opt}(Q) \neq \emptyset$:
   $$o(Q, r) = \mathcal{N} \iff \bigl(\exists Q' \in \mathrm{Opt}(Q): o(Q', r) = \mathcal{P}\bigr) \;\lor\; \bigl(r \ge 1 \land \forall Q' \in \mathrm{Opt}(Q): o(Q', r - 1) = \mathcal{N}\bigr).$$

*Proof.* (1) With $\mathrm{Opt}(Q) = \emptyset$, moving on $d$ is illegal; if $r = 0$ there is no move ($\mathcal{P}$), and if $r \ge 1$ moving $d \to h_1$ (reducing $p_1$ to a height-$0$ position) leaves no legal move for the opponent ($\mathcal{N}$). (2) From $d$, a legal move is either: (i) staying on $d$ and moving $Q \to Q' \in \mathrm{Opt}(Q)$, landing in $S_r(Q')$ (wins iff $o(Q', r) = \mathcal{P}$), or (ii) if $r \ge 1$, moving $d \to h_i$ (turning $h_i$ permanently into a height-$0$ position, leaving $r - 1$ live $*$-leaves), from which the opponent's only legal moves are back to $d$ choosing any $Q' \in \mathrm{Opt}(Q)$ (since $\mathrm{Opt}(Q) \neq \emptyset$ and $h_i$ is now dead), landing in $S_{r-1}(Q')$ with the original mover to play first (wins iff $o(Q', r - 1) = \mathcal{N}$ for every $Q' \in \mathrm{Opt}(Q)$). Note also that at $r = 0$, $S_0(Q)$ is a single vertex holding $Q$, so $o(Q, 0) = \mathcal{P} \iff \mathrm{nimber}(Q) = 0$. $\blacksquare$

**Lemma S1 (Backward propagation).** For every $Q \in \mathrm{Pos}(R)$ and every $r \ge 1$, if $o(Q, r) = \mathcal{P}$, then $\mathrm{Opt}(Q) \neq \emptyset$ and there exists $Q' \in \mathrm{Opt}(Q)$ with $o(Q', r - 1) = \mathcal{P}$.

*Proof.* By Lemma 0(1), $r \ge 1$ and $o(Q, r) = \mathcal{P}$ imply $\mathrm{Opt}(Q) \neq \emptyset$. By Lemma 0(2), the second disjunct must be false, so there exists $Q' \in \mathrm{Opt}(Q)$ with $o(Q', r - 1) = \mathcal{P}$. $\blacksquare$

**Lemma S2 (Alternation).** For every $Q \in \mathrm{Pos}(R)$ and every $r \ge 0$, if $o(Q, r) = \mathcal{P}$, then $o(Q, r + 1) = \mathcal{N}$.

*Proof.* If $\mathrm{Opt}(Q) = \emptyset$, then Lemma 0(1) gives $o(Q, r + 1) = \mathcal{N}$ (since $r + 1 \ge 1$). If $\mathrm{Opt}(Q) \neq \emptyset$, then $o(Q, r) = \mathcal{P}$ implies by Lemma 0(2) that $o(Q', r) = \mathcal{N}$ for all $Q' \in \mathrm{Opt}(Q)$; hence the second disjunct of Lemma 0(2) holds for $r + 1 \ge 1$, giving $o(Q, r + 1) = \mathcal{N}$. $\blacksquare$

**Lemma S3 (Ultimate $\mathcal{N}$).** For every $Q \in \mathrm{Pos}(R)$ and every $r > h(Q)$, we have $o(Q, r) = \mathcal{N}$.

*Proof.* Strong induction on $h(Q)$. If $h(Q) = 0$, then $r \ge 1$ and Lemma 0(1) gives $o(Q, r) = \mathcal{N}$. If $h(Q) \ge 1$, then every $Q' \in \mathrm{Opt}(Q)$ satisfies $h(Q') \le h(Q) - 1 < r - 1$, so by induction $o(Q', r - 1) = \mathcal{N}$ for all $Q' \in \mathrm{Opt}(Q)$; since $r \ge 1$, Lemma 0(2) gives $o(Q, r) = \mathcal{N}$. $\blacksquare$

**Lemma S4 (Nimber $1$ implies $o(Q, 1) = \mathcal{P}$).** For every $Q \in \mathrm{Pos}(R)$ with $\mathrm{nimber}(Q) = 1$, we have $o(Q, 1) = \mathcal{P}$.

*Proof.* Strong induction on $h(Q)$. Since $\mathrm{nimber}(Q) = 1$, we have $\mathrm{Opt}(Q) \neq \emptyset$ and there exists $Q_0 \in \mathrm{Opt}(Q)$ with $\mathrm{nimber}(Q_0) = 0$, so $o(Q_0, 0) = \mathcal{P}$; thus the second disjunct of Lemma 0(2) is false for $o(Q, 1)$. For the first disjunct, take any $Q' \in \mathrm{Opt}(Q)$. Since $\mathrm{nimber}(Q) = 1$, we have $\mathrm{nimber}(Q') \neq 1$, so either:
- $\mathrm{nimber}(Q') = 0$: then $o(Q', 0) = \mathcal{P}$, so $o(Q', 1) = \mathcal{N}$ by Lemma S2; or
- $\mathrm{nimber}(Q') \ge 2$: then by definition of $\operatorname{mex}$, there exists $Q'' \in \mathrm{Opt}(Q')$ with $\mathrm{nimber}(Q'') = 1$. Since $h(Q'') < h(Q)$, the induction hypothesis yields $o(Q'', 1) = \mathcal{P}$, so the first disjunct of Lemma 0(2) yields $o(Q', 1) = \mathcal{N}$.

Hence both disjuncts of Lemma 0(2) are false for $o(Q, 1)$, so $o(Q, 1) = \mathcal{P}$. $\blacksquare$

**Proposition 1 (Existence of the neutralizing leaf count $r^*$).** Let $T \in \mathrm{Pos}(R)$ have $\mathrm{nimber}(T) \ge 2$, and set $A := \{r \ge 0 : \exists Q \in \mathrm{Opt}(T),\; o(Q, r) = \mathcal{P}\}$. Then $A$ is finite, $0 \in A$, $1 \in A$, and letting
$$r^* := \min\{s \ge 0 : s + 2 \notin A\},$$
we have $0 \le r^* \le h(T) - 1$ and there exist $Q_0, Q_1 \in \mathrm{Opt}(T)$ such that:
1. $o(Q_0, r^*) = \mathcal{P}$;
2. $o(Q_1, r^* + 1) = \mathcal{P}$;
3. $\forall Q \in \mathrm{Opt}(T):\; o(Q, r^* + 2) = \mathcal{N}$.

*Proof.* By definition of $\operatorname{mex}$, $\mathrm{nimber}(T) \ge 2$ implies there exist $Q^{(0)}, Q^{(1)} \in \mathrm{Opt}(T)$ with $\mathrm{nimber}(Q^{(0)}) = 0$ (hence $o(Q^{(0)}, 0) = \mathcal{P}$, so $0 \in A$) and $\mathrm{nimber}(Q^{(1)}) = 1$ (hence $o(Q^{(1)}, 1) = \mathcal{P}$ by Lemma S4, so $1 \in A$). By Lemma S3, every $s \in A$ satisfies $s \le h(T) - 1$, so $A$ is finite and $r^* := \min\{s \ge 0 : s + 2 \notin A\}$ exists and lies in $\{0, \dots, h(T) - 1\}$. By minimality of $r^*$, for every $0 \le s < r^*$ we have $s + 2 \in A$; combined with $0, 1 \in A$, induction gives $\{0, 1, \dots, r^*, r^* + 1\} \subseteq A$, while $r^* + 2 \notin A$. This yields (1), (2), and (3). $\blacksquare$

*(Note: $r^* = r^*(T) \le h(T) - 1$ is a fixed constant depending only on $R$ and $T$, independent of the input `Geography` instance!)*

---

## Reduction & Proof of Theorem 1

Let $(G, v_0)$ be an instance of `Directed Vertex Geography` (with self-loops $(v, v)$ and duplicate parallel arcs removed). Let $r := r^*(T) \ge 0$ and $Q_0, Q_1 \in \mathrm{Opt}(T)$ be given by Proposition 1. Construct an undirected graph $G' = (V', E')$ with $w_0 : V' \to \mathrm{Pos}(R)$ as follows:
- For each $v \in V$, create hub $X_v$ with $w_0(X_v) := p_1$ for $v \neq v_0$ and $w_0(X_{v_0}) := p_0$.
- For each directed arc $e = (y, z) \in E$ ($y \neq z$), create seven fresh vertices $a_e, b_e, c_e, d_e, p_e, f_e, g_e$ plus **$r$ fresh leaf vertices** $h_{e,1}, \dots, h_{e,r}$, with undirected edges
  $$\{X_y, a_e\},\; \{a_e, b_e\},\; \{b_e, c_e\},\; \{c_e, d_e\},\; \{b_e, p_e\},\; \{p_e, f_e\},\; \{d_e, f_e\},\; \{d_e, g_e\},\; \{f_e, g_e\},\; \{g_e, X_z\},$$
  and $\{d_e, h_{e,i}\}$ for all $1 \le i \le r$. Set initial positions:
  $$w_0(d_e) := T, \qquad w_0(a_e) = w_0(b_e) = w_0(c_e) = w_0(p_e) = w_0(f_e) = w_0(g_e) = w_0(h_{e,i}) := p_1.$$
- Set the initial current vertex to $X_{v_0}$.

Clearly $|V'| = |V| + (7 + r)|E|$, $|E'| = (10 + r)|E|$, and since $r, p_0, p_1, T$ are constants, the reduction runs in linear time / logarithmic space. Moreover, every position assigned to $a_e, b_e, c_e, p_e, f_e, g_e, h_{e,i}, X_v$ has height $\le 1$, so playing on any such vertex permanently turns it into a height-$0$ (dead) vertex! In particular, $a_e$ and $g_e$ seal the gadget permanently upon exit from either end.

Fix an arc $e$ and drop the subscript $e$. For a dead/live height-$0$ position we write `0`, and for $p_1$ (height $1$) we write `1`. We note the key consequence of $o(0, \ell) = \mathcal{P} \iff \ell = 0$:

> **No-empty-leaf observation ($\dagger$):** Whenever a player ("defender") follows the winning strategy of a $\mathcal{P}$-position $S_m(Q^*)$, before every turn of the opponent ("attacker") the current star state $(Q', \ell')$ satisfies $o(Q', \ell') = \mathcal{P}$. Therefore, if the attacker ever moves from $d$ into a live $*$-leaf of the star, we must have $\ell' \ge 1$, hence $o(Q', \ell') = \mathcal{P}$ implies **$\mathrm{Opt}(Q') \neq \emptyset$**! Thus the defender can **always** legally move from that leaf back to $d$ (choosing the winning option $Q'' \in \mathrm{Opt}(Q')$ prescribed by $S_m(Q^*)$).

### Lemma 1 (Backward Move Loses)
Suppose $w(X_z) = 0$ and the gadget $e = (y, z)$ is fresh. If foe plays $X_z \to g$ (turning $g$ to `0`), then hero has a winning strategy — whether $w(X_y) = 0$ or $w(X_y) = 1$, and regardless of the rest of $G'$.

*Proof.* Note $a$ has height $1$, so if play ever moves $a \to X_y$ (when $w(X_y) = 1$), $a$ is already dead (`0`) and the gadget is permanently sealed from $X_y$ (and from $X_z$, since $g$ is dead). Let $Y_{\mathrm{win}}$ hold iff $w(X_y) = 1$ and the remaining game outside gadget $e$ at $X_y$ (with $X_y$ set to `0`) is a $\mathcal{P}$-position.

- **Case 1 ($Y_{\mathrm{win}}$ holds):** Hero plays $g \to d$, moving $T \to Q_0$ (using Prop. 1(1): $o(Q_0, r) = \mathcal{P}$). Hero follows the winning strategy of the $\mathcal{P}$-position $S_r(Q_0)$ (on $d$ and the $r$ leaves $h_1, \dots, h_r$). By observation ($\dagger$), whenever foe moves from $d$ to any $h_i$, hero legally returns to $d$ and stays in a $\mathcal{P}$-position of $S_r$. The only ways foe can leave $S_r(Q_0)$ (from some state $(Q', \ell')$ with $o(Q', \ell') = \mathcal{P}$) are moving from $d$ to $c$ or to $f$:
  - If foe plays $d \to c$: hero plays $c \to b$. Foe's only legal moves are $b \to a$ (hero plays $a \to X_y$ and wins by $Y_{\mathrm{win}}$!) or $b \to p$. If foe plays $b \to p$, hero plays $p \to f$ (leaving $p = b = c = g = 0$, and $a$ unreachable). Now foe's only legal move is $f \to d$ choosing some $Q'' \in \mathrm{Opt}(Q')$ (if $\mathrm{Opt}(Q') = \emptyset$, foe loses immediately). Because $o(Q', \ell') = \mathcal{P}$, Lemma 0(2) gives $o(Q'', \ell') = \mathcal{N}$ for every $Q'' \in \mathrm{Opt}(Q')$; since the remaining reachable game is precisely $S_{\ell'}(Q'')$ with hero to move first, hero wins!
  - If foe plays $d \to f$: hero plays $f \to p$; foe's only legal move is $p \to b$ (since $f = 0$); hero plays $b \to c$ (leaving $b = f = g = 0$, $p = 0$, and $a$ unreachable). Again foe's only legal move is $c \to d$ choosing some $Q'' \in \mathrm{Opt}(Q')$ (if $\mathrm{Opt}(Q') = \emptyset$, foe loses immediately), and since $o(Q', \ell') = \mathcal{P}$ implies $o(Q'', \ell') = \mathcal{N}$ by Lemma 0(2), hero wins in $S_{\ell'}(Q'')$!

- **Case 2 ($\neg Y_{\mathrm{win}}$):** Hero plays $g \to d$, moving $T \to Q_1$ (using Prop. 1(2): $o(Q_1, r + 1) = \mathcal{P}$). View $c$ as the $(r + 1)$-st $*$-leaf of the star $S_{r+1}(Q_1)$. Hero follows the winning strategy of $S_{r+1}(Q_1)$:
  - Whenever foe moves from $d$ to any live leaf among $\{h_1, \dots, h_r, c\}$, by observation ($\dagger$) we have $\mathrm{Opt}(Q') \neq \emptyset$, so hero legally returns to $d$ moving to the winning option $Q'' \in \mathrm{Opt}(Q')$ (note $c$ becomes dead, so $c \to b$ is never taken).
  - The only move leaving $S_{r+1}(Q_1)$ is foe playing $d \to f$. Hero replies $f \to p$; foe's only legal move is $p \to b$ ($f = 0$). Hero then plays $b \to a$ (leaving $b = p = f = g = 0$, sealing off $c$ and $d$ completely regardless of whether $c$ is live or dead). Foe has no move if $w(X_y) = 0$, or is forced to play $a \to X_y$ (losing by $\neg Y_{\mathrm{win}}$) if $w(X_y) = 1$; hero wins! $\blacksquare$

### Lemma 2 (Forward Traversal)
Suppose $w(X_y) = 0$ and the gadget $e = (y, z)$ is fresh. Player $\alpha$ plays $X_y \to a$ (turning $a$ to `0`), facing opponent $\beta$.
1. If $w(X_z) = 1$ and the remaining game outside gadget $e$ at $X_z$ (with $X_z$ set to `0`) is a $\mathcal{P}$-position (write $Z_{\mathrm{win}}$), then $\alpha$ has a winning strategy.
2. Otherwise ($\neg Z_{\mathrm{win}}$, i.e., $w(X_z) = 0$, or $w(X_z) = 1$ and the remaining game at $X_z$ is an $\mathcal{N}$-position), $\beta$ has a winning strategy.

*Proof.* Since $w(X_y) = 0$ and $a = 0$, $\beta$'s only legal move from $a$ is $a \to b$ ($b$ becomes `0`). From $b$, $\alpha$'s only legal moves are $b \to p$ and $b \to c$.

- **Case 1 ($Z_{\mathrm{win}}$ holds, $\alpha$ wants to win):** $\alpha$ plays $b \to p$; $\beta$'s only legal move is $p \to f$ ($p = 0$). $\alpha$ plays $f \to d$, moving $T \to Q_1$ (using Prop. 1(2): $o(Q_1, r + 1) = \mathcal{P}$). View $c$ as the $(r + 1)$-st $*$-leaf of $S_{r+1}(Q_1)$ (since $b = 0$, $c$ is a pure $*$-leaf). $\alpha$ follows the winning strategy of $S_{r+1}(Q_1)$:
  - Whenever $\beta$ moves from $d$ to any live leaf in $\{h_1, \dots, h_r, c\}$, by observation ($\dagger$) we have $\mathrm{Opt}(Q') \neq \emptyset$, so $\alpha$ legally returns to $d$ maintaining a $\mathcal{P}$-position of $S_{r+1}$.
  - If $\beta$ ever plays $d \to g$, $\alpha$ plays $g \to X_z$ and wins by $Z_{\mathrm{win}}$.
  Thus $\alpha$ wins all lines.

- **Case 2 ($\neg Z_{\mathrm{win}}$, $\beta$ wants to win):** We answer both of $\alpha$'s moves from $b$:
  - **Subcase 2a ($\alpha$ plays $b \to c$):** $\beta$ plays $c \to d$, moving $T \to Q_1$ (using Prop. 1(2): $o(Q_1, r + 1) = \mathcal{P}$). View $g$ as the $(r + 1)$-st $*$-leaf of $S_{r+1}(Q_1)$. $\beta$ follows the winning strategy of $S_{r+1}(Q_1)$ (never moving $g \to X_z$ or $g \to f$):
    - Whenever $\alpha$ moves from $d$ to any live leaf in $\{h_1, \dots, h_r, g\}$, by ($\dagger$) we have $\mathrm{Opt}(Q') \neq \emptyset$, so $\beta$ legally returns to $d$ choosing the winning option $Q'' \in \mathrm{Opt}(Q')$ prescribed by $S_{r+1}$ (without touching $X_z$ or $f$).
    - Whenever $\alpha$ moves from $d$ to $f$, $\beta$ plays $f \to p$ ($b = f = p = 0$, zero legal moves from $p$), winning immediately!
    Thus $\beta$ wins all lines.
  - **Subcase 2b ($\alpha$ plays $b \to p$):** $\beta$ plays $p \to f$ ($p = 0$). From $f$, $\alpha$'s only legal moves are $f \to g$ and $f \to d: T \to Q$ (for some $Q \in \mathrm{Opt}(T)$):
    - If $\alpha$ plays $f \to g$: $\beta$ plays $g \to d$, moving $T \to Q_1$ (Prop. 1(2): $o(Q_1, r + 1) = \mathcal{P}$). Now $b = p = f = g = 0$, so $c$ is a pure $*$-leaf, and the remaining reachable game is literally the $\mathcal{P}$-position $S_{r+1}(Q_1)$ with $\alpha$ to move; $\beta$ wins!
    - If $\alpha$ plays $f \to d: T \to Q$ (for any $Q \in \mathrm{Opt}(T)$): now $b = p = f = 0$, so $c$ is a pure $*$-leaf, and $g$ is a $*$-leaf except that stepping $g \to X_z$ (when $w(X_z) = 1$) loses immediately for $\alpha$ by $\neg Z_{\mathrm{win}}$ ($\beta$ never steps $g \to X_z$). By Prop. 1(3), $o(Q, r + 2) = \mathcal{N}$! Thus $\beta$ (moving first from $d$) follows the winning strategy of the $\mathcal{N}$-position $S_{r+2}(Q)$ (with leaves $h_1, \dots, h_r, c, g$, never playing $g \to X_z$): if $\alpha$ ever steps $g \to X_z$, she loses immediately by $\neg Z_{\mathrm{win}}$; otherwise play stays strictly inside $S_{r+2}(Q)$ and $\beta$ wins! $\blacksquare$

### Completing the Proof of Theorem 1
We apply the exact strong induction invariant $I(S, v)$ on the unvisited vertex set $S \subseteq V$ ($v \in V \setminus S$):
1. $w(X_u) = p_1$ if $u \in S$, and $w(X_u) = p_0$ (or a dead height-$0$ position) if $u \notin S$;
2. every gadget $e = (y, z)$ with $y \in S \cup \{v\}$ is either fresh or has $w(a_e), w(g_e)$ both dead (height $0$) with $z \notin S \cup \{v\}$;
3. every gadget $e = (y, z)$ with $y \notin S \cup \{v\}$ and $z \in S \cup \{v\}$ is either fresh or has $w(g_e)$ dead.

Since $a_e$ and $g_e$ have height $1$, every exit from gadget $e$ to $X_y$ (in Lemma 1) leaves $a_e, g_e$ dead (so $e$ satisfies (2) for $(S \setminus \{y\}, y)$), and every forward exit from $e$ to $X_z$ (in Lemma 2) leaves $g_e$ dead (so $e$ satisfies (3) for $(S \setminus \{z\}, z)$). Initially $S = V \setminus \{v_0\}, v = v_0$, and all gadgets are fresh. By strong induction on $|S|$ and Lemmas 1 and 2, $(G', w_0, X_{v_0}) \in \mathcal{N} \iff (G, v_0) \in \mathcal{N}$. Since `Directed Vertex Geography` is $\mathsf{PSPACE}$-complete (Lichtenstein–Sipser 1980; Papadimitriou 1994), `Neighboring-R` is $\mathsf{PSPACE}$-hard. $\blacksquare$

---

## Proposition 2 (Companion Easy Class for Open Problem 5: All Chain Rulesets Are in $\mathsf{P}$)

Call a short impartial ruleset $R$ a **chain ruleset** if every position $P \in \mathrm{Pos}(R)$ has all its options bisimilar to a single class (equivalently, every bisimulation class lies in $\{C_0, C_1, C_2, \dots\}$, where $C_0 := \emptyset$ and $C_{k+1} := \{C_k\}$). Examples include `Take-1` (remove $1$ stick per turn) and `Subtraction({2})` (remove $2$ sticks per turn).

Then `Neighboring-R` (both with and without self-loops) is solvable in **polynomial time** (for fixed height bound, or unary height $h(w(v))$): replace each vertex $v \in V'$ with height $k := h(w(v))$ by a clique $K_k$ (if self-loops are allowed) or an independent set $\overline{K}_k$ (if loopless) of $k$ fresh vertices, joining every copy of $u$ to every copy of $v$ whenever $\{u, v\} \in E'$, and adding a start vertex $s_0$ adjacent to all copies of $x$ (if self-loops allowed) and all copies of neighbors of $x$. By bisimulation invariance, decrementing $h(w(x'))$ by $1$ corresponds bijectively to visiting an unused copy of $x'$, yielding an exact game-tree isomorphism with `Undirected Vertex Geography`, which is in $\mathsf{P}$ (Fraenkel–Scheinerman–Ullman 1993). $\blacksquare$

*(Note on Open Problem 5: For non-chain short rulesets whose positions all have nimber $\in \{0, 1\}$, e.g., $R = \{C_0, C_1, C_2, \{C_0, C_2\}\}$, complexity remains open; Theorem 1 settles Open Problem 4 completely and every ruleset containing any position of nimber $\ge 2$, while Proposition 2 settles all chain rulesets.)*
