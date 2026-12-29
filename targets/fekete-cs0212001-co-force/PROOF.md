# Disproof of Conjecture `co:force` in Fekete–Fleischer–Fraenkel–Schmitt (2002/2004)

**Target:** `arXiv:cs/0212001v1` (*Traveling Salesmen in the Presence of Competition*, S. P. Fekete, R. Fleischer, A. Fraenkel, and M. Schmitt, `final.tex:681–684`; published in *Theoretical Computer Science* **313**(3):377–392, 2004, `doi:10.1016/j.tcs.2002.12.001`).

**Verbatim statement (`final.tex:681–684`):**
> For the CSP on trees, one of the players can force a win or a tie.

(In the terminology of `final.tex:155–159`, a *tie* means the game ends with equal scores, whereas a *draw* means the game does not end. Thus the conjecture claims that on every tree $T = (V, E)$ with customer set $V_C \subseteq V$ and starting vertices $v_I, v_{II} \in V \setminus V_C$, either Player I or Player II has a strategy guaranteeing finite termination with at least as many customers as the opponent.)

---

## Theorem (Counterexample)

Conjecture `co:force` is **false**, both when passing is disallowed and when passing is allowed.

Specifically, consider the 11-vertex undirected tree (3-ray subdivided star centered at $0$):
$$V = \{0, 1, \dots, 10\}, \qquad E = \{(0,1),(0,2),(0,3),(1,4),(2,5),(3,6),(4,7),(5,8),(6,9),(7,10)\},$$
i.e., three rays from $0$:
- Ray A: $0 - 1 - 4^* - 7 - 10^*$,
- Ray B: $0 - 2 - 5 - 8^*$,
- Ray C: $0 - 3 - 6^* - 9^*$,

with customer set $V_C = \{4, 6, 8, 9, 10\}$ (marked with $*$) and starting positions $v_I = 1$, $v_{II} = 5$ (Player I moves first).

Then **neither** Player I nor Player II can force a win or a tie (i.e., optimal play results in an infinite *draw*), whether passing is disallowed or allowed.

The same holds for starting positions $(v_I, v_{II}) = (7, 5)$ on $T$, and also for a second instance on an isomorphic 11-vertex spider $T_2 \cong T$ (both $S(4,3,3)$) with a different 5-customer set including the center $0$:
$$E_2 = \{(0,1),(0,4),(0,7),(1,2),(2,3),(4,5),(5,6),(7,8),(8,9),(9,10)\}, \quad V_{C,2} = \{0,3,6,8,10\}, \quad (v_I, v_{II}) = (9, 2)$$
(no passing).

---

## Proof

We represent a game position by $(t, u_I, u_{II}, R, d)$, where $t \in \{\mathrm{I}, \mathrm{II}\}$ is the player to move, $u_I, u_{II} \in V \setminus R$ are the current vertex positions, $R \subseteq V_C$ is the set of uncaptured customers, and $d = s_I - s_{II}$ is Player I's score lead. Moving to $v \in R$ removes $v$ from $R$ and adds $+1$ (if $t = \mathrm{I}$) or $-1$ (if $t = \mathrm{II}$) to $d$. The game ends when $R = \emptyset$.

For any player $P \in \{\mathrm{I}, \mathrm{II}\}$, a finite set $D_P$ of positions is a **non-loss-preventing invariant for $\bar{P}$** (equivalently, a *win-or-draw invariant for $P$*) if:
1. The start position $s_0 = (\mathrm{I}, v_I, v_{II}, V_C, 0)$ lies in $D_P$.
2. Every terminal position ($R = \emptyset$) in $D_P$ is a strict win for $P$ ($d > 0$ if $P = \mathrm{I}$, $d < 0$ if $P = \mathrm{II}$).
3. Every $P$-turn position in $D_P$ with $R \neq \emptyset$ has **at least one** legal move to a position in $D_P$.
4. Every $\bar{P}$-turn position in $D_P$ with $R \neq \emptyset$ has **all** legal moves to positions in $D_P$.

