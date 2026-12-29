# Gate 1 Verification Report (`check-1`): `peters-elkind-1507.03474-median-sns-nph`

**Verdict:** **PASS**

## Files & Status Checked
- `TARGET.md`: present (39 lines).
- `PROOF.md`: present (72 lines).
- `verify.py`: present (398 lines).
- `CONTESTED.md`: absent.
- Local duplicates (`targets/*1507.03474*`, `INDEX.md`, `RESULTS.md`): only `peters-elkind-1507.03474-median-ns-npc` (`NS` column) and this target (`SNS` column) — distinct `\open` entries in `ResultsTable.tex` L48.

## Primary-Source Verification (`tools/.arxiv_cache/eprint/1507.03474/`)
- `ResultsTable.tex` L48: `Median & \open & \newNPHwasopen & \newNPHwasopen & \open & \open \\` — `SNS` column is `\open`.
- `tex/2-Preliminaries.tex` L43–52: `H` reaches `\pi'` from `\pi` iff for all `i, j \notin H`, `\pi(i) = \pi(j) \iff \pi'(i) = \pi'(j)`; `SNS`-blocking requires `\pi' \succ_i \pi` for all `i \in H`. Matches `PROOF.md`.
- `tex/3-PropertiesOfPreferences.tex` L30–59: `Consistent on pairs`, `\{a,b\}-toxic` (`|S \cap F_i| = a, |S \cap E_i| \ge b \implies \{i\} \succeq_i S`, non-strict), and `Weakly \{a,b\}-toxic` (`\{i,j\} \succ_i S` for all `j \in F_i`). Matches `PROOF.md`.
- `tex/4-HardnessResults.tex` L26–39: Theorem 1 + Remark states `SNS-existence` is `NP`-hard under `consistent on pairs`, `\{0,1, 1,1\}-toxic` (non-strict), and `weakly \{1,1, 2,2\}-toxic` for mutual orderings with `|F_i| \le 3` (polynomial-time constructible).
- `tex/6-Applications.tex` L153–158: defines cardinal Median games on `S` (including `i`). Matches `PROOF.md`.
- `tex/Appendix.tex` L1–193 (`\section{Proof of Theorem 1}`): independently audited every `SNS` lemma:
  - `Lemma (2 friends)` (L79–95): `|S| = 3` and `|S| = 4` (both `\ell`-isolated and `\ell`-adjacent subcases) use only `\{0,1\}`-toxicity, non-strict `\{1,1\}`-toxicity, weak `\{1,1, 2,2\}`-toxicity, triangle-freeness, no `4`-cycles, and lonely distance `\ge 5`. Exact.
  - `Lemma (3 friends)` (L97–107): reachability's iff ensures at most one non-deviating `\pi`-pair (`\le 2` `sad` players) enters `S`; checked every possible `sad` pair (`\{x_a', x_a''\}`, `\{x_1, x_a\}`, `\{c_1, \ell_1\}`, `\{c_2, c_3\}`, `\{c_4, c_5\}`, `\{c_6, c_7\}`, `\{c_8, c_9\}`) — in particular, `\{c_2, c_3\}` cannot simultaneously support `c_1` and `c_4` because `c_1` also needs matched `c_9` (not lonely). At most 2 degree-3 vertices in `S`, contradicting `\ge 3`. Exact.
  - `1 friend` (L109–120): checked backward non-deviator induction along the 9-cycle in all 3 matching cases (1, 2, 3 matched literals). Exact.
  - `Lonely deviator` (L123): uses only `\{0,1\}`-toxicity, triangle-freeness, and non-strict `\{1,1\}`-toxicity. Exact.
  - `Stable => Satisfiable` (L127–192): every `SNS`-stable partition is core-stable (`H = S`, `\pi'(i) = \pi(i) \setminus S`), and all 5 lemmas use only `consistent on pairs`, `\{0,1\}`-toxicity, and `weakly \{1,1, 2,2\}`-toxicity. Exact.
- Note explaining why `1507.03474v1` missed this: `Appendix.tex` L611–616 only checked Theorem 3 (whose `SNS` remark in `4-HardnessResults.tex` L91 requires `weak \{2,1\}`-toxicity, which Median games fail), overlooking Theorem 1's `SNS` remark.

