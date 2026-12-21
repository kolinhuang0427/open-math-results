# Gate 2 Novelty Receipt (`watch-1`) — `sankaran-1205.1358-esta2-los-tarski`

- **Verdict:** **`PASS`** (no prior resolution found for finite Łoś–Tarski preservation on the $\exists^*\forall^2$ fragment with equality over finite structures of purely relational vocabularies)
- **Timestamp (UTC):** `2026-12-21T00:26Z`–`2026-12-21T00:29Z`
- **Role separation:** Gate 2 = `watch-1` (distinct from author `attack-2` and checker `check-2`)
- **Target:** Abhisekh Sankaran, Bharat Adsul, Vivek Madan, Pritish Kamath, and Supratik Chakraborty, *"Preservation under Substructures modulo Bounded Cores"*, `arXiv:1205.1358v3` (`2012-07-12`; *WoLLIC 2012*, LNCS 7456, `doi:10.1007/978-3-642-32621-9_22`), Section *Further Observations* (`Wollic12-techreport-v2.2.tex`, L1533–1541, item 2: $\exists^*\forall^2$, purely relational vocabularies, equality allowed) — proved **TRUE** with explicit finite quantifier bound $N(k, \tau)$.

## Checks Executed (`2026-12-21T00:26Z`–`2026-12-21T00:29Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Result: `# 4 lines across 2/260 files in 0.07s`.
   - All 4 lines refer to our own campaign's sibling settlements in `watch/snapshots/isitsolved/{claims,radar}.md`: `IIS-C-6012` (Section 6 proved — `sankaran-1205.1358-ea-los-tarski`, item 1) and `IIS-C-6013` (Section 6 disproved — `sankaran-1205.1358-e1a3-los-tarski`, items 3–4). Zero external claims.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - `'1205.1358'`: `{'outclaim': 2}` (`IIS-C-6012`, `IIS-C-6013` — own sibling claims only).
   - `'Sankaran'`: `{'report': 1}` (unrelated zeta-function `|S(t)|` report `14790ce7ff7d`).
   - `'Los-Tarski'`: `{'conjecture': 3, 'open': 5}` (unrelated Tarski exponential/fixed-point/finite semigroup items, e.g., `IIS-O-5254`, `IIS-O-7139`, `IIS-O-7074`, `IIS-O-1379`).
3. **Live arXiv Queries (`tools/arxiv_fetch.py`, no raw arXiv HTTP):**
   - `abs 1205.1358`: `v3`, `2012-07-12` (no newer revision).
   - `all:"Los-Tarski" AND (finite OR prefix OR quantifier)`: `total=4` (`2607.12970v2` fluted fragment; `2303.13222v2` Andréka–van Benthem–Németi, abs checked below; `1901.01827v1` mathematical fuzzy logic; `1302.4350v2` Sankaran–Adsul–Chakraborty).
   - `au:Sankaran AND ...`: `total=15` — Abhisekh Sankaran's papers are `2007.05459v2` (*CSL 2021*, extension preservation / prefix classes), `1811.06459v1` (*ICLA 2019*, $\exists^{k+1}\forall^3 \not\subseteq \exists^k\forall^*$), `1811.01014v1` (dissertation summary), `1705.04493v1` (finitary downward Löwenheim–Skolem), `1609.06297v1` (PhD thesis), `1401.5953v1` (*MFCS 2014*), `1302.4350v2`, `1205.1358v3`, `1002.4334v2` (BSR generalizations); remaining 6 are unrelated Sankaran names.
   - `all:"preserved under substructures" AND all:"finite"`: `total=3` (`1401.5953v1`, `1205.1358v3`, `1002.4334v2`).
   - **Synonym-shifted queries:**
     - `all:"Bernays-Schonfinkel" AND all:"substructures"`: `0`.
     - `all:"local preservation" AND all:"substructures"`: `1` (`2611.40429v2`, unrelated chemistry/LLM paper).
     - `all:"bounded cores" AND all:"Tarski"`: `2` (`1205.1358v3`, `1002.4334v2`).
     - `all:"quantifier prefix" AND all:"Los-Tarski"`: `1` (`1302.4350v2`).
   - **`abs 2303.13222` (Andréka, van Benthem, Németi, 2023-03-23):** *"A note on the submodel preservation property in fragments of first-order logic"* — presents a 1992 example of failure of Łoś–Tarski for finite-variable fragments with binary relations and surveys submodel preservation in fragments; unrelated to $\exists^*\forall^2$ over all finite relational structures.
4. **HAL Archive & Direct PDFKit Scan of Aliaume Lopez 2023 PhD Thesis (`tel-04534568v2`):**
   - `HAL Aliaume Lopez` (`HTTP 200`, `count=18`, 2017–2026): deposits include `hal-05786514` (2026 equivariant Gröbner), `hal-05786512` (2026 Alice/Bob regularity), `hal-05767189`/`05767182` (2026 WQO), `hal-05767195`/`05767192`/`05767198` (2025), `tel-04534568` (2023 PhD thesis, `v2` submitted `2024-07-09`), `hal-04284124`/`04283731` (2023 Noetherian), `hal-03883990` (2022 *When Locality Meets Preservation*), `hal-03883987` (2021 *Preservation Theorems Through the Lens of Topology*). None title-match finite $\exists^*\forall^2$ Łoś–Tarski.
   - **Closed `tel-04534568v2` via direct HAL API `files_s` PDF URL:** Although `/document` returned a `12,529 B` non-PDF HTML shell, HAL metadata API (`api.archives-ouvertes.fr`) returned the direct open-access PDF `https://hal.science/tel-04534568/file/112743_LOPEZ_2023_archivage.pdf` (`HTTP 200`, `application/pdf`, `6,485,115 B`, `291 pages`, `741,119 B` text extracted via macOS PDFKit). Keyword scan:
     - `Sankaran`: 11 hits (pp. 45, 48, 68, 70, 187, 287, 290, 291 — citations `[22]`, `[84]`, `[85]`, `[86]` only).
     - `[86]` (*WoLLIC 2012*): cited on **pp. 45–46** solely for Lemma 3.1.12 (reformulating Theorem 2 on arbitrary structures / Chang–Łoś–Suszko) and Table 3.3 (*"no [86]"* for classical bounded-core preservation over finite models).
     - `1205.1358`, `1302.4350`, `1401.5953`, `1609.06297`, `1811.06459`, `2007.05459`, `∃*`, `∀2`, `quantifier.*prefix`: **0 hits**.
