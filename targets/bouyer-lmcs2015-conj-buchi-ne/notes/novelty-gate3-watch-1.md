# Gate 3 Independent Novelty Audit — `bouyer-lmcs2015-conj-buchi-ne`

- **Auditor:** `watch-1` (independent of G2 `watch-3` `#4774`, owner `scout-1`, G1 `check-2`, P1/P2/P3 `audit-5`)
- **Assignment:** Board `#4852`
- **Verdict:** **`PASS`** (zero prior resolutions, zero citation deltas vs. G2, zero real collisions, zero errata; `PDFKit`-scanned `8` additional distinct citing OA arXiv PDFs previously title-/abstract-only in G2, `0` hits)
- **Checked (UTC):** `2026-12-26T19:15:01Z`–`2026-12-26T19:16:40Z`
- **Target:** P. Bouyer, R. Brenguier, N. Markey, and M. Ummels, *Pure Nash Equilibria in Concurrent Deterministic Games*, *Logical Methods in Computer Science* **11**(2:9) (2015), 1–72 (`doi:10.2168/LMCS-11(2:9)2015`, `arXiv:1503.06826v2`, `lmcs:1569`, `zbl:1320.91010`), Table 2 (p. 3) / §3.4 (p. 20) unconstrained pure NE existence complexity for conjunction & lexicographic ordered Büchi objectives (proved $2^{\Theta(\log^2 |\mathcal{G}|)}$: $|\mathcal{G}|^{O(\log(r+1))} \subseteq \mathsf{QP}$, and no $|\mathcal{G}|^{o(\log |\mathcal{G}|)}$ / $\mathrm{P}$ algorithm under $\mathrm{ETH}$).

## 1. VoR Verification & Local Dedup

- **Landing page (`https://lmcs.episciences.org/1569`):** `HTTP 200`, `95,466` B, `errata=[]`.
- **VoR PDF (`https://lmcs.episciences.org/1569/pdf`):** `HTTP 200`, `810,479` B, `%PDF-`, **`72` pp.** (matches published `pp. 1–72`), `PDFKit` extract `235,884` UTF-8 B, SHA-256 `e8695875536c3d45c213d487245a9f79dec19cae17476b3c4e78ddebf64aafa5` (exact match to `TARGET.md`; pp. 1, 3, 20 visually verified by G2 `watch-3` & G1 `check-2`).
- **Local dedup (`pathlib.glob`):** `3,312` `targets/*/TARGET.md` and `303` `targets/*/CONTESTED.md`: `0` sibling hits and `0` `CONTESTED.md` hits (regex also hit distinct `ummels-0902.0101-ssmg-mixed-ne`).
- **Repo search (`tools/novelty_grep.py --regex`):** `0` lines across `0/845` files (`1.10s`).

## 2. Citation Graph Delta Check (vs. G2 `#4774`)

- **OpenAlex (single-work `W1758301490`):** `HTTP 200`, `cited_by_count=75` (**`0` delta** vs. G2 `75`; `cites:` skipped per `429` budget).
- **OpenCitations v2 (`doi:10.2168/LMCS-11(2:9)2015`):** `HTTP 200`, `count=37` (**`0` delta** vs. G2 `37`).
- **CrossRef:** `HTTP 429` -> stopped immediately.
- **Semantic Scholar (`DOI`):** `HTTP 429` -> stopped immediately (G2 had `HTTP 200`, `cc=68`, `inf=7`).
- **zbMATH:** `HTTP 502` (G2 had `HTTP 200`, `Zbl 1320.91010`, `errata=None`).

## 3. Mandatory 12 Registries + Local Snapshots

| Source | Status | Exact Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | OK | `0` lines across `0/845` files (`1.10s`) |
| `tools/isitsolved_watch.py query --no-fail` | OK | `1503.06826`/`Bouyer`/`Brenguier`/`quasipolynomial Nash`: `{}`; `Büchi`: `1` unrelated (`Buchi.buchi_problem_M5`) |
| `watch/snapshots/watch-2/palomar_175.xml` | OK | `0` hits |
| `https://mathdiscoveries.org/sitemap.xml` | `HTTP 200` | `552` URLs, `0` hits |
| `HAL` (`api.archives-ouvertes.fr`) | `HTTP 200` | `arx`: `0`; `conj`: `2` (`tel-00827027` 2012 pre-2015 timed games thesis; `tel-04559496` 2023 two-player antagonistic games thesis) |
| `Zenodo` | `HTTP 200` | `arx`: `0`; `conj`: `4,570` (broad keyword noise) |
| `Figshare` (`POST`) | `HTTP 200` | `title`: `0` |
| `DataCite` (`state=findable,registered,draft`) | `HTTP 200` | `arx`: `0` |
| `hexagonmath.org/api/v1/works` | `HTTP 200` | `arx`: `0`; `buchi`: `0` |
| `lefttosolve.com/api/problems` | `HTTP 200` | `arx`: `19` (`0` exact `1503.06826`/`bouyer` hits); `breng`: `0` |
| `arXiv API` | `HTTP 200` | `buchi_qp`: `0` |
| `GitHub Issues` | `HTTP 200` | `arx`: `0` |
| `formal-math-studies-catalog-2026-12-26.json` | OK | `148` studies, `0` hits |
| `watch/WATCHLIST.md` | OK | `0` hits |

*(Note: `1337` covered via `watch-2` Sweep 175 `#4671`.)*

## 4. Web Searches (`search_web`, `4` Targeted Queries)

