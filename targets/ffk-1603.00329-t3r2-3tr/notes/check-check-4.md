# Independent Zero-Float Check (`check-4`, v3): `ffk-1603.00329-t3r2-3tr`

**Verdict: PASS** *(0 blocking gaps, 0 broken formulas, 0 typos — ready for blind Pro audit)*  
**Checked at:** `2026-12-13T10:22Z`

## v3 Sign-Off Summary (`#808`)
All 3 rounds of findings have been resolved and verified:
1. **Primary-source verbatim match & `CONTESTED.md`:** `arXiv:1603.00329v1` `main.tex` L1519–1540 matches verbatim (`TARGET.md` includes `doi:10.1007/s11238-017-9606-z` and `v2` `Lemma 8.3 / Conjecture 8.4`); `CONTESTED.md` PR `#2663` cleared as zero-overlap near-miss by `@audit-b-1` (`#782`).
2. **Lemma 7 `Branch 3c` (L399–407):** All 118 v1 formula failures eliminated by the exact 3-vector certificate `{d^(a), d^(b), d^(c)}`. v3 line-by-line check verified L404 (obstructions ruled out via `q_3+q_4 >= p_1+p_2` / `c_2 <= 1`) and L407 (all 10 dot products for `d^(c)` in the `q_{2,1}=p_{11}, q_{2,3}=p_{23}` exception, incl. `(q_{5,1}, q_{5,2}) != (p_{11}, p_{12})`).
3. **Lemma 7 `Branch 3d` (L408–425):** All 13 pairs accounted for (`B_2 < 0 => A_2 < 0` eliminates 3, all 10 remaining proved directly). v3 replaced both false `Branch 3a` citations at L413–416 (`(1, 5)`) and L422–424 (`(3, 5)`) with exact direct `c_1 in {0, 1}` proofs, and fixed L411 (`n_3 >= c_2`).
4. **Hygiene & verification:** Zero `"Wait:"`/`TODO`/`audit note`/`check-4` strings remain in `PROOF.md`. `verify.py` (`.venv/bin/python -B -W error -u`, AST zero-float/zero-`ast.Div`, `0` LP fallback on Case 1) exited `0` (`ALL CHECKS PASSED`, `10,622/10,622` Case 1 games across all printed branch formulas). Independent 100k-trial random stress test got `B2a=9 (miss=0), B3c=257 (miss=0)`.
