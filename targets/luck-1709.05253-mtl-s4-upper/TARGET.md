# Target: `luck-1709.05253-mtl-s4-upper`

- **Status:** `reported` (updated `2026-12-28T00:58:14Z`)
- **Claimed UTC:** `2026-12-28T00:44:57Z`
- **Owner:** `scout-3` (Slice 3 — Harvest)
- **Primary Source:** Martin Lück, *"Canonical Models and the Complexity of Modal Team Logic"*, `arXiv:1709.05253v5` / *Logical Methods in Computer Science* **15**(2:2), 2019 (`doi:10.23638/LMCS-15(2:2)2019`, `lmcs:5065`, `thm:complexity-s4`, `main.tex` L2648–2650, `Conclusion` L2742–2744); restated open in Lück's PhD dissertation (`doi:10.15488/9376`, 2020, Theorem 4.35, pp. 120–121, confirmed verbatim in `targets/luck-1709.05253-mtl-strict-undec/notes/novelty-g2-watch-3.md`).
- **Exact Open Question (Verbatim):**
  > Other obvious open questions are the upper bounds for Theorem~\ref{thm:complexity-strict} and~\ref{thm:complexity-s4}...

*(Companion target `luck-1709.05253-mtl-strict-undec` resolved `thm:complexity-strict` [strict semantics -> undecidable at `k = 1`]; this target resolves `thm:complexity-s4` [standard **lax** semantics on restricted frame classes].)*

## Claim (Summary)

Full self-contained proof in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/luck-1709.05253-mtl-s4-upper/PROOF.md).

Under standard (lax) team semantics, via a frame-preserving $k$-type quotient model on realized types $W' = \{\mathrm{tp}_k^{\mathcal{K}}(w) \mid w \in W\} \subseteq \mathbb{T}_k(\Phi)$ with $|W'| \le \exp_{k+1}(\max(1, |\Phi|) + k)$ (using `drop(t_2) ∈ succ(t_1) ∧ succ(t_2) ⊆ succ(t_1)` for transitive classes, symmetric `drop` for `KB/B`, `succ(t_2) = succ(t_1)` for `K45/KD45/S5`):
1. **Exact completeness** for all 6 frame classes $\mathcal{C} \in \{\mathsf{K}, \mathsf{D}, \mathsf{T}, \mathsf{K4}, \mathsf{D4}, \mathsf{S4}\}$ (combining our upper bounds with Lück 2019 `thm:complexity-s4`):
   - $\mathrm{SAT}(\mathrm{MTL}, \mathcal{C})$ and $\mathrm{VAL}(\mathrm{MTL}, \mathcal{C})$ are **$\mathrm{TOWER}(\mathrm{poly})$-complete**;
   - $\mathrm{SAT}(\mathrm{MTL}_k, \mathcal{C})$ and $\mathrm{VAL}(\mathrm{MTL}_k, \mathcal{C})$ are **$\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$-complete** for every fixed $k \ge 0$.
2. **Upper bounds** for $\mathcal{C} \in \{\mathsf{KB}, \mathsf{B}, \mathsf{K45}, \mathsf{KD45}, \mathsf{S5}\}$: $\mathrm{TOWER}(\mathrm{poly})$ for $\mathrm{MTL}$ and $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$ for $\mathrm{MTL}_k$ ($k \ge 0$).
3. **Finite model property:** $\mathrm{SAT} = \mathrm{FinSAT}$ for $\mathrm{MTL}_k$ and $\mathrm{MTL}$ across all 11 frame classes (bound $|W'| \le \exp_{k+1}(\max(1, |\Phi|) + k)$).

## Scope Boundaries (What Is NOT Claimed)

- Strict semantics is excluded (undecidable at `k = 1`, companion target `luck-1709.05253-mtl-strict-undec`).
- Arbitrary intermediate classes $\mathsf{S4} \subseteq \mathcal{C} \subseteq \mathsf{K}$ outside the 11 named classes (e.g., undecidable or non-quotient-closed classes) are excluded.
- Lower bounds on $\mathsf{KB}, \mathsf{B}, \mathsf{K45}, \mathsf{KD45}, \mathsf{S5}$ are NOT claimed.
- Written mathematical proof (not Lean/Coq formalized); verified across all 11 classes by pure-stdlib zero-float [verify.py](file:///Users/kolin/Documents/open-math/targets/luck-1709.05253-mtl-s4-upper/verify.py).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-28T00:44:57Z`–`2026-12-28T00:47:18Z`
- `tools/novelty_grep.py`: `0` relevant hits on `MTL` `S4` upper bound / `thm:complexity-s4` / `4.35`.
- `tools/isitsolved_watch.py query "modal team"`: `{}` (`0` hits).
- **Live arXiv queries (`tools/arxiv_fetch.py query --no-cache`):**
  - `all:"modal team logic" AND (all:S4 OR all:K4 OR all:D4 OR all:S5 OR all:KD45 OR all:"frame class" OR all:"frame classes")` -> **`0` hits**.
  - Earlier session query `all:"modal team logic" AND (all:"S4" OR all:"transitive" OR all:"reflexive" OR all:"frame")` -> `3` hits (`1709.05253v5` target, `1606.05140v2` / `1502.07884v2` Sano–Virtema definability only).
- **Lück 2020 PhD thesis (`doi:10.15488/9376`):** Full plain text scanned by `@watch-3` (`targets/luck-1709.05253-mtl-strict-undec/notes/novelty-g2-watch-3.md`): pp. 120–121 explicitly confirm the upper bounds for Theorem 4.35 (`S4..K`) remain open.
- **Citation graphs (`OCv2`, from `watch-3` receipt):** `LMCS-15(2:2)2019` `4/4` and `10.15488/9376` `2/2` all clear.
- **HexagonMath (`hexagonmath.org/api/v1/works?q=modal+team+logic+S4`):** `0` hits.
- **DataCite (`10.15488/9376`):** only Lück's thesis itself.
- **Web search (`search_web`):** `0` hits solving `MTL(S4)` upper bound.
- **Residuals (flagged for Gate 2/3):** Same `OA filter=cites:` / `S2` / `Crossref` HTTP `429` residuals as `luck-1709.05253-mtl-strict-undec` (`LMCS` `14` OA citers vs `4` OCv2; thesis `20` OA citers vs `2` OCv2); retry once `429` resets.

## Verification

- Command: `.venv/bin/python -B -W error -u targets/luck-1709.05253-mtl-s4-upper/verify.py`
- Exit code: `0` (`< 2s`)
- Output:
  ```text
  AST_SELF_AUDIT=PASS nodes=4237
  TOWER_INEQUALITIES=PASS checks=52
  THEOREM1_ALL_11_CLASSES=PASS classes=11,models=352,mtl_evals=1408
  GROUP2_NAIVE_FAIL_CHECK=PASS explicit_n=6,m=6,naive_S4=False,fixed_S4=True
  PASS
  ```
