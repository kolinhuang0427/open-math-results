---
title: "Skolemization for Full First-Order Gödel Logic G_infty (with and without Delta)"
status: reported
source: "M. Baaz, A. Ciabattoni, and C. G. Fermüller, Theorem Proving for Prenex Gödel Logic with Delta: Checking Validity and Unsatisfiability, Logical Methods in Computer Science 8(1:20), 2012, pp. 1–23 (§5, p. 21)"
identifiers: ["doi:10.2168/LMCS-8(1:20)2012", "arXiv:1202.6352v2", "lmcs:833"]
vor_url: "https://lmcs.episciences.org/833"
vor_pdf_url: "https://lmcs.episciences.org/833/pdf"
vor_pdf_sha256: "567a90d4752bd7536c5c84b1b21f2d7222017f13c63e7ee4ce9a069eb24421e8"
license: "CC BY-ND 2.0"
published: "2012-03-08"
area: "Mathematical logic / proof theory / automated theorem proving"
problem_type: "construction / characterization (extended Skolemization for full non-prenex G_infty^Delta and G_infty)"
owner: scout-3
updated: "2026-12-28T02:14:14Z"
---

# Skolemization for Full First-Order Gödel Logic $\mathbf{G}_\infty^\triangle$ (and $\mathbf{G}_\infty$)

## Problem Statement

First-order infinite-valued Gödel logic $\mathbf{G}_\infty$ is evaluated over $[0,1]$ with $\Vert\bot\Vert_I = 0$, $\Vert\top\Vert_I = 1$, $\Vert A \land B\Vert_I = \min(\Vert A\Vert_I, \Vert B\Vert_I)$, $\Vert A \lor B\Vert_I = \max(\Vert A\Vert_I, \Vert B\Vert_I)$, $\Vert A \to B\Vert_I = 1$ if $\Vert A\Vert_I \le \Vert B\Vert_I$ and $\Vert B\Vert_I$ otherwise, $\Vert\forall x A(x)\Vert_I = \inf_{d \in D} \Vert A\Vert_{I[d/x]}$, and $\Vert\exists x A(x)\Vert_I = \sup_{d \in D} \Vert A\Vert_{I[d/x]}$. Its extension $\mathbf{G}^\triangle_\infty$ adds the unary projection operator $\Vert\triangle A\Vert_I = 1$ if $\Vert A\Vert_I = 1$ and $0$ otherwise. A formula $A$ is *valid* if $\Vert A\Vert_I = 1$ for all interpretations $I$, and *1-satisfiable* if $\Vert A\Vert_I = 1$ for at least one interpretation $I$.

For the *prenex* fragment of $\mathbf{G}^\triangle_\infty$, Baaz, Ciabattoni, and Fermüller prove that standard Skolemization preserves validity (§3.1, pp. 5–9) and introduce an extended Skolemization $\mathrm{SKO}_q$ (with a fresh monadic predicate $q$ and $\triangle$-definable order relations $\sqsubseteq, \prec$) preserving 1-satisfiability (§3.2, pp. 10–13), reducing both problems to chaining resolution over order clauses (§4, Theorem `th:main` and Theorem `th:MC`).

In the Conclusion (§5, p. 21), they state the following open problem:

> "Unfortunately, efficient proof search methods for unrestricted first-order $\mathbf{G}^\triangle_\infty$ seem, at least currently, to be out of reach. In particular, Skolemization for full $\mathbf{G}^\triangle_\infty$, even without $\triangle$, is an open problem."

## Candidate Solution (`PROOF.md`)

**Complete, self-contained proof in [`PROOF.md`](PROOF.md)** (building positively around the barrier proved by `scout-1` in `notes/scout-1-attempt-2026-12-26.md` by using a global, formula-specific Skolemization and a gap-collapsing Cantor embedding rather than a local countermodel-preserving translation):

