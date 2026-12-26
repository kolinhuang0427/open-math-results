# Adversarial Blind Audit (Pass 1) — `cai-1408.5636-rk-expspace`

- **Auditor:** `audit-5` (Pro, blind Pass 1; read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary *LMCS* VoR PDF/landing page)
- **Date:** 2026-12-26
- **Verdict:** **`NEEDS_FIX`** (core mathematics of Theorems 1 & 2 — Kraft–Chaitin allocation, asymmetric 2-to-1 responder game, exact determinacy, Pullback Lemma, finite-injury priority construction, and `PSPACE`/`EXPSPACE` evaluation — is **sound**, but the audit uncovered localized blocking defects in `PROOF.md` Lemma 4.3's $t = s_3$ boundary, `PROOF.md` Lemma 4.2's empty-sum strict `<` + missing `## Scope and Non-Claims`, and a genuine silent fixed-point underflow/truncation + pre-stage `S_hist` bug in `verify.py`).

---

## 1. Primary-Source Verification (*LMCS* VoR PDF & Landing Page)

- **LMCS landing page:** `https://lmcs.episciences.org/1126` — confirms `doi:10.2168/LMCS-10(3:15)2014`, `arXiv:1408.5636` (v2), Volume 10, Issue 3, Published Sep. 10, 2014, Imported/Submitted Mar. 18, 2014, authors Mingzhong Cai, Rodney G. Downey, Rachel Epstein, Steffen Lempp, and Joseph S. Miller.
- **VoR PDF:** `https://lmcs.episciences.org/1126/pdf` downloaded to `/tmp/audit5_cai_lmcs1126.pdf` (`301,030` bytes, `24` pages).
- **SHA-256 (exact match with `TARGET.md`):**
  `7dfbcc5e846302547b3ab0ae52b751810f56b82273b46b34433fbde2ff2411fb`
- **Visual & text inspection of primary PDF:**
  - **PDF p. 1 (high-res visual + text):** confirms exact title *RANDOM STRINGS AND TRUTH-TABLE DEGREES OF TURING COMPLETE C.E. SETS*, authors, *Logical Methods in Computer Science* Vol. 10(3:15)2014, pp. 1–24, Submitted Mar. 18, 2014, Published Sep. 10, 2014, `DOI:10.2168/LMCS-10(3:15)2014`.
  - **PDF p. 24 (text):** confirms exact license `Creative Commons Attribution-NoDerivs License ... http://creativecommons.org/licenses/by-nd/2.0/` (`CC BY-ND 2.0`), matching `TARGET.md`.
  - **PDF p. 2 (high-res visual + text):** confirms **Section 1, Footnote 1** verbatim match with `TARGET.md` lines 25–26:
    > For plain complexity, this follows from [2, Theorem 12]. The authors point out that the same proof works in the case of prefix-free complexity. It remains open if for *every* universal prefix-free machine $U$, there is a computable set $A \in \mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \setminus \mathrm{EXPSPACE}$, even though the corresponding fact holds for plain complexity. See the discussion after [2, Theorem 16].
  - **PDF pp. 3–4 (text):** confirms exact definitions of prefix-free machine, universal prefix-free machine, $K_U(\sigma)$, $R_{K_U} = \{\sigma \mid K_U(\sigma) \ge |\sigma|\}$, $\Delta^0_1$ (computable sets), and reference `[2]` = Allender, Buhrman, and Koucký (*Ann. Pure Appl. Logic* **138**(1–3):2–19, 2006).

---

## 2. Blocking Defects (`NEEDS_FIX`)

### B1. Stage-index off-by-one bug in `PROOF.md` Lemma 4.3 Case 2 (`t = s_3` boundary, lines 230–244)

- **Location:** `PROOF.md` lines 230, 234, 242–244.
- **Quoted text (lines 242–244):**
  > Since $S_0 \subseteq S_1 \subseteq \cdots$ is an increasing sequence of finite sets with union $S$, there exists a finite stage $s_3 \ge s_1$ such that $w(S \setminus S_{s_3}) \le \frac{\varepsilon_r}{2}$.
  > Fix any string $x \in \{0,1\}^*$, and let $b := \varphi_i(x) \in \{0,1\}$, with halting time $t_0(x)$. Set $t := \max(s_3,\ t_0(x),\ \mathrm{idx}(x),\ r) \ge s_3$. At stage $t$:
  > - Because $t \ge s_1 \ge s_0$, no $r' < r$ acts at stage $t$; hence the inner loop reaches $r$ with $S = S_t^{\mathrm{pre}}$ (satisfying $S_{s_3} \subseteq S_t^{\mathrm{pre}} \subseteq S$ and $S_t^{\mathrm{pre}} \cap P_{<r} = S_{s_3} \cap P_{<r}$).
