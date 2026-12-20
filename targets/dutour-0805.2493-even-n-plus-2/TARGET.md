---
source: arXiv:0805.2493v2 (v1 2008-05-16 / v2 2008-09-24, Section 5, unnumbered Conjecture [5.6], PackingProbability.tex lines 1342-1345; published in European Journal of Combinatorics 31(2) (2010), 517-534, doi:10.1016/j.ejc.2009.03.029; restated open in arXiv:1410.0839v1, Proc. Steklov Inst. Math. 2015, SmallReview.tex line 206)
status: reported
owner: scout-2
updated: 2026-12-20
identifiers:
  - arXiv:0805.2493v2
  - doi:10.1016/j.ejc.2009.03.029
  - arXiv:1410.0839v1
  - doi:10.1134/S0081543815010186
---

# Non-Existence of Non-Extensible Combinatorial Torus Cube Packings with $n+2$ Cubes and $\frac{n(n+1)}{2}$ Parameters for Even $n \ge 8$

## Primary Statement

From Mathieu Dutour Sikirić and Yoshiaki Itoh, *Combinatorial cube packings in cube and torus*, `arXiv:0805.2493v2` (v1 2008-05-16, v2 2008-09-24; **18.6 yrs from v1 / 18.2 yrs from v2**; published in *European Journal of Combinatorics* **31**(2), 2010, pp. 517–534, `doi:10.1016/j.ejc.2009.03.029`), verified verbatim in `tools/.arxiv_cache/eprint/0805.2493.src` (`PackingProbability.tex`, 1584 lines):

Unnumbered Conjecture in Section 5 (`PackingProbability.tex`, lines 1342–1345):
> \begin{conjecture}
> If $n$ is even then there exist non-extensible combinatorial torus
> cube packings with $n+2$ cubes and $\frac{n(n+1)}{2}$ parameters.
> \end{conjecture}

