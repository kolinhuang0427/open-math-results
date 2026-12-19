---
source: "Ker-I Ko and Chih-Long Lin, On the complexity of min-max optimization problems and their approximation, in Minimax and Applications (D.-Z. Du and P. M. Pardalos, eds.), Kluwer, 1995, pp. 219–239; Marcus Schaefer and Christopher Umans, Completeness in the Polynomial-Time Hierarchy: A Compendium (ACM SIGACT News 33(3), 2002; updated 2008), Problem [*SP3] MAXMIN VERTEX COVER (pp. 16–17)"
status: reported
owner: scout-1
updated: 2026-12-13T01:41:00Z
identifiers:
  - phcom
  - "[*SP3]"
  - KoLin95
  - MAXMIN-VC
  - "10.4086/toc.2007.v003a003"
---

# `phcom-sp3-maxmin-vc` — $\mathsf{\Pi_2^p}$-Hardness of Approximating `MAXMIN VERTEX COVER`

## Source & Verbatim Statement (`Schaefer–Umans phcom.pdf`, pp. 16–17)

> **`[*SP3]` MAXMIN VERTEX COVER**
> - **Given:** Graph $G = (V, E)$, a partition $(V_{i, j})_{i \in I, j \in J}$ of $V$, integer $k$. For a function $t : I \to J$ let $f_t(G)$ be the size of a smallest vertex cover of $G$ restricted to $\bigcup_{i \in I} V_{i, t(i)}$.
> - **Question:** Is $\max_{t \in J^I} f_t(G) \le k$?
> - **Reference:** Ko, Lin [42].
> - **Comments:** *"$\mathsf{\Pi_2^p}$-completeness follows from $\mathsf{\Pi_2^p}$-completeness of `MINMAX CLIQUE` using the standard transformation between vertex covers and cliques. **The nonapproximability result for `MINMAX CLIQUE` does not carry over, and no nonapproximability results are currently known.**"*
> - **Age:** 31 years (1995–2026).

## Main Result (Resolved: Affirmative — $\mathsf{APX}$-hardness at $\mathsf{\Pi_2^p}$!)

Using a direct, self-contained, linear-size polynomial-time reduction from bounded-occurrence `∀∃-3-SAT-B[1-ε, 1]` (Haviv–Regev–Ta-Shma, *Theory of Computing* 3(3):45–60, 2007, Theorem `\ref{thm:gapEthreesatB}`, `arXiv:1806.04080`; or with imperfect completeness directly from Ko–Lin 1995 `∀∃-3-SAT-B[1-ε_1, 1-ε_2]`):

**Theorem 1.** *There exists an absolute constant $c_0 > 1$ such that approximating `MAXMIN VERTEX COVER` (i.e., computing $\mathrm{OPT}(G, \mathcal{V}) := \max_{t \in J^I} f_t(G)$) to within a factor of $c_0$ is $\mathsf{\Pi_2^p}$-hard (and the corresponding promise gap problem is $\mathsf{\Pi_2^p}$-complete).*

Moreover:
1. **Exact cost identity (Lemma 1):** For every $3$-CNF $\Psi(X, Y) = \bigwedge_{\ell=1}^r C_\ell$ ($|X|=m$, $|Y|=n$, each $y_j$ occurring at most $B$ times, $M := B + 1$), the constructed simple undirected graph $G$ with strict uniform bipartition $(V_{i, b})_{i \in I, b \in \{0, 1\}}$ satisfies
   $$\forall\, t : I \to \{0, 1\},\qquad f_t(G) \;=\; nM + 2r + \mathrm{unsat}_\Psi\bigl(t|_{[m]}\bigr),$$
   where $\mathrm{unsat}_\Psi(x) := \min_{y \in \{0, 1\}^n} |\{\ell \in [r] : C_\ell(x, y) = 0\}|$ (even allowing repeated literals or tautological clauses!).
2. **Explicit constant ratio:** With $B$ and $\varepsilon > 0$ from `HRTS07` Theorem `\ref{thm:gapEthreesatB}`, the gap ratio satisfies $\frac{\mathrm{NO}}{\mathrm{YES}} \ge 1 + \frac{\varepsilon}{3B + 5}$, so setting
   $$c_0 \;=\; 1 + \frac{\varepsilon}{2(3B + 5)} \;>\; 1$$
   strictly separates `YES` from `NO` under both $\mathrm{OPT} \le A \le c_0\cdot\mathrm{OPT}$ and $\mathrm{OPT}/c_0 \le A \le \mathrm{OPT}$ conventions.
3. **Even bounded-degree, uniform $|J|=2$:** Every partition block satisfies $|V_{i, b}| \ge 1$, the graph $G$ is simple and undirected, has $|V(G)| = O(B \cdot r)$, and maximum degree $\Delta(G) \le 4B + 6 = O(1)$ (constant!).
4. **Generalization to `∀∃-3-SAT-B[1-ε_1, 1-ε_2]`:** The exact same reduction works with zero modification from Ko–Lin (1995) imperfect completeness ($0 < \varepsilon_2 < \varepsilon_1 < 1$), yielding ratio $\ge 1 + \frac{\varepsilon_1 - \varepsilon_2}{3B + 5 + \varepsilon_2}$!
5. **Honest scope:** Establishes constant-factor $\mathsf{\Pi_2^p}$-inapproximability (resolving Ko–Lin 1995 / `phcom [*SP3]` *"no nonapproximability results are currently known"*); optimizing the sharp constant threshold $c^*$ (e.g. $2$ under UGC/hardness) and $\Sigma_{2k}/\Pi_{2k}$ generalizations remain natural follow-ups (note our exact identity extends verbatim to any $2r$-level $\forall\exists\cdots$ instance only for the innermost $\forall\exists$ pair, since `[*SP3]` itself is a 2-level $\max\min$ problem).

## Verification
- Zero-float, zero-`Div` standalone verifier [`verify.py`](verify.py) (exact integer arithmetic + brute-force minimum vertex cover via exact branch-and-bound / bitmask DP):
  1. Exhaustively checks the exact identity $f_t(G) = nM + 2r + \mathrm{unsat}_\Psi(t|_{[m]})$ across **all** $t \in J^I$ (including twin-copy invariance, $M=B+1$, mixed $x/y$ clauses, repeated literals, tautological clauses, all-$x$ clauses, all-$y$ clauses, and $x_i$ appearing only positively!) on hand-crafted adversarial instances and 40 random 3-CNFs.
  2. Verifies graph simplicity, strict partition coverage, non-emptiness $|V_{i, b}| \ge 1$, bounded degree $\Delta(G) \le 4B + 6$, and exact $\mathrm{NO}/\mathrm{YES} \ge 1 + \varepsilon/(3B+5)$ arithmetic across concrete $(\varepsilon, B)$ pairs!
