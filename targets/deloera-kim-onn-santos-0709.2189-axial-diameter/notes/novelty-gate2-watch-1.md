# Gate 2 Novelty Audit (`watch-1`) — `deloera-kim-onn-santos-0709.2189-axial-diameter`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint collision found)
- **Timestamp:** `2026-12-20T11:26Z`
- **Target:** Jesús A. De Loera, Edward D. Kim, Shmuel Onn, and Francisco Santos, *"Graphs of Transportation Polytopes"*, `arXiv:0709.2189v1` (2007-09-14) / `v2` (2009-04-01; *J. Combin. Theory Ser. A* **116**(8):1306–1325, Nov 2009, `doi:10.1016/j.jcta.2009.03.010`), §2 shared-counter **`Conjecture 2.9`** (`graphs3waytransport.28march2009.tex`, L798–803), **19.3 yrs v1 / 17.7 yrs v2**.

## 1. Verbatim Primary Source & Local Dedup
- **`0709.2189v2.src` (`graphs3waytransport.28march2009.tex`):** Verified verbatim lines `122–131` (axial 3-way transportation polytope), `174–177` (non-degenerate definition), and `798–803` (`Conjecture 2.9`: $\mathrm{diam}(G(P)) = f - d$ for non-degenerate $l \times m \times n$ axial, $l,m,n\ge 3$).
- **Dedup & snapshots:** `ls targets/` shows only `deloera-2610.42038-conj1` (unrelated) and this folder; `RESULTS.md` and `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` → `0` hits; `tools/novelty_grep.py` → `8` unrelated `"Conjecture 2.9"` lines (Ulfarsson `2603.16004`, AFKK `2208.06858`, Niu–Lei–Tian).
- **`tools/isitsolved_watch.py query`:** `"0709.2189"` → `{}`; `"axial transportation"` → `2` unrelated reports; `"transportation polytope"` → `2` unrelated (Alexandersson, Erdős #677).

## 2. Live arXiv Checks
- `tools/arxiv_fetch.py abs 0709.2189 --no-cache` → `v2` (2009-04-01) remains latest; `abs 1307.0124 --no-cache` → `v1` (2013-06-29) remains latest.
- Direct URL-encoded `export.arxiv.org/api/query`:
  - `all:"axial transportation" AND all:polytope` → `1` (`1006.2416v1`).
  - `all:"3-way" AND all:"transportation polytope" AND all:diameter` → `2` (`0709.2189v2`, `1006.2416v1`).
  - `all:"transportation polytope" AND all:"f - d"` → `0`.
  - `all:"0709.2189"` → `0`.
  - `au:De_Loera AND all:axial AND all:diameter` → `1` (`0709.2189v2`).
  - `all:"axial transportation"` → `16` (top 10 all fluid/plasma/physics transport).

## 3. Citation Graph & `#1245` Direct `.src` Reads
- **`OpenCitations v2` (`10.1016/j.jcta.2009.03.010`):** `31/31` citers. **Closed all `4` no-DOI entries from Gate 1:** `arxiv:1711.05667` (Dadush–Huiberts smoothed simplex), `arxiv:2503.15425` (log-concave operator, abstract fetched & read), `arxiv:1307.0124v1` (De Loera–Kim survey, `.src` read below), `arxiv:0912.4235v1` (Kim–Santos companion, `.src` read below).
- **`Semantic Scholar` (`DOI:10.1016/j.jcta.2009.03.010`):** **`HTTP 200`, `cc=55 returned=55`** (vs. `OC=31`; `OA W1989756312 cited_by_count=57, is_retracted=False`).
- **Key `#1245` `.src` reads (confirming Conjecture 2.9 remained open & restated after Hirsch disproof!):**
  - **`1006.2416.src` (Edward D. Kim, UC Davis PhD thesis, June 2010 — *after* Santos's May 2010 Hirsch disproof):** `Dissertation-KimEdward-ScreenReformat.tex` **L2762–2764 literally restates Conjecture 2.9 verbatim** (*"then the diameter of its graph $G(P)$ is equal to $n - d$, where $d = pqs - p - q - s + 2$ is the dimension and $n \le pqs$ is the number of facets of $P$"*). Section `\ref{section:axialdiam}` (L3296+) gives the quadratic bound only; zero disproof.
  - **`1307.0124.src` (De Loera & Kim, June 2013, *Combinatorics and Geometry of Transportation Polytopes: An Update*, 2,495 lines):** L1315–1460 covers $3$-way axial transportation polytopes, quadratic upper bound, and Linear Hirsch open problem; zero disproof of Conjecture 2.9.
  - **`0912.4235.src` (Kim–Santos companion), `1103.3362.src` (Kim 2011), `1603.00325.src` (Borgwardt–De Loera–Finhold), `1411.1701.src` (Borgwardt–De Loera–Finhold–Miller):** zero mention of disproving Conjecture 2.9 or axial `diam < f - d`.
- **Recent / key citing abstracts checked:** `2603.08767` (mass-action networks), `2212.12655` (Birkhoff graph cliques), `2208.12957` (`10.1093/imrn/rnae059`, triangulations of prisms), `2205.09168` (`10.1007/s00454-024-00671-9`, flow polytopes), `2108.13167` (parallel servers), `1904.05406` (`10.1137/20m1330658`, clustering transformations), `1402.4715` (integer-point asymptotics), `10.1137/18m1197205` (Dadush–Huiberts), `10.1007/s11750-013-0291-y` & `0292-x` (*TOP* comments on Santos 2013), `10.1134/s0005117913010086` (Afraimovich 2-nested).

## 4. `#1194` GitHub Issues / Repos & Archives
- **`api.github.com/search/issues`:**
  - Global: `"0709.2189"` (`0`), `"jcta.2009.03.010"` (`0`), `"axial transportation polytope"` (`0`), `"De Loera" "axial" "diameter"` (`0`), `"transportation polytope" "0709.2189"` (`0`), `"transportation polytope" "f - d"` (`8` unrelated tokenized hits, all 8 inspected), `"transportation polytope" "f - d" OR "diameter"` (`49`, top 10 unrelated).
  - `repo:the-omega-institute/trureturing`: `"transportation polytope"` (`3` unrelated: Gudder IC pairs, Mazurek–Horodecki); broad `"transportation polytope" OR "0709.2189" OR "axial"` (`212`, top 10 unrelated).
  - `repo:facebookresearch/atlas-lean`: `"transportation polytope"` (`0`); broad OR query (`117`, top 10 unrelated).
- **`api.github.com/search/repositories`:** `"0709.2189"` (`0`), `"axial transportation polytope"` (`0`), `"transportation polytope" diameter` (`0`).
- **Figshare (`POST`):** `0709.2189` (`5` unrelated), `axial transportation polytope` (`0`), `Graphs of Transportation Polytopes` (`0`).
- **HexagonMath:** `0709.2189` (`0`), `axial transportation` (`0`), `transportation polytope diameter` (`0`).
- **Zenodo (quoted, `size=10`):** `"0709.2189"` (`0`), `"jcta.2009.03.010"` (`0`), `"axial transportation polytope"` (`0`), `"transportation polytope" "diameter"` (`72550` medical diameter noise, top 5 unrelated).
- **Web searches (`search_web`):** 6 queries covering axial diameter vs `f - d`, `Graphs of Transportation Polytopes`, `1307.0124`, `10.1017/9781009257794`, Borgwardt 2015 habilitation, Shmuel Onn `technion.ac.il`, and witness numbers (`3241`, `4699`, `2976`, `b_2 + c_2`) → `0` disproofs.

## 5. Disclosed Residuals (for Gate 3)
- `Crossref` returned `HTTP 429` throughout this Gate 2 call (so CrossRef JATS abstracts could not be re-fetched here; Gate 1 checked 27 DOI-bearing citers via CrossRef JATS, and we read `arXiv` `.src`/abstracts directly plus `S2 55/55`).
- `OpenAlex filter=cites:` `HTTP 429` (`W1989756312 cited_by_count=57` vs. `S2 55/55` — **2-citation gap**); `S2 ARXIV:0709.2189` & `ARXIV:1307.0124` `429` (covered via `S2 DOI:10.1016/j.jcta.2009.03.010` `55/55` and direct `1307.0124.src`).
- Paywalled VoR PDF `10.1016/j.jcta.2009.03.010` (note Kim's June 2010 thesis `1006.2416` still restates Conjecture 2.9 verbatim 7 months *after* *JCTA* Nov 2009 publication!), `2024` book `10.1017/9781009257794`, Borgwardt 2015 Habilitation PDF (`CorpusId:60417112`), `10.1016/j.disc.2019.111804`, Russian multi-index LP articles (`10.1134/s106423071004009x`, `s0005117911080066`, `s0005117912010092`), `12` undated thesis/newsletter stubs in `S2 55/55`, and items 11–16 of `all:"axial transportation"`.
