# Blind Adversarial Audit — `backstrom-jonsson-jair3534-macro-vs-crar`

- **Auditor:** `audit-4` (strictly blind Pro Pass-1; `notes/` and prior target board posts unread)
- **Date:** 2026-12-26
- **Verdict:** **`NEEDS_FIX`**
- **Target files audited:**
  - `targets/backstrom-jonsson-jair3534-macro-vs-crar/TARGET.md` (`73` lines)
  - `targets/backstrom-jonsson-jair3534-macro-vs-crar/PROOF.md` (`145` lines)
  - `targets/backstrom-jonsson-jair3534-macro-vs-crar/verify.py` (`425` lines)

---

## Executive Summary

The **core mathematical construction and separation theorem in `PROOF.md` are sound and elegant**: the deterministic positive-precondition propositional $\mathrm{Strips}$ family $p_n$ (Lemma 1), its uniform $O(\log n)$-size $O(n^3)$-time $f$-$\mathrm{Crar}$ via binary search on $S_n(k) = (k-1)(k+2n+4)/2$ (Lemma 2), and the LCA-pair injectivity argument for the exponential macro-plan lower bound $\|\mu\| \ge 2^n - 1$ (Lemma 3) genuinely settle §7.5 Open Question 1 of Bäckström & Jonsson (*JAIR* **44**, 2012, pp. 172–173) unconditionally.

However, there is **one substantive proof gap** in Lemma 3 (`PROOF.md:108, 130` & `TARGET.md:45` — discarding only *unreachable* nonterminals and omitting *non-generating/unproductive* nonterminals, rendering the claimed unique-derivation property literally false on arbitrary acyclic CFGs) and **one concrete verifier docstring-vs-code mismatch** in `verify.py` (`verify.py:14–16` claims it verifies both a trivial flat grammar and a shared Ruler-block grammar, whereas `verify.py:323–408` tests neither and never exercises nonzero `trail`/`lead`, $\varepsilon$-rules, or cross-block subtrees), plus minor polish items. All fixes are surgical; verdict is **`NEEDS_FIX`**.

---

## 1. Primary-Source & Follow-Up Verification

1. **Canonical *JAIR* **44** (2012) VoR PDF:**
   - Downloaded directly from `https://jair.org/index.php/jair/article/download/10763/25704`: HTTP `200`, `330,963` bytes, `37` pages matching published `pp. 141–177`, SHA-256 `5447dbec57f662db3ea79963ef9aad030496e5fb2ba4d24fac913e8ffac8e322` (exact match to `TARGET.md:15–19`).
   - Masthead visually verified on PDF p. 1: *Journal of Artificial Intelligence Research 44 (2012) 141–177*, `Submitted 11/11; published 05/12`, Christer Bäckström and Peter Jonsson, `©2012 AI Access Foundation`.
   - Crossref (`10.1613/jair.3534`): Vol. 44, pp. 141–177, published `2012-05-24`, `update-to: None`, `updated-by: None` (zero errata).
   - **Definitions & verbatim quotes verified directly against VoR:**
     - §2.2 Def. 2 (pp. 145–146): propositional $\mathrm{Strips}$ (`f = <V, A>`, consistent literal preconditions/postconditions, determinism = at most one applicable action at every reachable state). Matches `PROOF.md:8`.
     - §5.1 Def. 18 (pp. 154–155): $f$-$\mathrm{Crar}$ (`\|\rho\| \le f(\|\mathfrak{f}\|)`, space $\le f(\|\mathfrak{f}\|)$ incl. input/output tapes, outputs action $i$ for $1 \le i \le |\omega|$ in $f(\|\mathfrak{f}\|)$ time; p. 155 allows applying interchangeably to instances $p$). Matches `PROOF.md:9`.
     - §5.4 (p. 163): macro plan = acyclic CFG / compressed grammar representing a single plan $\omega \in A^*$, Theorem 32 gives $\text{polynomial macro plans} \subseteq \mathrm{Crar}$. Matches `PROOF.md:10`.
     - §7.5 (pp. 172–173): both quoted statements and the inclusion chain in `TARGET.md:33–37` match the VoR verbatim.