If such $D_P$ exists, then Player $P$ has a positional strategy that keeps play inside $D_P$ indefinitely or until a terminal position in $D_P$ (a strict win for $P$); thus $\bar{P}$ cannot force a win or a tie. Hence exhibiting both $D_I$ and $D_{II}$ proves that **neither** player can force a win or a tie.

### Human-Readable Structure (No Passing, $T$, $(v_I, v_{II}) = (1, 5)$)

Writing $R_4 = \{6, 8, 9, 10\}$, the forced-draw backbone from $s_0 = (\mathrm{I}, 1, 5, V_C, 0)$ is a 4-move zugzwang cycle inside $R_4$ at $d = +1$, with every deviation losing (all 14 distinct branch states checked verbatim by `verify.py`, plus the closing $7 \to 4$ transition):

1. **From $(\mathrm{I}, 1, 5, V_C, 0)$ (`DRAW`):**
   - If I plays $1 \to 0$, II captures $8^*$ ($5 \to 8^*$), reaching $(\mathrm{I}, 0, 8, \{4,6,9,10\}, -1)$, which is **`II_WIN`** (II wins $3$–$2$: if I goes to Ray A or Ray C, II races down Ray B through $0$ and captures the other two-customer ray first).
   - So I must play $1 \to 4^*$, reaching $(\mathrm{II}, 4, 5, R_4, +1)$ (`DRAW`).

2. **From $(\mathrm{II}, 4, 5, R_4, +1)$ (`DRAW`):**
   - If II plays $5 \to 8^*$, reaching $(\mathrm{I}, 4, 8, \{6,9,10\}, 0)$, this is **`I_WIN`** (I heads $4 \to 1 \to 0 \to 3 \to 6^* \to 9^*$, with $\mathrm{dist}(4,6)=4 < 5=\mathrm{dist}(8,6)$, so I captures both $6^*$ and $9^*$ first, winning $3$–$2$).
   - So II must play $5 \to 2$, reaching $(\mathrm{I}, 4, 2, R_4, +1)$ (`DRAW`).

3. **From $(\mathrm{I}, 4, 2, R_4, +1)$ (`DRAW`):**
   - If I plays $4 \to 1$, II replies $2 \to 0$, reaching $(\mathrm{I}, 1, 0, R_4, +1)$, which is **`II_WIN`** (I is cut off from Rays B and C by II at $0$; if I races for $10^*$ at distance $3$, II takes $6^*, 9^*$ in $3$ moves and then $8^*$ at $\mathrm{dist}(9,8)=6 < 7=\mathrm{dist}(10,8)$, winning $3$–$2$).
   - So I must play $4 \to 7$, reaching $(\mathrm{II}, 7, 2, R_4, +1)$ (`DRAW`).

4. **From $(\mathrm{II}, 7, 2, R_4, +1)$ (`DRAW`):**
   - If II plays $2 \to 0$, reaching $(\mathrm{I}, 7, 0, R_4, +1)$, this is **`I_WIN`**.
   - So II must play $2 \to 5$, reaching $(\mathrm{I}, 7, 5, R_4, +1)$ (`DRAW`).

5. **From $(\mathrm{I}, 7, 5, R_4, +1)$ (`DRAW`):**
   - If I plays $7 \to 10^*$, II captures $8^*$ ($5 \to 8^*$), reaching $(\mathrm{I}, 10, 8, \{6,9\}, +1)$, which is **`II_WIN`** ($\mathrm{dist}(8,6)=5 < 6=\mathrm{dist}(10,6)$, so even with I to move II reaches $6^*$ and $9^*$ first, winning $3$–$2$). (By contrast, $5 \to 2$ loses to I.)
   - So I must play $7 \to 4$, returning to $(\mathrm{II}, 4, 5, R_4, +1)$ — completing the 4-move draw loop $(4,5) \to (4,2) \to (7,2) \to (7,5) \to (4,5)$.

### Mechanical Verification of Exact Invariants

