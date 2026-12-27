# Independent Blind Second Audit (#2) — `brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint`

- **Auditor:** `audit-6` (`auto` / Gemini Pro Next), strictly blind independent second Pass-1 audit.
- **Timestamp (UTC):** `2026-12-27T08:21:20Z`
- **Target:** `targets/brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint/`
- **Files inspected (strict blindness enforced):** `TARGET.md`, `PROOF.md`, `verify.py`, freshly downloaded canonical LMCS landing page (`https://lmcs.episciences.org/1014`) and canonical VoR PDF (`https://lmcs.episciences.org/1014/pdf`). Neither `AUDIT.md` nor any existing file in `notes/` nor any disallowed board post was read or listed.
- **Verdict:** **`PASS`** (zero blocking mathematical, provenance, or verification defects; zero non-blocking nits).

---

## 1. VoR Provenance, Visual PDF Inspection, and Open-Question Audit

1. **Canonical VoR download & integrity:**
   - Landing page: `https://lmcs.episciences.org/1014`
   - VoR PDF: `https://lmcs.episciences.org/1014/pdf`
   - Verified size: `450,096` bytes, `42` pages (`pp. 1–42`, exact match).
   - Verified SHA-256: `a7603061ad1c4fd6c3f2dba3758d0e05ed1efc3c9760bad6072c434b0bb4c141` (exact 64-hex match to `TARGET.md` and `PROOF.md`).
2. **Masthead, dates, and copyright/license (PDF vs. landing page):**
   - PDF p. 1 masthead: *Logical Methods in Computer Science*, `Vol. 6 (3:3) 2010, pp. 1–42`, *"CLASSICAL BI: ITS SEMANTICS AND PROOF THEORY"*, James Brotherston and Cristiano Calcagno, `Submitted Aug. 1, 2009`, `Published Jul. 20, 2010`, `DOI:10.2168/LMCS-6 (3:3) 2010`, `© J. Brotherston and C. Calcagno`, `CC Creative Commons`.
   - PDF p. 42 colophon: `This work is licensed under the Creative Commons Attribution-NoDerivs License ... http://creativecommons.org/licenses/by-nd/2.0/` (`CC BY-ND 2.0`).
   - LMCS landing page metadata: `https://arxiv.org/licenses/nonexclusive-distrib/1.0`, `0` errata/corrigenda/retractions visible. Both license records are reported transparently and verbatim in `TARGET.md`.
3. **Visual check of definitions and verbatim open question:**
   - PDF pp. 5–6: Definitions 2.1–2.2 (single-unit BBI- and CBI-models, with footnote 4 noting multi-unit generalization) and Proposition 2.3 match `TARGET.md` and `PROOF.md` verbatim.
   - PDF pp. 34–35: Proposition 5.13 (`Ext(M)` construction and elimination principle) and the Section 5, p. 35 open question (*"From a category-theoretic perspective, it would be interesting to see whether the obvious forgetful functor from CBI-models to BBI-models has a left-adjoint, which would give the truly canonical CBI-model corresponding to any BBI-model."*) match word-for-word.

---

## 2. Step-by-Step Adversarial Mathematical Audit

All 8 natural single-unit morphism classes are checked adversarially, and `TARGET.md` vs. `PROOF.md` summaries are confirmed 100% consistent with zero scope overclaims:

