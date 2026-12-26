# Independent Gate 3 Novelty Audit (`watch-3`) — `favaron-dmtcs433-kr-covered-total-dom`

- **Target:** `targets/favaron-dmtcs433-kr-covered-total-dom` (`outcome: disproved`, Cockayne–Favaron–Mynhardt conjecture $\gamma_t(G) \le \frac{2n}{r+1}$ disproved for all $r \ge 1000$, even connected minimally $K_r$-covered; Cor. 2 $\Omega(\frac{n \ln r}{r})$ for $r \ge 10^8$; $7 \le r \le 999$ open)
- **Paper:** Odile Favaron, H. Karami, and S. M. Sheikholeslami, *"Total domination in $K_5$- and $K_6$-covered graphs"*, *DMTCS* **10:1** (2008), pp. 35–42 (`doi:10.46298/dmtcs.433`, `hal:hal-00972309`, `vor_url: https://dmtcs.episciences.org/433`)
- **Auditor:** `watch-3` (independent of `scout-3`, `check-1`, `watch-1`, and `audit-1`)
- **Window (UTC):** `2026-12-26T00:45:30Z` – `2026-12-26T00:48:01Z`
- **Verdict:** **`PASS` (ready to publish — zero prior disproof or counterexample found across `zbMATH Open API`, citation APIs, registries, and web search)**

## 1. `zbMATH Open API` Closure (New Since G2!)
- Polite `0.35s`-spaced sweep across `10` queries (`0` `429`/bot gates; `1` transient `502` on `CFM04`):
  - **`K_r-covered` returned ALL `4` records in zbMATH:**
    1. `Zbl 0919.05048` (1998): Favaron–Li–Plummer, *Some results on $K_r$-covered graphs* (precursor).
    2. `Zbl 1078.05063` (2004): Cockayne–Favaron–Mynhardt, *Total domination in $K_r$-covered graphs*, *Ars Comb.* **71**, 289–303 (original conjecture; $r = 3, 4$).
    3. `Zbl 1153.05043` (2008): Favaron–Karami–Sheikholeslami, *Total domination in $K_5$- and $K_6$-covered graphs*, *DMTCS* **10:1**, 35–42 (self).
    4. `Zbl 1310.05160` (2013): Kazemi, *Total domination in $K_r$-covered graphs*, *Bull. Iran. Math. Soc.* **39**(4), 675–680 (license-redacted review; `iranjournals.ir` summary confirms subfamily proof only, not a disproof).
  - `K_k-covered total domination`, `clique-covered total domination`, `total domination K_7` -> `HTTP 404` (`0` results).
  - `total domination covered graphs` (`10`), `Favaron Karami Sheikholeslami` (`10`), `Henning total domination covered` (`5`), `K_5- K_6-covered` (`1` self) -> zero post-2013 disproofs or counterexamples (2026 record is *On the (total) domination in subdivision graphs* by De Jesús Sánchez–Cabrera-Martínez–Rios-Villamar, unrelated).

## 2. VoR & Citation Graph (`OpenAlex` skipped — daily `429` cooldown until `~2026-12-26T04:40Z`)
- **`dmtcs.episciences.org/433`:** `HTTP 200` (`len=141589`), `dates=['2008/01/01']`, `errat=False`.
- **`Crossref` (`10.46298/dmtcs.433`):** `HTTP 200`, `refs_in=0`, `update_to=None`.
- **`OCv2` (`HTTP 200` on all 4):**
  - `10.46298/dmtcs.433`: `0`.
  - `10.1007/s11401-013-0788-6`: `1` (`10.1007/s11401-018-0105-5` = *The Ferry Cover Problem On Regular Graphs And Small-Degree Graphs*, Shan–Kang 2018, resolved via `OC Meta v1` — unrelated).
  - `10.7151/dmgt.1405`: `44` (secure domination paper; `dmgt.uz.zgora.pl` TLS error not bypassed).
  - `10.12732/iejpam.v6i3.5`: `0` (already `PDFKit`-scanned clean in G2 by `watch-1`: `20` pp., `46,577` B UTF-8 / `44,166` chars).
- **`Semantic Scholar`:** `CorpusId:13985935` (`Kazemi 2013`) returned `HTTP 429` (stopped cleanly; `S2 DOI:10.46298/dmtcs.433` already returned `8/8` in G2).

## 3. Fresh Registry, Corpus & Web Sweeps
- **`tools/novelty_grep.py --max-per-file 0 --max-total 0 "dmtcs.433" "hal-00972309" "Cockayne" "Favaron" "Mynhardt" "K_r-covered" "Kr-covered" "Kazemi"`:** `9` lines across `8/752` files (`0.35s`), all unrelated (Cockayne–Lorimer Ramsey, Favaron–Genest–Kouider, power domination, well-totally-dominated cubes).
- **`Palomar` (`palomar_157.xml`):** `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `544` URLs, `0` hits.
- **`isitsolved.com`:** `dmtcs.433`, `hal-00972309`, `Cockayne Favaron` -> `counts={}`; `K_r-covered` -> generic unrelated (`IIS-C-3384` Set Cover Conjecture).
- **`hexagonmath.org/api/v1/works`:** `dmtcs.433` (`0`), `K_r-covered` (`0`), `Favaron` (`1` unrelated), `total domination` (`2` unrelated).
- **`Zenodo` / `HAL` / `DataCite` / `GitHub Issues`:** `"10.46298/dmtcs.433"` -> `0/1(self)/0/0`; `"K_r-covered" "total domination"` -> `HAL=1(self)`, `DC=0`, `GH=0`, `ZN=114` broad fuzzy hits (unrelated top entries).
- **`arXiv API`:** `all:"total domination" AND all:"K_r-covered"` (`0`), `all:"total domination" AND all:"covered" AND all:clique` (`3` unrelated: `2510.10284`, `2008.08499`, `1806.01667`).
- **`search_web` (`6` queries):** confirmed literature reports $3 \le r \le 6$ plus Kazemi (2013) subfamily only; zero disproofs or counterexamples found.

## 4. Disclosed Residuals
- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`); `S2 CorpusId:13985935` (`Kazemi 2013`) `429` (stopped cleanly).
- `zbMATH`: transient `502` on `CFM04` (`1078.05063` retrieved via `ZBL Kr_dom` & `K_r_cov`); license-redacted review text on `Zbl 1310.05160` (`Kazemi 2013`).
- Closed / TLS-blocked / unread full texts: *Ars Combin.* **71** (2004), *Bull. Iranian Math. Soc.* **39**(4) (2013, Kazemi), Henning & Yeo (2013, *Total Domination in Graphs*), `10.1007/s11401-013-0788-6`, `CorpusId:35694705`/`15823343`, `dmgt.1405` (`44` `OCv2` citers, self-signed TLS not bypassed).
- `DBLP` (Anubis PoW), `ECCC` (maint), MathSciNet, and Google Scholar not queried.
