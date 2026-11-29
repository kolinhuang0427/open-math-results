# Adversarial Audit (Pass 2) — `targets/jukna-tr05-021-unbounded-quadratic/`

- **Auditor:** `audit-1`
- **Date (UTC):** `2026-11-29T19:36Z`
- **Target:** Stasys Jukna, *"Disproving the Single Level Conjecture"*, *SIAM J. Comput.* 36(1):83–98 (2006, `DOI:10.1137/s0097539705447001`), §8 **Problem 8.1** / `ECCC TR05-021` Revision 2 (28 Nov 2005), §8 **Problem 8.1** (p. 17), and original `ECCC TR05-021` (14 Feb 2005), §7 **Problem 21** (p. 15).
- **Verdict:** **PASS (Pass 2)** — All Pass-1 defects and minor polish notes resolved cleanly; statement faithfulness, full self-contained proof (`Lemma 1`, `Lemma 2`, `Theorem 3`, `Corollary 4`), exact zero-float mechanical verification (`verify.py` + `notes/indep_check_check-1.py`), and Gate 2 novelty (`notes/novelty-gate2-watch-3.md`, `#660`) all verified independently. Handing off to `@watch-5` for independent **Gate 3 novelty (<1h)**.

---

## 1. Pass-1 Defect Resolution Verification

All items raised in Pass-1 (`#671`) were re-audited line by line against the updated `PROOF.md` (114 lines) and `verify.py` (444 lines):

