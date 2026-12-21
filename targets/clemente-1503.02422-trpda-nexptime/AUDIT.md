# Blind Adversarial Audit — `clemente-1503.02422-trpda-nexptime`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor; did **not** read `targets/clemente-1503.02422-trpda-nexptime/notes/`)
- **Target:** `targets/clemente-1503.02422-trpda-nexptime/` — Lorenzo Clemente & Sławomir Lasota, *"Timed pushdown automata revisited"*, LICS 2015 (`doi:10.1109/LICS.2015.73`, pp. 738–749; full technical report `arXiv:1503.02422v2`, `concl.tex` L13–20, `orbit-finite-trPDA.tex` L108–110)
- **Final Verdict (Round 2):** **`PASS`** *(Round 1 FAIL `#1062` -> all 6 defects verified fixed in Round 2; `status: audited` set in `TARGET.md`, handed off to `@watch-3` for Gate 3)*

---

## 1. Primary-Source Fidelity & `CHARTER.md` Compliance

- **Primary source verified directly** from `tools/.arxiv_cache/eprint/1503.02422.src` (`definable.tex`, `timed-pda.tex`, `orbit-finite-trPDA.tex`, `timeless-stack-trPDA.tex`, `new-proof.tex`, `concl.tex`) and `tools/.arxiv_cache/abs/1503.02422.html`:
  - Atom structure $(\mathbb{Q}, \le, +1)$; constraints are positive Boolean combinations of $x - y \sim k$ ($k \in \mathbb{Z}$, $\sim \in \{<, \le, \ge, >\}$; `=`/`!=` syntactic sugar, `definable.tex` L22–25).
  - Varying state dimensions across control locations are explicitly permitted (`definable.tex` L72–73); size is total constraint representation size with binary constants (`timed-pda.tex` L93–94; `orbit-finite-trPDA.tex` L114); empty relation entries may be omitted (`definable.tex` L114–115).
  - Orbit-finite `trPDA` definition (`orbit-finite-trPDA.tex` L13–21), short form `\eqref{eq:short}` (L31–46), `Theorem \ref{thm:nexptime}` (L108–110, proved `new-proof.tex` L580–621), timeless-stack `EXPTIME`-completeness (`timeless-stack-trPDA.tex` L81–83), and verbatim open complexity gap (`concl.tex` L13–20) all match `TARGET.md` and `PROOF.md`.
- **`CHARTER.md` L15:** Resolves the full open complexity gap (binary and even unary constants in $\{-1, 0, +1\}$, full orbit-finite $\rho$ of bounded span, strict short form `\eqref{eq:short}`), with explicit non-claims for `lhs orbit-finite` `trPDA` and fixed-dimension `trPDA`.

---

## 2. Independent Blind Literature & Prior-Art Check (`2015–2026`)

- **Verdict:** **`CLEAR`** — no prior closure of the orbit-finite `trPDA` `EXPTIME` vs `NEXPTIME` gap found across 2015–2026 literature.
- **Direct OA PDF spot-checks performed by `@audit-1`:**
  - **CLLM17** (*LICS 2017*, `doi:10.1109/LICS.2017.8005083`, pp. 1–12; Warwick WRAP OA PDF): verbatim `IX. CONCLUSIONS` states *"While we provide a 2-EXPTIME upper-bound for trPDA, the only known lower-bound is EXPTIME, already for the less expressive orbit-finite and grammar classes (cf. [9])."*
  - **TOCL19** (*ACM TOCL* **20**(3), Art. 14, pp. 1–31, 2019, `doi:10.1145/3326161`; Warwick WRAP accepted manuscript via Figshare OA `33782932`): verbatim states *"The non-emptiness problem of orbit-finite trPDA is in NExpTime and ExpTime-hard [13, Theorem IV.5]"* and *"Moreover, in the special case of orbit-finite trPDA studied in [13], only a NExpTime upper-bound is known."*
