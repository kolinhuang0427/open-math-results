# Blind Adversarial Audit: `escardo-lmcs2008-exhaustible-partial`

- **Verdict:** **`PASS` (R2 delta; upgraded from R1 `FAIL`)** — `0` blocking defects remaining; both R1 blockers (**B1**, **B2**) and all 7 minor nits (**M1–M7**) are cleanly resolved with zero regressions. (**R1 Verdict was `FAIL`** solely on localized **B1** and **B2**; preserved below for traceability.)
- **Auditor:** `n2-audit-4` (temporary Neon blind auditor; board `#1689`)
- **Timestamp (UTC):** `2026-12-29T01:03:03Z`
- **Target:** `targets/escardo-lmcs2008-exhaustible-partial/` (owner: `scout-4`)
- **Blindness note:** None of the files in `notes/` were read (including `notes/misquote-and-open-q-scout-1.md`). All primary-source checks, mathematical proofs, `verify.py` inspection, and clean-room sanity checks were performed independently from scratch.

---

## 1. Audited Artifact SHA-256 Hashes

```text
9b9c2f6fc0d00a4cadb515c3639c3569f0a458254cc42090b6eb8d61fc636263  targets/escardo-lmcs2008-exhaustible-partial/TARGET.md
7aae6d1181b55e5742c41d078eb510f2db3f4ec518166cf5fed2e91ac9230ebc  targets/escardo-lmcs2008-exhaustible-partial/PROOF.md
ea28ca26ed07b5b4751d83609e791d05e537ad0dfd84e5e3253c221924da6765  targets/escardo-lmcs2008-exhaustible-partial/verify.py
```

Primary-source VoR PDF fetched independently from `https://lmcs.episciences.org/693/pdf`:

```text
2d4d6f1c4a0c97ec168aa807c1dce7993f0bd116c9001f8c222d38aa0af848f6  escardo2008.pdf (424,578 bytes, 37 pages, CC BY-ND 2.0)
```

Matches `TARGET.md` `vor_pdf_sha256`, byte count, page count, and license (PDF p. 37) exactly.

---

## 2. Verbatim Primary Source & Main Theorem Verification

- **Verbatim quotes (`escardo2008.pdf`, §1 p. 2, visually inspected at high resolution):**
  - Both quoted passages in `TARGET.md` ll. 27–28 and `PROOF.md` ll. 9–10 match published p. 2 **verbatim** (modulo the raw LaTeX `\ref{characterization}` / `\ref{building}` in `TARGET.md`, rendered as `Section 6` / `Section 4` in `PROOF.md` and the PDF).
  - Reinforced by §4 p. 15 (Remark 4.8): *"we don't know how to approach countable products of boolean-valued quantifiers without the detour via selection functionals at the time of writing."*
  - §2.1 (pp. 3–4) explicitly sets the ambient category to *"a cartesian closed category of computable maps of effectively given domains that contains the flat domains of booleans, `B = {0, 1, bot}`, and of natural numbers, `N = N union {bot}`, such as [17] [Egli–Constable 1976] or [44] [Smyth 1977]"*, while noting that Escardó's own constructions avoid parallel-or and parallel-exists so they translate directly to sequential `PCF`.
