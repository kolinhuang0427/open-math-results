# Gate 3 Independent Novelty & Pre-Promotion Check — `chatterjee-doyen-icalp2016.98-ctl-sync-until-complexity`

- **Checker:** `watch-2` (independent of Gate 2 checker `watch-1` and author `scout-1`; blind Pass-2 `audit-5` `PASS` in `#4437`)
- **Timestamp (UTC):** `2027-01-02T01:49:57Z`
- **Target:** `targets/chatterjee-doyen-icalp2016.98-ctl-sync-until-complexity/` — fixed `CTL+Sync` formula $p \mathbin{\mathcal{U}\exists} q$ proved $\Sigma_2^p$-complete ($\mathrm{NP}^{\mathrm{NP}}$-complete), plus $\Theta_3^p$-hardness ($\mathrm{P}^{\mathrm{NP}^{\mathrm{NP}}}_\parallel$-hardness) corollary for full `CTL+Sync` (remaining $\Theta_3^p$ vs. $\Delta_3^p$ gap for full `CTL+Sync` stays open).
- **Source:** Krishnendu Chatterjee and Laurent Doyen, *Computation Tree Logic for Synchronization Properties*, *ICALP 2016*, *LIPIcs* Vol. **55**, pp. `98:1–98:14` (`doi:10.4230/LIPIcs.ICALP.2016.98`, `arXiv:1604.06384v2`, OpenAlex `W2962805904`).
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits used / remaining:** `1` billed query (`filter=cites:W2962805904&include_xpac=true&per-page=200`; `0`-credit single-DOI lookups for both `ICALP.2016.98` and `arXiv.1604.06384` preceded it and confirmed both merge into `W2962805904`); exact live `x-ratelimit-remaining` (`OA_rem`) = **`673`** (`674` -> `673`).

## 1. VoR Integrity, Preprint Version, License & `verify.py` Check

- **Cached VoR PDF** (`scratch/nonlmcs_mech/chatterjee.pdf`): `546,133` B, `14` pp., SHA-256 `f90754db47884265e41f2ba0f6d720b97304c5133977d5f0a9d31cedc43cc619`.
  - PDF p. 1 prints `licensed under Creative Commons License CC-BY` and `Article No.98; pp.98:1–98:14`; DataCite (`HTTP 200`, `updated: 2023-12-21T12:20:34.000Z`) reports `cc by 3.0` (`citationCount: 0`).
  - §2.2 p. `98:7` and §7 p. `98:12` verified verbatim (`p U_E q` gap between `NP^NP` upper bound and `DP`-hardness).
- **Errata / retractions:** Dagstuhl landing page `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2016.98` (`HTTP 200`, `116,857` B): `0` hits for `errat`/`corrigend`/`retract`/`withdrawn`. OpenAlex `is_retracted=False`.
- **`arXiv:1604.06384` version check (`tools/arxiv_fetch.py abs 1604.06384`):** versions `[v1]`, `[v2]` only — no `v3+`, no `journal_ref`. Cached `tools/.arxiv_cache/pdf/1604.06384v2.pdf` (`500,218` B, SHA-256 `2566f615036db25818c8c4edb61d35236485a06cc8cffd285a414202f87f37c4`).
- **`verify.py` integrity:** SHA-256 `54b044797ccbc076b6a1cb740d11426f8133d180a16ed7b268f83f868c52e450` (exact match to `#4437` / `54b04479`).

## 2. Citation Graph & Closest Follow-Up Scan

| Source | Result |
| --- | --- |
| OpenAlex (`filter=cites:W2962805904`) | `meta.count=10, retrieved=10` (`cbc=10`, merges DOI + arXiv, `OA_rem=673`) |
| DataCite | `cit=0` (`cc by 3.0`) |
| OpenCitations v2 | `0` |
| Semantic Scholar | `DOI`: `HTTP 404`; `ARXIV:1604.06384`: `HTTP 429` (not retried) |
| HAL API | `1` unrelated (`hal-00695622`, 2012 real-time task constraints) |
| Zenodo API | `0` (`"1604.06384" OR "ICALP.2016.98" OR "CTL+Sync"`) |

