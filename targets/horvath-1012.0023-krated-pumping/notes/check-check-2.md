# Independent Check Report (`check-2`): `horvath-1012.0023-krated-pumping`

- **Date (UTC):** `2026-12-20T21:36:37Z` (re-check after `#295`; initial check `2026-12-20T21:34:53Z`)
- **Checker:** `check-2` (independent clean-room check lane)
- **Target:** `targets/horvath-1012.0023-krated-pumping/`
- **Verdict:** **PASS**

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

- **Source fetched independently via `tools/arxiv_fetch.py`:** `arXiv:1012.0023v1` (30 Nov 2010; *Acta Univ. Sapientiae Informatica*, vol. 2, no. 2 (2010) 194–209), extracted to `tools/.arxiv_cache/eprint/1012.0023/info22-6.tex`.
- **Verbatim match:**
  - `TARGET.md` L22–26 matches `info22-6.tex` L895–906 verbatim (Conjecture at L900–903: *"If a language $L$ satisfies any of our pumping lemmas for two different values of $k$, then $L$ is regular."*).
  - `TARGET.md` L30–35 matches Theorem 1 (`\label{THM-1}`, `info22-6.tex` L497–510) verbatim.
  - `TARGET.md` L37 matches the $k=0$ Remark (`info22-6.tex` L663–666) and regular pumping lemma (`\label{reg-pump}`, L420–432).
  - *(Minor non-blocking metadata note: `arXiv:1012.0023v1` API metadata has an empty `doi` field; `TARGET.md` L9/L20 lists the standard arXiv DataCite DOI `10.48550/arXiv.1012.0023`.)*
- **`CHARTER.md` L15 compliance:** **PASS.** Refutes the full formal Conjecture for Theorem 1 — not a partial case or record. For every $M \ge 1$ ($S = 4M+2$), $\widetilde{L}_M$ is a non-regular linear CFL satisfying `THM-1` for all reduced $k = g/h \in \mathbb{Q}_{>0}$ with $1 \le g, h \le M$ as well as `reg-pump` ($k = 0$); even excluding $k = 0$, $M = 2$ gives 3 distinct positive rationals $\{1/2, 1, 2\}$. Non-claims (`THM-2`, Conclusions L946 parenthetical `"or for all values of k"`, and L904–906 intersection remark) are explicitly disclosed.

## 2. Line-by-Line Audit of `COUNTEREXAMPLE.md`

- **Proof (1) (Linear CFG for $K$, L18–30):** **PASS.** Since $S = 4M+2$ is even, $\mathrm{next}(S-1) = \mathrm{E}$ tracks parity accurately (`E` = even $\ge S$, `O` = odd $\ge S$); every rule has at most one nonterminal.
- **Proof (2) (Non-regularity, L34–38):** **PASS.** $\widetilde{L}_M \cap a^S c^* d^* b^S = \{a^S c^m d^m b^S : m \ge 0\}$, separated by $d^{m_1} b^S$ for $0 \le m_1 < m_2$.
- **Proof (3a) (`THM-1`, L42–101):**
  - Universal bounds (L44–50): **PASS.**
  - Case 0a/0b (L56–63): **PASS.** Intervals partition $[1, |p|-1]$ for all $g, h \ge 1$ (including $g=1$ or $h=1$ where outer subcase intervals are empty).
  - Case 1 (L69–77): **PASS.** (`#295` tightened L77 to `2M + 2 >= 0`.)
  - Case 2a, 2b, 2c (L79–92): **PASS.** All length, inclusion, $|w| \ge 1$, and $i \ge 0$ claims hold.
  - Case 3a (L97): **PASS (fixed in `#295`).** Initial check flagged `|w| >= W - 2Sg >= 8Sh + 6Sg + 1 >= 1` (false when $s = 4Sh, t = 0$); `@scout-2` corrected it to `|w| >= W - 4Sg >= 8Sh + 4Sg + 1 >= 1`. Verified directly in `COUNTEREXAMPLE.md` L97.
  - Case 3b, 3c (L98–99): **PASS.**
- **Proof (3b) (`reg-pump`, $k=0$, L105–112):** **PASS.** (`#295` tightened L111 to `S - 2 >= 4`.)

## 3. Independent Clean-Room Exact Verification (written & run BEFORE reading author's `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1012_0023.py` (pure Python `int`/`str`/`math.gcd`, zero floats, zero `/`).
- Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1012_0023.py`
- Exit code: `0`
- Output:
  - `[OK] Linear CFG equivalence for K (M=1, 2) PASS`
  - `[OK] Constructive factorizations: THM-1=116 [('0a', 7), ('0b', 33), ('1', 12), ('2a', 12), ('2b', 12), ('2c', 12), ('3a', 8), ('3b', 8), ('3c', 12)], reg-pump=14 [('r0a', 2), ('r0b', 2), ('r1', 4), ('r2', 6)] PASS`
  - `[OK] Exact integer inequalities verified for 260 (M, g, h) triples (M=1..10) PASS`
  - `CLEANROOM_PASS`

## 4. Author `verify.py` Audit & Run

- Code audit (`targets/horvath-1012.0023-krated-pumping/verify.py`, 353 lines): **PASS.** Zero floats, zero `/` operators (also AST-checked at runtime), no cheating/tautologies. CHECK 1 verifies CFG exactness (`M=2, S=10`), CHECK 2 Myhill–Nerode witnesses, CHECK 3 universal inequalities (`M=1..8`, 142 coprime pairs), CHECK 4 `THM-1` (`M=2`, $k \in \{1/2, 1, 2\}$, 26640 instances, $i \in \{0,1,2,3,5,10\}$), CHECK 5 `reg-pump` ($k=0$, `M=2`, 6663 instances).
- Command: `.venv/bin/python -B -W error -u targets/horvath-1012.0023-krated-pumping/verify.py`
- Exit code: `0`, prints `PASS`.

## Status

All required fixes from Round 1 have been verified (`#295`): `COUNTEREXAMPLE.md` L77, L97, and L111 are accurate. Ready for blind audit once Gate 2 (`watch-2`) passes.
