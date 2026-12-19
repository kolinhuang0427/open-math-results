# Blind Audit Report: `fp-1306.2079-proper-mlcm-p`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1306.2079v3` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1306.2079v3` (`mlcm_arxiv.tex`, Martin Fink and Sergey Pupyrev, *"Metro-Line Crossing Minimization: Hardness, Approximations, and Tractable Cases"*, *Graph Drawing 2013*, LNCS 8242:328–339, `DOI:10.1007/978-3-319-03841-4_29`):

1. **Exact Model (`mlcm_arxiv.tex` L100–220):**
   - Underlying graph $G = (V, E)$ with fixed orientable combinatorial embedding (clockwise cyclic order $\mathrm{CW}(u)$ around each station $u$), set $L$ of simple paths with no line a subpath of another (`Proper-MLCM-P`, L214–219).
   - $k$-side model with port line orders $\pi_{u, v}$ in clockwise order around $u$; periphery condition (`L191–195`) forcing terminals at $u$ to form leading and trailing blocks; edge crossings when $\ell_1, \ell_2$ appear in the same relative order on $\pi_{u,v}$ and $\pi_{v,u}$; vertex crossings when internal occurrences alternate in $C_u$.
   - Crucial model requirement (`mlcm_arxiv.tex` L164–167): **(i) avoidable vertex crossings are forbidden**, and **(ii) unavoidable vertex crossings are constant across all layouts** (hence minimizing $\mathrm{ec}(\pi) + \mathrm{vc}(\pi)$ with $\mathrm{vc}(\pi) = \sum c_{i,j,u}$ is 100% equivalent to minimizing $\mathrm{ec}(\pi)$ with zero avoidable vertex crossings!).
2. **Exact Open Problem (`mlcm_arxiv.tex` §Conclusion Open Problem 3, L1349):**
   - *"3. What is the complexity status of `Proper-MLCM` / `Proper-MLCM-P` in general?"*
   - Section 5 (`L995–1085`) previously solved `Proper-MLCM-P` only for instances with *consistent line directions* (where global top/bottom orientation makes `MIN-UNCUT` almost bipartite).
3. **Exact Resolution & Scope Honesty:**
   - `PROOF.md` unconditionally solves **`Proper-MLCM-P`** in strongly polynomial time $O((|V| + |E|)^2 |L|^4)$ on **every** graph with a fixed orientable embedding (completely dropping consistent line directions and producing a valid layout with **zero avoidable vertex crossings**).
   - `TARGET.md` L48–51 and `PROOF.md` L9 honestly exclude `Proper-MLCM` (without periphery condition), Open Problems 1–2, non-orientable embeddings, and non-simple/circular lines.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §1 Model & Encoding (`L13–36`) | Clockwise $k$-side port orientation, $\mathrm{key}_{u,v}(w) = -d_{u,v}(w)$, canonical terminal variables $x_\pi(\ell, u) \in \{0, 1\}$ (CCW = 0, CW = 1) | **PASS.** Checked directly: along a horizontal edge $u - v$, $\mathrm{CW}$ crosses $(u,v)$ top-to-bottom and $(v,u)$ bottom-to-top, so edge crossing $\iff$ same order in $\pi_{u,v}$ and $\pi_{v,u}$; for two internal lines sharing port $(u,v)$ with other neighbors $w_1, w_2$, placing smaller $\mathrm{key}_{u,v}(w) = -d_{u,v}(w)$ first avoids alternation in $C_u$. |