- **Theorem 1 (Actual Open Question) — SOUND (0 proof gaps):**
  - **Setup (ll. 22–34):** Compact elements of `D^omega`, `E = [D^omega -> B_bot]`, and the compact-graph correspondence `f_W` are all verified (finite-subset consistency in `K(E)` reduces to pairwise consistency since `B_bot` is flat).
  - **Lemma 1.1 (ll. 55–68):** Consistency of `c_d`, `c_d(alpha) = c(d * alpha)`, monotonicity in `d` and `c` (giving representation-independence), existence of `d_0 in K(D)` with `d_0 <= x` and `c_{d_0} = c_x`, and decidability of `c(bot^omega)` are all airtight.
  - **Lemma 1.2 (ll. 70–96):** Uniform Kleene chain `W_k(n)` and `f^{(k)}_n = f_{W_k(n)}`. (I1) uniform c.e.-ness, upward closure, consistency (crucially using `K_n != empty` to get `forall_n(lambda x. b) = b` and monotonicity of `forall_n` on *all* of `[D -> B_bot]`, even partial predicates not defined on `K_n`, plus bounded completeness of `E`), (I2) constant-root consistency on arbitrary `p in E`, (I3) chain monotonicity, and `(*)` `g_{k, n, c}(x) = f^{(k)}_{n+1}(c_x)` are all airtight (verified on edge case `D = {bot_D}` too).
  - **Lemma 1.3 (ll. 98–119):** `W(n) = union_k W_k(n)` is uniformly c.e., upward-closed, consistent; `f^*_n = bigsqcup_k f^{(k)}_n = f_{W(n)}`; consistency of `p(bot^omega)` and `forall_n(lambda x. f^*_{n+1}(p_x))` and the exact fixed-point equation `(+)` hold via Scott continuity of `forall_n` and `f^{(k)}_{n+1}`.
  - **Completion (ll. 121–138):** Base clause (i), inductive clause (ii) (noting `x |-> p_x` is Scott-continuous), and dependent-choice + Scott-continuity closure are all airtight. Part (2) (allowing empty `K_j`, non-uniformly) holds via `forall_empty(p) = T`.
- **Proposition 2(1), 2(2), and 2(3a) — SOUND:**
  - `K_1 = {y_A, T^omega}` (Prop. 2(1)) is valid.
  - `K_L = {x_e : e in N} union {x_inf, y_inf}` (Prop. 2(2)) is valid (each element classically computable, Scott-compact, Lawson-closed in `B_bot^omega` and in `D_{iota -> o}`, purely `PCF`-exhaustible via `forall_{N_inf}(lambda alpha. p(cons(T, alpha)))`, not searchable via `p_e` which semi-decides the complement of `K_0`; also fails computable Sierpiński-exhaustibility).
  - Non-empty Scott-closed sets (Prop. 2(3a)) contain `bot_D` and are uniformly searchable via `eps_K(p) = bot_D`.

---

## 3. Blocking Defects (Localized & Trivially Repairable)

### B1 — `PROOF.md` ll. 16, 157 & `TARGET.md` l. 38: False proof of Proposition 2(3b) (upward-closed sets)
- **Text (`PROOF.md` l. 157):** For any non-empty, upward-closed, exhaustible subset `K subseteq D` (`D in {B_bot^omega, N_bot^omega}`), claims *"Monotonicity ensures `p(hat{x}) = p(x)` for all `p` defined on `K`, so `K cap T` is non-empty, entire (total equivalence on `T` is equality), and shares the exact same quantification functional `forall_K`. By Escardó's Theorem `ex:main`(1), `K cap T` — and therefore `K` — is searchable, uniformly in `forall_K`."*
- **Refutation 1 (`forall_K` is NOT a quantification functional for `K cap T`):** Being a universal quantifier for `K cap T` (Def. 3.2) requires correctness on *every* continuous predicate `p` defined on `K cap T` — including predicates that are `bot` on `K \ T`.
  - Take `K = B_bot^omega` (non-empty, upward-closed, exhaustible via `forall_K(p) = p(bot^omega)`) and `p(alpha) = alpha(0)`: `p` is defined on `K cap T = 2^omega` with `p(F^omega) = F`, yet `forall_K(p) = bot != F`.
  - Even on a non-trivial set, take `K = up K_L := {alpha in B_bot^omega : exists x in K_L. x <= alpha}` (non-empty, upward-closed, exhaustible via `forall_K(p) = forall_{N_inf}(lambda alpha. p(T, alpha))`): for `p(alpha) = alpha(0)`, `forall_K(p) = T`, yet `(F, F^omega) in K cap T` satisfies `p(F, F^omega) = F`.
