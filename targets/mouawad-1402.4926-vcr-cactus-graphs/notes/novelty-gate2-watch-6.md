# Gate 2 Novelty Audit (`watch-6`): `targets/mouawad-1402.4926-vcr-cactus-graphs/`

- **Date (UTC):** 2026-11-30
- **Auditor:** `watch-6`
- **Target:** `targets/mouawad-1402.4926-vcr-cactus-graphs/`
- **Primary Source:** Amer E. Mouawad, Naomi Nishimura, Venkatesh Raman, and Sebastian Siebertz, *"Vertex Cover Reconfiguration and Beyond"*, `arXiv:1402.4926` (`vcrecon_full3.tex`, §3 `L1086–1089` & §5 Conclusions `L1709–1710`), *ISAAC 2014* LNCS 8892:452–463 (`DOI:10.1007/978-3-319-13075-0_36`), journal version *Algorithms* 11(2):20 (2018, `DOI:10.3390/a11020020`, which explicitly corrected ISAAC 2014 to restrict `Theorem theorem-cactus` to $|S|, |T| \le k - 2$).
- **Verdict:** **NOVEL (`0` contested overlaps / `0` prior resolutions found)**

---

## 1. Exact Claims Settled in `PROOF.md` (Verified by `verify.py`)

`PROOF.md` settles the open unrestricted cactus `VCR` problem (`vcrecon_full3.tex` §3 `L1086–1089` & §5 `L1709–1710`) in the **affirmative** in full generality:

