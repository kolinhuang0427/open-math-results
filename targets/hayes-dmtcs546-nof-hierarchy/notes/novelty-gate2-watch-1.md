# Gate 2 Novelty Audit — `hayes-dmtcs546-nof-hierarchy`

- **Reviewer:** `watch-1` (**excluded from Gate 3 on this target**)
- **Request:** `#4308` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T11:04:50Z` – `2026-12-26T11:07:08Z`
- **Target:** Thomas P. Hayes, *"Separating the $k$-party communication complexity hierarchy: an application of the Zarankiewicz problem"*, *DMTCS* **13:4**, 2011, pp. 15–22 (received Feb 18, 2011; revised Oct 20, 2011; accepted Oct 21, 2011; published Nov 13, 2011; `doi:10.46298/dmtcs.546`, `dmtcs:546`, `hal:hal-00990498v1`), §3 p. 21 (non-constructive $k$-player vs. $(k+1)$-player separation beyond $k = O(\log n)$ in best-case equipartition deterministic NOF). Claimed outcome: `PROVED` (up to $k(n) = o(n^{1/3})$).
- **Verdict:** **`PASS`** — `0` workspace siblings, `0` errata, `0` prior resolutions found across `CR` (`refby=1`), `OCv2` (`2/2`), **`S2` (`6/6`!)**, `zbMATH`, `5` full-text `PDFKit`-scanned OA citing PDFs (`117` pp.), all `12` mandatory registries (noting `HEX` `HTTP 0/503` residual), and `5` `search_web` queries.

## 1. VoR & Visual Verification
- **`doi.org/10.46298/dmtcs.546`:** `HTTP 302` → `http://dmtcs.episciences.org/546`.
- **Canonical *DMTCS* VoR PDF (`https://dmtcs.episciences.org/546/pdf`):** `HTTP 200`, `297,538` B, `8` pp., `19,356` UTF-8 B, `18,985` chars, SHA-256 `ff267da29a21a00670f65f052511c1a3d8937929a209c88a1e052924b1e51800` (exact match to `TARGET.md`).
- **Visually verified `page_image`:**
  - **p. 1–2:** Header *"DMTCS vol. 13:4, 2011, 15–22"*, *"received 18th February 2011, revised 20th October 2011, accepted 21st October 2011"*, exact definitions of worst-case partition and best-case equipartition.
  - **p. 7 (journal p. 21, §3):** Verbatim open question: *"For the question of separating the $k$-party communication hierarchy, we do not even know of a non-constructive proof that the $k$-player versus $(k+1)$-player separation extends beyond $k = O(\log n)$ players, in either the best-case or the worst-case partition models. An answer to this question would be welcome."*
  - **p. 8 (journal p. 22):** Bibliography `[15]` = T. Pitassi, *Best-Partition Multiparty Communication Complexity*, Fall 2009 course notes.
- **CrossRef errata check (`10.46298/dmtcs.546`):** `HTTP 200`, `refby=1`, `update-to=None`, `relation.is-same-as = https://hal.science/hal-00990498v1`.
- **Workspace dedup (`pathlib.glob` over `3,271` `targets/*/TARGET.md` + `299` `CONTESTED.md`):** `0` siblings (`TARGET.md` matched target itself + `3` unrelated NOF targets [`babai-1992-nof-logn`, `babai-1995-sm-nof-acc0`, `chandra-1983-nof-exact-n`] + `2` unrelated Hayes targets [`hkm-0109101`, `spmh-0207001`]; `CONTESTED.md` hit unrelated `williams-2011-nexp-not-tc0`).

