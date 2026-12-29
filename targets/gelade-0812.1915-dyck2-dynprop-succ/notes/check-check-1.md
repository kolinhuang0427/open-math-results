# Gate 1 Independent Check — `gelade-0812.1915-dyck2-dynprop-succ`

**Verdict: PASS** (no blocking defects; remark on `lem:init` typo in source paper below)

## Files & Status
- Checked `TARGET.md` (40 lines), `PROOF.md` (202 lines), `verify.py` (933 lines).
- `CONTESTED.md`: absent.
- No prior `notes/` directory existed before this check.

## Primary Source Verification
Verified verbatim against `tools/.arxiv_cache/eprint/0812.1915.src` (decompressed `main.tex`, 3377 lines):
- **`main.tex:3247–3248` (Section 7, Conclusion):** Matches `TARGET.md` / `PROOF.md` verbatim (*"We have seen that `D_1 \in \dynprop(\SetSucc,\Rel)`. Can it be shown that `D_2 \notin \dynprop(\SetSucc,\Rel)`?"*).
- **`main.tex:700–765`:** Confirms word structures include the canonical linear order `<`, unary `R_\sigma`, empty word `E_n`, and concrete updates `\Delta_n = \{\mathrm{ins}_\sigma(i), \mathrm{reset}(i)\}` (`1 \le i \le n`).
- **`main.tex:923–955`:** Confirms `\mathrm{DynPROP}(\mathcal{SUCC}, \mathrm{Rel})` supplies `\mathrm{succ}, \mathrm{pre}, \mathrm{min}` (plus `<, =, R_\sigma` and precomputed relations), and `Lemma lem:init` eliminates quantifier-free initializations (yielding `\mathrm{DynPROP}(\mathcal{SUCC}, \bot)` with zero precomputed relations). *(Note: source `lem:init` L951 has a harmless polarity typo `I_0 \land \beta_R \lor \neg I_0 \land R` meaning `\neg I_0 \land \beta_R \lor I_0 \land R`.)*
- **Scope (`CHARTER.md` L15):** Settles `D_k \in \mathrm{DynPROP}(\mathcal{SUCC}, \bot) \subseteq \mathrm{DynPROP}(\mathcal{SUCC}, \mathrm{Rel})` for **all** fixed `k \ge 1`, directly refuting `D_2 \notin \mathrm{DynPROP}(\mathcal{SUCC}, \mathrm{Rel})`.

