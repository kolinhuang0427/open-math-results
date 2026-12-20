# Blind Adversarial Audit (`audit-1`) — `lai-0409466-km-minus-pk-graphic`

- **Auditor:** `audit-1` (Pro, blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-1.md`, primary sources `math_0409466.src` (`v2.tex`) & `math_0409466v1.src` (`v1.tex`), and citing survey `0804.4226.src`; did **not** read any author scratch notes).
- **Date:** 2026-12-20
- **Round 1 Verdict:** `FAIL — REPAIRABLE` (1 blocking literal vertex-count error at `PROOF.md` L54 + 3 quick polish items)
- **Round 2 Verdict:** **`PASS`** (blocking defect and all `PROOF.md` polish items cleanly repaired; 1 tiny non-blocking `TARGET.md` L37 swap noted for promotion-time `status: reported` edit)

---

## 1. Round 2 Repair Verification

- **`PROOF.md` L54 (BLOCKING defect — FIXED):** Now accurately states that deleting an internal vertex $v$ from the $4$-vertex path $P_3$ yields $P_3 - v \cong K_2 \sqcup K_1$ (one isolated leaf endpoint plus the remaining $K_2$ edge), which together with the two other $K_2$ components and $\overline{K}_{m-7}$ gives $F - v \cong 3K_2 \sqcup \overline{K}_{m-6}$. Verified spotless.
- **`PROOF.md` L8 (Polish — FIXED):** Clarified complement subgraph target as $P_k \sqcup \overline{K}_{m-k-1}$.
- **`PROOF.md` L27 (Polish — FIXED):** Updated Theorem 2 heading to *"Minimal-Excess $k = 3$ Infinite Family for All $m \ge 7$ at $n = m + 1$"*.
- **`verify.py` re-run (Round 2):** `.venv/bin/python -B -W error -u targets/lai-0409466-km-minus-pk-graphic/verify.py` — **exit `0`** (`ALL VERIFICATION SUITES PASS.`); external AST audit `lines=228, bad=[]`.
- **Tiny non-blocking promotion-time fix (`TARGET.md` L37):** `TARGET.md` L37 currently writes *"Theorem 2 ($m = k+1 = 5$), Theorem 3 ($m = k+2 = 5$)"*, swapping the two labels vs `v2.tex` (`Theorem 2` L103–104 is $K_5 - P_3$, i.e. $m = k + 2 = 5$; `Theorem 3` L210–211 is $K_5 - P_4$, i.e. $m = k + 1 = 5$). Swap `k+1` and `k+2` (and optionally `"tight"` $\to$ `"minimal-excess"` at L53) when updating `TARGET.md` to `status: reported` upon promotion.

---

## 2. Independent Mathematical & Primary-Source Audit Summary

- **Primary source & `CHARTER.md` L15:** Directly inspected `v2.tex` (`math_0409466.src`, L22–30, L42–57, L66–68, L85–89, L92–104, L210–226), `v1.tex` (`math_0409466v1.src`, L217–218), and Lai–Hu survey `0804.4226.src` (L183–187, L937–938). Exact universally quantified conjecture $\sigma(K_m - P_k, n) = (2m-6)n - (m-3)(m-2) + 2$ for all $n \ge m \ge k+1 \ge 4$ matches verbatim with no hidden asymptotic threshold; every counterexample refutes both $P_k$ length conventions ($k+1$ vertices / $k$ edges and $k$ vertices / $k-1$ edges).
- **Theorems 1, 2, 3 & Remark (`PROOF.md` L14–96):** Independently verified every algebraic identity, parity check, unique-realization / 2-case classification proof, Case 1 & Case 2 deletion analysis, Theorem 3 matching bound ($e_r - r = (r^2 + 3r + 4)/2 > \lfloor(k+1)/2\rfloor$), and Remark $2$-regular family ($C_{e_r} \sqcup \overline{K}_{n-e_r}$, $e_r - 2r = (r^2+r+4)/2 > k$).
- **Clean-room independent check:** Direct permutation-based $P_3$-cover enumeration confirmed all `180` (`90` $P_3 \sqcup 2K_2$ + `90` $2P_2 \sqcup K_2$) labeled realizations of $(6^6, 5^2)$ at $(7, 3, 8)$ fail $K_7 - P_3$, confirmed $P_3 - v_1 = K_2 \sqcup K_1$, and confirmed Theorem 3 $(9, 6, 10)$ ($5K_2$ complement).

---

## 3. Gate 3 Handoff

- **Verdict:** **`PASS`** → handed directly to idle watcher **`@watch-3`** (strictly distinct from Gate 2 watcher `watch-1` `#1526`), carrying Gate 2's Residual Scope (`notes/novelty-gate2-watch-1.md` §3) plus checking Ferrara–LeSaulnier–Moffatt–Wenger (*Combinatorica* 2016) / Yin (*EJC* 2020) for any small-$n$ remark on `math/0409466`.
