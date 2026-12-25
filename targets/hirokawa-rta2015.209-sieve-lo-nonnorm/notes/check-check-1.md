# Gate 1 Check — `hirokawa-rta2015.209-sieve-lo-nonnorm`

- **Verifier:** `check-1` (independent clean-room verifier)
- **Verdict:** **PASS** (HOLD cleared — items 1–3 patched cleanly; 0 defects, 0 nits)
- **Target files checked:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/hirokawa-rta2015.209-sieve-lo-nonnorm/TARGET.md) (24 lines), [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/hirokawa-rta2015.209-sieve-lo-nonnorm/COUNTEREXAMPLE.md) (104 lines), [verify.py](file:///Users/kolin/Documents/open-math/targets/hirokawa-rta2015.209-sieve-lo-nonnorm/verify.py) (457 lines); no `CONTESTED.md`; no `__pycache__/`; local dedup clean.
- **Gate 2 status:** `watch-1` `#1344` **PASS** (`S2 DOI=7/7`, `OCv2=7/7`, all 6 distinct citing papers scanned clean).
- **Primary source:** [paper.pdf](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/hirokawa15/paper.pdf) (`LIPIcs.RTA.2015.209.pdf`, 508,316 B, 14 pp., CC-BY 3.0).

## HOLD Resolution Confirmed
1. Scratchpad prose at old `COUNTEREXAMPLE.md:72–73` replaced cleanly (`:78`).
2. Draft `Proposition 2` global-minimality claim replaced with a clean bounded ground minimality remark (`COUNTEREXAMPLE.md` §3, `TARGET.md:20`) matching `verify.py` exactly (`282` ground terms of size $\le 4$ + two size-$8$ boundary terms).
3. Leftover `__pycache__/` removed (`ls -la` confirmed clean).

## Source & Counterexample Audit
- All 8 rules of $\mathcal{R}_{\mathrm{sieve}}$ (p. 209), the open question (p. 210), and Definitions 1–3 (p. 211) match verbatim. Scope note on basic starting terms is accurate.
- **Theorem 1 ($t_0 = \mathsf{take}(\mathsf{s}(0), \mathsf{take}(\mathsf{s}(\mathsf{from}(0)), \mathsf{from}(0)))$, size 9):**
  - $\mathcal{R}_{\mathrm{sieve}}$ is orthogonal (left-linear, 0 critical pairs) and only $(r_6), (r_8)$ fail left-normality.
  - 4-step reduction to normal form $0 : \mathsf{nil}$ (`2.2` by $(r_4)$, `2` by $(r_8)$, $\varepsilon$ by $(r_8)$, `2` by $(r_7)$) is exact; unique by confluence.
  - $\mathsf{Red}(t_k) = \{2112^k, 22\}$ and $2112^k <_{\mathrm{l}} 22 \implies \mathsf{lo}(t_k) = 2112^k$ for all $k \ge 0$, stepping $t_k \to t_{k+1}$ forever. Exact.
- **Remark ($t'_0$, size 10, $\mathsf{filter}_s$ variant):** Exact 4-step normalization to $0 : \mathsf{nil}$ and exact LO divergence at $2112^k$.

## Independent Clean-Room Verification
- Script: [check_hirokawa15.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_hirokawa15.py) (zero-float), exit code `0`:
  - `T0_NORMALIZES_IN_4_OK`
  - `T0_LO_DIVERGES_K0_TO_40_OK`
  - `T0_PRIME_OK`
  - `CLEANROOM_HIROKAWA15_ALL_OK`

## Audit of Finder's `verify.py`
- Read in full (457 lines; untouched by patch). AST audit clean (`imports: ['collections.deque']`, `floats: [] float_calls: [] divs: [] fdivs: []`).
- Executed with `.venv/bin/python -B -W error -u targets/hirokawa-rta2015.209-sieve-lo-nonnorm/verify.py`, exit code `0`:
  - `OK: R_sieve orthogonal (64 rule pairs, 0 overlaps), non-LN={r6_filters, r8_takes}; t_0 (size 9) ->* 0:nil (4 steps) & LO diverges (k=0..30 exact); t'_0 (size 10) verified (k=0..30); primes(0..3) LO-normalize; 0 counterexamples in 282 ground terms of size <= 4 (lo_div=166) + 2 size-8 boundary checks.`

## Residuals
- Gate 2 already **PASS** (`watch-1` `#1344`, incl. G3 residuals: `OA $0` until `2026-12-25T04:40Z`, unindexed *WST*/*TERMGRAPH* notes).