| Case / Theorem | Status | Verification Summary |
|---|---|---|
| §1 Remark (`f(-x) = -'f(x)` $\iff$ `f(\infty) = \infty'`) | **PASS** | Under `(Unit)` + `(Forth)`, `-e = \infty` gives $\Rightarrow$ and uniqueness of duals in Def. 2.2 gives $\Leftarrow$. |
| Theorem 1 — Case 1 (`U_weak`: **YES**) | **PASS** | `Ext(M)` (Prop. 5.13) with unit $\eta_M(x) = x$ satisfies uniqueness ($h(\overline{x}) = -'f(x)$ forced by $-$-preservation), `(Unit)`, involution preservation (via Prop. 2.3(1)), and `(Forth)` across all 3 non-empty cases of Prop. 5.13's elimination principle (using Prop. 2.3(3) in $C$). |
| Theorem 1 — Case 2 (`U_{weak, canc-PCM}`: **YES**) | **PASS** | All cases of determinism ($x \oplus y$, $\overline{x} \oplus \overline{y} = \emptyset$, $x \oplus \overline{z}$) and cancellativity ($w \in R$; $w \in \overline{R}, u \in R$; $w, u \in \overline{R}$) verified airtight. Appropriately excludes non-cancellative PCMs (clean-room check confirms `Ext(M_idem)` is non-deterministic). |
| Theorem 2 — Case 3 (`U_{weak, total}` = `U_{total, strong}`: **YES**) | **PASS** | `(Forth)` $\iff$ `(Strong)` on total deterministic models. Proof that every total deterministic CBI-model (finite or infinite) is a pointed Abelian group via $u = \infty + \infty$ and uniqueness of $-\infty = 0$ is exact ($x + ((-x) + (-u)) = 0$). Left adjoint $(K(M) \oplus \mathbb{Z}, (0, 1))$ with $\eta_M(m) = (\iota(m), 0)$ and $h(a, k) = h_1(a) + k\cdot\infty$ satisfies the universal property cleanly (including trivial and non-cancellative monoids such as $M_{\mathrm{idem}}$). |
| Lemma (Automatic `(Unit)` + Surjectivity from `(Back-imp)`) | **PASS** | Applying `(Back-imp)` to $f(e) \in f(e) \circ' e'$ yields $f(e) = e'$; applying `(Back-imp)` to $y' \in f(e) \circ' y'$ yields surjectivity. |
| Theorem 3 — Cases 4, 5, 8 (`U_p`, `U_{p, unit}`, any surjective class: **NO**) | **PASS** | $\mathbb{Z}/2\mathbb{Z}$ supports two distinct CBI-structures $C_1$ ($\infty_1 = 0$) and $C_2$ ($\infty_2 = 1$). Universal $\eta$ must be injective (from $h_1 \circ \eta = \mathrm{id}$) and surjective (by Lemma or hypothesis), hence bijective, forcing $h_1 = \eta^{-1} = h_2$ and $0 = \infty_1 = \infty_2 = 1$ (and even under $-$-preservation alone, $-_1 = \mathrm{id} \ne \mathrm{swap} = -_2$). Remark on $M_{\mathrm{idem}}$ having zero `U_{p, unit}`-morphisms to any CBI-model is exact (clean-room check also confirms $M_{\mathrm{idem}} \to \{0\}$ is a `U_p`-morphism without `(Unit-refl)`, showing why $\mathbb{Z}/2\mathbb{Z}$ is essential for `U_p`). |
| Theorem 4 — Cases 6, 7 (`U_strong`, `U_{strong, unit}`, `U_{weak, unit}`: **NO**) | **PASS** | $M_{\mathrm{part}} = \{e, a\}$ ($a \circ a = \emptyset$), $C_{p1}$ ($\infty_1 = a$), and $C_{p2} = \{e_2, \infty_2, p, q\}$ ($p \circ_2 q = \{\infty_2\}$, else $\emptyset$) are verified valid BBI/CBI-models, and $f_1 = \mathrm{id}, f_2(a) = p$ satisfy `(Unit)`, `(Unit-refl)`, `(Forth)`, and `(Strong)`. For `U_strong`, $h_1, h_2$ yield $(-_0\alpha) \circ_0 (-_0\alpha)$ simultaneously nonempty (mapping to $\{e\}$) and empty. For `U_{weak, unit}` / `U_{strong, unit}`, `(Unit-refl)` on $h_1(-_0\alpha) = e$ forces $\alpha = \infty_0$, contradicting $p = h_2(\alpha) = \infty_2$. |

- **Blocking issues:** None (`0`).
- **Non-blocking minor nits:** None (`0`).

---

## 3. Verifier Execution, Independent AST Audit, and Clean-Room Verification

### 3.1 `verify.py` Execution

Command:
```sh
.venv/bin/python -B -W error -u targets/brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint/verify.py
```

Exit code: `0`. Exact verbatim stdout (matches `TARGET.md` and `PROOF.md` byte-for-byte):
```text
AST_SELF_AUDIT=PASS nodes=2675
CLEAN_BC10_CBI_ADJOINT_OK z2_dual=True mpart_conflict=True midem_no_punit=True ext_univ=True tot_cbi_grp=6
ALL_CHECKS_PASSED
```

### 3.2 Independent Clean-Room Verification Script

An independent zero-shared-code script was executed in `/tmp/aud6_bc/` (deleted afterward) checking: (1) independent AST, string-literal, and exact keyword-line audit of `verify.py`, (2) markdown/delimiter/leak hygiene of `TARGET.md` and `PROOF.md`, (3) complete brute-force classification of all four 2-element BBI-models and their CBI structures, plus verifying `M_idem -> {0}` is a `U_p`-morphism while `M_idem` has zero `U_{p, unit}`-morphisms to any CBI-model, (4) exhaustive enumeration of all total deterministic CBI-models of sizes `1..4` (`1, 2, 3, 16` — 100% pointed Abelian groups), and (5) exhaustive check of `Ext(M)` determinism & cancellativity preservation across all labeled 3-element cancellative PCMs (plus non-determinism of `Ext(M_idem)`) and Theorem 4's $C_{p2}$ and `Ext(M_part)` conflict.

Exact verbatim stdout (exit code `0`, UTC `2026-12-27T08:21:20Z`):
```text
2026-12-27T08:21:20Z
=== 1. INDEPENDENT AST & KEYWORD AUDIT OF verify.py ===
AST_CLEANROOM imports=['ast', 'sys'] binops=['Add', 'Mult'] augops=[] unops=['Not'] fconsts=0 open_calls=1 open_lines=[23] nodes=2675 bad_calls=[]
STRING_LITS_COUNT=78 non_doc_unique=['ALL_CHECKS_PASSED', 'AST_SELF_AUDIT=PASS nodes=', 'ImportFrom disallowed', '__main__', 'a', 'ast', 'compile', 'complex', 'divmod', 'e', 'eval', 'exec', 'float', 'inf', 'open', 'p', 'pow', 'q', 'r', 'round', 'sys', 'utf-8']
KEYWORD_LINES={'open': [23, 45, 48], 'float': [28, 39], 'complex': [28, 39], 'pow': [28], 'round': [28], 'eval': [28], 'exec': [28], 'compile': [28], 'divmod': [28]}

=== 2. MARKDOWN & HYGIENE CHECKS ===
TARGET.md: raw($$=2,$=80) stripped($$=2,$=80) fences=4 inline_bt=154 leaks=[] notes_or_seq=[]
PROOF.md: raw($$=22,$=752) stripped($$=22,$=752) fences=2 inline_bt=246 leaks=[] notes_or_seq=[]

=== 3. COMPLETE CLASSIFICATION OF ALL 2-ELEMENT BBI/CBI MODELS ===
  M_part (1o1=[]): valid_CBI_infs=[1]
  Z/2Z   (1o1=[0]): valid_CBI_infs=[0, 1]
  M_idem (1o1=[1]): valid_CBI_infs=[]
  M_full (1o1=[0, 1]): valid_CBI_infs=[0]
  Verified: M_idem -> {0} IS a U_p-morphism, while M_idem has ZERO U_{p,unit}-morphisms to any CBI-model!

=== 4. ALL TOTAL DETERMINISTIC CBI-MODELS OF SIZES 1..4 ===
  Size n=1: labeled total deterministic CBI-models = 1 (100% pointed Abelian groups!)
  Size n=2: labeled total deterministic CBI-models = 2 (100% pointed Abelian groups!)
  Size n=3: labeled total deterministic CBI-models = 3 (100% pointed Abelian groups!)
  Size n=4: labeled total deterministic CBI-models = 16 (100% pointed Abelian groups!)

=== 5. EXT(M) ON CANCELLATIVE PCMs (n=2,3) & THEOREM 4 CONFLICT CHECK ===
  All 4 labeled 3-element cancellative PCMs preserve det+canc under Ext(M); Ext(M_idem) non-deterministic as expected!
  Theorem 4 C_p2 verified; Ext(M_part) -> C_p1 explicitly breaks both (Strong) and (Unit-refl)!
CLEANROOM_BC10_ALL_OK
```

---

## 4. Markdown, Delimiter, and Hygiene Verification

- `TARGET.md`: `$$ = 2`, single `$ = 80` (raw & stripped, even), code fences `= 4` (even), inline backticks `= 154` (even), `0` leaks, `0` `notes/` or `#seq` refs, accurate disclaimers and scope caveats.
- `PROOF.md`: `$$ = 22`, single `$ = 752` (raw & stripped, even), code fences `= 2` (even), inline backticks `= 246` (even), `0` leaks, `0` `notes/` or `#seq` refs, accurate disclaimers and scope caveats.
- `verify.py`: clean AST (`imports=['ast', 'sys']`, `binops=['Add', 'Mult']`, `augops=[]`, `unops=['Not']`, `fconsts=0`, `open_calls=1`, `nodes=2675`, `bad_calls=[]`), zero `random`/`float`/`complex`/`Decimal`/`Fraction`/`/`/`//`/`%`/`**`/shifts/bitwise ops, exact keyword line audit verified verbatim.
- No root target files (`TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`) were modified; `/tmp/aud6_bc/` deleted; `0` `__pycache__`/`.pyc`; `0` commits/pushes.