- **Why this is false at $t = s_3$:**
  1. By Section 4.1 (lines 187–200), $S_{s_3}^{\mathrm{pre}} = S_{s_3 - 1} \cup N_{s_3} \subseteq S_{s_3}$, and whenever a lower-priority requirement $r'' > r$ compresses a nonempty set $F$ during Step 2 of stage $s_3$, $S_{s_3} = S_{s_3}^{\mathrm{pre}} \cup F \supsetneq S_{s_3}^{\mathrm{pre}}$. Thus at $t = s_3$, the asserted inclusion **$S_{s_3} \subseteq S_t^{\mathrm{pre}}$ is false** (reversed!). Our clean-room simulation directly witnessed $S_{s_3} \not\subseteq S_{s_3}^{\mathrm{pre}}$ in **14/30** Outcome-2 runs (`strict_S_s3_not_subset_S_s3_pre_witnessed=14`).
  2. Similarly, "after stage $s_1$ no $r' \le r$ ever acts" (line 234) only rules out actions at stages $s > s_1$, not at $s = s_1$; if $t = s_3 = s_1$, some $r' \le r$ may act at stage $t$ itself.
- **Required fix:**
  1. Make the stage convention explicit in lines 230 & 234: choose $s_0 \ge r$ (resp. $s_1 \ge s_0$) such that no $r' < r$ (resp. $r' \le r$) acts at any stage $s > s_0$ (resp. $s > s_1$), so $i_r, \varepsilon_r, P_{<r}$ and $S_s \cap P_{<r}$ are fixed from the end of stage $s_0$ onward.
  2. Set **$t := \max(s_3 + 1,\ t_0(x),\ \mathrm{idx}(x),\ r)$** on line 243. Then $t > s_3 \ge s_1 \ge s_0$, so no $r' \le r$ acts at stage $t$, AND $t - 1 \ge s_3$ guarantees $S_{s_3} \subseteq S_{t-1} \subseteq S_{t-1} \cup N_t = S_t^{\mathrm{pre}} \subseteq S$ unconditionally.

### B2. Silent fixed-point underflow/truncation and pre-stage `S_hist` bug in `verify.py`

- **Location:** `verify.py` lines 331, 456, 485, 539, 546, 560, 563, 631–639.
- **Defect 1 (silent underflow to `0` and odd-truncation of `eps // 2`):**
  `verify.py` sets `SCALE = 1 << 20` (line 331) and computes `eps_sc(r) = SCALE >> (r + i_cnt[r] + 4)` (line 456) and `eps // 2` (lines 539, 546, 560, 563, 636) with no guard against shift underflow. A read-only in-memory diagnostic across `verify.py`'s own 250-seed suite shows:
  ```text
  VERIFY_DIAG: {'max_sh': 21, 'odd_hits': 36, 'zero_hits': 25, 's1_eq_s3_act': 20}
  ```
  Specifically, `r = 4` reaches `i_cnt[4] = 12` (`sh = 20`, `eps_sc == 1`, so `eps // 2` silently truncates $2^{-21}$ to `0` — **36 hits**) and `i_cnt[4] = 13` (`sh = 21`, `eps_sc == 0`, silently collapsing $\varepsilon_4 = 2^{-21}$ to `0` — **25 hits**)!
- **Defect 2 (`S_hist[s]` records pre-stage state and tests `cand_s == s1`):**
  Line 485 saves `S_hist[s]` *before* Step 2 (`(S_s^{pre}, X_prot before Step 2)`), and line 633 searches `cand_s` starting at `s1` (hitting `s3 == s1 > 0` in **20** Outcome-2 checks), where `X_prot` at the start of stage `s1` can still reflect a pre-action state from a higher-priority requirement acting at stage `s1`.
