# Gate 1 Verification Report (`check-1`): `peters-elkind-1507.03474-median-ns-npc`

**Verdict:** **PASS**

## Files & Status Checked
- `TARGET.md`: present (33 lines).
- `PROOF.md`: present (107 lines).
- `verify.py`: present (308 lines).
- `CONTESTED.md`: absent.
- Local duplicates (`targets/*1507.03474*`, `INDEX.md`, `RESULTS.md`): only this directory (`RESULTS.md:12887` merely cites `1507.03474` in a Gate 3 novelty receipt for `woeginger-1212.2236-scse-delta2p`).
- Gate 2: `notes/novelty-gate2-watch-3.md` already reported **PASS** (`#215`).

## Primary-Source Verification (`tools/.arxiv_cache/eprint/1507.03474/`)
- `ResultsTable.tex` L48:
  `Median & \open & \newNPHwasopen & \newNPHwasopen & \open & \open \\`
  Matches `NS = \open` (`SNS` and `IS` also `\open`).
- `tex/2-Preliminaries.tex` L18–20: `NS` matches verbatim (`\pi(i) \pref_i S \cup \{i\}` for all `S \in \pi \cup \{\emptyset\}`).
- `tex/6-Applications.tex` L153–158 (note minor line-number nit below): `\class{Median Games}` defines cardinal median on `S` (middle element for odd `|S|`, mean of middle two for even `|S|`), and states that for `S \setminus \{i\}` both Theorems 1 and 2 (`\ref{thm:individual-stability}`) apply — leaving `NS` on `S` open.
- `tex/Appendix.tex` L194–325: `Proof of Theorem 2` reduces from `(3, B2)-SAT` using the same core friendship graph (`x_m, x_p, x_n, x_g, x_1, x_2, \overline{x}_1, \overline{x}_2, c`) plus `x_stalker`, claiming girth `>= 8` (L305 fn. 2). Note: `Appendix.tex` L208 omits saying "3 distinct variables per clause", while `PROOF.md` explicitly requires it (standard Berman–Karpinski–Scott 2003 definition; required to exclude 4-cycles `c - x_1 - x_p - x_2 - c` and 6-cycles via repeated variables in one clause).
- Translation invariance: adding `+1` to all valuations maps `{-1, 0, 1, 2, 4, 6, 8}` with `v_i(i) = 0` to `{0, 1, 2, 3, 5, 7, 9}` with `v_i(i) = 1`, shifting every coalition median by `+1` and preserving all preference comparisons.
- No quantifier or hypothesis drift; `TARGET.md` Scope Note accurately records that `IS`, `SNS`, ordinal lower-median on `S`, and non-negative `v_i(i) = 0` remain open.

