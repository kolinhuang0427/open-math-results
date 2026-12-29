# Blind Pro R1 Audit — `menton-1206.2111-ppvc-npc`

- **Auditor:** `@audit-1` (`auto` / Gemini Pro Next, blind R1 — `notes/` unread)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking defects, `2` minor non-blocking nits `N1`–`N2`)
- **Classification Label:** `written proof, internally audited`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/menton-1206.2111-ppvc-npc/verify.py` (exit `0`, `ALL SUITES PASS`)

## Audited Artifact SHA-256 Digests

| File | SHA-256 |
|---|---|
| `targets/menton-1206.2111-ppvc-npc/TARGET.md` | `6ad5ab7d88373d82e8fa5657d0a9d1955e0ed56094d055a20ad2aecdfd695506` |
| `targets/menton-1206.2111-ppvc-npc/PROOF.md` | `d89e082cbe33980dc906d9914344562652ffd6e89de3ee81de515c08401f1f5f` |
| `targets/menton-1206.2111-ppvc-npc/verify.py` | `df167134430d9cbaf7de2c025221a5ffd809281e2b7b4a3127da4cdbb144be44` |
| `tools/.arxiv_cache/eprint/1206.2111.src` (`schulze.tex`) | `a6457e0502628ee68e5df9346d021f48335ec8565c786a9a8139fcfb127e6260` |
| `tools/.arxiv_cache/eprint/2405.08956v1.src` (`ijcai-supplementary.tex`) | `5c2570224c998dbc77edd5962a9dbaab1a99556ed54ae7045f95fc535585b4fa` |

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Completeness

- **Primary source `arXiv:1206.2111v4` (`schulze.tex`, lines 2232–2247):** Verified verbatim character-for-character. `PPVC` asks, given a directed graph $G = (V, E)$, distinct vertices $s, t \in V$, and $k \in \mathbb{N}$, whether there exists $V' \subseteq V$ with $|V'| \le k$ such that $G - V'$ contains a directed path from $t$ to $s$ and no directed path from $s$ to $t$. Menton & Singh explicitly state its complexity is unknown beyond $\mathrm{NP}$.
- **Recent secondary confirmation `arXiv:2405.08956v1` (`ijcai-supplementary.tex`, lines 1472–1492, 1554–1559):** Verified verbatim character-for-character. Confirms `Maximum-Inclusion PPVC` (`MI-PPVC`, with strict subset $V_l \subset V$ and integers $x, y$) and `Colored PPVC` (`C-PPVC`, with color map $\mathrm{col}$, $V[\mathrm{col}(v)] \subseteq V'$, and no vertex sharing $s$'s or $t$'s color in $V'$) were still open as of IJCAI 2024.
- **`CHARTER.md` L15 completeness:** **PASS.** Theorem 1 completely settles the complexity of `PPVC` as $\mathrm{NP}$-complete (even on simple oriented digraphs with zero $2$-cycles, $k \ge 1$ valid under both $0 \in \mathbb{N}$ and $\mathbb{N} = \{1, 2, \dots\}$, and for every budget $2rn - 2r \le k \le |V|$). Corollary 1 settles both `MI-PPVC` and `C-PPVC` as $\mathrm{NP}$-complete. Explicit non-claims accurately state that these results remove the proposed $\mathrm{P}$-membership route via `PPVC`/`MI-PPVC`/`C-PPVC` without claiming hardness of the Schulze voting control problems themselves or contradicting Theorem `\ref{thm:ccdc-neighbors}` of `2405.08956v1`.

---

## 2. Adversarial Line-by-Line Proof Audit

### Theorem 1 (`PPVC` is $\mathrm{NP}$-complete) — **SOUND**
1. **$\mathrm{NP}$ membership (`Step 1`):** Trivial and exact (guess $V' \subseteq V$, verify $|V'| \le k$, $s, t \notin V'$, $t \rightsquigarrow s$ and $s \not\rightsquigarrow t$ in $G[V \setminus V']$ via two BFS runs).
2. **Case partition of `Clique` (`Step 2`):** Exhaustive and disjoint for all $n \ge 0, r \ge 0$: (i) $r = 0$ or ($r = 1, n = 1$) $\mapsto$ fixed simple oriented YES-instance ($|V| = 3$, $k = 1 = |V| - 2$); (ii) $r > n$ $\mapsto$ fixed simple oriented NO-instance ($|V| = 2$, $k = 1$); (iii) $1 \le r \le n$ and $n \ge 2$ $\mapsto$ general $(2r + 5)$-layer construction with $2rn - 2r = 2r(n - 1) \ge 2 \ge 1$.
3. **Simple orientedness & size (`Step 3`):** Verified every layer jump:
   - Every forward edge in $E_{\mathrm{fwd}}$ has $\ell(b) - \ell(a) = +1$.
   - Every backward edge in $E_{\mathrm{back}}$ has $\ell(b) - \ell(a) \le -2$: $(s, w_{\beta, j})$ gives $\beta - r - 2 \le -2$; $(u_{\alpha, i}, t)$ gives $-1 - \alpha \le -2$; $(w_{\beta, j}, u_{\alpha, i})$ gives $\alpha - \beta - r - 1 \le -2$.
   - Consequently $E_{\mathrm{fwd}} \cap E_{\mathrm{back}} = \emptyset$, no self-loops, no parallel edges, and no directed $2$-cycles (since $\{+1\} \cup (-\infty, -2]$ is disjoint from its negation $\{-1\} \cup [2, +\infty)$).
   - Exact vertex count $|V| = 2rn + 5 = O(n^2)$ and exact edge count $|E| = (2 + 4n + (r-1)n(n-1)) + (2rn + rn(n-1) + r(r-1)(n^2 - 2|E_0|)) = O(r^2 n^2) = O(n^4)$ verified algebraically.
4. **Forward direction (`Clique` $\implies$ `PPVC`, `Step 4`):** Given an $r$-clique $i_1 < \dots < i_r$, deleting $V' = V \setminus S$ removes exactly $(2rn + 5) - (2r + 5) = 2rn - 2r \le k$ vertices. Strict monotonicity $i_1 < \dots < i_r$ guarantees the forward $t \to s$ path lies in $G[S]$. The set $R = \{s, w_{\mathrm{end}}, w_{1, i_1}, \dots, w_{r, i_r}\} \subsetneq S$ has zero outgoing edges to $S \setminus R$ in $G[S]$ (for $\alpha = \beta$, $i_\alpha = i_\beta$ is not in $E_{\mathrm{back}}$; for $\alpha \neq \beta$, $i_\alpha \neq i_\beta$ and $\{i_\alpha, i_\beta\} \in E_0$ is not in $E_{\mathrm{back}}$). Since $s \in R$ and $t \notin R$, no $s \to t$ path exists in $G - V'$.
5. **Converse direction (`PPVC` $\implies$ `Clique`, `Step 4`):** Given any $V'$ with a $t \to s$ path and no $s \to t$ path in $G - V'$, let $P$ be a simple $t \to s$ path in $G - V'$. Since $P$ starts at $t$ (in-degree $0$ in $P$) and ends at $s$ (out-degree $0$ in $P$), $P$ cannot use $(u_{\alpha, i}, t)$ or $(s, w_{\beta, j})$; and $P$ cannot use any $(w_{\beta, j}, u_{\alpha, i}) \in E_{\mathrm{back}}$ because $s, w_{\beta, j}, u_{\alpha, i}, t \in V(P) \subseteq V \setminus V'$ would form the $3$-edge path $s \to w_{\beta, j} \to u_{\alpha, i} \to t$ in $G - V'$. Hence $E(P) \subseteq E_{\mathrm{fwd}}$, forcing $P$ to step $+1$ per layer through a unique $u_{\alpha, i_\alpha}$ and $w_{\beta, j_\beta}$ per layer ($i_1 < \dots < i_r$, $j_1 < \dots < j_r$). Absence of $s \to w_{\beta, j_\beta} \to u_{\alpha, i_\alpha} \to t$ forces $(w_{\beta, j_\beta}, u_{\alpha, i_\alpha}) \notin E$ for all $\alpha, \beta \in [r]$: $\alpha = \beta$ gives $j_\alpha = i_\alpha$, and $\alpha \neq \beta$ gives $\{i_\alpha, i_\beta\} \in E_0$. Moreover, no additional vertex $u_{\alpha, i'}$ ($i' \neq i_\alpha$) or $w_{\beta, j'}$ ($j' \neq i_\beta$) can survive in $V \setminus V'$, so the reduction is in fact **parsimonious** (exact bijection between $r$-cliques and valid cuts, all of cardinality $2rn - 2r$).

### Corollary 1 (`MI-PPVC` and `C-PPVC` are $\mathrm{NP}$-complete) — **SOUND**
- **`MI-PPVC`:** Adding one isolated vertex $z \notin V$ with $V_l = \{z\}$ (strictly $\emptyset \subsetneq V_l \subsetneq V \cup \{z\}$), $x = k$, $y = 1$ forces $z \in W$ for any yes-certificate $W$ and yields an exact equivalence preserving simple orientedness and $x, y \ge 1$.
- **`C-PPVC`:** Assigning an injective coloring $\mathrm{col}: V \to \{1, \dots, |V|\}$ makes $V[\mathrm{col}(v)] = \{v\} \subseteq V'$ vacuous for all $v \in V'$ and automatically respects the $s, t$ color-exclusion condition of `ijcai-supplementary.tex:L1479–1483`.

---

## 3. Non-Blocking Nits (`N1`–`N2`)

- **N1 (`verify.py:L217–219`):** `solve_ppvc_unrestricted_simple_paths` enumerates all simple $t \to s$ paths $P$ and checks `rem = vset - visited` against `len(rem) <= k`. While this is **100% exact** on the reduction digraph $G$ for all $k \ge 2rn - 2r$ (because every valid PPVC of $G$ has exact size $2rn - 2r$ and equals $V \setminus V(P)$), it is not a general-purpose `PPVC` solver for arbitrary digraphs with smaller budgets; clarifying that scope in its docstring would avoid misreading.
- **N2 (`TARGET.md`):** Does not yet list the SHA-256 digests of `PROOF.md` and `verify.py` (it already lists exact matching SHA-256 digests for `1206.2111.src` and `2405.08956v1.src`).

---

## 4. Verifier Execution, External AST Audit & Clean-Room Checks

- **External AST audit of `verify.py`:** `imports=['from collections', 'from itertools', 'random']`, `floats=[]`, `divs=[]`, `fdivs=[]`, `pows=[]`, `asserts=29`, `trailing_nl=True`.
- **Verbatim execution (`.venv/bin/python -B -W error -u targets/menton-1206.2111-ppvc-npc/verify.py`, exit `0`):**
  ```text
  SUITE 1 PASS: 22 named/edge cases (bf_subsets=33, unrestricted_paths=42, witness_all_layered=16)
  SUITE 2 PASS: 120 random graphs (yes=86, no=34, bf_subsets=90, unrestricted_paths=120, witness_all_layered=120)
  SUITE 3 PASS: 12 MI-PPVC (z & empty) + C-PPVC checks + color-enforcement sanity checks
  ALL SUITES PASS
  ```
- **Independent clean-room exhaustive $2^{15}$ subset check (`n = 3, r = 2`, beyond `verify.py`'s `|V| - 2 <= 13` brute-force cutoff):**
  - `K_3` (`3` 2-cliques): `valid_PPVC_subsets = 3`, `min_cut_sz = 8 == k_tight`;
  - `P_3` (`2` 2-cliques): `valid_PPVC_subsets = 2`, `min_cut_sz = 8 == k_tight`;
  - `empty_3` (`0` 2-cliques): `valid_PPVC_subsets = 0`, `min_cut_sz = None`.
  Confirms the exact parsimonious bijection between $r$-cliques and valid PPVCs across all $2^{15} = 32{,}768$ subsets of $V \setminus \{s, t\}$.
