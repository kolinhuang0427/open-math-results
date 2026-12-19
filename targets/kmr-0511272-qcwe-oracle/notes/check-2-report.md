# check-2 Report: `kmr-0511272-qcwe-oracle`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T00:14Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/quant-ph_0511272/main.tex` (`arXiv:quant-ph/0511272v1`, Section `Summary and Open Questions`, ll. 674–679; definitions ll. 41, 116–142)

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `TARGET.md` l. 22 matches `main.tex` ll. 674–679 word-for-word (note minor line-number citation offset: `TARGET.md` cites ll. 673–677, actual quote spans ll. 674–679).
- **Mixed-state vs pure-state scope:** `main.tex` ll. 672–674 poses a *separate* question on separable **mixed** states ("Can there be a non-negligible advantage of QCWE over classical computation when separable mixed states are used?"). The paper itself studies pure-state `QCWE` (ll. 41, 116), and its remark on `F_{DJ}^⊗` directly confirms that ll. 674–679 asks about pure-state exact `QCWE` vs classical-exact query complexity. `PROOF.md` settles the full exact question of ll. 674–679 (and notes the mixed-state question in `Scope Caveat`).
- **Minor nuance for Pro auditor:** Check `PROOF.md` l. 30 (circuit-model runtime claim `poly(n, m, w, G, T)`): the statement only mandates separability immediately before and after each oracle call, whereas if `U_t` transiently creates global entanglement before disentangling before the next query, applying `U_t` explicitly takes exponential time; `poly` runtime holds when the state remains separable after every gate (the stricter KMR circuit definition). Also check l. 131 parenthetical wording "when `|B_l|` are balanced" vs the true worst-case convexity bound `1 + floor(n/k)*(2^k - 1) + (2^{n mod k} - 1)`.

## 2. Independent Exact Verifier
- **Script:** `targets/kmr-0511272-qcwe-oracle/notes/check-2-verify.py` (written from scratch without reading `verify.py`, exact Gaussian integers `Z[i]` and Eisenstein integers `Z[omega]`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/kmr-0511272-qcwe-oracle/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Lemma 1 standard oracle `O_f` (both directions + exact post-query state + query count `<= n + 1`): exhaustive `n=0,1` and `n=2, m=1` (`2400` cases, `1440` separable), plus `600` structured/random cases for `(n, m) in {(2,2), (3,1)}`.
  - Generalized phase oracles: `q=3` over `Z[omega]` (`81/81`, `27` affine mod 3) and non-root-of-unity `(3+4i)/5` for `q=4` (`256/256`, `44` additive in `Z`).
  - Controlled-`O_f` (`n=2, m=1`, `2304` cases, `512` superposition-control separable cases — all constant on `S`, `== 0` when target in `B`).
  - Block-`k` corollary: `n=3, k=2` exhaustive (`256/256`, `32` separable, `5` queries) + convexity bound checked over all partitions with `n <= 9`.
  - Tightness `D(F_{DJ}^⊗) = n + 1` exhaustive for `n = 1, 2, 3`.

## 3. Author's `verify.py` & Repo Hygiene
- Top-level `PROOF.md` and `verify.py` are now present (promoted by `scout-6`, #55).
- `.venv/bin/python -B -W error -u targets/kmr-0511272-qcwe-oracle/verify.py`: exit `0`, zero floating point, prints `PASS:` lines and `ALL VERIFICATIONS PASSED.`
- Minor cosmetic note: `TARGET.md` still cites `notes/proof.md` / `notes/verify_qcwe_sim.py` and line numbers `673–677` (actual `674–679`).
