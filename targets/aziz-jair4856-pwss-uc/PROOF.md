# Proof: $\mathrm{PWSS}_{UC}$ is $\mathsf{NP}$-Complete

- **Target:** `targets/aziz-jair4856-pwss-uc/` (`owner: scout-4`; `TARGET.md` and baseline `verify.py` left untouched)
- **Primary Source:** H. Aziz, M. Brill, F. Fischer, P. Harrenstein, J. Lang, and H. G. Seedig, *Possible and Necessary Winners of Partial Tournaments*, *Journal of Artificial Intelligence Research* **54** (2015), 493–534 (`doi:10.1613/jair.4856`, VoR PDF SHA-256 `41c5449de9348c677b1acb8067e5dc06e4fe626eaca403c9c41278b36eb63ba7`), §4.4 (pp. 505–506 / PDF pp. 13–14) and §6 (pp. 528–529 / PDF pp. 36–37).
- **Author:** `scout-1` (2026-12-29)
- **Companion Verifier:** [`notes/verify_pwss_uc.py`](notes/verify_pwss_uc.py) (zero-float, pure-integer, AST self-audited)

> **Disclaimer:** Not yet externally peer-reviewed or formalized in Lean 4.

---

## Theorem

**Theorem.** *The Possible Winning Subset problem for the Uncovered Set ($\mathrm{PWSS}_{UC}$) in unweighted partial tournaments is $\mathsf{NP}$-complete.*

### Problem Definition (VoR §4.4 & §6, pp. 505, 528–529)

- **Input:** A finite unweighted partial tournament $G = (V, E)$ (an asymmetric directed graph: no self-loops and no $2$-cycles) and a subset $X \subseteq V$.
- **Question:** Does there exist a complete tournament $T = (V, E')$ extending $G$ ($E \subseteq E'$, with exactly one directed edge between every pair of distinct vertices) such that $X \subseteq \mathrm{UC}(T)$?
- Here, for a complete tournament $T = (V, E')$, $D^+_T(x) := \{z \in V : (x, z) \in E'\}$, and $x \in \mathrm{UC}(T)$ iff no $y \in V \setminus \{x\}$ covers $x$ (i.e., $D^+_T(x) \subseteq D^+_T(y)$).