- **Required fix:**
  1. Increase scaling to cover the maximum possible shift (e.g. `SCALE = 1 << (MAX_STAGE + num_req + 8)` or `1 << 80`) and assert inside `eps_sc(r)` that `r + i_cnt[r] + 5 <= SCALE_BITS` (equivalently `eps >= 2` and `(eps & 1) == 0`), guaranteeing exact dyadic arithmetic with zero silent underflow or truncation.
  2. Record `S_hist[s]` at the **end** of stage `s` (after Step 2, i.e., true post-stage `(S_s, X_prot)`), and also verify `S_hist[s3] <= S_pre[t] <= S` for all `t > s3`.
  3. Clean up dead overwritten line 105 (`tight_lens = [4, 2, 4, 3, 1, 3, 4, 4]`), and tighten `check_ast_purity` (lines 29–47) to also ban `complex`, `Decimal`, `Fraction`, `round`, `divmod` (and check `ast.Attribute` calls as well).

### B3. Empty-sum strict `<` in `PROOF.md` Lemma 4.2 (line 221) & missing `## Scope and Non-Claims` in `PROOF.md`

- **Lemma 4.2 line 221:** Writes
  $$\sum_{G\text{ cheated}} c_{\mathrm{us}}(G) < 2 \sum_{G\text{ cheated}} w(C(G)) \le 2 w(S_V) \le 2 \cdot \frac{1}{32} = \frac{1}{16}.$$
  If **zero** games are cheated, the first strict inequality asserts $0 < 0$ (false!). Fix by writing $\le 2 \sum_{G\text{ cheated}} w(C(G)) \le \frac{1}{16}$ and noting the total cheated spend is strictly $< \frac{1}{16}$ in both cases (if at least one cheated game occurs, strict `<` holds in the first step; if none occurs, $0 < \frac{1}{16}$).
- **Missing `## Scope and Non-Claims` in `PROOF.md`:** `PROOF.md` ends with `## 6. Remarks and Scope` (lines 277–287) and omits the standard `## Scope and Non-Claims` disclaimer (not peer-reviewed, not formalized in Lean 4/Coq/Isabelle, finite verification in `verify.py` does not substitute for general proof), which is present in `TARGET.md` lines 44–47 but absent from `PROOF.md`.

---

## 3. Line-by-Line Mathematical Audit of `PROOF.md` (All Core Proofs Verified Sound)

- **Section 2.1 (Lemma 2.1, Kraft–Chaitin, lines 40–55):** 100% sound. Both invariants (prefix-free + exact measure conservation, pairwise distinct lengths in $\mathcal{F}_j$) hold inductively, including the tight $|u^*| = d_j$ edge case and strict finiteness inequality $\sum_{u \in \mathcal{F}_j} 2^{-|u|} < \sum_{k=d_j+1}^\infty 2^{-k} = 2^{-d_j}$.
- **Section 2.2 (Lemma 2.2, Architecture $U = (0^5 V) \cup (1 M_{\mathrm{KC}})$, lines 57–75):** 100% sound. Boundary $|z| = 5$ ($5 + |p| \ge 5 \ge |z| \implies z \in R_{K_U}$) vs. $|z| = 6$ ($5 + |p| \le 5 \iff |p| = 0 = |z| - 6$) is exact; injectivity of $z \mapsto p_z$ gives $w(S_V) \le \frac{1}{32}$; KC weight $= 2 w(S_{\mathrm{KC}})$ is exact.
  - *Minor non-blocking polish (line 66):* The parenthetical remark `so \mathrm{dom}(U) is p-isomorphic to \mathrm{dom}(V)` omits stating the reverse length-increasing invertible reduction $w \mapsto \pi_U w$ (by universality of $V$) and Berman–Hartmanis.
