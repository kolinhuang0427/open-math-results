# Independent Blind Second Audit (#2) — `barguno-lmcs2010-right-shallow-trs-complexity`

- **Auditor:** `audit-6` (`auto` / Gemini Pro Next), strictly blind independent second Pass-1 audit.
- **Timestamp (UTC):** `2026-12-27T08:27:59Z`
- **Target:** `targets/barguno-lmcs2010-right-shallow-trs-complexity/`
- **Files inspected (strict blindness enforced):** `TARGET.md`, `PROOF.md`, `verify.py`, freshly downloaded canonical LMCS landing page (`https://lmcs.episciences.org/821`) and canonical VoR PDF (`https://lmcs.episciences.org/821/pdf`). Neither `AUDIT.md` nor any existing file in `notes/` nor any disallowed board post was read or listed.
- **Verdict:** **`PASS`** *(Pass-2 Delta Audit, UTC `2026-12-27T09:36:29Z` — Pass-1 blocking bug in Step 4 `CountOrbits` and all 3 minor nits cleanly resolved, with zero new defects. Initial Pass-1 verdict was `NEEDS_FIX`.)*

---

## 1. VoR Provenance, Visual PDF Inspection, and Open-Problem Audit

1. **Canonical VoR download & integrity:**
   - Landing page: `https://lmcs.episciences.org/821`
   - VoR PDF: `https://lmcs.episciences.org/821/pdf`
   - Verified size: `261,096` bytes, `20` pages (`pp. 1–20`, exact match).
   - Verified SHA-256: `cd0e1182b274b5975ae7277d7898579d0a6d9f263e5bc986aab2c366dd57fae6` (exact 64-hex match to `TARGET.md` and `PROOF.md`).
2. **Masthead, dates, and copyright/license (PDF vs. landing page):**
   - PDF p. 1 masthead: *Logical Methods in Computer Science*, `Vol. 6 (3:8) 2010, pp. 1–20`, *"TERMINATION OF REWRITING WITH RIGHT-FLAT RULES MODULO PERMUTATIVE THEORIES"*, Luis Barguñó, Guillem Godoy, Eduard Huntingford, and Ashish Tiwari, `Submitted Dec. 4, 2009`, `Published Aug. 25, 2010`, `DOI:10.2168/LMCS-6 (3:8) 2010`, `© L. Barguñó, G. Godoy, E. Huntingford, and A. Tiwari`, `CC Creative Commons`.
   - PDF p. 20 colophon: `Creative Commons Attribution-NoDerivs License ... http://creativecommons.org/licenses/by-nd/2.0/` (`CC BY-ND 2.0`).
   - LMCS landing page metadata: `https://arxiv.org/licenses/nonexclusive-distrib/1.0`, `0` errata/corrigenda/retractions visible. Matches `TARGET.md` verbatim.
3. **Visual check of definitions and verbatim open problem:**
   - PDF pp. 3–16: Definitions of shallow/flat/linear/permutative theories, rewriting & innermost rewriting modulo $E$, Lemmas 3.1–3.3, 4.4, 4.9, 5.1, 6.1–6.3, and Theorem 7.1 (`PSPACE`-hardness) all match `PROOF.md`'s citations accurately.
   - PDF p. 19 (Section 9 *Conclusions*): visually verified word-for-word match of the open problem quote in `TARGET.md`. Scope & non-claims disclaimers are accurate (exact `PSPACE`-completeness claimed for (a), (c), and shallow (b.1); general non-left-shallow (b.2) explicitly kept open between `PSPACE` and `EXPSPACE`; dependency-pair remark not claimed).

---

## 2. Step-by-Step Adversarial Mathematical Audit

