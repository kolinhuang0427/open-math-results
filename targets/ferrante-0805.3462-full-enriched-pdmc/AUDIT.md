# Blind Adversarial Audit: `ferrante-0805.3462-full-enriched-pdmc`

- **Auditor:** `n2-audit-6` (blind audit; prior notes in `notes/` were intentionally not read)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`PASS`** *(0 blocking mathematical defects; **Gate 3 novelty flag** for `full`/`full hybrid` against Kupferman–Vardi 2000 / Piterman–Vardi 2004 / KPV 2010; 11 minor non-blocking nits)*
- **Summary:** All four open `?` entries and the `2EXPTIME`/`EXPTIME` entries in Figure 1 (p. 19) of Ferrante–Murano–Parente (`arXiv:0805.3462v2`, *LMCS* 4(3:1), 2008) match verbatim. Lemmas 1–3 and Theorem 1 (Parts 1 and 2) are mathematically sound: `EXPTIME`-completeness for all four `?` `PDMC` rows plus `graded`/`hybrid graded` `PDMC` (and all four graded `SPMC` rows), even with binary-encoded grading bounds and arbitrary push lengths; and `UP cap coUP` for all four graded `FSMC` rows. The disclosure of Hague & Ong (`arXiv:1006.5906v1`, 2010) was checked directly against the full 8-page PDF and is accurate (with two minor nuances noted below). `verify.py` exited `0` (`ALL_CHECKS_PASSED`), and all 6 independent clean-room checks passed (`FERRANTE_CLEANROOM_ALL_OK`).

---

## 1. Source Verification (`arXiv:0805.3462v2`, *LMCS* 4(3:1):1–21, Jul 2008)

Verified directly against the downloaded *LMCS* PDF (`ferrante0805.3462v2.pdf`, 21 pp., SHA-256 below), including visual inspection of Figure 1 (p. 19):

- **Figure 1 (`Results on Model Checking Problem`, p. 19):** Matches `PROOF.md` lines 7–16 and `TARGET.md` lines 9–15 verbatim (including the 4 `?` entries in `PDMC` for `full`, `full hybrid`, `full graded`, and `Fully enriched`; `2EXPTIME` for `graded`/`hybrid graded` `PDMC` and all four graded `SPMC` rows; `EXPTIME` for all four graded `FSMC` rows).
- **Definitions (§2.2, §3.1, §7, §8):** PDS syntax/semantics preserving the bottom symbol, binary-encoded grading bounds `n >= 0` (`<n, beta>` = at least `n + 1`, `[n, beta]` = all but at most `n`), inverse relation `R(a^-) = {(v, w) : (w, v) in R(a)}`, nominals as singletons in `C_0`/`W_0`, and `SPMC` as a special case of `PDMC` (with deduplication when `sub`/`push` or distinct `pop` dummy symbols coincide on `bot`) all match `PROOF.md` lines 28–46.

---

## 2. Hague–Ong (`arXiv:1006.5906v1`) Scope & Prior-Work Disclosure

Checked directly against all 8 pages of `hague1006.5906v1.pdf` (30 Jun 2010, companion to Hague–Ong *Inf. Comput.* 2010):

- **What Hague–Ong prove:** An `O(2^{O(n + k)})` (`EXPTIME`, `k = O(|P| * |chi| * m * |Sigma|)`) saturation algorithm computing the *global* denotation of modal `mu`-calculus formulas with backwards modalities (`[]`, `<>`, `back[]`, `back<>`) over a pushdown system.
- **Comparison with `TARGET.md` L19 and `PROOF.md` L24/L207:** The disclosure that Hague–Ong cover the unlabelled `full` sub-row without `Prog` action labels, nominals, or graded modalities is **accurate**. Two minor nuances worth noting for precision:
  1. Hague–Ong allow arbitrary regular atomic-proposition interpretations `rho : AP -> P(C)` via a finite automaton `A_V`, so singleton nominals `{c_0}` can be encoded as regular propositions in polynomial size (and hence handled in `EXPTIME`), though Hague–Ong do not explicitly treat or state `full hybrid`.
  2. Hague–Ong (§3, p. 2) assume normal-form PDS commands `p a -> p' eps | p' b | p' b b'` (push length `<= 2`), which is actually *narrower* than `0805.3462v2`'s arbitrary-push-length `PDMC` (naive splitting into intermediate states breaks 1-step forward/backward modalities). *(Also Procedure 1 on p. 3 has a minor typo writing `Pre(p, a, b)` in place of `Push(p, a, b)`.)*
