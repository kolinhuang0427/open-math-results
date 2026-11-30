# Gate 2 Novelty Audit (`watch-6`): `targets/bulin-1406.6413-zigzag-maltsev-preservation/`

- **Date (UTC):** 2026-11-30
- **Auditor:** `watch-6`
- **Target:** `targets/bulin-1406.6413-zigzag-maltsev-preservation/`
- **Primary Source:** Jakub Bulín, Dejan Delić, Marcel Jackson, Todd Niven, *"A finer reduction of constraint problems to digraphs"*, `arXiv:1406.6413` (published 2014-06-24, updated 2015-12-28; published in *Logical Methods in Computer Science* `11(4:18)`, 2015, `doi:10.2168/LMCS-11(4:18)2015`; noted as having substantial text overlap with *CP 2013* preliminary version `arXiv:1305.2039` / `doi:10.1007/978-3-642-40627-0_17`).
- **Verdict:** **NOVEL (`0` contested overlaps / `0` prior resolutions found)**

---

## 1. Exact Claims Settled in `PROOF.md` (Verified by `verify.py`)

`PROOF.md` settles the preservation of **non-balanced (non-regular)** strong Mal'cev conditions under the Bulín–Delić–Jackson–Niven zigzag digraph reduction $\mathcal{D}(\mathbb{A})$ (`arXiv:1406.6413` / *LMCS* `11(4:18)`, 2015):

1. **Theorem 1 ($\Sigma_{\mathrm{BOOM}}$):** Constructs a 3-variable non-regular strong Mal'cev condition $\Sigma_{\mathrm{BOOM}} = \{g(x,y) \approx g(y,x),\ f(x,y,z,z) \approx g(x,y),\ f(x,y,y,z) \approx g(x,z),\ g(x,x) \approx x,\ f(x,x,x,x) \approx x\}$ satisfied by the two-element zigzag structure $\mathbb{Z}$ and by $\mathbb{E}_1$, yet failing on $\mathcal{D}(\mathbb{E}_1)$ (`|V|=13, |E|=12`) and on $\mathcal{D}(\mathbb{Z})$ (`|V|=79, |E|=84`, both $S$-cases with unique quotient homomorphism).
2. **Theorem 2 & Corollary 2.1 ($\Sigma_{\mathrm{SEP}}$):** Constructs a 4-variable non-regular condition $\Sigma_{\mathrm{SEP}}$ (`g/3`, `f/5`) satisfied by both $\mathrm{WNU}(2)$ and $\mathrm{Maltsev}$, and proves $\mathcal{D}(\mathbb{A}) \models \Sigma_{\mathrm{SEP}} \iff \mathbb{A} \models \mathrm{WNU}(2)$ for subdirect structures ($\pi_l(R) = A$). Shows $\mathbb{C}_2, \mathbb{Z}_2^{\mathrm{core}} \models \Sigma_{\mathrm{SEP}}$ while $\mathcal{D}(\mathbb{C}_2)$ (`|V|=24, |E|=24`) and $\mathcal{D}(\mathbb{Z}_2^{\mathrm{core}})$ (`|V|=78, |E|=80`) fail, proving the preserved class $\mathcal{P}_{\mathcal{D}}$ is **not upward-closed** and **cannot be characterized by any test class $\mathcal{C}$**.
3. **Theorem 3 & Corollary 3.1 ($\Theta^{\Psi}$):** Gives a general join construction $\Theta^{\Psi}$ for any single-symbol $\Psi \in \mathcal{P}_{\mathcal{D}}$ with $\mathbb{Z} \not\models \Theta$, and proves $\mathcal{P}_{\mathcal{D}}$ fails upward closure above every $\mathrm{WNU}(m)$ and $\mathrm{TSI}(m)$ ($m \ge 2$) via rigid cores $\mathbb{Z}_p^{\mathrm{core}}$ (`p | m`, explicitly verified on $\mathbb{Z}_2^{\mathrm{core}}$ `78v/80e`, $\mathbb{Z}_3^{\mathrm{core}}$ `291v/306e`, and $\mathbb{Z}_5^{\mathrm{core}}$, alongside exact WNU arity preservation witness $\mathbb{Z}_3^{\mathrm{core}} \models \mathrm{WNU}(4), \not\models \mathrm{WNU}(3)$).
4. **Companion Scope Boundary (`PROOF.md` `L260-264`):** `L480` defines "balanced" as regular ($\mathrm{var}(u) = \mathrm{var}(v)$), so regular $\ge 3$-variable identities (including 4-ary Siggers) are covered by `thm:preserved_conditions`; Feder–Vardi Theorem 13 on digraphs (`L880-882`) preserves exact WNU arities ($\mathbb{Z}_3^{\mathrm{core}}$); general bipartite-graph Feder–Vardi and Atserias reductions (`L2097-2104`) are explicitly left outside scope.