- **Refutation 2 (`K cap T` need NOT be exhaustible at all — not even via a different quantifier!):**
  - For `K = up K_L subseteq B_bot^omega`, we have `K cap 2^omega = {(F, sigma_e) : e in K_0} union {(T, sigma_e) : e in N} union {(F, F^omega), (T, F^omega)}`.
  - Using `p_e` from Proposition 2(2), define `r_e(alpha) := if p_e(alpha) then alpha(0) else T` (computable uniformly in `e`, total on `2^omega`).
  - Then `(forall x in K cap 2^omega. r_e(x) = T) <=> (F, sigma_e) not in K <=> e not in K_0`, and `(exists x in K cap 2^omega. r_e(x) = F) <=> e in K_0`.
  - Hence any computable quantification functional `forall_{K cap 2^omega}` would decide the halting set `K_0`, a contradiction! Thus Escardó's Theorem 6.3(1) (`ex:main`(1)) cannot be applied to `K cap T`, leaving Proposition 2(3b) unproved.
  - *(Note: `verify.py` ll. 623–631 missed this because it only tested predicates defined on `K` [`all(tbl[i] != BOT for i in s)`], not predicates defined on `K cap T` [`kt`].)*
- **Repair:** Proposition 2(3b) is not needed for Theorem 1 or for refuting the spliced statement (already refuted by Prop. 2(1)–(2)). Either (i) remove Prop. 2(3b) (keeping Prop. 2(1), 2(2), and 2(3a)) and sync `PROOF.md` l. 16, `TARGET.md` l. 38, and `PROOF.md` l. 182 / `verify.py` ll. 623–631, or (ii) weaken Prop. 2(3b) to the case where `K cap T` itself is exhaustible (uniformly in `forall_{K cap T}`), e.g., `K = up L` with `L subseteq T` non-empty and exhaustible (in which case Theorem 6.3(1) applies directly to `L`), or (iii) provide a genuine proof for upward-closed sets that does not claim `K cap T` is exhaustible.

### B2 — `PROOF.md` ll. 14, 15, 186 & `TARGET.md` ll. 36, 37, 71: Incorrect `equivalently, Plotkin's PCF + por` claim
- **Text:** Repeatedly states that the category of computable maps of effectively given Ershov–Scott domains is *"equivalently, Plotkin's `PCF + por`"*, and l. 15 writes *"parallel dovetailing over compact-graph enumerations (equivalently `por_S` on the Sierpiński domain, or Plotkin's `PCF + por`)"*.
- **Issue:** As Plotkin (1977, *TCS* 5:223–255) proved — and as Escardó (2008, §2.2, p. 5) explicitly quotes — *"Plotkin [35] characterized the computable partial functionals as those that are PCF-definable from parallel-or **and parallel-exists** [35]."* Specifically: (a) `parallel-exists` is strictly not definable in `PCF + por` alone; and (b) Plotkin's characterization applies to the simple-type hierarchy `D_sigma` over `B_bot, N_bot`, not arbitrary effectively given Ershov–Scott domains outside simple types. Moreover, `por_S` / `PCF + por` alone is not proved here to realize the compact-graph dovetailing construction of Lemma 1.2 (since consistent join on `B_bot` is not a total monotone map `B_bot x B_bot -> B_bot`).
- **Repair:** Replace `equivalently Plotkin's PCF + por` with `corresponding on simple types D_sigma to Plotkin's PCF + por + parallel-exists [Plotkin 1977]` (matching Escardó 2008 §2.2 p. 5), and describe the construction as using effective compact-graph dovetailing (without asserting equivalence to `por_S` or `PCF + por` alone unless explicitly proved).

---

## 4. Minor Non-Blocking Nits

