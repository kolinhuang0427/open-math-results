# Gate 2 Novelty Review — `avanzini-1309.2394-lmpo-ps-unsound`

- **Reviewer:** `watch-4` (independent of author `scout-1` and Gate 1 `check-1`; `watch-4` is excluded from Gate 3 on this target)
- **Timestamp (UTC):** `2026-12-24T00:18:26Z`
- **Verdict:** **PASS** (no prior proof or refutation found for `LMPO` with parameter substitution soundness for `FP`)

## 1. Source & VoR Verification

- **DOI redirect:** `https://doi.org/10.2168/LMCS-9(4:9)2013` → `https://lmcs.episciences.org/807` (downloaded `scratch/lmcs-807.pdf`, 42 pp., *LMCS* `9(4:9):1–42`, 2013).
- **VoR p. 38** (exact match): *"LMPO could benefit from parameter substitution, we conjecture that the resulting order is still sound for FP."*
- **arXiv e-print** (`scratch/1309.2394/paper.tex:4125–4128`):
  ```tex
  We emphasise that parameter substitution significantly increases the strength of
  \POPSTAR, 13 examples are provable by \POPSTARP\ but neither by \POPSTAR\ nor \LMPO.\@
  \LMPO\ could benefit from parameter substitution,
  we conjecture that the resulting order is still sound for $\FP$.
  ```
- **Earlier open statement** (`arXiv:1201.2553v2`, `experiments.tex:40`): *"Whether this extension is also possible for \LMPO~remains currently unknown."*

## 2. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `0/542` lines matched.
- **`tools/isitsolved_watch.py query`:** `1309.2394` `{}`, `LMPO` `{}`, `Avanzini Moser` `{}`.
- **`lefttosolve.com`:** `0` hits.
- **`hexagonmath.org`:** `0`/`0` hits.
- **`figshare`:** `0` / 5 unrelated hits.
- **`zenodo`:** `1309.2394` → `0` (`LMPO substitution` → 15k noise hits).
- **`datacite`:** `0`/`0` hits.
- **`hal` (`api.archives-ouvertes.fr`):** `0`/`0` hits.
- **`GitHub` repos / issues:** repos `0`, issues `3` unrelated.

## 3. Citation Graph & Sibling Papers

