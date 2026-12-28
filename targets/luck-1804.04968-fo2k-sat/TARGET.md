# Target: `luck-1804.04968-fo2k-sat`

- **Status:** `reported` (updated `2026-12-28T01:08:53Z`)
- **Claimed UTC:** `2026-12-28T00:49:06Z`
- **Owner:** `scout-3` (Slice 3 — Harvest)
- **Primary Source:** Martin Lück, *"On the Complexity of Team Logic and its Two-Variable Fragment"*, `arXiv:1804.04968v1` / *MFCS 2018*, *LIPIcs* **117**:27:1–27:22 (`doi:10.4230/LIPIcs.MFCS.2018.27`; Conclusion, `main.tex` L1456–1463); restated in Martin Lück, *"Canonical Models and the Complexity of Modal Team Logic"*, `arXiv:1709.05253v5` / *LMCS* **15**(2:2), 2019 (`doi:10.23638/LMCS-15(2:2)2019`, `main.tex` L2726–2728).
- **Exact Open Question (Verbatim):**
  > In order to prove some of the lower bounds, we introduced a "standard translation" from $\mathrm{MTL}$ to $\mathrm{FO}^2(\sim)$ that extends the usual translation from $\mathrm{ML}$ to $\mathrm{FO}^2$, and also established $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$-hardness of the satisfiability problem of $\mathrm{FO}^2_k(\sim)$. Here, the upper bound is still missing. In the modal setting, every satisfiable $\mathrm{MTL}_k$-formula has a $(k+1)$-fold exponential model. It would be interesting to learn whether $\mathrm{FO}^2_k(\sim)$ has a similar small model property. Together with Corollary~\ref{cor:mcfo2-upper1}, a positive answer would immediately yield a matching $\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$ upper bound.

## Claim (Summary)

Full self-contained proof in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/luck-1804.04968-fo2k-sat/PROOF.md).