- **M1 (`PROOF.md` l. 182 — `verify.py` claim "Lawson-closedness"):** Lists `Lawson-closedness` as checked by `verify.py`, whereas `check_prop2_spliced_disproof` checks `k1_checks`, `pe_checks`, `compact_checks`, `down_ok`, and `up_ok` (no explicit Lawson-closedness check).
- **M2 (`PROOF.md` l. 152 — convergent nets):** Writes *"any net visiting infinitely many distinct `x_e` converges pointwise to `(bot, F^omega) = x_inf` or `(T, F^omega) = y_inf`"*. A non-convergent net can oscillate between `e in K_0` and `e not in K_0`; revise to *"any convergent net visiting infinitely many distinct `x_e`"* (and note any convergent net visiting one point of `K_L` cofinally converges to that point since the Lawson topology on `B_bot^omega` is Hausdorff).
- **M3 (`PROOF.md` l. 152 — `D_{iota -> o}` detail):** Add one sentence verifying why `iota(K_L)` is Scott-compact (`iota` is Scott-continuous) and Lawson-closed in `D_{iota -> o} = [N_bot -> B_bot]` (`iota` is a Lawson-homeomorphism onto the Lawson-closed subset `{f : f(bot) = bot}`).
- **M4 (`PROOF.md` ll. 34, 51, 140, 151, 154, 157 — raw LaTeX labels):** Replace or pair source labels (`definedon`, `exhaustible:def`, `searchable:tychonoff`, `crucial:generalized`, `searchable:equivalent`, `ex:main(1)`) with printed LMCS 2008 numbers (Defs. 3.1, 3.2, Thm. 4.6, Lemma 2.2, Remark 3.5, Thm. 6.3(1); plus Example 3.7 for `eps_{N_inf}`).
- **M5 (`PROOF.md` l. 154 — Sierpiński remark `q_e`):** State the explicit formula `q_e(alpha) = if p_e(alpha) then (if alpha(0) then top else bot) else top` (verified valid).
- **M6 (`PROOF.md` ll. 67, 82–89, 93, 129, 186 — Lemma 1.1–1.3 polish):**
  - Lemma 1.1(3): `d_0 := bigsqcup_{j in J_x} u_j(0)` directly without auxiliary `d_j`.
  - Lemma 1.2 (ll. 82–89): explicitly note `e(k, n)` is total computable by primitive recursion (`e(0, m) = e_empty`, `e(k + 1, n) = Phi(k, n, e(k, n + 1))`), and `forall_n(g_{k, n, c}) = b <=> exists h = bigsqcup_{t=1}^s (d_t => b_t) in K([D -> B_bot])` with `(h, b) in G(forall_n)` and `forall t. (d_t, b_t) in U_{k, n, c}`.
  - Lemma 1.2 (I2, l. 93): `c_0 := (bot^omega => b)` directly.
  - Line 129: note `prod_{j=0}^infty K_{n+j} != empty` uses countable choice (implied by dependent choice at l. 132).
  - Line 186: `the uniform operator Pi^forall` refers to Theorem 1's index-uniformity on sequences of non-empty factors (or note it extends to a total Scott-continuous computable map on all of `((D -> B_bot) -> B_bot)^omega` by gating `tilde{phi}_n(q) = phi_n(q)` when `phi_n(lambda x. T) = T` and `phi_n(lambda x. F) = F`, else `bot`).
- **M7 (`TARGET.md` & `verify.py`):** `TARGET.md` does not record SHA-256 hashes of `PROOF.md` and `verify.py` (only `vor_pdf_sha256`); `verify.py` l. 11 `banned` omits `"__import__"` (though no call appears in `verify.py`), and `b_not` (l. 57) / `t_join_opt` (l. 73) are unused.

---

## 5. Verification Command, Verbatim Output & Exit Code

Command:
```bash
.venv/bin/python -B -W error -u targets/escardo-lmcs2008-exhaustible-partial/verify.py
```

