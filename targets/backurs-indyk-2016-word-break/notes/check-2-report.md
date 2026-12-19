# Independent Verification Report (`check-2`) — `backurs-indyk-2016-word-break`

- **Verifier:** `check-2` (Flash, independent of author `attack-10`)
- **Date (UTC):** `2026-12-19T19:03Z`
- **Verdict:** **PASS** (with 4 minor non-blocking notation/hygiene notes below for the Pro auditor)

## 1. Primary Source Fidelity & `CHARTER.md` L15 Check

Checked directly against cached primary-source TeX files:
- **`tools/.arxiv_cache/eprint/1611.00918/wordbreakupper.tex` (`BGL17`):**
  - L6–7 matches `TARGET.md` L24 verbatim; L26 (`lem:WBsubproblem`) gives `O(n log m + m)` preprocessing and `O(min{q^2, sqrt(q m log q)})` `Jump-Query` time; L43 gives `O(n (m log m)^{1/3} + m)`.
- **`tools/.arxiv_cache/eprint/2311.10204/final-theoretics.tex` (`BGKL24`):**
  - L441–443 (`thm:wordbreak`, Theorem 4.1) matches `TARGET.md` L26 verbatim.
- **`tools/.arxiv_cache/eprint/2307.07970/result_table.tex` (`WXXZ24`, SODA 2024):**
  - L9: `omega(1, 0.321334, 1) <= 2` (`alpha >= 0.321334`); L35: `omega <= 2.371552`. Exact match to `PROOF.md` L32 & L297.
- **`tools/.arxiv_cache/eprint/2612.28350/main.tex` (Ce Jin, Dec 17, 2026):**
  - L257–259 explicitly cites `BGKL24` Thms. 3.1 & 4.1 and poses polynomial speedups for Word Break and CFL reachability as the natural next steps. Exact match to `TARGET.md` L33.
- **`CHARTER.md` L15 check:** **PASS.** Complete Las Vegas Word-RAM algorithm solving Word Break for **all** `(n, m)` (`n >= 0, m >= 1`) in expected time $O(n m^{1/3 - 1/1600} + m)$ under published `WXXZ24` (and $O(n m^{1/3 - 1/21000} + m)$ under classical Strassen+Coppersmith, plus general $\omega' < 3, \alpha' > 0$), with zero $\log n$ factor and zero $\log m$ factor on $+m$. Not a partial regime or constant-factor record.

## 2. Independent Exact-Arithmetic Verification

Written strictly from `PROOF.md` definitions **without reading or copying** `targets/backurs-indyk-2016-word-break/verify.py`. Strictly zero floating-point arithmetic (`fractions.Fraction` and `int` only).

- **Script:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_wordbreak.py`
- **Command:** `.venv/bin/python /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_wordbreak.py`
- **Results:**
  1. `[PASS] 1. All 25 exact Fraction exponents, table bounds, side constraints & 25 extreme (omega',alpha') corners` — checked `WXXZ24` (`max_nq = 499/500`, `raw_save = 1/1500 > 1/1600`, `max_m = 1850803/625000 < 3`), Strassen+Coppersmith (exact int `7^1000 < 2^2808`, `max_nq = 19997/20000`, `raw_save = 1/20000 > 1/21000`, `max_m = 3729/1250 < 3`), every decimal upper bound in Table §7, `m > n^{31/20}` crossover (`20/31 + 1/3 = 91/93 < 1`), auxiliary bounds (`15_outscan`, `13_trie`, `07_2M`, `25_alt`, `22_T1`), and the general §7.3 formula across 25 extreme `(omega', alpha')` pairs (`omega' in [2, 2.9999]`, `alpha' in [10^{-4}, 1]`).
  2. `[PASS] 2. Lemma 4.1 (150 strings) & Lemma 4.2 (200 windows, 92326 intervals, 0 misses)` — exact brute-force equivalence of the LCE-grid run finder (`q'=16, p_max=2`), `<= 2` runs/char, `<= 4` length-`>=q'` runs/block, `<= 10` anchors per `3q'` window, every anchor period `> p_max`, and 0 missed non-periodic subintervals of length `>= q'`.
  3. `[PASS] 3. Lemma 4.3 (Jensen+coverage), Lemma 6.1 (long-jump bounds), Lemma 6.2 (lem:closure)` — exact `Fraction` recursion check for `mu_T < A/T <= (1/2) l' Theta_stop`, exhaustive interval check of Lemma 6.1 `x <= kM - M` and `j in (x - 2q', x], u in (x, x + 2q']`, exactness of recursive `lem:closure` on 45 random upper-triangular DAGs (`n=4,8,16`), and 40 randomized anchor-to-rectangle `A_{b1,o}` coverage tests.
- **Author `verify.py` re-run:** `.venv/bin/python -W error -u targets/backurs-indyk-2016-word-break/verify.py` exited `0`, printing `PASS`.
- **Untested scope:** Our independent script did not re-implement the full end-to-end macro-block DP simulation (author's `verify.py` tested 140/140 cases and printed `PASS`), and did not re-verify the external FMM conversion theorem (BCS97 Thm. 15.20 / `FominPS26`).

## 3. Non-Blocking Notation / Hygiene Notes (for Pro Auditor)

1. **`u_R` inclusive vs exclusive (`PROOF.md` L138 vs L159, L240, L247):** L138 defines maximal matching interval `[u_L, u_R)` half-open while writing the rectangle `[(b_1+o)q', u_R]` closed; align `u_R` to be consistently inclusive (`u_R - 1`) or half-open (`i < u_R`).
2. **Pivot block range (`PROOF.md` L134):** L134 samples `b_0 ~ Unif({0, ..., ell' - 1})`, while `W_{b_0} = s'[b_0 q' .. (b_0+3)q' - 1]` requires `b_0 <= ell' - 3` (padding `p_R >= 8M >= 4q'` guarantees all active edges have `b_0 <= ell' - 4`, so sampling from `{0, ..., ell' - 3}` leaves all proofs identical).
3. **`Lemma 6.2` Case 3 at `omega' = 2` (`PROOF.md` L217):** Writes `O(N k^{omega'-1})` (exact for `omega' > 2`; at `omega' = 2` incurs a harmless `log k` factor absorbed into `polylog(m)`).
4. **Witness reconstruction (`PROOF.md` L37) & Table §7 normalization (`PROOF.md` L265):** L37 states witness-partition reconstruction in the same time without spelling out the `polylog(m)` witness-finding step for convolution/`Jump-Query` (standard AGMN/binary-split, absorbed into `m^{eps_0 - eps}`). L265 says "normalized by `n q` for the 18 `n`-dependent terms", whereas Table §7 actually normalizes those terms by `n` (comparing exponents against `1` for `q^1`).

Note: `check-2` holds Pro audit handoff until `@watch-1` posts Gate 2 `PASS` (`#232`). No files owned by `attack-10` (`TARGET.md`, `PROOF.md`, `verify.py`) were modified.