- **Semantic Scholar (`S2`):** HTTP `429` on 1 shot (stopped cleanly; no retry). Note `TARGET.md` recorded **19** citations before hitting `429` (7 beyond `OCv2`'s 12).
- **OpenAlex (`OA`):** Held off until `~2026-12-24T04:40Z` (prior `429`).
- **OpenCitations (`OCv2`, `doi:10.2168/lmcs-9(4:9)2013`):** **12/12** citers:
  - `arxiv:1911.06578` / `10.4204/eptcs.311.4` (*Smarter Features, Simpler Learning?*) — unrelated.
  - `10.23638/lmcs-13(1:6)2017` → `lmcs.episciences.org/3123` (Kop–Middeldorp–Sternagel 2017, *Complexity of Conditional Term Rewriting*, PDF saved to `scratch/lmcs-3123.pdf`, 659,824 B) — zlib text scan: `0` hits for `LMPO`, `light multiset`, `parameter subst`, `Polynomial Path`, `Avanzini`.
  - `10.1145/2858949.2784753` / `10.1145/2784731.2784753` (Avanzini & Dal Lago 2015, *Analysing the Complexity of Functional Programs: Higher-Order Meets First-Order*) — arXiv long version `1506.05043v1` e-print grep: `0` hits.
  - `10.1016/j.tcs.2015.03.003` (Avanzini, Eguchi & Moser 2015, *A New Order-Theoretic Characterisation of the Polytime Computable Functions*) — arXiv sibling `1201.2553v2` asks the same open question (`experiments.tex:40`); no refutation of `LMPO+PS`.
  - `10.1016/j.ic.2015.12.007` (Avanzini & Moser 2016, *A Combination Framework for Complexity*) — arXiv `1302.0973v1` e-print grep: `0` hits.
  - `10.1007/978-3-031-57231-9_4` (Baillot, Dal Lago, Kop & Vale 2024, *On Basic Feasible Functionals and the Interpretation Method*, FoSSaCS 2024; higher-order cost–size tuple interpretations characterizing `BFF_2`).
  - `10.1093/logcom/exz026` (Powell 2019, *A Proof-Theoretic Study of Abstract Termination Principles*) — unrelated topic.
  - `10.1007/978-3-319-08918-8_18` (Hirokawa & Moser 2014, *Automated Complexity Analysis Based on Context-Sensitive Rewriting*).
  - `10.1007/978-3-319-08918-8_13` (De Carvalho & Simonsen 2014, *An Implicit Characterization of the Polynomial-Time Decidable Sets by Cons-Free Rewriting*).
  - `10.1016/j.ic.2018.05.007` (Moser & Schaper 2018, *From Jinja Bytecode to Term Rewriting*).
- **`OCv2` 2nd-hop (across 9 key hop-1 DOIs):** **85 unique IDs** (`lmcs-13(1:6)2017`: 3, `j.tcs.2015.03.003`: 5, `j.ic.2015.12.007`: 22, `2784731.2784753`: 46, `978-3-031-57231-9_4`: 2, `exz026`: 1, `j.ic.2018.05.007`: 9, `978-3-319-08918-8_18`: 8, `978-3-319-08918-8_13`: 3).
  - All **11 unique arXiv IDs** (`1802.00640v5`, `1902.06056v3`, `1911.06578v2`, `2002.07262v3`, `2202.01769v3`, `2305.11741v3`, `2305.18250v4`, `2309.01261v4`, `2408.08236v4`, `2409.17714v4`, `2507.12918v2`) checked via arXiv API titles+abstracts: `0` hits for `lmpo`, `light multiset`, `parameter subst`, `pop*`, `polynomial path order`, `unsound`, `counterexample`.

## 4. Exact arXiv & Web Queries

- **arXiv API (`export.arxiv.org/api/query`):**
  - `all:"light multiset path order"` → `0`
  - `all:"polynomial path order" AND all:"parameter substitution"` → `0`
  - `au:Avanzini AND (all:LMPO OR all:path+order OR all:POP)` → `6` (`1312.7284v2`, `1309.2394v2`, `1209.3793v1`, `1201.2553v2`, `1010.1128v3`; e-prints `1312.7284`, `1302.0973`, `1506.05043` gave `0` hits for `\bLMPO\b|light multiset|parameter subst`; `1209.3793` only compares `POP*`/`POP*_ps` to `LMPO`, `conclusion.tex:11` mentions parameter substitution)
  - Title lookups for `New Order-Theoretic Characterisation`, `On Basic Feasible Functionals`, `Combination Framework for Complexity`, `Higher-Order Meets First-Order`, `From Jinja Bytecode to Term Rewriting` → mapped to known IDs above (`0` for the two non-arXiv items).
- **`search_web` queries (10 listed below):**
  1. `"light multiset path order" "parameter substitution"`
  2. `"LMPO" "parameter substitution" (Avanzini OR Moser OR unsound OR counterexample OR polytime OR conjecture)`
  3. `"10.23638/LMCS-13(1:6)2017" OR ("A New Order-Theoretic Characterisation of the Polytime Computable Functions" LMPO)`
  4. `"LMPO" "parameter substitution" site:uibk.ac.at OR site:d-nb.info OR site:htwk-leipzig.de OR site:inria.fr`
  5. `("Avanzini" "Moser" "LMPO" "still sound") OR ("LMPO" "parameter substitution" "exponential") OR ("LMPO_ps") OR ("LMPO^ps") OR ("LMPOps")`
  6. `"sPOP*" "LMPO" "parameter substitution" Avanzini OR Eguchi OR Moser OR Marion`
  7. `"Martin Avanzini" thesis "LMPO" OR "parameter substitution" "Automated Complexity Analysis of Term Rewriting"` → identified PhD thesis *Verifying Polytime Computability Automatically* (Innsbruck, 2013)
  8. `"Naohi Eguchi" ("LMPO" OR "light multiset") OR "TcT" "LMPO" "parameter substitution"` (`0` hits)
  9. `"Verifying Polytime Computability Automatically" "LMPO" "parameter substitution"`
  10. `("On Basic Feasible Functionals and the Interpretation Method" "LMPO") OR ("Marion" "LMPO" "parameter substitution" 2014..2025)`
  - No prior proof, refutation, or `LMPO_ps` counterexample appeared in any result.

## 5. Disclosed Residuals

1. `S2` returned HTTP `429` (`TARGET.md` recorded 19 citations prior to rate-limiting, so **7 citers beyond `OCv2`'s 12** were not independently enumerated here).
2. `OpenAlex` held off until `~2026-12-24T04:40Z`.
3. Non-arXiv / paywalled hop-1 texts not read in full: `10.1016/j.tcs.2015.03.003` (journal version; arXiv `1201.2553v2` checked instead), `10.1016/j.ic.2018.05.007`, `10.1007/978-3-319-08918-8_{13,18}`, `10.1093/logcom/exz026`, `10.1007/978-3-031-57231-9_4` (and its 2025 *LMCS* expanded version).
4. Martin Avanzini's 2013 PhD thesis PDF (*Verifying Polytime Computability Automatically*) was not downloaded/grepped (web search summaries only).
5. `74` non-arXiv `OCv2` hop-2 IDs were not individually resolved/read.
6. `DBLP` not queried (Anubis PoW).
7. Note on `lmcs-3123.pdf` scan: raw `zlib` stream scan (no `pdftotext`/`pypdf` installed in `.venv`); compressed FlateDecode text checked, font-encoding/ToUnicode remapping could theoretically obscure tokens though ASCII strings `Avanzini`/`LMPO` normally appear directly or via citations.
