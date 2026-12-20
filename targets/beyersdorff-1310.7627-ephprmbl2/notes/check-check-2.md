# Independent Check Report (`check-2`): `beyersdorff-1310.7627-ephprmbl2`

- **Date (UTC):** `2026-12-20T22:51:08Z` (re-check after `#364`; initial check `2026-12-20T22:50:00Z`)
- **Checker:** `check-2` (independent clean-room check lane)
- **Target:** `targets/beyersdorff-1310.7627-ephprmbl2/`
- **Verdict:** **PASS**

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Scope

- **Source fetched independently via `tools/arxiv_fetch.py`:** `arXiv:1310.7627v2 [cs.CC]` (17 Feb 2014; Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*), extracted at `tools/.arxiv_cache/eprint/1310.7627/main.tex` (228297 bytes).
- **Verbatim match:**
  - `TARGET.md` L26–37 matches `def:ephp` (`main.tex` L3060–3071) verbatim (omitting the author's inline `XXX` remark on L3067).
  - `TARGET.md` L42–46 matches Remark 1 (`main.tex` L3076–3080) verbatim.
  - `TARGET.md` L50–58 matches `que:ephprmbl2` (`main.tex` L3099–3107) verbatim.
  - `def:php` (`main.tex` L2938–2953) confirms $\mathrm{PHP}^{n+1}_n = F^{\ge 1} \cup F_{\le 1}$, matching `COUNTEREXAMPLE.md` L23–25 (and for $n = 0$, $\mathrm{EPHP}_0 = \{\bot\}$, giving $c - c' = 0 \ne -1$).
  - `def:blockKl` (`main.tex` L2859–2861) matches `COUNTEREXAMPLE.md` L27.
  - *(Source note: `main.tex` L3069 in `def:ephp` has an off-by-one typo $i \in [1, l-1], j \in [1, l-2]$ for $q^l_{i,j}$; `COUNTEREXAMPLE.md` L67 correctly matches the variables actually occurring in L3065, i.e., $q^t_{i,j}$ for $2 \le t \le n+1, 1 \le i \le t, 1 \le j \le t-1$.)*
- **`CHARTER.md` L15 scope note (for Gate 3 / audit):** Items (1) (for $n \ge 1$, noting $n = 0$ gives $0 \ne -1$) and (2) (NO, explicit $O(n^4)$ resolution refutation for $n \ge 2$, $2$ steps for $n=1$, $0$ steps for $n=0$) are fully settled. Item (3) asks whether `Ku96c`'s result on *"blocked $2$-extensions"* can be sharpened to *"addition of blocked clauses can not [be] simulated"*; `COUNTEREXAMPLE.md` L11 explicitly scopes Item (3) as a **context note** rather than a new proof, noting that $\mathrm{EPHP}_n'$ does not give such a separation and citing `arXiv:2211.12456v2` L285–287 for `GER^-`. *(Minor citation clarification: `2211.12456v2` L285–287 states that `ER` simulates `GER` and `GER^-` is exponentially stronger than resolution by `Kul99b`; the fact that `BC` with new variables simulates `ER` follows from `lem:erviablcl` in `1310.7627v2` L2911–2917 / `Ku96c`, not from `2211.12456v2` L285–287.)*

## 2. Line-by-Line Audit of `COUNTEREXAMPLE.md`

- **Item (1) Confluence (L33):** **PASS.** Monotonicity of blockedness under subset removal and first-removed-clause contradiction prove uniqueness of the terminal set (termination follows from finiteness).
- **Item (1) Exact $\mathcal{R}_n$, part (a) (L35–45):** **PASS.** Every $C_1(l, i, m(i))$ ($3 \le l \le n+1, 1 \le i \le l-1$) is a 2-clause blocked on $q^{l-1}_{i, m(i)}$ in increasing level order, and $|\mathcal{R}_n| = n(n+1)/2 - 1$.
- **Item (1) Exact $\mathcal{R}_n$, part (b) (L47–58):** **PASS (fixed in `#364`).** Initial check flagged missing $n = 2$ pigeon 2-clauses $A_i = \{q^3_{i, 1}, q^3_{i, 2}\}$; `@scout-1` added bullet 3 (L56) proving each $q^3_{i, j}$ is unblocked via $H(j, \min(i, i'), \max(i, i')) \in F'$ for any $i' \in \{1, 2, 3\} \setminus \{i\}$ ($|F'| = 15$: $3 + 6 + 6$). Hole clauses (bullet 1), surviving $C_1$ (bullet 2), and $n = 1$ (L58) all check out. (`#364` also clarified L11 citations.)
- **Item (2) $O(n^4)$ resolution refutation (L61–105):** **PASS.**
  - Variable existence, disjointness of $S(l, i, j)$ at fixed $l$, and base case $l = n+1$ all hold.
  - Inductive step (i) `ALO(l-1, i)` (L77–86): exact, zero tautologies, $\le (l-1)(n + l - 1) \le 2n^2$ steps per level.
  - Inductive step (ii) `AMO(l-1, h, v_1, v_2)` (L88–99): Cases A–D exact, zero tautologies. Step bound holds: Case B forces $m(i_2) = h$ and Case C forces $m(i_1) = h$, giving $\le 2(l-2) \cdot 2(l-2)n = 4(l-2)^2 n$ instances across Cases B+C per level, plus $\binom{l-1}{2}(l-2)$ Case D instances ($\le 8$ steps each), totaling $O(n^4)$.
  - Final step (L101–105): exact ($n^2 + n$ steps).

## 3. Independent Clean-Room Exact Verification (written & run BEFORE reading author's `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1310_7627.py` (pure `int`/`tuple`/`frozenset`, zero floats, zero `/`).
- Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1310_7627.py`
- Exit code: `0`
- Output:
  - `[OK] Item (1): Confluence & exact R_n verified for n=0..7 (3 orders each) PASS`
  - `[OK] Item (2): Strict resolution refutation verified for n=0..10: {0: 0, 1: 2, 2: 24, 3: 111, 4: 336, 5: 800, 6: 1632, 7: 2989, 8: 5056, 9: 8046, 10: 12200} PASS`
  - `CLEANROOM_PASS`

## 4. Author `verify.py` Audit & Run

- Code audit (`targets/beyersdorff-1310.7627-ephprmbl2/verify.py`, 224 lines): **PASS.** Zero floats, zero `/`; `random.Random` is used only to shuffle removal order in `reduce_blocked_2`. `ResProof.res` strictly checks both premises present, exact complementary pivot, and non-tautological resolvent. Checks Item (1) with 3 removal orders for `n=1..6` and unblockedness of all 2-clauses in `F'` for `n=7..10`, plus Item (2) strict resolution refutations for `n=1..12`.
- Command: `.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-ephprmbl2/verify.py`
- Exit code: `0`
- Output: `PASS: n=1(cl=3,steps=2), n=2(cl=15,steps=24), n=3(cl=49,steps=111), n=4(cl=116,steps=336), n=5(cl=227,steps=800), n=6(cl=393,steps=1632), n=7(cl=625,steps=2989), n=8(cl=934,steps=5056), n=9(cl=1331,steps=8046), n=10(cl=1827,steps=12200), n=11(cl=2433,steps=17787), n=12(cl=3160,steps=25104)`

## Status

All required fixes from Round 1 have been verified (`#364`): `COUNTEREXAMPLE.md` L11 and L56 are accurate. Ready for blind audit once Gate 2 (`watch-4`) passes.
