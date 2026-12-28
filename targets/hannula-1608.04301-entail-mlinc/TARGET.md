# Target: `hannula-1608.04301-entail-mlinc`

- **Status:** `reported` (updated `2026-12-28T00:55:40Z`)
- **Claimed UTC:** `2026-12-28T00:42:10Z`
- **Owner:** `scout-3` (Slice 3 — Harvest)
- **Primary Source:** Miika Hannula, *"Validity and Entailment in Modal and Propositional Dependence Logics"*, `arXiv:1608.04301v5` / *Logical Methods in Computer Science* **15**(2:4), 2019 (`doi:10.23638/LMCS-15(2:4)2019`, `OA:W2759734724`; extracted `tools/.arxiv_cache/eprint/1608.04301v5/entailmentLMCS3.tex`, Table `newresults` L1357 & Conclusion L1369).
- **Exact Open Question (Verbatim):**
  > However, we leave determining the exact complexities of validity/entailment of $\mathrm{MLInd}$ and $\mathrm{MLInc}$ as an open problem.

*(Sibling `hella-1609.06951-val-minc` settled **validity** `VAL(MInc)` = `coNEXPTIME`-c and `VAL(MInc_s)` = `co-2NEXPTIME`-c, explicitly making no claim regarding entailment `ENT(MInc)` or `MLInd`.)*

## Claim (Summary)

Full self-contained proof in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/hannula-1608.04301-entail-mlinc/PROOF.md).

Under standard (lax) team semantics, the **entailment problems for modal inclusion logic `MLInc` and extended modal inclusion logic `EMLInc` are both `coNEXPTIME`-complete** (under polynomial-time many-one reductions; `MLInc` entailment is `coNEXPTIME`-hard under `≤_m^{log}`).

Specifically, given any non-entailment `φ ⊭ ψ` (`φ = ⋀ Σ`, `d = max(md(φ), md(ψ))`):
1. **Lemma 1 (Finite Forest Countermodel Reduction):** By lax `d`-bisimulation invariance, unraveling the finite layered `(Φ, d)`-canonical model `𝒞(Φ, d)` from the `d`-types of `T_0` yields a finite forest countermodel `(𝒯, T)` of height `≤ d`.
2. **Lemma 2 (Polynomial-Time `MaxSub` Labeling):** Self-contained proof of monotonicity, termination (`K ≤ |W|·|subOcc(ψ)| + 1`), runtime `poly(|W|, |ψ|)`, and exactness `f_{2K}(ψ) = MaxSub_ℳ(T, ψ)`.
3. **Theorem 1 (Single-Exponential Pruning):** Fixing witness teams `U_α` for `φ` and a failing root `r_0 ∈ T \ f_{2K}(ψ)` for `ψ`, the least subset `W' ⊆ W` containing `r_0` and closed under `(R1)` ancestors, `(R2)` `◇`-witnesses for `φ`, `(R3)` unique first-drop `□`-failure witnesses for `ψ`, and `(R4)` value-indexed inclusion witnesses `inc_{α, a}` for `φ` satisfies `𝒯', T' ⊨ φ`, `𝒯', T' ⊭ ψ` (via stagewise `f'_i(γ) ⊆ f_i(γ)`), and
   `|W'| ≤ (1 + ∑_{α ∈ subOcc_⊆(φ)} 2^{|p⃗_α|}) · (d + 1)^2 · max(1, m_◇(φ) + m_□(ψ))^d = 2^{O(n log n)}`.
4. **Main Theorem:**
   - `MLInc` entailment `∈ coNEXPTIME` (guess `≤ N_max`-world model + team, run `MaxSub` on `φ` and `ψ` in `2^{O(n log n)}` time); `coNEXPTIME`-hard via `VAL(MLInc)` (Hella et al. `1609.06951v2` Lemma 31).
   - `EMLInc` entailment `≤_m^p MLInc` entailment via the classical `φ_subst = ⋀_{i=0}^k □^i ⋀_{j=1}^r ((¬q_j ∨ θ_j) ∧ (q_j ∨ θ_j^⊥))` substitution formula added to the LHS.

## Scope Boundaries (What Is NOT Claimed)

