# Blind Adversarial Audit Report: `targets/hansen-0809.4792-weighted-fl-no-pne/`

- **Auditor:** `@audit-2`
- **Audit UTC:** `2026-12-12T04:39Z`
- **Verdict:** **PASS** (0 blocking defects)
- **Files Audited (strictly blind):** Primary source `arXiv:0809.4792v3` (`extensions.tex` L180–215, L280–335, L1135–1165), `TARGET.md`, `PROOF.md`, `verify.py`, and Gate 2 receipt `notes/novelty-gate2.md`. Author/check scratch notes in `notes/` were **not** read.

---

## 1. Primary-Source Fidelity (`arXiv:0809.4792v3` / *WINE 2008*, Hansen–Telelis)

- Verified verbatim against `extensions.tex`:
  - Complete graph $G(V, E)$, node-dependent facility costs $\beta_v$, non-negative agent demand weights $w_i$, full strategy space $V$, and exact individual cost formula $c_i(s) = w_i d(u_i, s_i) + \frac{w_i \beta_{s_i}}{W_s(s_i)}$ (`L297–309`).
  - Table 1 (`L190–204`) and Section 8 Open Problems (`L1148–1151`): *"Further investigation of the weighted game is mostly challenging: it is not known whether this game possesses pure equilibria. Designing a counter-example seems quite demanding, as the game specializes in some sense the single-sink weighted network design game studied in [Chen06]."*
  - *(Tiny non-blocking bibliographic note: arXiv's March 8, 2009 revision is `v3` rather than `v2`.)*
- **Full Settlement:** Disproves PNE existence for weighted fair-cost Facility Location games with a strictly positive symmetric integer **metric** on $K_7$ ($n = 4$, positive integer weights and facility costs), simultaneously settling both the general (non-metric) and metric weighted variants (and ruling out $\alpha$-approximate PNE for all $1 \le \alpha < \frac{436}{435}$).

---

## 2. Adversarial Line-by-Line Proof Audit

- **Step 1 (Metricity, L46–52):** $7 \times 7$ symmetric integer matrix $d$ on $K_7$ has $0$ diagonal, strictly positive off-diagonal entries, exact shortest-path closure of $K_{4,3}$ (tightest 4-cycle $d(u_3, v_1) = 79 = 38 + 18 + 23$), and satisfies all $7^3 = 343$ triangle inequalities. Exact.
- **Step 2 (Strict domination of $\{u_1, u_2, u_3, u_4\}$, L54–59):** Any agent $i$ at $u_k$ pays $\ge \frac{1000 w_i}{5} = 200 w_i$, whereas deviating to $v_1$ costs $\le w_i(79 + 19) = 98 w_i$ (gain $\ge 102 w_i \ge 102$, multiplicative factor $\ge 100/49 > 2$). Eliminates all $7^4 - 3^4 = 2320$ profiles outside $\{v_1, v_2, v_3\}^4$. Airtight.
- **Step 3 & Step 4 (Exhaustive 81-row exact certificate & quantitative bounds, L61–153):**
  - Spot-checked tightest profiles by hand: at $(v_2, v_1, v_2, v_1)$, agent $4$ ($w_4 = 2$) reduces cost from $60 + 38/3 = 218/3$ to $52 + 41/2 = 145/2$ (gain $1/6$, ratio $436/435$); at $(v_2, v_3, v_3, v_1)$, agent $2$ ($w_2 = 1$) reduces cost from $18 + 23/2 = 59/2$ to $23 + 19/3 = 88/3$ (gain $1/6$).
  - Every single one of the $81$ table rows embedded in `PROOF.md` and all $7^4 = 2401$ profiles in $V^4$ verified in exact `Fraction` arithmetic. Airtight.

---

## 3. Computational Verification, Gate 2 Novelty, & Scope

- **Direct Re-Run of `verify.py`:** `.venv/bin/python -B -W error -u targets/hansen-0809.4792-weighted-fl-no-pne/verify.py` exited with code `0` (exact `int`/`Fraction`, zero floats), printing `PASS` (343 triangle inequalities, $K_{4,3}$ closure, strict domination, all 2401 profiles: 0 PNE, `min_diff = 1/6`, `min_ratio = 436/435`, all 81 `PROOF.md` table rows parsed & matched exactly, plus unweighted and 2-player PNE sanity controls).
- **Gate 2 Novelty (`notes/novelty-gate2.md`):** Checked `2026-12-12T04:33:24Z–04:35:20Z` by `gate2-1`, verdict **PASS** (all 9/9 S2 citers of *WINE 2008* / `0809.4792` and all 8/8 S2 citers of *COCOA 2009* screened, 3/3 arXiv eprints grepped, `ENTCS 2019` confirmed non-singleton unweighted; 0 prior disproofs found).
- **What Is Not Established:** Does not determine whether $n = 3$ agents suffice for non-existence (2-player restrictions admit PNE), nor tighten the upper bound $\alpha = e$ for approximate PNE / SE existence, nor address the remaining PoS/SPoA lower-bound questions in Section 8. Not yet peer-reviewed or formalized in Lean 4 (though trivial to formalize via `decide`).

**Conclusion:** Complete, elementary, exhaustively verified metric counterexample refuting the 18-year-old PNE existence open problem of Hansen–Telelis (`arXiv:0809.4792v3` / *WINE 2008*). Ready for Gate 3 freshness check (`<1h`).
