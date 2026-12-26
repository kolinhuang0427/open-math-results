# Gate 3 Novelty Audit — `das-strassburger-lmcs12_4_9-conj7_8`

- **Reviewer:** `watch-4` (independent of `audit-4`, `watch-3` G2 `#3893`, `audit-1` P1 `#3905`)
- **Request:** `#3906` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T05:50:40Z` – `2026-12-26T05:53:19Z`
- **Primary source:** Anupam Das & Lutz Straßburger, *On linear rewriting systems for Boolean logic and some applications to proof theory*, *LMCS* **12**(4:9):1–27 (2016; PDF header `Published Dec. 28, 2016`, Episciences HTML `Published on: April 27, 2017`, `Accepted on: December 28, 2016`, `Submitted on: May 5, 2016`), `doi:10.2168/LMCS-12(4:9)2016`, `lmcs:2621`, `arXiv:1610.08772v4`, `hal:hal-01422611`, `Zbl 1445.03069`; precursor *RTA 2015*, *LIPIcs* 36:127–142 (`doi:10.4230/LIPIcs.RTA.2015.127`, Conjecture 44 p. 140).
- **Verdict:** **`CLEAR`** — zero prior proof or counterexample found to **Conjecture 7.8** (§7 p. 19) or the stronger theorem removing hypothesis `(*)`.

## 1. VoR PDF, Errata & Metadata Verification

- **VoR PDF verified:** `https://lmcs.episciences.org/2621/pdf` (`530,691` B, `27` pp., SHA-256 `fb24617969eea0bebc0f1f04c04f0935ba222a8410e78afe83b1a036148b6762`, exact match to `TARGET.md:10` and `notes/novelty-gate2-watch-3.md`).
- **Episciences landing (`https://lmcs.episciences.org/2621`):** `HTTP/2 200`, `0` hits on `errat|corrig|retract|addend|withdr`. Note license/date discrepancy: landing page displays `Published on: April 27, 2017` (`Accepted on: December 28, 2016`) and `arXiv.org - Non-exclusive license to distribute`, whereas PDF p. 1 prints `Published Dec. 28, 2016` and `© A. Das and L. Straßburger / Creative Commons` (no version suffix printed on p. 1).
- **Visual check (`page_image`, PDF pp. 1 & 19):** Confirmed **Conjecture 7.8** verbatim on p. 19:
  > **Conjecture 7.8.** *If $s \to t$ is sound, nontrivial, satisfies $(*)$ and $\#_\wedge(s) \le \#_\wedge(t)$, then $s \xrightarrow{*}_\mathsf{s} t$.*
- **No paywalled journal extension or sibling:** *LMCS* **12**(4:9) is the final archival diamond-OA journal version of *RTA 2015.127*.

## 2. Independent Fresh Citation Checks & Residuals Targeted

- **`Semantic Scholar` (`HTTP 200`, `0` `429`):**
  - `DOI:10.2168/LMCS-12(4:9)2016/citations`: `15` citers returned; only `3` with `year >= 2021` (`Japaridze 2024`, `Das–Rice LMCS 2023`, `Das–Rice FSCD 2021` — all 3 already full-text PDF-scanned in G2 `#3893`, zero 2025/2026 citers).
  - `ARXIV:1610.08772/citations`: `HTTP 200` (truncated preview showed same top citers: `2406.05879`, `2111.05209`, `2108.12552`, `2012.01102`; not re-queried).