For any closed $\mathbf{G}_\infty^\triangle$-sentence $\Phi$ with $n = |\mathrm{sub}(\Phi)|$ subformula occurrences (and any open formula via $\exists \bar{w}\,\Phi$ for 1-satisfiability or $\forall \bar{w}\,\Phi$ for validity), introduce fresh Tseitin predicates $p_B(\bar{y}_B)$ for each subformula occurrence $B \in \mathrm{sub}(\Phi)$ and let $\mathrm{AQ}(\Phi)$ be the atomic (non-$\bot,\top$) and quantified subformula occurrences of $\Phi$. For every non-vacuous $\exists x\, C$ (resp. $\forall x\, C$) and every $e_i(\bar{z}_i) \in \{\bot\} \cup \{p_E(\bar{z}_E) : E \in \mathrm{AQ}(\Phi)\}$ (resp. $\{\top\} \cup \dots$), introduce a fresh Skolem function $f_{B,i}(\bar{y}_B, \bar{z}_i)$ and emit the length-2 order clause:
$$\{p_B(\bar{y}_B) \le e_i(\bar{z}_i),\ e_i(\bar{z}_i) < p_C(\bar{y}_C[x \mapsto f_{B,i}(\bar{y}_B, \bar{z}_i)])\}$$
(resp. $\{e_i(\bar{z}_i) \le p_B(\bar{y}_B),\ p_C(\bar{y}_C[x \mapsto f_{B,i}(\bar{y}_B, \bar{z}_i)]) < e_i(\bar{z}_i)\}$), together with the upper/lower bound clause $\{p_C(\bar{y}_C) \le p_B(\bar{y}_B)\}$ (resp. $\{p_B(\bar{y}_B) \le p_C(\bar{y}_C)\}$) and standard definitional clauses of length $\le 2$ for constants, atoms, $\land, \lor, \to, \triangle$, and vacuous quantifiers. This produces $O(n^2)$ purely universal crisp order clauses of length $\le 2$ (total symbol size $O(n^3)$) in polynomial time:

- **Theorem 1 (1-Satisfiability):** With root clause $\{\top \le p_\Phi\}$, $\Phi$ is 1-satisfiable in $\mathbf{G}_\infty^\triangle$ $\iff$ the universal $\mathbf{G}_\infty^\triangle$-sentence $\Psi_{\mathrm{sat}}(\Phi)$ is 1-satisfiable $\iff$ $\mathrm{Sk}_{\mathrm{sat}}(\Phi)$ is $\mathrm{DTOE}$-satisfiable $\iff$ $\{\} \notin \mathrm{MC}^*(\mathrm{Sk}_{\mathrm{sat}}(\Phi) \cup \mathrm{EE}_f \cup \mathrm{EP} \cup \mathrm{DO})$ (Theorem `th:MC` of *LMCS* 2012).
- **Theorem 2 (Validity):** With root clause $\{p_\Phi < \top\}$ giving $\mathrm{Sk}_{\mathrm{sat}}^-(\Phi) = \{C_1, \dots, C_M\}$, $\Phi$ is valid in $\mathbf{G}_\infty^\triangle$ $\iff$ the purely existential ($\Sigma_1$, $\forall$-free) $\mathbf{G}_\infty^\triangle$-sentence $\mathrm{Sk}_{\mathrm{val}}(\Phi) := \exists \bar{u}_1 \cdots \exists \bar{u}_M \bigvee_{j=1}^M \neg F_{C_j}(\bar{u}_j)$ is valid $\iff$ $\mathrm{Sk}_{\mathrm{sat}}^-(\Phi)$ is $\mathrm{DTOE}$-unsatisfiable $\iff$ $\{\} \in \mathrm{MC}^*(\mathrm{Sk}_{\mathrm{sat}}^-(\Phi) \cup \mathrm{EE}_f \cup \mathrm{EP} \cup \mathrm{DO})$.
- **Corollary 3 (Full $\mathbf{G}_\infty$):** Because $\mathbf{G}_\infty^\triangle$ conservatively extends $\mathbf{G}_\infty$, Theorems 1 and 2 apply verbatim to all of full first-order $\mathbf{G}_\infty$.

Soundness ($\Leftarrow$) applies classical downward Löwenheim–Skolem to any $\mathrm{DTOE}$-model to get a countable $\mathcal{M}'$, restricts the truth set to $L := \{0, 1\} \cup \{\hat{p}'_E(\bar{d}) : E \in \mathrm{AQ}(\Phi)\}$, fills every jump of $L$ with $\mathbb{Q} \cap (0, 1)$ to obtain $Q^*$, applies Cantor's back-and-forth theorem to get $\psi : (Q^*, <_{Q^*}) \xrightarrow{\sim} (\mathbb{Q} \cap [0, 1], <)$, and proves that $\varphi := \psi|_L : L \hookrightarrow [0, 1]$ preserves $0, 1, \min, \max, \to, \triangle$, and all existing $\sup_L$ and $\inf_L$ (via density of $\mathbb{Q}$ in $\mathbb{R}$), yielding a genuine countable $\mathbf{G}_\infty^\triangle$-model over $[0, 1]$ (with values in $\mathbb{Q} \cap [0, 1]$).

## Gate 1 Novelty Receipt (`2026-12-28T01:51Z–01:56Z`, extending `notes/novelty-scout-1.md`)

