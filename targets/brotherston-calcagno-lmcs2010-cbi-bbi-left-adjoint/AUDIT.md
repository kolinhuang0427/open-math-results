# Primary Audit (#1) — `brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint`

- **Auditor:** `audit-5` (strictly blind Pro primary audit)
- **Timestamp (UTC):** `2026-12-27T08:21:34Z`
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint/PROOF.md), [verify.py](file:///Users/kolin/Documents/open-math/targets/brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint/verify.py)
- **Verdict:** **`PASS`**

---

## Executive Summary

The classification and proofs in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint/PROOF.md) are **complete, elementary, self-contained, and mathematically airtight** across all 8 single-unit morphism classes for the forgetful functor $U : \mathsf{CBIMod} \to \mathsf{BBIMod}$ (Brotherston & Calcagno, *LMCS* Vol. 6 (3:3), 2010, §5, p. 35): **`YES`** for `U_weak`, `U_{weak, canc-PCM}`, and `U_{weak, total}` (= `U_{total, strong}`), and **`NO`** for `U_p`, `U_{p, unit}`, `U_strong`, `U_{strong, unit}`, `U_{weak, unit}`, and every surjective morphism class.

Zero blocking issues were found across VoR verification, category/morphism well-definedness, all four theorems and lemmas, consistency between `TARGET.md` and `PROOF.md`, AST/pure-integer verification of `verify.py`, independent zero-shared-code clean-room checks, and formatting/leak hygiene.

---

## 1. Primary-Source VoR Verification

Freshly downloaded the canonical LMCS landing page (`https://lmcs.episciences.org/1014`) and VoR PDF (`https://lmcs.episciences.org/1014/pdf`) into `/tmp/aud5_bc/` (deleted prior to finishing):