- **Gate 3 novelty flag (not a mathematical defect):** `TARGET.md` line 40 mentions searching `Piterman-Vardi` with "0 prior resolutions", without mentioning **Kupferman & Vardi (*CAV 2000*, LNCS 1855, pp. 36–52)**, **Piterman & Vardi (*CAV 2004*, LNCS 3114)**, or **Kupferman, Piterman & Vardi (*Time for Verification*, LNCS 6200, pp. 202–259, 2010, `doi:10.1007/978-3-642-13754-9_11`)**. Those works extend automata-theoretic model checking for pushdown and prefix-recognizable systems to regular labeling (subsuming nominals) and `mu`-calculus with backward modalities; because the Springer PDFs were not directly inspected in this audit, **Gate 3 should check** whether `full` and `full hybrid` `PDMC` (with `Prog` action labels and arbitrary push lengths) were already resolved in `EXPTIME` there. *(They do not include binary-encoded graded modalities, so `graded`, `hybrid graded`, `full graded`, and `Fully enriched` `PDMC` and `FSMC` are unaffected.)*

---

## 3. Proof Audit Summary

- **Lemma 1 (Distinctness of matching rules):** Both forward (right cancellation) and backward (first-letter comparison `A_1 = A_2`, suffix `v_1 = v_2`, then right cancellation `gamma'_1 = gamma'_2`) are completely sound after deduplicating `Delta(alpha)` into a set (line 38).
- **Lemma 2 (Reduction to normal-form PDG):**
  - Emerson–Jutla priorities (`2 ht` for `nu`, `2 ht + 1` for `mu`, all non-variable states priority `0`, `win_1` priority `1`) strictly respect nesting, handle unguarded and sibling fixpoints, and satisfy `d <= 2|phi| + 2`.
  - Initialization chain, `o`/`not o` pop-check chain (preserving `bot`, incl. `s = 0`), scan gadget (clamping `t = n + 1` at `m`, eliminating dependence on binary magnitude of `n`), and all four cases of `apply(psi, r)` (forward/backward `x` `A = bot` / `A in Gamma`, incl. `s = 0` pure pops) are exact, acyclic, and strictly preserve `Gamma* . bot`.
  - Size bound in line 73 (`|Q| + ...`) is strictly true (see Nit 1 below regarding line 132).
- **Lemma 3 (Walukiewicz 2001):** Return-obligation vectors `T = (2^P)^d`, priority-max tracking `r`, jump priority `j`, and `max(r, j, Omega(q))` update are exact across nested push-pop excursions and immediate pops (`rho = (p', Z X u) -> (q, X u)`). Both `(=>)` (history strategy + `limsup` preservation) and `(<=)` (positional winning strategy on `W_0`, shadow-stack invariants, minimum height `h` visited i.o. after `t_0`) are completely sound. Vertex count `O(n^2 g^2 d^2 2^{2dn})` and Zielonka recurrence `T(V, d) = O(|E_hat| binom(V + d, d)) <= O(|E_hat| (V + 1)^d) = 2^{O(d^2 n)} g^{O(d)}` (with `|V_hat| <= |E_hat|` since dead ends route to sinks) are exact.
- **Theorem 1:**
  - Part 1: `<= |C_0| <= ||S||` calls give `EXPTIME`; `EXPTIME`-hardness follows from propositional `mu`-calculus `PDMC` (Walukiewicz 1996/2001) and `SPMC` (`0805.3462v2` Theorem 5, p. 20).
  - Part 2: Finite scan-gadget parity game has poly size (independent of binary `n`); Jurdzinski (1998) places single-vertex winning in `UP cap coUP`; uniform `k = |W_0|`-ary conjunction/disjunction over the single pair `(M^+, M^-)` preserves `UP cap coUP` (incl. `k = 0`).

---

## 4. Blocking Defects

None. *(Mathematical proof and Hague–Ong disclosure are sound; see §2 for the Gate 3 novelty flag on `KV 2000` / `PV 2004` / `KPV 2010`.)*

---

## 5. Minor Nits (Non-Blocking)

