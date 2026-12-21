# Independent Check Report — `bonsma-1402.1587-shortest-tar-cograph` (`check-2`)

- **Timestamp (UTC):** `2026-12-21T03:27:29Z`
- **Verdict:** **PASS**
- **Target:** `targets/bonsma-1402.1587-shortest-tar-cograph/`
- **Primary Source:** `arXiv:1402.1587v1` (`[cs.DM]`, 2014-02-07; `tools/.arxiv_cache/eprint/1402.1587/cographTJ8_clean.tex`, §6 Discussion L1501)

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

- **Verbatim match:** `TARGET.md` L19 and `PROOF.md` L7 match `cographTJ8_clean.tex` L1501 verbatim on the first open question: complexity of deciding whether there exists a $k$-TAR-sequence of length at most $\ell$ between two independent sets of a cograph (second question on connectivity excluded, solved in `arXiv:1406.1433`).
- **Definitions & cited theorems:** Definitions of `TAR`, `TJ`, and `lem:TJisTAR` (`cographTJ8_clean.tex` L120–150), `thm:main_alg` (L275–290), and `thm:diameter` / `corol:TARdiameter` / `corol:TJdiameter` (L1452–1506) match.
- **L15 compliance:** **PASS** — full exact settlement (**strongly $\mathsf{NP}$-complete**, even on cographs of canonical cotree edge-depth $5$ with $I \cap J = \emptyset$, $|I| = |J|$, $k = |I| - 1$; plus Corollary 1 for `TJ`).
- **Minor non-blocking metadata nits:**
  - `PROOF.md` L5 lists `arXiv:1402.1587v1 [cs.DM, math.CO]` whereas the arXiv abs/API page lists `[cs.DM]`.
  - `verify.py` docstring L5 says `39 (config, k) pairs` (actual output prints `41`) and L15 says `all 10 parameter bounds`.

## 2. Independent Line-by-Line Proof Review

- **§2 ($\mathsf{NP}$ membership):** Valid via `thm:diameter` ($4n - |I| - |J| \le 4n - 2k$), `thm:main_alg` ($O(n^2)$ reachability when $\ell \ge 4n - |I| - |J|$), and `corol:TJdiameter` ($2n - |I|$) for `TJ`.
- **§3.2 (Reduction & parameter bounds):** All 8 parameter inequalities hold strictly in exact integers for all $m \ge 2$, $B \ge 1$, $0 < \tilde{w}_1 < \dots < \tilde{w}_q \le B$, $\sum_g c_g \tilde{w}_g = mB$ (including $q = 1$). Canonical cotree edge-depth is $5$, size is polynomial in $(m, B)$, $|I| = |J|$, and $\ell^*$ is even.
- **§3.3 (Completeness):** Step-by-step $k$-TAR sequence stays independent with $|S| \ge k$ at every step and hits exact length $\ell^*$.
- **§3.4 (Soundness):** Claims 1, 2 ($D_g \ge 0$), and 3 ($E_i \ge 0$) hold unconditionally without phase/flip assumptions. The exact Abel-summation identity writes $\ell - \ell^*$ as a sum of strictly positively weighted non-negative terms (partial-fill penalty, $D_g$, $E_i$, and total excess), forcing $\Delta(C) \in \{0, \tilde{w}_{g(C)}\}$, $\mathcal{E} = 0$, $D_g = 0$, $E_i = 0$, yielding a valid `3-PARTITION`.
- **§4 (Corollary 1, `TJ`):** Lemma 1 cleanly proves `(s-1)-TAR` of length $\le 2\ell' \iff$ `TJ` of length $\le \ell'$ (parity prevents consecutive peak states).

## 3. Independent Clean-Room Verification (before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1402_1587.py` (exact integers, zero floats, zero `/`).
- Command: `.venv/bin/python -B -W error -u .../cleanroom_1402_1587.py` -> **exit 0, `CLEANROOM_PASS`**.
- Note: An initial draft mistakenly passed `[4, 4, 4, 4, 7, 7]` (`m=2, B=15`, which partitions as `{4,4,7}, {4,4,7}`) as a NO test; fixed to test it with `is_yes=True` alongside genuine strict NO instances `[4, 4, 4, 6, 6, 6]` (`m=2, B=15`) and `[6, 6, 6, 6, 7, 9]` (`m=2, B=20`).
- Output:
  - `[OK] Depth-4 gadget bitmask BFS (P4-free, exact 2d + 2a*x + 2*Delta) PASS`
  - `[OK] Strict 3-PARTITION YES instances hit exact l* (all inequalities 1-8 PASS)` (covering $q=1$ `[5,5,5,5,5,5]`, `[4,4,4,4,7,7]`, `[4,4,5,5,6,6]`, and $m=3$ `[4,4,4,5,5,5,6,6,6]`)
  - `[OK] Exhaustive Abel (w=[4, 4, 4, 4, 7, 7], m=2, B=15, yes=True): min(ell-l*)=0 PASS`
  - `[OK] Exhaustive Abel (w=[4, 4, 4, 6, 6, 6], m=2, B=15, yes=False): min(ell-l*)=2 PASS`
  - `[OK] Exhaustive Abel (w=[6, 6, 6, 6, 7, 9], m=2, B=20, yes=False): min(ell-l*)=2 PASS`

## 4. Author `verify.py` Audit & Execution

- **AST & logic audit:** `floats: [] divs: []` (pure exact integer arithmetic, `// 2` only). Non-tautological: Suite 1 performs literal vertex-level bitmask BFS for both `k-TAR` and `TJ` plus `is_p4_free`; Suite 2 runs exact branch-and-bound over all prefix-feasible `(x, Delta)` including partial boosts (`max_excess_cap=1` is sound because any $E_{\mathrm{tot}} \ge 2$ contributes $\ge 2(A_q/w_q - m + 1) \ge 4 > 2$); Suite 3 simulates every single step of `k-TAR` and interleaved `TJ` on 12 strict YES instances and runs exact DP verifying $\min(2\sum E_i) \ge 2$ and integer Abel positivity on 12 strict NO instances.
- **Command:** `.venv/bin/python -B -W error -u targets/bonsma-1402.1587-shortest-tar-cograph/verify.py` -> **exit 0, `PASS`**.
- **Summary output:**
  - Suite 1: `coupled configs: 14/14 (41 (C,k) pairs, 4 TJ checks) + 255 isolated (r1,r3,delta) checks ALL P_4-free & EXACT OK`
  - Suite 2: 9/9 YES (`diff=0 OK`) and 4/4 NO (`diff=2 OK`, incl. `NO_m2_333555_B12`)
  - Suite 3: `12/12` full `TAR`+`TJ` simulations OK; `12/12` exact DP `min(2*sum E_i) >= 2` & integer Abel positivity OK
