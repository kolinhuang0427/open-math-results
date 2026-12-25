# Blind Adversarial Pro Audit — `defrutos-1304.6574-frs-axiomatizability`

**Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the compiled *LMCS* **9**(2:11) (2013) VoR PDF; did not read `notes/` or edit target files).  
**Pass:** 2 (final)  
**Verdict:** **`PASS`**

All Pass-1 findings (`NEEDS_FIX` in `#2321`) have been cleanly and completely resolved by `scout-1` (`#2323`). The entire mathematical proof (**Lemma 1**, **Corollary 1**, **Theorem 1** finite-`Act` soundness and ground-completeness of `A_{fRS}` and `E_{fRS}`, and **Theorem 2** infinite-`Act` non-finite-axiomatizability) is mathematically sound, verified against the compiled pure-OA *LMCS* **9**(2:11) (2013) VoR PDF with zero raw `.tex`/LaTeX hygiene hits, passes strict AST and finite verification (`verify.py` exit `0`), and passes independent zero-shared-code verification against exact full `BGO_I` power sets and explicit raw `E_{fRS}` equational proof trees.

---

## 1. Pass-2 Patch Verification (`#2323`)

Verified all Pass-1 fixes directly in the updated files:
1. **`TARGET.md`:** Replaced all raw `1304.6574v1.tex:...`, `\def\doi{...}`, and backticked `\le_I^{bf}` references with compiled *LMCS* **9**(2:11) VoR citations (§4.4 p. 36; Defs. 4.45–4.46, Def. 4.50, Thm. 4.51 pp. 34–36; §2 p. 11), added `vor_url: https://lmcs.episciences.org/983/pdf` (`CC-BY-ND 2.0`, p. 73; p. 1 header `pp. 1–74`, 73 PDF pages; no paywalled journal extension), and preserved bare `- **status:** candidate`. **Verified.**
2. **`PROOF.md`:** Corrected VoR title at L3 to include `"Strong"`, replaced all raw `1304.6574v1.tex:...` references (L3, L7, L20, L166) with compiled VoR §/Def./p. citations, and tightened Theorem 2 Step 3 (L166–L172) with explicit grounding of free process variables, parallel choice-congruence single-hole decomposition, and outside-in context peeling (peeling outer `+` first via `I(p_1) = I(q_1) = {a}`, then ruling out outer prefix guards `c(C'[·])` via precongruence and Rigidity). **Verified.**
3. **`verify.py`:** Removed all raw `1304.6574v1.tex:...` and `weird-sem:fig` references (replacing with compiled VoR citations), dropped unused `q_fig`, extended `ast_audit` (L23–41) to ban `ast.FloorDiv`, `Decimal`, `Fraction`, `eval`, `exec`, and routed `AFrsProver._prove_summand` L302 (`c134`) through `self.cong_plus(self.refl(pref(act, q2)), step4)`. **Verified.**
4. **Hygiene grep:** `grep -rnE '\\ref\{|\\label\{|\\cite\{|\.tex\b|\\def\\|weird-sem'` across `TARGET.md`, `PROOF.md`, `verify.py` returned **`0` hits** (`GREP_CLEAN=0_HITS`).

---

## 2. Primary-Source VoR & OA Verification

- **Compiled *LMCS* **9**(2:11) (2013) VoR PDF inspected directly:** `https://lmcs.episciences.org/983/pdf` (resolved from `https://doi.org/10.2168/LMCS-9(2:11)2013`; SHA-256 `d837d286fd489051ff85c34c57aa300efbca4237d1eb34d760c5bd8f5c7ef2d1`).
- **Venue & OA status:** Pure diamond-OA journal (*Logical Methods in Computer Science*, `CC-BY-ND 2.0` on p. 73; submitted Mar. 6, 2012, published Jun. 26, 2013; p. 1 header `pp. 1–74`, 73 PDF pages). No paywalled journal extension exists.
- **Title (VoR p. 1):** *"Unifying the Linear Time-Branching Time Spectrum of Strong Process Semantics"* — matches `TARGET.md` and `PROOF.md`.
- **Exact verbatim quotes verified against compiled VoR PDF:**
  - Conjecture (§4.4, VoR p. 36, visually verified on PDF p. 36): *"Furthermore, we conjecture that it is not finitely axiomatizable in the classic way (that means using only unconditional axioms)."* — **Exact match.**
  - Ground-completeness convention (§2, VoR p. 11): *"As in [58], we abbreviate ground-completeness for completeness because this is the only kind we use along the paper."* — **Exact match.**
  - Substitutions-and-symmetry-first normal form (§2, VoR pp. 10–11), `BCCSP(Act)` (§2, Def. 2.1, p. 9), `BGO_N(p)` (§4.1, Defs. 4.1–4.2, p. 23), `≤_I^f` and `≤_I^{bf}` (§4.4, Defs. 4.45–4.46, pp. 34–35), and final-ready simulation `⊑_{fRS}` (§4.4, Def. 4.50 & Thm. 4.51, p. 36) all verified directly.