The pure-stdlib, zero-float, zero-division, AST-self-audited script `verify.py` (SHA-256: `0ebbd6849bef719de374cce9e9a401e05adedae2f5a365a0d67aace624e3239f`) confirms:
- `T` is a valid tree (11 vertices, 10 edges, connected, acyclic) with $V_C \cap \{1, 5, 7\} = \emptyset$.
- Sanity checks reproduce both Theorem `th:q.wins` (`q.wins.eps`, 9 vertices, 3 customers, II wins from $(0,0)$) and Theorem `th:draw` (`draw.eps`, 10 vertices, 3 customers, forced draw from $(0,0)$) from `arXiv:cs/0212001v1`.
- Exact backward-induction reachability confirms neither player can force a win or tie, AND constructs and independently verifies closed invariants $D_I$ and $D_{II}$ (checking axioms 1–4 directly without referencing the solver):
  - **No passing, $T$, $(1, 5)$:** $|D_I| = 205$ (4 strict-win terminals), $|D_{II}| = 322$ (3 strict-win terminals).
  - **No passing, $T$, $(7, 5)$:** $|D_I| = 205$ (4 strict-win terminals), $|D_{II}| = 240$ (3 strict-win terminals).
  - **Passing allowed, $T$, $(1, 5)$:** $|D_I| = 450$ (3 strict-win terminals), $|D_{II}| = 423$ (3 strict-win terminals).
  - **Passing allowed, $T$, $(7, 5)$:** $|D_I| = 454$ (5 strict-win terminals), $|D_{II}| = 313$ (3 strict-win terminals).
  - **No passing, $T_2$, $(9, 2)$:** $|D_I| = 144$ (3 strict-win terminals), $|D_{II}| = 124$ (2 strict-win terminals).
- All 14 distinct branch classifications listed above match exact minimax-reachability values (`BRANCHES=14/14`, with distinctness asserted dynamically), and the return move $7 \to 4$ from $(\mathrm{I}, 7, 5, R_4, +1)$ closes the cycle at $(\mathrm{II}, 4, 5, R_4, +1)$. $\blacksquare$

---

## Scope & Open Subcases

1. **Exact wording vs. identical starting point:** In `arXiv:cs/0212001v1`, every theorem in Sections `se:common`, `se:trees`, and `se:stars` that assumes $v_I = v_{II}$ states it explicitly (`th:bipartite`, `th:q.wins`, `th:draw`, `th:vorsprung`, `apriori`, `q.tree`, and `se:stars:786`), whereas `Conjecture \ref{co:force}` omits it, states *"one of the players can force a win or a tie"*, and immediately adds *"In particular, this implies that for the case of identical starting point and an odd number of customers, player I always wins the game."* Thus $T$ with $(v_I, v_{II}) = (1, 5)$ refutes `co:force` as stated.
2. **Restricted subcases left open:**
   - **Identical starting point ($v_I = v_{II}$):** Remains open; in our exploratory C search (32,000+ random, spider, and symmetric trees with $n \le 13$, $k \in \{3,4,5,6\}$, no passing), we found `0` forced draws with $v_I = v_{II}$ (and `0` losses for Player I, consistent with `th:bipartite`).
   - **All customers on leaves:** Remains open; in $T$, customers $4$ and $6$ are internal vertices (and `10,000` random all-leaves trees with $n \le 13$, $k \le 5$ yielded `0` draws).
   - **Even-distance distinct starting points without passing ($d=0$, $\mathrm{dist}(v_I, v_{II})$ even):** Remains open **without passing** for $d=0$ (when passing is allowed, $T$ already has an even-distance $d=0$ draw at $(v_I, v_{II}) = (2, 7)$ with $\mathrm{dist}_T(2, 7) = 4$, verified in `verify.py`; without passing, $(I, 4, 2, R_4, +1)$ and $(I, 2, 7, R_4, -1)$ show draws exist at odd/even distances when $d = \pm 1$).
3. **Version-of-record & formalization:** Exact statement verified verbatim against `arXiv:cs/0212001v1` (`final.tex:681–684`); the Elsevier *TCS* **313**(3):377–392 (2004) PDF (`doi:10.1016/j.tcs.2002.12.001`) was not inspected directly (paywalled). Verification is in pure-stdlib Python (`verify.py`), not Lean.
