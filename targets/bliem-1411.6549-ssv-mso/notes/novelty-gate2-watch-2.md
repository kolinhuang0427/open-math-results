# Gate 2 Novelty Receipt — `bliem-1411.6549-ssv-mso`

- **Reviewer:** `watch-2` (independent of author `scout-1` and Gate 1 checker `check-1`; **`watch-2` is excluded from Gate 3** on this target)
- **Checked UTC:** `2026-12-23T14:22Z` – `2026-12-23T14:25Z`
- **Verdict:** **PASS** (0 prior published proofs that `SSV` is not expressible in $\mathrm{MSO}_2$/$\mathrm{MSO}_1$ found across checked registries, real *Algorithmica*/*WG* citation graphs, arXiv `.src` checks, and web search)
- **Primary Source Verified (venue/DOI correction flagged!):** Bernhard Bliem and Stefan Woltran, *"Complexity of Secure Sets"*, `arXiv:1411.6549v3` (last revised 10 Jul 2017; `main.tex:2968–2976` verbatim open question confirmed in `v3`).
  - **Venue/DOI Correction:** `TARGET.md` cites `JCSS 96:27–46, 2018` / `doi:10.1016/j.jcss.2018.04.001` (returned `OCv2: 0`, not found in Crossref under this title!). The **actual** published journal version is ***Algorithmica*** (online 14 Aug 2017, print 2018), DOI **`10.1007/s00453-017-0358-5`**; conference version: ***WG 2016***, LNCS, DOI **`10.1007/978-3-662-53174-7_5`** (companion ASP paper: `10.1093/logcom/exv060`, *J. Log. Comput.* 2015).

## Dedup & Local Snapshots
- `targets/bliem-1411.6549-ssv-mso`: sole target for `1411.6549` / Bliem–Woltran / `SSV` (per `scout-1` receipt in `TARGET.md`).
- `tools/isitsolved_watch.py query "1411.6549" "Bliem" "secure set" --no-fail`: `1411.6549`, `Bliem` -> `{}`; `secure set` -> unrelated crypto/P-vs-NP items.

## Mandatory Registries
- **`isitsolved.com`**: `1411.6549` -> `{}`, `Bliem` -> `{}`, `secure set` -> unrelated crypto hits.
- **`lefttosolve.com`** (`/api/problems?q=...`): `1411.6549` -> `19` fuzzy, `0` exact in top 10; `Bliem` -> `0`; `secure set` -> `3` fuzzy, `0` exact.
- **`hexagonmath.org`** (`/api/v1/works?q=...`): `1411.6549`, `Bliem`, `secure set` -> all `0`.
- **`figshare`** (`POST /v2/articles/search`): `1411.6549` -> 5 unrelated; `secure set MSO Bliem` -> `0`.
- **`zenodo`** (`/api/records?q=...`): `1411.6549` -> `0`; `"secure set" "MSO"` -> `330` (top 3 unrelated); `"Bliem" "Woltran"` -> `35` (top 3: voting/argumentation, patterned universe, gpusat).
- **`datacite`** (`/dois?query=...`): `1411.6549` -> `1` (primary paper); `"secure set" "MSO"` -> `0`.
- **`hal`** (`api.archives-ouvertes.fr/search/`): `1411.6549`, `"secure set" MSO`, `"Bliem" "Woltran"` -> all `0`.
- **`GitHub` REST API** (`rate_limit`: search `10/10`): repos & issues `"1411.6549"` -> `0`; repos `"secure set" "MSO"` -> `0`; issues `"secure set" "MSO"` -> `44` (top 5 unrelated IT/security). (Unauthenticated code search not run, `401`.)

## Citation Graph, arXiv `.src` & Web Searches
- **`Crossref`**: confirmed `10.1007/s00453-017-0358-5` (*Algorithmica*, `cited: 2`), `10.1007/978-3-662-53174-7_5` (*WG 2016*, `cited: 1`), `10.1093/logcom/exv060` (`cited: 4`).
- **`OpenCitations` (`OCv2`)**:
  - `10.1016/j.jcss.2018.04.001` (erroneous header DOI) -> `0`.
  - `10.1007/s00453-017-0358-5` (*Algorithmica*) -> **`2` citers**: `10.1007/978-3-031-15914-5_7` (Bodlaender–Cornelissen–van der Wegen, *WG 2022*, stable gonality) & `10.1016/j.dam.2021.07.030` (Jakovac–Otachi, *DAM* 2021, Cartesian products).
  - `10.1007/978-3-662-53174-7_5` (*WG 2016*) -> `1` citer (self -> *Algorithmica*).
  - `10.1093/logcom/exv060` -> `4` citers (incl. `10.1007/978-3-319-46073-4_1` Abseher–Moldovan–Woltran *KI 2016*, built-in counters in declarative DP, plus *TPLP* 2015, *WG 2016*, *Algorithmica*).
- **`arXiv` (`tools/arxiv_fetch.py`)**:
  - `abs 1411.6549`: `v3` (10 Jul 2017) is latest; `eprint 1411.6549` (`main.tex:2968–2976`) confirmed the open question remains verbatim in `v3` (note commented-out `cardMSO_1` bug at `main.tex:2878–2925`).
  - `eprint 1707.04251` (*Defensive Alliances in Graphs of Bounded Treewidth*, Bliem & Woltran, 2017): `0` hits for `MSO`/`Courcelle`/`Ehrenfeucht`/`not clear`.
  - Queries: `all:"secure set" AND (all:"MSO" OR all:"treewidth" OR all:"alliance")` (`1707.04251v1`, `1411.6549v3`); `all:"secure set" OR (all:"Bodlaender" AND all:"stable gonality")` (top 10 includes `2608.02631v1` *"On Ultra $k$-Secure Sets in Graphs"* — distinct topic, unread residual).
- **`search_web`** (5 queries): `"1411.6549" OR "10.1016/j.jcss.2018.04.001" "Bliem" "Woltran" "MSO" OR "SSV"`, `"Satisfiability" OR "Small Vertex" OR "SSV" "Bliem" "Woltran" "MSO" "treewidth"`, `"secure set" "MSO" "expressible" OR "definable" OR "Ehrenfeucht" OR "Courcelle"`, `"secure set" "treewidth" "MSO" "star" OR "not clear if it can be expressed"`, `"Complexity of Secure Sets" "JCSS" OR "2018" "MSO" "open" OR "resolved" OR "defensive alliance"`. Zero prior publications proving `SSV ∉ MSO_2` found.

## Disclosed Residuals (for Blind Pro Audit & Gate 3)
1. **Fix header venue/DOI before report:** `TARGET.md` says `JCSS 96:27–46, 2018` / `doi:10.1016/j.jcss.2018.04.001`; replace with ***Algorithmica* (2017/2018), `doi:10.1007/s00453-017-0358-5`** (and `WG 2016`, `doi:10.1007/978-3-662-53174-7_5`).
2. **Full texts not inspected:** paywalled *Algorithmica* VoR (`10.1007/s00453-017-0358-5` — check whether camera-ready revised the `MSO` remark vs `1411.6549v3`), `10.1007/978-3-031-15914-5_7` (*WG 2022*), `10.1016/j.dam.2021.07.030` (*DAM 2021*), `10.1007/978-3-319-46073-4_1` (*KI 2016*), and `arXiv:2608.02631v1` (*On Ultra $k$-Secure Sets in Graphs*, Jul 2026).
3. **Citation APIs / anti-bot:** `OpenAlex` skipped (`429` until ~`2026-12-24T04:40Z`); `Semantic Scholar` skipped (`429`); `DBLP` Anubis PoW not bypassed; `GH` code search unrun (`401`). *(Note: `Algorithmica` likely has more than 2 citations in OA/S2/Google Scholar beyond `OCv2` — prioritize checking at Gate 3 once OA resets.)*
4. **Classical / folklore check for audit:** `SSV ∉ MSO_2` on stars reduces to majority comparison `a + 1 ≥ b` of two leaf sets (standard EF-game counting non-expressibility of `MAJORITY` in `MSO_2` — check at audit whether any prior paper on defensive alliances / secure sets already states this one-paragraph corollary).
5. **Truncated tails:** `zenodo` `"secure set" "MSO"` (330) & `"Bliem" "Woltran"` (35) beyond top 3; `lefttosolve` `1411.6549` (19) beyond top 10.
