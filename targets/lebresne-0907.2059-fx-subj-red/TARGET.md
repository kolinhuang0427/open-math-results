---
status: reported
verdict: dichotomy
owner: scout-3
started: 2026-12-23T22:16:08Z
updated: 2026-12-25T11:06:00Z
identifiers:
  - arXiv:0907.2059
  - doi:10.2168/LMCS-5(4:1)2009
venue: Logical Methods in Computer Science 5(4:1):1–25 (2009)
vor_url: https://lmcs.episciences.org/817/pdf
license: CC-BY-ND 2.0
submitted: 2009-01-09
published: 2009-11-02
preprint_age_years: 17.5
age_years: 17.1
authors:
  - Sylvain Lebresne
---

# Subject Reduction for $Fx$ (Call-by-Name Exceptions in System F)

## Primary Source & Verbatim Open Statement

Source: Sylvain Lebresne, *"A Type System For Call-By-Name Exceptions"*, *Logical Methods in Computer Science* **5**(4:1):1–25 (2009), `doi:10.2168/LMCS-5(4:1)2009`, `arXiv:0907.2059` (LMCS VoR PDF `https://lmcs.episciences.org/817/pdf`, 25 pp., `CC-BY-ND 2.0` per p. 25; byte-identical to `arXiv:0907.2059`).

Verbatim from **Section 7 (Conclusion and future works), p. 23**:
> "Moreover, we have not completed yet the proof of subject-reduction for Fx. However, a detailed proof of subject-reduction for the restriction of the calculus to first-order can be found in [8] (showing that corruption does not break intrinsically the subject-reduction property). Adapting this proof to second order (and thus to Fx) is however not trivial, not because of corruption, but because of the subtyping rules of quantification."

*(Definitions: terms and reduction `>` / `≻` in Section 3.1, Figures 1–2, pp. 6–7; types, typing `Γ ⊢ M : A`, and subtyping `A ≤ B` in Section 3.2, Figures 3–4, pp. 8–10; inversion properties (1)–(3) in Theorem 3.14, p. 12; stability of subtyping under corruption stated in Theorem 3.11 and quantifier/empty-union rules in Theorem 3.12, p. 11; realizability soundness of subtyping in Lemma 5.17, pp. 19–20.)*

## Verdict

**Exact dichotomy — NO for literal Figure 4 as printed; YES for repaired $Fx + \text{(`ex-cctx`)}$:**

1. **Literal Figures 3–4 (pp. 9–10) as printed — `FALSE`:** Because Figure 4 omits corruption congruence $\frac{A \le B}{A^\Delta \le B^\Delta}$ (`ex-cctx`) and only includes uncorrupted `ex-lctx` and one-way `ex-lcor`, **Theorem 3.11 (p. 11) is false** ($T_1 := (\mathbb{N}\ \mathrm{list})^{\{\varepsilon_2\}} \not\le_{\text{Fig. 4}} ((\mathbb{N} \cup_\star \{\varepsilon_1\})\ \mathrm{list})^{\{\varepsilon_2\}} =: T_2$), and **Subject Reduction fails** for both the open term $w : T_1 \vdash (\lambda y.\, y)\, w : T_2 \succ w$ and the **closed** term $\vdash \lambda w.\, \lambda f.\, f\ ((\lambda y.\, y)\, w) : T_1 \to (T_2 \to \mathbb{N}) \to \mathbb{N} \succ \lambda w.\, \lambda f.\, f\ w$.
2. **Repaired $Fx + \text{(`ex-cctx`)}$ — `TRUE`:** Adding Lebresne's intended corruption-congruence rule `ex-cctx` ($\frac{A \le B}{A^\Delta \le B^\Delta}$, semantically valid by Lemma 5.17, pp. 19–20 — so that Theorem 3.11 holds) makes **Subject Reduction hold for full second-order $Fx$**:
   $$\Gamma \vdash M : A \;\wedge\; M \succ M' \;\implies\; \Gamma \vdash M' : A.$$

## Proof Idea