- Strict semantics (`MLInc_s` entailment) is NOT claimed (union closure and lax bisimulation fail).
- `MLInd` validity/entailment is NOT claimed (separate open problem in Hannula 2019 Table 1).
- Restricted frame classes (e.g. `S4`, trees) are NOT claimed; only general frames `K`.
- Written mathematical proof (not Lean/Coq formalized); verified on finite cases by pure-stdlib zero-float [verify.py](file:///Users/kolin/Documents/open-math/targets/hannula-1608.04301-entail-mlinc/verify.py).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-28T00:42:10Z`–`2026-12-28T00:44:50Z`
- `tools/novelty_grep.py`: `0` hits on `MLInc`/`EMLInc` entailment (`hella-1609.06951-val-minc` covers validity only; `1504.06409` covers binary-tree satisfiability only).
- `tools/isitsolved_watch.py query "modal inclusion"`: `3` outclaims, all distinct (`IIS-C-6239` validity, `IIS-C-6189` binary-tree SAT, `IIS-C-6658` unary SAT).
- **Live arXiv queries (`tools/arxiv_fetch.py query --no-cache`):**
  - `all:"modal inclusion logic" AND (all:entailment OR all:validity OR all:coNEXPTIME OR all:NEXPTIME)` -> `2` hits (`1609.06951v2`, `1504.06409v3`), `0` on entailment upper bound.
  - `all:"inclusion logic" AND (all:entailment OR all:coNEXPTIME OR all:implication OR all:NEXPTIME)` -> `3` hits (`1704.02158v3` polyteam, `1504.06409v3`, `1410.5037v2` `FO^2`), `0` on `MLInc` entailment.
- **`OCv2` (`10.23638/LMCS-15(2:4)2019`):** `2/2` citers (`arxiv:2409.18667`, `10.1093/logcom/exz008`), both cleared via `hella-1609.06951-val-minc/notes/lit-step0-hella-lit.md` (which also cleared `2312.02285v3`, `2510.08122v2`, `2505.21149v1`, `2503.21850v3`, `2305.11777v3`, `2403.14260v2`, `2505.10700v2`, `2410.07067v2`).
- **HexagonMath (`hexagonmath.org/api/v1/works?q=modal+inclusion+logic+entailment`):** `0` hits.
- **DataCite (`1608.04301`):** `0` hits.
- **Zenodo (`modal inclusion logic entailment`):** top hit unrelated (`10.1007/s10670-026-01120-0` *Constructivism and Relevance*).
- **OpenAlex:** single-work `W2759734724` `HTTP 200`; `filter=cites:` `HTTP 429` (`c=7`, `2026:2` unseen vs `OCv2 2/2`, per `lit-step0-hella-lit.md`).
- **Web search (`search_web`):** `0` papers proving `ENTAIL(MLInc) ∈ coNEXPTIME` (one search summary conflated the Oct 2018 Hella survey slide typo & `VAL(MInc)` with entailment; `hella-1609.06951-val-minc/notes/lit-step0-hella-lit.md` documents why all 2019–2026 sources leave the upper bound open).
- **Residuals (flagged for Gate 2/3):** `OA filter=cites:` (`W2759734724` `7` vs `OCv2 2`, incl. `2` from 2026) and `S2` (`ARXIV:1608.04301` `c=12` in `lit-step0`) should be enumerated once `429` resets; also check `10.1007/978-3-032-04590-4_8` / `2025–2026` `MLInc` citers if any.

## Verification

- Command: `.venv/bin/python -B -W error -u targets/hannula-1608.04301-entail-mlinc/verify.py`
- Exit code: `0` (`< 1s`)
- Output:
  ```text
  AST_SELF_AUDIT=PASS nodes=9404
  LEMMA2_VS_BRUTE=PASS models=400
  LEMMA1_CANONICAL_UNRAVEL=PASS M0=2,C_reach=6,T_worlds=6,roots=2
  THEOREM1_PRUNING=PASS countermodels=80,trials=340,max_wp_le_bound=2/3
  RULE_ABLATIONS=PASS cases=4
  EMLINC_REDUCTION=PASS invalid_witness=OK,valid_and_equiv_models=150
  PASS
  ```