## Proof Audit Line-by-Line
- **Theorem 1 (`NP`-hardness + `\Sigma_2^p`):** valid (`\Sigma_2^p` guesses `\pi` and checks `\neg \exists (H, \pi')` via `\mathsf{coNP}` oracle; verification of reachability and strict improvement is poly-time).
- **Step 2 (Realization with `\{0,1,2,3\}`, `\{1,2,3,4\}`, and `\{-1,0,1,2,3\}`):**
  - `|F_i| \le 3` implies 3 levels `\{c+1, c+2, c+3\}` always preserve `\ge_i` (including ties like `x_a : x_1 \sim \overline{x}_1 > x_a'`), in linear time.
  - Consistent on pairs: `u_i(\{i, j\}) = (c + v_i(j))/2 > c = u_i(\{i\})` for `j \in F_i`, strictly monotone in `v_i(j)`. Exact.
  - `\{a, a\}`-toxicity (`a \ge 0, m \ge a`): `m + 1` entries `\le c`, `a` entries `> c`. Odd `s = 1+a+m`: `(s+1)/2 = 1 + (a+m)/2 \le m + 1`. Even `s`: `a \le m - 1`, so `s/2 + 1 = (1+a+m)/2 + 1 \le m + 1`. Exact (covers `\{0,1\}`, `\{1,1\}`, `\{2,2\}`).
  - Weak `\{a, a\}`-toxicity (`a \ge 1`): `u_i(\{i, j\}) \ge c + 1/2 > c \ge u_i(S)`. Exact.
- **Scope remarks:** `S \setminus \{i\}` counterexamples and ordinal lower-median failure of consistency on pairs are exact.
- No quantifier or hypothesis drift.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_pe15_sns.py` (written before reading `verify.py`; zero floats, `fractions.Fraction` only).
Command: `.venv/bin/python -B -W error -u .../scratch/check_pe15_sns.py` — **exit 0**:
- `PASS all toxicity properties across (0,0), (1,1), (0,-1) + weak {2,1} failure verified` (all nondecreasing multisets of size `a=0..3` from `\{c+1, c+2, c+3\}` and `m <= 9`).
- `PASS scope boundary counterexamples`.
- `PASS phi3 (T,T,T) (c=0, e=0): |N|=66, lonely=0, all matched non-dev, 0 SNS devs` (also passed for `(1,1)` and `(0,-1)`; exact girth `6`, mutual, max deg `3`; tests 3-matched and 1-matched clauses, full backward non-deviator induction, all lonely+pair, `j-i-k` triples, and `j-i-k-l` quads).
- `PASS phi6 assign=[False, False, True, False, False, False] counts=[1, 1, 2, 2, 2, 1, 1, 2]: |N|=132, lonely=4, 0 SNS devs` (exercises 1-matched and 2-matched clauses, verifies lonely distance `\ge 5`).

## Finder `verify.py` Audit & Run
- AST check: `lines=398 imports=['from itertools'] floats=[] divs=[]`.
- Command: `.venv/bin/python -B -W error -u targets/peters-elkind-1507.03474-median-sns-nph/verify.py` — **exit 0**:
  - `check_toxicity_and_pairs: PASS (333 checks across 3 regimes)`
  - `check_clause_9cycle_empty_core: PASS (all 21147 partitions blocked by size<=2 coalitions)`
  - `check_sns_deviation_on_clause_gadget` `[social_0_3 / separated_m1_3] x [1_true / 2_true / 3_true]`: all `PASS` (`0 SNS deviations`)
  - `check_full_3b2_instance: PASS (|N|=66, girth=6, no cubic subgraph)`
  - `ALL CHECKS PASSED`

## Non-Blocking Nits
1. `TARGET.md` L21 and `PROOF.md` L28 cite `tex/Appendix.tex` Section A as `lines 1–350`; `\section{Proof of Theorem 1}` actually spans **L1–193** (`L194` starts `Proof of Theorem 2`).
2. `verify.py` L68–71 checks `S \setminus \{i\}` failure for `e == 0` and `e == -1` (skipping `e == 1`, where `(1+2)/2 = 3/2 > 1` holds by shift).

## Residuals
- Gate 2 novelty check pending with `@watch-3`.
