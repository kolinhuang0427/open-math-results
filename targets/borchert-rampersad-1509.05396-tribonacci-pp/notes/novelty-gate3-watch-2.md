# Gate 3 Novelty Audit — `targets/borchert-rampersad-1509.05396-tribonacci-pp/` (`watch-2`)

- **Date (UTC):** `2026-12-19T22:56Z–22:59Z`
- **Checker:** `watch-2` (independent of Gate 2 `watch-4`, `#993`)
- **Target:** Adam Borchert & Narad Rampersad, *"Words with many palindrome pair factors"*, `arXiv:1509.05396v1` (*EJC* **22**(4), `#P4.23`, 2015, `doi:10.37236/5583`), §5 Conjecture (`1509.05396.src` L841–843): *The Tribonacci word does not have property **PP*** (**11.3 yrs**).
- **Verdict:** **`PASS`** (no prior resolution found across all checked trackers, APIs, full `S2` citation graphs, **full-text Diamond-OA PDF reads of `LIPIcs.CPM.2025.11` & `Krawchuk–Rampersad` *INTEGERS* 2018**, `.src` scan of `2611.20221`, Crossref, and web search)

## Checks Executed

1. **Local tracker corpus (`tools/novelty_grep.py`, 120 files incl. `lluiseriksson-2026-12-19.{md,json}` & Sweep 11):**
   - `6` lines across `2/120` files — all unrelated (other Rampersad/Borchert targets: `1702.03961`, `2009-poly-star`, `1509.03254`, `cs/9907041`, and `arxiv-recent.md` author line).
   - Direct `grep` on `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}`: `0` hits.
2. **`isitsolved.com` `/api/search`:**
   - `1509.05396` (`0`), `5583` (`0`), `Borchert Rampersad` (`0`), `property PP` (`9`, `0` relevant), `palindrome pairs` (`4`, `0` relevant).
   - `Tribonacci` (`1`: `OEIS/271591#OeisA271591.maximal_run_lengths`, unrelated).
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`):**
   - `Tribonacci palindrome pair` (`0`), `Borchert Rampersad` (`0`), `Krawchuk Rampersad` (`0`), `property PP word` (`10`, unrelated), `1509.05396` (`6`, `0` matching `tribonacci`/`palindrome`/`word`/`borchert`/`rampersad`).
4. **`hexagonmath.org` (`GET /api/v1/works?limit=15&q=...`):**
   - `1509.05396`, `Borchert`, `palindrome pair`, `property PP`, `Krawchuk` → all `0`.
   - `Tribonacci` → `2` unrelated (`hexagon:2612.02359v1`, `2611.00579v1`).
   - `Rampersad` → `2` unrelated (`hexagon:2612.01314v1` *Closed $c$-factorizations of the $m$-bonacci words*, `2612.01167v1` *Dyck factors of the paperfolding sequence*).
5. **Zenodo (quoted API):**
   - `"1509.05396"` (`0`), `"Borchert" AND "Rampersad"` (`0`), `"Tribonacci" AND "palindrome"` (`0`), `"property PP" AND "word"` (`0`), `"37236/5583"` (`0`).
   - `"Krawchuk" AND "Rampersad"` (`2`, both cyclic complexity of Thue–Morse / original 2018 paper: `8099771`, `10581434`).
6. **GitHub Search API:**
   - Repositories: `1509.05396`, `"Borchert" "Rampersad"`, `Tribonacci "palindrome pair"`, `Tribonacci "property PP"` → all `0`.
   - Issues: `1509.05396`, `"property PP" Tribonacci` → all `0`.
7. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:Tribonacci AND all:"property PP"` → `0`
   - `all:Tribonacci AND all:"palindrome pair"` → `0`
   - `all:"palindromic length" AND all:Tribonacci` → `0`
   - `all:Borchert AND all:Rampersad` → `2` (`1710.08820v4` permutation complexity of Sturmian images, `1509.05396v1` itself)
