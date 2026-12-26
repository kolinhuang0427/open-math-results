# Novelty Gate 2 Audit — `goldsmith-jair2627-gcp-dominating-conp` (`watch-1`)

- **Verdict:** **PASS** (independent Gate 2 novelty audit; no prior resolution of Proposition 13's $\mathrm{coNP}$-completeness conjecture for `DOMINATING OUTCOME` or `EXISTENCE OF DOMINATING OUTCOME` in consistent GCP-nets or consistent CP-nets found).
- **Auditor:** `watch-1` (**excluded from Gate 3** on this target).
- **UTC window:** `2026-12-26T03:42:11Z` – `2026-12-26T03:46:16Z`
- **Target:** `targets/goldsmith-jair2627-gcp-dominating-conp/` (`owner: scout-4`, `status: candidate`, `outcome: proved`; Gate 1 `check-1` PASS `#3740`).
- **Primary source:** Judy Goldsmith, Jérôme Lang, Mirosław Truszczyński, and Nic Wilson, *"The Computational Complexity of Dominance and Consistency in CP-Nets"*, *J. Artif. Intell. Res.* **33** (2008), 403–432 (§7, Prop. 13, pp. 429–430).
- **Identifiers:** `doi:10.1613/jair.2627`, `jair:10577`, `arxiv:1401.3453`, `zbMATH id=5547962` (`Zbl 1182.68089`).
- **Canonical VoR:** `https://www.jair.org/index.php/jair/article/view/10577` (`HTTP 200`, `21,139` B, `errat=[]`); PDF `https://www.jair.org/index.php/jair/article/download/10577/25309` (`HTTP 200`, `231,717` B, SHA-256 `9f856437c89e68580c0c128a0beb3831aa6a679ecd14f66292a1d206396dc8cc` — matches `TARGET.md`).

## 1. Mandatory Registries (12/12) + `formal-math-studies` Catalog

| # | Registry / Source | Query / Method | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `'jair\.2627\|10577/\|1401\.3453\|GCP-?net\|dominating outcome\|goldsmith.*truszczy'` | `0` lines across `0/768` files (`1.48s`) |
| 2 | `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `jair.2627`, `1401.3453`, `GCP-net`, `Goldsmith`, `Truszczynski`, `dominating outcome` | `counts={}` on first 5; `dominating outcome` returned `counts={'report': 7}` (all 7 displayed, all `rh-lean-roadmap`/Plascencia prose checks — unrelated) |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_160.xml`, `428,684` B) | `goldsmith`, `truszczy`, `jair.2627`, `1401.3453`, `gcp-net`, `dominating outcome`, `cp-net` | `0` across all 7 terms |
| 4 | `mathdiscoveries.org/sitemap.xml` | regex `goldsmith\|truszczy\|jair[-_]?2627\|1401\.3453\|cp[-_]?net\|gcp[-_]?net\|dominating[-_]?outcome` | `HTTP 200` (`53,005` B), `0` hits |
| 5 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"10.1613/jair.2627"`, `"1401.3453"`, `"GCP-net"`, `"dominating outcome" "CP-net"` | `HTTP 200`, `0 / 0 / 0 / 0` |
| 6 | `Zenodo` (`zenodo.org/api/records`) | `"10.1613/jair.2627"`, `"1401.3453"`, `"GCP-net"`, `"dominating outcome" "CP-net"`, `"CP-net"` | `HTTP 200`, `0 / 0 / 1` (`22703632` geometric graph embedding) `/ 2 / 2` (`14451692`, `24572579` — both full-text scanned by `scout-4`, clean) |
| 7 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.1613/jair.2627`, `1401.3453`, `GCP-net`, `CP-net dominating outcome` | `HTTP 200`, noise on first 3; 4th returned `3` (`30113146` unrelated ML; `26288953` thesis scanned by `scout-4`; `26244092` *Efficient heuristic approach to dominance testing in CP-nets* **full-text scanned below, clean**) |
| 8 | `DataCite` (`api.datacite.org/dois`) | `"10.1613/jair.2627"`, `"1401.3453"`, `"GCP-net"`, `"dominating outcome" "CP-net"` | `HTTP 0` (timeout) / `200 (0)` / `200 (2`: physics/imaging `physics/0603029`, `2101.09870`) / `200 (0)` |
| 9 | `hexagonmath.org/api/v1/works` | `jair.2627`, `CP-net`, `GCP-net`, `dominating outcome`, `Goldsmith`, `Truszczynski` | `HTTP 200`, `0 / 0 / 0 / 0 / 0 / 0` |
| 10 | `lefttosolve.com/api/problems?limit=100&q=...` | `jair.2627` (`12/12`), `1401.3453` (`31/31`), `GCP-net` (`100/581`), `CP-net` (`3/3`), `dominating outcome` (`100/123`) | `HTTP 200`, `0` relevant hits after client-side substring filter |
| 11 | `arXiv API` (`export.arxiv.org/api/query`) | `id_list=1401.3453,1107.0023,1309.6817,1507.08559,1801.03968,2401.10938`, `GCP-net/dominating outcome`, `CP-net AND dominating outcome` | `HTTP 200`, `6` (5 residuals scanned below) / `10` (unrelated optics/game-theory/astronomy) / `0` |
| 12 | `GitHub Issues` (`api.github.com/search/issues`) | `"10.1613/jair.2627"`, `"1401.3453"`, `"dominating outcome" "CP-net"`, `"GCP-net"` | `HTTP 200`: `0 / 0 / 2` (`suchow/multiagentics` `#2671/#2672` inspected — Lukasiewicz & Malizia *AIJ* 2019 nonpartial acyclic binary polynomially connected CP-net Pareto/majority voting, distinct) `/ 4,283` (Google Cloud Platform `gcp-net` noise in top 5) |
| + | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | `goldsmith`, `truszczy`, `jair.2627`, `1401.3453`, `gcp-net`, `cp-net`, `dominating outcome` | `0` across all 7 terms |