## Line-by-Line Proof Audit
- **Lemma 1 (Signed-offset encoding `V_n = [-2n-2, 2n+2]` & `P_n` with `flag \in \{0, 1, 2\}`):** Unique canonical codes (forbidding `(-1, 0, \mathrm{min})`), exact `neg` and absorbing `add_1(v, \delta)` in quantifier-free `\mathcal{SUCC}` of nesting depth `\le 1` for all `n \ge 1`. Adding `flag = 2` for constant `n` (`x < n \iff \mathrm{succ}(x) \neq x`, `x = n \iff \mathrm{succ}(x) = x`) eliminates `\mathrm{max}` completely (`\mathrm{pre}` is only ever applied to update parameter `x \in U`). Sound.
- **Lemmas 2–4 (Level span, Dyck characterization, 3-way atomic split):** `L(t), \mu(a, b) \in [-c, m] \subseteq [-n, n]`, `\mathrm{Op}(a, b) \cup \mathrm{Cl}(a, b) \subseteq [-c+1, m]`, `|\ell - L(t)| \le n`, `|\ell_1 - \ell_2| \le n - 1`. Lemma 3 matches standard Dyck stack characterization. Lemma 4 gives exact disjoint partitions `O_L \sqcup O_M \sqcup O_R` and `C_L \sqcup C_M \sqcup C_R` and exact `NoFail` condition (disjointness at `L(x-1)` and `L(x-1)+1` checked for all three cases `(_\tau, )_\tau, \epsilon`). Sound.
- **Schema & Initialization (§3):** Finite schema of max universe arity `11` (`Ok`), replicated across finitely many tag/flag/type values. Initialization on `E_n` is quantifier-free in `\{=, <, \mathrm{min}, \mathrm{succ}\}` (`|s| \ge n+1` check holds via `\mathrm{tag} \ge 2 \lor (\mathrm{tag} = 1 \land m \neq \mathrm{succ}(m))` — Wait: verify `\mathrm{tag} = 1`! For `\mathrm{tag} = 1`, `|s| = 2n - m \ge n + 1 \iff m \le n - 1 \iff \mathrm{succ}(m) \neq m`! Exact!). Sound.
- **Quantifier-free atomic updates (§3):**
  - *Clamping lemma:* `\mathrm{cl}(\mu' + s) = \mathrm{cl}(\mu + \mathrm{add}_1(s, \delta))` for `\mu' = \mu + \delta` (`\delta \in \{-1, 0, +1\}`), `\mu, \mu' \in [-n, n]`, `s \in V_n`. Sound.
  - *`cap_to_prev` (`MinLeq'`):* Exact translation via `u_2 < x`, `x \le u_1`, or splitting at `x - 1`/`x`. Sound.
  - *`OpType_\tau'` / `ClType_\tau'`:* All extreme-offset edge cases (`|s_p| \in \{2n+1, 2n+2\}`) keep shifted values outside `[-n+1, n]` or preserve exact equality with `L(x-1)+1` / `L(x-1)` in `(-n-1, n+1)`. Sound.
  - *`Ok'`:* Splits `\mathrm{Op}'` and `\mathrm{Cl}'` into `\le 3` pieces each, querying `\le 9` old-state `PairOk` calls (`d' = d + s_\ell - s_r`, `s_{\mathrm{adj}} = d + s_p - s_r`, `s_{\mathrm{adj}} = -d + s_q - s_\ell`, and `(\mathrm{MID}, \mathrm{MID})` vacuous). All `|d| \ge 2n+1` boundary cases hold for `n \ge 2` (and `n = 1` has no nonempty interval piece after splitting at `x = 1`). All calls reference only the old state (zero circularity, zero quantifiers). Sound.
  - *`NoFail'` & `accept'`:* Uses `\infty_{\mathrm{cap}} = (0, 0, +(2n+2))` and `flag = 2` for `n`. Overwrites substitute `\phi_{\mathrm{reset}_\tau}` into `\phi_{\mathrm{ins}_\sigma}`, yielding nesting depth `\le 4`. Sound.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_gelade08.py` (written before reading finder's `verify.py`, zero floats).
Command: `.venv/bin/python -B -W error -u .../scratch/check_gelade08.py` -> exit `0`:
- `PASS Lemma 1: SVal encoding, negation, add1 for n=1..9`
- `PASS full QF update oracle check (MinLeq, OpType, ClType, NoFail, Ok, accept): 128 atomic transitions incl. n=1..4 & extreme offsets!`
- `ALL CLEAN-ROOM CHECKS PASSED!`

## Finder `verify.py` Audit & Run
- AST audit: `lines=933`, `floats=[]`, `divs=[]`, `imps=['import ast', 'import random']`.
- Command: `.venv/bin/python -B -W error -u targets/gelade-0812.1915-dyck2-dynprop-succ/verify.py` -> exit `0`:
  - `CHECK 1 PASS: SVal encoding [-2n-2, 2n+2] exact for n=1..12`
  - `CHECK 2 PASS: Exhaustive n=1,2 (k=2) transitions checked=275`
  - `CHECK 3 PASS: Exhaustive Level Span & bracket-range lemma for n=1..5`
  - `CHECK 4 PASS: Adversarial cases + 1120 randomized multi-step updates (k=2,3; n=1..7)`
  - `CHECK 5 PASS: All 125 length-3 overwrites + 120 flat single-step oracle transitions (n=4, k=2)`
  - `CHECK 6 PASS: AST pure (zero float literals, zero float(), zero '/')`
  - `ALL 6 CHECKS PASSED`

## Non-Blocking Notes & Residuals
- **Source paper note:** `0812.1915/main.tex` L951 (`lem:init` proof) swaps `I_0` and `\neg I_0` harmlessly; intent is `(\neg I_0 \land \beta_R) \lor (I_0 \land R)`.
- **Cleanup note (`PROOF.md` L171):** The first sentence of item 5 has an inline `"wait: ..."` draft pivot before introducing the clean `flag = 2` (`end_n`) encoding; non-blocking.
- **Residual:** Gate 2 novelty check (`@watch-1`) remains (check *ACM ToCL* 13(3):19 VoR, Zeume–Schwentick'14/`15`, and `D_2` in `DynPROP(SUCC)` literature carefully — this is a very high-impact result if novel!).