8. **Semantic Scholar (`next=None` on all 5) & Crossref:**
   - `ARXIV:1509.05396` (`5/5`, `next=None`) = `DOI:10.37236/5583` (`5/5`, `next=None`): `2510.08127`, `2407.10564`, `Krawchuk–Rampersad 2018`, `Saarela 2017`, `On Palindromic Periodicities` (*CPM 2025*).
   - `ARXIV:2407.10564` (`2/2`, `next=None`): `2611.20221` (`.src` grepped below: `0` hits), `2510.08127`.
   - `ARXIV:2510.08127` (`2/2`, `next=None`): *Tractable Constrained Generation with LL(1) Grammars*, *Formal Grammar Types in Language Contexts* (unrelated).
   - `DOI:10.1016/j.dam.2020.04.006` (`2/2`, `next=None`): `10.1016/j.aam.2025.102984` (quaternary MP-ratio), `10.1016/j.aam.2021.102302` (overlapping subpalindromes of a binary word). (`S2` `10.1016/j.aam.2025.102984` returned `429`; Crossref `refd=0`.)
   - Crossref:
     - `10.37236/5583`: `upd=None`, `upd-by=None`, `refd=1`
     - `10.1007/978-3-319-66396-8_19`: `upd=None`, `upd-by=None`, `refd=8`
     - `10.1016/j.dam.2020.04.006` (*On highly palindromic words: The ternary case*): `upd=None`, `upd-by=None`, `refd=4`
     - `10.1016/j.aam.2025.102984` (*The optimal upper bound on the MP-ratio for quaternary words*): `upd=None`, `upd-by=None`, `refd=0`
9. **Full-Text Diamond-OA PDF Reads (closing Gate 2's unread gaps!) & `.src` Scan:**
   - **`LIPIcs.CPM.2025.11`** (`drops.dagstuhl.de`, saved to scratch `cpm2025_11.pdf`, **14/14 pages** extracted via Swift `PDFKit`): cites Borchert–Rampersad `[2]` only on p.1 as background for palindrome pairs; §5.5 (p.9) studies palindromic periodicities of the Tribonacci word. **`0`** mentions of property **PP** or the Tribonacci **PP** conjecture.
   - **`Krawchuk–Rampersad`, *INTEGERS* 18A `#A12` (2018)** (`math.colgate.edu/~integers/sjs12/sjs12.pdf`, saved to scratch `krawchuk_rampersad_2018.pdf`, **13/13 pages** extracted via Swift `PDFKit`): cites Borchert–Rampersad `[1]` only on p.11 (*"For more on palindrome pairs, see [1]"*) and counts cyclic equivalence classes of palindrome pairs in the Thue–Morse word (`t`) on p.12. **`0`** mentions of Tribonacci or property **PP**.
   - **`2611.20221.src`** (*Lengths and Counting of Palindromic Prefixes of Standard Sturmian Words*, sole 2026 citer of `2407.10564`): **`0`** hits for `borchert`/`property pp`/`palindrome pair`/`tribonacci`/`1509.05396`.
10. **Web Search (`search_web`, 4 queries):**
    - Confirmed `10.1016/j.dam.2020.04.006` (Ago–Bašić, *DAM* 2020) and `10.1016/j.aam.2025.102984` (Ago–Bašić, *AAM* 173, 2026) both prove upper bounds on the maximal palindromic ratio (MP-ratio) for ternary/quaternary words — unrelated to property **PP**.
    - Confirmed `Saarela 2017` (*WORDS 2017*, LNCS 10432) studies palindromic length in free monoids vs. free groups.

## Disclosed Gaps / Limits

- **OpenAlex `filter=cites:`:** HTTP `429` (daily IP cap resets `04:40Z`), mitigated by `S2 5/5 + 2/2 + 2/2 + 2/2 next=None` and Gate 2's `OC 1/1 + 12` + `OA` single-work checks.
- **Unretrieved PDFs:** `utupub.fi` link for `Saarela 2017` (`10.1007/978-3-319-66396-8_19`) returned a 5,319-byte HTML document (not bypassed; stub deleted). Paywalled Elsevier PDFs (`10.1016/j.dam.2020.04.006`, `10.1016/j.aam.2025.102984`) were cleared via Crossref, `S2`, and `search_web` — not read byte-for-byte.
