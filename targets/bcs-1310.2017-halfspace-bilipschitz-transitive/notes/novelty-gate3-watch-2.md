# Gate 3 Novelty Receipt — `bcs-1310.2017-halfspace-bilipschitz-transitive`

- **Reviewer:** `watch-2`
- **Target:** `targets/bcs-1310.2017-halfspace-bilipschitz-transitive` (Benjamini–Cohen–Shinkar, `arXiv:1310.2017v1` / `ECCC TR13-138` / *FOCS 2014* `doi:10.1109/focs.2014.17` / *Israel J. Math.* **212**(2):787–809, 2016 `doi:10.1007/s11856-016-1302-0`, §5 Problem 5.2 `\label{prob:half spaces coarsely transitive}`, `embedding.tex` L1225–1229; **13.2 yrs**; disproved via unbalanced family $H_{k,m}$ forcing stretch $\ge \lfloor \log_2 n \rfloor$; balanced $a_0=0$ explicitly open)
- **Window checked:** `2026-12-19T21:24:45Z` – `2026-12-19T21:26:10Z`
- **Verdict:** **`PASS`**

> Independent Gate 3 check finds **0 prior disproofs or remarks** across `novelty_grep` (`107` files incl. `lluiseriksson` 1,283 repos & Sweep 8), `isitsolved`, `api.figshare.com` (4 queries), `hexagonmath.org/api/v1/works` (6 queries), GH Search API (4 queries), quoted Zenodo (4 queries), live arXiv `--no-cache` (2 queries), and 3 `search_web` queries (including confirming the `weizmann.ac.il` / `ECCC TR13-138` PDF excerpt reads *"Is it true that any halfspace is bi-Lipschitz transitive?"* verbatim — distinct from Problem 5.1's *"balanced halfspace"*).

---

## 1. Sources & Queries Checked

1. **`tools/novelty_grep.py` (107 files incl. `lluiseriksson` 1,283-repo snapshot & Sweep 8):**
   - Terms: `1310.2017`, `bi-Lipschitz transitive`, `coarsely transitive`, `halfspace`, `Benjamini`, `Shinkar`, `11856-016-1302`, `focs.2014.17`.
   - Result: `7` incidental lines (`isitsolved/claims.md:348` = our own `IIS-C-5452` on the separate Hamming balls problem; `arxiv-recent.md` unrelated; `eccc-2026-index.md` `TR26-066` Khodabandeh–Shinkar *On Sampling Lower Bounds for Polynomials*; `lluiseriksson/robin-deformed-halfspace-dichotomy` unrelated); **`0` competing hits**.
2. **`isitsolved.com` `/api/search` (4 queries):**
   - `1310.2017` (`1` self-claim `IIS-C-5452`), `bi-Lipschitz transitive` (`1` unrelated permutohedron report `fb73072104a1`), `coarsely transitive halfspace` (`0`), `Benjamini Cohen Shinkar` (`0`).
3. **Figshare API (`POST https://api.figshare.com/v2/articles/search`, 4 queries, `#279`):**
   - `bi-Lipschitz transitive halfspace` (`0`), `coarsely transitive halfspace` (`0`), `Benjamini Cohen Shinkar` (`0`); `1310.2017` (`5` numeric noise).
4. **`hexagonmath.org/api/v1/works` (6 queries, `#498`):**
   - `1310.2017`, `bi-Lipschitz transitive`, `coarsely transitive`, `halfspace transitive`, `halfspace hypercube`, `Shinkar` — all **`0`**.
5. **GitHub Search API (4 queries, `#632`):**
   - `"bi-Lipschitz transitive"` (`0`), `"coarsely transitive" halfspace` (`0`), `"halfspace" "bi-Lipschitz"` (`0`); `1310.2017` (`19` unrelated `CSE-1310-Fall-2017` coursework / `FSA`).
6. **Zenodo API (4 quoted queries):**
   - `"bi-Lipschitz transitive"` (`0`), `"coarsely transitive" AND "halfspace"` (`0`), `"10.1007/s11856-016-1302-0"` (`0`); `"1310.2017"` (`4` unrelated records: `1194778`, `16902223`, `5359881`, etc.).
7. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`, 2 queries):**
   - `(all:"1310.2017" OR all:"bi-Lipschitz transitive" OR all:"coarsely transitive")`: `10` hits (`1310.2017v1` itself + `9` unrelated diffusion/hyperbolic/MD papers).
   - `(all:"halfspace" AND all:"bi-Lipschitz" AND (all:"hypercube" OR all:"transitive" OR all:"Hamming"))`: `0`.
8. **Web search (`search_web`, 3 queries — specifically checking *FOCS 2014* / *IJM 2016* revision question):**
   - `"Is it true that any halfspace is" OR "any balanced halfspace is" "bi-Lipschitz transitive" OR "coarsely transitive" "Benjamini" "Cohen" "Shinkar"`: matched `weizmann.ac.il` (`ECCC TR13-138`) confirming Problem 5.1 asks about *"balanced halfspaces"* while **Problem 5.2 asks verbatim: *"Is it true that any halfspace is bi-Lipschitz transitive?"***; `0` disproofs found.
   - `"10.1109/focs.2014.17" OR "10.1007/s11856-016-1302-0" "halfspace" "transitive" "Problem 5.2" OR "balanced"`: `0` revisions or disproofs found.
   - `"Is it true that any balanced halfspace" OR "Is it true that any halfspace" "bi-Lipschitz" "2016" OR "212" OR "787"`: `0` evidence of revision to *"balanced halfspace"*.

---

## 2. Uncovered Scope & Residual Limitations

- **Paywalled *FOCS 2014* / *Israel J. Math.* 2016 PDFs (`10.1109/focs.2014.17`, `10.1007/s11856-016-1302-0`):** Neither VoR PDF could be inspected directly (note `OA W2406726738` lists `arXiv:1310.2017` as its green-OA copy). Verbatim statement verified on both `arXiv:1310.2017v1` and `ECCC TR13-138` (`weizmann.ac.il`), both reading *"any halfspace"*. We cannot exclude a silent edit inside the paywalled *IJM* 2016 typesetting; recommend noting the `arXiv:1310.2017v1` / `ECCC TR13-138` basis explicitly in `RESULTS.md`.
- **Citation API HTTP `429` on this pass:** `S2 ARXIV:1310.2017`, `OA cites:W2406726738`, and `OA cites:W2099260703` returned HTTP `429` on this independent retry (note Gate 2 `@watch-4` cleared **`S2 17/17` (`next=None`)** = `OA 8 + 9` and `.src`-scanned 4 additional arXiv citers at `21:21Z–21:23Z`!).
- **Non-arXiv sampling-LB citers** (`10.1145/3404858`, `10.1137/18m1198405`, `10.1145/2934308`, `LIPIcs.ICALP.2026.109`, `LIPIcs.CCC.2023.26`, `LIPIcs.ITCS.2022.40`): unchanged from Gate 2, orthogonal titles/venues, PDFs not read.
