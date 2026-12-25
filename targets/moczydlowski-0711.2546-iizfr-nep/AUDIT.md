# Blind Adversarial Pro Audit — `moczydlowski-0711.2546-iizfr-nep`

**Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the compiled *LMCS* **4**(2:1) (2008) VoR PDF; did not read `notes/` or edit target files).  
**Pass:** 2 (final)  
**Verdict:** **`PASS`**

All Pass-1 blocking issues (`PROOF.md:195` & `TARGET.md:44` classical-vs-intuitionistic term-free model-swap remark and `§5 -> §6` cross-reference; raw `research.tex` / line numbers / `Lemma \ref{liff}` across `TARGET.md`, `PROOF.md`, and `verify.py`; and `verify.py:5` "all 14 rules" docstring mismatch) have been cleanly resolved. The constructive proof (`PROOF.md` §§1–5), compiled *LMCS* **4**(2:1):1–29 (2008) pure diamond-OA VoR provenance, `verify.py` execution (AST-clean), and independent zero-shared-code verification all pass cleanly.

---

## 1. Pass-2 Patch Verification

Verified every Pass-1 fix directly against the updated `TARGET.md`, `PROOF.md`, and `verify.py`:

1. **Term-free side remark accurately scoped (`PROOF.md` §6 L195, `TARGET.md` L46):**
   - `PROOF.md` L195 now restricts the model-swap construction accurately to **classical** models $\mathcal{M} \models \mathrm{IZF}_R^- + \mathrm{LEM}$, explicitly specifying the classical finite guarded case-split translation $\psi \mapsto \psi^*$ (splitting on $u = \emptyset \lor u \neq \emptyset$) so $S_\psi^{\mathcal{M}'} := S_{\psi^*}^{\mathcal{M}}, R_\psi^{\mathcal{M}'} := R_{\psi^*}^{\mathcal{M}}$, concluding $\mathrm{IZF}_R^- \vdash \phi(\bigcup\emptyset) \implies \mathrm{IZF}_R^- + \mathrm{LEM} \vdash \phi(\emptyset)$ (no classical countermodel refutes $\phi(\emptyset)$), and transparently stating as a non-claim that because classical Tarski models are not complete for intuitionistic $\mathrm{IZF}_R^-$, we do not claim to resolve whether a term-free $\phi$ exists in intuitionistic $\mathrm{IZF}_R^-$.
   - `TARGET.md` L46 mirrors this accurately and fixes the section cross-reference to `PROOF.md §6`.
   - `PROOF.md` L181 polished to $(\phi(\emptyset))^M \leftrightarrow \forall z \in M.\ (0, \emptyset) \in_M z \to (1, \emptyset) \in_M z$.
2. **Compiled VoR citations & OA metadata (`TARGET.md`, `PROOF.md`, `verify.py`):**
   - `TARGET.md` frontmatter preserves bare `status: candidate`, adds `vor_url: "https://lmcs.episciences.org/1235/pdf"` and `license: "CC-BY-ND 2.0"`, and replaces all `research.tex` / `Lemma \ref{liff}` references with compiled VoR citations (`Section 7, Corollary 7.3, VoR p. 22`; `Lemma 8.13, VoR p. 27`; `Section 3, VoR p. 4`; `Section 1, VoR p. 1`; `Section 8, Corollary 8.15, VoR p. 27`).
   - `PROOF.md` L10, L187, L195–196 cite **Lemma 8.13 (VoR p. 27)** and compiled *LMCS* **4**(2:1):1–29 (2008) VoR sections/pages.
   - `verify.py` L5–6 cites compiled *LMCS* **4**(2:1):1–29 (2008) VoR pp. 2–3 and accurately states `13 IFOL rules — all rules used; orE omitted`.
3. **Hygiene grep across `TARGET.md`, `PROOF.md`, `verify.py`:** **`HYGIENE_CLEAN`** (0 hits for raw `.tex`, `\ref`, `\label`, `\cite`, line numbers, or raw TeX quotes).

---

## 2. Primary-Source VoR & OA Verification

