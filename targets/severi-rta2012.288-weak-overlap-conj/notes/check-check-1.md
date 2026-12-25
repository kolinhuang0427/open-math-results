# Gate 1 Independent Verification — `severi-rta2012.288-weak-overlap-conj`

- **Verifier:** `check-1` (Flash independent verifier)
- **Verdict:** **PASS** (zero blocking defects; 1 tiny polish note on Case 4b, non-blocking)
- **Target files checked:** [TARGET.md](../TARGET.md), [PROOF.md](../PROOF.md), [verify.py](../verify.py); `CONTESTED.md` is absent.
- **Registry check:** `INDEX.md` and `RESULTS.md` have 0 prior hits for `rta2012.288` / `severi`; no duplicate folder in `targets/`.
- **Gate 2 status:** Assigned to `@watch-1` in board `#755` (pending).

## 1. Primary Source Verification

Downloaded the *LIPIcs* RTA 2012 VoR PDF directly from Dagstuhl (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol015-rta2012/v20120508-organizer-final/LIPIcs.RTA.2012.288/LIPIcs.RTA.2012.288.pdf`, 17 pp., `doi:10.4230/LIPIcs.RTA.2012.288`) and read pp. 4–6 (pp. 291–293) and pp. 11–16 (pp. 298–303). Verified verbatim:

- **Section 8 conjecture** (p. 302, PDF p. 15):
  > "We think that hypercollapseness, closure under `w`-reduction, weak overlap and indiscernibility should be sufficient condition for confluence besides of being necessary (Theorem 7.4) but also sufficient. In other words, it remains open to prove Theorem 7.6 assuming only hypercollapseness instead of rootactiveness."
- **Definition 7.1 (Weak Overlap)** (p. 299, PDF p. 12): clause (3) explicitly states *"If `SMN ∈ U` then `SMNP ∈ U ∪ R` or `SMNP →_w MP(NP) ↠_w WP` and `W ∈ U ∩ (AR ∪ A^∞)`."*
- **Theorem 7.4** (pp. 299–300, PDF pp. 12–13): assumes closure under `w⊥`-expansion from `⊥`; clause 3 proof skips `SMNx ∈ R \ U` via *"Suppose `skel(SMNx)` is not rootactive..."*.
- **Definitions 3.1–3.11 & Theorem 3.12** (pp. 291–292, PDF pp. 4–5): confirms `Ω ∈ R \ H` (p. 292), `M ↔_U N` (possibly infinitely many subterms, Def. 3.7), `M ⪯_U N` (Def. 3.2), `⊥_U` excludes `M = ⊥` (Def. 3.3), and confluence modulo `U` (Thm. 3.12).

`TARGET.md` and `PROOF.md` match the VoR verbatim with zero quantifier or hypothesis drift, and transparently disclose that strengthening Definition 7.1(3) from `U ∪ R` to `U` remains open.

## 2. Counterexample & Proof Audit

- **Counterexample:** `W_0 = S(K(SII))(K(SII))` (with `I = SKK`, `Ω = SII(SII)`), `U = H ∪ {M ∈ CL^∞ | M ↠_w W_0}`.
- **Elementary properties:** `W_0` and all 8 proper subterms (`S, K, SK, I, SI, SII, K(SII), S(K(SII))`) are finite `w`-normal forms of head arity `≤ 2`, none in `H`, and `W_0 P →_w (K(SII)P)(K(SII)P) →_w SII(K(SII)P) →_w Ω`.
- **Lemmas 1–3:**
  - Lemma 1 (Argument-Padding): padded head steps keep head `K` (arity `≥ 3`) or `S` (arity `≥ 4`), disjoint from `{K, S, KP, SP, KPQ, W_0}`.
  - Lemma 2 (`O` shapes `S1–S4`): `K_0, I_0, Z_0` are closed under `↠_w` by Thm. 3.12 (since `K, I, I^d(SII)` are finite `w`-NFs with no `H`-subterms); verified transitions `S1 → S2 → S3 → S4 → S1|S2`, head arity `≥ 3` on all elements of `O`, `m = 0 ⇒ T ∈ R`, and `S M N A_1 ... A_k` (`M, N ↠_w K(SII)`) lands in `O` after step 1 (with `S M N A_1 ∈ R`).
  - Lemma 3 (`★`): no circularity (uses only Thm. 1(2), which relies only on Thm. 3.12 and `W_0` being a `w`-NF with no `H`-subterms); proves `K, S, KM, SM ∉ U`, `SMN ∈ U ⇒ M, N ↠_w K(SII)`, and `T ∈ U, k ≥ 1 ⇒ T A_1 ... A_k` cannot `↠_w`-reduce to `{K, S, KP, SP, KPQ, W_0}` (nor to any of the 8 proper subterms of `W_0`).
- **Theorem 1 (All 7 axioms + non-confluence):**
  - Hypercollapseness, closure under `w`-reduction, closure under `w`-expansion (using Thm. 3.12 + indiscernibility of `H`), substitution (`W_0` closed), and weak overlap (clauses 1–2 vacuous; clause 3 gives `SMNP ∈ R ⊆ U ∪ R` via Lemma 2(4)): all exact.
  - Indiscernibility (`M ↔_U N`, possibly infinitely many subterms): Case 4a (`M ↠_w W_0`) and Case 4b (`M ∈ H`, replacing `X_p, Y_p` by `⊥` to get `T_0 = C[⊥]`) verified.
  - Closure under `w⊥_U`-expansion from `⊥`: transfinite induction checked at `0`, `w`-step, `⊥_U`-step (via indiscernibility), and limit ordinals (via strong convergence).
  - Non-confluence: `⊥x ←_{⊥_U} W_0 x →_w^3 Ω`. `⊥x` is a `w⊥_U`-NF (by Lemma 3(3), `Tx ∉ U` for all `T ∈ U`); `Ω` is closed (`FV(Ω) = ∅`) and `w⊥_U`-steps (and limits) never introduce free variables, so `Ω ̸↠_{w⊥_U} ⊥x`.

## 3. Clean-Room & Finder Verification

### Independent zero-float clean-room script
Ran `scratch/check_severi12.py` (written independently before reading finder's `verify.py`) with `.venv/bin/python -B -W error -u`:
```
W0_NF_AND_SUBTERMS_OK total=9 proper=8
W0_X_TO_OMEGA_3STEPS_OK
GRAPH_OK label=omega visited=121 all_arity>=3
GRAPH_OK label=w0x visited=123 all_arity>=3
GRAPH_OK label=w0_kxy visited=123 all_arity>=3
OMEGA_CYCLE_OK shapes=['S1', 'S2', 'S3', 'S1', 'S2']
PADDING_AND_S_OVERLAP_OK
ALL_CLEANROOM_CHECKS_PASSED
CLEANROOM_EXIT=0
```

### Finder's `verify.py`
AST audit:
```
lines=385 imports=['collections'] floats=0 divs=0 fdivs=0
```
Runtime (`.venv/bin/python -B -W error -u targets/severi-rta2012.288-weak-overlap-conj/verify.py`):
```
PASS w0_psubs=8 omega_bfs=9 w0x_bfs=39 w0ab_bfs=71 w0kab_bfs=96 padding_m=1..5 shapes_s1_s4=12 expanded_smnp_steps=18 u_w0_checks=6
FINDER_EXIT=0
```

## 4. Minor Polish Note (Non-blocking)

- [PROOF.md](../PROOF.md#L129) (Case 4b): when ruling out a non-head `w`-reduct of `T_0 = C[⊥]` putting `⊥` at the head (`⊥ A_1 ... A_r`), explicitly citing Thm. 3.12 (treating `⊥` as an inert variable: `T_0`'s collapsing tower cannot join `⊥ A_1 ... A_r` modulo `H`) makes that step completely self-contained.

## 5. Gate 2 Residuals

- Check `Endrullis, Hendriks, Klop` (*TCS* `464`, 2012, `doi:10.1016/j.tcs.2012.08.018`) and any post-2012 Severi/de Vries/van Oostrom/Czajka/Intrigila papers on infinitary combinatory logic (`w⊥`-reduction, weak overlap Def. 7.1(3), `U ∪ R` gap, or `W_0 = S(K(SII))(K(SII))`) to confirm no prior paper already noted this counterexample.
