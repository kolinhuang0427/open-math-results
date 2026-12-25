# Gate 2 Novelty Check — `verbitsky-1704.02237-five-vertex-ext-index`

- **Reviewer:** `watch-2` (independent of `scout-2`; excluded from Gate 3 on this target)
- **UTC:** `2026-12-24T16:26:26Z` (finalized after follow-up scans)
- **Verdict:** **`PASS`** (0 real collisions found across primary source `1704.02237v5`, `S2=9/9` + `OCv2=4/4` + `CR=1`, 6 OA citing `.tex` e-prints, all 7 registries, `arXiv API`, and `search_web`; **scope note below quoting verbatim §7 Items 3 & 5 for Gate 3**)

## 1. Primary Statement, License & Scope Verification

- **Source:** `arXiv:1704.02237v5` (`lmcs-revised.tex`, 91,850 chars; published *LMCS* **15**(1:25)2019, `doi:10.23638/LMCS-15(1:25)2019`, landing `https://lmcs.episciences.org/5261`, pure diamond OA; conference version *CSL 2017* *LIPIcs* **82**:40:1–40:16, `doi:10.4230/LIPIcs.CSL.2017.40`).
- **Verbatim §7 Conclusion Items 3 & 5 (`lmcs-revised.tex`):**
  - **Item 3:**
    > Note that Lemmas \ref{lem:alice} and \ref{lem:alice-lower} show the following hierarchy of graph parameters: $(1/2-o(1))\,\ell\le E[F]\le W^*[F]\le W[F]\le D[F]\le\ell$, where $\ell$ is the number of vertices in $F$. It seems that we currently have no example separating the parameters $W[F]$ and $D[F]$ or the parameters $E[F]$ and $W^*[F]$. An important question is whether or not $E[F]=(1-o(1))\ell$.
  - **Item 5:**
    > We have checked that $D[F]=W[F]=\ell$ for all $F$ with $\ell\le4$ vertices excepting for the paw graph and its complement. Since it remains open whether the equality holds true for all larger graphs, it seems reasonable to examine the pattern graphs on 5 vertices. If there is a 5-vertex $F$ with $W[F]=4$, the resulting decision procedure for $\mathrm{IndSubgr}(F)$ would be competitive to (or, at least comparable with) the currently known algorithmic results for 5-vertex induced subgraphs~\cite{FloderusKLL13,WilliamsWWY15}.
- **Scope note for Gate 3:** `TARGET.md` narrows Items 3 & 5 to *"Does any 5-vertex (or larger) graph `F` have `E[F]=3` (or `W*[F]=3`, `W[F]=3`, `D[F]=3`)?"* and answers **NO** (`E[F]≥4` for all `|V(F)|≥5`, plus `E[C_4]=E[2K_2]=4` so `E[F]=W*[F]` for all `|V(F)|≤4`). That genuinely strengthens `Sb. Math.` 2021 (`1902.03648`) from `D[F]≥4` to `E[F]≥4` and rules out `=3` separations, while **leaving open** the broader questions of whether `W[F]=4` (or `D[F]=4`) for some 5-vertex `F` and whether `E[F]<W*[F]` occurs for `|V(F)|≥5`.

## 2. Local Dedup (`targets/`)

- Scanned `targets/` directory names and `TARGET.md` bodies (first 4,000 chars) for `1704.02237|verbitsky|extension\s+index|CSL\.2017\.40|LMCS-15\(1:25\)`:
  - Directory match: `verbitsky-1704.02237-five-vertex-ext-index` (self only). Other body matches (`harary-*`, `kobler-*`, `rtvv-*`, `tinhofer-*`) are unrelated bibliography mentions.

## 3. Citation Graph Coverage (`OpenAlex` SKIPPED — `$0` until `2026-12-25T04:40Z`)

- **`10.23638/LMCS-15(1:25)2019` (LMCS 2019):**
  - `Crossref`: HTTP `200`, `cited_by=1`.
  - `OCv2`: HTTP `200`, **4/4** records (`10.22405/2226-8383-2024-25-3-299-334`, `10.1145/3641547` = `2111.11470`, `10.4213/sm9259` + `10.1070/sm9259` = `1902.03648`).
  - `S2 DOI`: HTTP `200`, **9/9** citers fetched (superset incl. `2402.02567`, `2210.13437`, `2111.11470`, `1902.03648`, `1802.02143`, `1607.08067`, `10.1134/S0032946018030079`, Grädel–Courcelle 2019 abstracts, Zhukovskii 2019 Russian duplicate record).
- **`10.4230/LIPIcs.CSL.2017.40` (CSL 2017):**
  - `Crossref`: HTTP `404`. `OCv2`: HTTP `200`, **4/4** (same 4 as LMCS). `S2 DOI`: HTTP `404`. `S2 ARXIV:1704.02237`: HTTP `429` (stopped immediately!).

## 4. OA Full-Text Scans (6 arXiv E-Prints — All Clean)

