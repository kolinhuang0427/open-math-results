# Primary Audit (#1) — `barguno-lmcs2010-right-shallow-trs-complexity`

- **Auditor:** `audit-5` (strictly blind Pro primary audit)
- **Timestamp (UTC):** `2026-12-27T08:29:46Z`
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/barguno-lmcs2010-right-shallow-trs-complexity/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/barguno-lmcs2010-right-shallow-trs-complexity/PROOF.md), [verify.py](file:///Users/kolin/Documents/open-math/targets/barguno-lmcs2010-right-shallow-trs-complexity/verify.py)
- **Verdict:** **`NEEDS_FIX`**

---

## Executive Summary

The core results and proof machinery of [PROOF.md](file:///Users/kolin/Documents/open-math/targets/barguno-lmcs2010-right-shallow-trs-complexity/PROOF.md) — **Problem (a)** (`PSPACE`-completeness of right-shallow right-linear termination modulo permutative $E$ via Cartesian Factorization, constant-DAG decomposition, and periodic cycle lifting), **Lemmas 1.1–1.4** (including the $E$-aware `step a)` fix), **Lemmas 3.1–3.2**, and **Section 4** (`EXPSPACE` upper bound + 4-schema obstruction for non-left-shallow Problem (b.2)) — are **genuinely strong and mathematically sound**.

However, **Section 3 (Problem (c), Definition 3.3 / Lemma 3.4, Step 4 of `CountAtLeast`)** contains **one concrete blocking algorithmic bug** in the `PSPACE` $E$-orbit multiplicity subroutine `CountOrbits`: testing whether a concrete token tuple $\vec{t}$ matching the lex-min abstract representative $\alpha$ is lex-smallest in its **entire** concrete $E$-orbit **drops valid concrete $E$-orbits** whenever their concrete lex-min element lies over a non-minimal abstract pattern $\alpha' >_{\mathrm{lex}} \alpha$ (which Step 1 skipped). Under the valid permutative theory $E_{\mathrm{bug}} = \{f(x, y, a) \leftrightarrow f(y, x, b)\}$ ($a < b \in U_0$), `PROOF.md`'s literal algorithm undercounts `2` orbits as `1` and falsely reports **`TERMINATING`** on a concretely innermost non-terminating flat TRS modulo $E_{\mathrm{bug}}$. (`verify.py` did not catch this because its `count_concrete_orbits`/`count_orbits_rec` uses a BFS `visited` set rather than `PROOF.md`'s Savitch lex-min test, and its fuzzer placed constants only in slot `0`.)

The bug has a **clean 1-line `PSPACE` fix** (requiring $\vec{t}$ to be lex-min among concrete $E$-orbit elements that **also match $\alpha$**, i.e., $\mathrm{canon}(\vec{t}') = \alpha$, equivalently lex-min under $(\mathrm{canon}(\vec{t}'), \vec{t}')$), preserving Theorem 3.5's exact `PSPACE` bound.

---

## 1. Primary-Source VoR Verification

Freshly downloaded the canonical LMCS landing page (`https://lmcs.episciences.org/821`) and VoR PDF (`https://lmcs.episciences.org/821/pdf`) into `/tmp/aud5_bar/` (deleted prior to finishing):

- **Exact VoR file metrics:** `20` pages matching masthead `pp. 1–20`, `261,096` bytes, SHA-256 `cd0e1182b274b5975ae7277d7898579d0a6d9f263e5bc986aab2c366dd57fae6` — exact match to [TARGET.md](file:///Users/kolin/Documents/open-math/targets/barguno-lmcs2010-right-shallow-trs-complexity/TARGET.md) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/barguno-lmcs2010-right-shallow-trs-complexity/PROOF.md).
- **Masthead & dates (visually verified on PDF p. 1):** *Logical Methods in Computer Science*, `Vol. 6 (3:8) 2010, pp. 1–20`, Luis Barguñó, Guillem Godoy, Eduard Huntingford, and Ashish Tiwari, *"Termination of Rewriting with Right-Flat Rules Modulo Permutative Theories"*, `Submitted Dec. 4, 2009`, `Published Aug. 25, 2010`, `DOI:10.2168/LMCS-6(3:8)2010`.
- **Copyright / license (visually verified PDF pp. 1 & 20 vs. landing page):**
  - PDF p. 1 prints `© L. Barguñó, G. Godoy, E. Huntingford, and A. Tiwari` and `CC Creative Commons`.
  - PDF p. 20 colophon prints `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`).
  - Episciences landing page metadata lists `nonexclusive-distrib/1.0` (`arXiv:1006.0706v3`).
  - Accurately disclosed in [TARGET.md](file:///Users/kolin/Documents/open-math/targets/barguno-lmcs2010-right-shallow-trs-complexity/TARGET.md).
- **Verbatim open problem & cited lemmas (visually verified on PDF pp. 5–15, 19–20):**
  - Section 9 (p. 19) verbatim quote matches [TARGET.md](file:///Users/kolin/Documents/open-math/targets/barguno-lmcs2010-right-shallow-trs-complexity/TARGET.md) word-for-word.
  - All cited lemmas from Barguñó et al. (2010) — Lemmas 3.1, 3.2, 3.3 (pp. 5–7), Lemma 4.4, Corollary 4.9 (pp. 8, 10), Lemma 5.1 (p. 11), Lemmas 6.1–6.3 (pp. 12–14), and Theorem 7.1 (p. 15) — were verified directly against the VoR PDF.
- **Scope & non-claims:** Transparently scopes exact `PSPACE`-completeness to **(a)**, **(c)**, and **(b.1)**, discloses that general non-left-shallow **(b.2)** is only tightened to `EXPSPACE` (not claimed `EXPSPACE`-complete), excludes the §9 dependency-pairs remark, and includes non-peer-reviewed and non-Lean-formalized disclaimers.

---

## 2. Verified Sound Sections

- **Section 1 (Lemmas 1.1–1.4):** Constant-only $\mathrm{NL}$ base case, Lemma 3.1 single-$f$ encoding, Lemma 3.3 `step b)` right-flattening (valid for both general and innermost termination modulo $E$), `PSPACE` (A3) enforcement + $E$-aware `step a)` (correctly fixes the naive distinct-constant flattening defect modulo $E$, even for non-left-linear shallow $R$), and Lemma 1.4 constant-dependency DAG acyclicity are all sound.
- **Section 2 — Problem (a) (`PSPACE`-complete, Theorems 2.1 & 2.5, Lemmas 2.3–2.4):**
  - Theorem 2.1 (Cartesian Factorization) holds by strong induction on derivation length $L$ using right-linearity of $R \cup E$.
  - Definition 2.2 & Lemma 2.3: restriction $T'_i = T_i \cap U_{j-1}$ is both sound (since $\mathrm{Reach}(T_i) \subseteq \mathrm{Reach}(T'_i)$) and complete; `NonEmpty(j, S)` $\to$ `ReachTup(<=j)` $\to$ stage $\le j - 1$ strictly decreases the stage index with zero circularity.
  - Lemma 2.4 (Periodic Cycle Lifting): minimum-stage monotonicity $\mu(S^{(k+1)}_j) < \mu(S^{(k)}_i)$ along every Type 3 unpacking edge forces every cyclic SCC to be a pure Type 2 simple directed cycle (by right-linearity, total out-degree $\le 1$) with constant subset $S^*(Q)$ and zero outgoing edges; reverse-topological assignment over the finite transient DAG of $(\mathbb{Z}/L\mathbb{Z}) \times \{1, \dots, m\}$ lifts any abstract $R$-edge cycle to a concrete periodic derivation $t_0 \to^+_{R/E} t_0$ (verified in clean-room multi-lap test).
  - Theorem 2.5 space recurrence $\mathrm{Space}_A(s) = O(m^2 K^2 + S_{\mathrm{lhs}} K) + \mathrm{Space}_A(s - 1)$ unwinds to $O(m^2 K^3 + |R| K^2) \subseteq \mathrm{PSPACE}$.
- **Section 3 — Lemmas 3.1–3.2 & `ExactType` / Cycle Lifting:** Normal-form type automorphism (Lemma 3.1, including both non-collapsing and collapsing cases and depth-1 $E$-commutation), the $B = 2m$ binomial cap $\binom{A}{k} \ge \binom{2m}{k} \ge 2m$ (Lemma 3.2), `ExactType(j, \alpha)` sequential stage loop (Lemma 3.4 Step 3), and pebble-cycle lifting are sound.
- **Section 4 — Problem (b.2):** Direct `EXPSPACE` bound via Corollary 4.9 + Lemma 6.3 (`height <= 1 + K`, term bit-size $2^{O(K\log m)}$, Savitch $E$-NF check + reachability in $\mathrm{NEXPSPACE} = \mathrm{EXPSPACE}$) and the 4-schema non-Cartesian obstruction (`12` of `16` off-diagonal pairs) are exact.

---

## 3. Blocking Issue (Must Fix)

### Blocking Issue 1: Undercounting Bug in `CountOrbits` (Definition 3.3 / Lemma 3.4, Step 4 of `CountAtLeast`)
- **Location:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/barguno-lmcs2010-right-shallow-trs-complexity/PROOF.md#L250-L265) (Section 3, Definition 3.3 & Lemma 3.4, Step 1 + Step 4 of `CountAtLeast`).
- **Defect:**
  - Step 1 filters abstract patterns so that only the lexicographically smallest representative $\alpha$ of each abstract $E$-orbit $[\alpha]_{\equiv_E}$ is processed (every $\alpha' \in [\alpha]_{\equiv_E}$ with $\alpha' >_{\mathrm{lex}} \alpha$ is skipped).
  - Step 4 then states: *"enumerate all concrete token tuples $\vec{t}$ matching $\alpha$ (over tokens $\{0, \dots, n_\sigma - 1\}$, each tuple $O(m \log m)$ bits), and count how many $\vec{t}$ are lexicographically smallest in their concrete $E$-orbit."*
  - **This undercounts concrete $E$-orbits whenever an orbit's globally lex-smallest tuple lies over a non-minimal abstract pattern $\alpha' >_{\mathrm{lex}} \alpha$!**
- **Concrete end-to-end counterexample (verified in clean-room script):**
  Take arity $m = 3$ and the valid permutative theory
  $$E_{\mathrm{bug}} := \bigl\{\, f(x, y, a) \leftrightarrow f(y, x, b) \,\bigr\} \qquad (a = 1 < b = 14 \in U_0).$$
  Let $c_4 \to f(0, 0, 0) \mid f(2, 2, 0)$ (giving $n_\sigma = 2$ concrete NFs $v_0, v_1$ of type $\sigma = \{c_4\}$), and $c_5 \to f(c_4, c_4, a)$ with $f(x, x, a) \to 3$, $f(x, x, b) \to 3$.
  - The unique irreducible abstract $E$-orbit reachable from $c_5$ is $\{\alpha = f((\sigma, 0), (\sigma, 1), a),\; \alpha' = f((\sigma, 0), (\sigma, 1), b)\}$. Since $a = 1 < b = 14$, $\alpha <_{\mathrm{lex}} \alpha'$, so Step 1 visits **only $\alpha$** and skips $\alpha'$.
  - There are **2** distinct concrete $E$-orbits realizing $[\alpha]_{\equiv_E}$: $\mathcal{O}_1 = \{f(0, 1, a), f(1, 0, b)\}$ and $\mathcal{O}_2 = \{f(1, 0, a), f(0, 1, b)\}$.
  - On $\vec{t}_1 = f(0, 1, a)$: lex-min of $\mathcal{O}_1$ is $f(0, 1, a)$ $\implies$ counted (`+1`).
  - On $\vec{t}_2 = f(1, 0, a)$: lex-min of $\mathcal{O}_2$ is **$f(0, 1, b) <_{\mathrm{lex}} f(1, 0, a)$** (which matches the skipped pattern $\alpha'$, not $\alpha$!) $\implies$ **dropped (`+0`)**!
  - Thus `PROOF.md`'s literal Step 4 computes `mult = 1` instead of `2`. Wiring $c_6 \to f(c_5, c_5, 2)$ (with $f(x, x, 2) \to 3$, $f(3, x, 2) \to 3$, $f(x, 3, 2) \to 3$), dedicated $c_7 \to^* W = f(f(v_0, v_1, a), f(v_1, v_0, a), 2)$, and $c_{13} \to f(c_6, c_7, 3)$, $f(x, x, 3) \to c_{13}$ yields a **concretely innermost non-terminating** flat TRS modulo $E_{\mathrm{bug}}$ on which `PROOF.md`'s literal algorithm falsely outputs **`TERMINATING`** (`CLEANROOM_BARGUNO_WITNESS true_orbits=2 proof_md_buggy_mult=1 fixed_mult=2 concrete_innermost_loop=True`).
- **How to fix (exact 1-line `PSPACE` repair):**
  In Step 4 of `CountAtLeast`, replace *"count how many $\vec{t}$ are lexicographically smallest in their concrete $E$-orbit"* by:
  > *"count how many $\vec{t}$ are lexicographically smallest **among all concrete tuples $\vec{t}'$ in their concrete $E$-orbit that also match $\alpha$** (i.e., verify via $E$-only Savitch in $O(m^2(\log K + \log m)^2)$ space that no $\vec{t}' <_{\mathrm{lex}} \vec{t}$ with $\mathrm{canon}(\vec{t}') = \alpha$ satisfies $\vec{t} \to_E^* \vec{t}'$)."*
  *(Equivalently, test lex-minimality under the pair key $(\mathrm{canon}(\vec{t}'), \vec{t}')$, since $\alpha$ is already lex-min in $[\alpha]_{\equiv_E}$.)* Because every concrete $E$-orbit $\mathcal{O}$ realizing $[\alpha]_{\equiv_E}$ has $\mathcal{O}_\alpha := \{\vec{t}' \in \mathcal{O} : \mathrm{canon}(\vec{t}') = \alpha\}$ non-empty and finite, $\mathcal{O}_\alpha$ has a unique lex-min representative, so every concrete $E$-orbit is counted **exact once** in the same `PSPACE` bound. (Also add a test in `verify.py` directly checking this exact lex-min Savitch predicate on $E_{\mathrm{bug}} = \{f(x, y, a) \leftrightarrow f(y, x, b)\}$!)

---

## 4. Non-Blocking Minor Nits

1. **Lemma 2.4 (L174):** Contains a stray draft question (*"every vertex $(k, i)$ in a cyclic SCC has out-degree $\le 1$ into cyclic SCCs? Even simpler: ..."*) immediately before the clean proof in item 1 (L176); remove the redundant paragraph.
2. **Lemma 2.4 (L178):** Clarify that the reverse-topological backward assignment is performed simultaneously over the finite DAG of all transient nodes $(k, i) \in (\mathbb{Z}/L\mathbb{Z}) \times \{1, \dots, m\}$ (naturally handling transient paths of length up to $mL > L$ that wrap multiple laps around the cycle), assigning a single concrete $t^{(k)}_i \in \mathrm{Reach}(S^{(k)}_i)$ to every slot so $t_k \to_{l_k \to r_k, \lambda} \sigma'_k(r_k) \to^*_{>\lambda} t_{k+1}$ closes strictly at $t_L = t_0$.
3. **Definition 3.3 (L245–246):** Explicitly state `DEP_OUTSIDE` on `('C0', c)` $R$-steps and root $R$-steps in sink-checking mode (already implemented in `verify.py`), and note that when $\mathcal{G}^{\mathrm{full}}_{j-1}$ starts from `('C', c)` with $c \in C_j$ in `ExactType`, the initial node $c \in C_j$ expands into $U_{j-1}$ while all interior `('C', d)` nodes lie in $U_{j-1}$.
4. **Lemma 1.3 Step 2 (L61–62):** Explicitly add the 1-line note that because $u$ has height $1$ and $E$ is linear and flat, every $E$-step on $\varphi(w)$ acts either strictly inside a copy of $u$ or strictly outside/above all copies of $u$, commuting with $c \leftrightarrow u$.
5. **Theorem 2.5 (L185):** Briefly note that `DEP_OUTSIDE` is tested in `PSPACE` by iterating over vertices $u \in \mathcal{H}_s(C)$ reachable from `('C0', c)` via Savitch and testing whether any rule at $u$ introduces a constant outside $U_{s-1}$.
6. **VoR copyright note:** PDF p. 1 also prints `© L. Barguñó, G. Godoy, E. Huntingford, and A. Tiwari` and `CC Creative Commons` (alongside PDF p. 20 `CC BY-ND 2.0` and landing page `nonexclusive-distrib/1.0` already recorded in `TARGET.md`).

---

## 5. Verification Outputs & Hygiene (Verbatim)

### 5.1 Repository `verify.py` & Independent AST Audit
Command: `.venv/bin/python -B -W error targets/barguno-lmcs2010-right-shallow-trs-complexity/verify.py` (exit `0`, `0` `__pycache__`/`.pyc`; matches `TARGET.md` and `PROOF.md` verbatim):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] nodes=19546
CAP_LEMMA_OK pairs_checked=78
E_AWARE_STEP_A_OK=PASS thm71_instances=2
PROBLEM_A_OK cartesian_fact_ok=82 handcrafted=8 fuzz_agree=200 recursive_oracle_agree=30
PROBLEM_C_OK handcrafted=6 fuzz_agree=243 recursive_oracle_agree=25
PROBLEM_B_OBSTRUCTION_OK off_diagonal_pairs=12 of 16
ALL_CHECKS_PASSED
```

Independent AST & Markdown hygiene audit:
- `verify.py`: `nodes=19546`, `imports=['ast', 'sys']`, `binops={'Sub': 25, 'Add': 139, 'Mult': 2}`, `augops={}`, `unops={'Not': 60, 'USub': 5}`, `floats=[]`, `open_lines=[10]`, zero `float`/`complex`/`Decimal`/`Fraction`/`random`/`/`/`//`/`%`/`**`/shifts/bitwise ops; string hits `[(16, 'float'), (16, 'complex')]` (inside `ast_self_audit`).
- `TARGET.md` (`7,293` B): `raw=($$:0,$:56)`, `stripped=($$:0,$:56)`, `fences=4`, `inline_bt=118` (all balanced; only frontmatter `owner: scout-1`).
- `PROOF.md` (`66,254` B): `raw=($$:34,$:2618)`, `stripped=($$:34,$:2618)`, `fences=2`, `inline_bt=478`, `leaks=[]` (`0` references to `notes/`, `#seq`s, or agent names).

### 5.2 Independent Zero-Shared-Code Clean-Room Check (run in `/tmp/aud5_bar/`, deleted after)
Directly tested the `CountOrbits` undercounting counterexample $(R_{\mathrm{bug}}, E_{\mathrm{bug}})$ (proving `true_orbits=2`, `proof_md_buggy_mult=1`, `fixed_mult=2`, and concrete innermost cycle $c_{13} \to^+ c_{13}$), plus positive checks for Lemma 3.2 (`m=1..20`, `210` pairs), Problem (b.2) `12/16` obstruction, and Lemma 2.4 multi-lap transient cycle lifting:

```text
CLEANROOM_BARGUNO_WITNESS true_orbits=2 proof_md_buggy_mult=1 fixed_mult=2 concrete_innermost_loop=True
CLEANROOM_BARGUNO_POS_OK cap_pairs=210 prob_b_offdiag=12 lemma24_multilap_lift=True
```


---

# Pass-2 Delta Audit — `barguno-lmcs2010-right-shallow-trs-complexity`

- **Auditor:** `audit-5` (strictly blind Pass-2 delta audit)
- **Timestamp (UTC):** `2026-12-27T09:38:34Z`
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/barguno-lmcs2010-right-shallow-trs-complexity/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/barguno-lmcs2010-right-shallow-trs-complexity/PROOF.md), [verify.py](file:///Users/kolin/Documents/open-math/targets/barguno-lmcs2010-right-shallow-trs-complexity/verify.py)
- **Verdict:** **`PASS`**

## 1. Resolution of Blocking Issue 1 (`CountOrbits` Restricted-Lex-Min `PSPACE` Fix)

Verified [PROOF.md](file:///Users/kolin/Documents/open-math/targets/barguno-lmcs2010-right-shallow-trs-complexity/PROOF.md) §3 (Definition 3.3 / Lemma 3.4, Step 4 and Soundness proof):

- **Exact algorithmic fix:** Step 4 now counts concrete token tuples $\vec{t}$ matching $\alpha$ that are lexicographically smallest **among all concrete tuples $\vec{t}' \in [\vec{t}]_E$ that also match $\alpha$** ($\mathrm{canon}(\vec{t}') = \alpha$), verified via pure $E$-only Savitch using both root flat $E$-steps and depth-$1$ constant $E$-steps (equivalently, lex-min under $(\mathrm{canon}(\vec{t}'), \vec{t}')$).
- **Soundness & edge cases:**
  - Because every flat rule in $E$ is linear with $V(l) = V(r)$ and height-$1$-to-height-$1$, $\mathrm{canon}$ commutes with concrete $E$-steps and abstract $E$-steps lift back to concrete $E$-steps; hence for every concrete $E$-orbit $\mathcal{O}$ realizing $[\alpha]_{\equiv_E}$, the restricted slice $\mathcal{O}_\alpha = \{\vec{t}' \in \mathcal{O} : \mathrm{canon}(\vec{t}') = \alpha\}$ is nonempty and finite, giving a unique lex-min representative counted exactly once. Distinct Step-1 representatives $\alpha_1 \ne \alpha_2$ induce disjoint concrete $E$-orbits.
  - Checked zero-pebble patterns (all-constant $\alpha$: unique tuple $\vec{t}$, `mult = 1`), mixed sufficient/insufficient pebble types (insufficient-token check $n_\sigma < c_\sigma$ runs strictly before the $n_\sigma \ge B \implies \mathtt{mult} := B$ shortcut), and multi-step interplay between root flat $E$-rules and depth-$1$ constant $E$-rules.
- **Space bound:** Every intermediate concrete tuple in $[\vec{t}]_E$ uses only constants in $\Sigma_0$ and the $\le m$ pebble tokens already present in $\vec{t}$ (at most $(K + m)^m$ states, $O(m(\log K + \log m))$ bits per state), so $E$-only Savitch uses deterministic space $O(m^2(\log K + \log m)^2)$ with zero recursive calls, preserving Theorem 3.5's $O(m^2 K(K + \log m)^2) \subseteq \mathrm{PSPACE}$ bound.

## 2. Verification of Minor Edits

- **Def. 3.3 `('C0', c)` start vertex:** Verified both the definition of $\mathcal{G}^{\mathrm{full}}_j$ and Step 3 (`ExactType(j, \alpha)`) explicitly specify start vertex `('C0', c)` expanding into $U_{j-1}$ (resp. $U_{i-1}$) while interior `('C', d)` nodes lie in $U_{j-1}$ (resp. $U_{i-1}$).
- **Thm. 2.5 stage-index drop:** Verified explicit clarification that `NonEmpty(j, S)` invokes `ReachTup(j, ...)` which enters stage $j - 1$, strictly decreasing the stage index after 1 step.
- **Lemma 2.4 cleanup:** Verified removal of the stray draft question and explicit clarification of simultaneous reverse-topological backward assignment over the finite transient DAG of $(\mathbb{Z}/L\mathbb{Z}) \times \{1, \dots, m\}$ (wrapping multiple laps and closing strictly at $t_L = t_0$).
- **Keyword-line note & line/node counts:** Verified `TARGET.md` L60 and `PROOF.md` L343 match `verify.py` (`2,438` lines, `nodes=20594`, `open_calls=1` at L10, `open` string/attr audit checks at L34, L37, `float`/`complex` audit checks at L16, L28).

## 3. Verbatim Verification, Independent AST Audit & Clean-Room Stress Test

### Repository `verify.py`
Command: `.venv/bin/python -B -W error -u targets/barguno-lmcs2010-right-shallow-trs-complexity/verify.py` (exit `0`, verbatim match with `TARGET.md` and `PROOF.md`):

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

### Independent AST & Markdown Hygiene Audit
- `verify.py`: `lines=2438`, `nodes=20594`, `imports=['ast', 'sys']`, `binops={'Sub': 27, 'Add': 150, 'Mult': 2}`, `augops={}`, `unops={'Not': 62, 'USub': 13}`, `floats=[]`, `open_calls=[10]`; inspected `verify_count_orbits_restricted_lexmin()` (L2258–2358) line-by-line (true depth-halving $E$-only Savitch with root + depth-1 constant steps, exact diameter coverage on 3-cycle, $E_{\mathrm{bug}}$, and monster).
- `TARGET.md` (`7,474` B, `70` lines): `raw=($$:0,$:56)`, `stripped=($$:0,$:56)`, `fences=4`, `in_bt=124` (balanced; only YAML frontmatter `owner: scout-1`).
- `PROOF.md` (`68,629` B, `343` lines): `raw=($$:34,$:2688)`, `stripped=($$:34,$:2688)`, `fences=2`, `in_bt=516`, `leaks=[]`, `0` `notes/` or `#seq` references.
- `0` `__pycache__`/`.pyc` files, `0` commits/pushes.

### Independent Clean-Room Stress Test (`/tmp/aud5_bar_p2/`, deleted after run)
Tested Step 1 + Step 4 restricted-lex-min vs. ground-truth concrete $E$-orbit partition across `E_bug`, 3-cycle, monster, a multi-type $m=4$ monster (2 pebble types, 3 constants, mixed rules + constant equation), and `60` randomized multi-type permutative theories (`2,217` abstract reps total; old full-orbit check dropped orbits on `35/60` random theories and `14` on `m4`, while the restricted-lex-min fix achieved **`0` failures**):

```text
CLEANROOM_BARGUNO_P2_OK explicit=(ebug=(26, 1),cyc=(2, 1),mon=(13, 0),m4=(350, 14)) rand_theories=60 rand_abs_reps=2217 rand_theories_where_old_bug_dropped=35 fixed_failures=0
```
