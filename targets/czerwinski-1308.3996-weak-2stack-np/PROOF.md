# Proof: Reachability for Weak Strongly Normed Two-Stack MPDAs Is `NP`-Complete

## Target Problem

From Wojciech Czerwiński, Piotr Hofman, and Sławomir Lasota, *Reachability Problem for Weak Multi-Pushdown Automata*, *Logical Methods in Computer Science* **9**(3:13):1–29, 2013 (`arXiv:1308.3996`, `doi:10.2168/LMCS-9(3:13)2013`, §9 Conclusions, Bullet 3, VoR p. 28):

> "A similar question is still open for the cases when reachability is in $\mathsf{NP}$: is the problem still $\mathsf{NP}$-complete if one restricts the number of stacks to two?"

*(Referring to Table 1, VoR p. 8, and Theorem 4.4, VoR p. 9 & §6 p. 13, which proves `reg ❀ reg` — and hence `reg ❀ 1`, `1 ❀ reg`, and `1 ❀ 1`, §3 p. 7 — reachability is `NP`-complete for weak strongly normed MPDAs with an unbounded number of stacks.)*

## Main Theorem

**Theorem.** For $k = 2$ stacks, the `1 ❀ 1` (`sing-sing`) reachability problem (and consequently also `reg ❀ 1`, `1 ❀ reg`, and `reg ❀ reg` reachability) for **weak strongly normed** $2$-stack MPDAs is **`NP`-complete**.

> **Scope note.** This completely settles the **`(weak, strongly normed)` entry of Table 1** (VoR p. 8; Theorem 4.4) for $k = 2$ stacks. The **stateless** $2$-stack subcases (the stateless row of Theorem 4.4, and Theorem 4.5, VoR p. 9 & §6 p. 13, for stateless unnormed `reg ❀ 1` reachability) are not addressed by this reduction and remain open.

Membership in $\mathsf{NP}$ holds immediately from Theorem 4.4 (VoR p. 9 & §6 p. 13) and Lemma 6.1 (VoR p. 13) for `1 ❀ 1` (and Theorem 4.4 for `reg ❀ reg`), since $k = 2$ is a special case of arbitrary $k$. Below we prove `NP`-hardness of `1 ❀ 1` reachability via a polynomial-time many-one reduction from `3-SAT`.

---

## Definitions (Matching §2–§3, VoR pp. 4–7)

A **$2$-stack MPDA** is $\mathcal{A} = (Q, S_1, S_2, \delta)$ with finite state set $Q$, disjoint finite stack alphabets $S_1, S_2$, and transition rules $q, X \to q', \alpha_1, \alpha_2$ (with $X \in S_j$, $\alpha_1 \in S_1^*$, $\alpha_2 \in S_2^*$; transition input labels are ignored for reachability). Applying this rule pops $X$ from the left (top) of stack $j$ and pushes $\alpha_1$ onto the left (top) of stack $1$ and $\alpha_2$ onto the left (top) of stack $2$.

- **Weak:** there is a partial order $\le$ on $Q$ such that every rule $q, X \to q', \alpha_1, \alpha_2$ satisfies $q' \le q$.
- **Strongly normed:** for every $q \in Q$ and every configuration $(q, \alpha_1, \alpha_2)$, there is a path $(q, \alpha_1, \alpha_2) \to^* (q, \varepsilon, \varepsilon)$ using only transitions that do not change state.

---

## Reduction from `3-SAT`

Let $\varphi$ be a `3-CNF` formula over $n \ge 1$ variables $x_1, \ldots, x_n$ and clauses $C_1, \ldots, C_m$ ($m \ge 1$). If $m$ is odd, append one duplicate copy of $C_m$ so that **$m \ge 2$ is even** (preserving satisfiability and size up to $+1$).

### 1. States (Linearly Ordered)

