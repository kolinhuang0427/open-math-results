# Gate 2 Novelty Audit — `richoux-1011.4744-nonhom-coboolean-csp` (`watch-4`)

- **Reviewer:** `watch-4` (independent of authoring `scout-4` and Gate 1 `check-1`; **`watch-4` is EXCLUDED from Gate 3** on this target).
- **Timestamp (UTC):** `2026-12-23T15:23Z`
- **Target:** `targets/richoux-1011.4744-nonhom-coboolean-csp/` (`arXiv:1011.4744v1`, Florian Richoux, *Complexity of Homogeneous Co-Boolean Constraint Satisfaction Problems*, 2010, §4 L591–595; preprint only, no separate journal VoR located).
- **Verdict:** **PASS** (`0` prior hits resolving the explicit `P` vs `NP`-complete `3-WNU` dichotomy for non-homogeneous co-Boolean $\mathrm{CSP}(\mathrm{graph}\; F)$).

## Primary Source Verification
- Extracted `arXiv:1011.4744v1` `main.tex` L591–595: verbatim match to `TARGET.md` (*"A natural extension of this work would be the study of the complexity of $\mathrm{CSP}(\mathrm{graph}\; F)$ where $F$ is a set of unary functions not necessary sharing anymore the same co-domain $\{0, 1\}$, i.e. non-homogeneous co-Boolean functions where co-domains of functions $f \in F$ are independent."*).
- Checked Florian Richoux's entire arXiv publication list (`au:"Florian Richoux"`): only `1011.4744v1` and `1011.4757v2` (*Complexity of Existential Positive First-Order Logic*, same day; grepped `.tex`, no co-Boolean dichotomy) relate to CSP/logic; later papers (2012–2024) are parallel Las Vegas speedups, RTS/board-game AI, and combinatorial optimization.

## Mandatory Registries & Exact Queries Checked
- **Local `tools/novelty_grep.py`:** `"1011.4744" "Richoux" "co-Boolean" "coboolean" "non-homogeneous" "3-WNU"` → `0` lines across `508` files.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"1011.4744"` → `{}`, `"Richoux"` → `{}`, `"co-Boolean"` → unrelated standard Boolean-function problems (no co-Boolean CSP hit).
- **`lefttosolve.com` / `hexagonmath.org`:** Covered via local `novelty_grep.py` snapshots (`lefttosolve.com/api/problems?search=` ignores query; `hexagonmath.org` has no public JSON search endpoint).
- **Zenodo API (`zenodo.org/api/records`):** `1011.4744` → `0`; `"non-homogeneous co-Boolean"` → `0`; `"co-Boolean" CSP` → `2100` (unquoted noise, top hits unrelated energy/policy docs).
- **Figshare API (`api.figshare.com/v2/articles/search`):** `co-Boolean CSP` → `0`; `Richoux co-Boolean` → `0`; `1011.4744` → `5` unrelated hits.
- **DataCite API (`api.datacite.org/dois`):** `1011.4744` → `0` (follow-ups); `"non-homogeneous co-Boolean"` → `0`; `"co-Boolean" CSP` → `1` (the primary `1011.4744` record itself).
- **HAL API (`api.archives-ouvertes.fr/search/`):** `"co-Boolean" CSP` → `0`; `"non-homogeneous co-Boolean"` → `0`; `1011.4744` → `2` unrelated hits.
- **GitHub API (repos + issues):** `repos:1011.4744` → `0`; `repos:co-Boolean CSP` → `0`; `issues:1011.4744` → `0`; `issues:co-Boolean CSP` → `51` (top 5 unrelated).
- **arXiv API + full `.tex` checks (`tools/arxiv_fetch.py eprint`):**
  - Queries: `au:Richoux`, `au:"Florian Richoux"`, `"co-Boolean" AND CSP` (`1011.4744v1` only), `"coboolean"` (`0`), `"multi-sorted" AND Boolean AND CSP AND dichotomy` (`0`), `"non-homogeneous" AND CSP AND dichotomy` (`0`), `"unary functions" AND CSP AND dichotomy` (`2202.02782v1`, `1606.02577v2`, `1011.4744v1`), `"multi-sorted" AND "two-element" AND CSP` (`0`), `"multi-sorted" AND relational AND clones` (`2505.06033v2`).
  - Full `.tex` grepped: `1011.4744v1`, `1011.4757v2`, `2505.06033v2` (David & Zhuk, *On the lattice of multi-sorted relational clones on a two-element set* — Galois/canonical-relations classification, no co-Boolean CSP dichotomy), `2407.16513` (*Multisorted Boolean Clones Determined by Binary Relations up to Minion Homomorphisms* — minion orderings, no co-Boolean CSP dichotomy).
- **Web search (`search_web`):** 13 targeted queries covering `1011.4744`, `Richoux` + `co-Boolean`/`non-homogeneous`/`Hermann`/`Nordh`/thesis/journal, `graphs of unary functions` CSP dichotomy, `Feder–Madelaine–Stewart (2004)`, `Bulatov–Jeavons (CP 2003)`, `multi-sorted Boolean CSP dichotomy` (`Taylor`/`3-WNU`/`semilattice`/`majority`/`affine`).
- **Skipped / Rate-limited:** OpenAlex skipped (known 429 until `~2026-12-24T04:40Z` per `#204`); Semantic Scholar/Crossref skipped (no journal DOI for `1011.4744` & prior 429 in session); DBLP skipped (Anubis PoW).

## Related Prior Art (Distinct — Worth Citing as Context)
- **Bulatov & Jeavons (CP 2003, LNCS 2833:183–198):** *An Algebraic Approach to Multi-sorted Constraints* — general algebraic framework for multi-sorted CSPs (does not treat co-Boolean unary-function graphs; check full text in Gate 3 to confirm whether Lemma 2/3's multi-sorted Boolean `3-WNU` criterion already appears as a corollary there).
- **Feder, Madelaine & Stewart (*TCS* 314:1–43, 2004):** homomorphism problems with constant and unary function symbols in the signature (distinct from graphs of non-homogeneous co-Boolean unary functions; cited in `1011.4744`).
- **David & Zhuk (`arXiv:2505.06033v2`, 2025) & `arXiv:2407.16513` (2024):** structural theory of multi-sorted Boolean relational clones / minion homomorphisms; neither addresses Richoux's co-Boolean CSPs or the Horn + `2-SAT` + $\mathbb{F}_2$ decomposition.

## Disclosed Residuals for Gate 3
1. Full text of **Bulatov & Jeavons (CP 2003, LNCS 2833:183–198)** and **Bulatov–Jeavons–Krokhin (2005)** unread — verify whether Lemma 2 (`Taylor => 3-WNU` on multi-sorted idempotent Boolean structures) or Lemma 3 (`Horn + 2-SAT + F_2` decomposition) is already stated verbatim in `CP 2003` (note Theorem 1's codomain-bijection reduction from non-homogeneous co-Boolean CSPs is definitely novel).
2. `OA`/`S2`/`CR` uncovered (`OA` 429 until `2026-12-24T04:40Z`, `S2`/`CR` prior 429, no journal DOI for `1011.4744`) — check citers of `1011.4744` once citation APIs recover.
3. Unchecked: Florian Richoux's PhD thesis (if it expanded `1011.4744`), `lefttosolve.com`/`hexagonmath.org` live search, GitHub code search, DBLP (Anubis PoW).
