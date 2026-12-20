# Blind Adversarial Pro Audit (`audit-1`) — `adamus-0711.4394-long-cycle-conjecture`

- **Auditor:** `audit-1` (Pro, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-3.md`, and primary source `tools/.arxiv_cache/eprint/0711.4394.src` in full)
- **Target:** `targets/adamus-0711.4394-long-cycle-conjecture/`
- **Primary Source Verified Verbatim (`tools/.arxiv_cache/eprint/0711.4394.src`, 243 lines, `arXiv:0711.4394v2`, 2007-11-30; `v1` 2007-11-28, 19.1 yrs):**
  - Standing convention (L37): finite, undirected, simple graphs (no loops or multiple edges).
  - **`Conjecture 1.1`** (`\label{conj:long-cycles}`, L40–48): *"Let $G$ be a $2$-connected graph of order $n\geq3$, $n\neq5,7$, and let $k<n/2$ be an integer. If $d(x)+d(y)\geq n-k$ for every pair of non-adjacent vertices $x$ and $y$, then $G$ contains a cycle of length $n-k$, unless $G$ is bipartite and $n-k\equiv1\ (\bmod2)$."*
  - Remark `\ref{rem:sharp}` (L51–55): explicitly invokes $C_5$ and $C_7$ to justify $n \neq 5, 7$, confirming the conclusion requires a cycle of **exact** length $n - k$.
  - Proposition `\ref{prop:conj-holds}` (L93–122): proves $k = 1$ via Theorem `\ref{thm:main}` and Häggkvist–Faudree–Schelp (implicitly assuming non-degenerate $n - k \ge 3$).
- **Verdict:** **`PASS`** — Complete, self-contained, elementary, hand-checkable unconditional disproof (**`FALSE`**) of Conjecture `\ref{conj:long-cycles}` via four finite simple $2$-connected non-bipartite counterexamples covering both parities of $n$ and $L = n - k$, including strict inequality $6 > 5$. Zero blocking mathematical, quantifier, model-fidelity, or verification errors found; one minor non-blocking wording note on the L30 parenthetical minimality remark in §4.

---

## 1. Exact Statement & `CHARTER.md` L15 Compliance

- **Full exact-statement refutation:** Every counterexample satisfies $n \ge 3$, $n \notin \{5, 7\}$, $0 \le k < n/2$, $n - k \ge 3$, finite simple $2$-connected, non-bipartite (so the bipartite-odd exception never triggers), $d(x) + d(y) \ge n - k$ for all non-adjacent $x, y$, and contains **no** cycle of length $n - k$.
- **Transparent non-claims:** Properly excludes the weaker *"at least $n - k$"* statement, the proved $k = 1$ case (`prop:conj-holds`), and fixed-$k$ large-$n$ asymptotics.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

1. **Theorem 1 — $G_6$ at $(n, k, L) = (6, 2, 4)$ (L13–28):**
   - $E(G_6) = \{(0,1),(0,5),(1,3),(1,5),(2,4),(2,5),(3,4)\}$ (7 edges) = spanning $6$-cycle $(0,1,3,4,2,5,0)$ plus chord $(1,5)$.
   - $n = 6 \notin \{5, 7\}$, $k = 2 < 3$, $L = 4$ even, triangle $\{0,1,5\}$ (non-bipartite).
   - Spanning $6$-cycle $\implies 2$-connected. Degrees `[2, 3, 2, 2, 2, 3]` $\implies d(x) + d(y) \ge 4 = n - k$ for all distinct pairs.
   - $G_6 - 5$ is the acyclic $5$-vertex path $0 - 1 - 3 - 4 - 2$ and $N(5) = \{0, 1, 2\}$, so the unique paths between pairs in $N(5)$ have lengths $1, 3, 4$, giving exact cycle lengths $\{3, 5, 6\}$ (no $C_4$). **Airtight.**
2. **Theorem 2(a) — $H(4,1)$ at $(n, k, L) = (8, 3, 5)$ (L38–49):**
   - Two $K_4 - e$ blocks $B_1 = \{0,1,2,3\}$ (missing $(0,1)$) and $B_2 = \{0,4,5,6\}$ (missing $(0,4)$) sharing $0$, plus $1 - 7 - 4$ (12 edges).
   - $2$-connectedness checked for every vertex deletion (including verified spanning path $7-1-3-0-5-6-4$ in $H(4,1) - 2$).
   - Degrees `[4, 3, 3, 3, 3, 3, 3, 2]`: every non-neighbor of $7$ has degree $\ge 3$, so $\min_{\text{non-adj}} (d(x) + d(y)) = 5 = L$. Non-bipartite (triangle $\{0,2,3\}$).
   - Cycles avoiding $7$ lie in $B_1$ or $B_2$ ($\le 4$); cycles using $7$ take $1-7-4$ (len $2$) plus a $1$-$4$ path in $B_1 \cup B_2$ through $0$ (len $\ge 2 + 2 = 4$ since $(0,1),(0,4) \notin E$), giving length $\ge 6 > 5$. **Airtight.**
3. **Theorem 2(b) — $G_{4,2}$ at $(n, k, L) = (9, 4, 5)$ (L51–60):**
   - $H(4,1)$ plus vertex $8$ adjacent to $\{1, 4, 7\}$ (15 edges).
   - $2$-connected ($H(4,1)$ is $2$-connected and $d(8) = 3 \ge 2$). Degrees `[4, 4, 3, 3, 4, 3, 3, 3, 3]` $\implies$ every distinct pair has sum $\ge 6 > 5$ (**strict inequality**). Non-bipartite (`{0,2,3}`).
   - Cycles avoiding $\{7, 8\}$ or lying inside $B_3 = \{1, 4, 7, 8\}$ have length $\le 4$; any cycle meeting both $\{7, 8\}$ and $(B_1 \cup B_2) \setminus \{1, 4\}$ splits across cutset $\{1, 4\}$ into a $1$-$4$ path in $B_3$ via $\{7, 8\}$ (len $\ge 2$) and a $1$-$4$ path in $B_1 \cup B_2$ via $0$ (len $\ge 2 + 2 = 4$ since $(1,4),(0,1),(0,4) \notin E$), giving length $\ge 6 > 5$. **Airtight.**
4. **Theorem 2(c) — $H(5,2)$ at $(n, k, L) = (11, 5, 6)$ (L62–73):**
   - Two $K_5 - e$ blocks $B_1 = \{0..4\}$ (missing $(0,1)$) and $B_2 = \{0,5..8\}$ (missing $(0,5)$) sharing $0$, plus $1 - 9 - 10 - 5$ (21 edges).
   - $2$-connectedness checked across all symmetry classes; degrees `[6, 4, 4, 4, 4, 4, 4, 4, 4, 2, 2]` with $(9,10) \in E \implies \min_{\text{non-adj}} (d(x)+d(y)) = 2 + 4 = 6 = L$. Non-bipartite (`{0,2,3}`).
   - Cycles avoiding $\{9, 10\}$ stay in $B_1$ or $B_2$ ($\le 5$); cycles meeting $\{9, 10\}$ take $1-9-10-5$ (len $3$) plus $1$-$0$ in $B_1$ ($\ge 2$) plus $0$-$5$ in $B_2$ ($\ge 2$), giving length $\ge 7 > 6$. **Airtight.**

---

## 3. Verification & Clean-Room Check

1. **Author `verify.py` (173 lines):**
   - External AST audit: `IMPORTS: ['ast', 'itertools']`, zero floats/complex/`ast.Div`/`ast.Pow` (only `open` is inside `ast_self_audit(__file__)` at L11).
   - Execution: `.venv/bin/python -B -W error -u targets/adamus-0711.4394-long-cycle-conjecture/verify.py` → **exit `0`** (`ALL SUITES PASSED`).
2. **Independent clean-room brute-force DFS verification (`audit-1`, exit `0`):**
   - Re-transcribed all 4 edge sets verbatim from `PROOF.md` (independent of bitmask code): verified exact degrees, $2$-connectivity by all single-vertex deletions, non-bipartiteness, exact `min_nonadj_sum` (`4, 5, 6, 6`), exact full cycle-length spectra (`[3,5,6]`, `[3,4,6,7,8]`, `[3,4,6,7,8,9]`, `[3,4,5,7,8,9,10,11]`), spanning $6$-cycle & $G_6 - 5$ path, and spanning path in $H(4,1) - 2$.

---

## 4. Minor Non-Blocking Promotion-Time Polish Note

- **Parenthetical minimality note (`PROOF.md` L30):** Reads *"for $n \in \{3, 4\}$, $k < n/2$ implies $k \le 1$, which holds by Ore's theorem [$k = 0$] and Adamus's Proposition `\ref{prop:conj-holds}` [$k = 1$] ... Thus $n = 6$ is the smallest possible order of a counterexample."* Strictly speaking, for $(n, k) = (3, 1)$ ($n - k = 2$, degenerate — no simple graph has a $2$-cycle, implicitly excluded by Adamus's Proposition 2.1, as are $k < 0$), $K_3$ lacks a $2$-cycle; $n = 6$ is minimal among all non-degenerate parameters ($k \ge 0$ and $n - k \ge 3$). Recommend adding *"(for non-degenerate $k \ge 0, n - k \ge 3$)"* on promotion (also noted by `check-3`).
