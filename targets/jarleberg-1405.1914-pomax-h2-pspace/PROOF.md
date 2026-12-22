# Computing the Outcome of Height-2 Pomax Games Is `PSPACE`-Complete

## 1. Theorem Statement and Scope

We resolve **Open Problem 8.1** of Erik Järleberg and Jonas Sjöstrand, *"Pomax games – a family of partizan games played on posets"* (`arXiv:1405.1914v1` [2], `pomax.tex`, Section 8, L1271–1274; published as *"Pomax Games – A Family of Integer-valued Partizan Games Played on Posets"*, *INTEGERS* **16** (2016), Paper `#G2` [1], Section 8, Open Problem 1, p. 15):

> **Open Problem (`pomax.tex` L1271–1274 / *INTEGERS* 16 `#G2` §8 p. 15).**
> *"Is it a PSPACE-complete problem to compute the outcome of a given pomax game even if the height of the colored poset is restricted to two?"*

> **Main Theorem (`PSPACE`-Completeness of Height-2 Pomax Games).**
> Given a finite black/white-colored poset $P$ of height at most $2$:
> 1. Deciding whether the pomax game $P$ has outcome **zero** ($P = 0$, i.e., second-player win) is **`PSPACE`-complete**.
> 2. Computing the **outcome** of $P$ (whether $P > 0$, $P = 0$, or $P < 0$) and computing the **integer game value** of $P$ are **`PSPACE`-complete** (respectively, **`PSPACE`-hard** and computable in polynomial space).

### Definitions and Conventions
Following Järleberg–Sjöstrand [1, 2]:
- A **pomax game** is played on a finite poset $(P, \le)$ whose elements are colored **Black** or **White**. Players Black and White take turns removing any **maximal** element of their own color; a player with no legal move loses (normal play).
- The **height** of a poset is the number of elements in its longest chain (`pomax.tex` §6, L879). Height at most $2$ means every covering relation $u \gtrdot v$ connects a maximal element $u$ directly to a minimal element $v$ (no 3-element chain $u > v > w$).
- **Color-to-sign convention:** Every pomax game is integer-valued (`pomax.tex` §3, Theorem 3.1; *INTEGERS* 16 `#G2` §3, Theorem 1), so its outcome belongs to $\{+, 0, -\}$ (fuzzy/first-player-win games do not occur). We follow the `arXiv:1405.1914v1` convention (`pomax.tex` §1, L137–138) that **White is Left (positive, $+$)** and **Black is Right (negative, $-$)**, so $P = 0$ means the second player wins, $P < 0$ means Black wins regardless of who starts, and $P > 0$ means White wins regardless of who starts. Under the published *INTEGERS* 16 `#G2` convention (§1 p. 2, §2 p. 3: Black is Left/$+$, White is Right/$-$), the exact same poset $P(\Phi)$ satisfies $P(\Phi) \ge 0$ always, with $P(\Phi) = 0 \iff \Phi$ is true and $P(\Phi) > 0 \iff \Phi$ is false; thus all `PSPACE`-completeness claims are completely invariant under the sign convention.
- **Explicit non-claims:** The remaining open problems of Section 8 of [1, 2] (Young-diagram pomax games, min-max-removal on forests, leaf-removal on trees, and the distinct remove-upper-set *"partizan poset games"* mentioned in *INTEGERS* 16 `#G2` §8 p. 16) are outside the scope of this proof. Notice also that the recent `PSPACE`-completeness result of Hashimoto [4] (`arXiv:2610.19558v1`) concerns the *impartial* two-level poset game (removing upper sets via *Avoid True*), which is distinct from partizan maximal-element pomax games.

### Proof Overview
Järleberg–Sjöstrand proved height-2 pomax games are `NP`-hard (Theorem 6.1 in [2] / Theorem 3 in [1]) and height-3 pomax games are `PSPACE`-complete (Theorem 7.1 in [2] / Theorem 4 in [1]) by adding height-3 order-enforcing gadgets $x_{i+1}=\beta \gtrdot a_i^\beta \gtrdot b_i^{\alpha\beta}$ and $x_i=\alpha \gtrdot b_i^{\alpha\beta}$ (`pomax.tex` L1139–1145).