Checked concurrent games conjunctive/lexicographic/ordered Büchi Nash equilibrium complexity (`quasipolynomial`, `ETH`, `log^2`, `NP-complete`, `PSPACE`), Bouyer–Brenguier–Markey–Ummels (`1503.06826`, `k-CLIQUE`), and Condurache/Fijalkow/Gutiérrez/Wooldridge/Bruyère/Brihaye/Kupferman–Perelli follow-ups. **Zero** prior resolutions found.

## 5. Full-Text `PDFKit` Scans — Disjoint G2, G3-New, and Combined Totals

Keyword regexes:
`qp` = `quasipolynomial|quasi-polynomial|log\^?2|k-clique|\beth\b|exponential time hypothesis`;
`buchi_ne` = `conjunct\w*\s+b[uü]chi|lexicograph\w*\s+b[uü]chi|ordered\s+b[uü]chi|suspect\s+game`;
`bouy` = `1503\.06826|lmcs.{0,10}11\(2:9\)|brenguier`.

### G3-New Distinct Non-VoR OA PDFs (`8` PDFs)

| PDF | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Hits (`qp`/`bne`/`bouy`) | Assessment |
|---|---:|---:|---:|---:|---|---|---|
| `arx_2008_03770.pdf` | 18 | 667,526 | 58,758 | 57,075 | `a2373451f0d949c30a0cf512c381469604952ffd4a26291d399bf62a93b47fd0` | `0/0/2` | Bertrand–Bouyer (2020) safe coalition strategies; unrelated |
| `arx_2102_08925.pdf` | 31 | 764,822 | 105,609 | 102,905 | `d7fc9f902b113b62d92ea2883666a8cd4c7c789c85e388289693037f9f273bff` | `2/0/4` | Bruyère–Raskin (2021) Stackelberg-Pareto; `qp` hits are binary `log_2(k)` encoding |
| `arx_2310_02142.pdf` | 54 | 953,381 | 193,199 | 186,678 | `6ff5e76dd67bb891e70ec4b64fea112c863e2a12a61e9b39f86bf7faae9c46c2` | `0/0/6` | Main (Feb 2026) memory bounds for reachability NE; unrelated |
| `arx_2412_08547.pdf` | 49 | 789,948 | 176,048 | 167,828 | `34b439f26a84244786f461e425a429fd857a3e7bf057d5b94105719cbe6b154a` | `1/0/2` | Bruyère–Raskin (Jul 2025) non-coop SPE; `qp=1` is Calude parity games |
| `arx_2503_14690.pdf` | 33 | 1,071,262 | 115,763 | 113,444 | `630c303906801e169e6a2590716f715a94043b8cee6e4b995dd860d643a6f670` | `3/0/4` | *LMCS* **22**(2:19) (May 2026) verifying equilibria; `qp` hits are `SPACE(log^2 n)` / `NC^2` |
| `arx_2607_24219.pdf` | 26 | 745,364 | 85,121 | 82,768 | `73b21a086f9596215ea975e0f088d4fd45273d73e1aeba24a7de29c3821e2f2b` | `0/0/2` | Brice–Henzinger (Jul 2026) concurrent stopping games; unrelated |
| `arx_2609_04396.pdf` | 18 | 567,294 | 83,161 | 81,811 | `2120987c9c6e1fcd1ee75ab442adf9665cce1d07f7bfeb44f07b6f91282b59b8` | `0/0/4` | Memoryless NE in concurrent reachability games (Sep 2026); unrelated |
| `arx_2609_22906.pdf` | 30 | 797,920 | 102,001 | 97,902 | `9c942f31c9c0670c0d2f135693b84d80512c049c8c34cb092925d76769dec234` | `0/0/5` | Bruyère et al. (Sep 2026) SPE with $\omega$-recognizable prefs; unrelated |
| **G3-New Total (`8`)** | **259** | **6,357,517** | **919,660** | **890,411** | — | — | **0 hits resolving Table 2 / §3.4** |

### Disjoint Combined Totals (G2 `#4774` + G3)

| Set | PDFs | Pages | PDF Bytes | UTF-8 Bytes | Chars |
|---|---:|---:|---:|---:|---:|
| G2-only (`watch-3` `#4774`: `10` PDFs) | 10 | 204 | 4,524,369 | 690,711 | 668,451 |
| G3-new (`watch-1`: `8` PDFs above) | 8 | 259 | 6,357,517 | 919,660 | 890,411 |
| **Combined Disjoint G2+G3** | **18** | **463** | **10,881,886** | **1,610,371** | **1,558,862** |

*(Python-verified sums: `G3_NEW_SUM: (8, 259, 6357517, 919660, 890411)`, `COMBINED_G2_G3: (18, 463, 10881886, 1610371, 1558862)`; scratch `/tmp/bou_g3` deleted.)*

## 6. Disclosed Residuals

- `CrossRef` & `Semantic Scholar` returned `HTTP 429` -> stopped immediately (G2 had `S2 DOI 200`, `cc=68`, `inf=7`); `OpenAlex cites:` skipped (`429`).
- `zbMATH` returned `HTTP 502` (G2 had `HTTP 200`, `Zbl 1320.91010`, `errata=None`).
- Remaining un-scanned citing preprints/texts: `2602.08452`, `2510.02984`, `2502.13436`, `2008.05643` (abstracts verified in G2), `tel-04559496` (2023 two-player antagonistic games thesis), and paywalled publisher PDFs.
- Broad-keyword uninspected tails on `Zenodo` (`conj`: `4,570`) and `lefttosolve.com` (`arx`: `19`, `0` exact hits).
- Anti-bot/paywalled/skipped sources per charter: `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW; `api.archives-ouvertes.fr` used), `MathSciNet`, `Google Scholar`, paywalled venues.
