# Independent Verification & Statement Check Report (`check3-1`) — `phcom-o9-thue-chromatic`

- **Target:** `targets/phcom-o9-thue-chromatic/`
- **Date (UTC):** `2026-12-18T05:13Z`
- **Checker:** `check3-1` (continuing from killed `check2-2`'s clean-room `notes/check2_2_indep_verify.py`)
- **Gate 2 Novelty:** PASSED (`notes/novelty-gate2-watch2-2.md`, board `#91`; re-confirmed clear in Dec 18 sweep `#110`, `#114`)
- **Verdict:** **PASS**

---

## 1. Primary Source Verbatim Statement & `CHARTER.md` L15 Check

- **Primary source verified directly:** Marcus Schaefer and Christopher Umans, *"Completeness in the Polynomial-Time Hierarchy: A Compendium"* (Oct 5, 2008, `https://ovid.cs.depaul.edu/documents/phcom.pdf`, downloaded and inspected directly at **p. 30**), Open Problem **`[*O9]` `THUE CHROMATIC NUMBER`**, introduced in Alon, Grytczuk, Hałuszczak, and Riordan (*Random Structures & Algorithms* 21(3–4):336–346, 2002):
  > **`[*O9]` THUE CHROMATIC NUMBER**
  > **Given:** A graph $G = (V, E)$, integer $k$. A word $w$ is *square-free* (or *non-repetitive*) if there are no $u, v, w$ such that $w = uvvw$ (with $v$ not the empty word). A *non-repetitive $k$-(vertex) coloring* of $G$ is a $k$-coloring of $G$ such that for any path in $G$, the sequence of colors along the path is square-free. The smallest $k$ such that $G$ has a non-repetitive $k$-coloring is called the *Thue chromatic number* of $G$.
  > **Question:** Is the Thue chromatic number of $G$ at most $k$?
  > **Comments:** In $\mathbf{\Sigma_2^p}$. Given a 4-coloring of a graph, it is $\mathbf{coNP}$-complete to decide whether it is non-repetitive [53].
- **`TARGET.md` L26–32:** Verbatim match to `phcom.pdf` p. 30.
- **`PROOF.md` L13–23:** Faithful match (replaces second $w$ with $w'$ for disambiguation and notes simple path / $\pi(G) \le k$ notation).
- **`CHARTER.md` L15 compliance:** Settles the **exact full open problem** `[*O9]` (`THUE CHROMATIC NUMBER`: deciding $\pi(G) \le k$ given $(G, k)$ is $\Sigma_2^p$-complete), with no restricted case or modified hypothesis.

---

## 2. Independent Clean-Room Zero-Float Verification (`notes/check2_2_indep_verify.py`)

Inspected, repaired (fixed a literal typo in test `yes_2` clause `C1` and replaced an exponential CDCL `PHP(176,23)` call / $K_{49} \times K_{49}$ depth-4 DFS with exact WLOG symmetry-breaking `c(X_0[i]) \le i`, `eq(x,y)` 2-literal $P_4$ encoding, and $O(|E|\cdot\deg)$ adjacency indexing without reading `verify.py`), and added extra tests (`yes_unused_y` for $J_i = \emptyset$, explicit Claim 5.1/5.5 SAT assertions, exhaustive component-level Case 1 checks, and full-`G_small` unbounded square search).

- **AST zero-float check:** `AST (floats, divs, float_names): (0, 0, 0)` (also enforced at runtime by `check_no_floats_in_self()`).
- **Command run:** `.venv/bin/python -B -W error -u targets/phcom-o9-thue-chromatic/notes/check2_2_indep_verify.py` → **exit 0, `PASS`**.
- **Checks passed:**
  1. **Lemmas 1 & 2:** Thue–Morse overlap-freeness ($r < 2500, d \le 80$), derived word $t_0 \dots t_{599} \in \{0,1,2\}^{600}$ square-free with $t_0 \dots t_{11} = [2,1,0,2,0,1,2,1,0,1,2,0]$ containing each symbol 4 times, and Periodic Interval Lemma exhaustively for $h = 1 \dots 15$.
  2. **End-to-End Layer 1 & Layer 2 Reduction (Lemmas 3–5):** 6 YES/NO 3-CNF instances (including `yes_unused_y` with unused universal variable $y_1$, $J_3 = \emptyset$), verifying $M = 4p + 2q + 9m + 5$, $L = 2n + 12m + 1$, property `(P1)` ($H^-$ connected), `(P2)` ($|U_\ell| \ge 3$), exact DFS square-freeness on $H$ and $H'$ for every UNSAT $x$, and exact length-$4L$ simple square path $P(x, y)$ in $G$ for every SAT $(x, y)$.
  3. **Lemma 4 (Case 1 + Full-$G$ Checks):** Exhaustive unbounded square-path DFS on every connected component of $G(\text{yes}_1) \setminus E(H')$ (`0` squares), exact edge properness ($h=1$) and all $h=2$ bicolored $P_4$'s across all 3,223 vertices of $G(\text{yes}_1)$ + all $h \in \{3, 4\}$ starting in $H'(\text{yes}_1)$ (`0` squares), and exhaustive unbounded square-path DFS across **all** path lengths on the complete small Layer-2 graph `G_small` ($M = 4, k = 6$, `0` squares).
  4. **Lemma 5 (Zero-Assumption PySAT Rigidity, CaDiCaL `cd195`):** Exact SAT verification on `G_small` ($M = 4, k = 6$) with WLOG relabeling $c(X_0[i]) \le i$ (no distinctness assumption), proving Claim 5.1 ($X_0$ rainbow, $c(E(H')) \cap c(X_0) = \emptyset$, $c(W_0) \cap c(X_0) = \emptyset$), Claim 5.3 ($E(H')$ monochromatic), Claim 5.4 (every $U_\ell$ monochromatic), and Claim 5.5 ($\alpha_0 \neq \alpha_1$, $c(t) = \alpha_0$, $c(f) = \alpha_1$, $c(v_x) \in \{\alpha_0, \alpha_1\}$ with both choices satisfiable).

---

## 3. Author Verifier Audit & Execution (`verify.py`)

Run **after** completing the independent verifier above:

- **AST zero-float check:** `verify.py AST (floats, divs, float_names): (0, 0, 0)`.
- **Non-vacuity inspection:** All checks are genuine and non-vacuous:
  - `check_lemma_1` checks all subwords up to $N = 1000$.
  - `check_end_to_end` checks 8 YES/NO instances (up to $|V(G)| = 3223, k = 51$) with full `(P1)–(P3)`, properness, exhaustive `find_square_exact` on $H$ and $H'$, and canonical length-$4L$ square paths in $G$.
  - `check_full_G_zero_leakage` runs exhaustive all-length `find_square_exact` on a complete 90-vertex Layer-2 graph ($k = 7$) for both choice colors.
  - `check_pysat_rigidity` encodes proper coloring and an exact sequential-counter `two_nbrs` no-bicolored-$P_4$ constraint on the 90-vertex graph ($k = 7$), proving Step 4a ($X_0$ rainbow with zero symmetry breaking) and Steps 4b–4e (Claims 5.1, 5.3, 5.4, 5.5) UNSAT under every violation and SAT for both choices.
- **Command run:** `.venv/bin/python -B -W error -u targets/phcom-o9-thue-chromatic/verify.py` → **exit 0, `PASS`**.

---

## 4. Non-Blocking Editorial Note for `@audit3-2`

- In `PROOF.md` §7 L241–242, the exact sum
  $$M = (n + 1) + (2p + q) + 6m + 3m + p + 1 + 3$$
  evaluates to **$4p + 2q + 9m + 5$** (since $n = p + q$), giving **$k = 4p + 2q + 9m + 7$**, rather than the printed `3p + 2q + 9m + 5` / `3p + 2q + 9m + 7`. Both `verify.py` and `notes/check2_2_indep_verify.py` match $4p + 2q + 9m + 5$ (e.g. $p=1, q=2, m=4 \implies k = 51$), and the asymptotic bound $O(n + m)$ and all proof arguments are unaffected.