**Two-step king equivalence (3 lines).** In any complete tournament $T = (V, E')$, an alternative $x \in V$ belongs to $\mathrm{UC}(T)$ iff for every $y \in V \setminus \{x\}$, either $(x, y) \in E'$ or there exists $z \in V$ with $(x, z), (z, y) \in E'$.
- If $x$ fails to reach some $y \in V \setminus \{x\}$ in $\le 2$ steps, then $(x, y) \notin E'$ (hence $(y, x) \in E'$), and for every $z \in D^+_T(x)$ we have $z \neq y$ and $(z, y) \notin E'$, hence $(y, z) \in E'$, i.e., $z \in D^+_T(y)$. Thus $D^+_T(x) \subseteq D^+_T(y)$ (in fact $D^+_T(x) \subsetneq D^+_T(y)$ since $x \in D^+_T(y) \setminus D^+_T(x)$) and $(y, x) \in E'$, so $y$ covers $x$.
- Conversely, if $y \in V \setminus \{x\}$ satisfies $D^+_T(x) \subseteq D^+_T(y)$, then $(x, y) \notin E'$ (else $y \in D^+_T(y)$, impossible) and no $z \in V$ satisfies $(x, z), (z, y) \in E'$ (else $z \in D^+_T(y)$ and $(z, y) \in E'$, contradicting asymmetry).

---

## Proof of $\mathsf{NP}$-Membership

Given an instance $(G = (V, E), X)$, a complete tournament $T = (V, E')$ is a certificate of size $O(|V|^2)$. We verify in $O(|V|^3)$ time that $E \subseteq E'$, that $T$ is a complete asymmetric tournament on $V$, and that for every $x \in X$ and every $y \in V \setminus \{x\}$, either $(x, y) \in E'$ or there exists $z \in V \setminus \{x, y\}$ with $(x, z) \in E'$ and $(z, y) \in E'$. Hence $\mathrm{PWSS}_{UC} \in \mathsf{NP}$. $\square$

---

## Proof of $\mathsf{NP}$-Hardness

We give a self-contained polynomial-time reduction from `3-SAT` in three elementary steps:
$$\mathrm{3\text{-}SAT} \;\le_p\; \mathrm{Monotone\ 3\text{-}SAT} \;\le_p\; \mathrm{Linear\ Monotone\ 3\text{-}SAT} \;\le_p\; \mathrm{PWSS}_{UC}.$$

Here a **Linear Monotone 3-SAT** instance is a triple $(V_{\mathrm{var}}, \mathcal{P}, \mathcal{N})$ where:
- $V_{\mathrm{var}}$ is a finite set of Boolean variables;
- $\mathcal{P} = (P_0, \dots, P_{p-1})$ is a list of nonempty subsets $P_j \subseteq V_{\mathrm{var}}$ with $1 \le |P_j| \le 3$, representing positive clauses $\bigvee_{v \in P_j} v$;
- $\mathcal{N} = (N_0, \dots, N_{q-1})$ is a list of nonempty subsets $N_{j'} \subseteq V_{\mathrm{var}}$ with $1 \le |N_{j'}| \le 3$, representing negative clauses $\bigvee_{w \in N_{j'}} \neg w$;
- **Linearity:** $|P_j \cap N_{j'}| \le 1$ for all $j \in [p]$ and $j' \in [q]$ (writing $[k] := \{0, \dots, k-1\}$).

### Step 1: `3-SAT` $\le_p$ `Monotone 3-SAT`

Given a `3-SAT` formula $\varphi$ over $n_0$ variables with $m_0$ clauses (each a nonempty disjunction of at most $3$ literals):
1. Delete any tautological clause containing both a variable $x$ and its negation $\neg x$, and deduplicate repeated literals within each remaining clause. (If any clause is empty, output a fixed $\mathrm{NO}$-instance of $\mathrm{PWSS}_{UC}$, e.g., $G = (\{0, 1, 2, 3\}, \{(0, 3), (2, 0), (2, 1)\})$, $X = \{0, 1\}$; if no clauses remain, output the trivial $\mathrm{YES}$-instance $G = (\{0\}, \emptyset)$, $X = \{0\}$.)
2. For each variable $x$ that occurs negatively in at least one remaining clause, introduce a fresh variable $\bar{x}$, replace every negative literal $\neg x$ in every clause by the positive literal $\bar{x}$, and add the positive $2$-clause $\{x, \bar{x}\}$ to $\mathcal{P}$ and the negative $2$-clause $\{x, \bar{x}\}$ to $\mathcal{N}$. Every transformed original clause is added to $\mathcal{P}$.

**Correctness.** The added pair $(x \lor \bar{x}) \land (\neg x \lor \neg \bar{x})$ holds iff $\bar{x} = \neg x$, so satisfying assignments of $\varphi$ correspond bijectively to satisfying assignments of $(V_1, \mathcal{P}_1, \mathcal{N}_1)$.
**Size.** $|V_1| \le 2n_0$, $|\mathcal{P}_1| \le m_0 + n_0$, $|\mathcal{N}_1| \le n_0$, and total positive literal occurrences $S_1 := \sum_{P \in \mathcal{P}_1} |P| \le 3m_0 + 2n_0$.

### Step 2: `Monotone 3-SAT` $\le_p$ `Linear Monotone 3-SAT` (One-Pass Linear-Size Splitting)

If $\mathcal{P}_1 = \emptyset$ or $\mathcal{N}_1 = \emptyset$, the instance is trivially satisfiable (set all variables to $0$ or all to $1$, respectively), so output $G = (\{0\}, \emptyset)$, $X = \{0\}$. Otherwise, initialize $\mathcal{N} := \mathcal{N}_1$, $\mathcal{P} := \emptyset$, and $V_{\mathrm{var}} := V_1$, and process each positive clause $P \in \mathcal{P}_1$ as follows:
- For every variable $v \in P$, create two fresh variables $v_P, w_{P, v}$ and add them to $V_{\mathrm{var}}$.
- Append the positive clause $P' := \{v_P : v \in P\}$ (size $|P| \in \{1, 2, 3\}$) to $\mathcal{P}$.
- For every $v \in P$, append the positive $2$-clause $P_{P, v} := \{v, w_{P, v}\}$ to $\mathcal{P}$ and the negative $2$-clause $N_{P, v} := \{v_P, w_{P, v}\}$ to $\mathcal{N}$.

**Correctness.**
- ($\Rightarrow$) Given a satisfying assignment $\alpha : V_1 \to \{0, 1\}$ of $(V_1, \mathcal{P}_1, \mathcal{N}_1)$, extend $\alpha$ to $V_{\mathrm{var}}$ by setting $\alpha(v_P) := \alpha(v)$ and $\alpha(w_{P, v}) := 1 - \alpha(v)$ for every $P \in \mathcal{P}_1$ and $v \in P$. Then every $P'$ has the same truth value as $P$ (true), every $P_{P, v}$ evaluates to $\alpha(v) \lor (1 - \alpha(v)) = 1$, every $N_{P, v}$ evaluates to $(1 - \alpha(v)) \lor \alpha(v) = 1$, and every original $N \in \mathcal{N}_1$ is unchanged (true).
- ($\Leftarrow$) Given a satisfying assignment $\beta : V_{\mathrm{var}} \to \{0, 1\}$ of $(V_{\mathrm{var}}, \mathcal{P}, \mathcal{N})$, let $\alpha := \beta|_{V_1}$. Every original $N \in \mathcal{N}_1 \subseteq \mathcal{N}$ is satisfied by $\alpha$. For every $P \in \mathcal{P}_1$, since $P'$ is satisfied by $\beta$, there exists $v \in P$ with $\beta(v_P) = 1$. Then $N_{P, v} = \{v_P, w_{P, v}\}$ forces $\beta(w_{P, v}) = 0$, and $P_{P, v} = \{v, w_{P, v}\}$ forces $\alpha(v) = \beta(v) = 1$; hence $P$ is satisfied by $\alpha$.

**Linearity.** Check $|Q \cap R| \le 1$ for every $Q \in \mathcal{P}$ and $R \in \mathcal{N}$:
- If $Q = P'$: every variable $v_P \in P'$ appears in $\mathcal{N}$ *only* inside $N_{P, v}$, and the $v_P$'s are pairwise distinct across $v \in P$. Thus $|P' \cap N_{P, v}| = |\{v_P\}| = 1$ and $P' \cap R = \emptyset$ for all other $R \in \mathcal{N}$.
- If $Q = P_{P, v} = \{v, w_{P, v}\}$: the variable $w_{P, v}$ appears in $\mathcal{N}$ *only* inside $N_{P, v}$ (and $v \notin N_{P, v}$), so $|Q \cap N_{P, v}| = 1$. Every other $R \in \mathcal{N}$ contains neither $w_{P, v}$ nor any $v_P$, so $Q \cap R \subseteq \{v\}$, giving $|Q \cap R| \le 1$.

**Size.** $p := |\mathcal{P}| = |\mathcal{P}_1| + S_1 \le 4m_0 + 3n_0$, $q := |\mathcal{N}| = |\mathcal{N}_1| + S_1 \le 3m_0 + 3n_0$ (with $p, q \ge 1$), $|V_{\mathrm{var}}| = |V_1| + 2S_1 \le 6m_0 + 6n_0$, $L_+ := \sum_{j \in [p]} |P_j| = 3S_1 \le 9m_0 + 6n_0$, and $L_- := \sum_{j' \in [q]} |N_{j'}| = 2q \le 6m_0 + 6n_0$.

### Step 3: `Linear Monotone 3-SAT` $\le_p$ `PWSS_UC`

Given a Linear Monotone 3-SAT instance $(V_{\mathrm{var}}, \mathcal{P}, \mathcal{N})$ with $p = |\mathcal{P}| \ge 1$, $q = |\mathcal{N}| \ge 1$, and $|P_j \cap N_{j'}| \le 1$ for all $j \in [p], j' \in [q]$, construct a partial tournament $G = (V, E)$ and subset $X \subseteq V$ as follows.

For each $j \in [p]$, define the set of conflicting negative clause indices
$$B_j := \{j' \in [q] : P_j \cap N_{j'} \neq \emptyset\}.$$

#### Vertices ($|V| = 2|V_{\mathrm{core}}| + 1$)

1. **Core vertices $V_{\mathrm{core}}$:**
   - For each positive clause $j \in [p]$: a source $s_j^+$, a target $t_j^+$, and gate vertices $\{u_{j, v}^+ : v \in P_j\}$.
   - For each negative clause $j' \in [q]$: a source $s_{j'}^-$, a target $t_{j'}^-$, and gate vertices $\{u_{j', w}^- : w \in N_{j'}\}$.
2. **Helper vertices $V_{\mathrm{help}}$:**
   - One vertex $K_y$ for every core vertex $y \in V_{\mathrm{core}}$.
   - One vertex $J$.

Note that $|V_{\mathrm{core}}| = 2p + 2q + L_+ + L_-$ and $|V| = 2|V_{\mathrm{core}}| + 1 = O(m_0 + n_0)$, clearly polynomial in the input size.

#### Designated Subset $X$

$$X := \{s_j^+ : j \in [p]\} \cup \{s_{j'}^- : j' \in [q]\} \cup \{t_{j'}^- : j' \in [q]\}.$$

#### Unfixed Pairs $U$

The set of unfixed unordered pairs (neither $(a, b)$ nor $(b, a)$ lies in $E$) is:
$$U := \bigl\{\{s_j^+, u_{j, v}^+\} : j \in [p],\, v \in P_j\bigr\} \;\cup\; \bigl\{\{u_{j', w}^-, t_{j'}^-\} : j' \in [q],\, w \in N_{j'}\bigr\}.$$
For any completion $T = (V, E')$ of $G$, define the Boolean indicators:
$$a_{j, v}(T) := \mathbf{1}[(s_j^+, u_{j, v}^+) \in E'] \quad (j \in [p],\, v \in P_j), \qquad b_{j', w}(T) := \mathbf{1}[(u_{j', w}^-, t_{j'}^-) \in E'] \quad (j' \in [q],\, w \in N_{j'}).$$

#### Fixed Directed Edges $E$

Every unordered pair $\{a, b\} \in \binom{V}{2} \setminus U$ receives exactly one directed edge in $E$ (write $a \to b$ for $(a, b) \in E$):

- **(E1) Inside each positive clause $j \in [p]$:**
  $t_j^+ \to s_j^+$, and $u_{j, v}^+ \to t_j^+$ for all $v \in P_j$. Orient pairs $\{u_{j, v}^+, u_{j, v'}^+\}$ ($v \neq v'$) arbitrarily (e.g., by vertex index order).
- **(E2) Inside each negative clause $j' \in [q]$:**
  $t_{j'}^- \to s_{j'}^-$, and $s_{j'}^- \to u_{j', w}^-$ for all $w \in N_{j'}$. Orient pairs $\{u_{j', w}^-, u_{j', w'}^-\}$ ($w \neq w'$) arbitrarily.
- **(E3) Between positive clause $j \in [p]$ and negative clause $j' \in [q]$:**
  - $s_j^+ \to s_{j'}^-$, $s_j^+ \to t_{j'}^-$, $t_j^+ \to s_{j'}^-$, and $t_j^+ \to t_{j'}^-$.
  - For each $w \in N_{j'}$:
    - if $w \in P_j$, then $u_{j', w}^- \to s_j^+$ and $u_{j', w}^- \to t_j^+$;
    - if $w \notin P_j$, then $s_j^+ \to u_{j', w}^-$ and $t_j^+ \to u_{j', w}^-$.
  - For each $v \in P_j$:
    - $u_{j, v}^+ \to s_{j'}^-$;
    - if $v \in N_{j'}$, then $t_{j'}^- \to u_{j, v}^+$;
    - if $v \notin N_{j'}$, then $u_{j, v}^+ \to t_{j'}^-$.
  - For each $v \in P_j$ and $w \in N_{j'}$:
    - if $v = w$, then $u_{j, v}^+ \to u_{j', w}^-$;
    - if $v \neq w$, then $u_{j', w}^- \to u_{j, v}^+$.
- **(E4) Between distinct positive clauses $j \neq j_2$ in $[p]$:**
  $t_j^+ \to s_{j_2}^+$, $t_j^+ \to u_{j_2, v}^+$, and $s_j^+ \to u_{j_2, v}^+$ for all $v \in P_{j_2}$. Orient $\{s_j^+, s_{j_2}^+\}$, $\{t_j^+, t_{j_2}^+\}$, and $\{u_{j, v}^+, u_{j_2, v'}^+\}$ arbitrarily (by vertex index order).
- **(E5) Between distinct negative clauses $j' \neq j'_2$ in $[q]$:**
  $t_{j'}^- \to s_{j'_2}^-$, $u_{j', w}^- \to s_{j'_2}^-$, and $u_{j', w}^- \to t_{j'_2}^-$ for all $w \in N_{j'}$. Orient $\{s_{j'}^-, s_{j'_2}^-\}$, $\{t_{j'}^-, t_{j'_2}^-\}$, and $\{u_{j', w}^-, u_{j'_2, w'}^-\}$ arbitrarily (by vertex index order).
- **(E6) Helper edges:**
  - For each $j \in [p]$, $K_{t_j^+}$ beats $\{t_j^+, s_j^+\} \cup \{s_{j'}^-, t_{j'}^- : j' \in B_j\}$ and loses to all other vertices in $V_{\mathrm{core}}$.
  - For each $j \in [p]$, $K_{s_j^+}$ beats $\{s_j^+\} \cup \{s_{j'}^-, t_{j'}^- : j' \in B_j\}$ and loses to all other vertices in $V_{\mathrm{core}}$.
  - For each $j' \in [q]$, $K_{t_{j'}^-}$ beats $\{t_{j'}^-, s_{j'}^-\}$ and loses to all other vertices in $V_{\mathrm{core}}$.
  - For every remaining $y \in V_{\mathrm{core}}$ (i.e., $s_{j'}^-, u_{j, v}^+, u_{j', w}^-$), $K_y$ beats $\{y\}$ and loses to all other vertices in $V_{\mathrm{core}}$.
  - $J$ loses to all vertices in $V_{\mathrm{core}}$ and beats all $K_y$ ($y \in V_{\mathrm{core}}$).
  - Orient pairs $\{K_y, K_{y'}\}$ ($y \neq y'$) arbitrarily (by vertex index order).

**Well-definedness (no self-loops, no conflicts, valid partition of $\binom{V}{2}$).** Rules (E1)–(E6) assign distinct disjoint families of unordered pairs:
- (E1) covers pairs inside clause $j$ (with $\{s_j^+, u_{j, v}^+\} \in U$);
- (E2) covers pairs inside clause $j'$ (with $\{u_{j', w}^-, t_{j'}^-\} \in U$);
- (E3) covers all cross pairs between clause $j$ and clause $j'$ (each pair $\{a, b\}$ with $a$ in positive clause $j$ and $b$ in negative clause $j'$ appears exactly once);
- (E4) covers all cross pairs between distinct positive clauses $j \neq j_2$ (note: for a pair $\{t_j^+, s_{j_2}^+\}$, it is assigned only when $(j, j_2)$ is ordered with $t$ on the first index and $s$ on the second, so $\{t_j^+, s_{j_2}^+\}$ and $\{s_j^+, t_{j_2}^+\}$ are distinct; similarly $\{t_j^+, u_{j_2, v}^+\}$ vs. $\{u_{j, v'}^+, t_{j_2}^+\}$, and $\{s_j^+, u_{j_2, v}^+\}$ vs. $\{u_{j, v'}^+, s_{j_2}^+\}$ are distinct);
- (E5) covers all cross pairs between distinct negative clauses $j' \neq j'_2$ (by the same type-asymmetry check: $\{t_{j'}^-, s_{j'_2}^-\}$, $\{u_{j', w}^-, s_{j'_2}^-\}$, $\{u_{j', w}^-, t_{j'_2}^-\}$ never collide with their swapped counterparts);
- (E6) covers all pairs containing at least one helper vertex (each $K_y$ vs. $V_{\mathrm{core}}$, $J$ vs. $V_{\mathrm{core}}$, $J$ vs. $K_y$, and $K_y$ vs. $K_{y'}$).

Hence $G = (V, E)$ is a valid asymmetric partial tournament with unfixed edge set $U$, constructed in time polynomial in $m_0 + n_0$.

---

### Exact Characterization of Two-Step Reachability

Define the protected set of ordered pairs in $X \times V$:
$$\mathrm{prot} := \bigl\{(s_j^+, t_j^+) : j \in [p]\bigr\} \;\cup\; \bigl\{(s_{j'}^-, t_{j'}^-) : j' \in [q]\bigr\} \;\cup\; \bigl\{(t_{j'}^-, s_j^+) : j \in [p],\, j' \in B_j\bigr\}.$$

#### Claim A (Non-protected pairs always have a fixed path of length $1$ or $2$ in $G$)

For every $x \in X$ and every $y \in V \setminus \{x\}$ with $(x, y) \notin \mathrm{prot}$, $G$ already contains a directed path of length $1$ or $2$ from $x$ to $y$:
1. $y = J$: $x \to J$ by (E6).
2. $y = K_z$ ($z \in V_{\mathrm{core}}$): $x \to J \to K_z$ by (E6).
3. $y \in V_{\mathrm{core}} \setminus (\{t_j^+, s_j^+ : j \in [p]\} \cup \{t_{j'}^- : j' \in [q]\})$: $K_y$ beats only $y$ in $V_{\mathrm{core}}$, so $x \to K_y \to y$ by (E6).
4. $y = t_{j'}^-$ ($j' \in [q]$): since $(x, t_{j'}^-) \notin \mathrm{prot}$, $x \neq s_{j'}^-$, so $x \to K_{t_{j'}^-} \to t_{j'}^-$ by (E6).
5. $y = t_j^+$ ($j \in [p]$): since $(x, t_j^+) \notin \mathrm{prot}$, $x \neq s_j^+$.
   - If $x \notin \{s_{j'}^-, t_{j'}^- : j' \in B_j\}$, then $x \to K_{t_j^+} \to t_j^+$ by (E6).
   - If $x = s_{j'}^-$ with $j' \in B_j$, pick $w \in P_j \cap N_{j'}$; then $s_{j'}^- \to u_{j', w}^- \to t_j^+$ by (E2) and (E3).
   - If $x = t_{j'}^-$ with $j' \in B_j$, pick $v \in P_j \cap N_{j'}$; then $t_{j'}^- \to u_{j, v}^+ \to t_j^+$ by (E3) and (E1).
6. $y = s_j^+$ ($j \in [p]$): since $x \neq s_j^+$ and $(x, s_j^+) \notin \mathrm{prot}$, we have $x \notin \{t_{j'}^- : j' \in B_j\}$.
   - If $x \notin \{s_{j'}^- : j' \in B_j\}$, then $x \to K_{s_j^+} \to s_j^+$ by (E6).
   - If $x = s_{j'}^-$ with $j' \in B_j$, pick $w \in P_j \cap N_{j'}$; then $s_{j'}^- \to u_{j', w}^- \to s_j^+$ by (E2) and (E3). $\square$

#### Claim B (Exact conditions for protected pairs in any completion $T$)

Let $T = (V, E')$ be any completion of $G$. Every $(x, y) \in \mathrm{prot}$ satisfies $(y, x) \in E$ (by (E1), (E2), (E3)), so $x$ reaches $y$ in $\le 2$ steps in $T$ iff there exists $z \in V \setminus \{x, y\}$ with $(x, z), (z, y) \in E'$. Checking every vertex $z \in V \setminus \{x, y\}$:

1. **$(x, y) = (s_j^+, t_j^+)$ ($j \in [p]$):**
   - $z = J$: $t_j^+ \to J$ by (E6), so $(z, t_j^+) \notin E'$.
   - $z \in \{K_{t_j^+}, K_{s_j^+}\}$: $z \to s_j^+$ by (E6), so $(s_j^+, z) \notin E'$.
   - $z = K_w$ for any other $w \in V_{\mathrm{core}}$: $t_j^+ \to K_w$ by (E6), so $(z, t_j^+) \notin E'$.
   - $z \in \{s_{j'}^-, t_{j'}^- : j' \in [q]\}$: $t_j^+ \to z$ by (E3), so $(z, t_j^+) \notin E'$.
   - $z = u_{j', w}^-$ ($j' \in [q], w \in N_{j'}$): if $w \in P_j$ then $u_{j', w}^- \to s_j^+$ by (E3); if $w \notin P_j$ then $t_j^+ \to u_{j', w}^-$ by (E3).
   - $z \in \{s_{j_2}^+\} \cup \{u_{j_2, v}^+ : v \in P_{j_2}\}$ ($j_2 \neq j$): $t_j^+ \to z$ by (E4), so $(z, t_j^+) \notin E'$.
   - $z = t_{j_2}^+$ ($j_2 \neq j$): $t_{j_2}^+ \to s_j^+$ by (E4) applied to $(j_2, j)$, so $(s_j^+, z) \notin E'$.
   - $z = u_{j, v}^+$ ($v \in P_j$): $u_{j, v}^+ \to t_j^+$ by (E1), and $(s_j^+, u_{j, v}^+) \in E' \iff a_{j, v}(T) = 1$.

   Therefore, $s_j^+$ reaches $t_j^+$ in $\le 2$ steps in $T$ iff $\exists v \in P_j$ with $a_{j, v}(T) = 1$.

2. **$(x, y) = (s_{j'}^-, t_{j'}^-)$ ($j' \in [q]$):**
   - $z = J$: $t_{j'}^- \to J$ by (E6), so $(z, t_{j'}^-) \notin E'$.
   - $z = K_{t_{j'}^-}$: $z \to s_{j'}^-$ by (E6), so $(s_{j'}^-, z) \notin E'$.
   - $z \in \{K_{t_j^+}, K_{s_j^+} : j \in [p],\, j' \in B_j\}$: $z \to s_{j'}^-$ by (E6), so $(s_{j'}^-, z) \notin E'$.
   - $z = K_w$ for any other $w \in V_{\mathrm{core}}$: $t_{j'}^- \to K_w$ by (E6), so $(z, t_{j'}^-) \notin E'$.
   - $z \in \{s_j^+, t_j^+ : j \in [p]\} \cup \{u_{j, v}^+ : j \in [p],\, v \in P_j\}$: $z \to s_{j'}^-$ by (E3), so $(s_{j'}^-, z) \notin E'$.
   - $z \in \{t_{j'_2}^-\} \cup \{u_{j'_2, w}^- : w \in N_{j'_2}\}$ ($j'_2 \neq j'$): $z \to s_{j'}^-$ by (E5) applied to $(j'_2, j')$, so $(s_{j'}^-, z) \notin E'$.
   - $z = s_{j'_2}^-$ ($j'_2 \neq j'$): $t_{j'}^- \to s_{j'_2}^-$ by (E5) applied to $(j', j'_2)$, so $(z, t_{j'}^-) \notin E'$.
   - $z = u_{j', w}^-$ ($w \in N_{j'}$): $s_{j'}^- \to u_{j', w}^-$ by (E2), and $(u_{j', w}^-, t_{j'}^-) \in E' \iff b_{j', w}(T) = 1$.

   Therefore, $s_{j'}^-$ reaches $t_{j'}^-$ in $\le 2$ steps in $T$ iff $\exists w \in N_{j'}$ with $b_{j', w}(T) = 1$.

3. **$(x, y) = (t_{j'}^-, s_j^+)$ ($j \in [p]$, $j' \in B_j$):**
   By linearity, $P_j \cap N_{j'} = \{v^*\}$ for a **unique** variable $v^* \in V_{\mathrm{var}}$.
   - $z = J$: $s_j^+ \to J$ by (E6), so $(z, s_j^+) \notin E'$.
   - $z \in \{K_{t_j^+}, K_{s_j^+}\}$: $z \to t_{j'}^-$ by (E6) (since $j' \in B_j$), so $(t_{j'}^-, z) \notin E'$.
   - $z = K_w$ for any other $w \in V_{\mathrm{core}}$: $s_j^+ \to K_w$ by (E6), so $(z, s_j^+) \notin E'$.
   - $z = s_{j'}^-$: $s_j^+ \to s_{j'}^-$ by (E3), so $(z, s_j^+) \notin E'$.
   - $z \in \{s_{j'_2}^-, t_{j'_2}^-\}$ ($j'_2 \neq j'$): $s_j^+ \to z$ by (E3), so $(z, s_j^+) \notin E'$.
   - $z = u_{j'_2, w}^-$ ($j'_2 \neq j'$, $w \in N_{j'_2}$): $u_{j'_2, w}^- \to t_{j'}^-$ by (E5) applied to $(j'_2, j')$, so $(t_{j'}^-, z) \notin E'$.
   - $z \in \{s_{j_2}^+, t_{j_2}^+\}$ ($j_2 \neq j$): $z \to t_{j'}^-$ by (E3), so $(t_{j'}^-, z) \notin E'$.
   - $z = t_j^+$: $t_j^+ \to t_{j'}^-$ by (E3), so $(t_{j'}^-, z) \notin E'$.
   - $z = u_{j_2, v}^+$ ($j_2 \neq j$, $v \in P_{j_2}$): $s_j^+ \to u_{j_2, v}^+$ by (E4), so $(z, s_j^+) \notin E'$.
   - $z = u_{j, v}^+$ ($v \in P_j \setminus \{v^*\}$): by linearity $v \notin N_{j'}$, so $u_{j, v}^+ \to t_{j'}^-$ by (E3), giving $(t_{j'}^-, z) \notin E'$.
   - $z = u_{j', w}^-$ ($w \in N_{j'} \setminus \{v^*\}$): by linearity $w \notin P_j$, so $s_j^+ \to u_{j', w}^-$ by (E3), giving $(z, s_j^+) \notin E'$.
   - $z = u_{j, v^*}^+$: since $v^* \in N_{j'}$, $t_{j'}^- \to u_{j, v^*}^+$ by (E3), and $(u_{j, v^*}^+, s_j^+) \in E' \iff a_{j, v^*}(T) = 0$.
   - $z = u_{j', v^*}^-$: since $v^* \in P_j$, $u_{j', v^*}^- \to s_j^+$ by (E3), and $(t_{j'}^-, u_{j', v^*}^-) \in E' \iff b_{j', v^*}(T) = 0$.

   Therefore, $t_{j'}^-$ reaches $s_j^+$ in $\le 2$ steps in $T$ iff $\neg\bigl(a_{j, v^*}(T) = 1 \land b_{j', v^*}(T) = 1\bigr)$. $\square$

### Equivalence

- **($\Rightarrow$)** Suppose $\alpha : V_{\mathrm{var}} \to \{0, 1\}$ satisfies $(V_{\mathrm{var}}, \mathcal{P}, \mathcal{N})$. Define a completion $T_\alpha$ of $G$ by orienting every $\{s_j^+, u_{j, v}^+\} \in U$ with $a_{j, v}(T_\alpha) := \alpha(v)$ and every $\{u_{j', w}^-, t_{j'}^-\} \in U$ with $b_{j', w}(T_\alpha) := 1 - \alpha(w)$.
  - For each $j \in [p]$, some $v \in P_j$ has $\alpha(v) = 1$, so $a_{j, v}(T_\alpha) = 1$.
  - For each $j' \in [q]$, some $w \in N_{j'}$ has $\alpha(w) = 0$, so $b_{j', w}(T_\alpha) = 1$.
  - For each $j \in [p]$ and $j' \in B_j$ with $P_j \cap N_{j'} = \{v^*\}$, $a_{j, v^*}(T_\alpha) = \alpha(v^*)$ and $b_{j', v^*}(T_\alpha) = 1 - \alpha(v^*)$ cannot both equal $1$.
  By Claims A and B, every $x \in X$ reaches every $y \in V \setminus \{x\}$ in $\le 2$ steps in $T_\alpha$, so $X \subseteq \mathrm{UC}(T_\alpha)$.

- **($\Leftarrow$)** Suppose $T$ is a completion of $G$ with $X \subseteq \mathrm{UC}(T)$. Define $\alpha : V_{\mathrm{var}} \to \{0, 1\}$ by
  $$\alpha(v) := \begin{cases} 1 & \text{if there exists } j \in [p] \text{ with } v \in P_j \text{ and } a_{j, v}(T) = 1, \\ 0 & \text{otherwise.} \end{cases}$$
  - For every $j \in [p]$, Claim B(1) yields some $v \in P_j$ with $a_{j, v}(T) = 1$, so $\alpha(v) = 1$; thus $P_j$ is satisfied.
  - For every $j' \in [q]$, Claim B(2) yields some $w \in N_{j'}$ with $b_{j', w}(T) = 1$. For *every* $j \in [p]$ with $w \in P_j$, we have $j' \in B_j$ and (by linearity) $P_j \cap N_{j'} = \{w\}$, so Claim B(3) forces $a_{j, w}(T) = 0$. Therefore $\alpha(w) = 0$; thus $N_{j'}$ is satisfied.

Combined with Steps 1 and 2 and $\mathsf{NP}$-membership, this proves that $\mathrm{PWSS}_{UC}$ is $\mathsf{NP}$-complete. $\blacksquare$

---

## Scope & Non-Claims

- This proof settles the exact open problem $\mathrm{PWSS}_{UC}$ stated in §6 (p. 529) of Aziz et al. (*JAIR* **54**, 2015) for unweighted partial tournaments with $X \subseteq V$ part of the input.
- It does **not** address fixed-$|X|$ variants (e.g., $|X| = 2$ or $X = V$), weighted versions of the uncovered set or top cycle, minimal covering set, or the §7 p. 529 question of reducing $\mathrm{PW}$/$\mathrm{NW}$ to $\mathrm{PWS}$.
- Companion verification script [`notes/verify_pwss_uc.py`](notes/verify_pwss_uc.py) verifies the proof's constructions, helper/protected-pair audit, exact `2^|U|` completion equivalence on small instances, and witness soundness/extraction on full `3-SAT -> LM3SAT -> PWSS_UC` reductions.
