# Blind Adversarial Audit Report: `lonc-truszczynski-cs0107027-spm-horn-w1`

- **Auditor:** `n2-audit-12` (temporary blind Neon auditor, `gemini-4-neon-2-high`; `notes/` not consulted prior to verdict)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS**
- **Label:** `"written proof, internally audited"`
- **Blocking defects:** **None** *(note: Minor Nit 1 flags a trivial boundary-case parameter-padding discrepancy in `PROOF.md` L23/L36/L60–69/L186 against strict `k' = g(k)`; it is non-blocking because `k' <= max(1, k + 2^k)` holds strictly under standard FPT reducibility and mirrors the source paper's own Theorem `\ref{tw0}`, with a one-line padding fix noted below for optional pre-publication polish)*

---

## 1. Audited Artifact SHA-256 Hashes

- `targets/lonc-truszczynski-cs0107027-spm-horn-w1/TARGET.md` (74 lines):
  `14e8c204705a2dfb6b4665055730e3a83c093675f7f8d7d481bc3d57274b6562`
- `targets/lonc-truszczynski-cs0107027-spm-horn-w1/PROOF.md` (209 lines):
  `b700aeb3abc391518a4d166835d3bdaae08bc6dd19986da89c2cfe208f596579` *(matches `TARGET.md` L73)*
- `targets/lonc-truszczynski-cs0107027-spm-horn-w1/verify.py` (980 lines):
  `42a89e0f9efd4d386c525bfc67c97c688cf9eda7a52bbcdf14cb65ac668be7f2` *(matches `TARGET.md` L74)*

Primary-source copy independently fetched/inspected (from `arXiv:cs/0107027v2`, submitted 31 Jul 2001; v1 submitted 19 Jul 2001; comment: *"Submission to ACM TOCL; full version of the paper published in the Proceedings of ICLP 2001"*):
- `tools/.arxiv_cache/eprint/cs_0107027v2.src` (gzip of `tocl-submission.tex`):
  `a98e6d68af93798d4ad018f4dcb52c83fbb8c6ab593787a82c5822bb1f7713b7`
- Extracted `tocl-submission.tex` (2,126 lines, 98,809 bytes):
  `b9ebcf4d477b42131d62760f3d8a64498944b82a7cb9b3cce40803c7a152edf8`

Crossref API metadata cross-check:
- `10.1145/601775.601779`: *ACM Transactions on Computational Logic* **4**(1):91–119, Jan. 2003 (`is-referenced-by-count: 3`).
- `10.1007/3-540-45635-x_21`: *Lecture Notes in Computer Science* (*Logic Programming*, ICLP 2001), pp. 197–211, 2001.

*(Neither `TARGET.md`, `PROOF.md`, nor `verify.py` was modified; `notes/check-1.md` and `notes/novelty-g2-watch-2.md` were deliberately not read.)*

---

## 2. Verbatim Source Statement & Definition Fidelity (`cs/0107027v2`)

Checked directly against `tocl-submission.tex` (where `\SPM` is `{\cal SP}`, `\STM` is `{\cal ST}`, `\an` is `{\it 2N}`, `\ana` is `{\it 2NA}`):

1. **Table 2 (`\label{tab2}`, L370–390):** Row `$\SPM$`, column `${\cal H}_=$` (L379–380) reads `W[1]-h, in W[2]`. Exact match.
2. **Introduction prose (L404–407):**
   > `We also showed that the problem $\SPM_=({\cal H})$ is in the class W[2]. The exact fixed-parameter complexity of $\SPM_=({\cal H})$ remains unresolved.`
3. **Introduction summary (L483–486):**
   > `Finally, our work leaves three problems unresolved. While we obtained some bounds for the problems $\SPM_=({\cal H})$, $\STM'_\leq({\cal A})$ and $\STM'_=({\cal A})$, we did not succeed in establishing their precise fixed-parameter complexities.`
   Exact verbatim match with `TARGET.md` L21.
4. **Theorem `\ref{tw14}` (L1523–1532):**
   > `The problem $\SPM_=({\cal H})$ is $W[1]$-hard and belongs to $W[2]$.`
   *(See Minor Nit 3: `TARGET.md` L19 concatenates L1524 and L406–407 into a single quote without an ellipsis.)*
5. **Definitions (L197–210, L266–283, L506–575, L601–622):**
   - **Rule & Horn program (L511–524):** Every rule has a single head atom `p` (`p \leftarrow q_1, \dots, q_m` with `m >= 0`, empty negative body). Definite Horn programs with no headless integrity constraints; exact match with `PROOF.md` L11–13. Duplicate body atoms collapse under `b^+(r) = \{q_1, \dots, q_m\}`.
   - **Model & supported model (L542–575):** Models are restricted to `M \subseteq \At(P)`; `M` is supported iff it models the Clark completion `\comp(P)` (empty disjunction = contradiction, empty conjunction = true). Equivalently: (1) `b(r) \subseteq M \implies h(r) \in M` for all `r \in P`, and (2) every `p \in M` has `r \in P` with `h(r) = p` and `b(r) \subseteq M`. Exact match.
   - **Problem `\mathcal{SP}_=(\mathcal{H})` (L267–269):** Given finite Horn program `P \in \mathcal{H}` and integer `k`, decide whether `P` has a supported model `M` with `|M| = k`, parameterized by `k`. `PROOF.md` handles all `k \in \mathbb{Z}` (including `k < 0`).
   - **Formula classes (L605–622) & Theorem `\ref{t-l}` (L716–719):** Models of `\Phi` are subsets of `\At(\Phi)`. `\an_3` allows clauses of at most 3 literals (including unit clauses and tautological clauses). Theorem `\ref{t-l}` states `\mathrm{W}[1]`-completeness of `\mathcal{M}_=(\an_3)` and `\mathcal{M}_=(\ana)` (citing Downey & Fellows 1997).
   - **FPT reducibility (Definition `\ref{red}`, L197–210):** Requires running time `O(q(|y|)|x|^p)` and item 3: "`y'` depends upon `y` only." *(See Minor Nit 1 regarding boundary-case parameter values.)*

---

## 3. Independent Mathematical Audit of `PROOF.md`

### 3.1 Section 2 (`W[1]`-Hardness, L31–45)
- Matches `cs/0107027v2` Theorem `\ref{tw14}` (L1528–1531) and Theorem `\ref{t4.3}` (L1127–1151).
- Edge cases checked: `k < 0`, `k > |\At(\Phi)|`, `k = 0` with `\Phi = \emptyset` (empty conjunction, gives `P_\Phi = \emptyset`, `M = \emptyset` is YES for both), `k = 0` with an empty clause `C = \bot` (`r_C = (a_0 \leftarrow \emptyset)` forces `a_0 \in M`, NO for both), duplicate literals/clauses, `1 <= k <= |\At(\Phi)|` (clique `a_i \leftarrow a_j` forbids any `a_i \in M`, self-loops `x \leftarrow x` support every `M \subseteq \At(\Phi)`). **Sound** *(see Minor Nits 1 and 5)*.

### 3.2 Section 3.1 (Preprocessing & Boundary Cases, L53–69)
- Deduplicating body atoms and duplicate rules preserves `\At(P)`, models, and supported models in polynomial time.
- For all `S` with `|S| <= k`, `H(S)` in deduplicated `P` equals `H(S)` in `P'`.
- All five boundary branches verified:
  1. `k < 0` or `k > n` -> NO (valid, including `P = \emptyset, k \neq 0`).
  2. `k = 0` -> YES iff `H(\emptyset) = \emptyset` (valid, including `P = \emptyset`).
  3. `k = n` (now `n >= 1`) -> YES iff every `x \in V` is a head of some rule in `P` (valid; `V` is always a model and every body lies in `V`).
  4. `k = 1` (now `n >= 2`) -> YES iff `\exists a \in V` with `H(\emptyset) \subseteq \{a\}`, `H(\{a\}) \subseteq \{a\}`, and `a \in H(\emptyset) \cup H(\{a\})` (valid; rules with `|b(r)| >= 2` cannot fire on `\{a\}`).
  5. `|H(\emptyset)| > k` (now `2 <= k < n`) -> NO (every model contains `H(\emptyset)`).
- **Sound** *(see Minor Nit 1 regarding `k' = 1` vs `k + 2^k`)*.

### 3.3 Section 3.2 (Main Construction, `2 <= k < n`, `|H(\emptyset)| <= k`, L71–128)
- **Lemma 1:** Every `r \in P \setminus P'` has `|b(r)| > k = |M|`, so `b(r) \not\subseteq M`. Moreover, if `M \subseteq V` is a supported model of `P` of size `k`, every `p \in M` is supported by some `r \in P'`, so `M \subseteq \At(P')` holds automatically even without retaining `V \setminus \At(P')`. **Airtight.**
- **Active bodies & tuples:** `S \in \mathcal{B} \iff (|S| <= k \land H(S) \neq \emptyset)`; `|\mathcal{B}| <= |P'|`, `|\mathcal{B}^{\downarrow}| <= |P'| \cdot 2^k`, and `|T_I| <= |\mathcal{B}^{\downarrow}| \cdot k! <= |P'| \cdot 2^k \cdot k!`. Verified.
- **Patterns `\mathcal{A}`:** `|\mathcal{A}| <= (2^k)^k (2^k)^{2^k} = 2^{k^2 + k 2^k}`. Lower bound `|\mathcal{A}| >= 2` proof at L95 checked: since `0 <= |H(\emptyset)| <= k`, a `J_\emptyset` of size `|H(\emptyset)|` exists; since `k >= 2`, `2 \in [k]` so `J_{\{1\}} = \{1\}` and `J_{\{1\}} = \{1, 2\}` give two distinct valid patterns with `I_j = \{j\}` (`j \in J_{\{j\}}`). **Airtight.**
- **Groups & exact `\At(\Phi_P)` coverage:** `1 + k + (2^k - 1) = k + 2^k = k'` pairwise disjoint groups. Every variable referenced in `(C1)–(C6)` belongs to these groups; in `(C3c)`, `|I| >= 2` implies `I' = I \setminus \{\min(I)\} \in \mathcal{K}`, and `\vec{t}|_{I'}` is injective with image in `\mathcal{B}^{\downarrow}`, so `\vec{t}' \in T_{I'}`. Since `|\mathcal{A}| >= 2` and `n >= 3`, `(C1)` covers `G_{\mathrm{pat}}`, all `G_i`, and all `G_I` with `T_I \neq \emptyset`; `(C6)` covers `z_I` when `T_I = \emptyset`. Every clause has length `2` or `3`, so `\Phi_P \in \an_3`. **Airtight.**
- **Degenerate subcases checked:** `P' = \emptyset` (`\mathcal{B} = \mathcal{B}^{\downarrow} = \emptyset`, all `T_I = \emptyset`), facts-only `P'` with `1` or `k` facts, atoms occurring only in `P \setminus P'`, `S_I \in \mathcal{B}^{\downarrow} \setminus \mathcal{B}`, `|H(S_I)| > k`, `|H(S_I)| = |J_I|` with partial overlap outside `M`, self-loops `a \leftarrow a` and `a \leftarrow a, b`, and bodies containing duplicate atoms before preprocessing. All handled cleanly.

### 3.4 Section 3.3 (Correctness, L129–181)
- **Forward (`\Rightarrow`):** Given supported model `M = \{a_1, \dots, a_k\}` (distinct), `S_{I_j} = b(r_j)`, `H(S_I) \subseteq M`, `J_I = \{j : a_j \in H(S_I)\}` gives `|J_I| = |H(S_I)|` and `j \in J_{I_j}`, so `\alpha \in \mathcal{A}`. Assignment `M'` chooses exactly one variable from each of the `k'` disjoint groups (`|M'| = k'`). Verified satisfaction of `(C1)`, `(C2)`, `(C3a)`, `(C3b)`, `(C3c)`, `(C4)`, `(C5a)` (crucially only forbidding `\mathrm{img}(\vec{t}) \in \mathcal{B}`, NOT `\mathcal{B}^{\downarrow}`), `(C5b)` (crucially `J_I \neq \emptyset \implies H(S_I) \neq \emptyset \implies S_I \in \mathcal{B} \subseteq \mathcal{B}^{\downarrow}`), and `(C6)`. **Airtight.**
- **Backward (`\Leftarrow`):** Pigeonhole + `(C1)` forces `|M' \cap G| = 1` for every group `G`. `(C2)` forces distinct `a_1, \dots, a_k`, so `|M| = k`.
  - **Claim 1:** Induction on `|I| >= 1` using `(C3b)` (base) and downward closure of `\mathcal{B}^{\downarrow}` + `(C3c)` (step). **Airtight.**
  - **Claim 2:** All three cases (`I = \emptyset` via `(C4)` + `|J_\emptyset| = |H(\emptyset)|`; `I \in \mathcal{K}, J_I = \emptyset` via Claim 1 + `(C5a)`; `I \in \mathcal{K}, J_I \neq \emptyset` via `(C5b)` ruling out `z_I`, `(C3a)` pinning `\vec{t} = \vec{t}_I`, `(C5b)` forcing `S_I \in \mathcal{B}`, `|H(S_I)| = |J_I|`, and `\{a_j : j \in J_I\} \subseteq H(S_I)`, hence equality by distinctness and finiteness). **Airtight.**
  - **Model & Support:** `b(r) \subseteq M \implies b(r) = S_I \implies h(r) \in H(S_I) \neq \emptyset \implies J_I \neq \emptyset \implies H(S_I) = \{a_j : j \in J_I\} \subseteq M`. For `p = a_j \in M`, `j \in J_{I_j} \implies J_{I_j} \neq \emptyset \implies a_j \in H(S_{I_j})`, giving `(a_j \leftarrow S_{I_j}) \in P'` with `S_{I_j} \subseteq M` (also ensuring `M \subseteq \At(P')`). By Lemma 1, `M` is a supported model of `P` of size `k`. **Airtight.**

### 3.5 Section 3.4 (Parameter & FPT Running Time, L183–203)
- Every variable-count and clause-count upper bound (`(C1)–(C6)`) checked independently and verified valid, even if `(C1)`/`(C2)` emit ordered pairs. Total clause count `<= f_2(k)(n + m + 1)^2` and total deterministic runtime `f_3(k) \|(P, k)\|^{O(1)}` with elementary computable `f_3` and constant exponent independent of `k`. *(See Minor Nits 1 and 4.)*

### 3.6 Section 4 (Remark on `cs/0107027v2` Theorem `\ref{t4.3}`, L207–209)
- Verified directly against `tocl-submission.tex` L1176–1243 (note L1181–1182 even contain a commented-out `%z_i` slack-variable line!). On `P = \{a \leftarrow b, c \leftarrow c\}`, `k = 2`, the literal formula `\Phi_P` of Theorem `\ref{t4.3}` has `18` variables (`3` atoms, `12` copies, `3` subset vars `u[\emptyset], u[\{b\}], u[\{c\}]`), and exhaustive enumeration of all `2^{18}` subsets confirms its model sizes are strictly `\{1, 6, 7, 12, 18\}` — missing the claimed `(k+1)2^k + k = 14`, with `M = \{a, c\}` giving `|M'| = 12`. Observation is accurate. *(See Minor Nit 6.)*

---

## 4. Computational Verification

### 4.1 Provided Verification Script (`verify.py`)
- **Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/lonc-truszczynski-cs0107027-spm-horn-w1/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=8650
  BOUNDARY_CASES_OK cases=33
  NAIVE_BRUTEFORCE_PATTERN_OK checks=50
  RANDOM_K2_FULL_OK trials=60 yes=30 no=30
  K3_SINGLE_PATTERN_OK checks=7
  HARDNESS_REDUCTION_OK trials=30 yes=10 no=20
  THM43_SLIP_CHECK_OK actual=12 claimed=14
  ALL_CHECKS_PASSED
  ```

### 4.2 Independent Clean-Room Sanity Checks
Because `verify.py`'s `solve_exact_k_via_groups` (L635–645) restricts to permutations and deterministic `u/z` picks (assuming `(C2)` and `(C3)` rather than checking them directly), a fresh script was written in artifact scratch (`audit_cleanroom.py`, zero code reused from `verify.py`) implementing `PROOF.md` literally and solving with a completely reduction-agnostic exact-weight CNF DPLL solver (with unit propagation, weight pruning, and optional group branching activated *only* after verifying the `(C1)` cliques verbatim in the clause list), plus naive `itertools.combinations` enumeration and full mutation testing.

- **Command:** `.venv/bin/python -B -W error -u .../scratch/audit_cleanroom.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  TEST1_EDGE_CASES_OK count=35
  TEST2_RANDOM_K2_OK trials=250 yes=86 no=164
  TEST3_NAIVE_ALL_PATTERNS_OK pattern_instances=308
  TEST4_K3_EXHAUSTIVE_OK cases=9 patterns_solved=269
    (note: drop_C6 caught=False — expected False because z_I already appears in (C5b) for patterns with J_I != empty)
  TEST5_MUTATIONS_ALL_CAUGHT semantic_count=13
  TEST6_HARDNESS_OK count=112
  TEST7_SEC4_OK slip_model_sizes=[1, 6, 7, 12, 18] mh_trials=50
  TEST8_KPRIME_VALUES k=2 -> [1, 6]
  TEST8_HARDNESS_KPRIME_VALUES k=2 -> [0, 2]
  CLEANROOM_ALL_DONE
  ```
- **Coverage:**
  - `TEST1`: 35 adversarial edge cases (`P = \emptyset`, `k \in \{-2,-1,0,1,2\}`, `P' = \emptyset`, facts-only `P'` with 0/1/2/3 facts, `\mathcal{B}^{\downarrow} \setminus \mathcal{B} \neq \emptyset`, duplicate body atoms collapsing `|b(r)|` from 3 to 1, duplicate rules, `|H(S)| > k`, `|H(S)| = |J_I|` with partial overlap outside `M`, unsupported size-2 models, atoms dropped from `P'`, 3-cycles), using literal `\mathcal{A}` (and plain DPLL with no group hint for `n <= 4`).
  - `TEST2`: 250 random `k = 2` Horn programs (`n \in \{3, 4, 5\}`) across 4 distributions (40 also checked with literal `(I_j, J_I)` `\mathcal{A}`).
  - `TEST3`: 308 naive `itertools.combinations` checks across *all* single-pattern restrictions `\Phi_\alpha` on 5 `k = 2, n = 3` instances (confirming zero spurious non-group models).
  - `TEST4`: 9 adversarial `k = 3, n = 4` programs (including 3-body triggers, mutual 3-body support with no size-1/2 bodies, 4-body ignored rules, unsupported models), solving all 269 cardinality-feasible `(J_I)` patterns (fixing `J_\emptyset` by `[3]`-symmetry) with the generic exact-weight DPLL solver (zero assumption on `(C2)`/`(C3)`).
  - `TEST5`: Mutation testing confirmed all 12 semantic mutations (`drop_C1`, `drop_C2`, `drop_C3a`, `drop_C3b`, `drop_C3c`, `drop_C4`, `drop_C5a`, `C5a_use_Bdown`, `drop_C5b_z`, `drop_C5b_card`, `drop_C5b_mem`, `no_downward_closure`) plus `drop_support` break equivalence on concrete instances. (`drop_C6` is harmlessly redundant because every `I \in \mathcal{K}` already appears in `(C5b)` for valid patterns with `J_I \neq \emptyset`.)
  - `TEST6`: 112 hardness-reduction instances including `k = -1, 0, n, n+1`, empty formula, empty clause, duplicate literals/clauses.
  - `TEST7`: Exact `2^{18}`-subset enumeration of the literal `cs/0107027v2` Theorem `\ref{t4.3}` formula (`slip_model_sizes = [1, 6, 7, 12, 18]`, `14` absent), plus 50 random `k = 2` checks of the `\mathcal{M}_=(\mathcal{H})` bonus remark.
  - `TEST8`: Confirmed `k'` takes values `\{1, 6\}` at `k = 2` in §3 and `\{0, 2\}` at `k = 2` in §2 (documenting Minor Nit 1).

---

## 5. Blocking Defects

None.

---

## 6. Minor Non-Blocking Nits

1. **Boundary-case output parameter `k'` vs. strict `k' = g(k)` (`PROOF.md` L23, L36, L60–69, L186; `TARGET.md` L37; recommended 2-line polish):**
   `PROOF.md` L23 (and `cs/0107027v2` Def. `\ref{red}` item 3, L206–207) state that `k' = g(k)` depends *only* on `k`, and L186 states `k' = k + 2^k` (or `k' = 1` in boundary cases), "depending only on `k`." In fact, for `k >= 2`, §3 outputs `k' = 1` when `k >= n` or `|H(\emptyset)| > k` and `k' = k + 2^k` otherwise (e.g., at `k = 2`, `k' \in \{1, 6\}`); similarly §2 L36 outputs `k' = 0` when `k >= 1` and `k > |\At(\Phi)|` and `k' = k` otherwise (and `TARGET.md` L37 writes `(P, k) \mapsto (\Phi_P, k + 2^k)`).
   *Why non-blocking:* `k' <= \max(1, k + 2^k)` (resp. `k' <= \max(0, k)`) holds strictly, satisfying the standard modern FPT many-one reduction definition (Flum–Grohe 2006 / Cygan et al. 2015), which preserves `\mathrm{W}[1]`, and directly matches `cs/0107027v2`'s own convention in Theorem `\ref{tw0}` (L646–648, `k' = k` vs. `k' = 0`). To satisfy strict `k' = g(k)` verbatim without invoking `k' <= g(k)`, one simply sets `k' = g(k) := k + 2^k` for `k >= 0` (`1` for `k < 0`) with `\Phi_{\mathrm{YES}} = \bigwedge_{r=1}^{k'} c_r` and `\Phi_{\mathrm{NO}} = (c) \wedge (\neg c)` in §3.1, and `P = \{a_0 \leftarrow \emptyset, \dots, a_k \leftarrow \emptyset\}` with `k' = k` when `k > |\At(\Phi)|` in §2.
2. **Notation mismatch vs. `cs/0107027v2` Theorem `\ref{t-l}` (`PROOF.md` L20, L23, L33; `TARGET.md` L36, L44):** `PROOF.md` writes `\mathcal{2N}`, `\mathcal{2N}_3`, `\mathcal{2N}^-` (and says "cited verbatim as Theorem `\ref{t-l}`"), whereas `cs/0107027v2` denotes antimonotone 2-normalized formulas by `2NA` (`\ana`). Identical class. (Also `PROOF.md` L23 uses `1997` for Downey & Fellows' book, copied from `cs/0107027v2` L2074; the published Springer monograph date is `1999`.)
3. **Spliced quotation in `TARGET.md` L19:** Concatenates two verbatim sentences from different locations (`tocl-submission.tex` L1524 and L406–407) without an ellipsis `[...]`.
4. **Parenthetical runtime expression in `PROOF.md` L199, L201:** L201 writes `O(m \cdot 2^k \cdot k \log m)` (sorting `m \cdot 2^k` tuples of length `<= k` is `O(m \cdot 2^k \cdot k(k + \log m))` comparisons) and `O(m^2 \cdot 2^k \cdot k)` (naive deduplication of `\mathcal{B}^{\downarrow}` of size `m \cdot 2^k` is `O(m^2 \cdot 2^{2k} \cdot k)`), omitting `O(\log n)` atom-comparison cost; L199 also leaves implicit the polynomial `\|(P, k)\|^{O(1)}` initial deduplication of raw-input duplicate body atoms/rules. Still strictly FPT with fixed polynomial exponent independent of `k`.
5. **Minor wording imprecisions in `PROOF.md`:** L45 says "For `k = 0`, `a_0` is present and has no clique rules" (if `\Phi` has `0` clauses, `a_0 \notin \At(P_\Phi)` and `P_\Phi = \emptyset`, though `M = \emptyset` still agrees); L109 says "every clause has length `1`, `2`, or `3`" (in fact `(C1)–(C6)` all have length `2` or `3`); L125 `(C6)` is harmlessly redundant since `z_I` already occurs in `(C5b)` for valid patterns with `J_I \neq \emptyset`.
6. **Section 4 bonus remark (`PROOF.md` L209; `TARGET.md` L38):** Says "Simply omitting the support requirement `j \in J_{I_j}` from the definition of `\mathcal{A}` in Section 3.2" yields `\mathcal{M}_=(\mathcal{H}) \in \mathrm{W}[1]`; strictly speaking, boundary cases 3 (`k = n`, always YES) and 4 (`k = 1`, omit `a \in H(\emptyset) \cup H(\{a\})`) in §3.1 must also drop their support checks.
7. **Metadata & `verify.py` hygiene:**
   - `TARGET.md` L7 lists `age_years: 25.4` (measured from `cs/0107027v1`, Jul. 2001; the Jan. 2003 ACM TOCL issue is `~24.0` years old).
   - `verify.py` L294–295: `trivial_yes`/`trivial_no` has `groups = (("c",),)` vs. clause variable `("c",)` (unused because `eval_formula` is bypassed on trivial cases).
   - `verify.py` L635–645: `solve_exact_k_via_groups` assumes `(C2)` and `(C3)` without asserting/enumerating them (covered instead by L759–829 naive checks and now by our clean-room generic solver).
   - `verify.py` L665: `hardness_reduction` returns tuple head `("a",)` instead of `"a"` for out-of-range `k`, and L950 never exercises `k < 0`, `k > n`, or duplicate literals in clauses.
   - `verify.py` L775/L913 comments say "20 patterns" / "10 arbitrary valid patterns" while code runs `12` / `5` (and 4 of the 5 `k = 3` patterns at L932 violate `j \in J_{I_j}`, which only strengthens the UNSAT check on NO-instances). L729 (`empty_T12_no`) and L734 (`chain_3_k2`) are duplicate test programs.

---

## 7. Scope & Non-Claims

- **Published VoR PDF not directly inspected:** The paywalled *ACM TOCL* **4**(1):91–119 (Jan. 2003) VoR PDF (`doi:10.1145/601775.601779`) was not downloaded; verbatim verification was performed against the open-access `arXiv:cs/0107027v2` LaTeX source (`tocl-submission.tex`, 31 Jul 2001) plus Crossref metadata. Retention of the unresolved status of `\mathcal{SP}_=(\mathcal{H})` (and the Theorem `\ref{t4.3}` slip) in the printed Jan. 2003 TOCL version was not independently verified against the VoR PDF.
- **Not a full Gate 2/3 novelty sweep:** Prior `notes/` were not consulted, and beyond the source fetch and spot web/Crossref queries, this audit does not repeat an exhaustive database/citation/repository novelty sweep (note `TARGET.md` L60–61 left OpenAlex HTTP 429 and DataCite retry empty body as Gate 2/3 residuals for the watch lane).
- **Not claimed: other variants or semantics:** Does not address `\mathcal{ST}'_\le(\mathcal{A})`, `\mathcal{ST}'_=(\mathcal{A})`, headless integrity constraints (non-definite Horn clauses), disjunctive/aggregate/first-order programs, counting supported models (`\#\mathrm{W}[1]`), or structural parameterizations.
- **Standard complexity dependencies:** Relies on `\mathrm{W}[1]`-completeness of `\mathcal{M}_=(\an_3)` and `\mathcal{M}_=(\ana)` (`cs/0107027v2` Theorem `\ref{t-l}` / Downey–Fellows).
- **Not mechanized or peer-reviewed:** This is an internal blind written-proof audit supported by bounded finite computational verification, not formal proof-assistant mechanization (e.g., Lean) or external peer review.
