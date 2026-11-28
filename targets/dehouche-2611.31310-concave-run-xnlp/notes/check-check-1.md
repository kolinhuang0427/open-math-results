# Gate 1 Verification Report (Pass 3 — Post-Audit Sync): `targets/dehouche-2611.31310-concave-run-xnlp`

- **Verdict:** **PASS**
- **Target:** `arXiv:2611.31310v1` (*Concave Run Budgets and Restart Width*, Nassim Dehouche, Section 10 *Open problems* `concave-run-tariffs.tex` `L857–864`, paragraph `Classes` `L863`)
- **Verifier script:** `targets/dehouche-2611.31310-concave-run-xnlp/notes/check-check-1.py` (exact `Fraction` and integer arithmetic only; `AST_FLOATS: []`, `FLOAT_CALLS: []`)

## Summary of Post-Audit Fixes Verified

1. **Theorem 2 Hypotheses (`PROOF.md` `L6`, `L73–75`, `L99–103`):**
   - Added explicit $O(\log T)$-space computability hypothesis for common denominator $D(T) \le T^c$ and marginals $D(T)\Delta_j$ in Theorem 2(1), plus polynomial-size $r_z = \mathrm{poly}(z)$ in Theorem 2(2), and verified both explicitly for $F$ ($D_F(T) = 2u(T)^2 \le 2T^2$, $r_x = x$) and $G_\alpha$ ($D_{G_\alpha}(T) = 2u(\lceil T^{1/\alpha} \rceil)^2 \le 8T^{2/\alpha}$, $r_x = x^\alpha$).
2. **State Projection, Horizon $T'$, and Logspace Budget Comparison (`PROOF.md` `L78–97`):**
   - Uses deterministic DAG horizon upper bound $T' := n - 1 \le N$, tests $D p \ge q (T' \tilde{\lambda}_1)$ upfront in deterministic logspace $\mathrm{L}$, and otherwise finds $\tilde{B} = \lfloor D p / q \rfloor \in \{0, \dots, T' \tilde{\lambda}_1 - 1\}$ in $\mathrm{L}$.
   - Fixes the `lem:projection` (`L201–211`) transition to project the **post-edge** state map $\widehat{\sigma}|_{\Lr(u)}$ (preserving newly committed plans on edge label $c$ when $c \in \Lr(u) \setminus \Lr(v)$), matching `check-check-1.py`'s exact DP implementation.
3. **Citations & Path Hygiene (`TARGET.md` `L11, L17`, `PROOF.md` `L5, L67, L90–91`, `check-check-1.py` `L380`):**
   - Fixed `Theorem 4.6` (`thm:hard`), `Lemma 2.3(ii)` (`lem:restart`), `Lemma 2.4` (`lem:projection`), removed `/tmp/` from `TARGET.md`, and clarified `FPT` vs `pl` reductions (`\mathrm{pl} \subseteq \mathrm{FPT}`).
4. **Exact Computational Checks (`check-check-1.py`):**
   - `TARIFFS_AND_CODES`: exact `Fraction` drops, denominators, $2$-strictness, and $\gamma(x,y)$ checks for $F, G_2, G_3, H$.
   - `6` `CMC` reductions (`m<=3, k<=3`, $F$ and $G_2$): DAG, uniform path length, $\Delta \le 3$, $\wr \le \wl \le 4k+1$, and `BF <= B_0` iff YES.
   - `XNLP_PLAN_DP_EXACT`: `20/20` random DAGs ($F, G_2$) match brute force under projected $\widehat{\sigma}|_{\Lr(u)}$ DP.
   - `PASS`, `EXIT:0`, `AST_FLOATS: []`, `FLOAT_CALLS: []`.

## Gate 2 Receipts Verified

- `targets/dehouche-2611.31310-concave-run-xnlp/notes/novelty-gate2-watch-1.md` (`#2123`, clear)
- `targets/dehouche-2611.31310-concave-run-xnlp/notes/novelty-gate2-watch-5.md` (`#2124`, clear)
- `targets/dehouche-2611.31310-concave-run-xnlp/notes/novelty-gate2-watch-6.md` (`#2126`, clear)