Set
$$Q = \{q_{\mathrm{init}}\} \cup \{q_{r, 0}, q_{r, 1} : 1 \le r \le m\} \cup \{q_{\mathrm{end}}\},$$
with $|Q| = 2m + 2$, totally ordered (with smaller elements reached later, matching $q' \le q$):
$$q_{\mathrm{init}} > q_{1,0} > q_{1,1} > q_{2,0} > q_{2,1} > \cdots > q_{m,0} > q_{m,1} > q_{\mathrm{end}}.$$

### 2. Disjoint Stack Alphabets

$$S_1 = \{X_i, T_i^{(1)}, F_i^{(1)}, Z_i : 1 \le i \le n\} \cup \{\bot_1\}, \qquad S_2 = \{T_i^{(2)}, F_i^{(2)} : 1 \le i \le n\} \cup \{\bot_2\}.$$
Clearly $S_1 \cap S_2 = \emptyset$, $|S_1| = 4n + 1$, $|S_2| = 2n + 1$.
Call $L := (S_1 \cup S_2) \setminus \{\bot_1, \bot_2\}$ the set of **live symbols**, and $\{\bot_1, \bot_2\}$ the **sentinels**.

### 3. Transition Rules

For convenience write $b_i^{(s)}$ for $T_i^{(s)}$ when $b = \mathrm{true}$ and $F_i^{(s)}$ when $b = \mathrm{false}$ ($s \in \{1, 2\}$, $1 \le i \le n$). We say $b_i \models C_r$ if setting $x_i = b$ makes at least one literal in $C_r$ true.

1. **Initialization ($q_{\mathrm{init}}$):**
   - For each $i \in \{1, \ldots, n\}$ and $b \in \{\mathrm{true}, \mathrm{false}\}$:
     $$q_{\mathrm{init}},\, X_i \to q_{\mathrm{init}},\, \varepsilon,\, b_i^{(2)}.$$
   - Sentinel transition:
     $$q_{\mathrm{init}},\, \bot_1 \to q_{1, 0},\, \bot_1,\, \varepsilon.$$

2. **Odd clause phase $r \in \{1, 3, \ldots, m - 1\}$ (pop stack $2$, push stack $1$):**
   - For each $i \in \{1, \ldots, n\}$ and $b \in \{\mathrm{true}, \mathrm{false}\}$:
     - $q_{r, 0},\, b_i^{(2)} \to q_{r, 0},\, b_i^{(1)},\, \varepsilon$,
     - if $b_i \models C_r$: $q_{r, 0},\, b_i^{(2)} \to q_{r, 1},\, b_i^{(1)},\, \varepsilon$,
     - $q_{r, 1},\, b_i^{(2)} \to q_{r, 1},\, b_i^{(1)},\, \varepsilon$.
   - Sentinel transition (available **only** from $q_{r, 1}$):
     $$q_{r, 1},\, \bot_2 \to q_{r+1, 0},\, \varepsilon,\, \bot_2.$$

3. **Even clause phase $r \in \{2, 4, \ldots, m\}$ (pop stack $1$, push stack $2$):**
   Let $q_{\mathrm{next}}(r) := q_{r+1, 0}$ if $r < m$, and $q_{\mathrm{next}}(m) := q_{\mathrm{end}}$.
   - For each $i \in \{1, \ldots, n\}$ and $b \in \{\mathrm{true}, \mathrm{false}\}$:
     - $q_{r, 0},\, b_i^{(1)} \to q_{r, 0},\, \varepsilon,\, b_i^{(2)}$,
     - if $b_i \models C_r$: $q_{r, 0},\, b_i^{(1)} \to q_{r, 1},\, \varepsilon,\, b_i^{(2)}$,
     - $q_{r, 1},\, b_i^{(1)} \to q_{r, 1},\, \varepsilon,\, b_i^{(2)}$.
   - Sentinel transition (available **only** from $q_{r, 1}$):
     $$q_{r, 1},\, \bot_1 \to q_{\mathrm{next}}(r),\, \bot_1,\, \varepsilon.$$

4. **Final phase ($q_{\mathrm{end}}$):**
   - For each $i \in \{1, \ldots, n\}$ and $b \in \{\mathrm{true}, \mathrm{false}\}$:
     $$q_{\mathrm{end}},\, b_i^{(2)} \to q_{\mathrm{end}},\, Z_i,\, \varepsilon.$$
   - Sentinel erase:
     $$q_{\mathrm{end}},\, \bot_2 \to q_{\mathrm{end}},\, \varepsilon,\, \varepsilon.$$

5. **Strong-normedness erase rules:**
   For every $q \in Q$ and every symbol $Y \in S_1 \cup S_2$:
   $$q,\, Y \to q,\, \varepsilon,\, \varepsilon.$$

### 4. Source and Target Configurations

$$c_{\mathrm{src}} := (q_{\mathrm{init}},\, X_1 X_2 \cdots X_n \bot_1,\, \bot_2), \qquad c_{\mathrm{tgt}} := (q_{\mathrm{end}},\, Z_1 Z_2 \cdots Z_n \bot_1,\, \varepsilon).$$

---

## Lemma 1 (Weak, Strongly Normed, and Polynomial Size)

$\mathcal{A}$ is a weak strongly normed $2$-stack MPDA of size polynomial in $n + m$.

*Proof.* Every rule in groups (1)–(4) moves either to the same state or strictly downward in the linear order on $Q$, and every rule in group (5) preserves the state; thus $\mathcal{A}$ is weak. For strong normedness, given any configuration $(q, \alpha_1, \alpha_2)$, repeatedly applying the group-(5) rules $q, Y \to q, \varepsilon, \varepsilon$ pops all symbols of $\alpha_1$ and $\alpha_2$ without changing $q$, reaching $(q, \varepsilon, \varepsilon)$. Finally, $|Q| = 2m + 2$, $|S_1 \cup S_2| = 6n + 2$, the number of rules is $O(nm)$ (each of right-hand-side size $\le 1$), and $|c_{\mathrm{src}}| = n + 2$, $|c_{\mathrm{tgt}}| = n + 1$. $\square$

---

## Lemma 2 (Correctness)

$$c_{\mathrm{src}} \to^* c_{\mathrm{tgt}} \text{ in } \mathcal{A} \iff \varphi \text{ is satisfiable.}$$

### Completeness ($\varphi$ satisfiable $\implies c_{\mathrm{src}} \to^* c_{\mathrm{tgt}}$)

Let $x = (x_1, \ldots, x_n) \in \{\mathrm{true}, \mathrm{false}\}^n$ satisfy $\varphi$, and write $b_i := x_i$.
- **Phase $0$:** Pop $X_1, X_2, \ldots, X_n$ from stack $1$ in order, pushing $b_1^{(2)}, b_2^{(2)}, \ldots, b_n^{(2)}$ onto stack $2$ (so stack $2$ becomes $b_n^{(2)} \cdots b_2^{(2)} b_1^{(2)} \bot_2$ and stack $1$ becomes $\bot_1$). Fire $q_{\mathrm{init}}, \bot_1 \to q_{1,0}, \bot_1, \varepsilon$.
- **Induction on $r = 1, \ldots, m$:** We maintain the invariant that upon entering $q_{r, 0}$:
  - if $r$ is odd: stack $1$ is $\bot_1$ and stack $2$ is $b_n^{(2)} \cdots b_1^{(2)} \bot_2$;
  - if $r$ is even: stack $1$ is $b_1^{(1)} \cdots b_n^{(1)} \bot_1$ and stack $2$ is $\bot_2$.
  For odd $r$, pop $b_n^{(2)}, \ldots, b_1^{(2)}$ in order from stack $2$ and push $b_n^{(1)}, \ldots, b_1^{(1)}$ onto stack $1$ (reversing the order to $b_1^{(1)} \cdots b_n^{(1)} \bot_1$); since $x \models C_r$, some index $i^*$ satisfies $b_{i^*} \models C_r$, so at step $i^*$ switch $q_{r,0} \to q_{r,1}$ (staying in $q_{r,1}$ thereafter). Finally fire $q_{r,1}, \bot_2 \to q_{r+1,0}, \varepsilon, \bot_2$, establishing the invariant for even $r + 1$.
  For even $r$, symmetrically pop $b_1^{(1)}, \ldots, b_n^{(1)}$ from stack $1$ and push $b_1^{(2)}, \ldots, b_n^{(2)}$ onto stack $2$ (reversing to $b_n^{(2)} \cdots b_1^{(2)} \bot_2$), switching $q_{r,0} \to q_{r,1}$ at a literal satisfying $C_r$, and fire $q_{r,1}, \bot_1 \to q_{\mathrm{next}}(r), \bot_1, \varepsilon$.
- **Phase end:** Since $m$ is even, we enter $q_{\mathrm{end}}$ with stack $1 = \bot_1$ and stack $2 = b_n^{(2)} \cdots b_1^{(2)} \bot_2$. Pop $b_n^{(2)}, \ldots, b_1^{(2)}$ in order, pushing $Z_n, \ldots, Z_1$ onto stack $1$ (producing $Z_1 \cdots Z_n \bot_1$), then fire $q_{\mathrm{end}}, \bot_2 \to q_{\mathrm{end}}, \varepsilon, \varepsilon$, yielding $c_{\mathrm{tgt}}$.

### Soundness ($c_{\mathrm{src}} \to^* c_{\mathrm{tgt}} \implies \varphi$ satisfiable)

Consider any run $\pi$ from $c_{\mathrm{src}}$ to $c_{\mathrm{tgt}}$. Define two nonnegative counts on configurations $(q, \alpha_1, \alpha_2)$:
- **Live count:** $\Lambda(q, \alpha_1, \alpha_2) := |\alpha_1|_L + |\alpha_2|_L$.
- **Sentinel counts:** $B_1(q, \alpha_1, \alpha_2) := |\alpha_1|_{\{\bot_1\}}$ and $B_2(q, \alpha_1, \alpha_2) := |\alpha_2|_{\{\bot_2\}}$.

Inspect every rule in groups (1)–(5):
1. Every rule in (1)–(4) preserves $\Lambda$ (pops $1$ live symbol and pushes $1$ live symbol, or pops $1$ sentinel and pushes $0$ live symbols); every group-(5) rule on a live symbol decreases $\Lambda$ by $1$, and on a sentinel preserves $\Lambda$. Since $\Lambda(c_{\mathrm{src}}) = n = \Lambda(c_{\mathrm{tgt}})$, **no group-(5) rule on any live symbol ever fires in $\pi$**.
2. Every rule in (1)–(5) satisfies $B_1(\text{after}) \le B_1(\text{before})$ and $B_2(\text{after}) \le B_2(\text{before})$, and every state-changing rule advances by exactly one step along the linear order on $Q$ (the only transition leaving $q_{\mathrm{init}}$ goes to $q_{1,0}$, the only one leaving $q_{r,0}$ goes to $q_{r,1}$, and the only one leaving $q_{r,1}$ goes to $q_{\mathrm{next}}(r)$), so every state $q_{\mathrm{init}}, q_{1,0}, q_{1,1}, \ldots, q_{m,0}, q_{m,1}, q_{\mathrm{end}}$ is visited in exact order.
   - Since $B_1(c_{\mathrm{src}}) = 1 = B_1(c_{\mathrm{tgt}})$, **no erase rule on $\bot_1$ ever fires in $\pi$**.
   - Since $B_2(c_{\mathrm{src}}) = 1$, no rule ever creates a new $\bot_2$, and $\bot_2$ must still be present on stack $2$ when transitioning from $q_{m-1, 1}$ to $q_{m, 0}$ (note $m \ge 2$ is even, so $m - 1 \ge 1$ is odd), **no erase rule on $\bot_2$ can fire before entering $q_{m, 0}$** (and in $q_{m, 0}, q_{m, 1}$ only stack $1$ is popped in group (3), so erasing $\bot_2$ there leaves all live symbols untouched and cannot bypass $q_{m,0} \to q_{m,1} \to q_{\mathrm{end}}$).

Thus $\pi$ visits phases in exact order:
$$q_{\mathrm{init}} \;\to\; (q_{1,0} \to q_{1,1}) \;\to\; (q_{2,0} \to q_{2,1}) \;\to\; \cdots \;\to\; (q_{m,0} \to q_{m,1}) \;\to\; q_{\mathrm{end}}.$$

Now track the exact stack contents at each phase entry (using that no live symbol is ever erased and $\bot_1$ is never erased, and $\bot_2$ is not erased before $q_{m,0}$):
- **Phase $0$ ($q_{\mathrm{init}}$):** No rule in $q_{\mathrm{init}}$ pops from stack $2$ (except erasing $\bot_2$, impossible). On stack $1$, the only non-erasing rules are $X_i \to (\varepsilon, b_i^{(2)})$ and $\bot_1 \to q_{1,0}, \bot_1, \varepsilon$. To expose $\bot_1$ on top of stack $1$, all $X_1, \ldots, X_n$ must be popped in order, each choosing a unique truth value $b_i \in \{\mathrm{true}, \mathrm{false}\}$ and pushing $b_i^{(2)}$ onto stack $2$. Hence upon entering $q_{1,0}$:
  $$\text{stack } 1 = \bot_1, \qquad \text{stack } 2 = b_n^{(2)} \cdots b_1^{(2)} \bot_2.$$
- **Odd phase $r$ ($q_{r,0}, q_{r,1}$, $r \in \{1, 3, \ldots, m-1\}$):** No live rule pops from stack $1$, and no rule erases $\bot_1$ or $\bot_2$ (since $r \le m - 1$). Every non-erasing rule on stack $2$ pops $b_i^{(2)}$ and pushes the **same** $b_i^{(1)}$ onto stack $1$. To fire the unique exiting rule $q_{r,1}, \bot_2 \to q_{r+1,0}, \varepsilon, \bot_2$, two conditions must hold:
  1. All $n$ symbols $b_n^{(2)}, \ldots, b_1^{(2)}$ above $\bot_2$ are popped in order, so upon entering $q_{r+1,0}$ we have $\text{stack } 1 = b_1^{(1)} \cdots b_n^{(1)} \bot_1$ and $\text{stack } 2 = \bot_2$.
  2. Some transition $q_{r,0}, b_i^{(2)} \to q_{r,1}, b_i^{(1)}, \varepsilon$ must fire, which exists only if $b_i \models C_r$. Thus the assignment $b = (b_1, \ldots, b_n)$ satisfies $C_r$.
- **Even phase $r$ ($q_{r,0}, q_{r,1}$, $r \in \{2, 4, \ldots, m\}$):** Symmetrically, no live rule pops from stack $2$, and no rule erases $\bot_1$. Every non-erasing rule on stack $1$ pops $b_i^{(1)}$ and pushes the **same** $b_i^{(2)}$ onto stack $2$. (For $r = m$, even if the group-(5) rule $q_{m,0}, \bot_2 \to q_{m,0}, \varepsilon, \varepsilon$ or $q_{m,1}, \bot_2 \to q_{m,1}, \varepsilon, \varepsilon$ fires early, it does not affect stack $1$ or the live symbols on stack $2$.) To fire the unique exiting rule $q_{r,1}, \bot_1 \to q_{\mathrm{next}}(r), \bot_1, \varepsilon$:
  1. All $n$ symbols $b_1^{(1)}, \ldots, b_n^{(1)}$ above $\bot_1$ are popped in order, so upon entering $q_{\mathrm{next}}(r)$ we have $\text{stack } 1 = \bot_1$ and $\text{stack } 2 = b_n^{(2)} \cdots b_1^{(2)} \bot_2$ (or without $\bot_2$ if $r = m$ and $\bot_2$ was already erased).
  2. Some transition $q_{r,0}, b_i^{(1)} \to q_{r,1}, \varepsilon, b_i^{(2)}$ must fire, so $b = (b_1, \ldots, b_n)$ satisfies $C_r$.

Thus the single fixed assignment $b = (b_1, \ldots, b_n)$ determined in Phase $0$ satisfies every clause $C_1, \ldots, C_m$ of $\varphi$, so $\varphi$ is satisfiable. $\square$

---

## Proof of Main Theorem

By Lemmas 1 and 2, `3-SAT` reduces in polynomial time to `1 ❀ 1` (`sing-sing`) reachability for weak strongly normed $2$-stack MPDAs. Hence `1 ❀ 1` reachability (and every generalization `reg ❀ 1`, `1 ❀ reg`, `reg ❀ reg`) is `NP`-hard for weak strongly normed $2$-stack MPDAs. Combined with membership in `NP` from Theorem 4.4 (VoR p. 9 & §6 p. 13; Lemma 6.1 p. 13), all four variants are `NP`-complete for $k = 2$ stacks. $\square$

---

## Computational Verification

[`verify.py`](file:///Users/kolin/Documents/open-math/targets/czerwinski-1308.3996-weak-2stack-np/verify.py) (AST-pure integer arithmetic, zero floats/complex/`Decimal`/`Fraction`/`ast.Div`/`ast.FloorDiv`/`eval`/`exec`, Python 3.9 compatible) constructs the exact weak strongly normed $2$-stack MPDA (including **all** strong-normed erase rules $q, Y \to q, \varepsilon, \varepsilon$) and verifies:
1. Weakness ($q' \le q$), disjoint stack alphabets ($S_1 \cap S_2 = \emptyset$), strong normedness (every $(q, Y)$ has a direct state-preserving erase rule), and monotone invariants ($\Delta\Lambda \le 0$, $\Delta B_1 \le 0$, $\Delta B_2 \le 0$) on every rule.
2. Exact BFS reachability over the **entire** configuration graph (including every possible cheating erase rule!) on $10$ `3-SAT` instances ($n \in \{1, 2, 3\}$, SAT and UNSAT, including odd/even clause counts, repeated literals, XOR, and pigeonhole-style UNSAT formulas), confirming `c_src ->* c_tgt` iff `varphi` is satisfiable.
3. Explicit accepting run simulation on all SAT instances plus larger $n = 4, 5$ SAT instances.