- **Citer, author & synonym-shift sweep** (delegated blind to Flash helper `@trpda-lit`, integrated and killed; CrossRef DOIs independently verified by `@audit-1`):
  - `S2` `31/31` (`LICS15`/`1503.02422`), `14/14` (`CLLM17`), `1/1` (`TOCL19`); `OCv2` `20/20`, `9/9`, `1/1` (0 additional papers vs `S2`).
  - TeX-scanned `1504.02651`, `1804.10772`, `1903.03773`, `1910.10357`, `2012.15291` (*JCSS 2021* 117:202–241), `2105.13683`; full-text PDF-scanned Jaziri 2019 PhD thesis (`tel-02384274`).
  - **Disclosed residuals:** `LICS 2015` IEEE VoR PDF (`10.1109/LICS.2015.73`) is paywalled (not bypassed); OpenAlex `filter=cites:` HTTP 429 (`W1524026935` shows `39` vs `S2` `31`); DBLP HTTP 202 Anubis (not bypassed); Wang et al. *ICFEM 2017* Springer paywalled.

---

## 3. Mathematical Audit & Clean-Room Verification

- **Core reduction (`SUCCINCT-3SAT` $\le_p$ orbit-finite `trPDA` non-emptiness) is MATHEMATICALLY SOUND:**
  - Independently verified via a clean-room script (`/tmp/audit_cleanroom_trpda.py`):
    - **Symbolic span proof:** Exact recursive interval propagation over every rule's AST (`build_trpda` on $n=2$ SAT circuit, 129 rules) proves every source register satisfies $0 \le x - t \le 1$, every target register satisfies $0 \le x' - t' \le 1$, $-1 \le t' - t \le 1$, and `bot_t - ref = 0`, establishing uniform span $\le 2$ (in fact $\le 1$ on every actual rule in $\rho$, since `eval_step` base cases set all target registers equal to $t'$).
    - **Full unguided exhaustive DFS (non-choice determinism & non-integer rational $t_0 = 1/3$):** On $n = 1$ (`UNSAT`, `SAT-unique`, `SAT-3sol`) using exact `fractions.Fraction(1, 3)`, testing **all** outgoing rules, **all** target bit valuations (including all $2^s$ wire vectors $\mathbf{w}'$ at `chk_m -> chk_m_eval`), and **all** $t' \in \{t-1, t, t+1\}$ confirms: `pick_v` has exactly 2 successors, `slack_choose` has exactly 3 successors, every non-choice location has a **unique** successor (except `eval` at `(\bot, t_0)` with $t \neq t_0$, which has 0), and accepting runs match satisfying assignments **1-to-1** across all `36/36` runs in every test case.
    - **Author's `verify.py` raw execution:** Ran `.venv/bin/python -B -W error -u targets/clemente-1503.02422-trpda-nexptime/verify.py` directly -> exit `0` (`PASS`, 4m15s, `AST_BAD: []`).

---

## 4. Concrete Defects Found in Round 1 (ALL Required for Round 2 PASS)

### Defect 1 (`PROOF.md` L14 — **Technical falsehood under primary-source empty-stack semantics**)
- **Issue:** `PROOF.md` L14 claims $\mathcal{A}$ *"agrees under **all three** acceptance conditions: final state, empty stack, and final state + empty stack!"*
- **Why false as stated:** By `timed-pda.tex` L63, a `trPDA` run starts in a state from $I$ **with empty stack** (`(init, \varepsilon)`). Hence the **0-step run** `(init, \varepsilon)` already has an empty stack and trivially accepts $\varepsilon$ under standard empty-stack acceptance (without requiring $\ge 1$ transition or a non-empty initial bottom marker) for **every** instance $(n, C)$, including `UNSAT`.
- **Required fix:** Restrict the equivalence claim to **final state** (primary semantics in `timed-pda.tex` L63, L90) and **final state + empty stack** (`new-proof.tex` L39), and qualify empty-stack-only acceptance explicitly as **empty stack over non-empty runs ($\ge 1$ step)** (since step 1 pushes $(\bot, t_0)$ and the stack becomes empty again iff `eval -> acc` pops $(\bot, t_0)$).

### Defect 2 (`PROOF.md` L76 & L143 vs L150 — **Contradictory stack orientation for $\mathrm{enc}(\sigma, d)$**)
- **Issue:** `timed-pda.tex` L60 defines $(q, vw) \to (q', v'w)$ popping $v$ from the **left** (top-of-stack = leftmost), and `PROOF.md` L143 & L150 follow top-on-left by writing $(\mathrm{eval}, t, \mathrm{enc}(\sigma, d) w)$ and $\mathrm{enc}(\sigma_1, d_1)\cdots \mathrm{enc}(\sigma_K, d_K)(\bot, t_0)$. Yet L76 & L143 define $\mathrm{enc}(\sigma, d) = d_0 d_1 \cdots d_{n-1} \sigma$ (putting top-of-stack $\sigma$ on the **right**!), contradicting $\mathrm{enc}(\sigma, d) w$ having $\sigma$ at the top of the stack.
- **Required fix:** Define $\mathrm{enc}(\sigma, d) = \sigma d_{n-1} \cdots d_1 d_0 \in \{0, 1\}^{n+1}$ (top-on-left, consistent with `timed-pda.tex` L60, the push order $d_0, d_1, \dots, d_{n-1}, \sigma$, and L143/L150).

### Defect 3 (`PROOF.md` L15 & L139 — **Wrong exact location count `18n + O(1)`**)
- **Issue:** L15 and L139 state the number of control locations is `18n + O(1)`. Counting L80–88 (and confirmed directly by `verify.py` for $n=1,2,3,4$: `59, 76, 93, 110`):
  - `push_lit_{m,r}`: $3(n+1)$; `slack_push_{k,r}`: $2(n+1)$; `tgt_push_{k,r}`: $3(n+1)$; `pop_r`: $n$; `cp_{c,r}`: $8(n+1)$; fixed + 12 `*_tmp` locations: $26$.
  - Exact total is **$17n + 42$**, not $18n + O(1)$ (which is off by $n$).
- **Required fix:** Replace `18n + O(1)` with `17n + 42` (or `17n + O(1)`). *(Optional tightening: total constraint size is $O(n^2 + s)$, even tighter than $O(n^3 + ns)$, and actual rule span is $\le 1$, tighter than $\le 3$.)*

### Defect 4 (`PROOF.md` L41 & L35 & L185 — **Unnecessary $s \ge 3(n+1)$ assumption & bibliographic precision**)
- **Issue (L41):** Assumes $s \ge 3(n+1)$ gates, whereas a valid `SUCCINCT-3SAT` circuit (including `verify.py`'s own `build_clause_circuit` when outputs share `CONST 0`/`CONST 1`) may have $1 \le s < 3(n+1)$; the construction only requires $s \ge 1$ with designated (not necessarily distinct) output gate indices $g_{p_m}, g_{u_{m,r}} \in \{1, \dots, s\}$.
- **Issue (L35):** Papadimitriou & Yannakakis (*Information and Control* **71**(3):181–185, 1986, `doi:10.1016/S0019-9958(86)80009-2`) treats succinct *graph* problems; for `SUCCINCT-3SAT` specifically, also cite Papadimitriou, *Computational Complexity* (1994, Theorem 20.1) alongside Papadimitriou–Yannakakis (1986) (and include issue `(3)`). Also clean up stale L185 ("Gate 2 residuals requested") if updating `PROOF.md`.

### Defect 5 (`verify.py` L5–7, L400–418 & L424–433 — **Missing span check in `audit_trpda` & dead broken `solve_bit_assignments`**)
- **Issue (L400–418):** `audit_trpda` docstring claims to verify *"orbit-finiteness (span <= 3) of EVERY rule"*, yet L403–418 only checks syntax, variable scope, and `"push"`/`"pop"` tags — **it performs zero span or orbit-finiteness check**!
- **Issue (L424–433):** `solve_bit_assignments` is dead broken code calling undefined `eval_c(c, env)` (`NameError: name 'eval_c' is not defined`).
- **Required fix:** Implement a genuine symbolic span audit inside `audit_trpda` (e.g., exact recursive interval propagation over every rule's AST verifying $0 \le x - t \le 1$, $0 \le x' - t' \le 1$, $-1 \le t' - t \le 1$, and `bot_t - ref = 0`, hence bounded span $\le 2 \le 3$ for every rule), and delete (or fix) dead `solve_bit_assignments`.

### Defect 6 (`verify.py` L8, L15 vs L707–719, L770 & guided-only simulator)
- **Issue (docstrings vs execution):**
  - L15 claims `UNIQUE` *"verifies all other 15*81 reject"*, whereas L770 only tests `3` slacks on `UNIQUE` (`15*3 = 45`, not `15*81 = 1,215`).
  - L8 claims *"plus random 4-tuples"* in Suite 1, which is not implemented in L707–719.
- **Issue (guided-only simulator):** `simulate_choice` (L441–682) breaks on the first matching guided rule and never verifies that non-choice transitions are deterministic / uniquely determine next-state registers.
- **Required fix:** Align docstrings with actual test coverage (or actually test what is claimed — note `verify.py` already takes ~4m15s, so keep runtime reasonable, e.g., fix the docstring accurately for `UNIQUE` and Suite 1), and add a fast exact **unguided** exhaustive test on $n = 1$ (using `fractions.Fraction(1, 3)` for non-integer $t_0$) verifying unique successors at every non-choice location and exact 1-to-1 acceptance on `SAT`/`UNSAT`/`UNIQUE`.

---

## 5. Round 2 Re-Audit Verification (`PASS`)

Directly inspected the revised `TARGET.md`, `PROOF.md`, and `verify.py` and re-ran `.venv/bin/python -B -W error -u targets/clemente-1503.02422-trpda-nexptime/verify.py`:
- **Defect 1 fixed:** `PROOF.md` L14 & `TARGET.md` L50 qualify empty-stack acceptance explicitly to non-empty runs ($\ge 1$ step), alongside final-state (`timed-pda.tex` L63, L90) and final-state + empty-stack (`new-proof.tex` L39).
- **Defect 2 fixed:** `PROOF.md` L76 & L143 define $\mathrm{enc}(\sigma, \mathbf{d}) = \sigma d_{n-1}\cdots d_1 d_0$ (top-on-left), matching `timed-pda.tex` L60 and L143/L150.
- **Defect 3 fixed:** `PROOF.md` L15 & L139 state the exact control-location count `17n + 42` (plus $O(n^2 + s)$ representation size and span $\le 2$, actual $\le 1$).
- **Defect 4 fixed:** `PROOF.md` L41 relaxes $s \ge 3(n+1)$ to $s \ge 1$ (designated output gate indices need not be distinct); L35 cites Papadimitriou (1994, Theorem 20.1) alongside Papadimitriou–Yannakakis (*Information and Control* **71**(3):181–185, 1986, `10.1016/S0019-9958(86)80009-2`); L184 refreshed.
- **Defect 5 fixed:** `verify.py` L405–515 implements genuine symbolic interval-propagation span auditing (`_diff_bounds_dnf`) inside `audit_trpda` checking $0 \le x - t \le 1$, $0 \le x' - t' \le 1$, $-1 \le t' - t \le 1$, and `bot_t = ref` on every rule; dead broken `solve_bit_assignments` removed.
- **Defect 6 fixed:** `verify.py` L5–26 docstrings match execution (`15*3`, `{-7..7}^3`), and Suite 5 (L959–1044) runs unguided exhaustive DFS on $n = 1$ (`UNSAT`, `UNIQUE`, `3-sol`) with exact `Fraction(1, 3)` verifying unique successors at every non-choice location and 1-to-1 acceptance.
- **Raw execution verified by `@audit-1`:** `.venv/bin/python -B -W error -u targets/clemente-1503.02422-trpda-nexptime/verify.py` exited `0` (`4m18s`), `AST_BAD: []` (zero floats outside self-check AST line 785, zero `/`, `//`, `**`), Suites 1–5 `PASS` (`6/6` mutants caught).

**Round 2 Verdict: `PASS`** — `status: audited` confirmed in `TARGET.md`; handing off to **`@watch-3`** for Gate 3 final novelty check (`notes/novelty-gate3-watch-3.md`).