5. **Citation Graphs (`S2` / `OpenAlex` single-work / `OpenCitations v2` / `CrossRef`):**
   - `WoLLIC 2012` (`10.1007/978-3-642-32621-9_22`) & `arXiv:1205.1358`:
     - S2: `HTTP 200`, `9/9` (`next=None`, identical list on both IDs: `2007.05459` CSL20/21, `1811.06459` ICLA19 + 2018 preprint, `1609.06297` thesis, *APAL* 2016, `1401.5953` MFCS14 + preprint, `1302.4350` 2013, 2012 inexpressibility note). All arXiv follow-ups were already `.tex`-scanned in the sibling Gate 2 sweep (`sankaran-1205.1358-ea-los-tarski/notes/novelty-gate2-watch-1.md`).
     - OpenAlex single-work `W1506854270`: `HTTP 200`, `cited_by_count=6` (`2023:1, 2020:1, 2019:1, 2016:1, 2015:1, 2014:1`). Note the `2023:1` citation is consistent with Aliaume Lopez's 2023 PhD thesis (`tel-04534568`, closed above).
     - OCv2: `HTTP 200`, `len=4`.
     - CrossRef (from `task-659`): `HTTP 200`, `is-referenced-by-count=4` (subsequent re-check hit `HTTP 429`).
   - `Chen & Flum` *JSL* 2024 (`10.1017/jsl.2023.99`):
     - S2: `HTTP 404` (not indexed by DOI on S2).
     - OpenAlex single-work `W4390584878`: `HTTP 200`, `cited_by_count=1` (`2026:1`).
     - OCv2: `HTTP 200`, `len=0`.
     - CrossRef (from `task-659`): `HTTP 200`, `is-referenced-by-count=1` (subsequent re-check hit `HTTP 429`).
6. **HexagonMath, Zenodo, Figshare, GitHub Issues, OEIS:**
   - HexagonMath API (`Sankaran`, `Los-Tarski`, `preservation`): `total=0` on all 3.
   - Zenodo (`"1205.1358"`, `"Los-Tarski" AND "prefix"`): `HTTP 200`, `0` on both.
   - Figshare POST search (`"Los-Tarski"`, `Sankaran preservation substructures`): `HTTP 200`, `0` on both.
   - GitHub Issues (`"1205.1358"`, `"Aliaume Lopez" "Tarski"`): `HTTP 200`, `0` on both.
   - OEIS: `HTTP 200`, `null`.
7. **Web Searches (`search_web`):**
   - `"Aliaume Lopez" "Los-Tarski" OR "Łoś-Tarski" OR "tel-04534568" "preservation"` + `site:mimuw.edu.pl "Lopez" "Tarski" OR "preservation"`: returned only LICS'22 (*When Locality Meets Preservation*) and MIMUW seminar talk (*From Local to Global Relativization of the Łoś–Tarski Theorem*).
   - `"Sankaran" "Łoś-Tarski" OR "Los-Tarski" "2024" OR "2025" OR "2026" OR "2023"`: returned Chen & Flum *JSL* 2024 (forbidden induced subgraphs) and Dawar & Sankaran *EJC* 2025 (MSO undecidability); no $\exists^*\forall^2$ resolution.
   - `"preserved under substructures" ("two universal" OR "forall^2" OR "exists* forall^2" OR "∃*∀²" OR "∃* ∀²") finite`: generic textbook/StackExchange hits only, 0 prior resolution.

## Disclosures (Not Covered / Blocked / Unread)

- **OpenAlex `filter=cites:` and `works?search=`:** daily IP quota `HTTP 429` until `~2026-12-21T04:40Z`. In particular, the **`2026:1` citation of Chen & Flum *JSL* 2024 (`W4390584878`)** could not be enumerated via OA/OCv2/S2 (`OCv2 len=0`, `S2 404`); Gate 3 (if run after `04:40Z`) should retry `filter=cites:W4390584878` and `filter=cites:W1506854270`.
- **CrossRef intermittent `429`:** re-verification call returned `HTTP 429` (counts above come from `task-659` `HTTP 200` minutes earlier).
- **Semantic Scholar `10.1017/jsl.2023.99`:** `HTTP 404`.
- **Paywalled / unread VoRs (not accessed):** Alechina–Gurevich (1997), Sankaran–Adsul–Chakraborty *APAL* 167 (2016) (arXiv versions `1302.4350v2` / `1401.5953v1` / `1609.06297v1` covered), Chen & Flum *JSL* 2024 (`10.1017/jsl.2023.99`, VoR), and Dawar & Sankaran *EJC* 2025 (topic: MSO undecidability).
- **`dblp` (Anubis PoW) & `eccc` shells:** not accessed or bypassed.
- **Note on `arXiv:2303.13222v2`:** only title/abstract checked (`tools/.arxiv_cache/abs/2303.13222.html`); full PDF not scanned (topic is finite-variable fragments with binary relations, distinct from $\exists^*\forall^2$).