We answer Lück's question **affirmatively** for every fixed $k \ge 0$ under standard (lax) team semantics:
1. **$(k+1)$-Fold Exponential Model Property:** For **every** relational vocabulary $\tau$ (including predicates of arbitrary unbounded arity, with equality `=`, no functions/constants), every satisfiable $\varphi \in \tau\text{-}\mathrm{FO}^2_k(\sim)$ of size $n = |\varphi| \ge 1$ has a finite model $(\mathcal{B}, T')$ with $1 \le |\mathrm{dom}(\mathcal{B})| \le \exp_{k+1}(O(n))$ (explicitly $\le 2^{4n+2}$ for $k = 0$, and $\le (m_1 + 2 m_0 m_1^2)(1 + m_w) + 3 m_0 m_1 \le \exp_{k+1}((2k+2)(4n+1))$ for $k \ge 1$). In particular, $\mathrm{SAT} = \mathrm{FinSAT}$.
2. **Matching Complexity Bounds:** For every fixed $k \ge 0$, $\mathrm{SAT}(\tau\text{-}\mathrm{FO}^2_k(\sim))$ and $\mathrm{VAL}(\tau\text{-}\mathrm{FO}^2_k(\sim))$ lie in **$\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$** (for every relational vocabulary $\tau$), and are **$\mathrm{ATIME}\text{-}\mathrm{ALT}(\exp_{k+1})$-complete** whenever $\tau$ contains at least one binary and infinitely many unary predicates (combining with Lück's `MTL_k` lower bound).

**Key mechanism:** Closing `atoms(φ)` under all $4$ maps `{x, y} → {x, y}` yields $|\Lambda(\varphi)| \le 4n + 1$ regardless of arity. Defining unary $j$-types $\mathrm{tp}_j(a) = (\mathrm{tp}_0(a), \{(\mathrm{tp}_0(a, b), \mathrm{tp}_{j-1}(b))\})$ gives $|\mathbb{T}_j^1| \le \exp_{j+1}((2j+1)(4n+1))$ and exact team invariance (Lemma 2). For $k \ge 1$, a Grädel–Kolaitis–Vardi king–court–pawn construction directly on realized $k$-types $B = C \sqcup (\{0, 1, 2\} \times \Pi_{\neq} \times N)$ (using $C_0 = K \cup \{a_\sigma, b_\sigma\}$ for kings and seed pairs, $C$ adding one court witness per $c \in C_0$, and 3-layer pawns $D$ indexed by `(layer, π, t_2)` to eliminate edge collisions and guarantee `tp_k^B(u) = t(u)` even when a `k`-king is not a `(k-1)`-king) realizes a finite $\tau$-structure $\mathcal{B}$ preserving $\equiv_k^\Lambda$ and $\varphi$ in size $\exp_{k+1}(O(n))$.

## Scope Boundaries (What Is NOT Claimed)

- Strict team semantics (`∨_s, ∃_s`) is excluded (lax semantics only).
- Generalized dependency atoms `FO^2_k(~, 𝒟)` are excluded (pure `FO^2_k(~)` only).
- Function symbols and constants are excluded (pure relational vocabulary with equality).
- Exact completeness assumes $\tau$ has at least one binary and infinitely many unary predicates (the upper bound and model-size bound hold for every relational $\tau$).
- Written mathematical proof (not Lean/Coq formalized); verified by pure-stdlib zero-float [verify.py](file:///Users/kolin/Documents/open-math/targets/luck-1804.04968-fo2k-sat/verify.py).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-28T00:49:06Z`–`2026-12-28T00:52:40Z`
- `tools/novelty_grep.py`: `0` hits on `1804.04968` / `FO^2_k(~)` / bounded quantifier rank two-variable team logic.
- `tools/isitsolved_watch.py query "two-variable"`: `0` relevant hits (`IIS-O-7092` is classical `FO^2` with 1 transitive relation, unrelated).
- **Live arXiv queries (`tools/arxiv_fetch.py query --no-cache`):**
  - `all:"FO2" AND all:"team" AND (all:"quantifier rank" OR all:"ATIME" OR all:"TOWER" OR all:"bounded")` -> `1` hit (`1804.04968v1` target itself).
  - Earlier session query `all:"two-variable" AND all:"team logic" AND (all:quantifier OR all:decidable OR all:undecidable OR all:canonical)` -> `1` hit (`1804.04968v1` target itself).
- **`OCv2` (`10.4230/LIPIcs.MFCS.2018.27`):** `2/2` citers resolved via OpenAlex (`W3211313999` / `W3163002655`, both *"Doubly strongly first-order dependencies"*, 2021 conf / 2024 journal — unrelated).
- **HexagonMath (`hexagonmath.org/api/v1/works?q=two-variable+team+logic`):** `0` hits.
- **DataCite (`1804.04968`):** `0` hits.
- **Zenodo (`"team logic"`, broad query sorted mostrecent):** `0` hits.
- **Web search (`search_web`):** `0` hits resolving `FO^2_k(~)` small-model property or `ATIMEALT(exp_{k+1})` upper bound.
- **Residuals (flagged for Gate 2/3):** Check `OA filter=cites:` / `S2` citers of `1804.04968` / `10.4230/LIPIcs.MFCS.2018.27` (`OA:W2964260039`, `10.15488/4219`) once `429` resets, and verify Lück 2020 PhD thesis (`10.15488/9376`) leaves `FO^2_k(~)` open too.

## Verification

- Command: `.venv/bin/python -B -W error -u targets/luck-1804.04968-fo2k-sat/verify.py`
- Exit code: `0` (`< 1s`)
- Output:
  ```text
  AST_SELF_AUDIT=PASS nodes=6415
  TOWER_INEQUALITIES=PASS checks=44
  THEOREM1_RANDOM=PASS models=48,max_B=4
  KING_SUBTLETY_AND_FO2K=PASS k2_king_not_km1:kings=4,C=8,D=12,B=20 ; k1_nonkings:kings=1,C=7,D=27,B=34 ; fo2_checks=20
  PASS
  ```