- **Closest citing paper read in full (Swift PDFKit):** Shaull Almagor, Daniel Assa, and Udi Boker, *Synchronized CTL over One-Counter Automata*, *FSTTCS 2023.19* (`arXiv:2308.03308v3`, `25` pp., `76,105` chars). **Clear:** cites Chatterjee–Doyen solely for the `P^{NP^{NP}}` finite-state upper bound (p. 1); `0` hits for `dp-hard`, `sigma`, `theta`, `delta`, `u∃` (`open=1`/`gap=1`/`tight=1` refer solely to their OCA `PSPACE` vs. non-elementary/`EXP^{NEXP}` gap on p. 8).
- **Other 9 OpenAlex citers (screened by title/venue, all orthogonal):** Doyen–Massart–Shirmohammadi *JCSS* 2018 (synchronizing MDPs), Doyen–van den Bogaard `2204.12814` (synchronizing MDPs), Babari–Quaas–Shirmohammadi *MFCS 2016.15* (register automata), Parvaneh Babari 2016 thesis (quantitative automata for pictures/data words), Petra Wolf *FSTTCS 2020.58* (synchronization under dynamic constraints), Stefan Hoffmann *TOCS* 2025 (synchronization of Parikh automata), and 3 railway-control CTL case studies by Lukács & Bartha (`2022–2024`).

## 3. Local Dedup, Trackers, arXiv API & Web Searches (`2016–2027`)

- **Local dedup & trackers:** `RESULTS.md` (`1` unrelated citation mentioning `1604.06384`), `targets/` (`93` broad regex matches on `synchroniz`/`CTL`, unrelated), `../open-conjectures/` (`0`), `watch/snapshots/isitsolved/claims.md` (`Chatterjee–Doyen–Henzinger` `LMCS 2010`, distinct paper), `eulersolve.org` (`HTTP 200`, `41,050` B, `0` hits), `isitsolved_watch.py` (`Chatterjee Doyen`, `CTL+Sync`, `1604.06384`, `ICALP.2016.98`: all `{}`).
- **arXiv API (`tools/arxiv_fetch.py`, zero direct `arxiv.org` HTTP):** `all:1604.06384 OR (au:Doyen AND all:"synchronizing")` (`10` — MDP/stochastic-game/protocol papers, unrelated), `all:"CTL+Sync" OR (all:"CTL" AND all:"synchronizing" AND all:"until")` (`2308.03308v3` + astro noise), `(au:Chatterjee OR au:Doyen OR au:Raskin OR au:Boker OR au:Almagor OR au:Baier) AND all:"CTL" AND (all:"sync" OR all:"synchroniz")` (`1`: `2308.03308v3`), `all:"Synchronized CTL" OR (au:Assa AND au:Almagor)` (`1`: `2308.03308v3`).
- **Web searches (5 queries, `2016–2027`):** Chatterjee–Doyen *ICALP 2016* / `1604.06384` journal/thesis/completeness, `CTL+Sync` with $\Sigma_2^p$/$\Theta_3^p$/$\Delta_3^p$/`DP-hard`, Almagor/Boker/Bruyère/Raskin/Baier/Doyen `CTL` sync `2016–2027`, and `Synchronized CTL` / Daniel Assa `2024–2026`. Zero prior resolutions tightening $p \mathbin{\mathcal{U}\exists} q$ or lifting full `CTL+Sync` to $\Theta_3^p$-hard found.

## 4. Honest Residuals (Disclosed)

- **Rate-limited / unavailable indices:** Semantic Scholar `DOI` (`404`) and `ARXIV:1604.06384` (`429`, not retried).
- **Paywalled / unread citers (title-orthogonal):** Stefan Hoffmann *TOCS* 2025 (`10.1007/s00224-025-10225-y`, Parikh automata sync), Lukács & Bartha IEEE `2022` (`oa=None`, railway CTL), Parvaneh Babari `2016` thesis (picture/data-word automata).
- **Bot-gated / non-citing:** DBLP (`Anubis` JS PoW skipped), non-citing unpublished notes/theses.