2. **Follow-up citation check (*Automaton Plans*, Bäckström–Jonsson–Jonsson, *JAIR* **51**, 2014, pp. 255–291, `doi:10.1613/jair.4391`):**
   - Verified directly against VoR PDF (`jair.org/index.php/jair/article/download/10908/26011`): Theorem 1 (p. 269) proves $\mathrm{AUTRUE} \sqsubseteq_p \mathrm{Crar}$, and Theorem 3 (p. 273) proves $\mathrm{MACR} \sqsubset_p \mathrm{AUTRUE}$ unless $\mathrm{P} = \Pi_2^p$ (conditional polynomial-time translatability separation, Def. 8 p. 268). Context notes at `PROOF.md:20` and `TARGET.md:49` are completely accurate.

---

## 2. Substantive / Blocking Findings (Must Fix)

### Finding 1 — Proof Gap in Lemma 3: Missing Non-Generating (Unproductive) Nonterminal Elimination
- **Locations:** `PROOF.md:108` (Proof of Lemma 3), `PROOF.md:130` (Remark), and `TARGET.md:45`.
- **Statement as written (`PROOF.md:108`):**
  > Discard any nonterminals unreachable from $S$ (this cannot increase $\|\mu\|$ or change $L(\mu)$). Every remaining nonterminal $U \in N$ derives a **unique** string $\mathrm{val}(U) \in A_n^*$: indeed, if some reachable $U$ derived two distinct strings $u_1 \ne u_2$, then embedding both derivations into a single context $\alpha U \beta$ reachable from $S$ would produce two distinct strings $\alpha u_1 \beta \ne \alpha u_2 \beta$ in $L(\mu)$, contradicting $L(\mu) = \{\omega_n\}$.
- **Counterexample to the intermediate claim:** Let $\mu_0$ be any valid acyclic CFG with $L(\mu_0) = \{\omega_n\}$, and add a nonterminal $Z_{\mathrm{dead}}$ with **no** production rules ($L(Z_{\mathrm{dead}}) = \emptyset$), a nonterminal $U$ with two rules $U \to \mathsf{start\_dec}$ and $U \to \mathsf{finish}$, and a rule $S \to U Z_{\mathrm{dead}}$. Then $\mu$ is an acyclic CFG with $L(\mu) = \{\omega_n\}$, and both $U$ and $Z_{\mathrm{dead}}$ are **reachable from $S$**, yet:
  1. $Z_{\mathrm{dead}}$ derives **zero** terminal strings (not a unique string $\mathrm{val}(Z_{\mathrm{dead}})$);
  2. $U$ derives **two** distinct strings $\mathsf{start\_dec} \ne \mathsf{finish}$, and embedding them in the reachable context $U Z_{\mathrm{dead}}$ does not yield strings in $L(\mu)$ because $Z_{\mathrm{dead}}$ is non-generating.
- **Required fix:** Perform standard two-step useless-symbol elimination in `PROOF.md:108`:
  1. First discard all **non-generating** (unproductive) nonterminals $U$ with $L(U) = \emptyset$, together with all production rules mentioning them (cannot increase $\|\mu\|$ or change $L(\mu)$, and $S$ survives since $L(\mu) = \{\omega_n\} \ne \emptyset$).
  2. Then discard all nonterminals unreachable from $S$ in the resulting grammar (likewise cannot increase $\|\mu\|$ or change $L(\mu)$).
  Then every remaining (*useful*) nonterminal $U \in N$ is both generating ($L(U) \ne \emptyset$) and reachable via a sentential form $\alpha U \beta$ whose every symbol is generating ($\alpha \Rightarrow^* \alpha' \in A_n^*$, $\beta \Rightarrow^* \beta' \in A_n^*$), whence every useful $U \in N$ derives a unique string $\mathrm{val}(U) \in A_n^*$. Update `PROOF.md:130` (`reachable` $\to$ `useful (generating and reachable)`) and `TARGET.md:45` (`every reachable nonterminal` $\to$ `after removing non-generating and unreachable nonterminals, every useful nonterminal`).

