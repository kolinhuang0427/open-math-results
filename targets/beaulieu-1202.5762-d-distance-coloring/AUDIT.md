# Blind Adversarial Audit: `beaulieu-1202.5762-d-distance-coloring`

- **Auditor:** `audit-3` (Pro)
- **Date (UTC):** `2026-12-04T19:28:00Z` (Pass 2 re-audit; Pass 1 was `FAIL` at `19:26Z`)
- **Verdict:** **PASS**
- **Files audited (blind, without reading `notes/*`):**
  - `targets/beaulieu-1202.5762-d-distance-coloring/TARGET.md`
  - `targets/beaulieu-1202.5762-d-distance-coloring/PROOF.md`
  - `targets/beaulieu-1202.5762-d-distance-coloring/verify.py`
- **Primary source independently verified:**
  - `tools/.arxiv_cache/eprint/1202.5762/ArticleFinal.tex` (Definition 1 lines 67–69; Prop. 1 lines 113–138; Section 5 lines 496–588 including Def. 5, Prop. 12, Cor. 13; Conclusions line 688)

---

## 1. Primary-Source Definition Fidelity — PASS

- **Pre-colored positions vs. empty starting graphs:** Verified against `ArticleFinal.tex` (`arXiv:1202.5762v1`).
  - **Definition 1 (`lines 67–69`)** defines an impartial coloring ruleset state as $(G, k, c)$ where $c : V \to \{1, \dots, k\} \cup \{\text{`uncolored'}\}$ is a valid partial coloring.
  - Throughout `ArticleFinal.tex`, path/cycle theorems on empty boards explicitly specify *"starting positions"* (Prop. 2, Prop. 3, Cor. 4–5, Prop. 6, Cor. 8, Thm. 10–11), whereas **every** complexity result — `Proper k-coloring` (Prop. 1), `Oriented k-coloring` (Cor. 9), `2-Distance 2-coloring` (Prop. 12), and `2-Distance k-coloring` (Cor. 13) — is stated for general game *positions* and explicitly uses pre-colored valid partial colorings $(G', c_0)$ (all reachable by legal play from the empty board since validity is hereditary).
  - **Conclusions (`line 688`)** states the open problem directly alongside the pre-colored $d = 2$ result (`"we show that four of these games are PSPACE-complete: ... d-Distance k-coloring for the case where d=2. ... The complexities of d-Distance k-coloring for d>2 and Weak k-coloring remain open."`).
  - `PROOF.md` line 10 accurately documents prior work (`arXiv:1605.06801v2`, 2019 / *Games of No Chance 6*, 2025, Prop. 5.1 / Prop. 4 covering only $k = 1$ via a play-for-play reduction, leaving multi-color $d > 2, k \ge 2$ open) and explicitly notes that hardness restricted to completely uncolored starting graphs $(G', \emptyset)$ for $d \ge 2, k \ge 2$ remains open.

## 2. Adversarial Proof Verification — PASS

1. **Membership in $\mathbf{PSPACE}$ and $\mathbf{FPSPACE}$ (§2):**
   - Decision ($\mathcal{N}$ vs. $\mathcal{P}$): play length $\le |V_H|$, position size $O(|V_H|\log(k+1))$, polynomial-time depth-$d$ BFS move check, `APTIME = PSPACE`.
   - Grundy value computation ($\mathbf{FPSPACE}$): branching factor $B \le k|V_H| \implies \mathcal{G} \le B$; recursive DFS of depth $\le |V_H|$ with a $(B+1)$-bit seen-nimber vector per stack frame uses $O(k|V_H|^2 + |V_H|^2\log(k+1))$ bits, which is polynomial space for fixed or unary $k$. Together with $\mathcal{G} > 0$ deciding $\mathcal{N}$-positions and $\mathbf{FP}^{\mathbf{PSPACE}} = \mathbf{FPSPACE}$, this establishes $\mathbf{FPSPACE}$-completeness / $\mathbf{PSPACE}$-completeness under Cook–Turing reductions.
   - Boundary case $d = 1$: `arXiv:1202.5762v1` Prop. 1's $k|V|$-vertex gadget reduction is verified directly against `ArticleFinal.tex` lines 121–135 to be polynomial-time in unary $k$ and game-graph isomorphic (nimber-preserving).
2. **Reduction & Size (§3):** For $d \ge 2, k \ge 1$, $|V'| = |V| + |E|(d-1)(d+1)$ ($k = 1$) and $|V'| = k|V| + |E|(d-1)(d+k-1)$ ($k \ge 2$), polynomial in $|V| + |E| + d + k$ (fixed or unary $d, k$). Simple graph guaranteed for all simple $G$, including $d = 2$ ($d - 2 = 0$ stem vertices), isolated vertices, disconnected graphs, and empty graphs.
3. **Lemma 1 (Exact Distance Metric):** $T_{e,j}$ attaches at cut-vertex $p_{e,j}$ and $z_{u,c}$ is a leaf at $u$, so $\operatorname{dist}_{G'}(u, w) = d \cdot \operatorname{dist}_G(u, w)$ for all $u \ne w \in V$ (including $\infty$ across components), giving $\operatorname{dist}_{G'}(u, w) \le d \iff \{u, w\} \in E$.
4. **Lemma 2 (Pre-coloring Validity):** Checked every same-color pair:
   - Color 1: $\operatorname{dist}(q_{e,j,1}, q_{e',j',1}) = 2d + \operatorname{dist}(p_{e,j}, p_{e',j'}) \ge 2d + 1 > d$.
   - Color 2 ($k \ge 2$): $\operatorname{dist}(z_{u,2}, z_{w,2}) \ge d + 2 > d$; $\operatorname{dist}(z_{u,2}, b_{e,j,2}) \ge 1 + 1 + (d - 1) = d + 1 > d$; $\operatorname{dist}(b_{e,j,2}, b_{e',j',2}) \ge 2(d - 1) + 1 = 2d - 1 > d$ (strictly $> d$ for all $d \ge 2$).
   - Color $c \ge 3$: pairwise distances $\ge d + 2, d + 2, 2d + 1 > d$.
5. **Lemma 3 & Game-Graph Isomorphism:** Every uncolored gadget vertex ($p_{e,j}$ and $x_{e,j,i}$) is within distance $\le d$ of pre-colored $q_{e,j,1}$ (1), $b_{e,j,2}$ (2), and $b_{e,j,c}$ ($c \ge 3$) inside $T_{e,j}$, hence permanently unplayable. Every $u \in V$ (including isolated vertices) is blocked from colors $\{2, \dots, k\}$ by $z_{u,c}$ (distance $1 \le d$) and free for color $1$ since $\operatorname{dist}(u, q_{e,j,1}) = \operatorname{dist}(u, p_{e,j}) + d \ge d + 1 > d$. Thus reachable positions and transitions are in exact isomorphism with `Node-Kayles` on $G$, preserving both $\mathcal{N}/\mathcal{P}$ outcome and Sprague–Grundy nimber.

## 3. Pass 2 Resolution of Pass 1 Gaps & Verification Script — PASS

All three Pass 1 gaps were verified fixed:
1. **`verify.py` disconnected-graph bug fixed:** Every distance predicate now guards against `-1` via `0 <= dist[x][y] <= d` (lines 153, 159, 163, 172, 190, 204, 211); dead loop removed and replaced with explicit `assert set(playable) == set(range(n))` (line 194); disconnected & boundary test graphs (`empty_0`, `K1`, `K2+K1`, `K2+K2`, `K3+K1`, `P3+K2`) added. Executed `.venv/bin/python targets/beaulieu-1202.5762-d-distance-coloring/verify.py`: exited `0`, verified **204/204** instances ($d \in \{2,3,4,5\}, k \in \{1,2,3\}$) + size formula up to $d = 10, k = 5$ + built-in AST zero-float/zero-truediv check (`ALL CHECKS PASSED`). Independently confirmed via scratch unpruned game-tree solver over all vertices of $G'$.
2. **`PROOF.md` §2 Grundy upper bound & $d = 1$ note added:** Explicit $O(k|V_H|^2 + |V_H|^2\log(k+1))$-bit $\mathbf{FPSPACE}$ DFS/mex proof added (line 28) plus $d = 1$ unary-$k$/isomorphism note (line 30).
3. **`PROOF.md` line 10 prior-work wording & uncolored-board scope fixed:** Accurately cites `arXiv:1605.06801v2` (2019) / *Games of No Chance 6* (2025) Prop. 5.1 / Prop. 4 (play-for-play for $k = 1$) and explicitly notes uncolored starting graphs $(G', \emptyset)$ ($d \ge 2, k \ge 2$) remain open. *(Cosmetic note: `TARGET.md` L42 still cites `132 instances` rather than the updated `204`; non-blocking.)*