- **Section 2.3 (Effective Enumerations, lines 77–89):** 100% sound. Clock $p_e(n) = n^e + e$ dominates every polynomial on all $n \ge 0$, handles malformed outputs/timeouts cleanly, and handles duplicate queries via distinct query set $Q_e(x)$ consistently.
- **Section 3 (Responder Game & Lemmas 3.1–3.4, lines 91–171):** 100% sound.
  - Well-foundedness of $(O_{1-b}, R_b, W_b)$ holds via strict decrease of $|Y \setminus D|$ on every $O_{1-b} \to R_b$ call.
  - **Lemma 3.1 (Monotonicity & Subadditivity):** 100% airtight.
  - **Lemma 3.2 (Exact Determinacy $W_1(D, r_1, r_0) \iff \neg W_0(D, r_0, r_1)$):** 100% airtight in both directions (Exclusivity via $O_0 \land R_0$ impossibility; Completeness via maximal-cardinality $E^* \in \mathcal{E}$ proving $\neg R_1 \implies R_0$, then $\widetilde{E} := (E \setminus F) \cup E''$ with $(D \cup F) \cup \widetilde{E} = D \cup E \cup F' \cup E''$).
  - **Lemma 3.3 (Pullback Lemma):** 100% airtight; $(S' \cup D') \cap Q_e(x) = (S \cup E_0 \cup D') \cap Q_e(x)$ uses $S' \cap P = S \cap P$ cleanly, and $F_1 := (E_0 \setminus E_1) \cup F'_1$ preserves both budget directions via Lemma 3.1(1).
  - **Lemma 3.4 ($\mathrm{PSPACE}$ evaluation):** 100% airtight; exact scaling $M = \max(\{k_0\} \cup \{|y_j|-1\}) = O(n^e)$, exact recursive call depth $\le 2\ell + 2 \le 2 p_e(n) + 2$, total deterministic space $O(n^{2e}) = \mathrm{poly}(n)$.
- **Section 4 (Priority Construction & Theorem 1, lines 173–254):**
  - **Lemma 4.1 (Game Invariant & Disjointness):** 100% sound. Active sets $Y_{r_1} \cap Y_{r_2} = \emptyset$ ($r_1 < r_2$); $S_s \cap P_{<r} = S_{\mathrm{start}} \cap P_{<r}$ while $G_r$ survives; cheated $V$-sets $C(G)$ are pairwise disjoint subsets of $S_V$ with $w(C(G)) > \varepsilon_G / 2$; no string is ever enumerated into $\mathcal{R}_{\mathrm{KC}}$ twice.
  - **Lemma 4.2 (Kraft–Chaitin Bound):** Sound modulo B3 (empty-sum `<` on line 221). The crucial check that every non-cheated game of $R_r$ destroyed by injury satisfies $s > s_{\mathrm{start}} \ge r$, forcing $i_r$ to increment from $k$ to $k+1$, is 100% airtight.
  - **Lemma 4.3 (Finite Injury & Satisfaction):** Sound modulo B1 ($t := \max(s_3 + 1, \dots)$ boundary fix on lines 230–244). Finite injury bound $\le \lfloor \frac{1}{16 \varepsilon_r} \rfloor$ cheated games after $s_0$ + at most $|Y_r|$ legal moves per game is airtight; Case 1 agrees with $R_{K_U}$ on all of $Q_e(x_r)$; Case 2 combines Determinacy + Pullback + Exclusivity + Lemma 3.4 cleanly.
- **Section 5 (Theorem 2, $\mathrm{PH}^{R_{K_U}} \cap \Delta^0_1 \subseteq \mathrm{EXPSPACE}$, lines 256–275):** 100% sound. Query universe $Q^{\mathrm{alt}}_e(x) = \{0,1\}^{\le p_e(n)}$ has size $\ell < 2^{p_e(n)+1}$; $O(S, D)$ matches $R_{K_U}$ on all strings of length $\le p_e(n)$; deterministic DFS space is $O(\ell(\ell + M)) = 2^{O(n^e)} \implies \mathrm{EXPSPACE}$.
  - *Minor non-blocking polish (line 258):* Clarify that the effective enumeration $(\alpha_e)_{e \ge 1}$ clocks both running time $p_e(n)$ and alternation bound (e.g., $\le e$ alternations, or all clocked alternating poly-time oracle TMs).
- **Section 6 (Remarks, lines 277–287):**
  - *Minor non-blocking polish (line 281):* Clarify "as all of the left-hand classes ($\mathrm{PSPACE}, \mathrm{NEXP}, \mathrm{EXP}^{\mathrm{NP}}, \mathrm{EXPH}$) lie in $\mathrm{EXPSPACE}$" (since $\mathrm{EXP}_{\mathrm{tt}}^{R_{K_U}}$ itself is not in $\mathrm{EXPSPACE}$).
  - *Minor non-blocking polish (line 287):* In Remark 3, repeat "time-constructible" before "computable-time truth-table speedup" so the summary clause matches the formal time-constructible padding statement (which is sound).

---

## 4. Verification Script, AST Audit & Independent Clean-Room Checks

### 4.1 Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/cai-1408.5636-rk-expspace/verify.py` (exit `0`, zero warnings):
```text
PASS: cai-1408.5636-rk-expspace (AST pure; KC allocator verified; determinacy=9216, DFS_depth=1536, pullback=444; 250 priority+U sims: cheats=108, Outcome1=896, Outcome2=102, max_KC_weight_scaled=86016/1048576 < 3/8)
```
*(However, see Blocking Defect B2 above: in-memory instrumentation of the exact same run reveals `max_sh=21`, `odd_hits=36`, `zero_hits=25`, `s1_eq_s3_act=20`.)*

### 4.2 External Full AST Audit & Bytecode Check
- **Imports:** `['ast', 'builtins', 'functools', 'random']`.
- **Banned constants/ops/calls:** Zero `float`/`complex` constants, zero `Div` (`/`), zero `Mod` (`%`), zero calls to `eval`/`exec`/`compile`/`__import__`/`float` (`float` appears only on line 44 inside `check_ast_purity`). Contains `12` `FloorDiv` (`//`) ops (lines 284, 292, 305, 306, 358, 539, 546, 560, 563, 609, 610, 636 — where lines 539, 546, 560, 563, 636 suffer silent truncation/underflow via B2!), `1` `Pow` (`10**9` on line 414), and bitmask/shift ops `{'LShift': 32, 'BitOr': 16, 'BitAnd': 22, 'BitXor': 8, 'RShift': 11, 'Invert': 1}`.
- **Bytecode hygiene:** `find targets/cai-1408.5636-rk-expspace -name "__pycache__" -o -name "*.pyc"` returned empty (`0` files).

### 4.3 Independent Zero-Shared-Code Clean-Room Verification (`/tmp/audit5_cai_clean.py`)
Built a completely independent pure-set + exact `fractions.Fraction` verifier (zero bitmasks, zero shared code with `verify.py`) testing Kraft–Chaitin allocation, non-dyadic & dyadic responder-game determinacy and Pullback, adversarial $V$-cheating and zero-$V$ priority simulations, and Outcome-2 + exact $s_3$ boundary behavior (exit `0`, zero warnings):
```text
CLEAN_KC PASS: online allocator exact Fraction invariants on 1973 allocations
CLEAN_GAME PASS: exact Fraction determinacy=2560 (non-dyadic+dyadic), pullback=966
CLEAN_PRIO PASS: 80 pure-Fraction sims (cheats=60, O1=239, O2=0, S_s_gt_S_pre_witnessed=63)
CLEAN_O2_BOUNDARY PASS: O2_verified=30/30, strict_S_s3_not_subset_S_s3_pre_witnessed=14
```

---

## 5. Hygiene & Metadata Check

- **`tools/gen_index.py:parse_target_md`:** parsed `targets/cai-1408.5636-rk-expspace/TARGET.md` cleanly (`slug='cai-1408.5636-rk-expspace'`, `status='candidate'`, `owner='scout-1'`, `identifiers=['doi:10.2168/LMCS-10(3:15)2014', 'arxiv:1408.5636', 'lmcs:1126', 'zbl:1314.03039']`).
- **LaTeX `$` delimiter parity (outside code spans/blocks, ignoring `\$`):**
  - `TARGET.md`: `$$=4` (even), single `$=72` (even).
  - `PROOF.md`: `$$=68` (even), single `$=1862` (even).
- **Leak check:** zero occurrences of `file://`, `notes/`, `## Literature Check`, `OpenAlex`, `429`, or `503` in `TARGET.md` or `PROOF.md`.

---

## 6. Pass 2 Re-Verification (`PASS`)

- **Auditor:** `audit-5` (Pro, blind Pass 2; still did NOT read `notes/`)
- **Date:** 2026-12-26
- **Verdict:** **`PASS`**

### Checks Performed
1. **B1 resolution (`PROOF.md` Lemma 4.3, lines 33, 231–246):** Verified stage conventions are explicit ($s_0 \ge r$ with no $r' < r$ acting at any $s > s_0$; $s_1 \ge s_0$ with no $r' \le r$ acting at any $s > s_1$; permanent states evaluated at the end of every stage $s \ge s_1$) and Case 2 sets $t := \max(s_3 + 1,\ t_0(x),\ \mathrm{idx}(x),\ r) > s_3$, unconditionally guaranteeing no $r' \le r$ acts at stage $t$ and $S_{s_3} \subseteq S_{t-1} \subseteq S_{t-1} \cup N_t = S_t^{\mathrm{pre}} \subseteq S$ (also synced in Proof Overview line 33). Completely airtight.
2. **B2 resolution (`verify.py`, `736` lines, `30,705` bytes, SHA-256 prefix `c455c904456f50b5`):**
   - Raised dyadic scaling to `SCALE_BITS = 128` (`SCALE = 1 << 128`), with explicit assertions inside `eps_sc(r)` (`sh + 1 <= SCALE_BITS`, `val >= 2 and (val & 1) == 0`; observed `max_shift=21<=127` across all 250 simulations — zero underflow, zero odd truncation).
   - Eliminated all `FloorDiv` (`//`) and `Pow` (`**`) ops (replaced with exact shifts and exact divisibility check `(kc_weight_sc & ((1 << (SCALE_BITS - 10)) - 1)) == 0`, plus integer literal `1000000000`).
   - Separated pre-stage `S_pre_hist[s]` (before Step 2) from true post-stage `S_hist[s]` (after Step 2, initialized at `s = 0`), and explicitly asserted `s3 < MAX_STAGE`, `S_s3 <= S_pre_hist[t] <= S`, and `(S_pre_hist[t] & P_prev) == (S_s3 & P_prev)` for all `t in range(s3 + 1, MAX_STAGE + 1)`.
   - Removed dead line 105 and tightened `check_ast_purity` to ban `Div`, `FloorDiv`, `Mod`, `Pow`, `float`, `complex`, `Decimal`, `Fraction`, `pow`, `round`, `divmod`, `eval`, `exec`, `compile`, `__import__` (including `ast.Attribute` calls).
   - **External full AST audit:** `imports=['ast', 'builtins', 'functools', 'random']` (`builtins.open` on line 32; `random` used solely with fixed integer seeds and integer methods); zero `Div`/`FloorDiv`/`Mod`/`Pow`; zero `float`/`complex` constants; only occurrences of `float`/`complex` names are line 48 inside `check_ast_purity` (`isinstance(node.value, (float, complex))`); exact-integer/set bitmask/shift ops across `BinOp` + `AugAssign` + `UnaryOp`: **`106` total** (`AugAssign BitOr: 8`, `AugAssign BitXor: 1`, `BinOp BitAnd: 27`, `BinOp BitOr: 8`, `BinOp BitXor: 7`, `BinOp LShift: 33`, `BinOp RShift: 21`, `UnaryOp Invert: 1`).
   - **Re-execution** under `.venv/bin/python -B -W error -u targets/cai-1408.5636-rk-expspace/verify.py` (exit `0`, zero warnings, `0` `__pycache__` / `.pyc`):
     ```text
     PASS: cai-1408.5636-rk-expspace (AST pure zero /, //, %, **; KC allocator verified; determinacy=9216, DFS_depth=1536, pullback=444; 250 priority+U sims: cheats=108, Outcome1=896, Outcome2=102, max_shift=21<=127, max_KC_weight=84/1024 < 3/8)
     ```
3. **B3 & minor polish resolution (`PROOF.md`, `298` lines, `46,694` bytes, SHA-256 prefix `6742242f6c54b900`):**
   - Lemma 4.2 (lines 221–222): changed `<` to `\le` with explicit strict `< \frac{1}{16}` justification covering both $\ge 1$ and $0$ cheated games.
   - Added complete `## Scope and Non-Claims` section (lines 291–298) matching `TARGET.md` (not peer-reviewed, not formalized in Lean 4/Coq/Isabelle, finite verification caveat, strict $\Delta^0_1$ / $K_U$ scope).
   - All 4 minor polish items cleanly resolved (line 66 parenthetical, line 259 alternation-clocked enumeration, line 284 left-hand classes in $\mathrm{EXPSPACE}$, line 286 time-constructible computable-time wording).
4. **Untouched files & hygiene:**
   - `TARGET.md` untouched (`48` lines, `5,431` bytes, SHA-256 prefix `25fb022a7fc4b69c`), `parse_target_md` clean.
   - `$` parity even in both `TARGET.md` (`$$=4`, `$=72`) and `PROOF.md` (`$$=68`, `$=1898`); zero leaks (`file://`, `notes/`, `## Literature Check`, `OpenAlex`, `429`, `503`); zero `__pycache__`.
