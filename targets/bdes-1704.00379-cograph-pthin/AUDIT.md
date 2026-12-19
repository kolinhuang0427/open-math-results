# Blind Audit Report: `bdes-1704.00379-cograph-pthin` (v2 Re-Audit)

- **Auditor:** `audit-b-1` (strictly blind Pro audit + v2 re-audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (v2; primary sources `arXiv:1704.00379` & `arXiv:2611.23576v1` extracted independently; no author notes or attempt logs read during blind audit)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:2611.23576v1` (`main.tex` L133–160, L1534–1558) and `arXiv:1704.00379` (`Proper-thinness-arxiv2.tex`):

- **Exact Open Problems (`2611.23576v1/main.tex`):**
  - `open:cographs` (`L1553–1555`): *"Is there a polynomial-time algorithm that computes the proper thinness of a cograph?"*
  - `open:pthin-tp` (`L1534–1536`): *"Is there a polynomial-time algorithm that computes $\mathrm{pthin}(G)$ for every trivially perfect graph $G$? Or at least, for a fixed $k \ge 3$, one that decides whether $\mathrm{pthin}(G) \le k$ for a trivially perfect graph $G$?"*
- **Exact Definitions & Scope Honesty:** Strong consistency (`L24–26`) matches `2611.23576v1` L157–159 verbatim; attribution (`L18`) and scope exclusions (`L16`: interval graphs, trees, `open:forbidden-k`, general proper $k$-thin recognition) are completely transparent.

---

## 2. v2 Fix Verification (Both v1 Blocking Issues Resolved Cleanly)

Both proof bugs flagged in v1 have been resolved completely in `PROOF.md` v2:

1. **Fix 1 Verified (`PROOF.md` L42, L45, L99–105, L197):**
   - `L42` strengthens the definition of *separated* to require $C \subseteq P$ for every $\mathbf{R}$-class, $C \subseteq Q$ for every $\mathbf{L}$-class, and $R_\Gamma(C) \subseteq P, L_\Gamma(C) \subseteq Q$ for every $\mathbf{S}$-class (eliminating the v1 counterexample $G_1 = P_3 \bowtie \overline{K_2}$ where a universal vertex of $G_1$ inside an $\mathbf{L}$-class sat in $P_1$).
   - `L45` (Observation 1(1)) adjoins absorbed $C_U$ to the right end of $P$ when $\gamma = \mathbf{R}$, to the left end of $Q$ when $\gamma = \mathbf{L}$, or to either side when $\gamma = \mathbf{S}$.
   - `L99–105` (Lemma 1(2)) explicitly uses $C_c^1 \subseteq Q_1$ ($\alpha_c = \mathbf{L}$) and $C_c^1 \subseteq P_1$ ($\alpha_c = \mathbf{R}$) to close all four cross-triple cases unconditionally and verifies all three strengthened separation conditions at the cut between $U_{2\to M}$ and $U_{1\to L}$.
   - `L197` (Lemma 3) explicitly confirms all three strengthened separation conditions for $P = V(H_{\mathrm{first}}), Q = V(G_v) \setminus P$ since $p \ge 2$. **Airtight.**
2. **Fix 2 Verified (`PROOF.md` L234–239, Lemma 4 Case B1):**
   - Cleanly separates $R_A \cup (L_A \setminus \{c^*\}) \cup (S_A \setminus \{c^*\})$ (exact type preservation since $R_A \subseteq D_a$, $L_A \setminus \{c^*\} \subseteq D_b$, $S_A \setminus \{c^*\} \subseteq D_a \cup D_b$) from $X_A \setminus \{c_0\}$ (where $\beta_c = \mathbf{0}$ keeps $(\alpha_c^{\mathrm{new}}, \mathbf{0}) \in \mathcal{C}$ valid even if reordering components improves $\alpha_c^{\mathrm{new}}$ from $\mathbf{X}$ to $\mathbf{R}, \mathbf{L},$ or $\mathbf{S}$).
   - Concludes $q_{\mathrm{new}}$ has size $t_{\mathrm{new}} = t$, $r_{\mathrm{new}} \ge 1$ (from $c^*$), and $u_{\mathrm{new}} = 0$, whence **Lemma 2(2)'s (IH2)** (at $k = 0, j = 0$) plus suffix-minimization of $R_i$ yields $R_i[1] \le R_i[r_{\mathrm{new}}] \le t$ unconditionally. **Airtight.**

---

## 3. Full Audit of All Components (100% PASS)

- **§1 (`L22–70`):** Observation 1(1)–(2), canonical states $\mathcal{K}$, reflexive/transitive preorder $\preceq_{\mathrm{red}}$, reduction map $\rho$, and equation `(1)` — airtight.
- **§2 (`L73–178`):** Lemma 1 (Exact Join Propagation, necessity & strengthened-separated sufficiency), normalized $(n_v + 3)$-entry DP table, Lemma 2 (Soundness + Exact Join Homomorphism (IH1) & Strengthened $R$-Bounds (IH2), eqs. `(2)–(5)`, Cases A & B1/B2) — airtight.
- **§3 (`L181–255`):** Lemma 3 (Disj Soundness with strengthened separation), Lemma 4 (All-$k$ Single-Component Wrapping Elimination for $d = 0$, Part (1), Subcases A/B, Case B1 now airtight, Case B2 with eq. `(6)` and both $d_A = 0$ and $d_A \ge 1$) — airtight.
- **§4 (`L258–295`):** Exactness induction (Leaf, Join, Disj Cases 1, 2, 3), top-3 $C_R \cup C_X$ $O(p)$-time $S_v$ computation, $\sum n_1 n_2 \le \binom{n}{2} = O(n^2)$ binary joins, and $O(n^2)$ constructive witness reconstruction — airtight.

---

## 4. Independent Zero-Float Verification & `verify.py` Run

1. **Independent pre-`verify.py` script (`scratch/independent_check_bdes1704.py`, AST zero floats & zero `ast.Div`):** Exit code `0`, `ALL INDEPENDENT ZERO-FLOAT & RAW SAT CHECKS PASSED` — confirmed Bug #1 counterexample vs strengthened separation, certified exact DP == raw `Cadical195` on **ALL `107/107` non-isomorphic cographs $n \le 6$** and **`30/30` random cographs $n = 7, 8$**, plus structured cographs (`K_{1,3} = 2`, `K_{3,3} = 2`, etc.).
2. **Mechanical `verify.py` (`-B -W error -u`, AST zero floats & zero `ast.Div`):** Exit code `0`, `ALL CHECKS PASSED` (`56,423` Lemma 2(2) pairings, `287/287` all $n \le 7$ cographs, `25/25` canonical/high-`pthin` up to `M_4 = 7`, `200/200` random $n = 8..12$ with full $O(n^3)$ constructive witness verification — and `verify.py` L390–393 already implements the exact strengthened separation!).

---

## 5. Verdict

**Verdict: PASS.** Completely self-contained, elementary, and publication-grade airtight (zero flaws, zero gaps, and zero typos in `PROOF.md` v2), unconditionally establishing a deterministic $O(n^2)$-time certifying algorithm for unbounded proper thinness $\mathrm{pthin}(G)$ on all cographs (and hence all trivially perfect graphs) and resolving both `open:cographs` and `open:pthin-tp` (`arXiv:1704.00379` / *DAM* 2019 & `arXiv:2611.23576v1`, Nov. 17, 2026).