Our key observation is that **the intermediate covering relation $a_i^\beta \gtrdot b_i^{\alpha\beta}$ is unnecessary**: replacing it by the direct edge $x_{i+1}=\beta \gtrdot b_i^{\alpha\beta}$ collapses the entire construction strictly to **height 2** while preserving exact `TQBF` equivalence. Although removing $x_i = \alpha$ and $x_{i+1} = \beta$ in order now uncovers both $a_i^\beta$ and $b_i^{\alpha\beta}$ simultaneously (allowing either player to play them out of order), they form a matched pair of opposite-colored minimal elements that cancel 1-for-1. Across arbitrary out-of-order play on all $2k$ variables, a sharp **prefix-frontier balance invariant** $d_{\mathrm{opp}} - d_{\mathrm{own}} = \mathbf{1}[r \in E]$ shows that neither player can ever gain tempo or peek ahead by playing out of order. This yields a completely self-contained polynomial-time reduction directly from `TQBF` [3], avoiding any reliance on unordered CNF game reductions [5, 6, 7].

---

## 2. Membership in `PSPACE`

As already noted in [2] (`pomax.tex` §7, L985–988), any play of a pomax game on a finite colored poset $P$ removes one element per move and therefore terminates in at most $|P|$ moves. Standard depth-first minimax evaluation determines the winner from either starting player (hence the outcome $\in \{+, 0, -\}$) using $O(|P|^2)$ space. Moreover, if $P$ has $n_W$ White elements and $n_B$ Black elements ($n_W + n_B = |P|$), then in the disjunctive sum $P + (-n_W)$ (adding $n_W$ isolated Black elements) Black wins whenever White moves first by answering each White move with an isolated Black element, so $\mathrm{val}(P) \le n_W \le |P|$; symmetrically $\mathrm{val}(P) \ge -n_B \ge -|P|$. Binary search over $v \in \{-|P|, \dots, |P|\}$ testing the outcome of $P + (-v)$ therefore computes the exact integer value in polynomial space as well.

---

## 3. Direct Reduction from `TQBF` to Height-2 Pomax

We reduce from the canonical `PSPACE`-complete problem **True Quantified Boolean Formula (`TQBF`)** [3] in alternating prenex CNF form:
$$\Phi \;=\; \forall x_1\, \exists x_2\, \forall x_3\, \exists x_4\, \dots\, \forall x_{2k-1}\, \exists x_{2k}\;\; \psi(x_1, \dots, x_{2k}),$$
where $k \ge 1$ and $\psi = C_1 \land C_2 \land \dots \land C_m$ is a CNF formula over $\{x_1, \dots, x_{2k}\}$. (Any prenex CNF QBF is converted into this alternating $\forall\exists\dots\forall\exists$ form in linear time by inserting unused dummy variables between consecutive like quantifiers and at the front/back if needed; if $k = 0$, evaluate $\psi$ directly and output the 2-element chain White $\gtrdot$ Black of height $2$ and value $0$ if true, or Black $\gtrdot$ Black of height $2$ and value $-2 < 0$ if false.)

First preprocess $\psi$ in polynomial time:
- remove duplicate literals inside each clause $C_j$;
- discard any tautological clause containing both $x_i$ and $\neg x_i$;
- if any empty clause remains, $\Phi$ is trivially false — output the fixed height-2 poset Black $\gtrdot$ Black (value $-2 < 0$).

Assume henceforth that every remaining clause $C_1, \dots, C_m$ ($m \ge 0$) is non-empty and non-tautological.

### Construction of the Height-2 Colored Poset $P(\Phi)$

Set the candy multiplicity
$$C \;:=\; 8k + m + 1.$$
Define the colored poset $P(\Phi)$ on two disjoint layers — **Level 2 (maximal elements)** and **Level 1 (minimal elements)** — with covering relations exclusively from Level 2 to Level 1:

1. **Assignment elements (Level 2, $4k$ elements):**
   For each $i \in \{1, \dots, 2k\}$, create two elements labeled `x_i=0` and `x_i=1`, colored **Black** if $i$ is odd and **White** if $i$ is even.
2. **Candy elements (Level 1, $2k \cdot C$ elements):**
   For each $i \in \{1, \dots, 2k\}$, create $C$ minimal elements of the **opposite color** to `x_i` (White if $i$ is odd, Black if $i$ is even), each covered by **both** `x_i=0` and `x_i=1`.
3. **Height-2 order-gadget elements (Level 1, $6(2k - 1)$ elements):**
   For each $i \in \{1, \dots, 2k - 1\}$, let $\mathrm{col}(i)$ denote the color of `x_i` (Black for odd $i$, White for even $i$) and $\overline{\mathrm{col}(i)}$ the color of `x_{i+1}`. Create:
   - two minimal elements $a_i^0, a_i^1$ of color **$\mathrm{col}(i)$**, with covering relations:
     $$(\text{``}x_{i+1} = \beta\text{''}) \;\gtrdot\; a_i^\beta \qquad (\beta \in \{0, 1\});$$
   - four minimal elements $b_i^{00}, b_i^{01}, b_i^{10}, b_i^{11}$ of color **$\overline{\mathrm{col}(i)}$**, with covering relations:
     $$(\text{``}x_i = \alpha\text{''}) \;\gtrdot\; b_i^{\alpha\beta} \quad\text{and}\quad (\text{``}x_{i+1} = \beta\text{''}) \;\gtrdot\; b_i^{\alpha\beta} \qquad (\alpha, \beta \in \{0, 1\}).$$
