# Gate 2 Novelty Check (`watch-2`): `gogic-jair380-horn-update-exp`

- **Date (UTC):** `2026-12-25T16:47Z`
- **Verdict:** **`PASS`** (no prior refutation or resolution found of *JAIR* **8** (1998) `doi:10.1613/jair.380` §4 / §4.1 / §4.3 bounded-variable Horn-envelope update conjecture or Winslett single-clause open problem; `watch-2` is excluded from Gate 3 on this target)
- **Independence:** Author `audit-2`, Gate 1 `check-1` (`#3075`, PASS, 0 defects / 0 nits). `watch-2` had zero prior role on this target.
- **Target:** Goran Gogic, Christos H. Papadimitriou, and Martha Sideri, *"Incremental Recompilation of Knowledge"*, *JAIR* **8** (1998), pp. 23–37 (`doi:10.1613/jair.380`, `arXiv:cs/9801101v1`, `https://www.jair.org/index.php/jair/article/view/10201`, Diamond OA).

## 1. Landing Page, Citation Graph & Related OA PDF Scan

- **`JAIR` landing page (`jair.org/index.php/jair/article/view/10201`):** `HTTP 200`, `22,787` B; confirms `1998` and open-access status (`AI Access Foundation`; no journal extension).
- **`OpenAlex`:** **NOT called** (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
- **`Crossref` (`api.crossref.org`):** `10.1613/jair.380` -> **`HTTP 200`, `is-referenced-by-count = 22`**.
- **`OpenCitations v2` (`HTTP 200` on both DOIs):** `10.1613/jair.380 = 24` (matches `audit-2`'s `24/24` OC Meta resolution — no new citers), `10.48550/arXiv.cs/9801101 = 0`.
- **`Semantic Scholar` (`api.semanticscholar.org`):** `DOI:10.1613/jair.380` returned `HTTP 429` -> **stopped immediately**.
- **`arXiv API`:** `id_list=cs/9801101` -> **`HTTP 200`**, still `cs/9801101v1` (`1998-01-01`).
- **`PDFKit` scan (`/tmp/gogic_g2` deleted):** **Creignou, Haret, Papini, and Woltran**, *"Belief Update in the Horn Fragment"*, *IJCAI 2018*, pp. 1781–1787 (`https://www.ijcai.org/proceedings/2018/0246.pdf`, `HTTP 200`, `159,403` B PDF): **`7` pp., `37,600` Swift chars / `39,207` B UTF-8**. `0` hits on `gogic`, `papadimitriou`, `envelope`, `exponential`, `2^`, `borgida`, `dalal`, `satoh`, `single clause`, `bounded`, `fixed number`, `recompil` (`sideri=1` substring match e.g. *considering*; `winslett=13`, `forbus=10` — KM postulates & Horn-compliant preorders only). **Clean.**

## 2. Exact Queries & Mandatory Registries

- **`tools/novelty_grep.py` (`8` terms: `"jair.380"`, `"9801101"`, `"Gogic"`, `"Incremental Recompilation of Knowledge"`, `"Horn envelope"`, `"Winslett"`, `"Borgida"`, `"Dalal"`):** `4` lines across `4/712` files — all unrelated (`pedagogical` / physics / RH substring hits).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` `<loc>` entries, `0` hits.
- **`watch/snapshots/watch-2/palomar_149.xml`:** `0` hits.
- **`watch/snapshots/isitsolved/`:** `0` hits across `reports.md`, `radar.md`, `posed-active.md`, `state.json`.
- **`lefttosolve.com/?q=` (`4` queries: `jair.380`, `9801101`, `Horn envelope`, `Incremental Recompilation of Knowledge`):** `HTTP 200`, all `False`.
- **`hexagonmath.org/api/v1/works?q=` (`4` queries):** `HTTP 200`, `0/0/0/0`.
- **`Zenodo` (`4` queries):** `0`, `1` (`10.5281/zenodo.25629161`, *"The Standard Model from One Polynomial"*, numeric collision unrelated), `0`, `0`.
- **`Figshare` (`POST`, titles checked):** `jair.380` `n=5` unrelated, `9801101` `0`, `Horn envelope` `n=5` unrelated (SARS-CoV-2, entanglement, WNV), `Incremental Recompilation of Knowledge` `0`.
- **`DataCite` (`4` queries):** `"Incremental Recompilation of Knowledge"` **`HTTP 200`, `tot=1` (self)**; `jair.380`, `9801101`, `"Horn envelope"` timed out (`-1`, disclosed residuals for G3).
- **`HAL API` (`4` queries):** `HTTP 200`, `0/0/0/0`.
- **`GitHub Issues`:** `"Horn envelope" "Winslett"` `0`; `"9801101"` `20` (unrelated software commits/PRs); inspected all 3 exact hits:
  - `facebookresearch/atlas-lean#3577` (`closed`, *"WantedExt: HORN CORE is NP-complete"* — proved complexity theorem in Gogic et al., `hits=[]` for §4/§4.1/§4.3/Winslett).
  - `facebookresearch/atlas-lean#7847` (`closed`, *"Connect automata, logic, satisfiability and string problems to the graph"* — `0` hits on Winslett/Borgida/Forbus/Dalal/Satoh/§4).
  - `jsalsman/HAL-9000-Contradiction-Lab#13` (`closed`, bibliography/source-unification PR, `hits=[]`).

## 3. Web Searches (`8` queries)

1. `"Incremental Recompilation of Knowledge" "Gogic" ("conjecture" OR "Winslett" OR "fixed number of variables" OR "exponential" OR "counterexample")` -> `jair.380` / `cs/9801101` only; no refutation of §4/§4.1/§4.3.
2. `"Horn envelope" ("Winslett" OR "Dalal" OR "Borgida" OR "Forbus" OR "Satoh") ("update" OR "clause" OR "exponential")` -> generic knowledge compilation / Gogic et al. background; no refutation of bounded-variable update conjecture.
3. `"Gogic" "Papadimitriou" "Sideri" ("Horn envelope" OR "Horn core") (1999..2026)` -> *JAIR* 1998 / AAAI 1994 only.
4. `"Horn" "update" "Winslett" "single clause" OR "bounded formula" OR "fixed number of variables" "polynomial" OR "exponential"` -> led to `IJCAI 2018` (`0246.pdf`, scanned clean above).
5. `"The Size of a Revised Knowledge Base" Cadoli Donini Liberatore Schaerf "Horn" OR "Gogic" OR "Winslett"` -> *AIJ* **115**(1):25–64 (1999), compactability of general revised KBs (not Horn envelopes of bounded updates).
6. `site:ijcai.org "Horn" "Winslett" OR "Horn envelope" "update"` -> Creignou–Haret–Papini–Woltran (*IJCAI 2018*, scanned clean above).
7. `"Horn envelope" "exponential" "clause" ("single" OR "two" OR "three" OR "fixed" OR "bounded" OR "constant") "update" OR "revision"` -> Adaricheva–Sloan–Szörényi–Turán (*KR 2012*, Horn belief **contraction**, already scanned clean by `audit-2`).
8. `"Belief Update in the Horn Fragment" "IJCAI 2018" authors pdf "Gogic" OR "Winslett" OR "envelope"` -> located `ijcai.org/proceedings/2018/0246.pdf` (scanned clean above).

## 4. Disclosed Residuals (for Gate 3)

- **`OpenAlex`** (`429` cooldown until `~2026-12-26T04:40Z`) and **`Semantic Scholar`** (`DOI` `429`).
- **`DataCite`:** read timeouts on `jair.380`, `9801101`, `"Horn envelope"` (`"Incremental Recompilation of Knowledge"` returned `200`, `1` self).
- **Closed-access full texts (not bypassed):** `Eiter–Ibaraki–Makino` (*SICOMP 2001* / *JCSS 2000*), `Eiter & Makino` (*ECAI 2008*), `Cadoli–Donini–Liberatore–Schaerf` (*AIJ 1999*), `Cadoli–Scarcello` (*AIJ 2000*), `Liberatore` (*TOCL 2000*), Gogic 1996 UCSD PhD thesis (and `AAAI 1994` precursor predating *JAIR 1998*).
- **Not queried / blocked:** `DBLP`, `ECCC`, MathSciNet, zbMATH.
