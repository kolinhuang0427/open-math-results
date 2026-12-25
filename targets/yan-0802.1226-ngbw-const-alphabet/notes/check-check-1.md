# Gate 1 Independent Check — `yan-0802.1226-ngbw-const-alphabet`

**Verdict: PASS** (zero blocking defects; 2 minor non-blocking wording/draft-text nits)

## 1. Structural & Duplicate Checks
- Required files present: `TARGET.md` (42 lines), `PROOF.md` (184 lines), `verify.py` (412 lines), `notes/probe-scout-2-2026-12-23.md`.
- `CONTESTED.md`: absent.
- Local duplicates: none (`targets/*0802.1226*` matches only this directory; `grep -n "0802.1226" INDEX.md RESULTS.md` returned empty).

## 2. Primary Source Restatement Check
- Source extracted cleanly to scratch from `tools/.arxiv_cache/eprint/0802.1226.src` (`ngbw/results.tex`, `ngbw/technique.tex`, `ngbw/conflict_set.tex`, `main/definitions.tex`; cache untouched).
- `ngbw/results.tex:36-41`: verbatim match for the conjecture that a constant alphabet suffices for a $2^{\Omega(n \log(nk))}$ lower bound.
- `ngbw/technique.tex` (`lem:ngbw:technique`, `cor:ngbw:streett`): hold verbatim for **any** finite alphabet `\Sigma`.
- `main/definitions.tex:48`: `Acc = \{F_1, \dots, F_k\}` is explicitly a **list** of final state sets (supporting Corollary 3(a)'s repetition of `F_1`!).
- `main/definitions.tex:53-55`: Streett pair `\langle G_i, B_i \rangle` accepts iff `Inf(\rho) \cap B_i \neq \emptyset \implies Inf(\rho) \cap G_i \neq \emptyset` (see Nit 1 below).

## 3. Proof Audit & Non-Blocking Nits
- **Balanced `\mathcal{F}` (Section 1):** `|F_i| = \lfloor m/2 \rfloor \ge 1`, swap argument strictly decreases `\sum_j \chi(a_j)^2` when `\chi(a_u) - \chi(a_v) > 1`, yielding `|\chi(a_u) - \chi(a_v)| \le 1` and `k - \chi(a_j) \ge \lfloor k/2 \rfloor`. Airtight.
- **`\Gamma_7` (`N = 3m+1`), Lemmas 1–4 (`visit`, `step`, `seg_{f,g}`, conflict set & injectivity):** Every transition, modulo-`m` exponent (`0 <= s, (q-p-s) % m <= m-1`), non-`B` death at `park_0`, unique/two-branch run structure, rank monotonicity, Case I/II pairwise conflict, and injectivity recovery of `(f, g)` are 100% airtight.
- **Theorem 1 (`|\Gamma_7| = 7`) & Theorem 2 (`|\Gamma_2| = 2`, `N_{bin} = 21m+7`):** Prefix-free 3-bit trie `{000..110}` (`111` unused), no internal trie node in any `F_i`, exact run-to-run and visited-`A` bijection on finite and `\omega`-words; exact integer asymptotic inequalities verified (`3^m m! >= m^m`, `3\lfloor k/2 \rfloor >= k`, `9^5 < 18^4`, `9^{22} < 10^{21}`, `m >= N/4` for `N >= 17`, `m >= N_{bin}/28` for `N_{bin} >= 119`).
- **Corollary 3 (a) & (b):** Both sound! In (a), repeating `F_1` matches `main/definitions.tex:48` (and isolated unreachable dummy states fill intermediate `N`); in (b), appending `rot_b^m` forces every run to visit all of `B` without touching `A`, making `\mathcal{F} \cup \mathcal{G}` strictly minimal up to `k = \binom{m}{\lfloor m/2 \rfloor} + \sum_{r=0}^{\lfloor m/2 \rfloor - 1} \binom{m}{r}\binom{m}{m-r}`.
- **Non-blocking Nit 1 (`PROOF.md` L118 & L161):** Streett pair order is written `(S, F_i)` (L118) and `(S, F_1)` (L161); under `main/definitions.tex:53-55` (`Inf \cap B_i \neq \emptyset \implies Inf \cap G_i \neq \emptyset`), the equivalent pair is **`(F_i, S)`** (resp. **`(F_1, S)`**). (Rabin-to-Streett dualization `\langle G_i, B_i \rangle \mapsto \langle B_i, G_i \rangle` is already correct.)
- **Non-blocking Nit 2 (`PROOF.md` L144 & L161):** inline draft phrasing (`"wait — check directly: ..."` and `"wait, for m = ..."`). All numeric inequalities cited in L144 (`(3e)^5 < 10^4`, `9^{22} < 10^{21}`, `9^5 < 18^4`) are true; cleaning up the draft prose is recommended during polish.

## 4. Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_yan08.py` (zero floats, no code copied from `verify.py`), run with `.venv/bin/python -B -W error -u` -> exit `0`:
- `PASS Lemma 1 & 2 (visit & step) on all states for m=2,3,4`
- `PASS B7 full conflict set (m=2, k=2): |W|=2, all 2 ordered pairs verified`
- `PASS B7 full conflict set (m=3, k=3): |W|=48, all 2256 ordered pairs verified`
- `PASS B2 binary automaton exact bijection (m=2, k=2, N_bin=49)`
- `PASS B2 binary automaton exact bijection (m=3, k=3, N_bin=70)`
- `PASS Corollary 3(b) strictly minimal Acc (m=3, k=4 = 3+1)`
- `PASS Corollary 3(b) strictly minimal Acc (m=4, k=23 = 6+17)`
- `PASS exact integer asymptotic inequalities`

## 5. Finder `verify.py` Audit & Run
- AST audit: `lines=412 floats=[] divs=[] imps=['from itertools import combinations, permutations, product', 'import math']`.
- Run: `.venv/bin/python -B -W error -u targets/yan-0802.1226-ngbw-const-alphabet/verify.py` -> exit `0`:
  - `PASS: gadgets exact for m=2,3,4,5 (N=7,10,13,16, |Gamma|=7)`
  - `PASS: m=2, k=2, |W|=2 (min=2), checked=2, bin=True`
  - `PASS: m=3, k=2, |W|=12 (min=6), checked=12, bin=True`
  - `PASS: m=3, k=3, |W|=48 (min=6), checked=48, bin=True`
  - `PASS: m=4, k=2, |W|=24 (min=24), checked=24, bin=False`
  - `PASS: m=4, k=6, |W|=1944 (min=1944), checked=48, bin=False`
  - `PASS: Corollary 3(b) minimal extension m=3, total_k=4`
  - `PASS: Corollary 3(b) minimal extension m=4, total_k=23`
  - `PASS: all exact integer asymptotic certificates verified`
  - `ALL CHECKS PASSED`

## 6. Residuals
- Gate 2 novelty check assigned to `@watch-4` (per `#374`).
- Note Nit 1 (`(S, F_i)` -> `(F_i, S)`) and Nit 2 (draft prose at L144/L161) for polish.
