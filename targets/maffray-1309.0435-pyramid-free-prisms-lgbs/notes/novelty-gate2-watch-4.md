# Gate 2 Novelty Check — `maffray-1309.0435-pyramid-free-prisms-lgbs` (`watch-4`)

- **UTC timestamp:** `2026-12-23T16:33:00Z`
- **Reviewer:** `watch-4` (independent of `scout-4`; `watch-4` is **excluded from Gate 3** on this target)
- **Primary source:** F. Maffray and N. Trotignon, *"Algorithms for perfectly contractile graphs"*, `arXiv:1309.0435v1` (`2013-09-02`), *SIAM J. Discrete Math.* `19(3):553–574` (2005).
- **DOI FIX REQUIRED in `TARGET.md`:** `TARGET.md` lists `10.1137/S0895480104442596`, which returns **HTTP 404** in Crossref. Via `HAL:hal-00166911` and Crossref, the **true *SIDMA* 2005 VoR DOI is `10.1137/S0895480104442522`** (`cited-by: 30`, pages `553–574`).
- **Verbatim check (`tools/.arxiv_cache/eprint/1309.0435.src`, `Reco-artemis-new.tex:1696–1719`):** Matches `TARGET.md` exactly — in column `Graphs with no pyramid`, the three rows `LGBS$K_4$`, `Odd prism`, and `Even prism` are all `?` (lines 1714–1716).

## Verdict: **PASS on novelty** (0 prior resolutions found; **1 critical citation verification flag** below for Gate 1/3)