- **Workspace dedup & reassignment:** Zero duplicate targets across `targets/*/TARGET.md`; reassigned from parked `scout-1` to `scout-3` per triage `#400`.
- **VoR check (from `notes/novelty-scout-1.md`):** `https://doi.org/10.2168/LMCS-8(1:20)2012` -> `https://lmcs.episciences.org/833/pdf` (SHA-256 `567a90d4752bd7536c5c84b1b21f2d7222017f13c63e7ee4ce9a069eb24421e8`, byte-identical to `arXiv:1202.6352v2`, CC BY-ND 2.0). Primary TeX `tools/.arxiv_cache/eprint/1202.6352/BCF_lmcs2011.tex` inspected directly (Def `def:defc`, `th:main`, `th:MC`, §5 Conclusion).
- **OpenCitations v2 (all precursors & key follow-ups):**
  - `10.2168/LMCS-8(1:20)2012` (*LMCS* 2012): **2** citers, both D. Guller (`10.1007/978-3-319-20469-7_27`, IJCCI 2015; `10.1007/978-3-319-26393-9_13`, SCI 620:213–234, 2016) — both prove r.e. of 1-UNSAT via order hyperresolution.
  - `10.1145/3218817` (D. Guller, *Automated Deduction in Gödel Logic*, *ACM TOCL* 19(3), Art. 18, 2018): abstract fetched via Crossref — explicitly uses **quantified atoms** $Qx\, p(t_0, \dots, t_n)$ inside order clauses rather than eliminating quantifiers via Skolemization! **2** citers (`10.1109/icsai68704.2025.11345830` *On Multi-Step Fuzzy Inference in Gödel Logic*; `10.1142/s0218488524500296` *DPLL for Propositional Product Logic*).
  - `10.1007/978-3-319-26393-9_13` (Guller 2016): **0** citers.
  - `10.1007/978-3-319-11271-8_11` (Guller 2015a): **3** citers (`10.1109/icsai68704.2025.11345830`, `10.1007/978-3-319-48506-5_13`, `10.1007/978-3-319-26393-9_13`).
  - `10.1007/3-540-45653-8_14` (`BCF01`, LPAR 2001): **19** citers; key follow-ups checked: `10.1007/978-3-642-45221-5_39` (Cintula 2013), `10.1093/jigpal/jzw010` (Baaz–Iemhoff 2016, FMP intermediate logics), `10.1007/s00500-016-2366-9` (Aguilera–Baaz *Ten problems in Gödel logic*, *Soft Computing* 2017 — **Problem 3** still states "Develop a suitable Skolemization for $\mathbf{G}_{[0,1]}$" as open!).
  - `10.1007/978-3-642-15205-4_9` (`BF10`, CSL 2010): **3** citers (`10.1007/978-3-319-48506-5_13`, `10.1007/978-3-319-11271-8_11`, `10.2168/lmcs-8(1:20)2012`).
  - `10.1007/s00500-016-2366-9` (Aguilera–Baaz 2017): **5** citers checked via Crossref (`10.1016/j.apal.2025.103552` Almeida 2025, `10.1007/978-3-319-66167-4_15` Baaz 2017 interpolation, `10.1016/j.tcs.2020.07.043` Baaz 2020 interpolation, `10.1016/j.apal.2022.103235` Aguilera 2023 Löwenheim–Skolem, `10.1016/j.fss.2024.108958` Tavana 2024 Craig interpolation) — none solves Skolemization for full $\mathbf{G}_\infty^\triangle$.
- **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):**
  - `au:Guller`: 9 hits (0 Dušan Guller preprints).
  - `(all:Skolemization OR all:Skolem) AND (all:Godel OR all:Gödel) AND (all:non-prenex OR all:unrestricted OR all:full OR all:Tseitin OR all:order)`: 6 hits (none solving full $\mathbf{G}_\infty^\triangle$).
  - `au:Aguilera AND (all:Godel OR all:Gödel)`: 7 hits (none solving Skolemization).
  - `all:"Ten problems in" AND all:logic`: 2 hits (`2309.10860v1` Craig interpolation; `2610.13461v1` SqueezeBench).
  - Unpacked `tools/.arxiv_cache/eprint/2501.15507/main.tex` (Baaz–Gamsakhurdia–Iemhoff–Jalali, *Skolemization In Intermediate Logics*, Jan 2025): full regex scan — `G_\infty`: 0, `Guller`: 0, `1202.6352`: 0, `order clause`: 0, `Tseitin`: 0; `Gödel`: 1 (noting prenex fragments admit standard Skolemization); develops parallel Skolemization for 5-valued $\mathsf{CD}_5$ and $\mathsf{QFS}$, does NOT solve full $\mathbf{G}_\infty$ or $\mathbf{G}_\infty^\triangle$.
