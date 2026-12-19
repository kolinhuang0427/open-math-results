# Blind Audit Report: `gops-1605.00532-mincca-simple-tcw`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1605.00532v1` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1605.00532v1` (Didem Gözüpek, Sibel Özkan, Christophe Paul, Ignasi Sau, Mordechai Shalom, *WG 2016*, LNCS 9941:195–206, `DOI:10.1007/978-3-662-53536-3_17`):

1. **Exact Definitions (`preliminaries.tex` L23–30, L65–88; `W1Hardness-tcw.tex` L18–40):**
   - **Tree-cutwidth (`L23–30`):** Rooted tree $\mathcal{T}$ with near-partition $\mathcal{X} = \{X_t\}$, $\mathrm{adh}(t) = |\delta_H(Y_t)|$, torso $H_t$ contracts each child subtree $Y_{t_i}$ and $Y_0$, deletes degree-$1$ contracted vertices, suppresses degree-$2$ contracted vertices having $2$ distinct neighbors, $\mathrm{tor}(t) = |V(H_t)|$, $\mathrm{tcw}(H) = \min \max_t \{\mathrm{adh}(t), \mathrm{tor}(t)\}$.
   - **$\mathrm{MinCCA}$ (`L65–88`):** Undirected edge-colored graph $(H, X, \chi, r, \mathrm{cc})$ with symmetric $\mathrm{cc} : X^2 \to \mathbb{N}_0$, $\mathrm{cc}(x, x) = 0$; find a spanning tree $T$ rooted at $r$ minimizing $\mathrm{cc}(T, r) = \sum_{e \in E(T)} \mathrm{cc}(\chi(\mathrm{prev}_T(e)), \chi(e))$ (with $\mathrm{prev}_T(e) = e$ for edges incident to $r$). As in Theorem 2 (`W1Hardness-tcw.tex` L18), $|X| = |E(H)|$ and $\{0, 1\}$-valued costs without triangle inequality are the exact model.
2. **Exact Open Problem (`conclusion.tex` L3):**
   - *"On the other hand, we provided an FPT algorithm for a restricted version of tree-cutwidth, and we proved that the problem is W[1]-hard on multigraphs parameterized by tree-cutwidth. While we were not able to prove this W[1]-hardness result on graphs without multiple edges, we believe that it is indeed the case."*
3. **Exact Resolution & Scope Honesty:**
   - `PROOF.md` unconditionally proves $\mathrm{MinCCA}$ is $\mathsf{W}[1]$-hard on **simple** bipartite graphs of average degree $< 4$ with symmetric $\{0, 1\}$-valued changeover costs ($\mathrm{cc}(x, x) = 0$) parameterized by tree-cutwidth $\mathrm{tcw}(H) \le k + 1$ (improving over $\binom{k}{2} + 1$ in the multigraph proof and yielding an $\mathsf{ETH}$ lower bound ruling out $f(\mathrm{tcw}) \cdot |V(H)|^{o(\mathrm{tcw})}$-time algorithms).
   - `TARGET.md` honestly excludes the separate planar treewidth/treedepth question (`conclusion.tex` L1) and bounded-$|X|$ / triangle-inequality variants.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| Setup & §1 (`L24–53`) | Edge cases ($k=0$, empty $V_i$), graph $H = (S \sqcup W \sqcup Z, E)$, symmetric $\{0,1\}$ cost $\mathrm{cc}$, polynomial size & connectivity | **PASS.** $S = \{s_0, \dots, s_k\}$ ($r = s_0$), $w_{i,v}$ joined to $s_{i-1}, s_i$ via $\ell_{i,v}, r_{i,v}$, $z_{i,j,a,b}$ (for non-edges $(a,b) \in (V_i \times V_j) \setminus E(G)$) joined to $s_i, s_j$ via $f^{(1)}, f^{(2)}$. $\mathrm{cc}$ is symmetric, $\{0,1\}$-valued, $\mathrm{cc}(e, e) = 0$. $|V(H)| \le k+1+n+\binom{n}{2}$, $|E(H)| = 2(|W|+|Z|)$, connected since every $V_i \neq \emptyset$. |