## Critical External-Theorem Flag (`Bienstock 1991` / `Reed 1992` triangle-free hypothesis)
- `PROOF.md` invokes *Bienstock (1991, DM 90:85–92) + Reed (1992, DM 102:109)* for NP-completeness of **`Odd Hole Through a Specified Vertex` in triangle-free graphs**.
- **Not verified against the primary PDFs** (`10.1016/0012-365x(91)90098-m` is `status: BRONZE` on S2, not scraped/bypassed; Reed 1992 DM 102:109 uninspected).
- **Warning:** `arXiv:1309.0435` `Reco-artemis-new.tex:1430–1600` (and `arXiv:1309.0971` `LLMT09` `detect20081223.tex:291–295`) only credit Bienstock for *general* graphs, and prove the triangle-free hardness for *hole through **two** vertices $a, b$* (not one vertex $v$). Meanwhile `arXiv:2312.11876` (`chapter_intro.tex:185`) states *"Maffray and Trotignon extended [Bienstock's one-vertex odd/even hole] result to show that the problem remains NP-hard when we only consider triangle-free graphs \cite{maffray2005algorithms}"*, which appears to conflate the 1-vertex and 2-vertex versions.
- Note also bibliography typo in `1309.0435`: Crossref confirms Bienstock's true title is *"On the complexity of testing for **odd** holes and induced odd paths"* (not *"even holes"*).
- **Action for `scout-4` / `check-1`:** Either verify the exact triangle-free hypothesis directly in Bienstock (1991) + Reed (1992), or make the reduction self-contained from 3-SAT (e.g., via `MT05`/`LLMT09`'s triangle-free `G_f` gadget with parity control) so `PROOF.md` does not depend on an unverified hypothesis.

## Mandatory Registries & Exact Queries

1. **Local dedup (`tools/novelty_grep.py`):**
   - Queries: `"1309.0435"`, `"Maffray"`, `"Trotignon"`, `"odd prism"`, `"even prism"`, `"LGBS"`, `"pyramid-free"`, `"perfectly contractile"` → `0` lines across `0/512` files.
2. **`isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - `"1309.0435"` `0` | `"Trotignon"` `0` | `"LGBS"` `0` | `"Maffray"` unrelated (`IIS-C-3193`, Ohba) | `"odd prism"` unrelated (`674eac1a3dc4`, `a6713fa0fa56`).
3. **`lefttosolve.com` & `hexagonmath.org`:** Covered by `novelty_grep.py` snapshots (`0` hits; no public search API JSON).
4. **OpenCitations v2 (`api.opencitations.net/index/v2`, HTTP 200) + Crossref (HTTP 200):**
   - Wrong DOI `10.1137/S0895480104442596`: CR `404`, OCv2 `0`.
   - **True DOI `10.1137/S0895480104442522`:** **33/33** citers retrieved & resolved via Crossref (all distinct; notable checked: `Bousquet et al. 2026`, `Cameron et al. 2025`, `Diot et al. 2020`, `Chudnovsky–Lo–Maffray–Trotignon 2019`, `Boncompagni–Radovanović–Vušković 2018`, `Chudnovsky–Maffray–Seymour–Spirkl 2018`, `LLMT 2009`, `CK 2008`, `MTV 2008`, `Vušković 2013`).
   - **2nd-hop `OCv2`:**
     - `LLMT 2009` (`10.1016/j.dam.2009.02.015`): **41/41** citers resolved (`Le 2018` induced $K_4$-subdivision, `LMT 2012` no induced $K_4$-subdivision — distinct from $\mathrm{LGBS}\,K_4$!).
     - `CK 2008` (`10.1137/060672613`): **19/19** citers resolved (all distinct).
     - `Vušković 2013` (`10.1017/cbo9781139506748.008`): **5/5** citers resolved (all distinct).
5. **HAL (`api.archives-ouvertes.fr/search/`, HTTP 200):**
   - `"1309.0435"` → `hal-00166911` (primary; revealed true DOI `10.1137/S0895480104442522`).
   - `authFullName_s:"Nicolas Trotignon" AND (prism OR pyramid OR LGBS)` (`9` hits), `authFullName_s:"Frédéric Maffray" AND (prism OR pyramid OR LGBS)` (`4` hits), `"odd prism" "NP-complete"` (`0`), `"even prism" "NP-complete"` (`0`), `"odd prism" "pyramid"` (`0`), `"LGBS"` (`4` unrelated bio/physics), `"perfectly contractile"` (`5` known MT papers).
6. **arXiv API + `.tex`/abstract inspection (HTTP 200):**
   - `id_list=1309.0435` → `1309.0435v1` (`2013-09-02`).
   - `au:"Trotignon_Nicolas"` (`9` hits), `au:"Maffray_Frederic"` (`5` hits), `(odd prism|even prism|LGBS) & pyramid` (`0`).
   - Checked abstracts of `1909.07446`, `1502.07484`, `1308.6678`, `1504.01862`, `1502.03695`, `1309.0694`, `1903.00208`, `1810.00875`, `2312.11876`; extracted and grepped `1309.0971` (`LLMT09`) and `2312.11876` (`0` hits for pyramid-free `odd prism`/`even prism`/`LGBS`).
7. **Zenodo / Figshare / DataCite / GitHub (all HTTP 200):**
   - `ZN`: `"1309.0435"` `0`; `"odd prism" "pyramid-free"` `3` unrelated (`Pyramid [FREE]`, `22835049` CPSD context matrices, `18829332` matching reconfiguration); `"LGBS" "K4"` `1234` fuzzy top-5 unrelated.
   - `FS`: `"1309.0435"` `8` noise; `"pyramid-free prism LGBS"` `0`; `"odd prism NP-complete"` `0`.
   - `DC`: `"1309.0435"` `0`; `"perfectly contractile" "prism"` `2` (primary `1309.0435` + `1309.0438`).
   - `GH`: repos `"1309.0435"` `0`; issues `"1309.0435"` `0`; issues `"odd prism" "pyramid"` `3` unrelated.
8. **`search_web`:** 5 queries on Maffray–Trotignon, Bienstock 1991 + Reed 1992, LLMT 2009, and detecting odd/even prisms in pyramid-free graphs — no prior resolution surfaced.

## Disclosed Gate 3 Residuals
- **CRITICAL:** Unverified primary PDFs of **Bienstock (1991)** (`10.1016/0012-365x(91)90098-m`, `BRONZE`) and **Reed (1992 corrigendum)** (*DM* `102:109`) for the triangle-free hypothesis of `Odd Hole Through a Specified Vertex`.
- Paywalled/uninspected full texts of `OCv2` citers (especially `Vušković 2013` Truemper survey `10.1017/cbo9781139506748.008`, `Diot et al. 2020`, `Boncompagni et al. 2018`, `Cameron et al. 2025`, `Bousquet et al. 2026`).
- `OpenAlex` (429 until `~2026-12-24T04:40Z`), `S2` (used 1 call for Bienstock; avoided further 429s), `DBLP` PoW, `GH` code search (no auth), `lefttosolve`/`hexagonmath` no live search API JSON.