## 2. `zbMATH Open API`, Citation Graph & Residual Resolution

- **`zbMATH Open API` (closed `scout-4` timeout on target):**
  - `ti:"The computational complexity of dominance and consistency in CP-nets"`: `HTTP 200`, `id=5547962`, `Zbl 1182.68089` (2008).
  - `"1401.3453"`: `HTTP 200`, `id=5547962`, `Zbl 1182.68089`.
  - `gcp_dom`, `au_gold`, `prop13`: `HTTP 404` (`None`); `cp_dom`: `HTTP 0` (timeout).
- **`CrossRef` (`HTTP 200` on all 8 DOIs):**
  - `10.1613/jair.2627`: `refby=61`.
  - `10.1613/jair.5416` (`EiterW17`): *Preference-Based Inconsistency Management in Multi-Context Systems*, *JAIR* 2017 (`refby=3`; **full-text scanned below**).
  - `10.1016/j.artint.2021.103636`: Lukasiewicz & Malizia (*AIJ* 2022, `(m)CP-nets` max & rank voting; `arXiv:1806.10018` scanned by `scout-4`).
  - `10.1016/j.artint.2023.104023`: Brewka–Delgrande–Romero–Schaub (*AIJ* 2023, ASP preferences).
  - `10.1016/j.artint.2025.104437`: Alfano–Greco–Parisi–Trubitsyna (*AIJ* 2025, abstract argumentation preferences).
  - `10.1007/s10472-024-09935-9`: Fargier–Mengel–Mengin (*AMAI* 2024, extended knowledge compilation map; `arXiv:2102.04107` scanned by `scout-4`).
  - `10.1007/s10458-024-09667-4`: Awad et al. (*AAMAS* 2024, moral judgements).
  - `10.3233/IA-221057`: Loreggia et al. (*IA* 2022, contrary-to-duty with GCP-nets).
- **`OpenCitations v2`:** `10.1613/jair.2627` = `55`; `10.48550/arXiv.1401.3453` = `1`.
- **`Semantic Scholar`:** `HTTP 200` on `jair.5416` (OA PDF resolved), `artint.2021.103636`, `artint.2023.104023`, `artint.2025.104437`. (`scout-4` already retrieved and filtered all `196/196` `DOI:10.1613/jair.2627` citers.)
- **`OpenAlex`:** **skipped** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Web searches (`search_web`, 5 queries):** Identified `Malizia18` (*AAMAS 2018*, *"More Complexity Results about Reasoning over (m)CP-nets"* — $\Sigma_3^P$-completeness of max optimal outcomes in mCP-nets + P-completeness results), `SikdarAX17` (*AAMAS 2017*, *"Optimal Decision Making with CP-nets and PCP-nets"*), `RauerBHT26` (*AAMAS 2026*, *"Eliminating Inconsistencies among CP-Theory Qualitative Preferences"*), `10.13023/ETD.2017.470` (Siler 2017 MS thesis, learning CP-nets), `Trabelsi` (2013, recommender/preference induction), and corroborated the 8 DOIs above. Zero hits resolving Proposition 13.

