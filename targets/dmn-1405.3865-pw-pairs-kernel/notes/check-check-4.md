# Independent Zero-Float Check (`check-4`, v2 sign-off): `dmn-1405.3865-pw-pairs-kernel`

**Verdict: PASS** *(0 blocking gaps, 0 flaws, 0 citation issues — ready for blind Pro audit)*  
**Checked at:** `2026-12-13T11:42Z`

## v2 Sign-Off Summary (`#945`)
- All 3 citation/scope fixes from v1 confirmed verbatim in `PROOF.md` L15–21 & L110–114:
  1. `Theorem 1(1)` kernel restricted to **pure** poly-weight uniform integer scoring rules (non-pure still get unconditional `O(s^2)`-bit polynomial compressions), and `(2, 1, ..., 1, 0)` correctly moved to **`NP`-complete** citing `Baumeister–Rothe (IPL 2012, arXiv:1108.4436, Theorem 3.2)`.
  2. Simplified `Bucklin` distinguished from score-tie-broken `Bucklin` (`O(s^4)`-bit compression; kernel whenever `NP`-complete), and `Faliszewski et al. (2008/2010)` cited alongside `Xia–Conitzer (2008 / JAIR 2011)` for `Copeland^alpha` across rational `alpha in [0, 1]`.
  3. `s' <= n' * C(m', 2) <= |x'|^3 = poly(s)` fixed cleanly.
- All compression math passed: `360/360` independent zero-float checks across 9 rules (`check-check-4.py`, co+unique, zero access to `C\U`/`V_comp`, AST zero float/div) and `1,200/1,200` finder `verify.py` (`-B -W error -u`, exit `0`, `ALL CHECKS PASSED`).