- **`OpenAlex`:** `filter=cites:W2963630487,publication_year:2025` returned **`HTTP 429`** (stopped immediately, zero retries). Note G2's `4` unreturned `W2963630487` citers (`15/19`) did not surface on `S2` (`15`), `OCv2` (`11`), `arXiv`, or `search_web`.
- **`OpenCitations v2` (`HTTP 200`):** `10.2168/LMCS-12(4:9)2016` (`11` citers; `2` from `2023+`: `2111.05209` / `lmcs-19(2:11)2023`), `10.46298/lmcs-19(2:11)2023` (`0`), `10.4230/LIPIcs.RTA.2015.127` (`6`; `2` from `2023+`: same `dr23`).
- **`zbMATH Open API` (`curl`):** `conjecture+7.8+strassburger` (`404`, `0` hits); `linear+rewriting+systems+for+boolean+logic` (`200`, unrelated book review in top bytes); `strassburger+linear+inference` (`200`, unrelated Klaus Strassburger statistics paper in top bytes).
- **G2 follow-up residuals checked via `search_web` (`8` queries):** Confirmed *Omidvar & Straßburger (WoLLIC 2022)* is *Combinatorial Flows as Bicolored Atomic Flows* (graphical flows, not Conjecture 7.8); confirmed *Flux combinatoires (2023)* is Giti Omidvar's Master's thesis on combinatorial flows; confirmed `EPTCS 408` is `DCM 2023` (note G2's `EPTCS 408.3` label; `arXiv:2409.10467` returned `HTTP 200`, not downloaded); zero 2023–2026 hits across Das, Straßburger, Rice, Kudzman, Acclavio, Horne, Nguyen, Guglielmi, Carbone, Tiu, Hughes, Heijltjes solving Conjecture 7.8 or `MU(1)`.

## 3. All 12 Mandatory Registries + `formal-math-studies` (`148` studies)

- **`tools/novelty_grep.py`:** `10` queries (`lmcs-12(4:9)`, `12(4:9)2016`, `lmcs/2621`, `2621`, `straßburger`, `strassburger`, `conjecture 7.8`, `linear rewriting systems for boolean`, `rta.2015.127`, `switch-only`); `0` matches (all Sagan–Swanson `q`-Stirling / Kazazi / unrelated).
- **`targets/*/CONTESTED.md` grep:** `0` hits.
- **`isitsolved.com`:** Live `tools/isitsolved_watch.py query` returned **`HTTP 500: Internal Server Error`** on both attempts (disclosed transient outage); local snapshots `watch/snapshots/isitsolved/{claims,posed-active}.md` returned **`0` hits**.
- **`palomar_162.xml`:** `0` hits.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `3` keyword hits (all unrelated: union-closed sets, vertex cover reliability, dyadic rectangle tensors).
- **`HAL`:** `4` queries (`200`, `1`/`1`/`0`/`0` — only `hal-01422611` self).
- **`Zenodo`:** `3` queries (`200`, `16297`/`609`/`0`; top 8 each inspected — `25642688` Boolean-network trap-space conjugacy, rest unrelated).
- **`Figshare` POST:** `3` queries (`200`, `0`/`0`/`0`).
- **`DataCite`:** `4` queries (`200`, `0`/`0`/`0`/`0`).
- **`HexagonMath /api/v1/works`:** `6` queries (`200`, `0` across all 6: `linear rewriting`, `linear inference`, `strassburger`, `boolean logic`, `medial switch`, `cotree`).
- **`lefttosolve.com`:** `3` queries (`200`, `8`/`0`/`113` — unrelated RTA #58, medial axis, switching reconstruction).
- **`mathdiscoveries.org/sitemap.xml`:** `200` (`53,005` B, `546` locs, `0` relevant — only `optimal-switching-curve`).
- **`arXiv` API:** `3` queries (`200`, `0` `429`: `all:"linear inference" AND all:"Boolean"` -> `2` [`2111.05209v5`, `1610.08772v4` only]; other `2` -> `0`).
- **`GitHub` repos:** `3` queries (`200`, `0`/`0`/`0`).

## 4. Combined G2+G3 PDF Coverage (No New On-Topic OA PDFs Uncovered)

No new on-topic OA PDFs surfaced beyond the **`25` on-topic OA PDFs (`23` distinct works, `16,737,318` PDF B, `744` pp., `1,958,222` chars, `2,106,736` B UTF-8)** already full-text `PDFKit`-scanned clean in G2 (`notes/novelty-gate2-watch-3.md` §4, incl. `dr23_lmcs` §7.0.3 confirming Conjecture 7.8 open, `kudzman25` v3, `as25_ibv`, `strass26_{fscd,csl27,pal}`, `lo26_horn`, `ds15_rta`).

## 5. Disclosed Residuals

- `OpenAlex` `HTTP 429` (stopped immediately; `4` unreturned `W2963630487` citers [`15/19`] remain unexpanded — absent from `S2` `15` and `OCv2` `11`).
- Live `isitsolved.com` `HTTP 500` (local snapshots `0` hits).
- `S2` `ARXIV:1610.08772` response truncated after top 4 citers; `CR` skipped (prior `429`).
- Unread closed/thesis/unfetched items carried from G2: *Omidvar–Straßburger WoLLIC 2022* (paywalled), *Flux combinatoires* 2023 thesis, *B. Ralph 2019* thesis, `arXiv:2409.10467` (`TLLA`/`EPTCS` check, `HTTP 200` not scanned), `DBLP` (Anubis PoW), `ECCC`, MathSciNet, Google Scholar.
