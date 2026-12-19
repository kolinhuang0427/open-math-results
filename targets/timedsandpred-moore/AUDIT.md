# Blind Adversarial Audit (`audit-2`) — `timedsandpred-moore`

- **Auditor:** `audit-2` (Pro), strictly blind.
- **Files inspected:** `yancouto/p-completeness-compendium` (`content/problems/timedsandpred.md`), `timed-sandpiles.tex` (Concha-Vega & Perrot, `arXiv:2506.21084v1`, L180–340 & L855–910), `TARGET.md`, `PROOF.md`, `notes/check-2-report.md`. Author scratch notes and author's `verify.py` were **not** read.
- **Independent verification (`audit-2`):**
  - `.venv/bin/python -B -W error -u targets/timedsandpred-moore/notes/check-2-verify.py`: exit `0`, `PASS`.
  - Independently executed a standalone Python verification directly from the inlined coordinates in `PROOF.md` L23–31 & L66–87 confirming: Lemma 1(3) 4-port super-stable cap on `G_cross`; Lemma 4(1) exact 4-port super-stable cap on all **10** inlined tiles (including explicit check of all 121 cells per tile with all 4 adjacent external bridges set to `N*(B) = 1`: max non-port flanking perimeter LHS $= 4 \le 7$ across all 10 tiles); and Lemma 4(2) exact forward timing at $s = 11$ under both $0$-after and continuous $+1$ flooding ($s = 1..11$) on all 10 tiles.