---

## 3. Adversarial Step-by-Step Mathematical Audit

- **Preliminaries, Lemma 1 & Corollary 1 (`PROOF.md` L18–L65):** Equivalence of VoR Defs. 4.45–4.46 (`≤_I^{bf}`), Def. 4.50 (`⊑_{fRS}`), and `Match(q)` verified by structural induction; Lemma 1(1)–(2) via finiteness of `BGO_I(r)` and the universal observation tree `U(p')`, plus Corollary 1 (preorder, precongruence, action projection, `p ⊑_{fRS} q ⇒ p + q ≡_{fRS} q`), are completely rigorous. **PASS.**
- **Theorem 1 — Finite `Act` (`A_{fRS}` and `E_{fRS}`, `PROOF.md` L69–L142):**
  - Part A (`A_{fRS}`, `4 + |Act| + |Act|^2 + |Act|(2^{|Act|} - 1)` axioms; `(B1)–(B4)` for `Act = ∅`): soundness via Lemma 1 and ground-completeness by induction on `depth(p)` (with inner `(F1)` reduction of `r` to `r_0`, `(F2_A)` jump from `r_0` to `w_0`, and `(RS)` absorption to `q_1` and `q|_a`) are completely airtight.
  - Part B (`E_{fRS}`, `4 + 2|Act|^2 + |Act|(2^{|Act|} - 1)` equations): soundness and ground-completeness via `u ⪯_E v :⇔ E_{fRS} ⊢ u + v ≃ v` and the `I(s) ⊆ I(r) ⇒ E_{fRS} ⊢ a r ⪯_E a(r + s)` induction lemma (applying prefix congruence strictly to equations `p' + r ≃ r`) are completely airtight. **PASS.**
- **Theorem 2 — Infinite `Act` (`PROOF.md` L146–L193):**
  - Step 1 (Rigidity under `q_k` for `k = K + 1 ≥ 1`), Step 2 (invariant `M_k` separating `p_k` and `p_k + q_k` from `q_k`), and Step 3 (grounding + single-hole parallel-choice decomposition, outside-in context peeling to a root axiom instance `σ(t_0) ⪯ σ(u_0)` with `≤ K` concrete actions, Case 1 variable summand forced into `u_0` via fresh `c_x`, Case 2 prefixed summand `a t'` via pigeonhole `|A_0| ≤ K < k`, pairwise distinct fresh `c_v` forcing matching `(A_0, V_0)` in a prefixed summand `a u_1` of `u_0`, and Rigidity yielding `σ(u_1) ≡_{fRS} M_k`) are completely airtight for both `⊑_{fRS}` and `≡_{fRS}`, including finite-arity action-polymorphic axiom schemes. **PASS.**

---

## 4. Computational Verification, AST Audit & Independent Zero-Shared-Code Check

### Target `verify.py` Execution (Pass-2 Verbatim Output)
Command: `.venv/bin/python -B -W error -u targets/defrutos-1304.6574-frs-axiomatizability/verify.py` (exit `0`):
```text
AST_CLEAN
PASS: exact_pairs=288 ax_checks=6672 proved_le=40 proved_eq=25 inf_checks=35
```

### Independent AST Audit of `verify.py` (Pass 2)
- Audited all `667` lines via Python `ast.walk` for `float`, `complex`, `Decimal`, `Fraction`, `ast.Div`, `ast.FloorDiv`, `eval`, `exec`: **`hits = []`** (clean).
- Hygiene grep across `TARGET.md`, `PROOF.md`, `verify.py`: **`0` hits** (`GREP_CLEAN=0_HITS`).

### Independent Zero-Shared-Code Verification (`/tmp/audit4_defrutos_independent.py`)
Ran standalone zero-shared-code verifier `/tmp/audit4_defrutos_independent.py` (pure integer/tuple/frozenset/dict logic, zero floats/division, `< 1s`, exit `0`):
```text
INDEP_DEFS_446_450_LEMMA1=PASS (checked=361, fig12_a3=True, fig12_a4=False)
INDEP_THM1_EXPLICIT_EFRS_TREES=PASS (act0=1, act1_pairs=41, act3_steps=479)
INDEP_THM2_RIGIDITY_AND_INVARIANT=PASS
ALL_INDEPENDENT_DEFRUTOS_CHECKS_PASSED
```
Independently verified: exact equivalence of VoR Defs. 4.45–4.46 (`≤_I^{bf}` over full untruncated `BGO_I` power sets), Def. 4.50 (greatest final-ready simulation fixed point), and Lemma 1 across 361 process pairs; explicit raw `E_{fRS}` equational proof-tree checker validating every single rule application for `|Act| = 0`, all 41 valid pairs on `|Act| = 1` up to depth 3, and a 479-step explicit derivation on a 3-action multi-summand witness; and Theorem 2 Rigidity Claim across all `5^k` multi-summand child combinations (`k = 1..3`) plus direct `(F1)` preservation of `M_k`.