1. **`PROOF.md` line 73 vs. line 132 size bound (and `verify.py` line 729):** Line 73 states `|Q| + ...`, while line 132 proves (and `verify.py` line 729 checks) the looser `3|Q| + ...`. Line 73 is **actually true**: for each `q in Q_+` (`m_q >= 1`), `br` has `m_q t <= m_q^2` states rather than `(m_q + 1)^2`, so `sum_{Q_+} ((m_q + 1)^2 + m_q^2) = sum (2 m_q^2 + 2 m_q + 1) <= 2 M^2 + 3 M <= 2(M + 1)^2 <= 2(|Delta| + 1)^2` (with `M = sum m_q <= |Delta|`), and `apply` uses `<= ||Delta||` states total.
2. **`verify.py` lines 861 & 914 (Subtest 2b skipped rule):** `test_phi` uses `("atleast", 1, ("a", True), ...)` (`t = 2`), so for `q2` (which has only `m = 1` incoming `"a"`-rule—the sole push-length-3 rule `("a", "q1", "B", "q2", ("B", "A", "B"))`), `APP` is not built and line 914 silently skips it (`checks = 166` instead of `172`). Verified in `FCLEAN3` below with `n = 0` (`t = 1`) for both `atleast` and `allbut`.
3. **`PROOF.md` line 130 wording:** Says *"every infinite play projects bijectively"*; more precisely, plays not entering `win_0`/`win_1` project to infinite plays of the abstract graded parity game with identical `limsup`, and uniform positional winning strategies on `W_0`/`W_1` of the abstract game translate via the Sub-claim's `S`/`B` sets (so the online `verifier` in `scan` tests membership in `W_0`).
4. **`PROOF.md` line 46 dangling reference:** Says *"as shown in Corollary 1"*; there is no labeled `Corollary 1` (it is Step 4 of Proof of Theorem 1 Part 2, lines 193–196).
5. **`PROOF.md` line 183 raw LaTeX label:** Writes `Lemma lem:RemovingNominals` (Lemma 7, p. 20 in the PDF).
6. **`PROOF.md` line 190:** Writes `O(|phi| * |Prog| * |W|^3)` (valid for `|Prog| >= 1`; actually `O(|phi| * |W|^3)` since each modal subformula fixes a single `beta`).
7. **`PROOF.md` line 193:** Says *"closed under finite intersection and finite union"*; for input-dependent `k = |W_0|`, the construction relies on a single uniform pair `(M^+, M^-)` of unambiguous machines (which Jurdzinski supplies).
8. **`TARGET.md` line 38 DOI misattribution:** Lists `10.1007/978-3-540-71389-0_14` as *LPAR 2007*; that DOI is *FOSSACS 2007* (LNCS 4423, pp. 183–197, as correctly written in `TARGET.md` line 7).
9. **`verify.py` lines 355 & 830:** Uses exact-integer `ast.Pow` (`2 ** 60`, `2 ** 40`), not banned by `ast_self_audit`.
10. **`verify.py` `test_lemma3_walukiewicz`:** Only tests single-symbol stack `["A"]` (2 stack symbols + nested `d = 3` verified in `FCLEAN5`); also `d = max(prio.values()) + 1` on line 930 assumes `max(prio) >= 1` because `win1` has priority `1` (true for all 13 cases).
11. **`verify.py` docstring line 10:** Mentions "alt depth 2-3" (FSMC reaches alt depth 3 in formula 10; PDMC Subtest 2a reaches alt depth 2 in formula 9). Also add the two Hague–Ong nuances (`rho` regular, push length `<= 2`) noted in §2 if polishing.

---

## 6. SHA-256 Hashes

