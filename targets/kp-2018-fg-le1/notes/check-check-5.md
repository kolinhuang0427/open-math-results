# Independent Verification Report (`check-5`) — `kp-2018-fg-le1`

**Verdict:** **PASS**  
**Checker:** `check-5` (Flash, independent pure-integer verifier)  
**Target:** `targets/kp-2018-fg-le1/` (`EGRES TR-18-07` / `arXiv:1806.03426v1`, Open Problems 4 & 2)  
**UTC Time:** `2026-12-14T06:55Z`  
**Methodology:** Read `TARGET.md` and `PROOF.md` first without opening `verify.py`; audited every definition, proof step, quantifier, edge case, and complexity claim; wrote and passed `notes/check-check-5.py` from scratch (pure `int`, AST-audited zero `float`/`complex`/`ast.Div`); then inspected and ran `verify.py`.

---

## 1. Statement & Scope Audit (`TARGET.md` vs `PROOF.md`)

- **Verbatim match:** Quotes Problem 2 (`acyclic_degree-bounded-arxiv.tex` L117–125), Open Problem 2 (`f(v)+g(v) <= 2`, L495–498, p. 7), and Open Problem 4 (`f(v)g(v) <= 1`, L505–508, p. 7) accurately.
- **Multigraph convention:** Finite loopless undirected multigraphs (parallel edges allowed, loops forbidden); $\mathbb{N} = \{0, 1, 2, \dots\}$. Note that in any acyclic orientation, parallel edges between two vertices must share the same direction (else they form a directed 2-cycle), so acyclic $(f, g)$-bounded orientations correspond bijectively to strict total orderings $\sigma$ with $\operatorname{left}_\sigma(v) \ge f(v)$ and $\operatorname{right}_\sigma(v) \ge g(v)$ (verified explicitly against ALL $2^{|E|}$ edge orientations with Kahn acyclicity checking in Suite A).
- **Scope exclusions:** Honestly excludes $f(v)g(v) \le 2$ (contains $(1, 2)$, `NP`-complete by `kp-2018-fplusg-le3`), Open Problem 1 (`kiraly-2009-12-acyclic-orient`), and directed-graph analogues (`arXiv:2509.05245`).

---

## 2. Step-by-Step Proof & Complexity Audit (`PROOF.md`)