**Local verification re-run:**
- `.venv/bin/python -u targets/bulin-1406.6413-zigzag-maltsev-preservation/verify.py` exited `0`:
  - Suite 1: `D(E_1) (|V|=13, |E|=12) |= Sigma_BOOM` and `D(Z) (|V|=79, |E|=84) |= Sigma_BOOM` both refuted (`PASS`).
  - Suite 2: `D(E_1) |= WNU(2)` (`PASS`), `D(C_2) (|V|=24, |E|=24) |= Sigma_SEP` refuted across all 4 valid `g|_A` (`PASS`), `D(Z_2^{core}) (|V|=78, |E|=80) |= Sigma_SEP` refuted across all 2 valid `g|_A` (`PASS`).
  - Suite 3: `Z_2^{core}` (`|D|=78, |E|=80`), `Z_3^{core}` (`|D|=291, |E|=306`), `Z_5^{core}`, `Z_3^{core} |= WNU(4)` & `|/= WNU(3)`, and Lemma 2 ground-term quotient (`PASS`).
  - Suite 4: AST audit confirmed `0` float constants, `0` `Div` ops, `0` `float()` calls (`PASS`).

---

## 2. Literature, Citation Graph, and Repository Novelty Checks

### A. Crossref, OpenCitations, and Semantic Scholar Forward Citations
- **Crossref & OpenCitations:**
  - `10.2168/LMCS-11(4:18)2015` (*LMCS* 2015): Crossref `is-referenced-by-count = 9`; OpenCitations `count = 9` (`10.1109/lics65433.2025.00037`, `10.1007/s10601-023-09341-8`, `10.1007/s00493-022-4918-1`, `2014`, `10.1142/s0218196716500600`, `10.1016/j.ejc.2017.10.001`, `10.1137/19m128212x`, `10.1007/978-3-030-72308-8_9`, `10.1007/s00224-018-9905-y`).
  - `10.1007/978-3-642-40627-0_17` (*CP 2013* preliminary paper, `arXiv:1305.2039v2`): Crossref `is-referenced-by-count = 6`; OpenCitations `count = 7`.
- **Semantic Scholar (`DOI:10.2168/LMCS-11(4:18)2015`, 27 citing papers, also logged in `watch/snapshots/arxiv/citing_papers.md` L315–340):**
  - Inspected all 19 arXiv-linked citing papers (`1304.4986`, `1407.1779`, `1507.01776`, `1512.03127`, `1606.09140`, `1608.01628`, `1704.01937`, `1707.09440`, `1811.11737`, `2008.09921`, `2103.08625`, `2107.13809`, `2108.00452`, `2203.16712`, `2205.07528`, `2212.02653`, `2501.17060`, `2604.05231`, plus non-citing recent `2611.14379`) via `export.arxiv.org` metadata/abstracts, and reviewed the remaining non-arXiv titles (`ICALP 2024` `10.4230/LIPIcs.ICALP.2024.150`, `DFU 2017` `10.4230/DFU.Vol7.15301.1`, `GKR 2020`, `AAAI 2015`, `SODA/TCS` entries).
  - None study non-balanced/non-regular strong Mal'cev preservation under $\mathcal{D}(\mathbb{A})$, upward-closedness of $\mathcal{P}_{\mathcal{D}}$, or non-characterizability of $\mathcal{P}_{\mathcal{D}}$ by a test class $\mathcal{C}$. (They address Borel CSPs, smooth/oriented-tree digraphs, PP-constructibility order, PCSPs, VCSPs, pseudovarieties/FMT, and colored edges / Maltsev decision complexity.)