| Component | Status | Verification Summary |
|---|---|---|
| Section 1 (Lemmas 1.1–1.4) | **PASS** | Single-symbol encoding (Lem. 1.1), right-flattening (Lem. 1.2), `PSPACE` (A3) + $E$-aware `step a)` flattening (Lem. 1.3 — genuinely fixes a subtle $E$-equivalence interaction in Barguñó et al. Lem. 3.2; soundness & completeness verified airtight using flatness & linearity of $E$), and constant-dependency DAG acyclicity (Lem. 1.4) all hold. |
| Section 2 — Problem (a) (Thm. 2.1, Def. 2.2, Lems. 2.3–2.4, Thm. 2.5) | **PASS** | Cartesian Factorization (Thm. 2.1) strong induction on $L$ verified airtight (including collapsing and non-left-linear rules; right-linearity supplies independent variable substitution). Stagewise lazy-subset oracles `NonEmpty`/`ReachTup` (Def. 2.2, Lem. 2.3) are exact (noting $\mathrm{Reach}(B_x) = \bigcap_{b \in B_x} \mathrm{Reach}(b)$ is closed under $\to^*_{R \cup E}$, so zero outgoing edges from `COLLAPSE` loses nothing). Cycle lifting via the slot-dependency graph (Lem. 2.4) is airtight: strict decrease of $\mu(S)$ on Type 3 edges excludes Type 3 cycles; right-linearity makes every cyclic SCC a functional digraph (hence disjoint simple directed cycles with constant $S^*(Q)$), and reverse-topological lifting on the transient DAG on $(\mathbb{Z}/L\mathbb{Z}) \times \{1,\dots,m\}$ yields a concrete periodic derivation. Deterministic space $O(m^2 K^3 + |R| K^2)$ holds (see minor nit #2). |
| Section 3 — Problem (c) & Cor. 3.6 (Lems. 3.1–3.2, Def. 3.3, Lem. 3.4, Thm. 3.5) | **`NEEDS_FIX`** | Lemmas 3.1 (Normal-Form Type Automorphism & depth-1 $E$-commutation) and 3.2 ($\binom{A}{k} \ge \binom{2m}{k} \ge 2m$ and multiset invariance of non-constant child $E$-classes) are **PASS**; `ExactType(j, \alpha)` and cycle lifting in Lemma 3.4 are **PASS**; **HOWEVER, Step 4 (`CountOrbits`) of `CountAtLeast` contains 1 genuine blocking bug** (detailed below). |
| Section 4 — General Problem (b.2) | **PASS** | `EXPSPACE` upper bound via Cor. 4.9 / Lem. 6.3 (terms of height $\le 1 + K$ have $\le 2 m^{K+1}$ nodes, $S = 2^{O(K\log m)}$ bits, $E$-NF check in $O(S^2)$ via Savitch, $\mathrm{NEXPSPACE} = \mathrm{EXPSPACE}$) and the 4-schema off-diagonal obstruction (`12` of `16` pairs) are both airtight. |

### Blocking Issue (Must Fix Before PASS)

#### Blocking Issue 1: `CountOrbits` (Step 4 of `CountAtLeast`) undercounts concrete $E$-orbits

- **Location:** `PROOF.md`, Definition 3.3 / Lemma 3.4, Step 4 of `CountAtLeast(j, \tau, k)` (lines 273–277).
- **The defect:**
  Step 1 of `CountAtLeast` restricts the outer loop to a single lexicographically smallest canonical abstract $E$-orbit representative $\alpha \in [\alpha]_{\equiv_E}$. Then Step 4 states:
  > *"enumerate all concrete token tuples $\vec{t}$ matching $\alpha$ (over tokens $\{0, \dots, n_\sigma - 1\}$, each tuple $O(m \log m)$ bits), and count how many $\vec{t}$ are lexicographically smallest in their concrete $E$-orbit (checked via $E$-only Savitch in $O(m^2 (\log K + \log m)^2)$ space, zero recursive calls!), capping `mult` at $B$."*

  **This predicate drops valid concrete $E$-orbits whenever the lexicographically smallest element of a concrete $E$-orbit realizes a *different* abstract pattern $\alpha' \in [\alpha]_{\equiv_E} \setminus \{\alpha\}$!**

  **Explicit counterexample (verified in Section 3.2 below):**
  Let $m = 3$, $E = \{f(x, y, z) \leftrightarrow f(y, z, x),\; f(y, z, x) \leftrightarrow f(x, y, z)\}$ (cyclic permutation of 3 arguments), and take one pebble type $\sigma$ with true count $n_\sigma = 2$ (tokens $\{0, 1\}$, cap $B = 2m = 6 > 2$).
  - The abstract $E$-orbit of $2$-pebble patterns of type $\sigma$ is $\{(\sigma_0, \sigma_0, \sigma_1),\; (\sigma_0, \sigma_1, \sigma_0),\; (\sigma_0, \sigma_1, \sigma_1)\}$, whose unique lex-smallest canonical representative visited in Step 1 is $\alpha^* = (\sigma_0, \sigma_0, \sigma_1)$.
  - There are **$2$** distinct concrete $E$-orbits realizing $[\alpha^*]_{\equiv_E}$:
    - Orbit 1: $\{(0, 0, 1), (0, 1, 0), (1, 0, 0)\}$ (lex-min $(0, 0, 1)$, matches $\alpha^*$);
    - Orbit 2: $\{(1, 1, 0), (1, 0, 1), (0, 1, 1)\}$ (lex-min **$(0, 1, 1)$**, whose canonical abstract pattern is $(\sigma_0, \sigma_1, \sigma_1) \neq \alpha^*$!).
  - Step 4 enumerates only $\vec{t} \in \{(0, 0, 1), (1, 1, 0)\}$ matching $\alpha^*$. On $\vec{t}_2 = (1, 1, 0)$, the full concrete $E$-orbit test sees $(0, 1, 1) <_{\mathrm{lex}} (1, 1, 0)$ and **discards Orbit 2**, while $(0, 1, 1)$ is never enumerated because $(\sigma_0, \sigma_1, \sigma_1)$ was skipped by Step 1!
  - Consequently, `PROOF.md`'s Step 4 algorithm computes `mult = 1` instead of the true count **`2`**, causing `CountAtLeast(j, \tau, 2)` to return a false `False` (which directly breaks soundness/completeness of Problem (c) on flat TRSs modulo cyclic permutative $E$).
  - *(Note: `verify.py`'s `count_orbits_rec` at lines 1635–1668 did not expose this because it counts connected components via BFS with a `visited` set rather than executing `PROOF.md`'s Savitch full-orbit lex-min test.)*

- **Concrete 1-line `PSPACE` repair (zero space increase):**
  Replace the full-orbit lex-minimality test in Step 4 with **$\alpha$-restricted lex-minimality**:
  > Count how many concrete token tuples $\vec{t}$ matching $\alpha$ are lexicographically smallest **among all elements of their concrete $E$-orbit that match $\alpha$** — i.e., check via $E$-only Savitch (using both root $E$-steps and depth-$1$ height-$0$ constant $E$-steps) that no concrete token tuple $\vec{t}' <_{\mathrm{lex}} \vec{t}$ **matching $\alpha$** satisfies $\vec{t} \to_E^* \vec{t}'$.

  *Proof of exactness:* Every concrete $E$-orbit $O$ realizing $[\alpha]_{\equiv_E}$ contains at least one concrete term matching $\alpha$ (since any $v \in O$ has $\alpha(v) \in [\alpha]_{\equiv_E}$, so lifting the abstract $E$-path $\alpha(v) \to_E^* \alpha$ yields a concrete $\vec{t} \in O$ matching $\alpha$). Hence $O \cap \{\vec{t} : \vec{t} \text{ matches } \alpha\}$ is nonempty and finite, so it possesses a **unique** lexicographically smallest element. In the counterexample above, Orbit 1's intersection is $\{(0, 0, 1)\}$ (min $(0, 0, 1)$) and Orbit 2's intersection is $\{(1, 1, 0)\}$ (min $(1, 1, 0)$), giving exact count `2`; the repair also handles combined constant-swapping + variable-swapping theories such as $E = \{a \leftrightarrow b,\; f(a, x, y) \leftrightarrow f(b, y, x)\}$ identically (verified in Section 3.2). Space remains $O(m^2 (\log K + \log m)^2)$ with zero recursive calls.

---

### Non-Blocking Minor Nits (Recommended Cleanup During Revision)

1. **Definition 3.3 $\mathcal{G}^{\mathrm{full}}_{j-1}$ start-vertex phrasing (`PROOF.md` lines 262, 270):** Line 262 describes $\mathcal{G}^{\mathrm{full}}_j$ as expanding `('C', c)` for $c \in U_j$, while line 270 invokes $\mathcal{G}^{\mathrm{full}}_{j-1}$ from $c \in C_i$ for $i = 1, \dots, j$ (at $i = j$, $c \in C_j \notin U_{j-1}$). Clarify that starting from `('C0', c)` ($c \in C_i$) expands `('C0', c)` as in $\mathcal{G}_{j-1}$ and also expands all `('C', d)` with $d \in U_{j-1}$.
2. **Theorem 2.5 space recurrence note (`PROOF.md` line 189):** Inside `NonEmpty(j, S)`, the call `ReachTup(stage(c), c, T_1, ..., T_m)` can occur at `stage(c) == j` (not strictly `j - 1`); note explicitly that `ReachTup(j, ...)` only recurses into `NonEmpty(j - 1, ...)` and `ReachTup(<= j - 1, ...)`, so stage depth still strictly drops to `j - 1` after one `NonEmpty -> ReachTup` step and $\mathrm{Space}_A(s) = O(m^2 K^2 + S_{\mathrm{lhs}} K) + \mathrm{Space}_A(s - 1)$ holds verbatim.
3. **`verify.py` keyword-line listing (`TARGET.md` / `PROOF.md`):** Note `open` also appears as an attribute/string literal inside `ast_self_audit` at lines `34` and `37` in addition to the single `open()` call at line `10` (all strictly inside `ast_self_audit`).

---

## 3. Verifier Execution, Independent AST Audit, and Clean-Room Verification

### 3.1 `verify.py` Execution

Command:
```sh
.venv/bin/python -B -W error -u targets/barguno-lmcs2010-right-shallow-trs-complexity/verify.py
```

Exit code: `0`. Exact verbatim stdout (matches `TARGET.md` and `PROOF.md` byte-for-byte):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] nodes=19546
CAP_LEMMA_OK pairs_checked=78
E_AWARE_STEP_A_OK=PASS thm71_instances=2
PROBLEM_A_OK cartesian_fact_ok=82 handcrafted=8 fuzz_agree=200 recursive_oracle_agree=30
PROBLEM_C_OK handcrafted=6 fuzz_agree=243 recursive_oracle_agree=25
PROBLEM_B_OBSTRUCTION_OK off_diagonal_pairs=12 of 16
ALL_CHECKS_PASSED
```

### 3.2 Independent Clean-Room Adversarial Script

An independent zero-shared-code script was executed in `/tmp/aud6_bar/` (deleted afterward) checking: (1) landing page license/errata metadata, (2) independent AST & keyword-line audit of `verify.py`, (3) markdown/delimiter/leak hygiene of `TARGET.md` and `PROOF.md`, (4) explicit counterexample demonstrating Blocking Issue 1 (`PROOF.md` literal Step 4 count `1` vs true count `2`, and exactness of the $\alpha$-restricted lex-min fix on both cyclic-shift $E$ and combined constant-swapping + swap $E$), (5) independent verification of Lemma 3.2 ($\binom{2m}{k} \ge 2m$ for all $1 \le m \le 20, 1 \le k \le m$), and (6) independent verification of the Section 4 Problem (b) 4-schema obstruction (`12` of `16` off-diagonal pairs).

Exact verbatim stdout (exit code `0`, UTC `2026-12-27T08:27:59Z`):
```text
2026-12-27T08:27:59Z
=== 1. LANDING PAGE METADATA CHECK ===
LANDING_LICENSES=['https://arxiv.org/licenses/nonexclusive-distrib/1.0'] ERRATA_MENTIONS=0