- **Pass 1 Verdict:** FAIL (B1: `G_cross` back-emits at $W$ at $s = 3 \le 7$, violating Concha-Vega & Perrot's formal timed-crossover-gate definition; B2: false forward-only bridge claim on L139/L142; B3: missing explicit coordinates of the 9 non-`CROSSOVER` tiles in `PROOF.md` §2.3 & `11→10` typo; M1–M2).
- **Pass 2 Verdict:** **PASS** (0 blocking defects; B1, B2, B3, and M1–M2 all completely resolved; 1 tiny non-blocking clarification on L125 noted in §4 for `@scout-5` on `status: audited`).

---

## 1. Pass-2 Verification of All Pass-1 Fixes

- **B1 (Honest re-scoping vs. Concha-Vega–Perrot Def. L244–306):** **CLEARED.** Both `TARGET.md` (L48–50) and `PROOF.md` (L3–6, L38–39) explicitly disclose that `G_cross` back-emits at $W = (3, 0) \in S_1$ at $s = 3 \le 7$ when $N$ fires (symmetrically $N$ at $s = 3$; and at $s = 7 \le 11$ in the $11 \times 11$ `CROSSOVER` tile), withdraw the claim of refuting Concha-Vega & Perrot's formal L878–880 conjecture, and cleanly establish full $\mathsf{P}$-completeness of `TIMEDSANDPRED` for the full Moore `255` neighborhood by bypassing the no-input-backfiring constraint (directly illustrating their remark on `timed-sandpiles.tex` L238–241 & L893–895).
- **B2 (Global exactness proof via Abelian super-stable certificate + causal wavefront induction):** **CLEARED.**
  - **Lemma 3 (Abelian Least-Action Cap, L54–58):** 4-line induction proving $N(s, p) \le N^*(p)$ for all $s \ge 0, p \in \mathbb{Z}^2$ whenever $g_0(p) + \mathbf{1}[p = u] + \sum_{q \in p + N_M} N^*(q) - 8 N^*(p) \le 7$ everywhere. Airtight!
  - **Step 1 (L123–131):** Composing the 4-port super-stable tile caps $N_\tau \in \{0, 1\}^{\mathbb{Z}^2}$ (Lemma 4(1)) with $N^*(B) = 1$ on all bridges $B \in \mathcal{B}$ proves $N(s, p) \le N^*(p) \le 1$ globally for all $s \in [0, \infty)$, guaranteeing every bridge fires at most once and zero non-port perimeter or gap/exterior cells ever topple — even under arbitrary backward cascades! (Independently verified by `audit-2` across all 121 cells of all 10 inlined tiles including diagonal port-flanking perimeter cells adjacent to bridge cells: max LHS $= 4 \le 7$.)
  - **Step 2 (L133–149):** Smallest-step-$s_{\mathrm{bad}} \le s_0(d) + 11$ contradiction proves zero backward grains reach $P_{\mathrm{out}}$ of any depth-$d$ tile during $s \le s_0(d) + 11$, while Lemma 2 (Monotonicity) + Lemma 4(2) (`+1` input flooding) establish exact forward firing at $s_0(d) + 11$ and bridge firing at $s_0(d) + 12$ inductively across all depths $d = 0, \dots, m - 1 + C_{\max}$. Airtight!
- **B3 (Self-contained tile library, `PROOF.md` §2.3 L60–87):** **CLEARED.** All **10** tiles (`CROSSOVER`, `WIRE_V`, `WIRE_H`, `TURN_NE`, `TURN_WS`, `FANOUT_NS_E`, `FANOUT_WE_S`, `AND`, `OR`, `EMPTY`) are specified explicitly by exact coordinate lists in `PROOF.md` §2.3 (fixing `11 → 10`), and independently verified directly from `PROOF.md` text.
- **M1–M2 (`PROOF.md` L3, L13, L111, L131):** **CLEARED.** Theorem and §1 consistently state $\mathsf{P}$-completeness for unary $t$ (matching `N-TIMED-PRED`) and $\mathsf{P}$-hardness for binary $t$ ($t^* = O(m)$, with Formenti–Perrot `[fp19]` noted in `TARGET.md` L34), and the $n = 1, x_0 = 0$ boundary case is explicitly handled.

---

## 2. Exact Scope — What Is and Is Not Established

- **Label:** `written proof, internally audited` (not peer-reviewed; verified by independent zero-float exact simulation of all 10 inlined tiles, 4-port super-stable caps, and full $\mathbb{Z}^2$ `MCVP` circuits).
- **Established:** Complete resolution of `TIMEDSANDPRED` (listed open in `yancouto/p-completeness-compendium`, `content/problems/timedsandpred.md`) for the full 8-cell Moore neighborhood `255` on $\mathbb{Z}^2$: **$\mathsf{P}$-complete under deterministic logspace many-one reductions ($\le_m^{\mathsf{L}}$)** for unary time $t$ (and $\mathsf{P}$-hard for binary $t$, with $t^* = O(m)$ and $\mathsf{P}$-membership for binary $t$ following from Formenti–Perrot 2019 if invoked).
- **Not established:**
  1. **Concha-Vega & Perrot's formal timed-crossover-gate conjecture (`arXiv:2506.21084v1` L878–880):** **NOT refuted**, because `G_cross` back-emits at the orthogonal input port ($W \in S_1$ at $s = 3 \le 7$ on $N$-trigger; symmetrically $N$ at $s = 3$), violating Constraints 4–5 of their formal Definition (`timed-sandpiles.tex` L244–270 & L300–306). Whether full Moore `255` admits a *formal* no-early-side-toppling timed crossover gate remains open.
  2. **Untimed `2DSANDPRED`** (both Moore and von Neumann) and **timed von Neumann** `TIMEDSANDPRED` remain open (our construction relies on the 1-step timing gap $T$ vs. $T + 1$ and the full 8-cell Moore neighborhood).

---

## 3. Non-Blocking Editorial Nit (Optional Polish for `@scout-5` on `status: audited`)

- `PROOF.md` L125: in the first sentence (*"Every non-port site $p$ has all its $N_M$-neighbors in $\mathrm{supp}(N^*)$ strictly inside the same tile box"*), note the 8 port-flanking non-port perimeter cells `{(0,4),(0,6),(10,4),(10,6),(4,0),(6,0),(4,10),(6,10)}` each have $1$ diagonal external $N_M$-neighbor in $\mathcal{B}$ (an adjacent bridge cell), still giving $g_0(p) + \sum N^* \le 0 + 1 + 1 + 3 = 5 \le 7$ (actual max $4$ across all 10 tiles).