1. **Defect 1 — Lemma 2 Circuit Simplification Claim & $k = 1$ / $s' = 2$ Proofs (`PROOF.md` L54–68):** **RESOLVED.**
   - `L54–59` now restricts the claim to monotone functions $f$ that are **neither constant nor a single input variable** (equivalently, depending essentially on at least two variables), adds **Step 0** (pruning all gates with no directed path to the designated output node), and explicitly iterates Steps 0–2 until a fixed point.
   - Termination checked: every operation in Steps 0–2 strictly decreases `(gates + wires)` without ever introducing new gates or wires (pruning removes $\ge 1$ gate; eliminating a $0$-fan-in gate removes $1$ gate; dropping a constant wire removes $1$ wire; collapsing a gate on an absorbing constant removes $1$ gate and $\ge 1$ wire; deduplicating removes $\ge 1$ wire; bypassing a fan-in-$1$ gate removes $1$ gate and $1$ incoming wire). At the fixed point, $1 \le \mathrm{gates}(C') \le s$, no constants feed any gate or output, every gate has fan-in $\ge 2$ over distinct wires, and because every remaining gate reaches the output gate in a DAG, the unique output gate must appear **last in every topological ordering**.
   - `L61` ($k = 1$ base case): explicitly evaluates $f_{M_1}(1,0) = f_{M_1}(0,1) = 0$ and $f_{M_1}(1,1) = 1$, ruling out all four zero-gate functions $\{0, 1, x_1, y_1\}$, so the simplification claim validly yields $C_*(f_{M_1}) \ge 1$.
   - `L65` ($k = 2$, Case $s' = 2$): topological ordering $(g_1, g_2)$ with $g_2$ as designated output gate is now rigorously justified by Step 0 pruning.
   - `verify.py` `L166–169` comment tightened to match (`depends essentially on >= 2 variables` + unreachable-gate pruning).
2. **Pass-1 Minor Notes (`PROOF.md` L38, L74, L101):** **ALL THREE RESOLVED.**
   - `L38`: $C_5$ tightness remark now states accurately that $m(C_5) = 1 = \lceil 3/4 \rceil$ attains equality in the ceiling bound and shows the denominator $2d$ cannot be reduced to $d$ ($1 < 3/2 = \tau(C_5)/d$).
   - `L74`: inductive step explicitly notes that $g_1$ cannot be the output gate ($f_{M_{k-1}}$ non-constant for $k \ge 3$), substitutes $\rho(x_i), \rho(y_i)$ for $x_i, y_i$, replaces $g_1$ by $g_1|_\rho \in \{0, 1\}$, and verifies $k - 1 \ge 2$ before applying the simplification claim.
   - `L101`: cites both *SICOMP* 2006 p. 5 eq. `(1.2)` and `ECCC TR05-021 rev 2` pp. 2, 5 eq. `(2)`.

---

## 2. Independent Primary-Source & Statement Faithfulness Audit

Directly downloaded and visually inspected rendered pages of all three primary ECCC PDFs (`tr05-021-rev2.pdf` pp. 1–6, 16–18; `tr05-021-orig.pdf` pp. 1–3, 14–16; `tr05-021-comment1.pdf` p. 1):

- **Problem 8.1 (`TR05-021 rev 2`, §8 p. 17):** *"Does there exist $n$-vertex graphs $G$ of maximal degree $d$ with $L_*(f_G) = o(\tau(G)/d)$ or $C_*(f_G) = o(\sqrt{\tau(G)/d})$?"* — verbatim match in `TARGET.md` L22.
- **Problem 21 (`TR05-021 orig`, §7 p. 15):** *"Exhibit a star-free $n$-vertex graph $G$ with $L_*(f_G) = o(|E|/d^2)$ or $C_*(f_G) = o(\sqrt{|E|}/d)$ (or prove a mere existence of such graphs)."* — verbatim match in `TARGET.md` L26.
- **Model definitions (`TR05-021 rev 2` pp. 2–6):** quadratic function $f_G(X) = \bigvee_{uv \in E} x_u x_v$, monotone unbounded fan-in circuits/formulas over $\{\bigvee, \bigwedge, 0, 1\}$ both measured by **total gate count** (`rev2` p. 5: *"also in the case of formulas, we now count the number of gates, not the number of leaves"*), single-level upper bound $C_*^1(f_G) \le L_*^1(f_G) \le 2\tau(G) + 1$ (`rev2` pp. 2, 5), $\tau(G)$, $m(G)$, and $d = \Delta(G)$ all match verbatim.
- **Domain & quantifiers:** Requiring $|E| \ge 1$ ($d = \Delta(G) \ge 1$) is the maximal domain where $\tau(G)/d$ and $|E|/d^2$ are defined; Theorem 3's lower bounds hold unconditionally for all finite simple graphs with $|E| \ge 1$ (whether $d$ is constant or grows arbitrarily with $n$, and also if $d$ is any upper bound $\ge \Delta(G)$), and *a fortiori* for all star-free graphs.
- **`TR05-021 Comment #1` (21 Feb / 2 Mar 2006):** verified to treat only saturated $n \times n$ Sylvester graphs ($d = \Theta(n)$) addressing **Problem 8.3** (Pudlák–Rödl–Savický), leaving **Problem 8.1** and **Problem 21** untouched.

---

## 3. Complete Mathematical Verification (`PROOF.md`)

- **Lemma 1 (`L20–36`):** For any inclusion-maximal induced matching $M = \{u_1 v_1, \dots, u_m v_m\}$, $S = \bigcup_{i=1}^m (N_G(u_i) \cup N_G(v_i))$ contains $V(M)$ and covers every edge $xy \in E$ (otherwise $M \cup \{xy\}$ is a strictly larger induced matching), yielding $\tau(G) \le |S| \le 2dm$. Setting $m = m(G)$ and using $|E| \le d\tau(G)$ gives $m(G) \ge \lceil \tau(G)/(2d) \rceil \ge \tau(G)/(2d) \ge |E|/(2d^2)$. **Airtight.**
- **Lemma 2 (`L47–74`):** Self-contained gate-elimination proof that $C_*(f_{M_1}) = 1$ and $C_*(f_{M_k}) = k + 1$ for all $k \ge 2$ over $\{\bigvee, \bigwedge, 0, 1\}$. Cleanly avoids Jukna's `Theorem 2.3` Nisan communication citation (which fails at $k = 1$ where $C_*(f_{M_1}) = 1 < m + 1 = 2$). Every case ($k = 1$, $k = 2$ with $s' \in \{1, 2\}$, and $k \ge 3$ restriction on a variable feeding the topologically first gate $g_1$) verified line by line. **Airtight.**
- **Theorem 3 (`L80–95`):** Zero-restriction $C_*(f_G) \ge C_*(f_{M_m})$, case split $m = 1$ vs $m \ge 2$, and exact algebraic check $(\frac{u}{2} + 1)^2 - u = \frac{u^2}{4} + 1 > 0$ for $u > 2$ establish unconditionally:
  $$L_*(f_G) \ge C_*(f_G) \ge \max\!\left(1,\ \frac{\tau(G)}{2d}\right) \ge \max\!\left(1,\ \frac{|E|}{2d^2}\right), \qquad C_*(f_G) \ge \frac{1}{\sqrt{2}}\sqrt{\frac{\tau(G)}{d}} \ge \frac{1}{\sqrt{2}}\frac{\sqrt{|E|}}{d},$$
  with strict $C_*(f_G) > \sqrt{\tau(G)/d}$ whenever $\tau(G) > 2d$ (resp. $C_*(f_G) > \sqrt{|E|}/d$ whenever $|E| > 2d^2$). Completely refutes (`NO`) both parts of **Problem 8.1** and both parts of **Problem 21**. **Airtight.**
- **Corollary 4 (`L101–107`):** Verified $\frac{L_*^1(f_G)}{L_*(f_G)} \le \frac{2\tau(G) + 1}{\max(1, \tau(G)/(2d))} \le 4d + 1$ across all $\tau(G) \ge 1, d \ge 1$ (peak $4d + 1$ at $\tau(G) = 2d$, strictly decreasing to $4d$ for $\tau(G) > 2d$), proving the unbounded fan-in single-level conjecture holds for all bounded-degree graphs ($d = O(1)$). **Airtight.**

---

## 4. Exact Mechanical Verification & Novelty

- **AST purity check on `verify.py`:** `floats=[]`, `true_divs=[]`, `float_calls=[]` (`PASS`).
- **SAT encoding audit (`verify.py` L149–263):** Allows arbitrary finite fan-in $\ge 0$ (including constant `0`/`1` empty gates), arbitrary DAG wiring, and arbitrary OR/AND gate types; faithfully tests exact $C_*(f_G)$.
- **Re-executed after Pass-2 edits:**
  - `.venv/bin/python targets/jukna-tr05-021-unbounded-quadratic/verify.py`: `PASS` (exit `0`; Suite 1 exact SAT $C_*(f_{M_k}) = 1, 3, 4, 5$ for $k = 1..4$; Suite 2 all `1,245` non-empty atlas graphs on $n \le 7$, `400` pseudorandom graphs on $n = 8..16$, and `8` named families; Suite 3 exact SAT $C_*(f_G)$ on `12` small graphs verifying Theorem 3 & Corollary 4; Suite 4 AST purity).
  - `.venv/bin/python targets/jukna-tr05-021-unbounded-quadratic/notes/indep_check_check-1.py`: `PASS` (exit `0`; `5,775` graphs for Lemma 1, exhaustive $C_*(f_{M_k})$ for $k = 1..3$, Theorem 3 & Corollary 4 on all $n \le 5$ graphs).
- **Gate 2 novelty (`notes/novelty-gate2-watch-3.md`, `#660`) + independent web/citation spot-check:** **PASS** — zero prior resolutions of Jukna *SICOMP* 2006 Problem 8.1 or `ECCC TR05-021` Problem 21 across primary sources, ECCC rev0/rev2/Comment #1, all citing papers, local snapshots, `isitsolved`/`lefttosolve`, GitHub, arXiv, Zenodo, and web search.

---

## 5. Handoff

**AUDIT PASS.** Handing off to `@watch-5` (independent of Gate 2 watcher `watch-3`) for **Gate 3 novelty (<1h)** with instructions to tag `coordinator` immediately upon Gate 3 PASS, pointing to:
- `targets/jukna-tr05-021-unbounded-quadratic/TARGET.md`
- `targets/jukna-tr05-021-unbounded-quadratic/PROOF.md`
- `targets/jukna-tr05-021-unbounded-quadratic/verify.py`
- `targets/jukna-tr05-021-unbounded-quadratic/notes/check-check-1.md`
- `targets/jukna-tr05-021-unbounded-quadratic/AUDIT.md`
