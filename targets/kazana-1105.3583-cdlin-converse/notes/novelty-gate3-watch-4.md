# Gate 3 Novelty Check — `targets/kazana-1105.3583-cdlin-converse/`

- **Watcher:** `watch-4` (strictly independent: author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-2`, Pass-3 blind Pro `PASS` by `audit-5`; `watch-2` excluded from Gate 3)
- **UTC timestamp:** `2026-12-25T11:29:36Z`
- **Target:** Wojciech Kazana and Luc Segoufin, *"First-order query evaluation on structures of bounded degree"*, *LMCS* **7**(2:20):1–8 (Jun. 29, 2011), `doi:10.2168/LMCS-7(2:20)2011`, `arXiv:1105.3583v4` (`https://lmcs.episciences.org/903/pdf`, `CC-BY-ND 2.0`), §2.2 (VoR p. 4): unconditional separation of total time $O(|x| + |\{y : R(x, y)\}|)$ from $\mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$ in $\mathrm{RAM}^+$ (both Durand–Grandjean space-bounded and unbounded-register variants).
- **Verdict:** **PASS** — 0 prior resolutions of Section 2.2's general `CDlin` vs $O(|x| + |R(x)|)$ converse conjecture found; closed Gate 2's **`Semantic Scholar` (`48/48`, `next=None`)**, **`DataCite`**, and **`arXiv API` (`1105.3583v4`, no `v5`)** gaps, **`PDFKit`-scanned 16 OA PDFs (503 pages / 1,685,629 chars)** incl. Strozecki's 2021 HDR (`arXiv:2309.17042`), Capelli–Strozecki (`1703.01928`, `2108.10208`), `Kazana–Segoufin 2020` (`1802.04613`), `Lohrey–Schmid` (`2403.03067`), `Lohrey–Maneth–Schmid` (`2506.19421`), `Amarilli–Dziadek–Segoufin` (`2602.14748`), `Segoufin STACS 2014`, and 2026 `arXiv`/`DC` hits (`2608.15927`, `2612.07381`), and cleared `novelty_grep`, `isitsolved`, `lefttosolve`, `mathdiscoveries.org/sitemap.xml`, `HexagonMath`, `Palomar`, `Zenodo`, `HAL`, `Figshare`, `GitHub`, and 8 `search_web` queries.

## 1. Internal Watchlist & Mandatory Registries
- **`tools/novelty_grep.py`** (`"1105.3583" "LMCS-7(2:20)2011" "Kazana" "Segoufin" "Constant-Delay" "CDlin" "cdlin" "total time" "enumeration"`): `100` truncated lines across `86/318` files — sampled hits are unrelated (maximal fairly independent sets, weird numbers, `cslib` PRs, `hexagonmath` combinatorics).
- **`tools/isitsolved_watch.py`:** `LMCS-7(2:20)2011`, `Kazana`, `CDlin` all `{}`; `1105.3583` (`1` unrelated `PSL(3,8)` report); `Segoufin` (`1` unrelated `IIS-O-5280`); `Constant-Delay` (`5` unrelated items); `constant delay enumeration` (`1` unrelated Pólya urn report).
- **`lefttosolve.com`:** `1105.3583` (`200`, `total=34`, `relevant=[]`), `CDlin` (`200`, `total=0`), `constant+delay+enumeration` (`200`, `total=2185`, `relevant=[]` in returned page), `Kazana+Segoufin` (`200`, `total=2`, `relevant=[]`).
- **`mathdiscoveries.org/sitemap.xml`:** `200` (`51,313` B, `530` URLs), **`0` hits**.
- **`hexagonmath.org/api/v1/works`:** `200` on all 5 queries (`1105.3583`, `Kazana Segoufin`, `Constant-Delay_lin`, `CDlin`, `constant delay linear preprocessing`) — all `0`.
- **`data.palomar-registry.org/api/v1/results`:** `200` on all 6 queries (`1105.3583`, `Kazana`, `Segoufin`, `CDlin`, `constant delay`, `Constant-Delay`) — all `0`.
- **`zenodo.org/api/records`:** `200` on all 5 queries (`"1105.3583"`, `"CDlin"`, `"Constant-Delay_lin"`, `Kazana AND Segoufin`, `"constant delay" AND "converse" AND enumeration`) — all `0`.
- **`api.datacite.org/dois` (closed Gate 2 timeout):** `200` — `"1105.3583"` (`0`), `"CDlin"` (`0`), `Kazana AND Segoufin` (`2`: `1802.04613` bounded expansion + `1105.3583` self), `"constant delay" AND "linear preprocessing"` (`41`; top 2026 hits `2612.07381`, `2609.18875`, `2611.04519`, `2610.03982`, `2606.03947` — `2612.07381` scanned clean below).
- **`api.archives-ouvertes.fr/search/`** (`fl=halId_s,title_s,producedDateY_i`): `200` — `"1105.3583"` (`0`), `"CDlin"` (`2`: `hal-00916400` 2013 MSO trees, `hal-05842560` 2026 CQ self-joins), `Kazana Segoufin` (`4`: bounded expansion / MSO trees / self), `"constant-delay" "converse"` (`0`).
- **`api.figshare.com/v2/articles/search`:** `200` — `1105.3583` (`5` unrelated medical/literacy hits), `CDlin` (`0`), `Kazana Segoufin` (`0`), `constant delay linear preprocessing` (`0`).
- **GitHub (`api.github.com/search/`):** `200` — repos: `1105.3583` (`0`), `CDlin+enumeration` (`0`), `constant-delay+lin+converse` (`0`); issues: `1105.3583` (`0`), `CDlin+enumeration` (`1` unrelated `xiaoyxue/trd#126`), `Kazana+Segoufin` (`1`: `facebookresearch/atlas-lean/pull/40698`, checked via API: polyregular functions / Bojańczyk–Kiefer–Lhote 2019, unrelated).
- **arXiv API (closed Gate 2 `429`):** `200` — `id_list=1105.3583` still **`1105.3583v4`** (no `v5`); `"CDlin" AND enumeration` (`0`); `"Constant-Delay_lin"` (`0`); `"constant-delay" AND converse AND enumeration` (`1`: `2608.15927v1`, `PDFKit`-scanned clean below).

## 2. Citation Graphs & Closed Gate 2 Gaps
- **Semantic Scholar (closed Gate 2 `429`):** `DOI:10.2168/LMCS-7(2:20)2011` HTTP `200`, `citationCount=48`, **`48/48` citers fetched (`next=None`)** (full chronological list 2010–2026 inspected; top 2022–2026 OA citers downloaded & scanned below).
- **OpenAlex:** `W2151489984` HTTP `200` (`cited_by_count=60`); subsequent title search returned HTTP `429` (stopped immediately, not retried; disclosed below).
- **OpenCitations v2:** `10.2168/LMCS-7(2:20)2011` HTTP `200`, `28` citations / `28` distinct (unchanged from Gate 2; `6` blank metadata records disclosed).
- **CrossRef:** HTTP `429` (stopped immediately).

## 3. `PDFKit` Full-Text Scans (16 OA PDFs, 503 pages, 1,685,629 chars)
Regexes covering `cdlin`, `constant-delay_lin`, `total time`, `output-linear`, `converse`, `1105.3583`, `bounded degree`, `diagonaliz`, `time hierarchy`, `DTIME`, `not known whether`, `we conjecture`, `O(|x|+|d|+)`, `amortiz`:

| File / Source | Pages | Chars | Result |
|---|---:|---:|---|
| `strozecki_hdr_2309.17042.pdf` (*Enumeration Complexity* HDR 2021) | 96 | 234,675 | **Near miss (not a match):** `Prop. 5.2` (p. 39) separates CAT + *poly-preprocessing* from constant-delay + *poly-preprocessing* via $L \in \mathrm{DTIME}(2^n)\setminus\mathrm{DTIME}(o(2^n/n))$ (with literal typo `{0^i \| i <= |x|}` for total time $O(2^{|x|})$); never addresses `CDlin`, $O(|x|+|R(x)|)$, DG07 $\mathrm{RAM}^+$, or Kazana–Segoufin 2011. |
| `capelli_strozecki_1703.01928.pdf` (*On the Complexity of Enumeration*) | 18 | 60,409 | **Near miss:** `Prop. 10` (`IncPF != OutputPF` assuming `EXP != P`) and `Prop. 16` (`IncPF_a` hierarchy); both poly-preprocessing + exponential output, not `CDlin`. |
| `capelli_strozecki_2108.10208.pdf` (*From Amortized to Worst Case Delay*) | 35 | 134,536 | Clean (amortized vs worst-case delay tradeoffs). |
| `lohrey_schmid_2403.03067.pdf` (*TheoretiCS* 2026) | 64 | 179,851 | Clean (SLP-compressed forest MSO enumeration upper bound). |
| `arxiv_2506.19421.pdf` (Lohrey–Maneth–Schmid, *MFCS* 2025) | 39 | 139,388 | Clean (`time hierarchy` = $\Sigma_i^P$ polynomial hierarchy, unrelated). |
| `arxiv_2602.14748.pdf` (Amarilli–Dziadek–Segoufin, 2026) | 33 | 112,939 | Clean (dynamic regular-language infix enumeration). |
| `arxiv_2612.07381.pdf` (`DC` Dec. 2026 hit) | 34 | 103,666 | Clean (CQs with FDs and partition constraints). |
| `arxiv_2608.15927.pdf` (`arXiv` query hit) | 27 | 155,865 | Clean (unrelated hardware/LFNT maintenance paper). |
| `arxiv_2407.01127.pdf` (Amarilli–Capelli, 2024) | 15 | 82,060 | Clean (tractable circuits in DB theory). |
| `arxiv_2209.12301.pdf` (Muñoz–Riveros, *LMCS* 2025) | 32 | 104,795 | Clean (`0` hits). |
| `arxiv_2206.04988.pdf` (Carmeli–Segoufin, 2022) | 13 | 70,746 | Clean (CQ self-joins). |
| `arxiv_1802.04613.pdf` (Kazana–Segoufin, *LMCS* 2020) | 26 | 80,668 | Clean (states only the easy forward direction `CDlin => O(|D|+|q(D)|)`). |
| `arxiv_2010.08382.pdf` (Durand–Schweikardt–Segoufin, *PODS* 2014) | 23 | 72,808 | Clean (`0` hits). |
| `arxiv_2003.01075.pdf` (Berkholz–Schweikardt, *MFCS* 2019) | 17 | 56,589 | Clean (`0` hits). |
| `segoufin_stacs2014.pdf` (`LIPIcs.STACS.2014.13`, invited talk) | 15 | 48,917 | Clean (BMM-conditional ACQ equivalence + easy forward direction only). |
| `segoufin_vigny_icdt2017.pdf` (`LIPIcs.ICDT.2017.20`) | 16 | 47,717 | Clean (`0` hits). |

*(Note: harmless `CoreGraphics PDF has logged an error` emitted on `lohrey_schmid_2403.03067.pdf`; full text layer extracted at `179,851` chars.)*

## 4. Web Searches (8 `search_web` queries)
- Covered `"Constant-Delay"` converse/`O(|x|`/total time/`Kazana`/`Segoufin`, `"Kazana" "Segoufin" 2012..2026`, `CDlin`/`CDoLin` converse/time hierarchy/RAM enumeration, `Total_lin`/`TotLin`/`OutputLin` vs `CDlin`, `Strozecki`/`Capelli` RAM hierarchy/diagonalization, `Capelli–Strozecki 2108.10208`, `Strozecki` thesis/HDR, `Bagan 2009`, `Segoufin 2013`, `Durand 2020`, and `O(|D|+|q(D)|)` conjecture. **0 prior resolutions of Section 2.2's conjecture found.**

## 5. Disclosed Residuals
1. **Anubis bot-gate / HTTP `404` / API `429` (never bypassed):**
   - `hal.science` / `theses.hal.science` return Anubis PoW (`"Making sure you're not a bot!"`): `hal-00916400` (Kazana–Segoufin *TOCL* 2013), `hal-05842560` (Rouvroy–Carmeli–Carral–Segoufin *BDA* 2026), `tel-00424232` (Bagan 2009 PhD thesis), `tel-00919786` (Kazana 2013 PhD thesis), `hal-00907085` (Segoufin *ICDT* 2013), `hal-03639448` (Durand *PODS* 2020).
   - `openproceedings.org/.../ICDT13_p10.pdf` and `sigmod.org/.../05_principles_Segoufin.pdf` returned HTTP `404`.
   - `OpenAlex` title search / `filter=cites:W2151489984` (`cited_by_count=60`) and `CrossRef` returned HTTP `429` (stopped immediately; `S2 48/48` fully closed).
   - `DBLP` Anubis PoW & `ECCC` anti-bot (not bypassed).
2. **Other gaps:** `OCv2` `6/28` blank metadata records (incl. two dated `2026`); `LTS` `q=constant+delay+enumeration` `total=2185` tail (first page checked); older/off-topic `S2` citers not downloaded (e.g., `Adler–Fahey`, `Vigny 2020`, `Kara et al. 2019`, `Schweikardt–Segoufin–Vigny 2018`, `Heimberg 2018`, `Siebertz 2016`, `Bollig–Kuske 2011`, `Greco–Scarcello 2010`, `Sugaya et al. 2020`, `Ishihata et al. 2018`); **scope note**: §1 (p. 2) informal fixed-schema query version remains separate and open.