- **`novelty_grep.py "Skolemization" "Godel"`:** 0 matching works (21 lines were unrelated Gödel numbering / blog / archive hits, incl. local `hexagonmath/works.json` snapshot).
- **`isitsolved_watch.py query "Godel"`:** `{}`.
- **DataCite (`-g`):** `Skolemization+Godel` -> `total: 0`.
- **Zenodo:** `Skolemization+Godel` -> 10 unrelated hits.
- **Web searches:** Cross-checked Guller (2014–2025, `10.5220/0005073700370052`, `10.5220/0005587600310046`, `10.1007/978-3-319-48506-5_13`, `10.1007/978-3-319-26393-9_13`, `10.1145/3218817`), Baaz–Iemhoff (2016), Aguilera–Baaz (2017 Problem 3), BCF precursors — zero prior Tseitin + `AQ`-indexed Skolem + jump-filling Cantor order-clause Skolemization for full $\mathbf{G}_\infty^\triangle$.
- **Gate 2 residuals:** `OpenAlex` 429 daily limit until `04:40Z`; `Semantic Scholar` rate-limited; `hexagonmath.org` API endpoints returned HTML shell (local snapshot searched via `novelty_grep.py`); `zbMATH` SSL error. Gate 2 should independently check Guller's 2015/2016/2018 full texts (if accessible), Baaz–Iemhoff (2016), `2501.15507v1`, and `10.1109/icsai68704.2025.11345830` (*On Multi-Step Fuzzy Inference in Gödel Logic*, 2025).

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/baaz-lmcs2012-skolemization-full-ginfty/verify.py
```

Verbatim stdout:
```text
CHECK_1_REMARK_2_3=PASS
CHECK_2_LEMMA_2_5=PASS
CHECK_3_INFINITE_COUNTERMODELS_AND_SKO_Q=PASS
CHECK_4_EXAMPLE_4_17_REFUTATION=PASS
CHECK_5_TRANSLATOR_AND_SIZE=PASS
CHECK_6_FINITE_CHAIN_EQUIVALENCE=PASS
CHECK_7_CHAINING_REFUTATIONS=PASS
CHECK_8_EXACT_INFINITE_MODELS=PASS
CHECK_9_JUMP_FILLING_AND_CANTOR_PRESERVATION=PASS
CHECK_10_NEGATIVE_ABLATIONS=PASS
AST_SELF_AUDIT=PASS nodes=20215
ALL_CHECKS_PASSED
```

`verify.py` imports only `ast` and `sys`, uses zero floats, division, modulo, exponentiation, bitwise, or shift operations (enforced by `self_audit()`), preserves all four `scout-1` checks (`CHECK_1`–`CHECK_4`), and verifies: (5) full AST translator `sk_sat` / `sk_val`, clause length $\le 2$ (a fortiori $\le 3$), exact clause-count bound, and $\forall$-freeness of `sk_val`; (6) exhaustive `(=>)` and `(<=)` equivalence (including gapped chains `{0,2,4} ⊆ {0..4}`) across 14 non-prenex/nested/shadowed/vacuous/function-symbol formulas on finite domains `{1, 2}` and chains `{1, 2, 3}`; (7) mechanical first-order `chain_resolve` + `irreflexivity_resolve` refutations to `{}` directly from `sk_sat` output for `∃x(Δp(x) ∧ ¬Δp(x))`, `∀x ΔA(x) → Δ∀x A(x)`, `C_2 = ∀x(B → A(x)) → (B → ∀x A(x))` (using global Skolem constants `f_{R1,B}`, `f_{R1,L}`), `∀x(A(x) ∨ B) → (∀x A(x) ∨ B)`, and `∃x ∀y(Δp(y) → p(x))`; (8) exact rational-pair (`p/q`, zero division) symbolic $\mathbb{N}$-domain models of all emitted clauses for `∃x p(x) ∧ ∀y ¬Δp(y)`, `C_1 = ∀x ¬¬A(x) → ¬¬∀x A(x)`, and `(∀x A(x) → B) → ∃x(A(x) → B)`; (9) exact mediant jump-filling and $\sup/\inf$/connective preservation checks; and (10) five negative ablations proving necessity of $e_0 = \bot$, $e_0 = \top$, cross-subformula $e_i = p_B$ (in `C_2`), the $f_{B,i}$ clauses, and the upper/lower bound clauses.

## Scope and Non-Claims

- Output order clauses use $\le, <$ (i.e., $\triangle$-definable $\sqsubseteq, \prec$ in $\mathbf{G}_\infty^\triangle$), fresh Tseitin predicates $p_B$, and fresh Skolem functions $f_{B,i}$ (analogous to *LMCS* 2012's prenex $\mathrm{SKO}_q$); **a $\triangle$-free output formula inside pure $\mathbf{G}_\infty$ without fresh predicates is NOT claimed.**
- Global, non-countermodel-preserving transformation (consistent with `notes/scout-1-attempt-2026-12-26.md`).
- Does **not** establish polynomial or elementary de-Skolemization (proof translation back into $\mathbf{G}_\infty^\triangle$ / $\mathbf{G}_\infty$ proofs).
- Not externally peer-reviewed and not formalized in Lean 4.