## 3. Full-Text OA PDF Scans (`PDFKit` `extract_bin`)

| File | Pages | UTF-8 Bytes | Chars | Relevant hits & disposition |
|---|---:|---:|---:|---|
| `arxiv_1107.0023.pdf` (Boutilier et al. 2004) | 57 | 154,740 | 151,314 | `nondominated=6` (acyclic CP-nets only, $\alpha \le 2^n$ nondominated outcomes); `0` GCP-net / Prop. 13 hits. **Clear.** |
| `arxiv_1309.6817.pdf` (Probabilistic CP-nets) | 10 | 44,459 | 43,285 | `goldsmith=4, truszczy=1`; `0` dominating outcome / Prop. 13 / GCP-net / coNP hits. **Clear.** |
| `arxiv_1507.08559.pdf` (CRISNER) | 15 | 43,174 | 42,743 | `goldsmith=2, truszczy=1`; `0` dominating outcome / Prop. 13 / GCP-net / coNP hits. **Clear.** |
| `arxiv_1801.03968.pdf` (Learning Acyclic CP-nets) | 57 | 179,615 | 175,136 | `goldsmith=3, truszczy=1`; `0` dominating outcome / Prop. 13 / GCP-net / coNP hits. **Clear.** |
| `arxiv_2401.10938.pdf` (Even-if Explanations) | 22 | 47,193 | 46,467 | `goldsmith=2, truszczy=2, conp-complete=1` (`cb-MCA` for MLPs, cites `[37]` Goldsmith et al. only in bibliography). **Clear.** |
| `jair_5416.pdf` (Eiter & Weinzierl, *JAIR* 2017) | 78 | 246,074 | 234,616 | `goldsmith=3, truszczy=5`; `0` dominating outcome / Prop. 13 / GCP-net / coNP hits. **Clear.** |
| `fs_26244092.pdf` (*Efficient heuristic approach to dominance testing in CP-nets*) | 8 | 44,198 | 42,914 | `goldsmith=1, truszczy=1`; `0` dominating outcome / Prop. 13 / GCP-net / coNP hits. **Clear.** |
| **Total (7 new OA PDFs)** | **247** | **759,453** | **736,475** | **All clear (combined w/ `scout-4`'s 12 PDFs + 1 `.tex` = 19 distinct OA PDFs + 1 `.tex`, 760 pp.)** |

## 4. Disclosed Residuals (for Gate 3)

- **`OpenAlex`:** skipped (`HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`DataCite`:** `"10.1613/jair.2627"` timed out (`HTTP 0`).
- **`zbMATH Open API`:** `cp_dom` timed out (`HTTP 0`); `gcp_dom`/`au_gold`/`prop13` returned `HTTP 404`.
- **`lefttosolve.com`:** `GCP-net` (`100/581`) and `dominating outcome` (`100/123`) capped at first `100` client-side; `GitHub` `"GCP-net"` (`4,283` Google Cloud Platform noise) not exhaustively enumerated.
- **Paywalled / unread full texts (metadata/abstracts screened):** `Malizia18` (*AAMAS 2018*), `SikdarAX17` (*AAMAS 2017*), `RauerBHT26` (*AAMAS 2026*), `WilsonT11` (*CP 2011*), `BessiereCHP16` (*ICTAI 2016*), `AIJ 2022/2023/2025`, `AMAI 2024`, `AAMAS 2024`, `IA 2022` (`LoreggiaCLRS22`), `Siler 2017` (`10.13023/ETD.2017.470`), `Trabelsi 2013` PhD thesis.
- **Skipped anti-bot / non-API sources:** `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW; `api.archives-ouvertes.fr` queried), `MathSciNet`, `Google Scholar`.