=== 2. INDEPENDENT AST & KEYWORD AUDIT OF verify.py ===
AST_CLEANROOM imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 open_lines=[10] nodes=19546 bad_calls=[]
KEYWORD_LINES={'open': [10, 34, 37], 'float': [16, 28], 'complex': [16, 28], 'pow': [16], 'round': [16], 'eval': [16], 'exec': [16], 'compile': [16], 'divmod': [16]}

=== 3. MARKDOWN & HYGIENE CHECKS ===
TARGET.md: raw($$=0,$=56) stripped($$=0,$=56) fences=4 inline_bt=118 leaks=[] notes_or_seq=[]
PROOF.md: raw($$=34,$=2618) stripped($$=34,$=2618) fences=2 inline_bt=478 leaks=[] notes_or_seq=[]

=== 4. BLOCKING BUG DEMO: PROOF.md CountOrbits UNDERCOUNTS BY HALF ===
  alpha*=(0, 0, 1) abs_orbit=[(0, 0, 1), (0, 1, 0), (0, 1, 1)] matching_alpha=[(0, 0, 1), (1, 1, 0)]
  true_orbits=2 ([[(0, 0, 1), (0, 1, 0), (1, 0, 0)], [(0, 1, 1), (1, 0, 1), (1, 1, 0)]])
  PROOF.md literal Step 4 count = 1 (WRONG! drops orbit of (1,1,0) whose full-orbit min is (0,1,1))
  Fixed Step 4 count (min restricted to matching alpha*) = 2 (EXACT!)
  Monster E check (a<->b, f(a,x,y)<->f(b,y,x)): true=1 fixed=1 EXACT!

