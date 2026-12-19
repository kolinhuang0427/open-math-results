# Independent Checker 2 Report (`c-chk-2`): `fmss-2104.14395-steiner-clawfree`

- **Date (UTC):** `2026-12-17T06:32Z`
- **Verdict:** **PASS** (verbatim source alignment confirmed with one minor cosmetic notation remark; independent exact-arithmetic verification passed 100%)
- **Independence attestation:** `targets/fmss-2104.14395-steiner-clawfree/verify.py` was **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `arXiv:2104.14395v1` and `PROOF.md`.

---

## 1. Verbatim Primary Source & Parameter Check (`arXiv:2104.14395v1`)

Checked directly in `tools/.arxiv_cache/eprint/2104.14395/`:

- **`preamble.tex` L157:** `\newcommand{\param}{\ensuremath{\kappa}}`
- **`05-Conclusion.tex` L11:**
  > `In particular, we highlight that, even though the closely related problem \problemName{Connected Dominating Set} is known to be $\FPT$ for \className{Claw-Free} graphs~\cite{Hermelin2019}, it is open whether \problemName{$\param$-Steiner Tree} is also $\FPT$ for \className{Line} and \className{Claw-Free} graphs.`
- **`parameterized_table.tex` L27, L93, L95:** Column header `\problemName{$\param$-StTree}`; rows `\className{Edge (or Line)}` -> `\TXP [T]` and `\className{Claw-Free}` -> `\TXP [T]`.
- **`02-Parameterized.tex` L16:** Parameterized problem defined as $L \subseteq \Sigma^* \times \mathbb{N}$ (so $\kappa \ge 0$ is permitted).
- **`02-Parameterized.tex` L180–188 (exact definition of `\param`-Steiner Tree):**
  - L181: `Given a graph $G$, a subset $X\subseteq V(G)$, called \emph{terminal} set, and a positive integer $t$, the problem consists of deciding whether there exists a subset $S\subseteq V(G)\setminus X$ such that $|S\cup X|\le t$ and $G[S\cup X]$ is connected --- and hence $G[S\cup X]$ contains a tree subgraph $\mathcal{T}$ with $X\subseteq V(\mathcal{T})$, called a \emph{Steiner tree} of $G$ for $X$.`
  - L182: `The vertices in $S$ are commonly called \emph{Steiner vertices}.`
  - L183–184: Notes that parameterization by $|X|$ is `FPT` (`DW.71`, `BHKK.07`), which implies parameterization by total size $|S \cup X| \le t$ is also `FPT`.
  - L186–188: `Interestingly enough, the problem is \W[2]-hard when parameterized by the number of Steiner vertices $|S|$ as shown in~\cite{MRR.08}. We denote by $\param$ the maximum number of Steiner vertices allowed in a given instance of the problem, and then we write \problemName{$\param$-Steiner Tree} to denote \problemName{Steiner Tree} parameterized by $\param$. Since the other parameterized versions of the problem are already known to be $\FPT$ for general graphs, this latter is the version considered in Table~\ref{table:second}.`
  - L196: `Finally, observe that a simple $\XP$ algorithm can be obtained by simply testing all $\BigOh{n^{\param}}$ possible vertex subsets $S\subseteq V(G)\setminus X$ of size at most $\param$.`
- **`03-Reductions.tex` L11–37 (`prop:SteinerBipartite`):** Confirms parameter $\kappa$ is $|V(T) \setminus X| \le \kappa$ (number of Steiner vertices).
- **`04-Steiner.tex` L47–51:** Formal problem box: Input = connected graph $G$, non-empty $X \subseteq V(G)$, positive integer $k$; Question = does there exist $S \subseteq V(G) \setminus X$ with $|S| \le k$ such that $G[S \cup X]$ is connected?
- **`01-Introduction.tex` L32:** `Claw-Free` means no induced $K_{1,3}$.

### Alignment Assessment (`TARGET.md` & `PROOF.md` vs Primary Source)
- **Parameter semantics:** **EXACT MATCH (zero drift).** Parameter is unambiguously the maximum number of Steiner vertices $|S| \le \kappa$ (not total tree size $|X \cup S|$, not number of terminals $|X|$).
- **Input domain:** `PROOF.md` L9–11 allows arbitrary finite simple undirected graphs $G$ (including disconnected graphs), arbitrary $X \subseteq V$ (including $X = \emptyset$), and any integer $k \ge 0$ (including $k = 0$), which strictly encompasses both `02-Parameterized.tex` and `04-Steiner.tex`.
- **Minor cosmetic / editorial notes (non-semantic, non-blocking):**
  1. In `05-Conclusion.tex` L11, `\param` renders as $\kappa$ (`κ-Steiner Tree`), whereas `TARGET.md` L13 and `PROOF.md` L7 quote it as `$p$-Steiner Tree` and write `(denoted $p$ in arXiv:2104.14395v1)`. Pure variable-letter mismatch (`p` vs `κ`), zero semantic drift.
  2. In `PROOF.md` L124, the text temporarily names the trimmed tree $T'$ while L133 names it $T_0$. Pure symbol mismatch, mathematically valid.
  3. Line graphs of loopless multigraphs are simple and claw-free (`PROOF.md` L15); confirmed mathematically and tested on 100 random loopless multigraphs.