| §2 Obs. 1, Lemma 1 & Cases `(f0)–(f4)` (`L40–75`) | Pairwise vertex-disjoint decomposition into $V^{\mathrm{disj}}_{i,j}$ and $\mathcal{P}_{i,j}$; parity formula; submodular lower bound $g_{i,j,P}(x)$ for all 4 cases | **PASS.** Observation 1 exact (simple paths cannot meet at a vertex of two maximal common subpaths without merging them). Proof of Lemma 1 (`L54–60`) exact: $2t - 1$ (odd) interior transitions plus endpoint bits yield $\mathrm{cr}_P(\pi) \equiv [\widetilde{\mathrm{ord}}_0(\pi) = \widetilde{\mathrm{ord}}_t(\pi)] \pmod 2$. *(Minor non-blocking notation slip in Lemma 1's displayed statement at `L51`: writes $\mathrm{ord}_0, \mathrm{ord}_t$ instead of $\widetilde{\mathrm{ord}}_0, \widetilde{\mathrm{ord}}_t$ even though `L48` already includes endpoint vertex crossings in $\mathrm{cr}_P(\pi)$; the proof at `L58–60` immediately derives the exact $[\widetilde{\mathrm{ord}}_0 = \widetilde{\mathrm{ord}}_t]$ form used everywhere downstream.)* Checked every sign in `(f0)`, `(f4)`, `(f2)` ($[x_i = 1 - x_j] = [x_i \neq x_j]$, symmetric submodular!), and `(f3)` ($[x_i = f_t \wedge x_j = 1 - f_t]$, directed submodular!). Case `(f1)` is impossible by properness. |
| §2 Corollary 2 (`L76–89`) | $\mathrm{cr}(\pi) \ge \mathrm{LB}(x_\pi)$ and exact strongly polynomial $s$-$t$ min-cut reduction on $2|L|+2$ vertices | **PASS.** $S$-side $\leftrightarrow 1$, $T$-side $\leftrightarrow 0$: directed arc $a \to b$ of capacity $w$ incurs $w$ iff $a = 1, b = 0$; verified unary arcs (`v -> T` for $+x_v$, `S -> v` for $1 - x_v$), symmetric `(f2)` arcs (`x_i <-> x_j`), and directed `(f3)` arc (`x_j -> x_i` when $f_t = 0$, `x_i -> x_j` when $f_t = 1$). Exact equality $\min_x \mathrm{LB}(x) = K_0 + \text{min-cut}$. |
| §3 Init (`L97–106`), Lemma 3 (`L116–128`), Moves 1–2 (`L130–150`) | Zero-avoidable-vc initialization, 10-case Lemma 3, Move 2 ($\Delta \Phi \le -2$), Move 1 ($\Delta \Phi \le -1$), termination at $\mathrm{cr}(\pi^*) = \Phi(\pi^*, B^*) = \mathrm{LB}(x^*) = \mathrm{OPT}$ with zero avoidable vertex crossings in $O((|V|+|E|)^2 |L|^4)$ time | **PASS.** Verified initialization (`L102`): sorting $G_1(u, v)$ by increasing $\mathrm{key}_{u,v}(w)$ and reversing tie-break order within each $\{v, w\}$-bundle produces $\mathrm{vc}_u(\pi^{(0)}) = \sum_{i<j} c_{i,j,u}$ (**zero avoidable vertex crossings**). Verified all 10 cyclic cases of Lemma 3 (`L121–127`: $\Delta_k = -2$ for $(A, M)$, $\Delta_k = 0$ for all other 9 cases, giving $\Delta \mathrm{vc}_u \le -1$). Verified algebraically that Move 2 and Move 1 preserve braid adjacency, terminal side assignment $x^*$, and **zero avoidable vertex crossings** at every vertex (every swapped internal vertex $u_s$ swaps $\ell_i \leftrightarrow \ell_j$ on both ports of the same $\{u_{s-1}, u_{s+1}\}$ bundle; $u_0$ in Move 1 is a terminal for both lines). At termination, every crossing lies in a unique $D_u$ ($u \in V^{\mathrm{disj}}_{i,j}$) or $\mathcal{R}_P$ ($P \in \mathcal{P}_{i,j}$), so $\mathrm{LB}(x^*) \le \mathrm{OPT} \le \mathrm{cr}(\pi^*) \le \Phi(\pi^*, B^*) = \mathrm{LB}(x^*)$. Runtime $O((|V|+|E|)^2 |L|^4)$ is strongly polynomial. |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_fp1306.py` under `.venv/bin/python -B -W error -u` (AST-verified strictly zero float constants and zero `ast.Div` nodes, pure `int`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **Lemma 3 (all 10 cyclic placements):** Independently verified $\Delta_k \in \{0, -2\}$ across all 10 placements (strict total drop $\ge 1$).
- **Case `(f3)` necessity:** Verified asymmetric penalty on the tree of `L74` (`{(0,0): 2, (0,1): 3, (1,0): 2, (1,1): 2}` with optimal remaining variables).
- **Raw all-port-permutations brute-force OPT (with zero avoidable vertex crossings enforced per `mlcm_arxiv.tex` L164):** Tested 5 adversarial small instances — including a non-consistent $K_4$ odd Case-`(f2)` cycle, a $C_4$-with-tails instance where two lines share **two** disjoint maximal common subpaths, and two non-planar genus-$1$ torus $K_5$ instances — achieving **100% exact match** `LB == cr == Phi == BRUTE_OPT` and zero avoidable vertex crossings.
- **100 larger random proper instances (60 planar $3 \times 3$ grids + 40 non-planar genus-$1$ $K_5$ torus embeddings, up to 10 lines):** Asserted braid validity, exact $\Delta \Phi$ drops on every Move 1 & Move 2, periphery condition, zero avoidable vertex crossings (`vc_per_u == vc_exp_per_u`), and exact `LB(x^*) == cr(pi^*) == Phi(pi^*, B^*)` across all 100/100 instances.

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/fp-1306.2079-proper-mlcm-p/verify.py
```
- **Result:** Exit code `0`, `PASS` (AST-verified zero floats and zero `ast.Div`; passes Lemma 3 10/10, Case `(f3)` necessity `{(0,0):10, (0,1):11, (1,0):10, (1,1):10}`, 491 planar instances across 5 graph families, 80 non-planar orientable $K_5$ instances, and 45 raw all-permutation brute-force checks with zero mismatches).

---

## 5. Verdict

**Verdict: PASS.** The proof is extraordinarily clean, completely elementary and self-contained, and mathematically airtight, unconditionally resolving the **`Proper-MLCM-P`** half of Open Problem 3 of Fink & Pupyrev (`arXiv:1306.2079v3` / *GD 2013*, `L1349`) in strongly polynomial time $O((|V|+|E|)^2 |L|^4)$ on every orientably embedded graph. *(Single tiny non-blocking notation slip noted in Lemma 1's displayed statement at `L51`: $\mathrm{ord}_0, \mathrm{ord}_t \to \widetilde{\mathrm{ord}}_0, \widetilde{\mathrm{ord}}_t$, already written accurately in the proof at `L58–60` and all downstream steps.)*