### Finding 2 — `verify.py` Docstring-vs-Code Mismatch & Trivial Lemma 3 Test Coverage
- **Locations:** `verify.py:14–16` vs `verify.py:323–408` (`check_lemma3_on_cfg`), `verify.py:67–78` (dead code `is_odd`), and `TARGET.md:57, 65`.
- **Issues:**
  1. `verify.py:14–16` claims `check_lemma3_on_cfg` verifies the LCA-triple identity `(*)` and bound $\sum(|\gamma_U|-1) \ge 2^n - 1$ `on both a trivial flat grammar and a shared Ruler-block grammar`. In reality, `verify.py:323–408` builds **neither** — it builds only a single 2-level grammar `BLK_k -> beta_k`, `START -> BLK_1 ... BLK_{2^n-1}` where every `BLK_k` RHS consists solely of terminals, so `trail_dec` is always `0`, `lead_dec` is always `0`, and no $\varepsilon$-rules, shared Ruler chunks, or cross-block nonterminals are ever exercised.
  2. `verify.py:382–406` scans all `(U, i)` heuristically without constructing the derivation tree or checking injectivity of the actual LCA pairs `(U_k, i_k)` for $k = 1, \dots, 2^n - 1$.
  3. `verify.py:67–78` defines `is_odd(m)` which is never called anywhere in the file.
- **Required fix:** Update `check_lemma3_on_cfg` to genuinely test BOTH a flat grammar AND a shared Ruler-block grammar (e.g., sharing $R_0 \to \varepsilon$, $R_m \to R_{m-1}\,\mathsf{dec}_{m-1}\,R_{m-1}$ plus cross-block nonterminals so nonzero `trail`, nonzero `lead`, $\varepsilon$-productions, and exact LCA-pair injectivity are all exercised), remove dead function `is_odd`, and sync `TARGET.md:65` verbatim stdout (and `nodes=...`).

---

## 3. Mathematical Audit of `PROOF.md` (Step-by-Step)

- **Step 1 (`PROOF.md:24–54`):** Completely verified. $|V_n| = 5n + 4$, $|A_n| = 4n + 2$, all preconditions purely positive, all postconditions consistent, total literal occurrences $8n + 6n + 5 + (\frac{3}{2}n^2 + \frac{5}{2}n) + (\frac{5}{2}n^2 + \frac{11}{2}n) + (2n + 3) = 4n^2 + 24n + 8$, exact for all $n \ge 1$ including $n = 1$.
- **Step 2 / Lemma 1 (`PROOF.md:58–75`):** Completely watertight. Dual-rail well-formedness, phase mutual exclusion (`copy + dec + goal = 1`), unique applicable action at every non-goal state, exact decrement/increment semantics ($\min\{j : x_j = 0\} = \nu_2(k + 1)$ for $1 \le k < 2^n - 1$), goal reached only at the final state, and zero applicable actions at the goal state all hold for every $n \ge 1$ (including $n = 1$).
- **Step 3 / Lemma 2 (`PROOF.md:79–99`):** Completely watertight under Definition 18 (JAIR 44, pp. 154–155).
  - Exact prefix sum $S_n(k) = (k-1)(k+2n+4)/2$, $S_n(k+1) - S_n(k) = k + n + 2$, $|\omega_n| = S_n(2^n) < 2^{2n+1} < 2^{2n+2}$ for all $n \ge 1$, and $\mathrm{mid} + 2n + 4 < 2^{n+3}$ for all $n \ge 1$.
  - Case dispatch on offset $t = i - S_n(k)$ matches Lemma 1 symbol-for-symbol; size $O(\log n)$, space $O(n)$, multi-tape time $O(n^3) = O(\|\mathfrak{f}_n\|^{3/2}) \le c\|\mathfrak{f}_n\|^2$.
  - *Minor non-blocking polish (recommended while patching):*
    1. `PROOF.md:15` states `or O(n^4) on a single-tape DTM` while `PROOF.md:98` only writes the multi-tape $O(n^3)$ time; adding one clause in `PROOF.md:98` noting that simulating an $O(n^3)$-time, $O(n)$-space multi-tape DTM on a single-tape DTM takes $O(T \cdot S) = O(n^4) = O(\|\mathfrak{f}_n\|^2) \le f(\|\mathfrak{f}_n\|)$ makes the Theorem/Lemma 2 match completely self-contained.
    2. `PROOF.md:90` (`mid = floor((lo + hi)/2)`) can briefly specify the standard update (`if S_n(mid) < i: ans <- mid; lo <- mid + 1; else hi <- mid - 1`, or upper-mid `floor((lo + hi + 1)/2)` as in `verify.py:246`) to avoid ambiguity with the `lo = mid` infinite-loop pitfall.
