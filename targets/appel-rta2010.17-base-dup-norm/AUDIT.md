# Independent Adversarial Audit: `appel-rta2010.17-base-dup-norm`

- **Auditor:** `audit-5` (blind Pro audit; `notes/` unread)
- **Date:** 2026-12-25
- **Pass 1 Verdict:** `NEEDS_FIX` (false statement in `TARGET.md:25` claiming $\mu$ decreases by $1$ on every step; minor `RTA.2010.17.pdf` shorthand & missing explicit `vor_url`)
- **Pass 2 Verdict:** **`PASS`** (all Pass-1 fixes verified cleanly; core counterexample, proofs, VoR fidelity, and AST-pure verifier are 100% sound and independently verified; ready for Gate 3 by `watch-3`).

---

## 1. Pass-2 Verification of Pass-1 Fixes

Inspected the updated `TARGET.md` and `COUNTEREXAMPLE.md` (`git diff --stat`: 2 files changed, `+6/-5`; `verify.py` and `AUDIT.md` untouched; `- **status:** candidate` preserved):

1. **`TARGET.md:26` ($T_0$ termination measure $\mu$):** Fixed from *"by $1$ on every step"* to *"on every step (by $1$ at the root, and by $2^k \ge 1$ in general, where $k$ is the number of enclosing $f(\cdot)$ contexts; using that $\mathrm{type}(Z) = o \to o \to o$ and $\mathrm{type}(Z\,x) = o \to o$ are both distinct from $\tau_f$)"*. **VERIFIED.**
2. **`TARGET.md:8` (`vor_url`):** Added explicit pure-OA LIPIcs VoR URL (`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2010.17` and direct PDF URL). **VERIFIED.**
3. **Clean VoR citations (`TARGET.md:13,18`, `COUNTEREXAMPLE.md:94`):** All abbreviated `RTA.2010.17.pdf` shorthands replaced with published *RTA 2010* VoR citations (`*RTA 2010*, *LIPIcs* **6**:31`, `*RTA 2010*, p. 31`, `*RTA 2010*, p. 28`); zero raw `\ref{...}`, `\cite{...}`, or `.tex` filenames anywhere. **VERIFIED.**

---

## 2. Primary-Source Verification