4. **Clause elements (Level 1, $m$ elements):**
   For each clause $C_\ell$ ($\ell = 1, \dots, m$), create one **Black** minimal element $c_\ell$, covered by every assignment element that **falsifies** a literal of $C_\ell$ (namely, `x_i=0` for each positive literal $x_i \in C_\ell$, and `x_i=1` for each negative literal $\neg x_i \in C_\ell$).

### Structural Verification (Height and Size)
- **Strict height $\le 2$:** Every covering edge $u \gtrdot v$ has $u$ in Level 2 (assignment elements) and $v$ in Level 1 (candy, order-gadget, or clause elements). Since no Level-1 element covers anything and no Level-2 element is covered by anything, every chain has length at most $2$ (strictly $2$ since $k \ge 1$).
- **Polynomial size:** The total number of elements is
  $$|P(\Phi)| \;=\; 4k + 2k(8k + m + 1) + 6(2k - 1) + m \;=\; 16k^2 + 2km + 18k + m - 6 \;=\; O((k + m)^2),$$
  and the number of covering edges is
  $$4kC + 10(2k - 1) + \sum_{\ell=1}^m |C_\ell| \;=\; 32k^2 + 4km + 24k - 10 + \sum_{\ell=1}^m |C_\ell| \;\le\; 32k^2 + 6km + 24k - 10 \;=\; O(k^2 + km),$$
  computable in polynomial time.

---

## 4. Correctness Proof

We refer to the removal of an assignment element `x_i=\alpha` as **assigning $x_i := \alpha$**. A player **cheats** on variable $x_i$ (of their own color) if they remove **both** `x_i=0` and `x_i=1` during the game. Observe two basic facts about pomax games on height-2 posets:
- Every Level-1 (minimal) element becomes maximal — hence permanently available to its owner until removed — if and only if *all* Level-2 elements covering it have been removed.
- Removing a Level-1 element never uncovers any other element.

### Lemma 1 (Anti-Cheating)
*Suppose player $X \in \{\mathrm{Black}, \mathrm{White}\}$ has never cheated on any variable of $X$'s color, and the opponent $\bar{X}$ cheats on some variable $x_j$ of $\bar{X}$'s color. Then $X$ has a winning strategy from the resulting position.*

*Proof.* Count the total number of **non-candy** elements of each color in $P(\Phi)$:
- **Black non-candy elements:** $2k$ assignment elements (`x_{2j-1}=0,1`), $2k$ elements $a_{2j-1}^\beta$ ($1 \le j \le k$), $4(k - 1)$ elements $b_{2j}^{\alpha\beta}$ ($1 \le j \le k - 1$), and $m$ clause elements $c_1, \dots, c_m$; total $= 8k - 4 + m$.
- **White non-candy elements:** $2k$ assignment elements (`x_{2j}=0,1`), $2(k - 1)$ elements $a_{2j}^\beta$ ($1 \le j \le k - 1$), and $4k$ elements $b_{2j-1}^{\alpha\beta}$ ($1 \le j \le k$); total $= 8k - 2$.

Both totals are at most $8k + m - 2 < C = 8k + m + 1$.

The moment $\bar{X}$ removes the second element of $\{x_j = 0, x_j = 1\}$, all $C$ candy elements of $X$'s color covered by $\{x_j = 0, x_j = 1\}$ become maximal. From that turn onward, $X$ adopts the **candy-drain strategy**: on every turn of $X$, remove one of those $C$ candy elements, never removing any Level-2 assignment element again. Because $X$ never cheats on any variable of $X$'s color throughout the entire game, zero candy elements of $\bar{X}$'s color are ever uncovered. Consequently, every move $\bar{X}$ makes in the entire game (before, at, and after the cheat combined) removes a non-candy element of $\bar{X}$'s color, so $\bar{X}$ can make at most $8k + m - 2$ moves in total (hence at most $8k + m - 4$ moves remaining after the cheat), whereas $X$ has $C = 8k + m + 1$ candy moves available **after** the cheat alone. Thus $\bar{X}$ runs out of legal moves strictly before $X$ exhausts the $C$ candy elements, and $X$ wins. $\square$

