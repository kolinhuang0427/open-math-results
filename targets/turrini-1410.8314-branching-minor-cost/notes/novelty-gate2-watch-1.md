# Gate 2 Novelty Audit — `turrini-1410.8314-branching-minor-cost` (watch-1)

- **UTC timestamp:** 2026-12-24T04:16Z (queries run 2026-12-24T04:13Z–04:15Z)
- **Reviewer:** `watch-1` (independent of `scout-2` `#798` and `check-1`)
- **Verdict:** **PASS** (open conjecture from `LMCS 10(4:11):1–58` (2014) §8 p. 34; no erratum, corrigendum, or published refutation of either the §8 branching conjecture or `Proposition 6.9` / `Result A.11` located across `Crossref`, `OCv2` `2/2`, **`S2` `6/6`**, `1607.08484` OA `.tex`, all 7 mandatory registries, and 4 web queries)
- **Target:** `arXiv:1410.8314` (`v1` 2014-10-30, `v3` 2015-02-16) — Andrea Turrini and Holger Hermanns, *Cost Preserving Bisimulations for Probabilistic Automata*, *Logical Methods in Computer Science* `10(4:11):1–58` (2014), [`doi:10.2168/LMCS-10(4:11)2014`](https://doi.org/10.2168/LMCS-10(4:11)2014).

## 1. Exact Primary Source Verification
- **LMCS VoR PDF (`http://lmcs.episciences.org/1050/pdf`, 58 pp., 569,190 B):** Scanned PDF pp. 1, 22, 23, 34, 48, 58 with Swift `PDFKit`:
  - `Definition 6.6` (p. 22), `Proposition 6.9` (p. 23), `Result A.11` (p. 48), and **§8 Discussion (p. 34)** verbatim match: *"We conjecture that requiring the underlying weak bisimulations to be branching is enough to achieve the corresponding transitivity and compositional properties, as well as polynomial decision algorithms."*
  - License on p. 58: **CC-BY-ND 2.0**. PDF p. 1 notes *"An extended abstract appeared in CONCUR 2013."*
  - **Minor citation nit:** `arXiv:1410.8314` has **`v3`** (`last revised 16 Feb 2015`; tarball retains filename `1410.8314v1.tex`).

## 2. Local Dedup (5-way)
- `targets/*turrini*`, `targets/*1410.8314*`, `targets/*minor-cost*`, `targets/*hermanns*`: only `hermanns-1404.5084-dist-bisim-poly` (unrelated `CONCUR 2014` distribution bisimulation) and target itself.
- `INDEX.md`, `RESULTS.md`, `targets/*/CONTESTED.md`: `0` hits.
- `tools/isitsolved_watch.py`: `0` hits for `1410.8314` and `Turrini`.
- `tools/novelty_grep.py`: `0` lines across `0/558` files.

## 3. Citation Graphs & OA Scans
- **Crossref** (`10.2168/LMCS-10(4:11)2014`): `cited=2`, `2014-12-18`.
- **OpenCitations v2** (`doi:10.2168/LMCS-10(4:11)2014`): `HTTP 200`, `2/2` (`10.1007/s11704-018-7395-3`, `10.1109/compsac.2017.172`).
- **Semantic Scholar (`S2`):** `HTTP 200` on `ARXIV:1410.8314` — **`cnt=6, got=6`** (all classified):
  1. `10.1007/s11704-018-7395-3` — He, Hermanns, Wu & Chen (2019), *FCS*, IoT connection models (paywalled/unread — residual).
  2. `10.1109/COMPSAC.2017.172` — He, Hermanns & Chen (2017), *COMPSAC*, Priced Probabilistic Timed Reo (paywalled/unread — residual).
  3. `arXiv:1607.08484` — Hashemi, Hermanns, Song, Subramani & Turrini (2016), *Compositional Reasoning for Interval Markov Decision Processes*: **OA `.tex` scanned** (130,084 B) — cites `[TurriniH14]` only for a lifting lemma (`L771`); `0` hits for `minor-cost`/`branching`.
  4. `10.1016/j.ic.2015.07.004` — Turrini & Hermanns (2015), *I&C*, polytime decision algorithms for PAs (paywalled/unread — residual; unweighted PAs).
  5. `10.1007/978-3-662-45489-3_5` — Gebler, Hermanns & Turrini (2012), *ROCKS* (predates 2014!).
  6. `doi:10.22028/D291-27039` — **Vahid Hashemi (2017) Ph.D. Thesis**, Saarland University, *Decision algorithms for modelling, optimal control and verification of probabilistic systems* (resolved to `publikationen.sulb.uni-saarland.de/handle/20.500.11880/26947`; no `/bitstream/...pdf` link scraped — unread, **priority Gate 3 residual**!).
- Subsequent `S2` title search for the *CONCUR 2013* extended abstract hit `HTTP 429` (stopped immediately). Note: probe `10.1007/978-3-642-40184-8_19` was the wrong chapter (*Causality-Based Verification*).
- **OpenAlex (`OA`):** held off (`HTTP 429` window until `~04:40Z`).

## 4. Mandatory Registries (all `HTTP 200`)
- `isitsolved.com` (`tools/isitsolved_watch.py`): `0` matches.
- `lefttosolve.com` (`?q=1410.8314`): `28` unrelated hits, `0` matches.
- `hexagonmath.org` (`?search=branching+minor-cost`): `0` matches.
- `zenodo.org` (`"1410.8314" OR "minor-cost" "bisim"`): `total=2` (unrelated mCRL2/SFDA items).
- `datacite.org`: `total=0`.
- `hal.science`: `numFound=0`.
- `figshare.com` (`POST`): `[]`.

## 5. Web Searches (4 queries)
- `"1410.8314" OR "LMCS-10(4:11)2014" OR ("Turrini" "Hermanns" "minor cost" OR "minor-cost")` — paper itself only.
- `"Turrini" "Hermanns" ("erratum" OR "corrigendum" OR "transitivity" OR "Proposition 6.9" OR "Result A.11" OR "counterexample")` — no erratum/corrigendum/counterexample found.
- `"branching" "probabilistic bisim" "minor cost" OR "minor-cost" "transitiv"` — `CONCUR 2013` / `LMCS 2014` only.
- `"Andrea Turrini" ("PhD" OR "thesis" OR "dissertation") "probabilistic" "bisimulation" OR "weak bisimulation"` — confirmed Turrini's Ph.D. was 2009 (Verona, predates 2013/2014).

## 6. Disclosed Residuals
- **Vahid Hashemi (2017) Ph.D. Thesis** (`doi:10.22028/D291-27039`, `handle/20.500.11880/26947`) — unread (**priority Gate 3 check** — coauthor thesis on probabilistic bisimulation decision algorithms at Saarland!).
- **`CONCUR 2013` extended abstract citations** not retrieved (`S2` title search hit `429`).
- **3 paywalled `S2` citers unread:** `He–Hermanns–Wu–Chen (FCS 2019)`, `He–Hermanns–Chen (COMPSAC 2017)`, `Turrini–Hermanns (I&C 2015)`.
- **`OpenAlex` hold-off (`~04:40Z`)**, **GH Search held off (`403` earlier)**, **DBLP Anubis PoW (skipped)**.
