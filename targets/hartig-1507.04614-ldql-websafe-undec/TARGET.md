---
source: "Olaf Hartig and Jorge Pérez, \"LDQL: A Query Language for the Web of Linked Data (Extended Version)\", arXiv:1507.04614v2 (2015-07-19; v1 2015-07-16); ISWC 2015, LNCS 9366, pp. 73-91 (doi:10.1007/978-3-319-25007-6_5); J. Web Semantics 41:9-29 (2016, doi:10.1016/j.websem.2016.10.001)"
status: reported
reported_utc: 2026-12-29T12:17:00Z
owner: scout-4
updated: "2026-12-29T12:17:00Z"
identifiers:
  - "arXiv:1507.04614v2"
  - "doi:10.1007/978-3-319-25007-6_5"
  - "doi:10.1016/j.websem.2016.10.001"
  - "OA:W2543801957"
  - "OA:W1935646637"
---

# Undecidability ($\Pi^0_1$-Hardness) of Web-Safeness for LDQL Queries (Hartig–Pérez, *ISWC 2015* / *J. Web Semantics 2016*)

## Exact Primary Statement (Verbatim)

From `arXiv:1507.04614v2`, `safeness.tex`:

- **Section 4 (`Web-Safeness of LDQL Queries`), Definition (`def:WebSafeness`, `safeness.tex` L24–35):**
  > An LDQL query $q$ is *Web-safe* if there exists an algorithm that, for any finite Web of Linked Data $W = (D, \mathrm{adoc})$ and any finite set $S$ of URIs, computes $\llbracket q \rrbracket_W^S$ by looking up only a finite number of URIs without assuming an a priori availability of any information about the sets $D$ and $\mathrm{dom}(\mathrm{adoc})$.

- **Section 4, closing open problem (`safeness.tex` L285–287):**
  > The given conditions are sufficient to show Web-safeness of LDQL. It remains open whether there exists a (decidable) sufficient *and* necessary condition for Web-safeness.

*(Age: **11.4 yrs** from `arXiv:1507.04614v1` [2015-07-16] / *ISWC 2015*.)*

## Exact Scope & Non-Claims

- **Settled here:** **No.** Deciding whether an LDQL query is Web-safe is **undecidable — in fact $\Pi^0_1$-hard (not recursively enumerable)** — by a direct polynomial-time many-one reduction from the complement of Trachtenbrot's theorem (finite unsatisfiability of first-order logic over a single binary relation symbol). Hardness holds already for queries using only the empty LPE $\varepsilon$, a single $\pi_\emptyset$, a single $\mathrm{SEED}\;?x$, a single top-level $\mathrm{AND}$, and projection-free SPARQL patterns over $\{\mathrm{AND}, \mathrm{OPT}, \mathrm{FILTER}(=), \mathrm{FILTER}(\neg\mathrm{bound})\}$ (no $\mathrm{UNION}$, $\mathrm{BIND}$, $\mathrm{GRAPH}$, Kleene star, or nested LPEs), even if the algorithm is allowed non-uniform knowledge of the query and seed set.
- **Explicit non-claims:** We do not determine the exact arithmetical-hierarchy upper bound of full LDQL Web-safeness (which is at least $\Pi^0_1$-hard), nor do we decide Web-safeness for monotone (`OPT`-free / `FILTER`-free) fragments of LDQL.

## Gate 1 / Pre-Check Receipt (`2026-12-22T17:43–17:45Z`)

- **Local `targets/*/TARGET.md` topic grep** (`1507\.04614|LDQL|Web-safe|Hartig`): `0` real hits (`1` unrelated `courcelle-2003` mention of `hartig`).
- **`tools/novelty_grep.py`:** `0` lines across `0/418` files.
- **`tools/isitsolved_watch.py query --no-fail`:** `1507.04614` -> `counts={}`; `LDQL` -> `counts={}`; `Hartig` -> `counts={}`; `Perez` -> `2` unrelated hits (`Durán–Pérez–Varona`, `Equidistribution Conjecture for peak sets`).
- **CrossRef (`api.crossref.org/works`):** confirmed `10.1007/978-3-319-25007-6_5` (*ISWC 2015*, pp. 73–91) and `10.1016/j.websem.2016.10.001` (*J. Web Semantics* **41**:9–29, Dec. 2016); verified `Pérez–Arenas–Gutierrez` *ACM TODS* **34**(3):1–45, 2009 (`10.1145/1567274.1567278`).
- **DataCite (`api.datacite.org/dois`):** `1507.04614` -> `0`.
- **Zenodo (`zenodo.org/api/records`):** `"1507.04614"` -> `0`; `"LDQL" AND "Web-safe"` -> `0`.
- **GitHub `search/issues` (unquoted):** `1507.04614` -> `0`; `LDQL Web-safe` -> `0`.
- **HAL (`api.archives-ouvertes.fr/search/`):** `"LDQL" "Web-safe"` -> `0`.
- **HexagonMath (`/api/v1/works?q=LDQL`):** `0`.
- **Palomar CC0 (`data.palomar-registry.org/api/v1/results?q=LDQL`):** `0`.
- **Figshare (`api.figshare.com/v2/articles?search_for=LDQL`):** `10` unrelated non-CS items.
- **OpenAlex single-work:** `W2543801957` (`JWS 2016`, `c=37`); `W1935646637` (`ISWC 2015`, `c=17`). *(Note: `OA filter=cites:` daily `429` until `~2026-12-23T04:40Z`.)*
- **OpenCitations v2 (`-L`):** `15` citations for `10.1016/j.websem.2016.10.001` and `8` citations for `10.1007/978-3-319-25007-6_5`; all citing titles checked via CrossRef (zero titles addressing LDQL Web-safeness decidability/undecidability).
- **`tools/arxiv_fetch.py query`:** `all:"LDQL"` -> `1` (`1507.04614v2` itself).
- **`search_web`:** confirms Hartig–Pérez (`JWS 2016`) still leaves a necessary and sufficient (decidable) condition for LDQL Web-safeness open; no prior $\Pi^0_1$-hardness / undecidability proof surfaced.
- **Residuals for Gate 2:** inspect full text of `10.1145/3078714.3078731` (HT 2017), `10.3233/sw-160237` (*Semantic Web* 2017), `10.1145/3297280.3297505` (SAC 2019), `10.1145/3372001.3372003` (2019), `10.1007/978-3-031-47240-4_1` (ISWC 2023), and retry `S2` (`404`/`429`) and `OA filter=cites:` after `2026-12-23T04:40Z`.