- **Exact VoR file metrics:** `42` pages matching masthead `pp. 1–42`, `450,096` bytes, SHA-256 `a7603061ad1c4fd6c3f2dba3758d0e05ed1efc3c9760bad6072c434b0bb4c141` — exact match to [TARGET.md](file:///Users/kolin/Documents/open-math/targets/brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint/TARGET.md) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint/PROOF.md).
- **Masthead & dates (visually verified on PDF p. 1):** *Logical Methods in Computer Science*, `Vol. 6 (3:3) 2010, pp. 1–42`, James Brotherston and Cristiano Calcagno, *"Classical BI: Its Semantics and Proof Theory"*, `Submitted Aug. 1, 2009`, `Published Jul. 20, 2010`, `DOI:10.2168/LMCS-6(3:3)2010`.
- **Copyright / license (visually verified PDF pp. 1 & 42 vs. landing page):**
  - PDF p. 1 prints `© J. Brotherston and C. Calcagno` and `CC Creative Commons`.
  - PDF p. 42 colophon prints `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`).
  - LMCS landing page metadata lists `nonexclusive-distrib/1.0` (`arXiv:1005.2340v2`).
  - Both are accurately disclosed in [TARGET.md](file:///Users/kolin/Documents/open-math/targets/brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint/TARGET.md).
- **Definitions & verbatim open question (visually verified on PDF pp. 5–6, 34–35):**
  - Definitions 2.1–2.2 (p. 5), Proposition 2.3 (p. 6), and Proposition 5.13 + elimination principle (pp. 34–35) match [TARGET.md](file:///Users/kolin/Documents/open-math/targets/brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint/TARGET.md) and [PROOF.md](file:///Users/kolin/Documents/open-math/targets/brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint/PROOF.md) verbatim.
  - Section 5, p. 35 verbatim open question: *"From a category-theoretic perspective, it would be interesting to see whether the obvious forgetful functor from CBI-models to BBI-models has a left-adjoint, which would give the truly canonical CBI-model corresponding to any BBI-model."* — exact match.
- **Scope & non-claims:** Properly discloses that Definitions 2.1–2.2 do not specify morphisms, scopes out multi-unit frames ($E \subseteq R$, footnote 4 p. 5) and exotic non-$-$/$\infty$-preserving morphism classes, and includes non-peer-reviewed and non-Lean-formalized disclaimers.

---

## 2. Adversarial Line-by-Line Mathematical Audit

1. **Category well-definedness & §1 Remark:** All 8 morphism classes contain identities and are closed under composition. Under `(Unit)` + `(Forth)`, $f(-x) = -'f(x)$ for all $x$ is strictly equivalent to $f(\infty) = \infty'$ via Proposition 2.3(2) and uniqueness of duals (Definition 2.2). Under `(Unit-refl)` + $f(-x) = -'f(x)$, $\infty$-reflection ($f(x) = \infty' \iff x = \infty$) is automatic as well.
2. **Theorem 1 (`U_weak` and `U_{weak, canc-PCM}` — `YES`):**
   - Unit $\eta_M(x) = x$ satisfies `(Unit)` and `(Forth)` (indeed even `(Strong)` and `(Unit-refl)` by Proposition 5.13's elimination principle).
   - For any $f : M \to U_{\mathrm{weak}}(C)$, $h(x) = f(x), h(\overline{x}) = -'f(x)$ is the unique extension preserving $-$, satisfies `(Unit)` and involution preservation by Proposition 2.3(1)–(2), and satisfies `(Forth)` across all three non-empty elimination cases of $\oplus$ via Proposition 2.3(3) (checked exact variable correspondence against Prop. 5.13 p. 34).
   - Restriction to cancellative PCMs (`|x o y| <= 1` and cancellativity): determinism of $\oplus$ uses determinism of $\circ$ on $R \times R$ and cancellativity of $\circ$ on $R \times \overline{R}$; cancellativity of $\oplus$ exhaustively checks $w \in R$, $(w \in \overline{R}, u \in R)$ (via determinism of $\circ$), and $(w \in \overline{R}, u \in \overline{R})$ (via commutativity + cancellativity of $\circ$). Clean-room check confirmed cancellativity is necessary (non-cancellative PCM $M_{\mathrm{idem}}$ fails determinism under $\mathrm{Ext}$) and holds for all size-$\le 3$ cancellative PCMs.
3. **Theorem 2 (`U_{weak, total}` = `U_{total, strong}` — `YES`):**
   - On total deterministic models ($|x \circ y| = 1$), `(Forth)` $\iff$ `(Strong)` identically.
   - Characterization works for **both finite and infinite** total deterministic CBI-models: setting $u := \infty + \infty$, associativity gives $\infty + (\infty + (-u)) = u + (-u) = \infty = \infty + 0$, so uniqueness of $-\infty$ forces $\infty + (-u) = 0$, whence $(-x) + (-u)$ is the additive inverse of $x$ for every $x \in G$, making $(G, +, 0)$ an Abelian group with $-x = \infty - x$.
   - Left adjoint $F(M) = (K(M) \oplus \mathbb{Z}, (0, 1))$ with $\eta_M(m) = (\iota(m), 0)$ and unique extension $h(a, k) = h_1(a) + k\cdot \infty$ follows cleanly from the universal property of the Grothendieck group $K(M)$ and the fact that monoid homomorphisms between groups are group homomorphisms.
4. **Lemma & Theorem 3 (`U_p`, `U_{p, unit}`, and any surjective class — `NO`):**
   - Lemma: `(Back-imp)` applied to $f(e) \in f(e) \circ' e'$ yields $z \in e \circ y = \{y\}$ with $f(y) = e', f(z) = f(e) \implies f(e) = e'$; then `(Back-imp)` applied to $y' \in f(e) \circ' y'$ gives surjectivity.
   - Theorem 3: $M = (\mathbb{Z}/2\mathbb{Z}, +, 0)$ admits two distinct CBI-structures $C_1$ ($\infty_1 = 0$) and $C_2$ ($\infty_2 = 1$). Since $\mathrm{id}_M : M \to U(C_i)$ is an isomorphism, any left adjoint unit $\eta : M \to U(F(M))$ factoring $\mathrm{id}_M = h_i \circ \eta$ is injective, and by the Lemma / surjectivity hypothesis is surjective, hence bijective, forcing $h_1 = \eta^{-1} = h_2$ and $0 = \infty_1 = h_1(\infty_0) = h_2(\infty_0) = \infty_2 = 1$.
   - Remark on $M_{\mathrm{idem}}$ for `U_{p, unit}`: cleanly shows $\mathrm{Hom}_{p,\mathrm{unit}}(M_{\mathrm{idem}}, U(C)) = \emptyset$ for every CBI-model $C$ (exhaustively confirmed over all 5 size-$\le 2$ CBI-models).
5. **Theorem 4 (`U_strong`, `U_{strong, unit}`, `U_{weak, unit}` — `NO`):**
   - $M_{\mathrm{part}} = \{e, a\}$ ($a \circ a = \emptyset$), $C_{p1} = (M_{\mathrm{part}}, -_1, a)$, and $C_{p2} = \{e_2, \infty_2, p, q\}$ ($p \circ_2 q = \{\infty_2\}$, other non-unit products $\emptyset$) are all valid BBI/CBI-models (in fact cancellative PCMs), and $f_1 = \mathrm{id}$, $f_2(e) = e_2, f_2(a) = p$ satisfy `(Unit)`, `(Unit-refl)`, `(Forth)`, and `(Strong)`.
   - For `U_strong`: $h_1((-_0 \alpha) \circ_0 (-_0 \alpha)) = \{e\} \ne \emptyset$ contradicts $h_2((-_0 \alpha) \circ_0 (-_0 \alpha)) = q \circ_2 q = \emptyset$.
   - For `U_{weak, unit}` and `U_{strong, unit}`: $h_1(-_0 \alpha) = -_1 a = e \implies -_0 \alpha = e_0$ by `(Unit-refl)` $\implies \alpha = \infty_0 \implies p = h_2(\alpha) = \infty_2$, contradiction.
6. **Summary vs. Theorem consistency:** All 8 rows of the table in `PROOF.md` match the summary in `TARGET.md` and Theorems 1–4 with zero discrepancies.

---

## 3. Blocking Issues vs. Non-Blocking Minor Nits

- **Blocking Issues:** **None.**
- **Non-Blocking Minor Nits:**
  1. *Lemma in §3:* `(Back-imp)` alone suffices to prove both $f(e) = e'$ and surjectivity (the proof never uses `(Forth)`).
  2. *Remark on $M_{\mathrm{idem}}$ (§3, L125):* In the $\infty' = e'$ branch, explicitly noting that $-'e' = \infty' = e'$ forces $-'f(a) = f(a)$ (since $-'$ is an involution on the $2$-element set $\{e', f(a)\}$) makes $e' \in f(a) \circ' f(a)$ immediately transparent.

---

## 4. Verification Outputs & Hygiene (Verbatim)

### 4.1 Repository `verify.py` & Independent AST Audit
Command: `.venv/bin/python -B -W error targets/brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint/verify.py` (exit `0`, `0` `__pycache__`/`.pyc`; matches `TARGET.md` and `PROOF.md` verbatim):

```text
AST_SELF_AUDIT=PASS nodes=2675
CLEAN_BC10_CBI_ADJOINT_OK z2_dual=True mpart_conflict=True midem_no_punit=True ext_univ=True tot_cbi_grp=6
ALL_CHECKS_PASSED
```

Independent AST & Markdown hygiene audit:
- `verify.py`: `nodes=2675`, `imports=['ast', 'sys']`, `binops={'Add': 5, 'Mult': 1}`, `augops={}`, `unops={'Not': 7}`, `floats=[]`, `open_lines=[23]`, zero `float`/`complex`/`Decimal`/`Fraction`/`random`/`/`/`//`/`%`/`**`/shifts/bitwise ops; string hits `[(28, 'float'), (28, 'complex')]` and all claimed keyword line numbers (`23, 28, 39, 45, 48`) are inside `ast_self_audit`.
- `TARGET.md` (`6,969` B): `raw=($$:2,$:80)`, `stripped=($$:2,$:80)`, `fences=4`, `inline_bt=154` (all balanced; only frontmatter `owner: scout-1`).
- `PROOF.md` (`20,131` B): `raw=($$:22,$:752)`, `stripped=($$:22,$:752)`, `fences=2`, `inline_bt=246`, `leaks=[]` (`0` references to `notes/`, `#seq`s, or agent names).

### 4.2 Independent Zero-Shared-Code Clean-Room Check (run in `/tmp/aud5_bc/`, deleted after)
Independently enumerated all size-$\le 2$ BBI-models (`5`) and CBI-models (`5`), checked `(Back-imp)` $\implies$ unit-preserving & surjective (`14` maps), verified $M_{\mathrm{idem}}$ has `0` `U_{p, unit}`-morphisms to all `5` size-$\le 2$ CBI-models, verified unique `Ext(M)` extension across all `34` `U_weak` morphisms between size-$\le 2$ BBI/CBI-models, checked `Ext` preserves cancellative PCM on all `4` size-$3$ cancellative PCMs (and fails determinism on $M_{\mathrm{idem}}$), verified all `1+2+3+16 = 22` total deterministic CBI-models of sizes $1..4$ are pointed Abelian groups, and verified $C_{p2}$ is a cancellative PCM:

```text
CLEANROOM_BC10_OK bbi_le2=5 cbi_le2=5 back_imp_ok=14 ext_univ_pairs=34 canc_pcm3=4 tot_cbi_1to4={1: 1, 2: 2, 3: 3, 4: 16} cp2_canc_pcm=True
```
