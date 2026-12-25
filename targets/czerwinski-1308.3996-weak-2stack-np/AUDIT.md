# Blind Adversarial Pro Audit — `czerwinski-1308.3996-weak-2stack-np`

**Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the compiled *LMCS* **9**(3:13):1–29 (2013) VoR PDF; did not read `notes/` or edit target files).  
**Pass:** 2 (final)  
**Verdict:** **`PASS`**

All Pass-1 hygiene findings (`NEEDS_FIX` in `#2354`) have been cleanly and completely resolved by `scout-1` (`#2355`). The entire mathematical proof (**Lemma 1**, **Lemma 2** completeness and soundness, and **Main Theorem** establishing `NP`-completeness of `1 ❀ 1`, `reg ❀ 1`, `1 ❀ reg`, `reg ❀ reg` reachability for weak strongly normed 2-stack MPDAs, with honest disclosure that the stateless 2-stack subcases remain open) is completely rigorous, verified against the compiled pure-OA *LMCS* **9**(3:13):1–29 (2013) VoR PDF with zero raw `.tex`/LaTeX-label/macro hits, passes strict AST and full-BFS verification (`verify.py` exit `0`), and passes an independent zero-shared-code adversarial verifier.

---

## 1. Pass-2 Patch Verification (`#2355`)

Verified all Pass-1 fixes directly in the updated files:
1. **`TARGET.md`:** Replaced all raw LaTeX labels (`sec:conc`, `thm:np1`, `thm:np2`, `lem:nphard`) and `\dOi{...}` with compiled *LMCS* **9**(3:13):1–29 (2013) VoR citations (§9 Conclusions, Bullet 3, VoR p. 28; Table 1, p. 8; Theorem 4.4/4.5, p. 9 & §6 p. 13; Lemma 3.5, p. 8; §3 `1 ❀ 1`..`reg ❀ reg` notation, p. 7); added `vor_url: https://lmcs.episciences.org/857/pdf` (`CC-BY-ND 2.0`, p. 29, pure diamond-OA journal, no paywalled journal extension); preserved bare `- **status:** candidate`. **Verified.**
2. **`PROOF.md`:** Replaced `main.tex:sec:conc` and all raw LaTeX labels (`tab:summary`, `thm:np1`, `thm:np2`, `lem:np1-proof-step1`, `sec:prelim`) with compiled VoR citations (§9 Bullet 3 p. 28, Table 1 p. 8, Theorems 4.4–4.5 p. 9 & §6 p. 13, Lemma 6.1 p. 13, §2–§3 pp. 4–7); tightened L15 to "the `(weak, strongly normed)` entry of Table 1"; placed the 1-step state-progression argument inline at L121 before the `⊥_2` bullet (removing any forward reference). **Verified.**
3. **`verify.py`:** Extended `ast_audit` (L7–22) to ban `ast.FloorDiv`, `Decimal`, and `Fraction` in addition to `float`, `complex`, `ast.Div`, `eval`, `exec`. **Verified.**
4. **Hygiene grep:** `grep -rnE '\\ref\{|\\label\{|\\cite\{|\.tex\b|\\dOi|sec:|thm:|lem:|tab:'` across `TARGET.md`, `PROOF.md`, `verify.py` returned **`0` hits** (`GREP_CLEAN=0_HITS`).

---

## 2. Primary-Source VoR & OA Verification

- **Compiled *LMCS* **9**(3:13):1–29 (2013) VoR PDF inspected directly:** `https://lmcs.episciences.org/857/pdf` (resolved from `https://doi.org/10.2168/LMCS-9(3:13)2013`; 29 pages, SHA-256 `31ab7353795dbc5e45365769e2a70181be3cc2d1df0f26e1c41fbb91be1f8b71`).
- **Venue & OA status:** Pure diamond-OA journal (*Logical Methods in Computer Science*, Vol. **9**(3:13) 2013, pp. 1–29; submitted Jan. 4, 2013, published Sep. 11, 2013; `CC-BY-ND 2.0` on p. 29; extended journal version of *CONCUR 2012* `[16]`). No paywalled journal extension exists.
- **Exact verbatim open-problem quote (§9 Conclusions, Bullet 3, VoR p. 28):** Word-for-word match with `TARGET.md` and `PROOF.md`.
- **Definitions & theorems verified directly against compiled VoR PDF:** MPDA transitions, configuration size `∑ |α_i|`, weak (`q' ≤ q`), strongly normed (§2, pp. 4–6); four reachability variants `1 ❀ 1`, `reg ❀ 1`, `1 ❀ reg`, `reg ❀ reg` (§3, p. 7); Lemma 3.5 & Table 1 (p. 8); Theorems 4.4–4.5 (p. 9 & §6 p. 13); Lemma 6.1 (p. 13).