Downloaded and inspected all 16 pages of the pure-OA final Version of Record PDF (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol006-rta2010/LIPIcs.RTA.2010.17/LIPIcs.RTA.2010.17.pdf`, `doi:10.4230/LIPIcs.RTA.2010.17`):

- **Bibliographic metadata (VoR p. 1 & p. 16):** Claus Appel, Vincent van Oostrom, and Jakob Grue Simonsen, *Higher-Order (Non-)Modularity*, *Proceedings of the 21st International Conference on Rewriting Techniques and Applications (RTA 2010)*, Edinburgh, July 2010, *LIPIcs* **6**:17–32. License on VoR p. 16 verbatim: *"Creative Commons Attribution Non-Commercial No Derivatives License ... http://creativecommons.org/licenses/by-nc-nd/3.0/"* (`CC-BY-NC-ND 3.0`). No journal extension exists (only the companion Utrecht University *Logic Group Preprint Series* Vol. 284, July 2010).
- **Exact open question (VoR p. 31, PDF p. 15 image, Remark 6.21):**
  > **Remark 6.21.** Since terms of base type are ‘applicatively intert’ it might be possible to lift the non-duplicatingness restriction on variables of base type in Theorem 6.19, by appropriately adapting the component-type size. We leave this to future research.

  Matches `TARGET.md` lines 15–16 and `COUNTEREXAMPLE.md` line 5 verbatim (including `intert` marked `[*sic*]`).
- **Referenced definitions & theorems verified verbatim against VoR:**
  - **Definition 1.1 (p. 18):** pattern LHS for STTRSs = no active meta-variables (no subterm of shape $Z\,t$ for a meta-variable $Z$), and LHS non-empty (not a single variable, p. 29).
  - **Counterexample 2.5 (p. 22):** $\{f\,a\,Z \to f\,(Z\,a)\,Z\}$ and $\{g\,W \to W\}$ with 2-cycle $f\,a\,g \leftrightarrow f\,(g\,a)\,g$ (where the duplicated variable $Z : o \to o$ is higher-order, not base type).
  - **Definitions 6.2, 6.4, 6.7 (pp. 27–28):** $\gamma$-components, component algebra, and component-type size $|C(\vec{\mathbf{t}})| = (\gamma \cdot \#\tau + \#\vec{\mathbf{t}},\; \bar{\gamma} \cdot \#\tau + \#\vec{\mathbf{t}})$ with $\#b = 1$, $\#(\sigma \to \tau) = \#\sigma + 1 + \#\tau$, $\#C(\vec{\mathbf{t}}) = \#\tau + \#\vec{\mathbf{t}}$.
  - **Definition 6.13 (p. 29):** *"A rewrite rule is non-duplicating if no free (meta-)variable occurs more often in its right-hand side than in its left-hand side."*
  - **Theorem 6.18 (p. 30):** *"Termination is modular for non-duplicating pattern STTRSs."*
  - **Theorem 6.19 (p. 31):** *"Normalisation is modular for non-duplicating pattern STTRSs."*
  - **Remark 5.2 (p. 26) & Table 1 (p. 18):** Non-claims in `COUNTEREXAMPLE.md` §4 match the paper accurately.

---

## 3. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

Every mathematical step in `COUNTEREXAMPLE.md` was verified adversarially and holds without gaps:

1. **STTRS well-formedness & hypotheses (§1–§2 items 1–4):**
   - Over single base type $o$ and $\tau_f := o \to (o \to o \to o) \to o$:
     - $T_0 = (\{f : \tau_f\},\; \{f\,x\,Z \to Z\,x\,x\})$ ($x : o$ duplicated $1 \to 2$; $Z : o \to o \to o$ linear $1 \to 1$).
     - $T_1 = (\{g : \tau_f \to o,\, h : o \to o \to o\},\; \{h\,(g\,F)\,X \to F\,X\,h\})$ ($F : \tau_f$, $X : o$, strictly linear $1 \to 1$).
   - $\Sigma_0 \cap \Sigma_1 = \emptyset$; both rules are well-typed with LHS and RHS of base type $o$, non-variable LHS, pattern LHS (Definition 1.1: zero active variables), left-linear, non-collapsing, non-erasing ($\mathrm{FV}(l) = \mathrm{FV}(r)$), and overlap-free (verified by full applicative unification across all non-variable subterms of $R_0$, $R_1$, and $R_0 \cup R_1$: `0` overlaps), hence orthogonal and confluent.
   - Simple typing uses arbitrary finite simple types ($\mathrm{ord}(h) = 1$, $\mathrm{ord}(f) = 2$, $\mathrm{ord}(g) = 3$), fully permitted by Yamada's STTRS definition [28] and Appel–van Oostrom–Simonsen (2010). Optional inert constants $a : o \in \Sigma_0$, $b : o \in \Sigma_1$ make base-type ground terms non-empty in both signatures without affecting any step.

2. **Termination of $T_0$ on all open simply typed $\Sigma_0$-terms (§2 item 5):**
   - $\mu(v) = 1$, $\mu(f) = 1$ (and $\mu(a) = 1$), $\mu(f\,t) = 2\mu(t) + 1$, $\mu(t_1\,t_2) = \mu(t_1) + \mu(t_2)$ ($t_1 \not\equiv f$) maps all simply typed $\Sigma_0$-terms (with free variables of arbitrary simple types) into $\mathbb{N}_{>0}$.
   - **Root step:** $t = (f\,u)\,w \to_{R_0} (w\,u)\,u = s$. Since $f\,u$ and $w\,u$ are applications, neither equals $f$. Crucially, $\mathrm{type}(w) = o \to o \to o \neq \tau_f = \mathrm{type}(f)$, so $w \not\equiv f$ by simple typing (untyped, $f\,f\,f \to_{R_0} f\,f\,f$ would self-loop). Thus $\mu(t) = 2\mu(u) + \mu(w) + 1 = \mu(s) + 1 > \mu(s)$.
   - **Right congruence ($t_1\,u \to t_1\,u'$):** strict monotonicity in both branches ($2\mu(u) + 1 > 2\mu(u') + 1$ if $t_1 \equiv f$; $\mu(t_1) + \mu(u) > \mu(t_1) + \mu(u')$ if $t_1 \not\equiv f$).
   - **Left congruence ($u\,t_2 \to u'\,t_2$):** $u \not\equiv f$ (since $f$ is an $R_0$-normal form) and $u' \not\equiv f$ (every $R_0$-reduct is an application), so $\mu(u\,t_2) = \mu(u) + \mu(t_2) > \mu(u') + \mu(t_2) = \mu(u'\,t_2)$.
   - Thus every $R_0$-step strictly decreases $\mu$ (by $2^k \ge 1$ inside $k$ enclosing $f(\cdot)$ contexts), proving $T_0$ is terminating and normalising.

3. **Termination of $T_1$ on all open simply typed $\Sigma_1$-terms (§2 item 6):**
   - $\#_g(t)$ is strictly additive and drops by exactly $1$ on every $R_1$-step, proving $T_1$ is terminating and normalising.

4. **Non-normalisable 2-cycle in $T_0 \oplus T_1$ (§3):**
   - $M = f\,(g\,f)\,h : o$ and $N = h\,(g\,f)\,(g\,f) : o$ are distinct closed well-typed terms of base type $o$.
   - Exhaustive subterm inspection confirms $M$ has unique one-step reduct $N$ (root $R_0$) and $N$ has unique one-step reduct $M$ (root $R_1$).
   - Thus $M$ has no normal form, refuting modularity of normalisation (and termination) for pattern STTRSs with base-type duplication lifted.

5. **Component-type size calculation (§4):**
   - Under Definition 6.4, $\mathbf{M} = (f\,\blacksquare\,\blacksquare)((g\,\square)(f),\, h)$ and $\mathbf{N} = (h\,(g\,\square)\,(g\,\square))(f,\, f)$.
   - Under Definition 6.7 with $\#o = 0$: $|M| = (6, 6) < (8, 8) = |N|$ (and under unmodified Definition 6.7 with $\#o = 1$: $|M| = (15, 16) < (19, 18) = |N|$). Independently verified against paper Examples 6.8, 6.10, and 6.12.

---

## 4. Machine Verification Receipts (Pass 2 Re-run)

### 4.1 Target `verify.py`

Command: `.venv/bin/python -B -W error -u targets/appel-rta2010.17-base-dup-norm/verify.py` (Exit `0`).
`COUNTEREXAMPLE.md` §4 accurately describes what `verify.py` executes.

Verbatim stdout:
```text
RULE_PROPS_OK ord_f=2 ord_g=3 ord_h=1
CYCLE_OK M->N->M unique=True comp_size_base0_M=(6, 6)_N=(8, 8)
GROUND_CONST_VARIANT_OK
T0_MEASURE_OK terms=225 steps=57 root_checks=15
T1_MEASURE_OK terms=740 steps=44
SANITY_C25_OK
AST_CLEAN lines=497
ALL_CHECKS_PASSED
```

### 4.2 Independent Zero-Shared-Code Verifier (`/tmp/audit_appel.py`)

Independently implemented from scratch (distinct dataclass AST, unification overlap checker, explicit Definition 6.4/6.7 component-tree evaluator verified on paper Examples 6.8/6.10/6.12, full AST audit of `verify.py` for zero `float`/`complex`/`ast.Div`/`ast.FloorDiv`/`eval`/`exec`/`compile`/`__import__`, leftover TeX scan, and open-term enumeration including higher-order variables of types $\tau_f$, $o \to \tau_f$, and $\tau_f \to (o \to o \to o)$).

Command: `.venv/bin/python -B -W error -u /tmp/audit_appel.py` (Exit `0`).

Verbatim stdout:
```text
INDEP_AST_CLEAN lines=497
LEFTOVER_TEX_HITS=0
PAPER_DEF67_EXAMPLES_OK
ORTHOGONALITY_AND_HYPOTHESES_OK overlaps=0
CYCLE_AND_COMP_SIZE_OK base1=((15, 16)->(19, 18)) base0=((6, 6)->(8, 8))
UNTYPED_SELF_LOOP_CONFIRMED fff->fff
T0_INDEP_OK terms=299 steps=68 observed_drops=[1, 2] explicit_drops=(2,4)
T1_INDEP_OK terms=957 steps=48 observed_drops=[1]
INDEP_AUDIT_ALL_OK
```

---

## 5. Final Verdict

**`PASS`** — ready for independent Gate 3 novelty audit by `watch-3` (excluding `watch-4`).
