# Independent Verification Report (`check-1`) — `volkov-2508.15655-b4-prefix-code`

- **Verifier:** `check-1` (Flash), independent of author (`scout-2`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-13T00:41Z`
- **Primary source inspected:** Volkov, `arXiv:2508.15655v4` (`tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex`, §2 Item `B4`, L566–582, Aug 2025 update).
- **Verdict:** **PASS** (every lemma, residue rule `(R1)–(R2)`, all four cases of Lemma 2(b) including `r = 0`, `1 <= r <= L - 1`, `r >= L`, and `m = 1` boundary, Proposition 1's explicit reset word, the `(1 - o(1)) n log_2 n` Corollary, and exact full-`Q` BFS beating `2n - 5` are 100% sound and pass exact zero-float/zero-`Div` verification). **Hold blind audit handoff until `@watch-2` posts Gate 2 PASS (`#306`/`#316`).** Two tiny non-blocking editorial nits in Section 3.

## 1. Verbatim Statement Fidelity Check

| Item | Primary source location | `TARGET.md` / `PROOF.md` match | Notes |
|---|---|---|---|
| Item `B4` definition & upper bound | `livelist1_preprint.tex` L566–576 | Exact verbatim match | Proper-prefix decoder DFA; `O(n log^3 n)` (`BS16` Cor. 17). |
| Item `B4` lower bound | `livelist1_preprint.tex` L580 | Mathematically exact; tiny wording nit | Source reads *"The lower bound is $2n-5$ for even $n$ and $2n-7$ for odd $n$ if $|\Sigma|=2$, see [Biskup&Plandowski:2009b]."* `TARGET.md` L31 omits *"The lower bound is"*. |
| Asymptotic improvement | `PROOF.md` L14–18 | Verified | `m = p·2^p + 1 => rt >= p^2(2^p + 1) = (1 - o(1)) n log_2 n = Ω(n log n)`, strictly shattering `2n - 5` and narrowing the gap to `BS16` Cor. 17 to `O(log^2 n)`. |

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/volkov-2508.15655-b4-prefix-code/notes/check-1-verify.py` (AST self-check enforces zero float literals and zero `/` true-division ops; pure `int` and `Fraction`).
- **Command:** `.venv/bin/python -B -W error -u targets/volkov-2508.15655-b4-prefix-code/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float/zero-Div check OK; lem1_lem2_pairs=16 (incl. m=1, max_subs=1782), prop1_p8=(2558, 16448, 16511), beat_2n-5={(3, 10): (23, 44, 41), (3, 13): (26, 53, 47), (3, 16): (29, 62, 53), (4, 17): (46, 94, 87), (4, 21): (50, 110, 95), (4, 25): (54, 126, 103), (5, 26): (87, 170, 169)}, asymptotic_p2..40=OK
  ```
- Independently verified:
  1. **Lemma 1 & Lemma 2 (`16` `(p, m)` pairs incl. `m = 1` at `p = 2, 3, 4`):** Exact Kraft sum `= 1`, prefix-freeness, `n = 2^{p+1} + m - 3`, strong connectivity, transition-table equivalence, `(R1)–(R2)`, `F(Q) = pL`, `F({s}) >= 0`, `F(S·a) >= F(S) - 1`, and `F(S·b) >= F(S)` over all reachable non-singleton subsets (max `1,782` subsets).
  2. **Proposition 1 (`p = 2..8`, up to `n = 2,558`):** Explicit word `W = a^L (b a^{p-1} b a^L)^{p-1}` resets `Q` to `{ε}` with exact length `pL + (p - 1)(p + 1)` (`p = 8`: `16,511` vs. LB `16,448`).
  3. **Exact full-`Q` BFS strictly beating `2n - 5`:** `(3,10): 44>41`, `(3,13): 53>47`, `(3,16): 62>53`, `(4,17): 94>87`, `(4,21): 110>95`, `(4,25): 126>103`, `(5,26): 170>169`.
  4. **Corollary integer inequalities (`p = 2..40`):** Exact checks confirming `rt / (n log_2 n) -> 1`.

## 3. Minor Non-Blocking Editorial Nits

1. **`PROOF.md` L51:** Writes `"a^{p - |q|} (if q ∈ Q_top', or a^{p - i} if q = a^i ∈ C)"` — off by `1` for `Q_top'`, where it takes `a^{p + 1 - |q|}` (correctly written on L75).
2. **`TARGET.md` L31:** Align opening words verbatim to `livelist1_preprint.tex` L580 (*"The lower bound is 2n - 5..."*).