### B. arXiv, Web Search, `isitsolved`, `novelty_grep`, GitHub, and Zenodo
- **arXiv author/keyword search (`au:Bulin OR au:Jackson OR au:Niven OR au:Delic` with strong Mal'cev / non-balanced / finer reduction):** returned only `1406.6413v3` (`2014-06-24`).
- **Web search (`search_web`):** 5 targeted queries covering `"1406.6413"`, `"LMCS-11(4:18)2015"`, `"finer reduction of constraint problems to digraphs"`, `"Sigma_BOOM"`, `"Sigma_SEP"`, `"non-balanced"`, `"upward-closed"`, `"test class"`, and `"Jakub Bulín"`. Returned only references to the primary paper (*CP 2013* / *LMCS 2015*) and general CSP/digraph literature (`0` counterexamples or follow-up resolutions).
- **`tools/isitsolved_watch.py query`:**
  - `1406.6413` -> `counts={}` (`EXIT=0`)
  - `Maltsev` -> `counts={}` (`EXIT=0`)
  - `digraph reduction` -> `counts={}` (`EXIT=0`)
  - `zigzag` -> `counts={'outclaim': 2, 'report': 8}` (unrelated polyomino ideals, Roller Coaster permutations, rowmotion on fences; `EXIT=2` on match)
- **`tools/novelty_grep.py`:** queried `"1406.6413" "1305.2039" "LMCS-11(4:18)2015" "Sigma_BOOM" "Sigma_SEP" "nonbalanced"` across 2,145 files; matched only `watch/snapshots/arxiv/{citing_papers.json,citing_papers.md,last_sweep_report.json,state.json}` (13 lines in `bulin-1406.6413-zigzag-maltsev-preservation` own tracker state; `0` external repo/sweep overlaps).
- **GitHub & Zenodo:**
  - `gh search repos "1406.6413 OR LMCS-11(4:18)2015"`, `gh search repos "LMCS-11(4:18)"`, `gh search repos "zigzag Maltsev digraph"`, `gh search repos "1406.6413"`, `gh search repos "finer reduction digraphs"` -> `[]` (`0` repositories).
  - Zenodo API (`https://zenodo.org/api/records`): `"1406.6413"` -> `total=0`; `"finer reduction of constraint problems to digraphs"` -> `total=0`; `"zigzag" "Maltsev" "digraph"` -> `total=2991` false-positive unrelated hits (top 5: encryption/entomology).

### C. Rate-Limit / Tool Coverage Disclosures
- Semantic Scholar `ARXIV:1406.6413` endpoint and OpenAlex API returned `HTTP 429` (covered instead via Semantic Scholar `DOI:10.2168/LMCS-11(4:18)2015`, Crossref, OpenCitations, and arXiv API).
- `gh search code "1406.6413"` timed out (`HTTP 408`); GitHub repository search (`gh search repos`) and `watch6_sweep.py` GitHub snapshot catalog (`2,030` tracked repos) returned `0` hits.
- Non-arXiv paywalled/proceedings PDFs among the 27 citers were screened by title/venue/abstract metadata only (no full-text PDF bypasses attempted).

## 3. Conclusion

No prior resolution, overlapping preprint, formalization, or counterexample addressing the non-balanced strong Mal'cev preservation problem for $\mathcal{D}(\mathbb{A})$ (`arXiv:1406.6413` / *LMCS* `11(4:18)`, 2015) was found. **Gate 2 novelty status: CLEAR / NOVEL.**