---

## 2. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/fmss-2104.14395-steiner-clawfree/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/fmss-2104.14395-steiner-clawfree/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast` inside `check_self_ast_hygiene()`), exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] tightness_and_sharpness: 29 checks
  [OK] exhaustive_small_graphs (n=1..5): 12979 instances
  [OK] handcrafted_edge_cases: 30 checks
  [OK] random_line_graphs (simple+multigraph): 368 decision checks, 154 root-graph equiv checks
  [OK] random_k1d_graphs (claw-free/K14/K15): 981 decision checks (non-line W4 witnesses=101, K14 w/ claws=130)
  [OK] random_general_dp_tables (full D[M,v]+dist_V+L2): 1870 table entries
  [OK] combinatorial_identity (c=2..20): 19 values
  PASS
  ```

### Coverage Summary
1. **Lemma 1 ($c \le (d - 2)k + 1$ & tightness):**
   - Exhaustively verified across ALL simple labeled graphs on $n = 1..5$ (including disconnected graphs) and all nonempty $X$ with $c \ge 2$ (`12979` instances) for every $d \in \{3, 4, 5\}$ for which $G$ is $K_{1,d}$-free.
   - Tightness construction verified for all $(d, k) \in \{3, 4, 5, 6, 7\} \times \{0, 1, 2, 3, 4\}$ (exact $K_{1,d}$-freeness, exact $c = (d - 2)k + 1$, connected $G[X \cup S]$, brute-force minimum $|S| = k$ for all $|V| \le 13$ and DP rejection at $k - 1$).
   - Sharpness of the $K_{1,d}$-freeness hypothesis verified on $K_{1,d}$ itself ($d = 3, 4, 5, 6$): $c = d > (d - 2)\cdot 1 + 1$ with $|S| = 1$.
2. **Lemma 2 (contraction) + Lemma 3 (vertex-weighted Dreyfus–Wagner DP, `0-1` BFS, backtracking) + Theorems 1 & 2:**
   - Verified `0-1` BFS `dist_V` matrix against independent Bellman–Ford on random general graphs.
   - Verified **full** `D[M, v] == OPT(M, v)` table equality (`1870` entries on random general graphs plus handcrafted Lemma 3 Case 2 stress tests: weight-$0$ terminal $t_j \notin M$ of degree $2$ and degree $3$, and L123 pendant leaf $v \notin M_T$ attached via degree-$2$ $p_1$ to branch vertex $u \notin M_T$).
   - Verified backtracked Steiner set $S$ satisfies $|S| = D[\{0,\dots,c-1\}, t_0] \le k$, $S \cap X = \emptyset$, and $G[X \cup S]$ connected on every YES-instance.
   - Handcrafted edge cases (`30` checks): empty $G$ with $X = \emptyset$ ($k = 0, 2$), disconnected $G$ with $X = \emptyset$ and $|X| = 1$, connected $G[X]$ with cycle ($k = 0$), disconnected $G$ with $X$ inside one component (YES) vs across two (NO), $k = 0$ with $c = 2$ (NO), non-tree minimal Steiner induced subgraphs (triangles/chords), disconnected $G[X]$ with cycles inside components, tight $c = (d - 2)k + 1$ YES, and NO instances with $c = (d - 2)k + 2$ for $d = 3, 4, 5$.
   - Random line graphs of simple graphs and loopless multigraphs (`200` graphs, `368` decision checks, all verified claw-free), plus Line-Graph Remark root-graph edge-Steiner equivalence (`154` checks).
   - Random claw-free graphs (100 complements of triangle-free graphs + 100 repaired random graphs, `101` containing induced $W_4$ witnesses), `200` random $K_{1,4}$-free graphs (`130` containing induced claws $K_{1,3}$), and `100` random $K_{1,5}$-free graphs (`981` decision checks total).
   - Combinatorial bound $\sum_{s=2}^c \binom{c}{s}(2^s - 2) = 3^c - 2\cdot 2^c + 1 < 3^c$ checked exactly for $c = 2..20$.
