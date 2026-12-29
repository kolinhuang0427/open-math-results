# Adversarial Audit Report: `eisner-cs0102019-ot-rankable-conp`

- **Auditor:** `n2-audit-8` (temporary Neon blind auditor; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:cs/0102019v1` LaTeX/PDF/abs; did **not** read `notes/check-3.md` or `notes/novelty-g2-watch-2.md`)
- **Date (UTC):** `2026-12-29T00:34Z` (R2 delta hash update `2026-12-29T00:40Z`)
- **Verdict:** **`PASS`**

## Executive Summary

The proof that `Rankable` is **`coNP`-complete** (under the standing computational assumptions of Eisner `arXiv:cs/0102019v1`, §6.3) is **mathematically sound, complete, and independently verified**. The Blocking-Subset Characterization accurately eliminates the adaptive `RcdAll` loop by guessing the nonempty stuck remainder $U \subseteq C$ together with one blocking competitor pair $(i_c, y_c)$ per $c \in U$, placing $\neg\mathrm{Rankable} \in \mathrm{NP}$ and hence collapsing Eisner's $\Delta_2^p = P^{\mathrm{NP}}$ upper bound to $\mathrm{coNP}$, matching the self-contained $\mathrm{coNP}$-hardness reduction from $\neg\mathrm{CNF\text{-}Sat}$.

**Zero blocking defects** were found. Nine minor exposition/citation/script-hygiene nits are recorded below.

---

## 1. File Integrity & SHA-256 Hashes (Audited State)

| File | Lines | SHA-256 |
| --- | ---: | --- |
| `TARGET.md` | 47 | `f8b292ab340fd24384be2dccc0e11312e2b54f4e9d99082e561803835b1fcb3b` |
| `PROOF.md` | 130 | `483a2ecf052c4265aa9cde13ab765a56c27a05d45a021865de9fc857e90659e3` |
| `verify.py` | 494 | `01f956d288245b7fc06fb943be49a13dc2f33245908525783c3bcbd37a9f3d3a` |

*(R1 `TARGET.md` hash was `00be972c5930d8a398cc9498140597bef3b8e01e53402835846c97fce3dce914` prior to the `#1578` single-token L35 fix `W00-1404` $\to$ `W00-1803`. Both `PROOF.md` and `verify.py` line counts and SHA-256 hashes are unchanged and match those recorded in `TARGET.md` lines 19 and 40. Existing `notes/` files were hashed without being opened: `notes/check-3.md` `a0243ec193155db1b82d01e4f0770a81b11430dba72de1970d2c72b25275042f`, `notes/novelty-g2-watch-2.md` `49b047212bcd474d9423f563e4db82250724d5709d386e071984b723a5325c3f`.)*

---

## 2. Verbatim Primary-Source Verification

Verified directly against `arXiv:cs/0102019v1` (`cs_0102019v1.html`, `cs_0102019v1.pdf`, and extracted LaTeX source `ranking.tex` from `cs_0102019v1.src`):

- **Bibliographic data:** Jason Eisner, *Easy and Hard Constraint Ranking in Optimality Theory: Algorithms and Complexity*, in *Finite-State Phonology: Proc. of the 5th Workshop of the ACL Special Interest Group in Computational Phonology (SIGPHON)*, pp. 22–33, Luxembourg, Aug. 2000; online proceedings version submitted `22 Feb 2001` as `arXiv:cs/0102019v1 [cs.CL]` (12 pages, printed pp. 22–33). *(Age as of Dec 2026: ~26.4 yr from Aug 2000, ~25.85 yr from Feb 22, 2001.)*
- **Open problem quotes (verbatim matches):**
  - §7, p. 31 (`ranking.tex` lines 1024–1025): *"We do not have an exact classification of `Rankable` at this time."* — **Exact match.**
  - §9, p. 33 (`ranking.tex` lines 1215–1216): *"This paper leaves some theoretical questions open. Most important is the exact classification of `Rankable`."* — **Exact match.**
- **Formal definitions (`ranking.tex`):**
  - Rankings are strict total orderings $\vec{C} = \langle C_1, \dots, C_n \rangle$ (no ties/strata), constraints map candidates to $\mathbb{N} = \{0, 1, 2, \dots\}$ ($0$ = satisfies), and $\mathrm{Opt}(\vec{C}, u) = \{x \in \mathrm{Gen}(u) : \forall y \in \mathrm{Gen}(u), \vec{C}(x) \le_{\mathrm{lex}} \vec{C}(y)\}$ (§2, pp. 22–23; §4.1, pp. 25–26). **Matches.**
  - $\mathrm{Check}(\vec{C}, x)$ holds iff $x \in \mathrm{Opt}(\vec{C}, u_x)$, where $u_x$ is the unique underlying form (if any) with $x \in \mathrm{Gen}(u_x)$ (§2, p. 22; §6, p. 28). $\mathrm{Gen}$ is an implicit argument to all functions (§6, p. 28, fn. 10). $\mathrm{Rankable}(\mathcal{C}, \{x_1, \dots, x_m\})$ returns "yes" iff there exists a ranking $\vec{C}$ of $\mathcal{C}$ with $\mathrm{Check}(\vec{C}, x_i)$ for all $i$ (§7, p. 31). **Matches.**
  - Standing assumptions (§6.3, p. 30, `ranking.tex` lines 886–890): $C_j(x)$ and $x \in \mathrm{Gen}(u)$ computable in polytime, and $\mathrm{Gen}$ produces only candidates of length polynomial in the input size — *"or more weakly, that our functions need not produce correct answers unless at least one optimal candidate is so bounded."* `PROOF.md` generalizes the weak condition to `Rankable` by requiring that for every total ranking $\vec{C}$ and every $i$, $\mathrm{Opt}(\vec{C}, u_i)$ contains a candidate of length $\le p(|I|)$. This is the exact natural generalization (and is equivalent to the condition on all partial rankings $\vec{B}'$ needed for Eisner's `RcdAll` $\in P^{\mathrm{coNP}} = \Delta_2^p$, since $\mathrm{Opt}(\vec{C}, u_i) \subseteq \mathrm{Opt}(\vec{B}', u_i)$ whenever $\vec{C}$ extends $\vec{B}'$). **Matches.**
  - Eisner's prior bounds (§7, p. 31): `coNP`-hard (indeed `coNP`-complete for the $m=1$, $\{0,1\}$-valued special case) and in $P^{\mathrm{coNP}} = P^{\mathrm{NP}} = \Delta_2^p$ via `RcdAll` with $O(n^2 m)$ calls to `Check`. **Matches.**

---

## 3. Step-by-Step Proof & Edge-Case Audit

### 3.1 Lemma (Blocking-Subset Characterization, `PROOF.md` lines 40–77)
- **(1) $\Rightarrow$ (2):** The family of valid distinct-constraint prefixes $\vec{B}$ keeping all $x_i \in \mathrm{Opt}(\vec{B}, u_i)$ is nonempty (contains $\langle\rangle$, since $x_i \in \mathrm{Gen}(u_i)$) and has bounded length $\le n$, so a longest $\vec{B}$ exists. Assuming (1), $r < n$, so $U = C \setminus S \neq \emptyset$. For each $c \in U$, maximality gives $i_c \in \{1, \dots, m\}$ with $x_{i_c} \notin \mathrm{Opt}(\langle \vec{B}, c \rangle, u_{i_c})$. Extending $\langle \vec{B}, c \rangle$ arbitrarily to a total ranking $\vec{C}^{(c)}$, $\mathrm{Opt}(\vec{C}^{(c)}, u_{i_c})$ is nonempty (since $x_{i_c} \in \mathrm{Gen}(u_{i_c})$ and $(\mathbb{N}^n, \le_{\mathrm{lex}})$ is well-ordered; under §6.3, we may choose $y_c \in \mathrm{Opt}(\vec{C}^{(c)}, u_{i_c})$ with $|y_c| \le p(|I|)$). Prefix monotonicity of $\le_{\mathrm{lex}}$ gives $y_c \in \mathrm{Opt}(\langle \vec{B}, c \rangle, u_{i_c})$, hence $\langle \vec{B}, c \rangle(y_c) <_{\mathrm{lex}} \langle \vec{B}, c \rangle(x_{i_c})$, which combined with $\vec{B}(x_{i_c}) \le_{\mathrm{lex}} \vec{B}(y_c)$ forces $\vec{B}(y_c) = \vec{B}(x_{i_c})$ (equality on all $w \in C \setminus U$) and $C_c(y_c) < C_c(x_{i_c})$. **Valid.**
- **(2) $\Rightarrow$ (1):** Given a nonempty $U$ and $(i_c, y_c)_{c \in U}$ satisfying (a)–(b), and any ranking $\vec{C} = \langle C_{\pi(1)}, \dots, C_{\pi(n)} \rangle$, the earliest index $t^*$ with $C_{\pi(t^*)} = c^* \in U$ satisfies $C_{\pi(t)}(y_{c^*}) \le C_{\pi(t)}(x_{i_{c^*}})$ for all $t < t^*$ and $C_{\pi(t^*)}(y_{c^*}) < C_{\pi(t^*)}(x_{i_{c^*}})$. Thus at the least differing index $t_0 \in \{1, \dots, t^*\}$, $C_{\pi(t_0)}(y_{c^*}) < C_{\pi(t_0)}(x_{i_{c^*}})$, giving $\vec{C}(y_{c^*}) <_{\mathrm{lex}} \vec{C}(x_{i_{c^*}})$, contradicting $x_{i_{c^*}} \in \mathrm{Opt}(\vec{C}, u_{i_{c^*}})$. **Valid.**
- **Edge cases checked:** $n = 0$ (both false), $m = 0$ (both false), $r = 0$ ($C \setminus U = \emptyset$, (b) vacuous), $n = 1$, arbitrary ties, shared underlying forms $u_{i_1} = u_{i_2}$ with $x_{i_1} \neq x_{i_2}$ (including $y_c = x_j$), extensionally duplicate constraints, and unbounded $\mathbb{N}$ values. All hold.

### 3.2 Membership in `coNP` (`PROOF.md` lines 79–98)
- Step 1 checks $x_i \in \mathrm{Gen}(u_i)$ for all $i$ (accepting if any fails, preventing a false rejection when $n = 0$ and some $x_i \notin \mathrm{Gen}(u_i)$).
- Step 2 rejects if $n = 0$ or $m = 0$ (in which case $\mathrm{Rankable}$ is true since Step 1 passed).
- Step 3 guesses nonempty $U \subseteq C$ and $(i_c, y_c)$ with $|y_c| \le p(|I|)$ for each $c \in U$.
- Step 4 verifies $y_c \in \mathrm{Gen}(u_{i_c})$ before evaluating $C_j(y_c)$, then checks (a) and (b).
- Completeness holds by the "Moreover" clause of the Lemma plus the §6.3 length bound; soundness holds unconditionally by (2) $\Rightarrow$ (1) (no false positives even under the weak length assumption).
- Time bound: with $k = |U| \in \{1, \dots, n\}$, Step 4 runs $k \le n$ membership tests and $2k(n - k + 1) \le (n+1)^2/2 \le n(n+1)$ constraint evaluations on strings of length $\le \max(p(|I|), |x_i|)$, all in polynomial time in $|I|$ (including comparisons of poly-bit-length binary outputs of $C_j$). **Valid.**

### 3.3 `coNP`-Hardness (`PROOF.md` lines 100–111)
- Reduction $\neg\mathrm{CNF\text{-}Sat} \le_p \mathrm{Rankable}$ with $m = 1$, $L = \{\epsilon\}$, $\Sigma = \{0, 1\}$, $\mathrm{Gen}(\epsilon) = \{0, 1\}^r \cup \{\epsilon\}$ (so $u_x = \epsilon$ is trivially recoverable and every candidate has length $\le r$), $x_1 = \epsilon$, and $\{0, 1\}$-valued constraints $C_{D_1}, \dots, C_{D_q}$ ($C_{D_j}(\epsilon) = 0$ iff $j < q$).
- Edge cases: $q = 0$ (SAT $\mapsto$ fixed NO-instance $C = \{C_1\}$, $\mathrm{Gen}(\epsilon) = \{\epsilon, 0\}$, $C_1(\epsilon) = 1, C_1(0) = 0$); $r = 0, q \ge 1$ (every clause is empty, UNSAT $\mapsto$ fixed YES-instance $C = \emptyset$, $\mathrm{Gen}(\epsilon) = \{\epsilon\}$); $r \ge 1, q \ge 1$ with empty clauses, tautological clauses, duplicate literals, unused variables, or duplicate clauses (all preserve equivalence; see Nit 5).
- Both SAT $\Rightarrow$ not rankable (via $U = \{C_{D_q}\}$, $(1, b)$) and UNSAT $\Rightarrow$ rankable (via $\langle C_{D_1}, \dots, C_{D_q} \rangle$, where the first falsified clause $D_{j_0}$ makes $\epsilon$ beat $b$ if $j_0 < q$ and tie $b$ if $j_0 = q$) are **valid**.
- Polynomial construction size $O(qr)$ under finite-state and bounded-violations assumptions (see Nit 4 on DFA sink state). **Valid.**

### 3.4 Remarks (`PROOF.md` lines 115–119)
- Accurate explanation of why $\Delta_2^p$ collapses to $\mathrm{coNP}$ and accurate contrast with `RankableSSet` ($\Sigma_2^p$-complete, Eisner §7 pp. 31–32; note $\exists c \in U$ is bounded by $n$, so $\exists \{x_i\} \forall U \exists c \forall (i, y)$ remains in $\Sigma_2^p$). **Valid.**

---

## 4. Blocking Defects

None.

---

## 5. Minor Nits (Non-Blocking)

1. **`PROOF.md` line 59 (nonemptiness justification for standalone Lemma):** The parenthetical *"(if we assume candidates are finite, or by the §6.3 assumption...)"* leaves nonemptiness of $\mathrm{Opt}(\vec{C}^{(c)}, u_{i_c})$ unstated for infinite $\mathrm{Gen}(u_{i_c})$ outside §6.3. The Lemma is still unconditionally true because $x_{i_c} \in \mathrm{Gen}(u_{i_c}) \neq \emptyset$ and $(\mathbb{N}^n, \le_{\mathrm{lex}})$ is well-ordered (order type $\omega^n$), and the Main Theorem is fully covered by §6.3.
2. **`PROOF.md` lines 42–44, 71 (index vs. element notation):** Writes $c, w \in C$ alongside $C_c(y_c), C_w(y_c)$ and $t^* := \pi^{-1}(c^*)$ while $\pi$ permutes $\{1, \dots, n\}$. Unambiguous in context.
3. **`PROOF.md` lines 20, 82 (implicit $u_x$ recovery & $\mathrm{Gen}$ in $|I|$):** Does not explicitly state that $u_i = u_{x_i}$ (or "none") is recoverable from $x_i$ in polynomial time, nor that $\mathrm{Gen}$ is part of the input encoding $I$ (matching Eisner's §2 and §6 fn. 10 / §6.3 conventions).
4. **`PROOF.md` line 96 (alphabet factor in guess size):** Gives the guess size as $n + n(\lceil \log_2(m+1) \rceil + p(|I|))$, treating $y_c$ in symbols over $\Sigma$; in bits (with variable $\Sigma$ and delimiters) it is $O(n(\log(m+1) + p(|I|)\log(|\Sigma|+1)))$, still polynomial in $|I|$.
5. **`PROOF.md` lines 103, 107 (DFA dead state & edge-case phrasing):**
   - For a *complete* DFA of $2r + 2$ states computing $C_{D_j}$, state $(0, 1)$ is unreachable from $(0, 0)$ and its slot serves as the rejecting sink state for strings of length $> r$ ($1 + 2r + 1 = 2r + 2$ states; in fact $r + 2$ states already suffice using one absorbing accepting state once a literal is hit, since $\mathrm{Gen}(\epsilon) = \{0,1\}^r \cup \{\epsilon\}$).
   - $\mathrm{Gen}$ is represented as a regular relation $\{(\epsilon, w) : w \in \{0, 1\}^r \cup \{\epsilon\}\}$ (FST of size $O(r)$), not merely the DFA for $\mathrm{Gen}(\epsilon)$.
   - The phrase *"if $r = 0$ and $q \ge 1$ with an empty clause"* is mildly redundant because every clause is empty when $r = 0, q \ge 1$.
   - If duplicate clauses appear among $D_1, \dots, D_{q-1}$ and $C$ is treated strictly as a set of distinct functions, deduplicating identical constraints preserves satisfiability (and $C_{D_q}$ differs from all earlier ones on $\epsilon$).
6. **`PROOF.md` line 11 (page range):** Cites `§6.3 (pp. 29–30)`; in `cs/0102019v1`, §6.3 spans printed pp. 29–31 (the standing assumptions themselves are on p. 30, as correctly cited on line 20).
7. **`TARGET.md` line 35 (ACL Anthology ID typo in Gate 1 residual note) — RESOLVED in R2 (`#1578`):** Previously suggested checking `W00-1404` (*Document structure and multilingual authoring*, INLG 2000); updated to Eisner's actual SIGPHON 2000 ACL Anthology ID `W00-1803`. Verified `0` remaining `W00-1404` occurrences across `TARGET.md`, `PROOF.md`, and `verify.py`.
8. **`PROOF.md` lines 127–128 & `TARGET.md` line 44 (terminology):** Calls elements of $\{-1, 0, 1\}^n$ *"$\{0, 1\}$-ERCs"* (meaning ERCs realized by $\{0, 1\}$-valued constraints).
9. **`verify.py` (AST audit & test coverage gaps):** The self-audit does not explicitly blacklist `ast.UnaryOp` `Invert` (`~`) or `pow`/`divmod`/`round`/`__import__`/`getattr`, though independent inspection confirms none occur. It also omits tests for $x_i \notin \mathrm{Gen}(u_i)$, shared $u_i$, duplicate constraints, $r \ge 1$ with empty clauses, tautological/duplicate clauses, and choosing $y_c \in \mathrm{Opt}(\vec{C}^{(c)}, u_{i_c})$ via a total-ranking extension; all were verified independently below.

---

## 6. Verification Runs

### 6.1 Target `verify.py` (Verbatim Stdout & Exit Code)

Command:
```sh
.venv/bin/python -B -W error -u targets/eisner-cs0102019-ot-rankable-conp/verify.py
```

Exit code: **`0`**

Verbatim stdout:
```text
AST_AUDIT_OK nodes=3239
EXHAUSTIVE_ERC_OK n2=(yes=3,no=29) n3_le3=(yes=151,no=1009)
RANDOM_N_VALUED_OK n=2..5 m=1..4 (yes=163,no=337)
CONP_REDUCTION_OK sat=3 unsat=6
ALL_CHECKS_PASSED
```

### 6.2 Independent Clean-Room Sanity Checks

An independent script (`clean_audit.py`, written from scratch outside the target repo in the session scratch directory) verified:
- Independent AST inspection of `verify.py` (`494` lines, only `Add`/`Mult`/`Sub`, only `Not`/`USub`, none of `Invert`/`float`/`complex`/`eval`/`exec`/`compile`/`__import__`/`getattr`/`setattr`/`pow`/`divmod`/`round`).
- **All $2^{19} = 524{,}288$ subsets** of the 19 non-trivial $n = 3$ ERCs: exact agreement among brute-force permutations, exhaustive inequality blocking subsets, and exhaustive equality blocking subsets (confirming `le3=(151, 1009)` and finding `984,576` `(instance, U)` pairs where an inequality witness exists for `U` without an equality witness for that same `U`, all unrankable and each possessing an equality witness for some `U'`).
- **18 targeted edge cases + 1,500 randomized instances** ($n \in [1, 6]$, $m \in [0, 6]$, values up to $10^{18}$, shared underlying forms, duplicate constraints, $x_i \notin \mathrm{Gen}(u_i)$), literally executing the (1) $\Rightarrow$ (2) total-ranking extension $y_c \in \mathrm{Opt}(\vec{C}^{(c)}, u_{i_c})$ and verifying uniqueness of the stuck set $U$ across randomized tie-breakings.
- **137 CNF formulas** (17 adversarial edge cases including $r \in \{0, 2\}$ with $q = 0$, $r = 0$ with $q \in \{1, 3\}$, $r \ge 1$ with empty clauses, tautological clauses, duplicate literals, duplicate clauses with and without column deduplication, unused variables, plus 120 random instances with $r \in [1, 5], q \in [0, 6]$) using explicit **complete** $(2r+2)$-state clause DFAs and $(r+2)$-state $\mathrm{Gen}(\epsilon)$ DFAs tested on all strings of length $\le r + 2$, cross-checked against Eisner's §7 $m=1$ proper-superset criterion and brute-force `Rankable`.

Verbatim stdout (exit code `0`):
```text
VERIFY_AST_INDEPENDENT_OK lines=494 bin_ops=['Add', 'Mult', 'Sub'] unary_ops=['Not', 'USub']
ALL_N3_ERCS_OK total=524288 yes=265 no=524023 le3=(151,1009) strict_le_U_pairs=984576
ADVERSARIAL_INSTANCES_OK edges=18 rand_yes=539 rand_no=910 missing_x=51
HARDNESS_REDUCTION_OK total=137 sat=62 unsat=75
CLEAN_AUDIT_ALL_PASSED
```

---

## 7. Non-Claims & Scope Boundaries

- **Length bound required:** This audit verifies `Rankable` $\in \mathrm{coNP}$ *only* under the standing §6.3 polynomial length-bound assumption (and polytime evaluation of $C_j$, $\mathrm{Gen}$ membership, and $u_x$ recovery). Dropping the polynomial candidate-length bound makes even `Check` (and `Rankable`) `PSPACE`-hard for unweighted $\{0, 1\}$-DFA constraints (via DFA intersection nonemptiness).
- **Search problem not settled:** Proving the decision problem `Rankable` $\in \mathrm{coNP}$ does not improve the $\mathrm{FP}^{\mathrm{NP}}$ upper bound for *constructing* a consistent ranking when one exists (e.g., via `RcdAll`).
- **Other variants unchanged:** No claim is made about `RankableSSet` ($\Sigma_2^p$-complete), general attested sets with uncertain underlying forms, fixed constraint sets $C$ (where Ellison 1994 gives `P` under finite-state assumptions), stratified/partially ordered rankings, `Best` under finite-state assumptions, or non-standard constraint codomains outside $\mathbb{N}$ (note $(\mathbb{Z}^n, \le_{\mathrm{lex}})$ is not well-ordered if $\mathrm{Gen}(u)$ is infinite).
- **Novelty scope:** This audit performed only a bounded spot-check (`tools/novelty_grep.py`, `tools/isitsolved_watch.py`, and targeted web searches for Eisner/SIGPHON 2000, Magri, Heinz–Kobele–Riggle, Schaefer–Umans, and `Rankable` `coNP-complete`, finding no prior resolution and noting no `CONTESTED.md`). It does **not** constitute exhaustive Gate 2/Gate 3 literature clearance across all citers or external venues; dedicated novelty watchers own that gate.
- **No modifications / no publication:** `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/` were not modified, and nothing was published.
