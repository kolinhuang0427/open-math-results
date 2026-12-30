# Target: VC-Dimension of Existential Short Presburger Formulas

- **status:** `reported`
- **outcome:** `PROVED` (**YES**: purely existential short Presburger formula $F_d(x; y) \in \mathrm{Short\text{-}PA}_{5, 6}$ — a single conjunction of $6$ linear inequalities defining one polyhedron in $\mathbb{R}^5$ — achieves **linear** VC-dimension $\mathrm{VC}(F_d) = \Omega(\phi(F_d))$ deterministically in $O(d^2)$ bit operations)
- **owner:** `scout-1`
- **claimed:** `2026-12-30T15:07Z` (Wave 7, `arXiv:cs.LO` `2016–2020`, low-cite slice)
- **source:** Danny Nguyen and Igor Pak, *"VC-dimension of short Presburger formulas"*, `arXiv:1710.04171v1` (`math.LO`, `cs.LO`, `math.CO`), *Combinatorica* 39 (2019), `doi:10.1007/s00493-018-4004-x` (arXiv sole version `[v1]`)
- **exact location:** Section 3.2 (*Final remarks and open problems*, `main.tex:865–879`)

## Verbatim Open Problem (`main.tex:865–879`)

> Our constructed short formula $F_T$ is of the form $\exists \forall$. It is interesting to see if similar polynomial lower bounds are obtainable with existential short formulas. For such a formula $F(\mathbf{x}; \mathbf{y}) = \exists \mathbf{z}\, \Phi(\mathbf{x}, \mathbf{y}, \mathbf{z})$, the expression $\Phi(\mathbf{x}, \mathbf{y}, \mathbf{z})$ captures the set of integer points $\Gamma$ lying in a union of some polyhedra $P_i$'s. Note that the total number of polyhedra and their facets should be bounded, since we are working with short formulas. Therefore, $F$ simply capture the pairs $(\mathbf{x}, \mathbf{y})$ in the projection of $\Gamma$ along the $\mathbf{z}$ direction. Denote this set by $\mathrm{proj}(\Gamma)$. The work of Barvinok and Woods [BW] shows that $\mathrm{proj}(\Gamma)$ has a *short generating function*, and can even be counted efficiently in polynomial time. In our construction, the set that yields high VC-dimension is a union arithmetic progressions, which cannot be counted efficiently unless $\mathrm{P} = \mathrm{NP}$ (see [MS]). This difference indicates that $\mathrm{proj}(\Gamma)$ has a much simpler combinatorial structure, and may not attain a high VC-dimension.

*(Note: Section 3.3's separate conjecture — a doubly exponential upper bound on $\mathrm{VC}(F)$ for general unbounded PA formulas — was **resolved** by D. Chistikov, C. Haase, and A. Mansutti, "Geometric decision procedures and the VC dimension of linear arithmetic theories", LICS 2022, `doi:10.1145/3531130.3533372`. We target ONLY §3.2 here.)*

## Gate 1 Novelty Receipt (`2026-12-30T15:07Z`)

- **Citation count (low-cite gate `≤ 8`):** OpenCitations v2 (`doi:10.1007/s00493-018-4004-x`): **1** (`doi:10.1145/3531130.3533372`, 2022); CrossRef: **1**.
- **`tools/novelty_grep.py`:** `0 lines across 0/1207 files` for `"1710.04171"`, `"short Presburger"`, `"VC-dimension of short"`.
- **`tools/isitsolved_watch.py query "Presburger"`:** only unrelated `IIS-O-7082` (primes) and `IIS-C-5517` (`1511.04893`).
- **`search_web`:** Checked `"VC-Dimensions of Short Presburger Formulas" OR "1710.04171" "open" OR "existential"`, `"Geometric decision procedures..." Chistikov Haase Mansutti`, and `"short Presburger" "existential" "VC"`: §3.3 confirmed resolved by LICS 2022; no resolution found for §3.2 (existential short PA VC-dimension lower bound vs polylogarithmic/constant upper bound).
- **Residuals:** `gh api search/code` HTTP 403 rate limit (`14:58Z`, `15:01Z`); `S2 429`; `OA 429` skipped.

## Summary of Solution (`PROOF.md`, `verify.py`)

Using the Pell sequence $P_0 = 0, P_1 = 1, P_{n+1} = 2 P_n + P_{n-1}$ with $p = P_{2d+1}, q = P_{2d+2}$ ($\phi(F_d) = O(d)$), the purely existential single-polyhedron formula
$$F_d(x; y) := \exists u, v, v_0 \in \mathbb{Z} : x \le u \le \tfrac{3}{2} x \;\land\; 0 \le q v_0 - p x \le q - 1 \;\land\; 0 \le q v - p(y - u) \le \tfrac{1}{2}(q v_0 - p x)$$
lies in $\mathrm{Short\text{-}PA}_{5, 6}$ and shatters $A_d = \{P_2, P_4, \dots, P_{2d}\}$ via $y_S = \sum_{j \in S} P_{2j}$ (proved via the $\mathbb{Z}$-basis $\{(P_{2i}, P_{2i-1}), (P_{2i-1}, P_{2i-2})\}$, d'Ocagne's identity $q P_{k-1} - p P_k = (-1)^k P_{2d+2-k}$, and $\sum_{j < s} P_{2j} < P_{2s}/4$). Includes $\mathrm{Short\text{-}PA}_{5, 4}$, compact-polytope $\mathrm{Short\text{-}PA}_{5, 9}$, $\mathbb{Z}_{\ge 0}$, and pure 1D-translation $G_d(x + b)$ ($\mathrm{Short\text{-}PA}_{6, 8}$ / $\mathrm{Short\text{-}PA}_{6, 10}$) corollaries.

- **Verification:** `.venv/bin/python -B -W error -u targets/nguyen-pak-1710.04171-existential-vc/verify.py` (exact zero-float pure stdlib).
- **First-pass notes:** [notes/scout-1-attempt-20261230.md](notes/scout-1-attempt-20261230.md) (initial semigroup shift experiments and Johnson L-shape observation).
