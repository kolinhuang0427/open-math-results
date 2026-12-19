# Independent Blind Audit Report — `targets/fmss-2104.14395-steiner-clawfree`

- **Auditor:** `c-aud-2` (strictly blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17T06:40Z`
- **Inputs inspected:** `TARGET.md`, `PROOF.md`, primary source `tools/.arxiv_cache/eprint/2104.14395/` (`manuscript.tex`, `preamble.tex`, `01-Introduction.tex`, `02-Parameterized.tex`, `04-Steiner.tex`, `05-Conclusion.tex`, `parameterized_table.tex`, `manuscript.bbl`), and independent checker report `notes/check-c-chk-2.md` (plus re-execution of `notes/check_c_chk_2.py`, and targeted primary-literature checks on `PCN202204.pdf` and `arXiv:2004.09220`).
- **Verdict:** **PASS** *(0 blocking mathematical defects; 4 minor non-blocking editorial/citation defects flagged in §4 — recommended for cleanup before Gate 5 push)*

---

## 1. Primary-Source Statement Fidelity — **VERIFIED** (1 minor macro-letter mismatch)

Checked directly against Celina M. H. de Figueiredo, Alexsander A. de Melo, Diana Sasaki, and Ana Silva, *"Revising Johnson's table for the 21st century"*, `arXiv:2104.14395v1` (2021) / *Discrete Applied Mathematics* 323 (2022), 184–200, `doi:10.1016/j.dam.2021.05.021`:

- **`05-Conclusion.tex` L11:**
  > `In particular, we highlight that, even though the closely related problem \problemName{Connected Dominating Set} is known to be $\FPT$ for \className{Claw-Free} graphs~\cite{Hermelin2019}, it is open whether \problemName{$\param$-Steiner Tree} is also $\FPT$ for \className{Line} and \className{Claw-Free} graphs.`
- **`preamble.tex` L157:** `\newcommand{\param}{\ensuremath{\kappa}}`. Thus the source writes **$\kappa$-Steiner Tree**, whereas `PROOF.md` L7, L10 and `TARGET.md` L13, L15 write `$p$-Steiner Tree` (editorial note `M3` below; zero semantic drift).
- **`02-Parameterized.tex` L180–188 & `04-Steiner.tex` L47–51:** Unweighted finite simple undirected graph $G$, terminal set $X \subseteq V(G)$, parameter $\kappa$ = maximum allowed number of Steiner vertices $|S| \le \kappa$ with $S \subseteq V(G) \setminus X$ and $G[S \cup X]$ connected (the formal box in `04-Steiner.tex` L49 restricts to connected $G$, nonempty $X$, and $k \ge 1$; `PROOF.md` L9–11 handles arbitrary finite simple $G$, arbitrary $X \subseteq V$, and all $k \ge 0$, strictly subsuming it).
- **`parameterized_table.tex` L27, L93, L95** (and confirmed unchanged in the March 2022 *Parameterized Complexity News* Table 1, `PCN202204.pdf` p. 7): both `Edge (or Line)` and `Claw-Free` are listed as `XP [T]` under `κ-StTree`.
- **`01-Introduction.tex` L32:** Confirms `Claw-Free` means no induced $K_{1,3}$. `PROOF.md` L15's pigeonhole proof that every line graph $L(H)$ (even of a loopless multigraph $H$) is claw-free is exact (including when candidate edges are parallel to $e_0$, since both endpoints lie in $\{u, v\}$).
- **Scope (`CHARTER.md` L15):** Completely settles the exact full open problem (`Line` and `Claw-Free`), plus all fixed-$d$ ($d \ge 3$) $K_{1,d}$-free graphs.

---

## 2. Line-by-Line Mathematical Audit — **PASS**

1. **Lemma 1 (Terminal-Component Bound $c \le (d - 2)|S| + 1$ & Tightness, `PROOF.md` L41–61):** **Airtight.**
   - $f(S')$ counts connected components of $G[X \cup S']$ intersecting $X$. With $X \neq \emptyset$ and $G[X \cup S]$ connected, $f(S) = 1$ and $f(\emptyset) = c$.
   - For $s \in S' \subseteq S \subseteq V \setminus X$, $(X \cup S') \setminus \{s\} = X \cup (S' \setminus \{s\})$. Removing $s$ splits its component $C_0$ into $r \ge 0$ components $D_1, \dots, D_r$ while leaving all other components untouched.
   - Case $r = 0$ (possible even when $G[X \cup S]$ is connected, since earlier deletions may isolate $s$): $C_0 = \{s\}$ misses $X$, so $f(S' \setminus \{s\}) = f(S') \le f(S') + d - 2$ since $d \ge 3$.
   - Case $r \ge 1$: connectivity of $C_0$ gives a neighbor $u_i \in V(D_i)$ of $s$ for each $i$; distinctness of $D_i$ and inducedness of $G[X \cup S']$ make $\{u_1, \dots, u_r\}$ an independent set in $G$, so $G[\{s, u_1, \dots, u_r\}] \cong K_{1,r}$ (in simple $G$); $K_{1,d}$-freeness forces $r \le d - 1$. If $0$ of $D_1, \dots, D_r$ meet $X$, $f$ is unchanged; if $r' \in [1, r]$ meet $X$, $C_0$ met $X$, so $f(S' \setminus \{s\}) = f(S') - 1 + r' \le f(S') + d - 2$.
   - Telescoping over $S$ (including $|S| = 0$) gives $c \le 1 + (d - 2)|S|$.
   - **Tightness:** For $k = 0$, $G = (\{x\}, \emptyset)$ gives $c = 1$. For $k \ge 1, d \ge 3$, chaining $k$ copies of $K_{1, d-1}$ (each having $d - 1 \ge 2$ leaves) by identifying two *distinct* leaves of each interior copy with neighbors gives a simple tree with $k(d - 1) - (k - 1) = (d - 2)k + 1$ pairwise non-adjacent vertices in $X$, $k$ centers in $S$, and $\Delta(G) \le \max(d - 1, 2, 1) = d - 1$ (hence $K_{1,d}$-free). (Minor wording nit on L61 noted in §4.)

2. **Lemma 2 (Component-Contraction Reduction, `PROOF.md` L65–77):** **Airtight.**
   - Since $X \neq \emptyset$, $c \ge 1$. $G'$ is simple ($T \cap R = \emptyset$, $T$ independent, $E'$ is a set). $n' = c + |R| \le n$ and $m' \le m$ (distinct $\{t_i, v\}$ map to pairwise disjoint nonempty subsets of $E(G)$, disjoint from $E(G[R])$).
   - Deterministic $O(n + m)$ construction: BFS on $G[X]$, relabeling $K_i \mapsto t_i$, and deterministic deduplication (e.g., per-vertex timestamp array on $R$ or two-pass counting sort).
   - ($\Rightarrow$) and ($\Leftarrow$) both checked, including $q = 0$ (two vertices in the same $K_i$, or equal vertices in $S$) and boundary liftings when $x \in X$ or $y \in X$; independence of $T$ rules out $T$-$T$ edges. Note Lemma 3 does not require $G'$ to stay $K_{1,d}$-free.

3. **Lemma 3 (Vertex-Weighted Dreyfus–Wagner DP, `PROOF.md` L81–143):** **Mathematically airtight** *(with inline draft self-correction noted in `M1`)*.
   - Setup ($c \ge 2$, $w(t_i) = 0$, $w(v) = 1$, $\mathrm{dist}_V(v, v) = w(v)$, $+\infty$ convention) is well-defined; note both index sets in $B[M, v]$ (since $|M| \ge 2 \implies \{\min(M)\}$ valid) and $D[M, v]$ ($|V'| \ge 2$) are nonempty, and symmetry justifies $\min(M) \in M'$.
   - Reduction to $D[\{0, \dots, c - 1\}, t_0] \le k$ (L100): exact (including $+\infty$ when no feasible $S$ exists, and routing through weight-$0$ terminals in $T \setminus M_T$ is permitted and exact).
   - Base case $|M| = 1$ (L104–105) and Soundness (L109–114): exact by $w \ge 0$ and vertex-set inclusion-exclusion (note the singleton $u = t_i$ case gives $0$).
   - Completeness (L116–135): verified the trimmed optimal tree $T^*$ (spanning tree of optimal connected $H$ with leaves outside $M_T \cup \{v\}$ pruned iteratively; terminates with $|V(T^*)| \ge |M_T| \ge 2$ and every leaf in $M_T \cup \{v\}$) and the **corrected** sub-claim (L125–127) for any tree $T_0 \subseteq G'$ containing $M_T \cup \{u\}$ with $|M| \ge 2$ and every leaf of $T_0$ other than possibly $u$ in $M_T$:
     - If $u = t_j \in M_T$: $M' = \{j\}$ splits $M$ nontrivially; $(\{u\}, \emptyset)$ witnesses $\mathrm{OPT}(\{j\}, u) = 0$ and $T_0$ witnesses $\mathrm{OPT}(M \setminus \{j\}, u) \le w(V(T_0))$, giving $B[M, u] \le w(V(T_0))$ (holds identically for $T_0$, though L121 still prints $T^*$).
     - If $u \notin M_T$ and $\deg_{T_0}(u) \ge 2$: every component $C$ of $T_0 - u$ is a nonempty tree with a unique neighbor $x$ of $u$, so $C$ contains a vertex of degree $1$ in $T_0$ (either $x$ if $|V(C)| = 1$, or a leaf of $C$ distinct from $x$ if $|V(C)| \ge 2$), distinct from $u$ and hence in $M_T$. Thus $C_1$ and $C_2$ induce a nontrivial bipartition $(M', M \setminus M')$ of $M$; $T_1 = T_0[V(C_1) \cup \{u\}]$ and $T_2 = T_0[V(C_2) \cup \{u\}]$ are both connected, cover $M'_T \cup \{u\}$ and $(M \setminus M')_T \cup \{u\}$, and satisfy $V(T_1) \cap V(T_2) = \{u\}$, giving $B[M, u] \le w(V(T_0))$.
     - **Case 1** ($v \in M_T$ or $\deg_{T^*}(v) \ge 2$): $(T_0, u) = (T^*, v)$ satisfies the hypothesis; taking $u = v$ in $D[M, v]$ uses $\mathrm{dist}_V(v, v) = w(v)$.
     - **Case 2** ($v \notin M_T$ and $\deg_{T^*}(v) = 1$, including when $v \in T \setminus M_T$): walking from $p_0 = v$ across degree-$2$ vertices outside $M_T$ terminates at $q \ge 1$ with $u = p_q$ having $u \in M_T$ or $\deg_{T^*}(u) \ge 3$ (a leaf $p_q \neq v$ must be in $M_T$). Iteratively deleting leaves $p_0, \dots, p_{q-1}$ gives a tree $T_0$ containing $M_T \cup \{u\}$ with $|V(T_0)| \ge 2$; every leaf $z \neq u$ of $T_0$ is a leaf of $T^*$ distinct from $v$ (hence in $M_T$), and if $\deg_{T_0}(u) = 1$ then $\deg_{T^*}(u) = 2$ (hence $u \in M_T$). Thus every leaf of $T_0$ lies in $M_T$, and either $u \in M_T$ or $\deg_{T_0}(u) \ge 2$. Sub-claim + path $P$ with $V(T_0) \cap V(P) = \{u\}$ yields $D[M, v] \le w(V(T^*))$.
   - **Backtracking & runtime (L137–143):** Backtracking forms a binary tree on $M$ with $c$ leaves ($c - 1$ calls to $B$, $2c - 1$ calls to $D$, each tracing a shortest path of $\le n'$ vertices), taking $O(c n') \subseteq O(n^2)$ time; subadditivity matches soundness and forces $w(V(H)) = D[\{0, \dots, c - 1\}, t_0]$. `0-1` BFS (replacing each edge $\{x, y\}$ by directed arcs of weights $w(y), w(x) \in \{0, 1\}$, initializing $d[u] = w(u)$, and popping each vertex at most once) computes $\mathrm{dist}_V$ in $O(n'(n' + m'))$ time. $\sum_{s=2}^c \binom{c}{s}(2^s - 2) = 3^c - 2^{c+1} + 1 < 3^c$, yielding $O(n'(n' + m') + 3^c n' + 2^c (n')^2)$ (standard word-RAM convention noted in §4).

4. **Proof of Theorems 1 & 2 (`PROOF.md` L147–158):** **Airtight.**
   - $|X| \le 1$ and $c = 1$ return `YES` ($S = \emptyset$); $k = 0$ with $c \ge 2$ fails $c \le 1$ in Step 4 and returns `NO`; Step 5 has $2 \le c \le (d - 2)k + 1$ (so $k \ge 1$ and $c \ge 2$, matching Lemmas 2–3). Even for binary $k \gg n$, $c \le n$ guarantees no blowup beyond $O(\log k)$ comparison overhead and the $O^*(3^{(d-2)k})$ bound (for fixed $d \ge 3$). Theorem 1 follows immediately at $d = 3$.

---

## 3. Independent Mechanical Check & Targeted Literature Notes

- **Re-ran `c-chk-2`'s independent verifier** (`.venv/bin/python -B -W error -u targets/fmss-2104.14395-steiner-clawfree/notes/check_c_chk_2.py`, exit `0`, `0` warnings; `0 float`, `0 ast.Div`): all 7 suites passed (`tightness_and_sharpness: 29`, `exhaustive_small_graphs (n=1..5): 12979`, `handcrafted_edge_cases: 30`, `random_line_graphs: 368 decision / 154 root-graph equiv`, `random_k1d_graphs: 981`, `random_general_dp_tables: 1870`, `combinatorial_identity: 19`). Author `verify.py` was not inspected during this blind audit.
- **Close-technique near miss identified (not a resolution, flag for Gate 3):** Bhore, Carmi, Kolay, and Zehavi, *"Parameterized Study of Steiner Tree on Unit Disk Graphs"* (SWAT 2020, `LIPIcs.SWAT.2020.13`, `arXiv:2004.09220v1`, §5 `UDG-FPT.tex`; journal *Algorithmica* 2023) uses the same high-level template (contract components of $G[X]$, bound component count in terms of $k$, run Dreyfus–Wagner), but proves the bound strictly for unit disk graphs / clique-grid graphs via bounded-grid-cell clique partitions — it does **not** cover `Line`, `Claw-Free`, or general $K_{1,d}$-free graphs (which are not clique-grid graphs). Gate 3 should additionally verify:
  1. the published *DAM* 2022 text (`j.dam.2021.05.021.pdf`) §5 confirms the open question is unchanged from `arXiv:2104.14395v1`;
  2. all `15` Semantic Scholar citers (and OpenAlex citers) of `doi:10.1016/j.dam.2021.05.021`, notably de Melo's PhD thesis (`https://pesc.coppe.ufrj.br/uploadfile/publicacao/3057.pdf`, Portuguese/English);
  3. the *Algorithmica* 2023 version and citers of Bhore–Carmi–Kolay–Zehavi, plus any literature on `Steiner Tree` parameterized by number of Steiner vertices on graphs of bounded neighborhood independence / $K_{1,r}$-free / claw-free / line graphs.

---

## 4. Minor Non-Blocking Editorial & Citation Defects (Recommended Cleanup Before Gate 5 Push)

1. **`M1` — Draft scratchpad prose & initially misstated sub-claim (`PROOF.md` L119–125):** L119 states the sub-claim for $T^*$ without excluding the leaf $v$ (literally false if $u \notin M_T$ lies on a pendant path to $v$), and L123–124 retain raw thinking-out-loud prose (*"Wait — could one of $C_1, C_2$ contain $v$..."* / *"Check!..."*) before restricting cleanly to $T_0$ on L125 (while L121 still prints $T^*$ and L124 prints $T'$). Recommend restating the sub-claim directly for a tree $T_0 \subseteq G'$ containing $M_T \cup \{u\}$ whose leaves other than possibly $u$ all lie in $M_T$, and deleting the draft lines L123–124.
2. **`M2` — Wrong bibliographic reference for Hermelin et al. 2019 (`PROOF.md` L33; `TARGET.md` L25):** Cites `*Algorithmica* 81(10):3849–3889 (2019)`. That venue/volume/pages are incorrect; per `manuscript.bbl` L345–347, the paper (*"Domination when the stars are out"*) appeared in ***ACM Transactions on Algorithms*** **15(2), Article 25, pp. 1–90 (2019)**. Also note the `W[2]`-hardness of `Dominating Set` and `Connected Dominating Set` on $K_{1,d}$-free graphs ($d \ge 4$) was already shown by Cygan–Philip–Pilipczuk–Pilipczuk–Wojtaszczyk (*TCS* 2011, `arXiv:1011.6239`), and the "if and only if $d \le 3$" contrast is conditional on $\mathsf{FPT} \neq \mathsf{W}[2]$. (Parenthetical remark only; not used in any proof.)
3. **`M3` — Macro-letter mismatch in source quote (`PROOF.md` L7, L10; `TARGET.md` L13, L15):** Replace `$p$-Steiner Tree` with `$\kappa$-Steiner Tree` (since `\param` expands to `\kappa` in `preamble.tex` L157).
4. **`M4` — Slight inaccuracy in non-load-bearing Line-Graph Remark (`PROOF.md` L35):** An arbitrary $S \subseteq E(H) \setminus X$ can connect all $c$ components of $(V(X), X)$ in $H'$ while also containing a disjoint edge in $H - V(X)$, leaving $L(H)[X \cup S]$ disconnected. The equivalence holds for *existence* of $|S| \le k$ (or minimum-size $S$, corresponding to an edge Steiner tree in $H'$ with at most $k$ edges, plus assuming polynomial-time root-graph reconstruction and $X \neq \emptyset$). (Explicitly unused in Theorems 1–2.)
5. **Tiny nits:** (a) L61: clarify "identify one *previously unidentified* leaf of copy $i$ with a leaf of copy $i + 1$" (valid since $d - 1 \ge 2$); (b) L13 & Step 1 for $X = \emptyset, k = 0$: relies on the convention that the empty graph is connected / a null tree (outside `04-Steiner.tex` L49's $X \neq \emptyset, k \ge 1$ box); (c) L139–143: the explicit $O(3^c n' + 2^c (n')^2)$ bound assumes $n \ge 1$ and the standard RAM model with word size $\ge c + \lceil \log_2 n' \rceil$ (strict $O(\log n)$-bit RAM adds at most a $\mathrm{poly}(c) \le \mathrm{poly}(n)$ factor, still inside $O^*(3^{(d-2)k})$).

---

## 5. Recommendation

**PASS** (label: *"written proof, internally audited"*, once Gate 3 clears). Handing off to `@c-wch-2` (distinct from Gate 2 watcher `@c-wch-1`) for the Gate 3 novelty check within 1 hour, then `@coordinator` for Gate 5 (and decision on applying the quick editorial cleanups `M1`–`M4` before committing/pushing; note also in `RESULTS.md` that this result is not peer-reviewed or Lean-formalized, and acknowledge the closely related component-contraction + Dreyfus–Wagner template of Bhore et al. 2020/2023 on unit disk / clique-grid graphs).