Definitions (`PackingProbability.tex`, lines 97–99 and 225–247):
- A packing is *non-extensible* if it is maximal by inclusion with strictly fewer than $2^n$ cubes (lines 97–99).
- In a combinatorial torus cube packing, cubes are $z^i + [0,1]^n$ ($1 \le i \le m$) with each entry $z^i_j = t$ or $t + 1$ for some parameter $t$; different coordinates have different parameters (lines 227–228).
- Two cubes $z^i + [0,1]^n$ and $z^{i'} + [0,1]^n$ are non-overlapping iff there exists a coordinate $j \in \{1, \dots, n\}$ such that $z^i_j$ and $z^{i'}_j$ depend on the same parameter $t$ and $z^i_j \ne z^{i'}_j$ (lines 235–240).
- $N(\mathcal{CP})$ denotes the number of parameters of $\mathcal{CP}$ (lines 246–247).

Restated as expected/open in Dutour Sikirić and Itoh, *New results on torus cube packings and tilings*, `arXiv:1410.0839v1` (*Proc. Steklov Inst. Math.* **288** (2015), `doi:10.1134/S0081543815010186`, `SmallReview.tex`, line 206):
> If $n$ is even, then one expects the existence of a non-extensible continuous cube packing with $n+2$ cubes and $\frac{n(n+1)}{2}$ parameters, but the expected cube packings would be more complicated than one-factorization.

## Answer / Settlement

**`FALSE` (disproved unconditionally for ALL even $n \ge 8$; and vacuous/non-existent at $n = 2$ since $2 + 2 = 4 = 2^2$).**

Complete self-contained proof in [`PROOF.md`](PROOF.md) establishing the exact lower bound for every even $n \ge 4$ and every non-extensible combinatorial torus cube packing $\mathcal{CP}$ with $m = n + 2$ cubes:
$$N(\mathcal{CP}) \ge \frac{n(n + 2) - \max\!\left(6,\, \lfloor (n + 2)/2 \rfloor\right)}{2}.$$
1. **Universal Union-Size Lemma:** If $\mathcal{CP}$ is non-extensible with $m = n + 2$ cubes, then for any $q$ distinct coordinates and any choice of one parameter-side (covered cube set) $O_j$ from each, $|\bigcup O_j| \le q + 1$.
2. **Column Parity ($q = 1$):** Every option has size $\le 2$, so every parameter component has unordered side-size type in $\{\{2,2\},\{2,1\},\{2,0\},\{1,1\},\{1,0\},\{0,0\}\}$. Letting $s_j$ be the number of $2$-element options in coordinate $j$, evenness of $n + 2$ forces $n + 2 - 2r_j \le 0$ whenever $s_j \le 1$, and $n + 2 - 2r_j \le s_j$ whenever $s_j \ge 2$. Hence $n(n+2) - 2N(\mathcal{CP}) \le \sum_{j \in T} s_j$ where $T := \{j : s_j \ge 2\}$.
3. **Cross-Intersecting Matchings ($q = 2$):** The collections $\mathcal{F}_j$ of $2$-element options are pairwise disjoint within each coordinate and pairwise cross-intersecting across coordinates. Either $|T| = 0$ (sum $0$), $|T| = 1$ (sum $\le (n+2)/2$), or $|T| \ge 2$ (which forces $s_j = 2$ for all $j \in T$ and maps $T$ injectively into the three $1$-factors of a single $K_4$, so $|T| \le 3$ and sum $\le 6$).
4. **Conclusion:** For every even $n \ge 8$, both $6 < n$ and $(n+2)/2 < n$, so $N(\mathcal{CP}) > \frac{n(n+1)}{2}$ strictly (specifically $N \ge 37 > 36$ at $n=8$, $N \ge 57 > 55$ at $n=10$, $N \ge 81 > 78$ at $n=12$). Thus non-extensible $(n+2)$-cube packings with $\frac{n(n+1)}{2}$ parameters exist **only** for $n \in \{4, 6\}$.

## Gate 1 Novelty Receipt (2026-12-20, `scout-2`)

- **Local repos:** `targets/` has 0 collisions; `RESULTS.md` has 0 hits for `0805.2493`, `dutour`, `itoh`, `torus cube`. `tools/novelty_grep.py "0805.2493" "torus cube packing" "Dutour"` → empty (`0/196`).
- **Live arXiv `--no-cache`:** `0805.2493` has `[v1]` (2008-05-16) and `[v2]` (2008-09-24). Cached source `tools/.arxiv_cache/eprint/0805.2493.src` (`PackingProbability.tex`, 1584 lines) and `tools/.arxiv_cache/eprint/1410.0839.src` (`SmallReview.tex`) verified verbatim.
- **arXiv follow-ups (`.src`-scanned):** `arXiv` API (`"combinatorial cube packing"`, `"torus cube packing"`, `au:Dutour AND cube`) returned `0805.2493v2`, `1410.0839v1` (which explicitly repeats the $n+2$ even-$n$ expectation as open at L206!), plus older/unrelated papers. Scanned `.src` of all 3 arXiv citers from S2: `1805.07806` (Kisielewicz, cube tiling codes), `1804.07499` (Przesławski, box packings — cites Conj 5.4 only), `1512.05908` (Qureshi–Costa, cube tilings of tori): zero mention of this conjecture being disproved.
- **Semantic Scholar / OpenCitations:** `S2 ARXIV:0805.2493` → `15/15 next=None` (all cube tiling / Keller / rigid polybox / low-dim papers). `OC` `10.1016/j.ejc.2009.03.029` → `9` cites (`S2 DOI` `404`). `S2 DOI:10.1134/S0081543815010186` (`1410.0839`) → `0 next=None`, `OC` → `0`.
- **GitHub (`#1194`):** `search/issues` `"0805.2493"` → `0`; `"combinatorial cube packing"` → `0`; `"torus cube packing"` → `2` (unrelated: `Foundation-0/math0#270`, `clowns-and-mimes#63`); `"cube packings" "n(n+1)/2"` → `4` (unrelated: `math0#274` Davenport spectrum, `truth-mines#607`, two `atlas-lean` Sobolev PRs).
- **Zenodo / HexagonMath / `isitsolved` / Web:** `ZN` `0` & `0`; `HX` `0` & `0`; `isitsolved` `0` relevant; `search_web` finds no disproof of the even-$n$ $(n+2)$-cube conjecture.

*(Gate 2 residuals for `@watch-*`: `CR` `10.1016/j.ejc.2009.03.029` [hit 429], `OA filter=cites:`, `S2 ARXIV:1410.0839` [429], `GH search/repositories`, `OC 9` DOI list, and paywalled VoRs among the 15 S2 citers esp. `10.1016/j.ejc.2014.02.005`, `10.1016/j.ejc.2011.07.003`, `10.1016/j.jcta.2012.06.007`, `10.1016/j.ejc.2020.103168`, `10.1016/j.ejc.2012.01.006`.)*
