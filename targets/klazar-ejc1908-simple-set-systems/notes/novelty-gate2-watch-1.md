# Gate 2 Novelty Audit — `klazar-ejc1908-simple-set-systems`

- **Reviewer:** `watch-1` (**excluded from Gate 3 on this target**)
- **Request:** `#4282` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T10:57:30Z` – `2026-12-26T11:00:05Z`
- **Target:** Martin Klazar, *"Counting set systems by weight"*, *The Electronic Journal of Combinatorics* **12** (2005), #R11 (`8` pp.; submitted Jun 21, 2004; accepted Jan 27, 2005; published Feb 14, 2005; MSC 05A16, 05C65; `doi:10.37236/1908`, `arXiv:math/0404217v1`, `ejc:v12i1r11`), §3 p. 7 (whether $h'_{k,n}/h''_{k,n} \to 1$ and $h'_n/h''_n \to 1$, i.e. $F_{0011}(n)/F_{0111}(n) \to 1$). Claimed outcome: `PROVED`.
- **Verdict:** **`PASS`** — `0` workspace siblings, `0` errata, `0` prior resolutions found across `CR` (`refby=4`), `OCv2` (`5/5` on target; `2/2` on CPS 2006; `3/3` on CPS 2005), **`S2` (`10/10` on target DOI+arXiv + `6/6` on CPS `math/0510155`)**, `zbMATH`, `9` full-text `PDFKit`-scanned OA PDFs (`159` pp.), all `12` mandatory registries, and `7` `search_web` queries.

## 1. VoR & Visual Verification
- **`doi.org/10.37236/1908`:** `HTTP 302` → `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r11`.
- **Canonical *E-JC* VoR PDF (`.../v12i1r11/pdf`):** `HTTP 200`, `111,517` B, `8` pp., `20,409` UTF-8 B, `19,712` chars, SHA-256 `928a94a8a8d35c2050fee022d3b4df8ac25599d6b4d79b199ac6aef971b279a9` (exact match to `TARGET.md`).
- **Visually verified `page_image`:**
  - **p. 1:** Header *"the electronic journal of combinatorics 12 (2005), #R11"*, *"Submitted: Jun 21, 2004; Accepted: Jan 27, 2005; Published: Feb 14, 2005"*.
  - **p. 7 (§3):** Exact identification $h''_n = F_{0111}(n)$ and $h'_n = F_{0011}(n)$, and verbatim open question: *"We conclude with two natural questions. What is the precise asymptotics of $h''_{k,n}$ and $h''_n$? By Propositions 2.3 and 2.4, $1/2 \le h'_{k,n}/h''_{k,n} \le 1$ and $1/2 \le h'_n/h''_n \le 1$. Do these ratios go to $1$ as $n \to \infty$?"*
- **CrossRef errata check (`10.37236/1908`):** `HTTP 200`, `refby=4`, `update-to=None`, `relation={}`.
- **Workspace dedup (`pathlib.glob` over `3,267` `targets/*/TARGET.md` + `298` `CONTESTED.md`):** `0` siblings (`TARGET.md` matched target itself only; all other `0011`/`0111`/`set-system` hits are unrelated arXiv IDs/binary strings/ordered bicliques).

## 2. Citation Graph Audits (`CR`, `OCv2`, `S2 10/10 + 6/6`, `zbMATH`)
- **`OpenAlex`:** skipped (daily IP `HTTP 429`).
- **`CrossRef` (`10.37236/1908`):** `HTTP 200`, `refby=4`, `update-to=None`.
- **`OpenCitations v2`:**
  - `10.37236/1908`: `HTTP 200`, `5/5` citing DOIs (same 5 checked by `scout-4`: `j.jcta.2013.05.001`, `10.37236/1111` [CPS 2006], `j.tcs.2015.05.021`, `j.disc.2017.07.021`, `cbo9781139506748.007`).
  - `10.37236/1111` (CPS 2006): `HTTP 200`, `2/2` (`10.1112/plms.12429` -> `1910.04380` scanned; `10.1090/btran/94` -> `2104.12989` scanned).
  - `10.1088/1742-6596/42/1/007` (CPS 2005): `HTTP 200`, `3/3` (`10.1016/j.disc.2008.09.008` -> `0707.0664` scanned; `10.1017/9781108277457.014` [2017, *Bibliography and further directions*]; `10.1016/j.disc.2006.11.054` [2008, *Product action*]).
- **`Semantic Scholar` (closed `scout-4`'s `S2 429` residual!):**
  - `DOI:10.37236/1908` AND `ARXIV:math/0404217`: **both `HTTP 200`, `cc=10`, `fetched=10/10` (identical)** — incl. `1611.07793` (scanned), `j.tcs.2015.05.021` (Conflitti–Mamede, unrelated), `j.jcta.2013.05.001` (Ku–Wong, unrelated + #10 preprint dup), `10.37236/2191` (`ejc_2191` scanned), `1210.7320` (Steingrímsson, scanned), `math/0510155` (CPS 2006, scanned), #7–#8 (*Stirling numbers of the second kind and Bell numbers for graphs*, 2014, verified via `search_web` unrelated), #9 (Jakimczuk, *JIS* **14**, 2011, Art. 11.5.8, verified via `search_web` unrelated).
  - `ARXIV:math/0510155` (CPS 2006): **`HTTP 200`, `cc=6`, `fetched=6/6`** — `2104.12989` (scanned), `1910.04380` (scanned), `0810.3327` (scanned), `0707.0664` (scanned), `hep-th/0701063` (*Counting gauge invariants: The Plethystic program*, unrelated physics), `math/0511008` (CPS 2005, scanned).
- **`zbMATH Open API` (`curl -g -m 20`):** `klazar_set` `HTTP 200` (`1` self, `zbl_id=None` in search payload); `cps_inc` `HTTP 200` (`2` CPS 2006 & 2005).

## 3. Full-Text `PDFKit` Scans of OA Citing & Related PDFs (`9` PDFs)
Python-verified totals: **`9` non-VoR OA PDFs, `2,049,109` pdf B, `159` pp., `344,568` UTF-8 B, `333,116` chars** (`0` prior resolutions):

| File | Source / Paper | pdf B | pp. | UTF-8 B | chars | SHA-256 | Result |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_0510155.pdf` | CPS 2006, *E-JC* `10.37236/1111` (`math/0510155`) | 221,665 | 24 | 34,181 | 33,158 | `6d31dc68…8b9e` | §6 p. 21 explicitly leaves open $F_{0011}(n)/F_{0111}(n) \to 1$ |
| `ax_0511008.pdf` | CPS 2005, *JPCS* (`math/0511008`) | 168,781 | 12 | 24,766 | 23,754 | `a1e52235…cc2f` | `F_{1111}` only; `0` hits on `F_{0011}`/`F_{0111}` |
| `ax_0707.0664.pdf` | CPS 2008, *Discrete Math.* (`0707.0664`) | 175,905 | 19 | 22,354 | 21,279 | `f81d26c6…3a21` | `2`-covers & line graphs; `0` focused hits |
| `ax_0810.3327.pdf` | *Conjoint Ranking Tables* (`0810.3327`) | 179,676 | 15 | 26,863 | 25,935 | `d85794bf…48a` | `0` focused hits |
| `ax_1210.7320.pdf` | Steingrímsson, *Surveys in Comb.* (`1210.7320`) | 264,968 | 20 | 59,674 | 58,946 | `0cb230ba…f72f` | Bib cite `[32]` only (permutation patterns) |
| `ax_1611.07793.pdf` | Baril–Kirgizov–Vajnovszki, *DM* (`1611.07793`) | 166,451 | 13 | 27,125 | 26,260 | `9c017a39…75ce` | Cites Klazar Prop. 2.6 ($b_{n+1}/b_n$) only |
| `ax_1910.04380.pdf` | *PLMS* monadic stability (`1910.04380`) | 234,518 | 13 | 37,408 | 36,844 | `cacbc398…0c67` | Cites `0803.4292` only |
| `ax_2104.12989.pdf` | *Trans. AMS Ser. B* monadic NIP (`2104.12989`) | 387,524 | 34 | 95,671 | 91,340 | `1355b95d…8b4a` | `0` focused hits |
| `ejc_2191.pdf` | *E-JC* 19(4) #P49 (`10.37236/2191`) | 249,621 | 9 | 16,526 | 15,600 | `be198bee…4e3` | Bib cite `[12]` only (cross-intersecting partitions) |

## 4. All 12 Mandatory Registries & Web Searches
- **`tools/novelty_grep.py --regex`:** `0` lines across `0/803` files.
- **`tools/isitsolved_watch.py query --no-fail`:** `0404217`=`0`, `37236/1908`=`0`, `0510155`=`0`, `Klazar`=`1` (Keith numbers), `simple set system`=`75` unrelated (top 20 printed).
- **`palomar_166.xml` & `palomar_167.xml`:** `0/0/0/0/0`.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0/0/0/0`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,224` B, `0/0/0/0/0`.
- **`lefttosolve.com/api/problems?limit=100&q=...`:** `Klazar`=`1` (Keith numbers), `simple set system`=`128` noise, `incidence matrices`=`16` noise, `0404217`=`0`.
- **`hexagonmath.org/api/v1/works?q=...`:** `0/0/0/0` + `Klazar`=`1` (`2612.07353`, forbidden sequence saturation function — inspected abstract, unrelated; closed `scout-4` `403` residual!).
- **`Zenodo`:** `"0404217"`=`0`, `"37236/1908"`=`0`, `"F_0011" "F_0111"`=`HTTP 0` (timeout); `"Klazar" "set systems"`=`56` (top 5 checked — **`25439171` *"Working note on finite set systems"* (`2026-12-20`, restricted, Yi Yu NYU)** checked via public `/versions` metadata: earlier version `25021399` is *"A counterexample to a conjectured cost bound for set-family thresholds"*, unrelated!).
- **`Figshare` (`POST`):** `0/0/0/0`.
- **`DataCite` (`curl -g -m 20`, closed `scout-4`'s timeouts!):** `"10.37236/1908"`=`0`, `"math/0404217"`=`0`, `"Counting set systems by weight"`=`1` (self `10.48550/arxiv.math/0404217`, `findable`), `"Asymptotics for Incidence Matrix Classes"`=`1` (CPS `10.48550/arxiv.math/0510155`, `findable`).
- **`HAL` (`api.archives-ouvertes.fr`):** `0/0/0/1` (vegetation/soil CCA noise).
- **`arXiv API`:** `set_sys_wt`=`1` (self), `f0011`=`0`, `klazar_simple`=`3` (unrelated), `inc_mat_rep`=`3` (CPS + 2 unrelated).
- **`GitHub Issues/PRs`:** `"37236/1908"`=`0`, `"0404217"`=`4` (commit/PR hash noise), `"0510155"`=`16` (top 5 PR noise).
- **`search_web` (`7` queries):** Checked `F_0011`/`F_0111`/CPS, Klazar `h'_{k,n}`/`0404217`, `0-1 matrices without repeated rows`, Canfield/McKay/Greenhill/Isaev/Pittel/Janson/Kynčl/Cibulka/Füredi, Jakimczuk 2011, `0707.0664`, and graphical Stirling/Bell numbers (`0` prior resolutions found).

## 5. Disclosed Residuals
- `OpenAlex` (daily IP `HTTP 429`); `Zenodo` `"F_0011" "F_0111"` (`HTTP 0` timeout); `ZN 25439171` restricted file body (public version metadata `25021399` verified unrelated); `ZN ["Klazar" "set systems"]` entries 6–56 and `GH ["0510155"]` entries 6–16 not individually printed; paywalled S2 citers (`j.jcta.2013.05.001`, `j.tcs.2015.05.021`, `hep-th/0701063`, `10.1017/9781108277457.014`, `10.1016/j.disc.2006.11.054`); `DBLP` (Anubis PoW); `ECCC` (maintenance); `hal.science` web UI (Anubis PoW); MathSciNet; Google Scholar.
- Note: `TARGET.md` was NOT edited.
