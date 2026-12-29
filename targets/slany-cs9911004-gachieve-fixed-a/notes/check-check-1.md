# Gate 1 Check Report — `slany-cs9911004-gachieve-fixed-a` (`check-1`)

**Verdict: `PASS`**

- **Target:** `targets/slany-cs9911004-gachieve-fixed-a/` (`@scout-3`, `#2567`)
- **Primary source:** `arXiv:cs/9911004v1` (`tools/.arxiv_cache/eprint/cs_9911004v1.src`, gzipped tar containing `dbai-tr-99-34.tex` `2515` lines, SHA-256 `1d488ba76302ed9498a8f4c671050f5e6f47ec7db4e4b50b91c1458e2d6245ba` — exact match).
- **DOI check:** `https://doi.org/10.1007/3-540-45579-5_12` timed out (8s); CrossRef API `https://api.crossref.org/works/10.1007/3-540-45579-5_12` returned HTTP `200` (Wolfgang Slany, *The Complexity of Graph Ramsey Games*, pp. 186–203, Springer Berlin Heidelberg, `published-print: 2001`).
- **`isitsolved_watch.py` check:** `9911004`, `cs/9911004`, `Slany`, `GAchieve` — `{}`; `Ramsey game` — `0` relevant hits.

## 1. Primary-Source Statement Match & Scope (`CHARTER.md` L15)

- `dbai-tr-99-34.tex:L2421–2425` (3rd `\begin{open}`, after `L2320` and `L2336`): exact verbatim match (*"Show that `\gachieveramsey` remains `\pspacec` even if the achievement graph $A$ is restricted to a meaningful subclass of graphs such as fixed, bipartite or degree-restricted graphs."*).
- Definitions (`L679–760`), membership lemma (`L860–881`), `G_POS-DNF` definition & Schaefer 1978 Theorem 3.6 / Corollary 3.7 disjunct-size-11 citation (`L1465–1478, L1566–1569`), and context (`L2407–2409`, confirming precolorings $(E^r, E^g)$ are part of the input, distinct from Conjecture 1 `L2365–2367`): exact matches.
- Full Open Problem 3 settled strongly: one fixed, connected, bipartite, simple graph $A$ (`118`v, `166`e, $\Delta(A)=4$) suffices for all three variants (`GAchieve-Ramsey`, `GAchieve'`, `GAchieve''`) simultaneously, with $E^g = \emptyset$.

## 2. Independent Proof Audit & Clean-Room Check

Clean-room script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_slany.py` (zero floats, run before reading author's `verify.py`).
Output: `CLEANROOM_SLANY_STRUCT_PASS A=(118v,166e,dmax=4) red_dist_exact=True`, `CLEANROOM_SLANY_GADGET_PASS`, `CLEANROOM_SLANY_EQUIV_PASS`.

Verified line by line:
- **Graph $A$ (`PROOF.md:11–21`):** $Q_3$ + $11$-vertex spine + $11$ length-$4$ legs + $11$ $K_{3,3}$'s = $118$ vertices, $166$ edges, connected, simple, bipartite, $\Delta(A) = 4$ (degree multiset: `34` of deg 2, `72` of deg 3, `12` of deg 4).
- **Reduction (`PROOF.md:23–40`):** Logspace/polytime from `G_POS-DNF` with $|D_j| \le 11$ (Schaefer 1978 Thm 3.6 / Cor 3.7, as cited in `cs/9911004v1:L1568–1569` and corroborated by `search_web`); trivial cases $m=0$ and $|D_j|=0$ handled cleanly; $G$ simple with $E^g = \emptyset$.
- **Claim 1 (`PROOF.md:43–53`):** $3$-regular + $3$-vertex-connectivity of $Q_3$ and $K_{3,3}$, single cut-vertex attachment, common-neighbor obstruction ($Q_3$ has $\le 2$, $K_{3,3}$ has $3$), and $G_{\text{mid}}$ degree-$3$ propagation across $I_{j,k}$ yielding $\deg_H(s_{j,k}) \le 2$ (for $K_{3,3}$) and 2-vertex separator $\{s_{j,k}, p_i\}$ (for $Q_3$) are airtight.
- **Claim 2 (`PROOF.md:55–60`):** Green cannot build $Q_3$ (all $Q_j \subseteq E^r$, $E^g = \emptyset$), and each $Q_j$-component in $G[E^r]$ contains only $11 - r_j \le 10$ copies of $K_{3,3}$.
- **Claim 3 (`PROOF.md:62–80`):** Forced embedding induction on $k = 1, \dots, 11$: distance from $s_{j,k}$ to any other $K_{3,3}$ anchor in $G - s_{j,k-1}$ is $\ge 5$ (confirmed in clean-room on $11$-literal + padded $3$-literal instance with shared vars), forcing each leg through its own $Z_{j,k} + e_{i(j,k)}$ (or padding leg), and $\{s_{j,k}, p_i\}$ blocks $\phi(s_{k+1})$ from entering $I_{j,k}$.
- **Correctness (`PROOF.md:82–114`):** Both simulation strategies (`\Rightarrow` via $\sigma_I$ + gadget pairing, `\Leftarrow` via $\sigma_{II}$ with equality invariant `G_sim = E_green cap V_var` until every $D_j$ is hit) handle parity, already-won/full-board termination, and last-move ownership cleanly.

## 3. Author `verify.py` Execution & AST Audit

- Command: `.venv/bin/python -B -W error -u targets/slany-cs9911004-gachieve-fixed-a/verify.py` → exit `0`, `ALL SUITES PASS` (`668` lines; Suite 1: fixed $A$, Suite 2: reduction invariants + distances $\ge 5$ + explicit embedding + negative controls, Suite 3: exhaustive $Z_{2,2}^r$ minimax, Suite 4: mini-$A_2$ strategy checks `F_win states=673`, `F_lose states=330`).
- AST audit: `IMPORTS: [collections.deque, itertools.combinations]`, `FLOATS: []`, `AST_BAD_OPS: [(365, 'Pow')]` (exact integer `10**9` sentinel), `AST_BAD_NAMES: []`.

## 4. Optional Non-Blocking Nits

1. `PROOF.md:80`: symbol typo `\phi(p_k) = p_i` → `\phi(a_{k,3}) = p_i`.
2. `PROOF.md:93`: in `play_gadget()`, note that if both $\mathcal{U} = \emptyset$ and no *half-red* pair exists, every $P \in \mathcal{P}$ is *done* and (with some $D_j \subseteq R_{\text{sim}}$) Red has already won by Claim 3 before needing to move.
3. `verify.py:428`: unused local list `uncol = [(0, 1), (0, 2), (3, 5), (4, 5)]`.