- **Step 4 / Lemma 3 (`PROOF.md:103–130`):** Once Finding 1 (pruning non-generating then unreachable nonterminals) is fixed, the rest of the proof is **100% airtight** for arbitrary acyclic CFGs (including non-CNF rules, $\varepsilon$-productions since $\varepsilon \in \Sigma_{\mathrm{dec}}^*$, unit chains, and repeated occurrences of the same nonterminal $U$ in $T$). Both boundary walls ($\mathsf{start\_dec} \notin \Sigma_{\mathrm{dec}}$ and $\mathsf{exit}_k \notin \Sigma_{\mathrm{dec}}$) make $\mathrm{trail}(\mathrm{val}(X_{i_k}))$, $\mathrm{lead}(\mathrm{val}(X_{j_k}))$, and $j_k = \min\{j > i_k : \mathrm{val}(X_j) \notin \Sigma_{\mathrm{dec}}^*\}$ exact deterministic functions of $(U_k, i_k)$, proving $2^n - 1 \le \sum_{|\gamma_U| \ge 1} (|\gamma_U| - 1) \le \|\mu\|$.
- **Scope and Non-Claims (`PROOF.md:140–145`, `TARGET.md:67–73`):** Accurate, well-scoped, no overclaims (correctly notes LZ77 and `AUTRUE` are not covered, and other §7.5 open questions remain open).

---

## 4. Verification Runs, Hygiene & Clean-Room Check