### Compiled *LMCS* **4**(2:1) (2008) VoR PDF
- **Downloaded & inspected directly:** `https://lmcs.episciences.org/1235/pdf` (resolved from `https://doi.org/10.2168/LMCS-4(2:1)2008`; 29 pages, SHA-256 `2af5a45ba7233936f40c2e09a4386e8c2f0d79e2c884a01c1a6d8be1ace06904`).
- **Venue & OA status:** Pure diamond-OA journal (*Logical Methods in Computer Science*, Vol. **4**(2:1) 2008, pp. 1–29; submitted Jan. 2, 2007, published Apr. 8, 2008; `CC-BY-ND 2.0` on p. 29). Extended journal version of CSL 2006; no paywalled journal extension exists.
- **Exact verbatim open-problem quote (Section 7 *Applications*, remark immediately after Corollary 7.3 (*Numerical Existence Property*), VoR p. 22):**
  > *"This version of NEP differs from the one usually found in the literature, where in the end $\phi(\overline{n})$ is derived. However, $\mathrm{IZF}_R^-$ does not have the Leibniz axiom for the final step. We conjecture that it is the only version which holds in non-extensional set theories. More specifically, we conjecture that there is a term $t$ and formula $\phi$ such that $\mathrm{IZF}_R^- \vdash \phi(t) \land t = \overline{n}$ and $\mathrm{IZF}_R^-$ does not prove $\phi(\overline{n})$."*
  - Verified directly against VoR p. 22 page image (including overline $\overline{n}$): matches `TARGET.md` L28 verbatim.
- **Definitions & theorems verified directly against compiled VoR PDF:**
  - IFOL natural-deduction rules: **Section 2, VoR pp. 2–3**.
  - $\mathrm{IZF}_R$ / $\mathrm{IZF}_R^-$ axioms, mutual induction of formulas and set terms, and abbreviations $0 \equiv \emptyset$, $S(t) \equiv \bigcup\{t, \{t, t\}\}$, $t = u \equiv \forall z.\ z \in t \leftrightarrow z \in u$: **Section 3, VoR pp. 3–4**.
  - $\exists! y.\ \phi(x, y, \vec{f})$ in `REPL` matches $\exists y.\ \phi(x, y, \vec{f}) \land \forall e.\ \phi(x, e, \vec{f}) \to e = y$ (VoR pp. 13, 15, 24).
  - Explicit "term-free" qualification appears ONLY for SEP (**Section 1, VoR p. 1** and **Section 8, Corollary 8.15, VoR p. 27**), confirming $\phi(x) \equiv \forall z.\ x \in z \to (\bigcup\emptyset) \in z$ is a literal instance of the Section 7 conjecture (VoR p. 22).
  - Interpretability $\mathrm{IZF}_R \vdash \psi \iff \mathrm{IZF}_R^- \vdash \psi^T$ ($\bot^T \equiv \bot$): **Lemma 8.13, Section 8, VoR p. 27**.

---

## 3. Adversarial Step-by-Step Mathematical Audit

- **§1 Proof of (1) (`PROOF.md` L17–28) — PASS:** Formal IFOL + `EMPTY`, `UNION`, `INF` derivations (zero `L`) of $\bigcup\emptyset = \emptyset$, $\phi(\bigcup\emptyset)$, their conjunction, and the bonus NEP premise $\exists x \in \omega.\ \phi(x)$ are airtight.
- **§2 Inner Model $M$ in Extensional $\mathrm{IZF}_R$ (`PROOF.md` L32–84) — PASS:** Constructive Kuratowski pairing injectivity (Lemma 1), hereditarily $2$-tagged sets via `isMTC` / `MClosed` / `Closed` using full impredicative `SEP` and `REPL` (Lemma 2(1)–(4), zero LEM/Collection/Choice), and $\in_M$, $=_M$, $\mathrm{eqC}(u)$ are completely airtight.
- **§3 Simultaneous Translation & Lemma 3 (`PROOF.md` L88–137) — PASS:** Well-founded simultaneous induction; $\Gamma_{\bigcup t_1}$ unconditionally tags root $1$ (no case split); $\theta_\psi$ handles non-extensional formulas in `REPL` and stays total when uniqueness fails; `Approx(n, g)` and $\eta(n, Z)$ for $\omega$ verified constructively via `IND` + `INF` (`∀a. a ∉ a`, transitivity of $\omega$ and of every $n \in \omega$, $0 \in S(m)$, $k \in m \to S(k) \in S(m)$, $S(j) \in S(n) \to j \in n$); Lemma 3 and the substitution lemma are airtight.
- **§4 Theorem 4 Soundness (`PROOF.md` L141–175) — PASS:** All 8 axiom schemas (`EMPTY`, `PAIR`, `UNION`, `POWER`, `SEP`, `REPL`, `INF` with $S^M((i, Z)) = (1, \mathrm{Step}(Z))$, and `IND` via the depth-3 Kuratowski 3-conjunct $\Theta(x)$ trick) and all IFOL rules hold constructively in $\mathrm{IZF}_R$.
- **§5 Proof of (2) (`PROOF.md` L179–191) — PASS:** $z_0 = (0, \{(0, \emptyset)\}) \in M$ refutes $(\phi(\emptyset))^M$ in $\mathrm{IZF}_R$, and combining Theorem 4 with **Lemma 8.13 (VoR p. 27)** gives $\mathrm{Con}(\mathrm{IZF}_R^-) \implies \mathrm{IZF}_R^- \nvdash \phi(\emptyset)$.
- **§6 Non-Claims & Scope Notes (`PROOF.md` L193–197) — PASS:** Accurately scoped classical-model remark + transparent non-claims for intuitionistic term-free $\phi$ and general non-extensional set theories.

