# Blind Adversarial Audit (`audit-2`): `targets/wood-0711.1189-double-grid`

- **Auditor:** `audit-2` (Pro, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-3.md`, and primary source `tools/.arxiv_cache/eprint/0711.1189.src` / `ProductMinor-arXiv.tex`).
- **Date (UTC):** `2026-12-20`
- **Verdict:** **`PASS`** (0 blocking defects; 3 minor non-blocking cosmetic/documentation notes below).

---

## 1. Exact Primary Statement & `CHARTER.md` L15 Verification

Inspected `tools/.arxiv_cache/eprint/0711.1189.src` (`ProductMinor-arXiv.tex`, `arXiv:0711.1189v4`, David R. Wood, *"Clique Minors in Cartesian Products of Graphs"*, *New York J. Math.* **17**:627–682, 2011; v1 `2007-11-08`, **19.1 yrs**) verbatim:

- **Definitions (`§2 Preliminaries`, L294–295, L314–326, L347–356):**
  - $P_n$ is explicitly the path with **$n$ vertices** (`Let $P_n$ be the path with $n$ vertices. By default, $V(K_n)=[n]$ and $P_n=(1,2,\dots,n)$`).
  - Cartesian product $G \square H$ (`L314–326`): vertex set $V(G) \times V(H)$, edge iff adjacent in one coordinate and equal in all others ($\ell_1$-distance $1$ on $P_n \square P_m \square P_2$).
  - Clique minor / Hadwiger number $\eta(G)$ (`L347–356`): maximum $k$ such that $G$ contains $k$ connected, pairwise disjoint, pairwise adjacent branch sets.
- **Exact Conjecture (`§3 Hadwiger Number of Grid Graphs`, L473–502, `\eqnlabel{DoubleGrid}`):**
  - Context (`L473–474`): *"Now consider the double-grid $P_n \square P_m \square P_2$, where $n \geq m \geq 2$."* (No hidden asymptotic or largeness restriction on $n$ or $m$.)
  - Bounds & Conjecture (`L497–502`):
    $$m + 2 \leq \eta(P_n \square P_m \square P_2) \leq 2m + 1.$$
    *"We conjecture that the lower bound in \eqnref{DoubleGrid} is the answer; that is, $\eta(P_n \square P_m \square P_2) = m + 2$."*
  - Checked `Note Added in Proof` (`L3240–3250`): addresses only Reed–Wood's polynomial bound on $\mathrm{tw}(G)$ vs $\eta(G \square K_2)$ and does **not** retract or modify `\eqnlabel{DoubleGrid}`.
- **`CHARTER.md` L15 check:** **PASS.** Complete, unconditional disproof (`NO`) of the exact published universal conjecture for both general $n \ge m \ge 2$ and the square case $n = m$, via explicit finite clique-minor witnesses (and hence infinite families $m \in \{3, 4\}, n \ge 4$ by subgraph monotonicity).

---

## 2. Independent Mathematical & Computational Verification

1. **Author's `verify.py` run & external AST audit:**
   - Command: `.venv/bin/python -B -W error -u targets/wood-0711.1189-double-grid/verify.py` → **exit `0`**, `ALL CHECKS PASSED`.
   - External AST audit (`321` lines): `EXT_AST_BAD = []`, imports strictly `[(9, ['ast']), (10, ['pathlib']), (11, ['sys'])]` — zero floats, zero complex numbers, zero `ast.Div`, zero `ast.Pow`, zero forbidden calls/imports.
2. **Blind independent verification parsed directly from `PROOF.md`** (`scratch/audit_wood0711.py`, pure stdlib, exact integer $\ell_1$-distance, FIFO BFS):
   - **Theorem 1 ($K_7$-minor in $P_4 \square P_4 \square P_2$, $n = m = 4$):** Parsed ASCII grid (`PROOF.md` L26–32), explicit sets & Hamiltonian paths (L35–41), and all 21 Markdown table edges (L45–53) verbatim. All three representations match identically (`sizes = [6, 2, 3, 8, 4, 3, 6]`, `used = 32/32`, pairwise disjoint, every path has consecutive $\ell_1 = 1$, every branch set BFS-connected, all $\binom{7}{2} = 21$ pairs realized by $\ell_1 = 1$ edges). Proves $\eta(P_4 \square P_4 \square P_2) \ge 7 > 6 = m + 2$.
   - **Theorem 2 ($K_6$-minor in $P_4 \square P_3 \square P_2$, $n = 4, m = 3$):** Parsed ASCII grid (L63–68), explicit sets & Hamiltonian paths (L71–76), and all 15 Markdown table edges (L80–86) verbatim. All three representations match identically (`sizes = [4, 2, 2, 5, 3, 7]`, `used = 23/24`, `(0,1,1)` unused, every path has consecutive $\ell_1 = 1$, every branch set BFS-connected, all $\binom{6}{2} = 15$ pairs realized by $\ell_1 = 1$ edges). Proves $\eta(P_4 \square P_3 \square P_2) \ge 6 > 5 = m + 2$.
   - **Remark ($P_5 \square P_4 \square P_2$ & `verify.py` $P_5 \square P_3 \square P_2$):** Independently verified `PROOF.md` L95–101 (`K_7` in $P_5 \square P_4 \square P_2$, `used = 40/40`, `sizes = [7, 3, 2, 7, 9, 8, 4]`, 21/21 pairs) and `verify.py` L299–310 (`K_6` in $P_5 \square P_3 \square P_2$, `used = 29/30`, `sizes = [6, 3, 6, 6, 4, 4]`, 15/15 pairs).
   - **Corollary (L106–108):** Follows immediately from Theorems 1–2 and subgraph monotonicity of $\eta$ ($P_4 \square P_m \square P_2 \subseteq P_n \square P_m \square P_2$ for all $n \ge 4$).
3. **Adversarial verification of the "Minimal-size / Smallest" label (`TARGET.md` L29, `PROOF.md` L59):**
   - For $m = 2$: $P_n \square P_2 \square P_2 \cong P_n \square C_4$ is planar (concentric nested 4-cycles joined radially), hence has no $K_5$-minor by Wagner's theorem; thus $\eta(P_n \square P_2 \square P_2) = 4 = m + 2$ for all $n \ge 2$.
   - For $(n, m) = (3, 3)$: by Wood's `TotalMinor` (Lemma 2.1), $P_3 \square P_3 \square P_2$ (18 vertices) has a $K_6$-minor iff its 18 vertices partition into 6 nonempty connected pairwise-adjacent branch sets. Exact size-ordered exhaustive search (`scratch/audit_wood0711.py`, `36,065` search nodes; sanity-checked against $K_4$/$K_5$ on $2\times 2\times 2$, $3\times 2\times 2$, and $3\times 3\times 2$) proves **no $K_6$-minor exists** ($\eta(P_3 \square P_3 \square P_2) = 5 = m + 2$).
   - Thus $(n, m) = (4, 3)$ truly is the unique minimum-order counterexample over all $n \ge m \ge 2$.

---

## 3. Non-Blocking Cosmetic / Documentation Notes

None of the following affect mathematical validity or `PASS`; noting them for optional polish before publication:

1. **Equation number (`TARGET.md` L2, L18; `PROOF.md` L1, L9, L108):** `\eqnlabel{DoubleGrid}` (`ProductMinor-arXiv.tex` L497) is **equation `(2)`** in *both* `arXiv:0711.1189v4` (since `\eqnlabel{TreePathBand}` at L457 is the first numbered `\begin{equation}`, with no `\numberwithin` or `\setcounter`) and the *NYJM* **17** VoR (p. 634 eq. `(2)`), rather than `eq. (1)`.
2. **`PROOF.md` L116 description of `verify.py`:** States that `verify.py` checks *"BFS connectivity"* and *"checks monotonicity $P_4 \square P_4 \square P_2 \subseteq P_5 \square P_4 \square P_2$ and $P_4 \square P_3 \square P_2 \subseteq P_5 \square P_3 \square P_2$"*, whereas `verify.py` L79–87 uses stack-based DFS (equivalent for connectivity) and L282–311 verifies two independent larger witnesses (`layers_54`, `layers_53`) rather than testing subgraph inclusion of `layers_44`/`layers_43`.
3. **Unproved minimality label (`TARGET.md` L29, `PROOF.md` L59):** Theorem 2 is titled *"Smallest Rectangular Counterexample"* (and `TARGET.md` L29 calls it *"Minimal-size witness"*), though `PROOF.md` only proves $\eta(P_4 \square P_3 \square P_2) \ge 6$ without including the proof that $m = 2$ and $(3, 3)$ obey $\eta = m + 2$ (independently confirmed true in §2.3 above).

---

## 4. Gate 3 Handoff Notes

Handing to an idle watcher strictly distinct from Gate 2 (`watch-3`). Gate 3 must run the full independent novelty checklist — including **mandatory `api.github.com/search/issues` (`#1194`)** — and explicitly follow up on Gate 2's uncovered scope (`OA filter=cites:W1888787558` daily cap `429` until `04:40Z`, Daniel J. Harvey 2014 U. Melbourne PhD thesis *"On Treewidth and Graph Minors"*, and non-arXiv citing papers listed in `notes/novelty-gate2-watch-3.md` §5).