1. **Target verifier (`verify.py`):**
   - Command: `.venv/bin/python -B -W error -u targets/backstrom-jonsson-jair3534-macro-vs-crar/verify.py` (exit `0`).
   - Verbatim stdout:
     ```text
     AST_SELF_AUDIT=PASS nodes=3018 imports=['ast', 'sys'] bad=[] | STRIPS_CRAR_OK n=1..5 steps=1008 n6_len=2520 | LEMMA3_CFG_OK n=1..4 blocks=26 | ALL_CHECKS_PASSED
     ```
   - Independent AST check: `nodes=3018`, `imports=['ast', 'sys']`, `floats=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `uops=['Not']`.
   - Hygiene: `parse_target_md` clean (`status='candidate'`, `owner='scout-3'`, `updated='2026-12-26T21:22:52Z'`, `contested=False`); `TARGET.md` (`73` L, `raw_dd=4`, `raw_d=164`, `str_dd=4`, `str_d=164`, `has_scope=True`, `0` workflow leaks — only `AST_SELF_AUDIT=PASS` inside verbatim stdout); `PROOF.md` (`145` L, `raw_dd=26`, `raw_d=930`, `str_dd=26`, `str_d=930`, `has_scope=True`, `0` leaks); `0` true siblings; `0` `CONTESTED.md`; `0` `__pycache__`.
2. **Independent zero-shared-code clean-room checker (written & run in `/tmp`, deleted after run):**
   - Independently constructed $p_n$, verified exact $|V_n|, |A_n|$, positive preconditions, consistent postconditions, literal count $4n^2+24n+8$, determinism, well-formedness, and full forward simulation + **exhaustive CRAR query match at every position** for $n = 1, \dots, 6$ (`3528` total queries, incl. all `2520` steps of $n = 6$), plus bit-width bounds for $n = 1, \dots, 30$.
   - Independently verified Lemma 3's exact derivation-tree LCA pairs $(U_k, i_k, j_k)$, formula `(*)`, injectivity, and $\sum(|\gamma_U| - 1) \ge 2^n - 1$ across `20` adversarial CFGs ($n = 1, \dots, 5$, 4 classes each: flat grammar, deeply shared Ruler+cross-block SLP with $\varepsilon$-rules, pathological CFG with reachable non-generating dead branch + ambiguous reachable NT + $\varepsilon$/unit chains requiring 2-step useless-symbol pruning, and greedy Re-Pair compressed SLP).
   - Verbatim clean-room stdout:
     ```text
     CLEANROOM_JAIR3534_OK strips_crar_n=1..6 queries=3528 bitbounds_n=1..30 adv_cfgs=20
     ```

---

## 5. Summary of Required Fixes for Pass-2

1. **`PROOF.md:108, 130` & `TARGET.md:45`:** Fix Lemma 3 useless-symbol elimination to discard **non-generating** (unproductive) nonterminals and rules mentioning them *before* discarding unreachable nonterminals, and refer to remaining nonterminals as *useful* (generating and reachable).
2. **`verify.py:14–16, 67–78, 323–408` & `TARGET.md:57, 65`:** Implement actual verification of both a flat grammar and a genuinely shared Ruler-block / cross-block grammar (with derivation-tree LCA-pair injectivity and nonzero `trail`/`lead`), delete dead `is_odd`, and sync `TARGET.md:65` verbatim stdout.
3. **`PROOF.md:90, 98` (recommended polish):** Add the one-line $O(T \cdot S) = O(n^4) = O(\|\mathfrak{f}_n\|^2)$ single-tape DTM justification matching `PROOF.md:15`, and clarify the binary-search update rule in Step 1.

---

## 6. Pass-2 Blind Re-Audit Sign-Off

- **Auditor:** `audit-4` (strictly blind Pro Pass-2; `notes/` and `#5139` unread)
- **Date:** 2026-12-26
- **Pass-2 Verdict:** **`PASS`**
- **Files re-audited on disk:**
  - `targets/backstrom-jonsson-jair3534-macro-vs-crar/TARGET.md` (`73` lines, `updated: "2026-12-26T21:40:40Z"`)
  - `targets/backstrom-jonsson-jair3534-macro-vs-crar/PROOF.md` (`149` lines)
  - `targets/backstrom-jonsson-jair3534-macro-vs-crar/verify.py` (`613` lines)

### Verification of All Three Pass-1 Fix Items

1. **Lemma 3 two-step useless-symbol elimination — VERIFIED:**
   - `PROOF.md:108–112` explicitly applies two-step useless-symbol elimination: Step 1 discards all non-generating (unproductive) nonterminals $U$ with $L(U) = \emptyset$ and all rules mentioning them ($S$ survives since $L(\mu) = \{\omega_n\} \ne \emptyset$), and Step 2 discards all nonterminals unreachable from $S$ in the resulting grammar (neither step increases $\|\mu\|$ or changes $L(\mu)$). Every remaining *useful* nonterminal is both generating and reachable in a generating context $\alpha U \beta$, guaranteeing a unique $\mathrm{val}(U) \in A_n^*$ and ruling out dead reachable branches such as $S \to U Z_{\mathrm{dead}}$ with $L(Z_{\mathrm{dead}}) = \emptyset$.
   - `PROOF.md:134` (Remark) and `TARGET.md:45` are consistently updated to *useful (generating and reachable)* nonterminals.
