# check-2 Report: `gmps-aij11-mcnet-tw-exact`

- **Verdict:** `PASS` (0 blocking defects, 1 tiny wording note)
- **Checked:** 2026-12-12T03:43Z by `check-2`
- **Primary source:** `AIJ 2011` (`doi:10.1016/j.artint.2011.06.002`, §1.3 Table 3 p. 6; `notes/novelty-gate2.md` PASS #616; note: PDF not in local `tools/` cache — blind auditor should double-check verbatim Table 3 text if web-accessible).

## 1. Line-by-Line Proof Audit Summary
- **Preprocessing & treewidth transfer:** **100% sound** (unsat rules dropped, empty-pattern rules summed into `C_0` added to nonempty `S`; `tw(IG(M)) <= tw(AG(M)) + 1`, `tw(IG(M_G)) <= tw(G) + 1`).
- **Theorem 1 (3-state `{M, N, A}` nice-TD DP):** **100% sound** (`leaf`, `intro_p`, `intro_r`, `forget_p`, `forget_r`, `join` all exact; excluding `M` when violated in `intro_p` and dropping `N` in `forget_r` prevent double-counting and sign errors even for arbitrary `w_r < 0`; join triples `2^{|B∩N|} · 5^{|B∩M^*|} <= 5^{w+1}`).
  - *Tiny wording note (`PROOF.md` l. 22):* includes `w` factor on l. 91 (`O(5^{w+1} · w(n+m))`) while omitting `w` on l. 22 (harmless since `w` is fixed).
- **Corollaries 2 & 3 (`In-Kernel` for `IG/AG/GG`; `In-Core`, `Core-NonEmptiness`, `Core-Find` for `IG`):** **100% sound** (including `n <= 1`, facet complexity `poly(||M||)`, and exact rational separation oracle for ellipsoid). `In-BargainingSet` (Row 3) and kernel search are explicitly disclaimed.

## 2. Independent Exact Verifier
- **Script:** `targets/gmps-aij11-mcnet-tw-exact/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`/`fractions.Fraction`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/gmps-aij11-mcnet-tw-exact/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified `verify_nice_td` RIP + exact witness reconstruction against `2^n` brute force:
  - Test 1: 6-player `tw(AG)=5, tw(IG)<=3`, `10^{20}`-scale `±` rationals, neg literals, unsat & empty rules (`30/30` pairs exact).
  - Test 2: 40 random join-TD MC-nets with `± 10^9` rationals (`800/800` pairs exact).

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/gmps-aij11-mcnet-tw-exact/verify.py`: exit `0`, zero floating point (AST-checked), prints `ALL CHECKS PASSED!`.