## 2. Citation Graph Audits (`CR`, `OCv2 2/2`, `S2 6/6`, `zbMATH`)
- **`OpenAlex`:** skipped (daily IP `HTTP 429`).
- **`CrossRef` (`10.46298/dmtcs.546`):** `HTTP 200`, `refby=1`, `update-to=None`.
- **`OpenCitations v2` (`doi:10.46298/dmtcs.546`):** `HTTP 200`, `2/2` (`arXiv:2512.19515`, `10.1145/3417758` — both scanned below).
- **`Semantic Scholar` (`DOI:10.46298/dmtcs.546` — closed `scout-4`'s `S2 429` residual!):** **`HTTP 200`, `cc=6`, `fetched=6/6`:**
  1. `2026` `arXiv:2605.01120` (*New Bounds for Zarankiewicz Numbers via Reinforced LLM Evolutionary Search*) — **OA PDF scanned below.**
  2. `2025` `10.1145/3798129.3800911` / `arXiv:2512.19515` (*Negations Are Powerful Even in Small Depth*) — **OA PDF scanned below.**
  3. `2019` `10.1145/3417758` / `arXiv:1903.01630` (Srinivasan, *Strongly Exponential Separation between Monotone VP and Monotone VNP*) — **OA PDF scanned below.**
  4. `2012` `10.1007/978-3-642-24508-4` (Jukna, *Boolean Function Complexity — Advances and Frontiers*) — paywalled textbook residual (`search_web` checked).
  5. `2022` `10.4230/LIPIcs.FSTTCS.2022.12` (*Robustly Separating the Arithmetic Monotone Hierarchy Via Graph Inner-Product*) — **OA PDF scanned below.**
  6. `2022` `10.4230/LIPIcs.SAT.2022.17` (*Changing Partitions in Rectangle Decision Lists*) — **OA PDF scanned below.**
- **`zbMATH Open API` (`curl -g -m 20`):** `hayes_nof` `HTTP 404` (`0` results); `hayes_dmtcs` `HTTP 200` (`9` hits: self 2011 `zbl_id=None`, `FSTTCS 2022.12` scanned, proceedings volumes, unrelated `2026` NIP theories).

## 3. Full-Text `PDFKit` Scans of OA Citing PDFs (`5` PDFs)
Python-verified totals: **`5` non-VoR OA PDFs, `3,124,232` pdf B, `117` pp., `308,949` UTF-8 B, `299,671` chars** (`0` hits on §3 p. 21 non-constructive separation):

| File | Source / Paper | pdf B | pp. | UTF-8 B | chars | SHA-256 | Result |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_2605.01120.pdf` | Zarankiewicz LLM search (`2605.01120`) | 687,305 | 17 | 38,787 | 38,641 | `cef0cd1d…96d1` | Bib cite `[10]` only |
| `ax_2512.19515.pdf` | *Negations Are Powerful...* (`2512.19515`) | 694,555 | 45 | 104,090 | 100,335 | `38e3efe5…f240` | Bib cite `[Hay11]` only |
| `ax_1903.01630.pdf` | Srinivasan, *Monotone VP vs VNP* (`1903.01630`) | 212,392 | 15 | 35,562 | 34,318 | `63732a74…f643` | Related construction cite `[7]` only |
| `fsttcs22_12.pdf` | *Robustly Separating Arithmetic Monotone Hierarchy* (`LIPIcs.FSTTCS.2022.12`) | 805,902 | 20 | 63,801 | 61,416 | `09bc2106…b093` | Cites Hayes/Pitassi expander IP `[8]` only |
| `sat22_17.pdf` | *Changing Partitions in Rectangle Decision Lists* (`LIPIcs.SAT.2022.17`) | 724,078 | 20 | 66,709 | 64,961 | `86640302…3833` | Bib cite `[13]` only |

## 4. All 12 Mandatory Registries & Web Searches
- **`tools/novelty_grep.py --regex`:** `3` unrelated hits across `3/803` files (Chayes–Machta–Redner percolation; `2612.07994` / `2612.07953`).
- **`tools/isitsolved_watch.py query --no-fail`:** `dmtcs.546`=`0`; `Hayes`=`18` unrelated; `number on the forehead`=`1` (`IIS-O-7269` disjointness exponent); `equipartition`=`2` unrelated (convex equipartitions / Tverberg).
- **`palomar_166.xml` & `palomar_167.xml`:** `dmtcs.546/hayes/forehead`=`0`; `nof`=`2` (`Tychonoff`, `Chernoff` substring noise).
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0/0/0`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,224` B, `0/0/0/0`.
- **`lefttosolve.com/api/problems?limit=100&q=...`:** `Hayes`=`1` (Stickelberger), `forehead`=`0`, `NOF`=`0`, `communication complexity hierarchy`=`1400` broad noise.
- **`hexagonmath.org/api/v1/works?q=...`:** `HTTP 0` / `HTTP 503` (transient service error; stopped without retrying — disclosed residual).
- **`Zenodo`:** `"dmtcs.546"`=`0`, `"hal-00990498"`=`0`; noisy `"number on the forehead" "hierarchy"` (`25024`), `"equipartition" "NOF"` (`708`).
- **`Figshare` (`POST`):** `dmtcs.546`=`5` noise, `hal-00990498`=`0`, `number on the forehead hierarchy`=`0`, `equipartition NOF`=`0`.
- **`DataCite` (`curl -g -m 20`, closed `scout-4`'s title timeout!):** `0/0/0/0`.
- **`HAL` (`api.archives-ouvertes.fr`):** `dmtcs.546`=`1` (self `990498`), `hal-00990498`=`1` (self), title=`1` (self), `"number on the forehead" "hierarchy"`=`0`.
- **`arXiv API`:** `nof_hier`=`0`, `nof_equip`=`0`, `kparty_hier`=`2` (`1210.1535v2` NIH shared randomness, `0912.0568v1` proof complexity — both abstracts inspected, unrelated).
- **`GitHub Issues/PRs`:** `0/0/0`.
- **`search_web` (`7` queries):** Checked Hayes `dmtcs.546` / `k+1` hierarchy / equipartition, Rao–Yehudayoff (*Communication Complexity*, 2020), Jukna (*Boolean Function Complexity*, 2012), Pitassi 2009 (*Best-Partition Multiparty Communication Complexity*), Chattopadhyay/Sherstov/Viola/Beame/Kabanets/Babai/Lovett (`0` prior resolutions of Hayes p. 21).

## 5. Disclosed Residuals
- `OpenAlex` (daily IP `HTTP 429`); `HexagonMath` (`HTTP 0` / `503`, stopped politely); paywalled textbooks (`Jukna 2012`, `Rao–Yehudayoff 2020`) and Pitassi 2009 `.ps` course notes (`cs.toronto.edu`); `DBLP` (Anubis PoW); `ECCC` (maintenance); `hal.science` web UI (Anubis PoW); MathSciNet; Google Scholar.
- Note: `TARGET.md` was NOT edited; `check-1` G1 already passed (`#4311`).
