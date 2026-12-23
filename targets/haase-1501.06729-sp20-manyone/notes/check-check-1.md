# Gate 1 Independent Check Report — `check-1`

- **Target:** `targets/haase-1501.06729-sp20-manyone/`
- **Verdict:** **PASS** (primary-source verbatim match + SHA-256 confirmed, strict `CHARTER.md` L15 compliance, line-by-line proof audit, clean-room exact verifier, and author `verify.py` + AST audit all pass; zero soundness issues and zero required fixes).

## 1. Primary-Source Match & Scope (`CHARTER.md` L15)

- **Source:** `tools/.arxiv_cache/eprint/1501.06729.src` & `1501.06729v2.src` (both SHA-256 `fda082b38c4d7ff0859c23e025f8f8a85608706c0ba018e49f5de2f7ee721924`, exact match to `TARGET.md` L13), extracted to `scratch/src_1501/` (`intro.tex` `75` lines, `pp-completeness.tex` `260` lines; Christoph Haase & Stefan Kiefer, *IPL* **116**(2):111–115, 2016, `doi:10.1016/j.ipl.2015.09.015`, HTTP `200`).
- **Verbatim matches checked:**
  - `intro.tex` `ll. 7–28` (`[SP20]`, `[SP21]`, and the open question on polynomial-time many-one NP-hardness citing `[HS11]` p. 148): exact match.
  - `pp-completeness.tex` `ll. 164–252` (`Theorem thm-main`: `PP`-membership via `lem-PP-threshold` and `MajSAT` definition): exact match.
- **`isitsolved_watch.py query --no-fail`:** `{}` on `1501.06729`; only unrelated claims on `Haase` (2) and `Kiefer` (1).
- **Full statement settled:** YES, and strengthened. Proves both `[SP20]` (`KthLargestSubset`) and `[SP21]` (`KthLargestMTuple`) are **$\mathrm{PP}$-complete under $\le_m^p$** (hence $\mathrm{NP}$- and $\mathrm{coNP}$-hard under $\le_m^p$), outputting strictly positive duplicate-free sets in $\mathbb{Z}^+ \subseteq \mathbb{N}$ (satisfying both $\mathbb{N}$ and $\mathbb{Z}^+$ conventions). Downstream §3 applications, logspace reductions, unary weights, and fixed-$K$ variants are properly listed as non-claims.

## 2. Independent Proof Audit & Clean-Room Exact Check

- **Proof audit (`PROOF.md`, 178 lines):**
  - Lemma 1 (complement-mirroring identity): $2T \ge W \implies H = 4T - 2W + 1 \ge 1$ odd, disjoint from even $2a_1,\dots,2a_n$; parity gives Family 1 ($\sum_S a_i \le T$) + Family 2 ($\sum_{[n]\setminus S} a_i \ge T$) $= 2^n + \#\{S : \sum_S a_i = T\}$ for `[SP20]`, and exact mirror for `[SP21]` ($X_i=\{1,2a_i+1\}$, $X_{n+1}=\{1,H+1\}$, $B'=2T+n+1$, using parity on $2\sum_S a_i \ge 2W - 2T - 1$).
  - Theorem 1 (`SetSubsetSum` $\le_m^p$ `[SP20]`): $T=0, T=W, T>W$ handled directly; $2T < W$ reflected via $T^* = W - T$ preserving exact subset count; $K = 2^n + 1 \in [1, 2^{n+1}]$; binary size polynomial.
  - Lemma 2 (self-contained parsimonious `SAT` $\to$ `SetSubsetSum`): all 7 Tseitin gate specs (`0, 1, neg, and, or, ->, <->`) verified exact + root unit clause; base-7 Sipser columns $(1,1),(1,2),(0,1)$ guarantee positivity & pairwise distinctness (incl. duplicate literals with $\mathrm{occ}^\pm \le k_j \le 3 < 7$); column sums $\le 6$ (zero carries); $0 < T < W$ and $2T \ge W$ columnwise; exact 2-of-8 variable selection (`{t_i, d_i}` and `{f_i}`) and unique slack matches for $k_j \in \{1, 2, 3\}$; $n \ge 3N' \ge 3N$.
  - Theorem 2 (`PP`-completeness under $\le_m^p$): `MajSAT` $\le_m^p$ both `[SP20]` and `[SP21]` with $K = 2^n + 2^{N-1} + 1 < 2^{n+1}$ (`N=0` handled directly), paired with `thm-main` `PP`-membership (`K=0`/`K>total` handled). Zero soundness bugs found.
- **Clean-room verifier** (written and run before reading `verify.py`): `scratch/clean_check_haase.py` with `.venv/bin/python -B -W error -u` -> exit `0`:
  - `CLEANROOM_LEMMA1_THM1_PASS`: `11` edge + `80` random `SetSubsetSum` instances checked by brute force for both `[SP20]` and `[SP21]`.
  - `CLEANROOM_LEMMA2_THM2_PASS total=49 bf_e2e=19 dp_e2e=26` / `CLEANROOM_HAASE_PASS`: Tseitin + base-7 Sipser (incl. `0`, `1`, `->`, `<->`, duplicate literal `x_1 & x_1`, unconstrained vars, tautology, UNSAT, exact tie `#sat = 2^{N-1}`), zero carries, distinctness, bounds, and end-to-end `MajSAT -> [SP20]/[SP21]`.

## 3. Author `verify.py` Audit & Execution

- Read `targets/haase-1501.06729-sp20-manyone/verify.py` (`657` lines) in full: clean exact integer/DP/brute-force verification, zero cheating or tautologies.
- Execution: `.venv/bin/python -B -W error -u targets/haase-1501.06729-sp20-manyone/verify.py` -> exit `0`, `ALL SUITES PASS` (`SUITE 1: 14 edge + 200 random`, `SUITE 2: 9 direct CNFs + 10 structured + 100 random (81 exact DP)`, `SUITE 3: 10/11 MajSAT + 6 BF CNFs + 30 random (13 BF)`).
- External AST audit: `IMPORTS: [itertools, random]`, `AST_BAD_CALLS: []`, `AST_BAD_OPS: [('Pow', 268), ('Mod', 104), ('Mod', 518), ('Mod', 519), ('FloorDiv', 518), ('FloorDiv', 519), ('Pow', 518), ('Pow', 519)]` (all exact integer `7**c`, `% 2`, `// (7**c) % 7`; zero floats, zero `Div`, zero unsafe builtins).

## 4. Non-Blocking Note

- None required (`PROOF.md` L159 and `verify.py` L124/L353 use `K=3` on `X={1}`/`X_1={1,2}` as fixed no-instances, permitted by `intro.tex` L8/L14 which imposes no `K <= 2^m` restriction).