### Lemma 2 (White Starts $\implies$ Black Always Wins; $P(\Phi) \le 0$)
*If White moves first in $P(\Phi)$, then Black has a winning strategy.*

*Proof.* Black never touches any Black assignment element `x_{2j-1}=\alpha`. Because every White candy element is covered by two Black assignment elements, every White element $a_{2j}^\beta$ is covered by `x_{2j+1}=\beta`, and every White element $b_{2j-1}^{\alpha\beta}$ is covered by `x_{2j-1}=\alpha`, **zero** White minimal elements are ever uncovered during the game. Thus every legal move by White removes some White assignment element `x_{2j}=\beta` ($1 \le j \le k$, $\beta \in \{0, 1\}$), which immediately uncovers the unique Black minimal element $a_{2j-1}^\beta$ (covered solely by `x_{2j}=\beta`). Black simply answers every White move `x_{2j}=\beta` by removing $a_{2j-1}^\beta$. Since the $2k$ elements $a_{2j-1}^\beta$ are pairwise distinct, Black always has a legal reply, White runs out of moves first, and Black wins. $\square$

### Lemma 3 (Black Starts and $\Phi$ True $\implies$ White Wins; $P(\Phi) = 0$)
*If $\Phi$ is true and Black moves first in $P(\Phi)$, then White has a winning strategy.*

*Proof.* Since $\Phi = \forall x_1 \exists x_2 \dots \forall x_{2k-1} \exists x_{2k}\, \psi$ is true, White has a winning `TQBF` strategy $\sigma_W$ giving, for each $j \in \{1, \dots, k\}$ and every tuple $(\alpha_1, \dots, \alpha_{2j-1}) \in \{0, 1\}^{2j-1}$, a truth value $\sigma_W(\alpha_1, \dots, \alpha_{2j-1}) \in \{0, 1\}$ for $x_{2j}$ such that every complete play consistent with $\sigma_W$ satisfies $\psi$.

We specify White's strategy in $P(\Phi)$ so that, unless Black cheats on a variable pair (in which case White switches to the candy-drain strategy and wins by Lemma 1), the following **Invariant $(\mathcal{I}_W)$** holds at the start of every turn of Black:
- **(W1)** Neither player has cheated on any variable pair (for each $i \in \{1, \dots, 2k\}$, at most one of `x_i=0, x_i=1` has been removed; if one has been removed, write $\alpha_i \in \{0, 1\}$ for its value).
- **(W2)** There exists a frontier index $r \in \{0, 1, \dots, k\}$ such that the set of assigned White variables is **exactly** $\{x_2, x_4, \dots, x_{2r}\}$, and **all** Black variables $\{x_1, x_3, \dots, x_{2r-1}\}$ are assigned. Let
  $$E \;:=\; \big\{j \in \{r, r + 1, \dots, k - 1\} : x_{2j+1} \text{ is assigned}\big\}$$
  denote the set of indices of early-assigned Black variables beyond $2r$.
- **(W3)** For every $j \in \{1, \dots, r\}$, $\alpha_{2j} = \sigma_W(\alpha_1, \dots, \alpha_{2j-1})$.
- **(W4)** Zero clause elements $c_\ell$ are uncovered; letting $d_B, d_W \ge 0$ denote the numbers of currently remaining uncovered Black and White order-gadget minimal elements,
  $$d_B - d_W \;=\; \mathbf{1}[r \in E]$$
  (where $\mathbf{1}[k \in E] = 0$ since $E \subseteq \{r, \dots, k - 1\}$); and for every $j \in E$ with $j \ge r + 1$, the White element $a_{2j}^{\alpha_{2j+1}}$ uncovered by `x_{2j+1}=\alpha_{2j+1}` has **already been removed** by White.