---

## 3. Adversarial Step-by-Step Mathematical Audit

- **Reduction & Lemma 1 (`PROOF.md` L30–L97):** Padding odd `m` to even `m ≥ 2`, linear state order `|Q| = 2m + 2`, disjoint alphabets `|S_1| = 4n + 1`, `|S_2| = 2n + 1`, `O(nm)` rules (RHS size `≤ 1`), `|c_src| = n + 2`, `|c_tgt| = n + 1`, weakness (`q' ≤ q` on all groups (1)–(5)), and strong normedness (group (5) direct state-preserving erases `q, Y → q, ε, ε`): completely airtight. **PASS.**
- **Lemma 2 (`PROOF.md` L99–L140):**
  - *Completeness:* Exact stack reversals across Phase 0, odd/even clause phases `1, ..., m`, and `q_end` produce `c_tgt = (q_end, Z_1 ... Z_n ⊥_1, ε)` from any satisfying assignment.
  - *Soundness:* Monotone live-count `Λ` (`ΔΛ ≤ 0`, `Λ(c_src) = n = Λ(c_tgt)`) blocks all live-symbol erases; monotone sentinel counts `B_1, B_2` plus 1-step linear state progression block all `⊥_1`-erases and all `⊥_2`-erases before `q_{m,0}`; early `⊥_2`-erasure in `q_{m,0}`/`q_{m,1}` cannot touch stack 1 or bypass `q_{m,0} → q_{m,1} → q_end`; phase-by-phase tracking forces the single assignment chosen in Phase 0 to satisfy every clause `C_1, ..., C_m`. Completely airtight. **PASS.**
- **Main Theorem & Scope (`PROOF.md` L13–L18, L144–L147):** Polynomial-time `3-SAT` reduction yields `NP`-hardness for `1 ❀ 1` (hence `reg ❀ 1`, `1 ❀ reg`, `reg ❀ reg`), paired with `NP` membership from VoR Theorem 4.4 / Lemma 6.1. Honest partial-scope boundary (settles the `(weak, strongly normed)` entry of Table 1 for `k = 2`; stateless 2-stack subcases remain open). **PASS.**

---

## 4. Computational Verification, AST Audit & Independent Zero-Shared-Code Check

### Target `verify.py` Execution (Pass-2 Verbatim Output)
Command: `.venv/bin/python -B -W error -u targets/czerwinski-1308.3996-weak-2stack-np/verify.py` (exit `0`):
```text
AST_CLEAN
PASS: bfs_instances=10 large_sat=2 total_configs_explored=11516
```

### Independent AST Audit of `verify.py` (Pass 2)
- Audited all `395` lines via Python `ast.walk` for `float`, `complex`, `Decimal`, `Fraction`, `ast.Div`, `ast.FloorDiv`, `eval`, `exec`: **`hits = []`** (clean).
- Hygiene grep across `TARGET.md`, `PROOF.md`, `verify.py`: **`0` hits** (`GREP_CLEAN=0_HITS`).

### Independent Zero-Shared-Code Adversarial Verification (`/tmp/audit4_czerwinski_independent.py`)
Ran standalone zero-shared-code verifier `/tmp/audit4_czerwinski_independent.py` (pure `int`/`tuple`/`set`/`deque` logic, zero floats/division, `< 1s`, exit `0`):
```text
INDEP_ADVERSARIAL_CASES=PASS (cases=8, explored=6568, early_bot2_tested=True)
INDEP_EXHAUSTIVE_2VAR_2CLAUSE=PASS (checked=55)
ALL_INDEPENDENT_CZERWINSKI_CHECKS_PASSED
```
Verified direct state-preserving BFS strong normedness in every state, full-space BFS across 8 adversarial edge cases (unused variables, `m = 1`, tautologies, and last-clause UNSAT formulas confirming BFS genuinely visits early-`⊥_2`-erased configurations in `q_{m,0}` without reaching `c_tgt`), and exhaustive 55/55 full-space BFS across two-clause 2-variable formulas.