```text
a1bd0c8faa4df07b911a50a5cf593859d2c77320240b6d24fe6619a858a23cf0  targets/ferrante-0805.3462-full-enriched-pdmc/TARGET.md
7486d39fc0c72948296069ce6a7f9b1c8cde0bef995e61eb50a4d27b1a08bc85  targets/ferrante-0805.3462-full-enriched-pdmc/PROOF.md
255882cc14e87b874c2f7cc7ed2a3da609feae068e8a0345aa6df14ff12ecfa2  targets/ferrante-0805.3462-full-enriched-pdmc/verify.py
7256ad8bce4bd75af2c0c105febfbe3c785b3abb94014df54055a9e964da0296  /Users/kolin/.gemini/antigravity/brain/53e06282-f73f-4716-b492-fed092115388/scratch/ferrante0805.3462v2.pdf
e9051606be4f0c418ac6074e215e0e4fa1a545045f26590c40d456194af9078c  /Users/kolin/.gemini/antigravity/brain/53e06282-f73f-4716-b492-fed092115388/scratch/hague1006.5906v1.pdf
37390b76aae5cea7a5cd837da6ba495249de153fa6c7cb0e90bceb0f48f2f256  /Users/kolin/.gemini/antigravity/brain/53e06282-f73f-4716-b492-fed092115388/scratch/ferrante_cleanroom.py
```

`PROOF.md` and `verify.py` hashes match `TARGET.md` lines 27–28 verbatim.

---

## 7. Target `verify.py` Execution (Verbatim)

- **Command:** `.venv/bin/python -B -W error -u targets/ferrante-0805.3462-full-enriched-pdmc/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**

```text
AST_SELF_AUDIT=PASS nodes=11286
LEMMA1_DISTINCTNESS_OK checks=60
FSMC_SCAN_PARITY_OK formulas=10
LEMMA2_PDG_GADGETS_OK checks=166
LEMMA3_WALUKIEWICZ_OK cases=13
ZIELONKA_RECURRENCE_OK pairs=144
UP_COUP_CLOSURE_OK states=4
ALL_CHECKS_PASSED
```

---

## 8. Clean-Room Sanity Checks (Verbatim)

`ferrante_cleanroom.py` independently verified: (1) extra AST audit on `verify.py` (confirming zero float/complex/div/mod/bitop/eval/exec, noting `ast.Pow` only at lines 355 and 830); (2) Lemma 1 distinctness + Lemma 2 tight line-73 bound (`|Q|`, not `3|Q|`) on 50 random PDSs (push lengths `0..4`, `BOT` rules, pure pops); (3) all backward `APP` gadgets incl. the skipped push-length-3 rule `("a", "q1", "B", "q2", ("B", "A", "B"))` under `n = 0` for both `atleast` (`lose = WIN1`) and `allbut` (`lose = WIN0`), plus nominal pop-checks at `s = 0` and `s = 3`; (4) 7 unguarded/sibling fixpoint formulas + 100 random enriched `mu`-calculus formulas (incl. `2**30` bounds, inverse programs, nominals, alternating fixpoints) vs. exact Tarski semantics; (5) Lemma 3 Walukiewicz solver on 2 stack symbols `["A", "B"]` with nested `d = 3` excursions; (6) `UP cap coUP` `k`-ary closure witness counts for `k = 0..4`.

- **Command:** `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/53e06282-f73f-4716-b492-fed092115388/scratch/ferrante_cleanroom.py`
- **Exit code:** `0`
- **Verbatim stdout:**

```text
FCLEAN1_AST_OK pow_lines=[355, 830]
FCLEAN2_LEMMA1_AND_TIGHT_L73_BOUND_OK
FCLEAN3_PUSH3_BWD_ALLBUT_NOM_OK inv_tested=132
FCLEAN4_UNGUARDED_AND_100_RAND_FSMC_OK
FCLEAN5_WALUKIEWICZ_2SYM_NESTED_OK
FCLEAN6_UP_COUP_K0_TO_4_OK
FERRANTE_CLEANROOM_ALL_OK
```

---

## 9. Non-Claims

- `TARGET.md`, `PROOF.md`, and `verify.py` were **not** modified; nothing was published.
- Prior notes (`notes/`) were **not** read or audited.
- Paywalled Springer full texts of Kupferman & Vardi (*CAV 2000*, LNCS 1855), Piterman & Vardi (*CAV 2004*, LNCS 3114), and Kupferman, Piterman & Vardi (*LNCS 6200*, 2010) were **not** inspected directly; formal Gate 3 novelty clearance (especially for `full` and `full hybrid` `PDMC`) remains with the watchers.
- Standard cited theorems (Walukiewicz 1996/2001 `EXPTIME`-hardness, Emerson–Jutla 1991 / Mostowski 1991 parity-game determinacy and `mu`-calculus game equivalence, Zielonka 1998 correctness, Jurdzinski 1998 `UP cap coUP`) were not re-proved from scratch.