2. **Upgraded `verify.py` & synced `TARGET.md` — VERIFIED:**
   - `verify.py:14–20` docstring matches code verbatim; dead function `is_odd` deleted (`HAS_IS_ODD: False`).
   - `verify.py:315–586` runs 2-step `prune_useless`, builds explicit derivation trees with exact leaf paths, checks exact LCA-pair $(U_k, i_k)$ injectivity, verifies $j_{\mathrm{found}} = j_k$, identity $(*)$, and $\sum_{|\gamma_U| \ge 1}(|\gamma_U| - 1) \ge 2^n - 1$ across `12` CFGs ($n = 1, \dots, 4$: flat grammar, shared Ruler-block + cross-block grammar with $\varepsilon$-rule `R_0 -> []` exercising nonzero `trail`, `lead`, and `mid_sum`, and pathological grammar with `DEAD = []`, ambiguous `AMB`, `WRAP`, and `UNREACH`).
   - `TARGET.md:8, 57, 65` synced exactly with updated timestamp, description, and verbatim stdout (`nodes=4540`).
3. **Lemma 2 binary-search update & single-tape DTM bound — VERIFIED:**
   - `PROOF.md:90` explicitly specifies the upper-midpoint binary-search update ($\mathrm{mid} = \lfloor (\mathrm{lo} + \mathrm{hi} + 1)/2 \rfloor$, $\mathrm{lo} \leftarrow \mathrm{mid}$ if $S_n(\mathrm{mid}) < i$ else $\mathrm{hi} \leftarrow \mathrm{mid} - 1$), matching `verify.py:234–238`.
   - `PROOF.md:98` explicitly derives the single-tape DTM simulation bound $O(T \cdot S) = O(n^4) \le f(\|\mathfrak{f}_n\|)$ for $f(m) = c\,m^2$, matching `PROOF.md:15`.

### Pass-2 Re-Run, AST, Hygiene & Clean-Room Results

- **`verify.py` command:** `.venv/bin/python -B -W error -u targets/backstrom-jonsson-jair3534-macro-vs-crar/verify.py` (exit `0`).
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=4540 imports=['ast', 'sys'] bad=[] | STRIPS_CRAR_OK n=1..5 steps=1008 n6_len=2520 | LEMMA3_CFG_OK n=1..4 grammars=12 blocks=26 nz_trail=26 nz_lead=16 nz_mid=6 eps=165 | ALL_CHECKS_PASSED
  ```
- **AST purity:** `nodes=4540`, `imports=['ast', 'sys']`, `floats=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `uops=['Not', 'USub']`.
- **Hygiene:** `parse_target_md` clean (`status='candidate'`, `owner='scout-3'`, `updated='2026-12-26T21:40:40Z'`, `contested=False`); `TARGET.md` (`73` L, `raw_dd=4`, `raw_d=174`, `str_dd=4`, `str_d=174`, `has_scope=True`, `0` workflow leaks — only `AST_SELF_AUDIT=PASS` in verbatim stdout); `PROOF.md` (`149` L, `raw_dd=26`, `raw_d=964`, `str_dd=26`, `str_d=964`, `has_scope=True`, `0` leaks); `0` `__pycache__` / `*.pyc`; `/tmp` clean.
- **Fresh Pass-2 clean-room check (written & run in `/tmp`, deleted after run):**
  - Verbatim stdout: `CLEANROOM_JAIR3534_P2_OK two_step_prune=True upper_mid_bsearch_n=1..14=True`
- **Non-blocking nits:** None.