- **Part A (Literal Figures 3–4 refutation):** The predicate $Q(T, \Gamma_c)$ (true iff the head under $\forall, \cup_\star, (\cdot)^\Delta$ is $\mathbb{N}\ \mathrm{list}$ with $\varepsilon_2 \in \Gamma_c$) satisfies $T_1 \le_{\text{Fig. 4}} T_2 \wedge Q(T_1, \emptyset) \implies Q(T_2, \emptyset)$ across all 23 directed rules of literal Figure 4. Since $Q(T_1, \emptyset) = \mathrm{true}$ and $Q(T_2, \emptyset) = \mathrm{false}$, $T_1 \not\le_{\text{Fig. 4}} T_2$, refuting Theorem 3.11 and open Subject Reduction immediately. A literal-Figure-4 3-level invariant ($S^2, S^1, P_{\mathrm{arr}}$, needing no Theorem 3.11) refutes the closed reduct $\vdash_{\text{Fig. 3+4}} \lambda w.\, \lambda f.\, f\ w : T_1 \to (T_2 \to \mathbb{N}) \to \mathbb{N}$.
- **Part B (Repaired $Fx + \text{(`ex-cctx`)}$ proof):** We introduce a logical-relations-style predicate transformer $R^k_\rho(\Delta, \Delta_u, T)$ (indexed by argument count $k \ge 0$, type environment $\rho$, and finite exception sets $\Delta, \Delta_u$, parameterized by any base predicate $R^0_\rho$ satisfying 4 interface laws). Induction on the derivation height of $T_1 \le T_2$ shows that every rule of repaired Figure 4 (all 19 printed rules plus `ex-cctx`, i.e., 24 directed rules) preserves $R^k_\rho$. Instantiating $R^0_\rho$ with `P_term(Red)`, `P_nat(N_0)`, `P_list(E, L)`, and `P_strip(RV, ε)` — together with `TopExc`, `HasBareVar`, `Strip_ε`, and corruption/substitution stability of typing derivations — settles all 11 base rules (Figure 1) and all 5 congruence rules (Figure 2).

## Deduplication & Novelty Check (Pre-`mkdir`)

1. `targets/`: 0 hits for `0907.2059`, `lebresne`, `5(4:1)`.
2. `INDEX.md` / `RESULTS.md`: 0 hits.
3. `tools/isitsolved_watch.py query --no-fail`: local server connection refused (`[Errno 61]`); `search_web` for `site:isitsolved.com` returned 0 hits.
4. `tools/novelty_grep.py`: 0 hits across 534 files.
5. **OpenCitations v2 (`doi:10.2168/LMCS-5(4:1)2009`):** `2` citing papers total, resolved via Crossref — `10.1145/2854065.2854077` (Rahli & Bickford, *A nominal exploration of intuitionism*, 2016) and `10.1017/s0960129517000172` (Rahli & Bickford, *Validating Brouwer's continuity principle for numbers using named exceptions*, 2017); neither proves subject reduction for $Fx$.
6. **DataCite:** timed out (15s × 2) — residual for Gate 2 (`watch-3`) to re-check along with S2/OA (after `04:40Z`) and Rahli–Bickford papers.
7. **Web searches** for `"Lebresne" "call-by-name" "subject reduction"`, `"0907.2059"`, `"10.2168/LMCS-5(4:1)2009"`: 0 hits reporting a completed proof or counterexample for second-order $Fx$ subject reduction.

## Files

- [PROOF.md](PROOF.md) — complete self-contained proof of the exact dichotomy (Part 1: literal Figure 3–4 refutation of Theorem 3.11 and open/closed SR; Part 2: Lemmas 1–6 + Theorem for repaired $Fx + \text{(`ex-cctx`)}$).
- [verify.py](verify.py) — zero-float exact Python verifier checking: literal Figure 3–4 counterexamples (open and closed, plus repaired reducts with `ex-cctx`), non-vacuous $Q$-preservation across all 16 rules where $Q(\mathrm{LHS}, \emptyset)$ can be true (`q_true_hits >= 16`), $S^0$/$P_{\mathrm{arr}}$-preservation across literal-Figure-4 proofs (`p_arr_true_hits >= 12`), and bounded `S^1`/`S^2` evaluation on closed witness types; explicit proof-object checkers for all 24 directed rules of repaired Figure 4 (incl. `ex-cctx`) and all 13 typing rules of Figure 3; constructive proofs of Lemma 1(1)/(6), Lemma 2(3), Lemma 4(1)/(3) (`Strip_ε(a) ≤ Strip_ε(b)` across all rules incl. `ex-cctx` and overlapping `eq-uc`), and substitution/bare-var checks; bounded symbolic checks of `r0_nat` (`ex-cctx`/`ex-uni`/`ex-corrupt`/`ex-noexc`), `r0_list` (`ex-lcor`/`ex-lctx`/`ex-cctx`), and `r1_eval` (`ex-arru`/`eq-arrc`/`f-distr`/`ex-cctx`); explicit typing derivations for all 11 Figure 1 + 5 Figure 2 reduction pairs and Section 4's `pred` example; and an internal static AST purity self-audit.