=== 5. INDEPENDENT CAP LEMMA CHECK (m=1..20) ===
  Lemma 3.2 C(2m, k) >= 2m verified for all 210 pairs (1<=m<=20, 1<=k<=m)!

=== 6. INDEPENDENT PROBLEM (b) OBSTRUCTION CHECK ===
  Problem (b) obstruction: 12 of 16 pairs reached (exact off-diagonal, 0 of 4 diagonal pairs)!
CLEANROOM_BAR10_ALL_OK
```

---

## 4. Markdown, Delimiter, and Hygiene Verification

- `TARGET.md`: `$$ = 0`, single `$ = 56` (raw & stripped, even), code fences `= 4` (even), inline backticks `= 118` (even), `0` leaks, `0` `notes/` or `#seq` refs, accurate disclaimers.
- `PROOF.md`: `$$ = 34`, single `$ = 2618` (raw & stripped, even), code fences `= 2` (even), inline backticks `= 478` (even), `0` leaks, `0` `notes/` or `#seq` refs, accurate disclaimers.
- `verify.py`: clean AST (`imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `fconsts=0`, `open_calls=1`, `nodes=19546`, `bad_calls=[]`), zero `random`/`float`/`complex`/`Decimal`/`Fraction`/`/`/`//`/`%`/`**`/shifts/bitwise ops.
- No root target files (`TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`) were modified; `/tmp/aud6_bar/` deleted; `0` `__pycache__`/`.pyc`; `0` commits/pushes.

---

## 5. Pass-2 Independent Blind Delta Audit

- **Timestamp (UTC):** `2026-12-27T09:36:29Z`
- **Pass-2 Verdict:** **`PASS`** (`0` blocking issues, `0` remaining nits).
- **Independence preserved:** Read ONLY updated `TARGET.md` (`updated: 2026-12-27T09:32:17Z`), `PROOF.md` (`343` lines), `verify.py` (`2,438` lines), our own Pass-1 report above, and `#6138`. Did NOT read `AUDIT.md`, any other file in `notes/`, or `audit-5`'s posts `#6117` or after.

### 5.1 Resolution Check

1. **Step 4 `CountOrbits` restricted-lex-min `PSPACE` fix (Pass-1 Blocking Issue #1 — RESOLVED):**
   - `PROOF.md` Def. 3.3 / Lemma 3.4 Step 4 (line 277) now counts concrete token tuples $\vec{t}$ matching $\alpha$ that are lex-smallest **among all concrete tuples $\vec{t}'$ in $[\vec{t}]_E$ that also satisfy $\mathrm{canon}(\vec{t}') = \alpha$**, checked via $E$-only Savitch using both root flat $E$-steps and depth-$1$ constant $E$-steps in $O(m^2 (\log K + \log m)^2)$ space with zero recursive calls.
   - Equivalence to lex-minimality under $(\mathrm{canon}(\vec{t}'), \vec{t}')$ verified exact: since $\alpha$ is already lex-min in $[\alpha]_{\equiv_E}$ (Step 1), every $\vec{t}' \in [\vec{t}]_E$ satisfies $\mathrm{canon}(\vec{t}') \ge_{\mathrm{lex}} \alpha = \mathrm{canon}(\vec{t})$, so $(\mathrm{canon}(\vec{t}'), \vec{t}') <_{\mathrm{lex}} (\alpha, \vec{t}) \iff \mathrm{canon}(\vec{t}') = \alpha \land \vec{t}' <_{\mathrm{lex}} \vec{t}$.
   - Soundness in Lemma 3.4 (line 281) verified exact: every concrete $E$-orbit $\mathcal{O}$ realizing $[\alpha]_{\equiv_E}$ has nonempty finite $\mathcal{O}_\alpha = \{\vec{t}' \in \mathcal{O} : \mathrm{canon}(\vec{t}') = \alpha\}$, hence a unique lex-min representative counted exactly once. Covers the 3-cycle, $E_{\mathrm{bug}} = \{f(x, y, a) \leftrightarrow f(y, x, b)\}$, and combined constant-swapping + swap monster $\{a \leftrightarrow b, f(a, x, y) \leftrightarrow f(b, y, x)\}$ with zero edge cases missed.
2. **All 3 Pass-1 minor nits (+ Lemma 2.4 polish) — RESOLVED:**
   - Def. 3.3 (lines 262, 270–271): explicitly specifies start vertex `('C0', c)` for $c \in C_i \notin U_{j-1}$ expanding into $U_{j-1}$ while interior `('C', d)` nodes lie in $U_{j-1}$.
   - Thm. 2.5 (line 189): explicitly notes `NonEmpty(j, S)` invokes `ReachTup(j, ...)` which enters stage $j - 1$, strictly dropping stage depth after 1 step.
   - Lemma 2.4 (lines 174–183): removed stray draft question mark and explicitly clarified simultaneous reverse-topological backward assignment over the finite DAG of all transient nodes on $(\mathbb{Z}/L\mathbb{Z}) \times \{1, \dots, m\}$.
   - Keyword-line note & line/node counts in `TARGET.md` and `PROOF.md`: accurately updated to `2,438` lines, `nodes=20594`, `open_calls=1` at L10 plus `ast_self_audit` lines `34, 37`, and `float`/`complex` at L16, L28.
3. **`verify.py` (`2,438` lines) & `verify_count_orbits_restricted_lexmin()`:**
   - Inspected `verify_count_orbits_restricted_lexmin()` (lines 2225–2346): implements genuine recursive `savitch_e_reach` (zero BFS `visited` set, exact depth halving, covering both root flat $E$-steps and depth-$1$ constant $E$-steps) cross-checked against `bfs_e_orbits` on all 3 counterexample theories (`three_cycle=(1, 2, 2)`, `e_bug=(1, 2, 2)`, `monster=(1, 1)`).

### 5.2 Pass-2 Verbatim `verify.py` & Independent AST/Hygiene Output

Command: `.venv/bin/python -B -W error -u targets/barguno-lmcs2010-right-shallow-trs-complexity/verify.py` (exit `0`, UTC `2026-12-27T09:35:53Z`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] nodes=20594
CAP_LEMMA_OK pairs_checked=78
E_AWARE_STEP_A_OK=PASS thm71_instances=2
PROBLEM_A_OK cartesian_fact_ok=82 handcrafted=8 fuzz_agree=200 recursive_oracle_agree=30
PROBLEM_C_OK handcrafted=6 fuzz_agree=243 recursive_oracle_agree=25
COUNT_ORBITS_LEXMIN_OK cases=3 three_cycle=(1, 2, 2) e_bug=(1, 2, 2) monster=(1, 1)
PROBLEM_B_OBSTRUCTION_OK off_diagonal_pairs=12 of 16
ALL_CHECKS_PASSED
```

Independent Pass-2 AST & markdown hygiene check (exit `0`, UTC `2026-12-27T09:36:29Z`):
```text
AST_P2 lines=2438 nodes=20594 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 open_lines=[10] bad=[]
KW_LINES: {'open': [10, 34, 37], 'float': [16, 28], 'complex': [16, 28], 'pow': [16], 'round': [16], 'eval': [16], 'exec': [16], 'compile': [16], 'divmod': [16]}
TARGET.md: raw($$=0,$=56) stripped($$=0,$=56) fences=4 inline_bt=124 leaks=[] notes_seq=[]
PROOF.md: raw($$=34,$=2688) stripped($$=34,$=2688) fences=2 inline_bt=516 leaks=[] notes_seq=[]
CLEANROOM_BAR10_P2_OK
PYCACHE_COUNT=0
```