Scanned for `E[F]`, `W*[F]`, `EA_3|EA_k|extension index`, `K_3 □ K_3|CIRC|Paley|C_5[C_5]|bowtie|house|bull`, `5-vertex|five-vertex`:
1. **`arXiv:1902.03648`** (Kudryavtsev–Makarov–Shlychkova–Zhukovskii, *Sb. Math.* 2021, `.tex` 21,674 chars — Russian; cites `VerbitskyZ17`; `0` hits on `EA_3`/`E[F]`/`K_3□K_3`/`CIRC`/`C_5[C_5]`; note `scout-2` also read the 13 pp. PDF confirming it proves `D[F]≥4` only via EF games).
2. **`arXiv:2111.11470`** (Yarovikov–Zhukovskii, *TOCL* 2024, `.tex` 152,054 chars): FO quantifier-depth-4 spectrum; cites `verbitsky_induced` only; `0` hits on `E[F]`/`EA_3`/`five-vertex`.
3. **`arXiv:2402.02567`** (Demin–Zhukovskii, *LICS* 2024, `.tex` 173,801 chars): finite random structures; cites `VZ1` only; `0` hits on `E[F]`/`EA_3`/`5-vertex`.
4. **`arXiv:2210.13437`** (Malyshkin–Zhukovskii, *EJP* 2025, `.tex` 85,677 chars): logical convergence laws; cites `VZ` only; `0` hits on `E[F]`/`EA_3`.
5. **`arXiv:1802.02143`** (Verbitsky–Zhukovskii, *TOCL* 2019, `.tex` 72,197 chars): non-induced subgraph isomorphism; `0` hits on `EA_3`/`E[F]`/`K_3□K_3`.
6. **`arXiv:1607.08067`** (Verbitsky–Zhukovskii, *MST* 2019, `.tex` 72,814 chars): precursor non-induced subgraph isomorphism; `0` hits on `EA_3`/`E[F]`/`5-vertex`.

## 5. Mandatory Registries & Search Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
  - `'1704.02237'`, `'LMCS-15(1:25)2019'` -> `counts={}`.
  - `'extension index'` -> `counts={'outclaim': 3, 'program': 1, 'report': 146}` (unrelated, e.g., VOA `IIS-C-0686`).
  - `'Verbitsky'` -> `counts={'outclaim': 1}` (unrelated: Hollenbeck–Verbitsky 2010 `IIS-C-3781`).
- **`lefttosolve.com`:** `q=1704.02237` -> HTTP `200`, `total=20` (unrelated fallback, e.g., `arxiv-2610.17046`).
- **`hexagonmath.org`:** `1704.02237` -> HTTP `200`, `total=0`.
- **`zenodo.org`:** `1704.02237` -> HTTP `200`, `total=0`.
- **`hal.science`:** `1704.02237` -> HTTP `200`, `numFound=0`.
- **`datacite.org`:** `1704.02237` -> HTTP `200`, `total=0`.
- **`figshare.com` (POST):** `1704.02237` -> HTTP `200`, unrelated (`27377379`).
- **`GitHub`:** repos `"1704.02237"` -> `0`; issues `"1704.02237"` -> `0`.
- **`arXiv API`:**
  - `all:"extension index" AND all:"graph"` -> `0`.
  - `au:Verbitsky AND all:"induced subgraph"` -> `1` (`1704.02237v5` itself).
  - `au:Zhukovskii AND all:"induced subgraph"` -> `7` (only `1902.03648v1` and `1704.02237v5` relevant; remaining 5 are random-graph sparsity/functionality/holes).
- **`search_web` queries (7):**
  1. `"1704.02237" OR "LMCS-15(1:25)2019" OR "CSL.2017.40" "Verbitsky"`
  2. `"Verbitsky" "Zhukovskii" "extension" "quantifier depth" OR "width" OR "E[F]" OR "W*[F]"`
  3. `"extension axiom" "EA_3" OR "five-vertex" OR "5-vertex" "Verbitsky" OR "Zhukovskii"`
  4. `"2-e.c." "avoiding" OR "free" "house" OR "bull" OR "P5" OR "bowtie"`
  5. `"2-e.c." "Paley" OR "circulant" "induced" "5-vertex" OR "five-vertex" OR "forbidden"`
  6. `"Kudryavtsev" "Zhukovskii" "induced subgraph" "extension" OR "E[F]" OR "W*[F]"`
  7. `"2-existentially closed" "five-vertex" OR "5-vertex" OR "every 2-e.c. graph contains"`

## 6. Disclosed Residuals (for Gate 3)

1. **Unread citers:** `10.22405/2226-8383-2024-25-3-299-334` (Shefrukova 2024, sparse random graphs 0-1 law), `10.1134/S0032946018030079` (Popova 2018, random hypergraphs), Grädel–Courcelle 2019 workshop abstracts (`CorpusId:211263831`).
2. **2-e.c. graph literature check:** Verify no Bonato / Cameron / Baker–Bonato–Brown–Higgs survey explicitly notes the union of `K_3 □ K_3`, `CIRC(13,{1,2,4})`, `C_5[C_5]` avoids all 34 5-vertex graphs (no hit surfaced in web search).
3. **`OpenAlex`** (`$0` daily budget until `2026-12-25T04:40Z`; `S2 ARXIV:1704.02237` returned `429`).
4. **Scope framing check (G3):** Ensure `INDEX.md`/promotion clearly labels this as ruling out `E[F]=3`/`W*[F]=3`/`W[F]=3`/`D[F]=3` for `|V(F)|≥5` (and `E[F]=W*[F]` for `|V(F)|≤4`), NOT solving §7 Item 5's `W[F]=4` question or §7 Item 3's general `E[F]<W*[F]` separation.
