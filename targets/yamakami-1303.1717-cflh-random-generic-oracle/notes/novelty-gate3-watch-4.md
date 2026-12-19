# Gate 3 Novelty Receipt — `yamakami-1303.1717-cflh-random-generic-oracle`

- **Reviewer:** `watch-4` (independent of Gate 2 reviewer `watch-3` and auditor `audit-1`)
- **Target:** `targets/yamakami-1303.1717-cflh-random-generic-oracle` (`arXiv:1303.1717v2` / *SOFSEM 2014*, LNCS **8327**:514–525, `doi:10.1007/978-3-319-04298-5_45`, §7 Open Problem 2 `WEB-posting-CFL-hierarchy-II-2015.tex` L1956–1957; **13.7 yrs** since v1 `2013-03-07`)
- **Prior gates:** Gate 2 `PASS` (`watch-3`, `notes/novelty-gate2-watch-3.md`, `2026-12-19T21:03Z–21:06Z`); Audit Round 2 `PASS` (`audit-1`, `AUDIT.md`, `#750`).
- **Window checked:** `2026-12-19T21:13:31Z` – `2026-12-19T21:14:20Z`
- **Verdict:** **`PASS`**

> Independent pre-publication sweep across all mandatory live registries, GitHub Search API + `lluiseriksson` 1,283-repo index, quoted Zenodo queries (incl. `"weakly 1-generic" AND "CFL"` / `"pushdown"`), live arXiv `--no-cache`, **complete `S2 ARXIV:1504.03398/citations` (`85/85`, `next=None`, clearing Gate 2's `429`!)**, and web abstract checks of the *LATA 2019* / *UCNC 2019* *LNCS* chapters finds **0 competing resolutions** showing the relativized CFL hierarchy is infinite relative to random or generic oracles, and **0 citers of `RST15` applying it to the CFL hierarchy**.

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| `tools/novelty_grep.py` (incl. `lluiseriksson` 1,283-repo index & Sweep 7) | 11 terms: `1303.1717`, `1504.03398`, `CFLH`, `CFL hierarchy`, `weakly 1-generic`, `Blum-Impagliazzo`, `random oracle context-free`, `generic oracle context-free`, `context-free hierarchy`, `Sigma_k^{CFL}`, `Yamakami` | `1` incidental line across `1/103` files (`fortnow_Results.md:64`, Fortnow–Yamakami *JCSS* 1996 *Generic Separations* on `PH^G`, already delineated in Gate 2); `0` collisions |
| `tools/isitsolved_watch.py query` | `1303.1717`, `CFL hierarchy random oracle`, `context-free hierarchy generic oracle`, `1504.03398` | `1303.1717`: only our own 2 prior claims (`IIS-C-2952` OP 6, plus OP 5); all other 3 `{}` |
| `POST https://api.figshare.com/v2/articles/search` (`page_size=15`) | `1303.1717`, `CFL hierarchy random oracle`, `context-free hierarchy generic oracle`, `pushdown hierarchy random oracle`, `weakly 1-generic context-free`, `Yamakami context-free hierarchy` | `0` hits on all 5 plain-phrase queries (`1303.1717`: 15 fuzzy numeric noise hits — ecology, polymers, thin films, vision, archaeology) |
| `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` | `1303.1717`, `CFL hierarchy`, `context-free hierarchy`, `weakly 1-generic`, `random oracle polynomial hierarchy`, `generic oracle polynomial hierarchy`, `Yamakami`, `1504.03398` | `total=0` on all 8 |
| Live GitHub Search API (`repositories`) | `"1303.1717"`, `"CFL hierarchy" oracle`, `"weakly 1-generic" "pushdown"`, `"1504.03398" "context-free"` | `total=0` on all 4 |
| Quoted Zenodo API (`zenodo.org/api/records`) | `"1303.1717"`, `"weakly 1-generic" AND "CFL"`, `"weakly 1-generic" AND "pushdown"`, `"CFL hierarchy" AND "random oracle"`, `"context-free" AND "generic oracle"` | `total=0` on all 5 |
| Live `tools/arxiv_fetch.py query --no-cache` | (1) `(all:"CFL hierarchy" OR all:"context-free hierarchy" OR all:"CFLH") AND (all:"random oracle" OR all:"generic oracle" OR all:"weakly 1-generic" OR all:"oracle")`; (2) `au:Yamakami AND (all:"random oracle" OR all:"generic oracle" OR all:"CFL hierarchy" OR all:"weakly 1-generic")`; (3) `all:"weakly 1-generic" AND (all:"polynomial hierarchy" OR all:"CFL" OR all:"pushdown" OR all:"Rossman" OR all:"AC0")` | (1) `1` (`1303.1717v2` itself); (2) `1` (`1303.1717v2` itself); (3) `0` |
| **Semantic Scholar `ARXIV:1504.03398/citations` (`RST15`, clears Gate 2's `429`!)** | `fields=title,year,externalIds&limit=100` | **`85/85` citers (`next=None`)**; **`0/85`** titles match `context-free|context free|cfl|pushdown|yamakami|weakly|generic|1-generic|automata|nfa|pda|npda` |
| OpenAlex `filter=cites:W2963195214` retry (`1303.1717`) | Retry | Still HTTP `429` (disclosed below; mitigated by Gate 2's `S2 15/15` + `OC 9/9` + DataCite) |
| `search_web` | (1) `"Yamakami" ("LATA 2019" OR "UCNC 2019" OR "DLT 2017" OR "IFIP TCS 2014" OR "TPNC 2014") ("CFL hierarchy" OR "random oracle" OR "generic oracle" OR "pushdown")`; (2) `"10.1007/978-3-030-13435-8_4" OR "10.1007/978-3-030-19311-9_20" abstract "CFL" OR "random oracle" OR "generic oracle"` | Confirmed *LATA 2019* (`Anabtawi et al.`) is small one-way finite automata oracle hierarchy and *UCNC 2019* (`Yamakami`, extended in `arXiv:1907.02916`, `.src`-cleared in Gate 2) is nonuniform QFA relativizations; `0` resolutions of `1303.1717` OP 2 |

---

## 2. Gate 2 Uncovered-Scope Status
- **`S2 ARXIV:1504.03398/citations` (`RST15`):** **CLOSED** — `85/85` (`next=None`), `0/85` CFL/pushdown/generic-oracle matches.
- **Zenodo `"weakly 1-generic"` paired queries:** **CLOSED** — `"weakly 1-generic" AND "CFL"` (`0`), `"weakly 1-generic" AND "pushdown"` (`0`).
- ***LATA 2019* / *UCNC 2019* chapter metadata/abstracts:** checked via `search_web` (both distinct automata models; *UCNC 2019* extended version `1907.02916` already `.src`-scanned in Gate 2).

## 3. Remaining Uncovered Scope (Honest Disclosure)
- **`OpenAlex filter=cites:W2963195214`:** still HTTP `429` (`cited_by_count=18` vs Gate 2's `S2 15/15` + `OC 9/9` + DataCite, leaving up to 3 OA-only records—likely duplicates—unenumerated).
- **Paywalled Springer *LNCS* PDFs (not read byte-for-byte):** *SOFSEM 2014* LNCS **8327**:514–525, *LATA 2019* `10.1007/978-3-030-13435-8_4`, *UCNC 2019* `10.1007/978-3-030-19311-9_20`, *IFIP TCS 2014*, *TPNC 2014*, *DLT 2017*; plus uncached `2102.10416` (Jančar–Šíma, unrelated title).
- **Broad Zenodo `"weakly 1-generic" "polynomial hierarchy"` (`59` hits from Gate 2):** not paginated beyond top hits.
- **Scope note:** does not claim `sp`-generic oracles (Fenner–Fortnow–Kurtz 1996) or $\Sigma_k^{\mathrm{CFL}, A} \neq \Pi_k^{\mathrm{CFL}, A}$; classical `PH^G` infinitude for Cohen-generic / weakly 1-generic oracles is delineated (Theorem 3 deduces it from `RST15` as a lemma for the CFL hierarchy).
