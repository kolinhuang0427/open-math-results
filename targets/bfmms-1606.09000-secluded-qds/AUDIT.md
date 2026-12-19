# Blind Audit: `targets/bfmms-1606.09000-secluded-qds`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; independently verified by exact zero-float pure-Boolean CaDiCaL SAT computation)

## 1. Primary Source Verification (`arXiv:1606.09000v5`, `secluded-arxiv-final-clean.tex`)

Checked directly against the arXiv TeX source `1606.09000v5` (René van Bevern, Till Fluschnik, George B. Mertzios, Hendrik Molter, Manuel Sorge, and Ondřej Suchý, *"The parameterized complexity of finding secluded solutions to some classical optimization problems on graphs"*, *IPEC 2016* / *Discrete Optimization* **30**:20–40, 2018, `doi:10.1016/j.disopt.2018.05.002`):
- **Definitions (`secluded-arxiv-final-clean.tex` L521 & L1149–1151):** $N^d_G[S] = \{v : d_G(v, S) \le d\}$, open neighborhood $N^d_G(S) = N^d_G[S] \setminus S$; `Small p-Secluded q-Dominating Set` asks for $S \subseteq V$ with $V = N^q_G[S]$, $|S| \le k$, and $|N^p_G(S)| \le \ell$. Exact match with `PROOF.md`.
- **Open problem (Table 1 L317 literal `?` & `sec:summary` L2349):** Verbatim match: *"In the case of $q$-Dominating Set, we leave as an open question the parameterized complexity of Small $p$-Secluded $q$-Dominating Set, with $2p > q$, when parameterized by $\ell$."*
- **Scope exclusions:** Honestly excludes exact $\mathsf{W}[1]$-completeness vs. $\mathsf{W}[2]$-hardness, $\mathsf{XP}$ membership for parameter $\ell$, and other `?` cells in Table 1 (`Secluded F-free Vertex Deletion`, `Secluded FVS` by $k$).

## 2. Line-by-Line Proof Audit

- **Construction (§2, L21–38):**
  - Parameterized reduction from `r-Clique` ($r \ge 2$; trivial NO-instance $(K_2, 0, 0)$ if $|U| < r$ or $|E_H| < \binom{r}{2}$).
  - $\ell = r + (p - 1)\binom{r}{2}$, $M = \ell + 1$, anchor chain $C = A_0 \sqcup \dots \sqcup A_{q+1}$ (cliques of size $\ell + 1$, consecutive complete joins), independent vertex layer $U$ joined completely to $A_0$, edge gadgets $(P_e, Z_e)$ with $|P_e| = p - 1$ ($P_e = \emptyset$ when $p = 1$) and $|Z_e| = M$, size budget $k = |V| - M\binom{r}{2} - \ell > 0$.
  - Simple, connected (even if $H$ is disconnected), $|V| = (q + 2)(\ell + 1) + |U| + (p - 1 + M)|E_H| = O(r^2 |E_H| + |U|)$, polynomial-time, $\ell$ depends solely on $r$ and constant $p$. Exact.
- **Completeness (§3, L42–60):**
  - From an $r$-clique $X \subseteq U$, setting $D = X \cup \bigcup_{e \in E(X)} (P_e \cup Z_e)$ and $S = V \setminus D$ gives $|S| = k$.
  - Every vertex of $X$ is at distance $1 \le p$ from $A_0 \subseteq S$; every $z_{e, j} \in P_e$ ($e \in E(X)$) is at distance $\le j \le p$ from $A_0 \subseteq S$; every $z \in Z_e$ ($e \in E(X)$) must exit $Z_e \cup P_e$ via $\{u, w\} \subseteq X$ (disjoint from $S$), hence has distance $\ge p + 1$ from $S$ (so $Z_e \cap N^p_G(S) = \emptyset$) and distance $p + 1 \le q$ to $A_0 \subseteq S$.
  - Thus $N^p_G(S) = X \cup \bigcup_{e \in E(X)} P_e$ has size $\ell$ and $V = N^q_G[S]$. Airtight.