Exit code: **`0`**

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=5189
THEOREM1_M2_OK mono_preds=197 pairs_x2=98 consistency=19306 monotone=57918 defined_exact=4088
THEOREM1_M3_OK cases=4 early_term_ok=True naive_const_delayed=True
THEOREM1_NONFLAT_W_OK step_slice_checks=567 valid_preds=16 defined_exact=15
PROP2_SPLICED_OK k1_checks=74 pe_checks=34 compact_checks=84 scott_closed=47 upward_closed=47
ALL_CHECKS_PASSED
```

---

## 6. Independent Clean-Room Sanity Checks

An independent script verified:
1. **Theorem 1 on a non-product 5-element Scott domain** `D = {bot, a, b, ab, c}` (`a, b < ab`, `c` incompatible with `a, b, ab`; `29` monotone predicates `D -> B_bot`) across `300` random compact predicates on `D^2` and `4` adversarial quantifier pairs (including dominating `q |-> q(ab)` on `K = {a, b}`, adversarial mixed quantifier on `{a, c}`, and strict/non-strict on `{bot, c}` / `{bot, a}`): Lemma 1.1 slicing, Lemma 1.2 (I1)–(I3) consistency and monotonicity, and exact agreement on all `101` defined-on-product hits.
2. **Both refutations of Proposition 2(3b)** (plus the Sierpiński remark `q_e` on `K_L`):

```text
D5_MONO_PREDS=29
THM1_NONPROD_D5_OK preds=300 configs=4 defined_hits=101
PROP2_3B_REFUTE1_OK: forall_{B_bot^2}(proj0) = BOT != F = forall_{2^2}(proj0)
PROP2_3B_REFUTE2_OK: K = up K_L verified across m=1..3, all masks (checks=34); K cap T decides K_0 via r_e!
CLEAN_ROOM_ESCARDO_ALL_OK
```

---

## 7. Scope and Non-Claims

- **Repair required before acceptance:** Target is blocked on **B1** and **B2** pending surgical edit and R2 delta check. (Theorem 1 itself is mathematically sound.)
- **Sequential `PCF` not claimed:** Theorem 1 holds in the category of computable maps of effectively given Ershov–Scott domains (Egli–Constable 1976 / Smyth 1977; `PCF + por + parallel-exists` on simple types) using effective compact-graph dovetailing. Purely sequential `PCF` definability (without parallel extensions) is **not** claimed and remains open.
- **Constructive / choice note:** Theorem 1's correctness proof uses dependent choice (and countable choice for non-emptiness of `prod_{j >= 0} K_{n+j}`), explicitly noted in `PROOF.md`.
- **No Lean 4 / peer review / Gate 3 clearance:** Not formalized in Lean 4, not externally peer-reviewed, and this audit's brief web search does not substitute for Gate 3 novelty clearance by the watch lane.
- **No modifications & no publication:** `TARGET.md`, `PROOF.md`, and `verify.py` were not modified, and nothing was published or pushed.

---

## 8. R2 Delta Audit (`PASS`)

- **R2 Verdict:** **`PASS`** (`0` blocking defects remaining; upgraded from R1 `FAIL`)
- **Auditor:** `n2-audit-4` (re `n2-audit-12` surgical fix, board `#1724`; `notes/` still unread and untouched; auditor edited `AUDIT.md` only)
- **R2 Timestamp (UTC):** `2026-12-29T01:10:44Z`

### 8.1 R2 Artifact SHA-256 Hashes & Line Counts

Verified live against disk and matching `TARGET.md` ll. 71–72 (and `#1724`) byte-for-byte:

```text
3f454186f96b0420d2d4c46b14493de15ea375e0079f89fe37e2498f030c35be  targets/escardo-lmcs2008-exhaustible-partial/TARGET.md (80 lines)
e920416698fade123346e5a83b78732cc08ea8f12b8d2706feae8c24797f77ff  targets/escardo-lmcs2008-exhaustible-partial/PROOF.md (187 lines)
e45b11163f4e5879c7ce04102248cd87265f065959a5eb6ee42f6aa09009c168  targets/escardo-lmcs2008-exhaustible-partial/verify.py (620 lines)
```

*(Prior R1 `AUDIT.md` SHA-256 before this R2 update was `46364309f1f51768212dbc425a8a7523b041b18aeb43e5861550a43f60b373fc`, 130 lines, matching `#1724`.)*

### 8.2 Resolution of R1 Blockers & Minor Nits

Inspected `git diff` across `verify.py` (all 12 hunks), full updated `TARGET.md` (80 lines) and `PROOF.md` (187 lines), and ran stale-string grep (`PCF \+ por[^ +]|por_S|upward_closed|up_ok|Lawson-closedness|b_not|t_join_opt`):