---

## 4. Computational Verification, AST Audit & Independent Zero-Shared-Code Check

### Target `verify.py` Execution (Pass 2 Re-run, Verbatim Output)
Command: `.venv/bin/python -B -W error -u targets/moczydlowski-0711.2546-iizfr-nep/verify.py` (exit `0`, `0.02s`):
```text
IFOL_PROOFS_OK iizfr_main=True nep_premise=True neg_phi_M_0=True
MODEL_M_OK M1=2 M2=8 eq_M(e0,e1)=True phi_M(e1)=True phi_M(e0)=False
ALL_CHECKS_PASSED
```

### Independent AST Audit of `verify.py` (Pass 2)
- Audited all `544` lines of `verify.py` via Python `ast.walk` for `float`, `complex`, `Decimal`, `Fraction`, `ast.Div`, `ast.FloorDiv`, `eval`, `exec`: **`HITS: []`** (`IMPORTS: ["dataclasses:['dataclass']", "typing:['Dict', 'FrozenSet', 'List', 'Optional', 'Tuple', 'Union', 'Callable']"]`).

### Independent Zero-Shared-Code Verification (`/tmp/audit4_moczydlowski_independent.py`)
Ran standalone zero-shared-code verifier `/tmp/audit4_moczydlowski_independent.py` (pure `int`/`tuple`/`frozenset`/`dict` logic, zero floats/division, `1.63s`, exit `0`):
```text
INDEP_IFOL_14RULES_DEBRUIJN=PASS
INDEP_MODEL_M3_KURATOWSKI=PASS (M2=8, M3=512, tc_M2=20, refuters=128/512)
ALL_INDEPENDENT_MOCZYDLOWSKI_CHECKS_PASSED
```
Specifically verified:
1. Independent de Bruijn 14-rule IFOL checker (including `orE`) verifying $\mathrm{IZF}_R^- \vdash \phi(\bigcup\emptyset) \land (\bigcup\emptyset = \emptyset)$, $\mathrm{IZF}_R^- \vdash \exists x \in \omega.\ \phi(x)$, and $\mathrm{IZF}_R \vdash \neg(\phi(\emptyset))^M$ derived from `EMPTY`, `0 ∈ 1`, `PAIR`, and Kuratowski pairing injectivity.
2. Independent Kuratowski-encoded hereditary $2$-tagged model $M_0 \dots M_3$ ($|M_2| = 8, |M_3| = 512$): exact `isMTC` minimality over all $256$ subsets of $M_2$ (Lemma 2); `EMPTY`, `PAIR`, `UNION`, `POWER`, `SEP` on $M_2 \to M_3$; **non-extensional `REPL`** ($\psi(x, w) \equiv w = \bigcup^M x$, selecting tag $1$ only) over all $512$ elements of $M_3$; explicit Kuratowski `Approx(n, g)` and restriction for $n = 0, 1, 2$; 3-conjunct $\Theta(x)$ `IND` propagation over `tc_M2` (20 sets); all `128/512` refuting witnesses $z \in M_3$; and classical guarded case-split translation on $M \mapsto M'$.

---

## 5. Final Verdict

**`PASS`** — All mathematical proofs, scope notes, compiled VoR primary-source citations, OA provenance, hygiene checks, `verify.py` execution, AST audit, and independent zero-shared-code checks pass cleanly. Ready for Gate 3 independent novelty audit.