- **Soundness (§4, L63–98):**
  - *Claim 1 (Anchor property, L67–75):* $d_G(A_{q+1}, V \setminus C) \ge q + 2 > q$ forces $C \cap S \neq \emptyset$. Minimality of $j$ with $A_j \cap S \neq \emptyset$ forces $A_0 \cap S \neq \emptyset$ (otherwise $A_0$ or $A_{j-1}$ of size $\ell + 1$ lies in $N^p_G(S)$, contradiction), and stepping forward forces $A_j \cap S \neq \emptyset$ for all $j = 0..q+1$, hence $C \setminus S \subseteq N^1_G(S) \subseteq N^p_G(S)$. Airtight.
  - *Claim 2 (Escaping edge cliques, L77–91):* Every $v \in V \setminus S$ in $C, U,$ or $P_e$ lies in $N^p_G(S)$ (using $A_0 \cap S \neq \emptyset$). For $e \notin E'$, either $Z_e \cap S \neq \emptyset$ (so $Z_e \setminus S \subseteq N^1_G(S)$) or $Z_e \cap S = \emptyset$ and $(\{u, w\} \cup P_e) \cap S \neq \emptyset$ (so all of $Z_e$ is within distance $p$ of $S$, forcing $|N^p_G(S)| \ge M = \ell + 1 > \ell$, contradiction). Hence $V \setminus (S \cup N^p_G(S)) \subseteq \bigcup_{e \in E'} Z_e$, and $M |E'| \ge |V| - k - \ell = M \binom{r}{2} \implies |E'| \ge \binom{r}{2}$. Airtight.
  - *Clique extraction & $\mathsf{ETH}$ (L93–97):* $X = U \setminus S$ satisfies $E' \subseteq E(H[X])$ and $X \sqcup \bigsqcup_{e \in E'} P_e \subseteq N^p_G(S)$, so $|X| + (p - 1)|E'| \le r + (p - 1)\binom{r}{2}$, giving $|X| \le r$. Since $H$ is simple, $\binom{|X|}{2} \ge |E'| \ge \binom{r}{2}$ with $r \ge 2$ forces $|X| \ge r$, so $|X| = r, |E'| = \binom{r}{2}$ ($r$-clique!). With $\ell = \Theta(r^2)$ ($p \ge 2$) and $\ell = r$ ($p = 1$), $\mathsf{ETH}$ bounds $f(\ell)|V|^{o(\sqrt{\ell})}$ ($p \ge 2$) and $f(\ell)|V|^{o(\ell)}$ ($p = 1$) follow immediately. Airtight.

## 3. Independent Zero-Float & CaDiCaL SAT Verification

Written and executed from scratch (pure `int` + pure-Boolean CaDiCaL SAT via `pysat` totalizer cardinality encoding directly from raw shortest-path distances, zero reduction or symmetry assumptions, BEFORE inspecting `verify.py`):
1. **14 YES/NO instances across $(p, q) \in \{(2, 3), (3, 4), (3, 5), (1, 2)\}$ (up to $|V| = 122$, including disconnected $K_3 + K_1$, $C_4$, $C_5$, $K_4 - e$, $C_4 + \text{pendant}$):**
   - Verified simplicity, connectedness, exact $|V|$, completeness witness ($|S| = k, |N^p_G(S)| = \ell, N^q_G[S] = V$), exact CaDiCaL SAT/UNSAT equivalence with `r-Clique`, and soundness extraction ($X = U \setminus S$ is an $r$-clique on every SAT model).
2. **Target `verify.py` (inspected post-audit):** Pure `int` + OR-Tools CP-SAT, AST zero-float / zero-`ast.Div`; ran `.venv/bin/python -B -W error -u targets/bfmms-1606.09000-secluded-qds/verify.py` -> `ALL CHECKS PASSED` (32 CP-SAT instances + 4 large completeness/Claim 1 instances).