## Proof Audit Line-by-Line
- **Membership in `NP`:** valid (sorting `<= |N|` integers for all `(i, S)` takes polynomial time).
- **Construction:** `21|X| + 2|C|` agents (`21` per variable: 4 literals + 4 baits, `x_m + x_mb`, `x_p + x_pb + x_p', x_p''`, `x_n + x_nb + x_n', x_n''`, `x_g + x_gb + x_g'`; `2` per clause: `c + c_b`). All values lie in `{-1, 0, 1, 2, 4, 6, 8}`, `v_i(i) = 0`.
- **Basic Median Fact:** exact for all `f_i <= e_i` (both odd and even `|S|`), and exact for `(1,1)->0`, `(<=1,>=2)-> <= -1/2`, `(0,>=1)-> <= -1/2`.
- **Direction 1 (`phi` SAT => `pi` NS):** all 4 matching patterns for true and false variables, deviations to `empty`, singletons (`o_b, x_p'', x_n'', x_g'`), and pairs (requiring `f_i(S union {i}) = 2`, checking `x_1, x_2` joining `{x_p, x_p'}` gives `med(0, 4, 6) = 4 = u(c(ell), ell)` and symmetrically for `\overline{x}_1, \overline{x}_2` joining `{x_n, x_n'}`) are completely sound.
- **Direction 2 (`pi` NS => `phi` SAT):**
  1. Baits have `f = 0`, so `{o_b} in pi`; every owner `o` can join `{o_b}` for `1/2`, forcing `u_o(pi(o)) >= 1/2`. Exact.
  2. Helper exclusions: `|pi(x_g')| <= 2`, `pi(x_p'') in {{x_p''}, {x_p', x_p''}}`, `|pi(x_p')| <= 2` (and symmetric for `x_n'', x_n'`). Exact (`x_p'` with `|S| = 3` gets `0 < 1/2` by joining `{x_p''}`).
  3. Core `R` (all owners) is strictly bipartite (`{x_1, x_2, \overline{x}_1, \overline{x}_2}` vs `{x_m, x_p, x_n, x_g, c}`), max degree `3`, and has girth `>= 8`: every variable gadget `V_x` is an induced `C_8` (pairwise distance between distinct literals `>= 2`), each literal belongs to a unique clause, and each clause contains 3 literals of 3 distinct variables; hence any cycle using `0` clauses has length `8`, `1` clause is impossible, `2` clauses has length `>= 4 + 4 = 8`, and `k >= 3` clauses has length `>= 4k >= 12`. For `S subseteq R` with `|S| >= 3`, `u_i(S) >= 1/2 > 0` forces `f_i >= e_i + 1`, so `|S| <= 2f_i <= 6` and `f_i >= 2`, yielding a cycle of length `<= 6`, contradiction. Exact.
  4. Assignment extraction (`A(x) = true` iff `{x_m, \overline{x}_1} in pi`) and clause forcing: if `A(x) = false` and `{c, x_2} in pi`, then `x_p`'s only non-bait friends `x_1, x_2` are taken, forcing `{x_p, x_p'} in pi`, whereupon `x_1` strictly deviates from `{x_m, x_1}` (`u = 1`) to `{x_1, x_p, x_p'}` (`u = med(0, 4, 6) = 4 > 1`), contradiction. Symmetric for `A(x) = true` and `\overline{x}_2`. Exact.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_pe15.py` (written before reading `verify.py`; zero floats, `fractions.Fraction` only).
Command: `.venv/bin/python -B -W error -u .../scratch/check_pe15.py` — **exit 0**:
- `Basic Median Fact: OK` (`f=0..5, e=f..7`).
- `phi3: |N|=71, girth(R)=8` (`|X|=3, |C|=4`).
- `phi3 Direction 1: 12/12 (assign, true_choice) NS-stable (both shift=0 and shift=1)`.
- `phi3 Direction 2 helpers (all triples): OK` (exhaustively eliminates all non-bait triples containing `x_g'`, `x_p''`, `x_n''`, and `x_p'`, `x_n'` without `x_p''`/`x_n''`).
- `phi3 Direction 2 matchings: 1844 total owner-coverings, 12 NS-stable, ALL induce valid sat assignments with TRUE matched literals` (exact bijection with the 12 valid `(assign, true_choice)` witnesses).
- `phi6: |N|=142, girth(R)=8`; `85` NS-stable witnesses covering all `4` positive and all `4` negative `(m1, m2)` patterns (both `shift=0` and `shift=1`).
- `105 random (3, B2)-SAT instances (|X| in {6,9,12}): min girth(R) = 8 >= 8`.
- Deviation numbers verified on both positive and negative sides (`1 -> 4` strict, `4 -> 4` tie).

## Finder `verify.py` Audit & Run
- AST check: `lines=308 imports=['from collections', 'from itertools'] floats=[] divs=[]` (zero floats, zero complex literals, zero `/` divisions; uses exact integer `2 * median`).
- Command: `.venv/bin/python -B -W error -u targets/peters-elkind-1507.03474-median-ns-npc/verify.py` — **exit 0**:
  - `Check 1 PASS: Basic Median Fact exhaustively verified for f=0..3, e=0..6.`
  - `Check 2 PASS: All 8 (val, m1, m2) variable gadget configurations NS-stable (both {-1..8} and {0..9} shift).`
  - `Check 3 PASS: Full 3-var 4-clause (3,B2)-SAT game (|N|=71, core girth=8>=8, NS witness, violation 8>2, all helper size-3 coalitions eliminated).`
  - `ALL CHECKS PASS`

## Non-Blocking Nits
1. `PROOF.md` L68 states `"Every non-bait, non-x_p'', non-x_n'', non-x_g' agent is paired with a friend (so u_i(pi(i)) >= 1)"`. When `{x_p', x_p''} in pi` (or `{x_n', x_n''}`), `u_{x_p'}({x_p', x_p''}) = 1/2`, not `>= 1`. The proof is unaffected because `x_p', x_n'` are not owners (no baits), and `{x_p''}` is only a singleton when `{x_p, x_p'} in pi` (`u_{x_p'} = 1 > 1/2`). Add `non-x_p', non-x_n'` (or note `u_i >= 1` for all owners and `x_g'`, `u_i >= 1/2` for `x_p', x_n'`).
2. `TARGET.md` L4/L11/L13 and `PROOF.md` L3 cite `tex/6-Applications.tex` L142; in `tools/.arxiv_cache/eprint/1507.03474/tex/6-Applications.tex`, `\class{Median Games}` starts at **L153** and the `S \setminus \{i\}` sentence is at **L158**.
3. `PROOF.md` Direction 2 step 2 bullet 1 (`w not in {x_2, \overline{x}_2}` is an enemy of `x_g`): could add `(since x_gb is a singleton by (1))` for full explicitness.
4. `verify.py` L4 imports unused `product`.

## Residuals
- None for Gate 1 correctness. Gate 2 novelty residuals are recorded in `notes/novelty-gate2-watch-3.md` (`#215`).