| §2 Claim 1 (`L58–61`) | $H$ is simple, bipartite, average degree $< 4$ | **PASS.** Every edge joins $S$ to $W \cup Z$ (bipartite, loopless). Every $u \in W \cup Z$ has degree $2$ with $2$ distinct neighbors in $S$ ($s_{i-1} \neq s_i$ and $s_i \neq s_j$), and distinct $u \in W \cup Z$ share no incident edge (no parallel edges). $2|E(H)|/|V(H)| = 4(|W|+|Z|)/(k+1+|W|+|Z|) < 4$. |
| §2 Claim 2 (`L63–72`) | $\mathrm{tcw}(H) \le k + 1$ and $\mathsf{ETH}$ lower bound | **PASS.** Star decomposition rooted at $t_0$ ($X_{t_0} = S$) with leaves $t_u$ ($X_{t_u} = \{u\}$, $u \in W \cup Z$): at $t_0$, $\mathrm{adh}(t_0) = 0$ and every $y_u$ has degree $2$ with $2$ distinct neighbors in $S$, so every $y_u$ is suppressed, leaving $\mathrm{tor}(t_0) = |S| = k + 1$; at each leaf $t_u$, $\mathrm{adh}(t_u) = 2 \le k + 1$ and $\mathrm{tor}(t_u) \le 2 \le k + 1$ (under both torso conventions). $\mathsf{ETH}$ lower bound follows directly since $\mathrm{tcw}(H) \le k+1$ and $|V(H)| = O(n^2)$. *(Tiny non-blocking remark slip at `L72`: writes "$\mathrm{tcw}(H) = k + 1$" instead of "$\mathrm{tcw}(H) \le k + 1$" — Claim 2 and Main Theorem correctly state $\le k + 1$.)* |
| §3 Claim 3 ($\Leftarrow$) (`L82–98`) | Multicolored $k$-clique $\Rightarrow$ spanning tree $T$ with $\mathrm{cc}(T, r) = 0$ | **PASS.** Edges (a) form the simple path $s_0 - w_{1,v_1} - s_1 - \dots - w_{k,v_k} - s_k$; edges (b) attach remaining $w_{i,v}$ as leaves to $s_{i-1}$; edges (c) attach each $z_{i,j,a,b}$ as a leaf to $s_i$ (if $v_i \neq a$) or $s_j$ (if $v_i = a, v_j \neq b$). Every transition in $T$ is either $\mathrm{cc}(e, e) = 0$ at $r = s_0$ or belongs to families (1)–(4), giving $\mathrm{cc}(T, r) = 0$. |
| §3 Claim 3 ($\Rightarrow$) (`L100–123`) | Spanning tree $T$ with $\mathrm{cc}(T, r) = 0$ $\Rightarrow$ multicolored $k$-clique | **PASS.** Step 1: $\deg_T(z) = 2$ for $z \in Z$ forces transition $(f^{(1)}, f^{(2)})$ of cost $1$, so every $z \in Z$ is a leaf ($\deg_T(z) = 1$). Step 2: $T^* = T - Z$ spans $H^* = H - Z$; for $1 \le i \le k-1$, $s_i$ separates $L_i \ni s_0$ from $R_i \ni s_k$ in $H^*$, so the simple $s_0 \leadsto s_k$ path $Q$ in $T^*$ enters $s_i$ from $L_i$ via a unique edge $e_i^* = r_{i, v_i}$ (and for $i = k$, all edges of $H^*$ incident to $s_k$ are already $\{r_{k, v}\}$). Thus $\mathrm{prev}_T(e) = r_{i, v_i}$ for every edge $e \neq r_{i, v_i}$ incident to $s_i$ ($1 \le i \le k$). Step 3: if $\{v_i, v_j\} \notin E(G)$ for some $i < j$, then $z_{i,j,v_i,v_j} \in Z$ has $\deg_T(z) = 1$ via $f^{(1)}$ or $f^{(2)}$, incurring cost $\mathrm{cc}(r_{i, v_i}, f^{(1)}) = 1$ or $\mathrm{cc}(r_{j, v_j}, f^{(2)}) = 1$, contradiction. |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_gops1605.py` under `.venv/bin/python -B -W error -u` (AST-verified strictly zero float constants and zero `ast.Div` nodes, pure `int`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **Claims 1–2:** Verified simplicity, bipartiteness, average degree $< 4$, connectivity, and exact star tree-cutwidth decomposition ($\mathrm{tcw} \le k + 1$) across all $66$ test instances.
- **Claim 3 (Literal ALL-Spanning-Trees Enumeration):** On small $k = 1, 2$ instances ($|E(H)| \le 16$), enumerated every spanning tree of $H$ via `combinations(E, |V|-1)` and verified exact agreement with `Multicolored k-Clique`.
- **Claim 3 (General Exact Parent-Assignment Backtracking):** On $60$ adversarial and randomized $k = 2, 3, 4$ instances ($45$ YES, $15$ NO, including $6$-cycle triangle-free $k=3$ and near-$K_4$ NO-instances), verified exact agreement between raw zero-cost spanning-tree existence (no structural assumptions) and `Multicolored k-Clique`, plus verified the explicit completeness witness on all YES-instances.

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/gops-1605.00532-mincca-simple-tcw/verify.py
```
- **Result:** Exit code `0`, `PASS` (AST-verified zero floats and zero `ast.Div`; checks $k=1$, all $16/16$ $k=2$ instances by raw brute force, $186$ $k=3$ instances by unpruned DFS, $k=4$ near-miss NO, and $k=4, 5$ planted YES).

---

## 5. Verdict

**Verdict: PASS.** The proof is remarkably clean, self-contained, elementary, and completely rigorous, unconditionally resolving the open conjecture of Gözüpek–Özkan–Paul–Sau–Shalom (`arXiv:1605.00532v1`, `conclusion.tex` L3) with an improved linear tree-cutwidth bound $\mathrm{tcw}(H) \le k + 1$. *(Single tiny non-blocking wording slip in Remark `L72`: `tcw(H) = k + 1` -> `tcw(H) <= k + 1`.)*