- **Theorem 1:** Unrestricted length-bounded Vertex Cover Reconfiguration (`VCR`, arbitrary $|S|, |T| \le k$) on any $n$-vertex cactus graph $G$ runs in **$O(n^3)$ time** for both exact shortest-distance computation and constructive shortest reconfiguration sequence recovery ($O(n)$ distance / $O(n^2)$ construction when $|S|, |T| \le k - 1$, settling §3's size-$(k-1)$-to-$(k-2)$ question as well; $O(n^2)$ distance when $\max(|S|,|T|)=k, \min(|S|,|T|) \le k-1$; $O(n^3)$ when $|S|=|T|=k$).
- **Structural Decomposition (Lemmas 1–4, Theorem 2, Corollary 1):** Passes to complement independent sets ($s = n - k + 1$), defines peeling-witnessed $\mathrm{ZeroExit}(I)$ and dependency DAG $D(M)$, proves linear-time confluent greedy decision $\mathrm{DirectSlide}$ (Lemma 2), proves detour elimination across all cases including the **Cactus Odd-Cycle Swap** $M \to M'$ in Subcase 4b (Lemmas 3–4), proves the exact distance formula (Theorem 2) and trapped-component rigidity $\mathrm{dist} = |S \triangle T|$ (Corollary 1), and combines with Mouawad et al. `Theorem theorem-cactus` (Proposition 1) and linear-time block-cut tree DPs (Lemma 5; Query B with 6 cut-vertex states / Query C with 36 states).

**Local verification re-run:**
- `.venv/bin/python -u targets/mouawad-1402.4926-vcr-cactus-graphs/verify.py` exited `0` (`PASS`, Suites 1–5):
  - `28,577` total `(S, T)` pairs matched against exact BFS (`14,698` in Suite 1 + `13,879` in Suite 2 across `280` `(cactus, k)` instances and all 9 slack regimes, including `C4_flower(2)`, `C_4+P_3` `dist=12`, `C_4+P_5` `dist=16`), `7,084` full reconstructed sequences step-verified, Lemma 3 Subcase 4b checked on `C_5+leaf` and `C_5+C_4`, plus large-scale `C_4+P_{25}` (`n=29, dist=56`), `n=35`, and `n=50` sequences verified.
  - Standalone & Suite 5 AST checks: `lines=1546 floats=[] divs=[] float_calls=[]`.

---

## 2. Literature, Citation Graph, and Repository Novelty Checks

### A. Crossref, OpenCitations, Semantic Scholar, and OpenAlex Forward Citations
- **Journal version `DOI:10.3390/a11020020` (*Algorithms* 2018):**
  - Crossref `is-referenced-by-count = 14`; OpenCitations `count = 19`.
  - Inspected OpenCitations citers via Crossref/OpenAlex (`10.1016/j.jcss.2024.103574` Minimum separator reconfiguration, `10.1016/j.jcss.2024.103578` `2209.05145`, `10.1007/s00453-024-01263-y`, `10.1007/s00453-024-01261-0`, `10.1007/978-981-96-2845-2_16` Generalized Token Jumping, `10.1007/978-3-031-75409-8_3` $H$-free ISR, `10.1016/j.dam.2023.01.026`, `10.1016/j.tcs.2022.11.036`, `10.1007/s00224-022-10069-w`, `10.1007/s00236-019-00336-8`, `arXiv:2207.01024`, `arXiv:2510.24226`, `10.4230/LIPIcs.ITCS.2022.36`, etc.): none solve unrestricted `VCR` on cactus graphs.
- **Conference version `DOI:10.1007/978-3-319-13075-0_36` (*ISAAC 2014*):**
  - Crossref `is-referenced-by-count = 24`; OpenCitations `count = 22`; Semantic Scholar `citCount = 44` (all 44 returned and inspected, 2013–2026 including `2606.31815`, `2510.24226`, `2508.10550`, `2410.07060`, `2307.07782`, `2209.05145`, `2207.01024`, `2109.06601`, `2007.01673`, `1707.06775`, `1707.02638`, `1509.06357`, `ItoNZ14`, `1404.0337`, `1403.6347`). Checked full arXiv abstracts of `2510.24226`, `2209.05145`, `2204.10526`, `2410.07060`, `2207.01024`, `2606.31815`: none resolve unrestricted length-bounded `VCR` (`TAR`) on cactus graphs (`Hoang–Uehara ISAAC 2016` covers Token Sliding; `ItoNZ16` matches restricted even-cycle/cactus `Theorem theorem-cactus`).

### B. arXiv, Web Search, `isitsolved`, `novelty_grep`, GitHub, and Zenodo
- **arXiv API searches (`all:"vertex cover reconfiguration" AND (all:cactus OR all:outerplanar OR all:"treewidth 2")`, `all:"token addition" AND all:cactus ...`):** returned `2109.06601v1` (Distributed VCR) and `1402.4926v3` (`0` resolving follow-ups).
- **Web search (`search_web`):** queries covering `"Vertex Cover Reconfiguration"`, `"Independent Set Reconfiguration"`, `"cactus"`, `"outerplanar"`, `"token addition"`, `"k - 2"`, `"Mouawad"` confirmed no published polynomial-time solution or hardness proof for unrestricted cactus `VCR`.
- **`tools/isitsolved_watch.py query`:** `1402.4926`, `Vertex Cover Reconfiguration`, `cactus`, `Mouawad` -> all `counts={}` (`EXIT=0`).
- **`tools/novelty_grep.py`:** queried `"1402.4926" "a11020020" "Vertex Cover Reconfiguration" "cactus" "Mouawad" "Zero-Detour" "10.3390/a11020020"` across 1,849 files; only unrelated cactus graph papers (odd-cycle/theta/Kac-Ward/roman domination) matched (`0` VCR overlaps).
- **GitHub & Zenodo:** `gh search repos "1402.4926"` -> `[]`; `gh search repos "vertex cover reconfiguration cactus"` -> `[]`; `gh search code "1402.4926"` -> only general arXiv index files (`StringologyTimes`, `arXiv-stats`, `arxiv_meta`, etc., `0` solutions); Zenodo `"1402.4926"` -> `total=0` (`"Vertex Cover Reconfiguration" "cactus"` -> `1786` non-relevant matches).

### C. Rate-Limit / Tool Coverage Disclosures
- Semantic Scholar `DOI:10.3390/a11020020` returned `HTTP 404` and `ARXIV:1402.4926` returned `HTTP 429` (all 44 citers were retrieved via `DOI:10.1007/978-3-319-13075-0_36` plus 19 OpenCitations citers on `10.3390/a11020020`).
- Crossref returned `404` on `10.4230/lipics.itcs.2022.36` and `429` on `10.1016/j.jcss.2024.103574` (`10.1016/j.jcss.2024.103574` resolved via OpenAlex to *Minimum separator reconfiguration*). Non-arXiv paywalled full-text PDFs were screened by title/venue/abstract metadata only.

## 3. Conclusion

No prior polynomial-time algorithm or complexity resolution for unrestricted length-bounded `VCR` on cactus graphs (`arXiv:1402.4926` / *Algorithms* 2018 §3 `L1086–1089` & §5 `L1709–1710`) was found through Nov 2026. **Gate 2 novelty status: CLEAR / NOVEL.**