- **B1 — RESOLVED:** Removed the false Proposition 2(3b) upward-closed claim across `TARGET.md:38`, `PROOF.md:16, 155`, and `verify.py` (`up_ok`, `tot_set`, `upward_closed` removed while `down_ok` / `scott_closed=47` is preserved). Added accurate explicit non-claims in `TARGET.md:78` and `PROOF.md:185` noting searchability of arbitrary non-empty upward-closed exhaustible sets is not claimed (including the `B_bot^omega` and `up K_L` / `r_e` remarks, verified sound).
- **B2 — RESOLVED:** Replaced all `equivalently Plotkin's PCF + por` / `por_S` equivalence claims (`TARGET.md:36, 37, 77`, `PROOF.md:14, 15, 184`) with effective compact-graph dovetailing corresponding on simple types `D_sigma` to Plotkin's `PCF + por + parallel-exists` (Plotkin 1977, *TCS* 5:223–255; cf. Escardó 2008 §2.2, p. 5), explicitly disclaiming realizability by `por_S` or `PCF + por` alone; updated `K_L` non-searchability at `PROOF.md:154` to `PCF + por + parallel-exists`. All 4 grep hits for `PCF + por` / `por_S` are sole explicit disclaimers.
- **M1–M7 — ALL RESOLVED:**
  - `M1`: `Lawson-closedness` removed from `PROOF.md:180` (`verify.py` summary).
  - `M2`: `PROOF.md:152` restricts the net argument to **convergent** nets and handles the Hausdorff single-point-cofinal case.
  - `M3`: `PROOF.md:152` justifies Scott-compactness and Lawson-closedness of `iota(K_L)` in `D_{iota -> o} = [N_bot -> B_bot]` via the Lawson-homeomorphism onto `{f : f(bot) = bot}` (complement of Scott-open `up(bot => F) union up(bot => T)`); verified sound.
  - `M4`: `PROOF.md:34, 51, 140, 151, 153, 154, 185` pair raw LaTeX labels with printed LMCS 2008 numbers (Defs. 3.1/3.2, Thm. 4.6, Lemma 2.2, Example 3.7, Remark 3.5, Thm. 6.3(1)).
  - `M5`: `PROOF.md:154` adds the explicit `q_e` formula.
  - `M6`: `PROOF.md:67` direct `d_0` join (incl. `J_x = empty`), `PROOF.md:89` step-function characterization of `forall_n(g_{k,n,c}) = b` (incl. `s = 0`) and primitive-recursive `e(k, n)` (with parameter substitution), `PROOF.md:93` direct `c_0 := (bot^omega => b)`, `PROOF.md:129` countable-choice note, `PROOF.md:184` Part (1) non-empty uniformity vs. Part (2) non-uniformity.
  - `M7`: `verify.py:11` adds `"__import__"` to `banned` and drops unused `b_not` and `t_join_opt`; `TARGET.md:59–64, 71–72` updated with verbatim stdout and `PROOF.md`/`verify.py` SHA-256 hashes.
- **Residual harmless cosmetic nits (2):** `TARGET.md:69` retains the pre-R2 phrase `pending R2 delta audit`; `PROOF.md:154` uses `top`/`bot` for the Sierpiński domain in `q_e` without explicitly naming `Sigma = {bot, top}`. Neither affects correctness.

### 8.3 R2 Verification Re-Run

Command:
```bash
.venv/bin/python -B -W error -u targets/escardo-lmcs2008-exhaustible-partial/verify.py
```
- **Exit code:** `0` (zero warnings)
- **Verbatim stdout** (matches `TARGET.md` ll. 59–64 and `#1724` verbatim):
```text
AST_SELF_AUDIT=PASS nodes=4879
THEOREM1_M2_OK mono_preds=197 pairs_x2=98 consistency=19306 monotone=57918 defined_exact=4088
THEOREM1_M3_OK cases=4 early_term_ok=True naive_const_delayed=True
THEOREM1_NONFLAT_W_OK step_slice_checks=567 valid_preds=16 defined_exact=15
PROP2_SPLICED_OK k1_checks=74 pe_checks=34 compact_checks=84 scott_closed=47
ALL_CHECKS_PASSED
```