- **Theorem 2 (Folklore Condition 1 / greedy):** Re-verified independently for loopless multigraphs (including parallel edges): $\max(0, \max(0, a - b) - c) = \max(0, a - b - c)$ for $b, c \ge 0$, so queue-based greedy fails iff the remaining set $X$ violates Condition 1. Runs in $O(|V| + |E|)$ time. **No gaps.**
- **Theorem 1 ($\Rightarrow$ Necessity):** Taking $x = \min_\sigma X$ gives (1); $x = \max_\sigma X$ gives (2); for nonempty $K \subseteq D$, taking $x_1 = \min_\sigma K$ and $x_2 = \max_\sigma K$ gives distinct neighbors $u_1 <_\sigma x_1 \le_\sigma x_2 <_\sigma u_2$ in $N_G(K)$, even with parallel edges (distinct vertices!). **No gaps.**
- **Theorem 1 ($\Leftarrow$ Sufficiency):**
  - Base cases $n = 0$ and $n = 1$ ($f(v) = g(v) = 0$) are exact.
  - $S_R \neq \emptyset$ by (2) on $X = V$; $f$-valid orderings nonempty & finite by (1) and Theorem 2.
  - **Claim ($p(\alpha) = n$):** If $p < n$, $s = v_p \in S_R$, $P = \{v_1, \dots, v_{p-1}\}$ (possibly empty if $p = 1$), $T = \{v_{p+1}, \dots, v_n\} \neq \emptyset$. Every $t \in T$ has $g(t) \ge 1$. If any $t = v_j \in T$ satisfied $f(t) \le d_G(t, P)$, moving $t$ immediately before $s$ preserves $\operatorname{left}(w) \ge f(w)$ in all five position ranges ($w \in P$, $w = t$, $w = s$, $p < i < j$, $j < i \le n$, including boundary cases $p = 1$, $j = p + 1$, $j = n$, and parallel edges) while moving $s \in S_R$ to position $p + 1 > p$, contradiction. Hence $f(t) > d_G(t, P) \ge 0$, giving $f(t) = g(t) = 1$ (so $\emptyset \neq T \subseteq D$) and $d_G(t, P) = 0$, hence $N_G(T) \subseteq \{s\}$ and $|N_G(T)| \le 1$, contradicting (3). **No gaps.**
  - **Reduction $(G - v, f', g')$ for $v = v_n \in S_R$:** Preserves looplessness, $f'g' \le 1$, Condition (1) (from $\alpha$ minus $v_n$), Condition (2) (since $g(x) - d_G(x, v) \le d_{G'}(x, V' \setminus X)$ and $0 \le d_{G'}(x, V' \setminus X)$), Condition (3) (for $u \in K \subseteq D'$, $f(u) = 1$ and $g'(u) = 1$ force $g(u) = 1$ and $d_G(u, v) = 0$, so $K \subseteq D$ and $N_{G'}(K) = N_G(K)$), and degree feasibility $f'(u) + g'(u) \le d_{G'}(u)$ (all three cases $f'=0$, $g'=0$, $u \in D'$). Placing $v$ rightmost satisfies $\operatorname{left}_\sigma(v) = d_G(v) \ge f(v)$, $\operatorname{right}_\sigma(v) = 0 = g(v)$, and preserves all bounds on $V'$. **No gaps.**
- **Lemma 1 (Block-cut reformulation `(3) <=> (3') <=> (3'')`):** Checked all cases including $\widetilde{G}$ having no cut-vertices (including $K_2$ with parallel edges, where $|V \setminus D| \ge 2 \iff D = \emptyset$), disconnected components (parenthetical remark: Conditions (1)–(3) decompose componentwise, and (1) guarantees $D \cap V(C) \neq V(C)$ on every component of size $\ge 2$), end-blocks with unique cut-vertex $c_B$, and both subcases ($x$ non-cut vs $x$ cut) in `(3'') => (3')`. **No gaps.**
- **Theorem 2 (Complexity):**
  - Decision: $O(|V| + |E|)$ time via queue-based greedy Theorem 2, $O(|V| + |E|)$ parallel-edge deduplication (e.g., bucket/radix or timestamp scan), and Tarjan's $O(|V| + |E|)$ biconnected-component algorithm. (Note $\sum_B |V(B)| \le |V| + |E|$.)
  - Constructive: Works for **any** $v \in S_R$ such that Condition (1) holds on $(G - v, f|_{V \setminus \{v\}})$ (existence guaranteed by the Claim; the reduction proof for $(G', f', g')$ does not depend on how $v$ was chosen, and `left_sigma(v) = d_G(v) >= f(v) + g(v) = f(v)` holds by degree feasibility). Testing $\le |V|$ candidates per level in $O(|V| + |E|)$ gives $O(|V|^2(|V| + |E|))$ total time. **No gaps.**
- **Corollary 1 (Open Problem 2):** Every $f(v), g(v) \in \mathbb{Z}_{\ge 0}$ with $f(v) + g(v) \le 2$ satisfies $f(v)g(v) \le ((f(v)+g(v))/2)^2 \le 1$ (explicitly the 6 pairs $(0,0),(1,0),(0,1),(2,0),(0,2),(1,1)$). Immediate reduction to Theorem 2. **No gaps.**
- **Note on §5 counterexample:** $K_3$ with $(0,0),(1,1),(1,1)$ passes (1), (2), and singleton $|N(\{d\})| = 2$, fails (3) on $K = D$ ($|N(D)| = 1$), and has no valid ordering. Confirmed.

*(Minor non-blocking notes: `verify.py` L19–20 and L643 contain minor draft comments with zero effect on logic; `decide_theorem1_linear` assumes Problem 2's input guarantee $f + g \le d$, though Conditions (1)–(3) actually imply $f + g \le d$ anyway.)*

---

## 3. Independent Check Script (`notes/check-check-5.py`)

Command:
```bash
.venv/bin/python -B -W error -u targets/kp-2018-fg-le1/notes/check-check-5.py
```
Result (exit 0, `37723 ms`):
- `[PASS] Check 0`: Self-AST purity audit (zero `float`, zero `complex`, zero `ast.Div`, zero `Fraction`/`Decimal`/`truediv`).
- `[PASS] Suite A`: **771 cases** (`450` YES) on multigraphs with parallel edges (`n = 0..4`), checking **raw $2^{|E|}$ edge orientations** (with Kahn acyclicity checking, directly testing 2-cycles from parallel edges!) == `n!` vertex orderings == brute-force Conditions (1)–(3) (`2^n` subsets) == Lemma 1 `(3')` & `(3'')` (iterative Tarjan) == linear-time decision == constructive ordering.
- `[PASS] Suite B`: **EXHAUSTIVE 45,268 `(G, f, g)` instances** (`30,883` YES, `30,404` OP2 `f+g <= 2` instances) across **ALL 27 `n = 3` multigraphs** (edge multiplicities in `{0, 1, 2}`, verified against raw $2^{|E|}$, `3!`, brute Cond 1–3, Tarjan, constructive) AND **ALL 64 `n = 4` labeled simple graphs** (connected & disconnected, ALL valid `(f, g)` pairs with `fg <= 1, f+g <= d`, no sampling!).
- `[PASS] Suite C`: **22 adversarial** (incl. `K_3` counterexample with/without parallel edges, bowtie, interior block in `D`, disconnected, bridges, doubled `K_2`) + **350 random `n = 5, 6` multigraphs** + **30 random `n = 7` multigraphs** (`7! = 5040`), all matching `n!`, brute Cond 1–3, Tarjan, and constructive; **Claim** ($\max p(\alpha) = n$) directly verified over all $f$-valid orderings on 60 `n = 5` YES instances.
- `[PASS] Suite D`: **43 larger stress tests (`n = 15..51`)** incl. a 25-triangle chain (`n = 51`, 24 cut-vertices, interior blocks completely inside `D` allowed vs end-blocks rejected) and random multi-block/disconnected multigraphs (`14` YES), verifying Tarjan == naive `(3')` and constructive ordering validity.

*(Note: During creation, `check-check-5.py` caught two hand-typed expectation typos in Suite C's `adv` list — `P_4` with `[1,1,1,0]/[0,1,1,1]` is realized by `(3,2,1,0)`, and the bridge-`K_3` case put vertex `0` outside `D` instead of cut-vertex `2` — after fixing those two test expectations and adding an invalid `P_4` case, all checks passed immediately.)*

---

## 4. Author's `verify.py` Run

Inspected `targets/kp-2018-fg-le1/verify.py` (clean, zero float/complex literals, zero `ast.Div`, includes an awesome `n = 4` `(1, 2)` arrow-cycle sharpness witness proving `f(v)g(v) <= 1` cannot be weakened to `2`!) and ran:
```bash
.venv/bin/python -B -W error -u targets/kp-2018-fg-le1/verify.py
```
Result (exit 0):
```
Stage 0 (AST zero-float/zero-div self-audit): PASS
Stage 1 (exhaustive simple n=2..4): PASS (5331 instances: yes=3711, no=1620)
Stage 2 (edge cases n=0,1,2, disconnected, bridges): PASS
Stage 3 (exact n! multigraphs + OP2): PASS (checked=1086, yes=576, no=510, op2=185, lemma1=737, claim_moves=414)
Stage 4 (negative controls + large n=20..50 constructive): PASS (large yes=58, no=22)
ALL CHECKS PASSED
```

Both our independent verification (`notes/check-check-5.py`) and the author's `verify.py` pass completely. Zero gaps found.
