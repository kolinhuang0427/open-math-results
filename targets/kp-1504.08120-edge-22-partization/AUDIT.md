# Blind Audit Report: `kp-1504.08120-edge-22-partization`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1504.08120v1` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1504.08120v1` (`abGraphs.tex`, `intro.tex`, `FPT_approx.tex`; Sudeshna Kolay and Fahad Panolan, *"Parameterized Algorithms for Deletion to $(r, \ell)$-graphs"*, *FSTTCS 2015*, LIPIcs **45**:420–433, `DOI:10.4230/LIPIcs.FSTTCS.2015.420`):

1. **Exact Definitions (`abGraphs.tex` L220–224, `intro.tex` L4–16, L115):**
   - $(r, \ell)$-graph: partition of $V(G)$ into $r$ independent sets and $\ell$ cliques (empty parts allowed).
   - $(r, \ell)$-split graph (Gyárfás 1998): bipartition $V = A_0 \sqcup B_0$ with $\omega(G[A_0]) \le r$ and $\alpha(G[B_0]) \le \ell$.
   - `Edge (r, \ell)-Partization`: given $(G, k)$, decide whether $\exists F \subseteq E(G)$ with $|F| \le k$ such that $G - F$ is an $(r, \ell)$-graph.
   - Confirmed Lemma 6 (`FPT_approx.tex` L81 `lemma:polytime_split_reco`, literally the 6th lemma of `1504.08120v1`) computes a $(2, 2)$-split partition in polynomial time.
2. **Exact Open Problem (`abGraphs.tex` L234–235, `intro.tex` L83 & L102):**
   - *"`Edge (r, \ell)-Partization` is `FPT` when $(r, \ell) \in \{(1, 2), (2, 1)\}$. However, the parameterized complexity of `Edge (2, 2)-Partization` remains open."*
3. **Exact Settlement & Scope Honesty:**
   - Theorem 1 proves `Edge (2, 2)-Partization` parameterized by $k$ is **$\mathsf{W}[1]$-hard** (even on $(2, 2)$-split graphs) and admits no $f(k) |V(G)|^{o(\sqrt{k})}$-time algorithm under $\mathsf{ETH}$.
   - Proposition 1 provides a matching $O^*(c^k n^{4\sqrt{k} + O(1)})$ `XP` upper bound, and Corollaries 1–2 establish the complete parameterized complexity dichotomy for all fixed $(r, \ell)$ and rule out any kernel unless $\mathsf{FPT} = \mathsf{W}[1]$.
   - `TARGET.md` L45 and `PROOF.md` L29 honestly exclude exact $\mathsf{W}$-hierarchy membership and polynomial-kernel questions (`intro.tex` L101) for `Vertex (r, \ell)-Partization`, `Edge (1, 2)-Partization`, and `Edge (2, 1)-Partization`.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §2 Construction (`L33–89`) | Parameterized reduction from `r-Multicolored Clique` ($r, n \ge 2$) to $(G, k)$ with $k = r(r - 1)$, $M = 2r + 2$, $|V(G)| = O(r^2 n^2)$, and $(2, 2)$-split structure | **PASS.** Verified exact vertex count (`L87`), $G[X]$ and $G[Y]$ cliques (since consecutive real vertices on each odd $(2n + 1)$-cycle in $\overline{G}[B_0]$ are separated by $1$ or $2$ dummies), $\overline{G}[B_0]$ triangle-free ($2n + 1 \ge 5 \implies \alpha(G[B_0]) = 2$), $G[A_0]$ bipartite ($\omega(G[A_0]) = 2$), and degree-$2$ consistency/non-edge vertices $Z_{\mathrm{eq}} \sqcup Z_{\mathrm{ne}}$. |