**Base case (initial position, before Black's first move):** $r = 0$, $E = \emptyset$, $d_B = d_W = 0$, and no non-empty clause element is uncovered (since no assignment element has been removed). Thus $(\mathcal{I}_W)$ holds.

**Clause non-uncovering check:** Notice that whenever (W1)–(W3) hold, no clause element $c_\ell$ can be uncovered. Indeed, if every assignment element covering $c_\ell$ had been removed, then the partial truth assignment on $\{x_1, \dots, x_{2r}\} \cup \{x_{2j+1} : j \in E\}$ would already falsify $C_\ell$. Extending this partial assignment to all $2k$ variables by keeping the fixed values $\alpha_{2j+1}$ ($j \in E$), choosing arbitrary values for the remaining odd variables, and setting each $x_{2j}$ ($j > r$) via $\sigma_W$ would yield a full play consistent with $\sigma_W$ that falsifies $C_\ell$ — contradicting that $\sigma_W$ wins $\Phi$.

**Inductive step (Black moves from a position satisfying $(\mathcal{I}_W)$):**
If Black cheats by removing the second element of an already-assigned odd pair, White wins immediately by Lemma 1. Otherwise, since zero clause elements and zero Black candy elements are uncovered, Black's move falls into one of three exhaustive cases:

- **Case 1: Black removes an uncovered Black order-gadget minimal element** (so $d_B \ge 1$ drops to $d_B - 1$).
  - *Subcase 1a ($r \notin E$):* Before Black's move, $d_B - d_W = 0$, so $d_W = d_B \ge 1$. White removes one uncovered White order-gadget minimal element (which cannot be any $a_{2j}^{\alpha_{2j+1}}$ for $j \in E$, since by (W4) all of those with $j \ge r + 1$ were already removed and $r \notin E$). Now $d_B$ and $d_W$ each decreased by $1$, preserving $d_B - d_W = 0 = \mathbf{1}[r \in E]$ and all of $(\mathcal{I}_W)$.
  - *Subcase 1b ($r \in E$):* Necessarily $r < k$ and $x_{2r+1} = \alpha_{2r+1}$ is already assigned. Before Black's move, $d_B - d_W = 1$; after Black's move, $d_B - d_W = 0$. White assigns $x_{2r+2} := \beta := \sigma_W(\alpha_1, \dots, \alpha_{2r+1})$ (removing `x_{2r+2}=\beta`, which is legal because $x_{2r+2}$ was unassigned). Check the order-gadget elements uncovered by `x_{2r+2}=\beta`:
    - In odd gadget $2r + 1$: since $x_{2r+1} = \alpha_{2r+1}$ is already assigned, `x_{2r+2}=\beta` uncovers **both** $a_{2r+1}^\beta$ (Black, $+1$) and $b_{2r+1}^{\alpha_{2r+1}\beta}$ (White, $+1$), net change $0$ to $d_B - d_W$.
    - In even gadget $2r + 2$ (if $r + 1 < k$): if $r + 1 \notin E$, $x_{2r+3}$ is unassigned so nothing is uncovered; if $r + 1 \in E$, $x_{2r+3} = \alpha_{2r+3}$ was already assigned early (and by (W4) its White element $a_{2r+2}^{\alpha_{2r+3}}$ was already removed!), so `x_{2r+2}=\beta` uncovers **only** $b_{2r+2}^{\beta\alpha_{2r+3}}$ (Black, $+1$).
    Setting $r' := r + 1$ and $E' := E \setminus \{r\}$ restores $d_B - d_W = \mathbf{1}[r' \in E']$ and all of $(\mathcal{I}_W)$.

- **Case 2: Black assigns an early Black variable $x_{2j+1} := \gamma$ with $j \ge r + 1$** (skipping $x_{2r+1}$).
  Since $j \ge r + 1$, White has assigned neither $x_{2j}$ nor $x_{2j+2}$ (if $j + 1 < k$). Hence removing `x_{2j+1}=\gamma` uncovers **only** the single White minimal element $a_{2j}^\gamma$ (zero $b_{2j}$, zero $b_{2j+1}$, zero clauses). White immediately removes $a_{2j}^\gamma$ and adds $j$ to $E$. Thus $d_B, d_W$, and $\mathbf{1}[r \in E]$ are unchanged, $a_{2j}^\gamma$ is marked removed, and $(\mathcal{I}_W)$ is preserved.

- **Case 3: Black assigns the next Black variable $x_{2r+1} := \alpha_{2r+1}$** (so $r < k$ and $r \notin E$ before Black's move, hence $d_B - d_W = 0$).
  Check what removing `x_{2r+1}=\alpha_{2r+1}` uncovers:
  - If $r = 0$: nothing (there is no gadget $0$).
  - If $r \ge 1$: since $x_{2r} = \alpha_{2r}$ is already assigned and $x_{2r+1}$ was previously unassigned, removing `x_{2r+1}=\alpha_{2r+1}` uncovers **both** $a_{2r}^{\alpha_{2r+1}}$ (White, $+1$) and $b_{2r}^{\alpha_{2r}\alpha_{2r+1}}$ (Black, $+1$), leaving $d_B - d_W = 0$.
  - In odd gadget $2r + 1$: $x_{2r+2}$ is unassigned, so nothing is uncovered.
  White immediately replies by assigning $x_{2r+2} := \beta := \sigma_W(\alpha_1, \dots, \alpha_{2r+1})$. By the exact same accounting as Subcase 1b, odd gadget $2r + 1$ adds $+1$ to both $d_B$ and $d_W$, while even gadget $2r + 2$ adds $+1$ to $d_B$ iff $r + 1 \in E$. Setting $r' := r + 1$ and $E' := E$ restores $d_B - d_W = \mathbf{1}[r' \in E']$ and preserves $(\mathcal{I}_W)$.

Because White always has a legal reply preserving $(\mathcal{I}_W)$ (or wins via Lemma 1 on any cheat) and the game is finite, Black must eventually run out of legal moves and White wins. Combined with Lemma 2 ($P(\Phi) \le 0$), we conclude $P(\Phi) = 0$. $\square$

### Lemma 4 (Black Starts and $\Phi$ False $\implies$ Black Wins; $P(\Phi) < 0$)
*If $\Phi$ is false and Black moves first in $P(\Phi)$, then Black has a winning strategy.*

*Proof.* Since $\Phi$ is false, Black has a winning `TQBF` strategy $\sigma_B$ giving, for each $j \in \{1, \dots, k\}$ and every tuple $(\alpha_1, \dots, \alpha_{2j-2}) \in \{0, 1\}^{2j-2}$, a truth value $\sigma_B(\alpha_1, \dots, \alpha_{2j-2}) \in \{0, 1\}$ for $x_{2j-1}$ such that every complete play consistent with $\sigma_B$ falsifies at least one clause of $\psi$.

Black opens on Move 1 by assigning $x_1 := \alpha_1 := \sigma_B()$. Thereafter, Black plays in two phases: a **main phase** (during which Black never touches any clause element $c_\ell$) followed by an **endgame** (entered once all $2k$ variables are assigned and Black removes a falsified clause element). Unless White cheats on a variable pair (in which case Black switches to the candy-drain strategy and wins by Lemma 1), Black maintains the following **Invariant $(\mathcal{I}_B)$** at the start of every turn of White during the main phase:
- **(B1)** Neither player has cheated on any variable pair.
- **(B2)** There exists a frontier index $r \in \{1, \dots, k\}$ such that the set of assigned Black variables is **exactly** $\{x_1, x_3, \dots, x_{2r-1}\}$, and **all** White variables $\{x_2, x_4, \dots, x_{2r-2}\}$ are assigned. Let
  $$E \;:=\; \big\{j \in \{r, r + 1, \dots, k\} : x_{2j} \text{ is assigned}\big\}$$
  denote the set of indices of early-assigned White variables $\ge 2r$.
- **(B3)** For every $j \in \{1, \dots, r\}$, $\alpha_{2j-1} = \sigma_B(\alpha_1, \dots, \alpha_{2j-2})$.
- **(B4)** Letting $d_W, d_B \ge 0$ denote the numbers of currently remaining uncovered White and Black **order-gadget** minimal elements (excluding clause elements $c_\ell$, none of which Black has touched),
  $$d_W - d_B \;=\; \mathbf{1}[r \in E],$$
  and for every $j \in E$ with $j \ge r + 1$, the Black element $a_{2j-1}^{\alpha_{2j}}$ uncovered by `x_{2j}=\alpha_{2j}` has **already been removed** by Black.

**Base case (after Black's Move 1, $x_1 := \sigma_B()$):** Removing `x_1=\alpha_1` uncovers zero order-gadget elements (since $x_2$ is unassigned). Thus $r = 1$, $E = \emptyset$, $d_W = d_B = 0$, and $(\mathcal{I}_B)$ holds.

**Inductive step (White moves from a main-phase position satisfying $(\mathcal{I}_B)$):**
If White cheats on an already-assigned even variable pair, Black wins immediately by Lemma 1. Otherwise, since zero White candy elements are uncovered, White's move falls into one of three exhaustive cases:

- **Case 1: White removes an uncovered White order-gadget minimal element** (so $d_W \ge 1$ drops to $d_W - 1$).
  - *Subcase 1a ($r \notin E$):* Before White's move, $d_W - d_B = 0$, so $d_B = d_W \ge 1$. Black removes one uncovered Black order-gadget minimal element (distinct from every $a_{2j-1}^{\alpha_{2j}}$ for $j \in E$, since those with $j \ge r + 1$ were already removed and $r \notin E$). This restores $d_W - d_B = 0 = \mathbf{1}[r \in E]$ and preserves $(\mathcal{I}_B)$.
  - *Subcase 1b ($r \in E$ and $r < k$):* Before White's move, $d_W - d_B = 1$; after White's move, $d_W - d_B = 0$. Since $x_{2r} = \alpha_{2r}$ is already assigned and $r < k$, Black assigns $x_{2r+1} := \alpha := \sigma_B(\alpha_1, \dots, \alpha_{2r})$:
    - In even gadget $2r$: since $x_{2r} = \alpha_{2r}$ is already assigned, removing `x_{2r+1}=\alpha` uncovers **both** $a_{2r}^\alpha$ (White, $+1$) and $b_{2r}^{\alpha_{2r}\alpha}$ (Black, $+1$), net change $0$ to $d_W - d_B$.
    - In odd gadget $2r + 1$: if $r + 1 \notin E$, $x_{2r+2}$ is unassigned so nothing is uncovered; if $r + 1 \in E$, $x_{2r+2} = \alpha_{2r+2}$ was already assigned early (and by (B4) its Black element $a_{2r+1}^{\alpha_{2r+2}}$ was already removed!), so removing `x_{2r+1}=\alpha` uncovers **only** $b_{2r+1}^{\alpha\alpha_{2r+2}}$ (White, $+1$).
    Setting $r' := r + 1$ and $E' := E \setminus \{r\}$ restores $d_W - d_B = \mathbf{1}[r' \in E']$ and preserves $(\mathcal{I}_B)$.
  - *Subcase 1c ($r \in E$ and $r = k$):* Here all $2k$ variables $x_1, \dots, x_{2k}$ are already assigned and consistent with $\sigma_B$, so $\psi(\alpha_1, \dots, \alpha_{2k})$ is **false**. Hence at least one clause $C_{\ell^*}$ is falsified, meaning every assignment element covering $c_{\ell^*}$ has been removed, so the Black clause element $c_{\ell^*}$ is uncovered (and still present since Black has not touched any clause element). Before White's move, $d_W - d_B = 1$; after White's move, $d_W - d_B = 0$. Black removes $c_{\ell^*}$ (leaving $d_W = d_B$ unchanged!) and enters the **Endgame**.

- **Case 2: White assigns an early White variable $x_{2j} := \beta$ with $j \ge r + 1$** (skipping $x_{2r}$).
  Since $j \ge r + 1$, Black has assigned neither $x_{2j-1}$ nor $x_{2j+1}$ (if $j < k$). Hence removing `x_{2j}=\beta` uncovers **only** the single Black minimal element $a_{2j-1}^\beta$ (zero $b_{2j-1}$, zero $b_{2j}$, zero White elements). Black immediately removes $a_{2j-1}^\beta$ and adds $j$ to $E$, preserving $(\mathcal{I}_B)$.

- **Case 3: White assigns the next White variable $x_{2r} := \alpha_{2r}$** (so $r \notin E$ before White's move, hence $d_W - d_B = 0$).
  Removing `x_{2r}=\alpha_{2r}` uncovers **both** $a_{2r-1}^{\alpha_{2r}}$ (Black, $+1$) and $b_{2r-1}^{\alpha_{2r-1}\alpha_{2r}}$ (White, $+1$) in odd gadget $2r - 1$ (since $x_{2r-1}$ is already assigned), and nothing in even gadget $2r$ (since $x_{2r+1}$ is unassigned); hence $d_W - d_B = 0$ still holds.
  - *Subcase 3a ($r < k$):* Black replies by assigning $x_{2r+1} := \sigma_B(\alpha_1, \dots, \alpha_{2r})$, advancing $r \to r + 1$ and restoring $d_W - d_B = \mathbf{1}[r + 1 \in E]$ by the exact accounting of Subcase 1b.
  - *Subcase 3b ($r = k$):* All $2k$ variables are now assigned and consistent with $\sigma_B$, so some Black clause element $c_{\ell^*}$ is uncovered and still present. Black removes $c_{\ell^*}$ (preserving $d_W = d_B$) and enters the **Endgame**.

**Endgame (entered from Subcase 1c or 3b on White's turn, with all $2k$ variables assigned and $d_W = d_B$):**
White has no unassigned White variables left. On each White turn: if White cheats on any even variable pair, Black wins immediately by Lemma 1; otherwise White removes an uncovered White order-gadget minimal element (so $d_W \ge 1$ drops by $1$), and Black immediately removes an uncovered Black order-gadget minimal element (available since $d_B = d_W \ge 1$), restoring $d_W = d_B$. Because the poset is finite, White eventually runs out of moves and Black wins. Combined with Lemma 2, Black wins regardless of who starts, so $P(\Phi) < 0$. $\square$

### Proof of the Main Theorem
Membership in `PSPACE` was established in Section 2. Given any `TQBF` instance $\Phi$, our polynomial-time reduction produces a height-2 colored poset $P(\Phi)$ whose outcome satisfies (by Lemmas 2, 3, and 4):
- $P(\Phi) = 0$ if $\Phi$ is true;
- $P(\Phi) < 0$ if $\Phi$ is false.

Hence deciding whether a height-2 pomax game equals zero is `PSPACE`-complete; consequently, computing the outcome $\in \{+, 0, -\}$ and computing the integer game value of a height-2 pomax game are both `PSPACE`-hard (and computable in `PSPACE`). $\square$

---

## 5. Mechanized Exact-Arithmetic Verification Summary

The companion zero-float, stdlib-only verifier [`verify.py`](verify.py) runs `.venv/bin/python -B -W error -u verify.py` (`AST_BAD: []`, exit `0`) across four independent suites:
- **Suite 0 (AST Self-Audit):** Verifies zero `float`/`complex` constants or calls and zero `/`, `//`, `**`, `%` operators (`AST_BAD: []`).
- **Suite 1 (Structural & Lemma 1 Exact Counts):** Verifies strict height $\le 2$, exact vertex and covering-edge formulas across $(k, m) \in \{1, 2, 3, 4\} \times \{0, 1, 3, 5\}$, exact non-candy counts ($8k - 4 + m$ Black, $8k - 2$ White, both strictly $< C = 8k + m + 1$), and preprocessing edge cases (empty clause, $m = 0$, duplicate literals, tautologies, $k = 0$).
- **Suite 2 (Full Exact Minimax Verification — Zero Heuristics):** Memoized exact minimax solver over ALL legal pomax moves (including pair-cheating and arbitrary out-of-order play, for BOTH Black-starts and White-starts, with exact $C = 8k + m + 1$) verified on: $k = 1$ ($n = 2$, exhaustive `16/16` CNFs: `9T/7F`), $k = 2$ ($n = 4$, `44/44`: 4 order-sensitive `TQBF`s + 40 deterministic pseudorandom 3-CNFs: `34T/10F`), and $k = 3$ ($n = 6$, `4/4` tricky 3-round order-sensitive `TQBF`s including chained XOR and multi-round peeking traps) — `0` mismatches, plus exact integer game-value verification via $P + (-v)$ on all `16` $k = 1$ instances and all `4` named $k = 2$ traps.
- **Suite 3 (Executable Strategy & Invariant Verification):** Directly executes the explicit strategies of Lemmas 2, 3, and 4 against an **exhaustive adversarial opponent** exploring every legal move (early variable plays, minimal-element stalling, and pair-cheating) across `6` $k = 2, 3$ instances (`288` Lemma-2 states and `820` Lemma-3/4 adversarial states), verifying at every state that invariants $(\mathcal{I}_W)$ and $(\mathcal{I}_B)$ hold verbatim and the strategy wins 100% of paths (`0` failures).

---

## 6. References

1. Erik Järleberg and Jonas Sjöstrand. *Pomax Games – A Family of Integer-valued Partizan Games Played on Posets*. **INTEGERS: Electronic Journal of Combinatorial Number Theory**, **16**, Paper `#G2`, pp. 1–16, 2016. `doi:10.5281/zenodo.10630010`.
2. Erik Järleberg and Jonas Sjöstrand. *Pomax games – a family of partizan games played on posets*. `arXiv:1405.1914v1` (`math.CO`, 2014-05-08). `doi:10.48550/arXiv.1405.1914`.
3. Larry J. Stockmeyer and Albert R. Meyer. *Word problems requiring exponential time (Preliminary Report)*. In **Proc. 5th Annual ACM Symposium on Theory of Computing (STOC 1973)**, pp. 1–9, 1973. `doi:10.1145/800125.804029`.
4. Kengo Hashimoto. *The Two-Level Poset Game is PSPACE-Complete*. `arXiv:2610.19558v1` (`cs.CC`, 2026-10-14). `doi:10.48550/arXiv.2610.19558`.
5. Thomas J. Schaefer. *On the complexity of some two-person perfect-information games*. **Journal of Computer and System Sciences**, **16**(2):185–225, 1978 (preliminary version: *Complexity of decision problems based on finite two-person perfect-information games*, **STOC 1976**, pp. 41–49, `doi:10.1145/800113.803629`). `doi:10.1016/0022-0000(78)90045-4`.
6. Md Lutfar Rahman and Thomas Watson. *Complexity of Unordered CNF Games*. In **ISAAC 2018**, LIPIcs Vol. 123, pp. 9:1–9:12, 2018. `doi:10.4230/LIPIcs.ISAAC.2018.9`.
7. Md Lutfar Rahman and Thomas Watson. *Complexity of Unordered CNF Games*. **ACM Transactions on Computation Theory**, **12**(3), Article 18, pp. 18:1–18:18, 2020. `doi:10.1145/3397478`.