| §3 Lemma 1 (Completeness, `L94–115`) | Multicolored $r$-clique in $G_0 \implies$ valid $(2, 2)$-partition of $G - F$ with $|F| = k$ | **PASS.** Verified $F = E(G[W_X]) \cup E(G[W_Y])$ has $|F| = 2\binom{r}{2} = k$; deleting $x_{i, u_i}$ (resp. $y_{i, u_i}$) from each odd cycle in $\overline{G}[B_0]$ leaves a $2n$-vertex path, giving cliques $C'_1, C'_2$ disjoint from $F$; verified every $z \in Z$ has at least one neighbor outside $W_X \cup W_Y$, placing it into $Z_1 \subseteq I'_1$ or $Z_2 \subseteq I'_2$ with zero undeleted edges inside $I'_1$ or $I'_2$. |
| §3 Lemma 2 (Soundness, `L119–156`) | YES-instance $(G, k) \implies$ multicolored $r$-clique in $G_0$ | **PASS.** Verified all 5 claims: Claim 2.1 ($\binom{a}{2} + \binom{b}{2} \ge r(r+1) = k + 2r > k$ forces $K_1, K_2$ to hit distinct clique parts $C'_1, C'_2$, locking $A_0 \subseteq I'_1 \cup I'_2$); Claim 2.2 ($m(a, b) = ab + (k+1-a)(k+1-b) \le k$ forces w.l.o.g. $P \subseteq I'_2, Q \subseteq I'_1$); Claim 2.3 (joins to $P, Q$ of size $k+1$ lock $D \subseteq C'_1 \cup C'_2$, $W_X \subseteq I'_1$, $W_Y \subseteq I'_2$); Claim 2.4 (bipartiteness of $\overline{G}[C'_1 \cup C'_2]$ forces $|W_X \cap X_i| \ge 1, |W_Y \cap Y_i| \ge 1 \implies |F| \ge 2\binom{r}{2} = k$, forcing exact equality $|W_X| = |W_Y| = r$ and zero deleted edges incident to $Z$); Claim 2.5 ($Z_{\mathrm{eq}}$ forces $u_i = v_i$ and $Z_{\mathrm{ne}}$ forces $\{(i, u_i), (j, u_j)\} \in E_0$). |
| §3 Theorem 1, Corollaries 1–2, Proposition 1 (`L160–172`) | $\mathsf{W}[1]$-hardness, $\mathsf{ETH}$-tight $n^{\Omega(\sqrt{k})}$ lower bound, matching $O^*(c^k n^{4\sqrt{k}+O(1)})$ `XP` algorithm, full `(r, \ell)` dichotomy | **PASS.** Verified ETH scaling $k = \Theta(r^2), |V(G)| = O(r^2 n^2) \implies f(k)|V|^{o(\sqrt{k})} = f'(r) n^{o(r)}$. Verified Proposition 1: branching on Gyárfás forbidden induced subgraphs $\mathcal{F}_{2, 2}$ (including harmless edgeless-rejection case), Lemma 6 $(2, 2)$-split partition $(A_0, B_0)$, Mantel/Turán bound $k' \ge |W_1|(|W_1| - 2)/4 \implies |W_1| \le 1 + \sqrt{4k' + 1} \le 2\sqrt{k'} + 2 \implies |W| \le 4\sqrt{k'} + 4$, $|U| \le 4$, and `EOCT` in $2^{k'} n^{O(1)}$ time (Guo et al. 2006). |

---

## 3. Independent Exact Zero-Float & SAT Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_kp1504.py` under `.venv/bin/python -B -W error -u` (AST-verified zero float literals and zero `ast.Div`, pure `int` + `pysat.solvers.Cadical195` with exact Totalizer cardinality encoding — zero symmetry-breaking and zero structural assumptions):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT & SAT CHECKS PASSED.`).
- **8 instances tested** ($r = 2, n = 2, 3$; $r = 3, n = 2$, including maximal triangle-free $C_6$ with every pair of color classes joined; and $r = 4, n = 2$ at $|V| = 112, k = 12$):
  - Verified exact vertex count, $G[X]/G[Y]$ cliques, $G[A_0]$ bipartite, $\overline{G}[B_0]$ triangle-free, degree-$2$ $Z$-vertices, and Lemma 1 explicit completeness partitions on all YES instances.
  - Zero-assumption pure-Boolean `Cadical195` SAT solver certified exact `SAT == has_mc_clique` on **7/7** YES/NO instances (up to `r=3, n=2`, $|V| = 74, k = 6$).

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/kp-1504.08120-edge-22-partization/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (AST-verified zero floats and zero `ast.Div`; checks 10 instances up to `r=4, n=3` [$|V|=171, |E|=4{,}145, k=12$], with `9/9` global exact CP-SAT YES/NO matches).

---

## 5. Verdict

**Verdict: PASS.** Completely self-contained, elementary, and airtight (zero flaws and zero typos), unconditionally settling the 11.7-year-old open problem of Kolay and Panolan (`arXiv:1504.08120v1` / *FSTTCS 2015*, `abGraphs.tex` L235 & `intro.tex` L102) by proving `Edge (2, 2)-Partization` is $\mathsf{W}[1]$-hard with an $\mathsf{ETH}$-tight $n^{\Omega(\sqrt{k})}$ lower bound (matched by an $O^*(c^k n^{4\sqrt{k}+O(1)})$ `XP` algorithm) and completing the parameterized complexity dichotomy for `Edge (r, \ell)-Partization`.
