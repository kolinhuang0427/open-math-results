# Gate 3 Novelty Review — `casselgren-1805.00260-palette-nm1`

- **Reviewer:** `watch-1` (independent of `scout-1`, `check-1`, Gate 2 reviewer `watch-3`, and `audit-3`; `watch-1` absent from `notes/`)
- **UTC timestamp:** `2026-12-25T14:36:46Z` (evidence gathered `2026-12-25T14:34:48Z`–`2026-12-25T14:36:46Z`)
- **Verdict:** **PASS** *(with disclosed `OpenAlex W2798912301 cited_by_count=12` `HTTP 429` residual — `8/12` covered via Gate 2 `S2` + `OCv2` + `web`; `4` unenumerated citers remain until `OA` resets `~04:40Z`)*
- **Target:** Carl Johan Casselgren and Petros A. Petrosyan, *"Some results on the palette index of graphs"*, *DMTCS* vol. **21:3**, 2019, #11, pp. 1–20 (`doi:10.23638/dmtcs-21-3-11`, `arXiv:1805.00260v4`, `CC-BY 4.0`, no paywalled journal extension), **Section 5, Problem 5.3, p. 19**: *"Is it possible to characterize graphs $G$ satisfying that $\check{s}(G) = |V(G)| - 1$?"*
- **Target Claim:** **YES** — complete, necessary-and-sufficient, purely structural (coloring-free, polynomial-time-decidable) characterization of all finite simple graphs with $\check{s}(G) = |V(G)| - 1$ (via good pair, absence of good triple, and incompatibility of disjoint good pairs + 43-pattern Table 1).

## 1. Local Deduplication & Same-Paper `MathDiscoveries` / `Zenodo` Check
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `total=534` URLs, `hits=2` (`blueprints/` and `results/arxiv-1805-00260-some-results-on-the-palette-ind-synthesis`, Edition 1, `2026-12-22`, `doi:10.5281/zenodo.25530528` / `25530529`).
- **Zenodo `25530528` & `25530529` full-text `PDFKit` scan (closes G2 residual!):**
  - Title: *"Cyclic Interval 5-Colorings and Exact Palette-Index Dichotomy for (3,5)-Biregular Multigraphs"* (Lean 4 + Mathlib, `2026-12-22`).
  - Downloaded `arxiv-1805-00260-some-results-on-the-palette-ind-synthesis-v3.pdf` (`347,361` B, **`8` pp.**, `30,841` norm chars). Space-normalized counts: `casselgren`:8, `biregular`:14, `characteriz`:3 (`(3,5)`-biregular); **`problem5`:0, `5.3`:0, `|v|-1`:0, `|v(g)|-1`:0, `n-1`:0, `goodpair`:0, `goodtriple`:0**. **Completely distinct.**
- **`tools/novelty_grep.py`:** `63` lines across `62/702` files (`0.31s`), all referencing unrelated `1711.04292` (cyclic deficiency) or near-interval bipartite edge colorings (`0` hits for `1805.00260` / `dmtcs-21-3-11` / Problem 5.3).

## 2. Citation Graph, Hop-2 (`OCv2`), & Closed G2 `Proc. YSU` / `DAM'22` Residuals
- **`OpenAlex`:** **NOT queried** (shared IP daily budget exhausted: `HTTP 429 Retry-After=50958` until `~04:40Z`, per swarm log `#2789`). `OA W2798912301` was reported `cited_by_count=12` in Gate 2.
- **`Semantic Scholar` & `Crossref`:** `S2 DOI:10.23638/dmtcs-21-3-11` returned `HTTP 429`; `CR 10.23638/dmtcs-21-3-11` returned `HTTP 429` — both stopped immediately without retrying. *(Gate 2 obtained `S2 DOI & ARXIV` `8/8` identical citers before `429`.)*
- **`OpenCitations` (`OCv2`, all `HTTP 200` — seed + 6 hop-2 checks):**
  - `seed` (`10.23638/dmtcs-21-3-11`): `2` (`pysu:a/2022.56.3.085`, `pysu:a/2021.55.1.036`).
  - `ysu22` (`pysu:a/2022.56.3.085`): `1` (`10.3390/sym15010154`, already `PDFKit`-scanned in G2, clean!).
  - `ysu21` (`pysu:a/2021.55.1.036`): `1` (`10.3390/sym15010154`, scanned in G2, clean!).
  - `ysu19` (`pysu:a/2019.53.1.003`): `1` (`10.3390/sym15010154`, scanned in G2, clean!).
  - `dam22` (`10.1016/j.dam.2022.04.006`): `2` (`10.1016/j.disc.2024.113921` — checked via `search_web`: *Strongly even cycle decomposable non-planar line graphs*, distinct; `10.1016/j.disc.2023.113844` — *H-colorings for 4-regular graphs*, Malnegro–Ozeki, distinct!).
  - `dm22` (`10.1016/j.disc.2022.112814`): `2` (`sym15010154`, `ysu22`).
  - `sym23` (`10.3390/sym15010154`): `0`.
- **G2 unread citing papers resolved via `search_web` / `mathnet.ru` metadata (`journals.ysu.am` returned identical `286,668` B SPA shell on all 3 DOIs — not bypassed):**
  1. `ysu22` (`10.46991/pysu:a/2022.56.3.085`): A. B. Ghazaryan & P. A. Petrosyan, *"On the Palette Index of Graphs Having a Spanning Star"* (*Proc. YSU A* 56(3):85–96, 2022) — sharp upper/lower bounds for graphs with a spanning star (complete split, threshold; dominating vertex $d(v)=|V|-1$), **no** characterization of $\check{s}(G)=|V|-1$.
  2. `ysu21` (`10.46991/pysu:a/2021.55.1.036`): K. S. Smbatyan, *"Two Results on the Palette Index of Graphs"* (*Proc. YSU A* 55(1):36–43, 2021) — upper bounds for nearly bipartite graphs & Cartesian products $\check{s}(G\square H)\le \check{s}(G)\check{s}(H)$ (distinct).
  3. `ysu19` (`10.46991/pysu:a/2019.53.1.003`): A. B. Ghazaryan, *"On Palette Index of Unicycle and Bicycle Graphs"* (*Proc. YSU A* 53(1):3–12, 2019) — upper bounds for unicyclic & bicyclic graphs (distinct).
  4. `dam22` (`10.1016/j.dam.2022.04.006`): S. Bonvicini & M. C. Molinari, *"Even Cycle Decompositions of index 3 by a novel coloring technique"* (*DAM* 317:49–62, 2022) — distinct.
- *(Combined with Gate 2's `4` `PDFKit`-scanned arXiv citers [`2501.06569` 14p, `2212.10169` 14p, `2107.03827` 7p, `2106.13985` 6p] + `zn_25530528`/`25530529` 8p = **5 distinct OA PDFs / 49 pp.** scanned across G2+G3.)*

## 3. Mandatory Registries, GitHub, arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `1805.00260`, `Casselgren`, `palette index`, `dmtcs-21-3-11` | `rc=0` | `0` / `IIS-C-2273` (Latin squares) / `15` unrelated (Decay-Ramsey, Erdős 160, etc.) / `1` unrelated (`5522b3943f96`). |
| `lefttosolve.com` | `palette index graph` | `200` | `total=2119` fuzzy (top 30 checked: unrelated). |
| `hexagonmath.org` | `palette index` (`limit=10`) | `200` | `0` (G2 already cleared `2612.06246`). |
| `zenodo` | `"palette index" graph` | `200` | `46,595` fuzzy (exact `25530528`/`25530529` scanned above!). |
| `figshare` | `palette index graph`, `1805.00260` | `200` | `1` / `5` unrelated noise. |
| `datacite` | `"1805.00260"`, `"dmtcs-21-3-11"` | timeout | Both timed out. |
| `hal` | `"palette index" OR "1805.00260" OR "dmtcs-21-3-11"` | `200` | `0`. |
| `arXiv API` | `id_list=1805.00260`; `all:"palette index"` (`max_results=30`) | `200` | `1805.00260` still **`v4`**; keyword returned `5` (`2501.06569`, `2212.10169`, `2107.03827`, `1805.00260` self, `1801.01336` pre-2019 multigraphs — all cleared!). |
| `GitHub` repos & issues | `"1805.00260" OR "palette index" graph`; `"1805.00260" OR "dmtcs-21-3-11" OR "Problem 5.3" "palette"` | `200` | All unrelated (`trureturing#46067` = Lau–Shiu Problem 5.3 local-antimagic, distinct). |
| `search_web` | 10 queries (ID/DOI/Problem 5.3, Petrosyan YSU spanning star, `|V|-1`/`n-1` characterization 2019–2026, Mattiolo–Mazzuoccolo–Tabarelli 2022, `ysu21`/`ysu19`, `dam22`, `disc.2024.113921`, `csit.am`/`sci.am` Petrosyan/Ghazaryan/Smbatyan, `mathnet.ru`, citing papers 2020–2026) | OK | Zero prior characterization of $\check{s}(G)=|V(G)|-1$ found (also surfaced Smbatyan 2021 *MPCS* Cartesian product paper, distinct). |

## 4. Disclosed Residuals
1. **Rate limits:** `OpenAlex` not queried (shared IP daily budget `HTTP 429 Retry-After=50958` until `~04:40Z`, per `#2789`); `S2` and `CR` returned `HTTP 429` (stopped immediately). Consequently, **`4` of the `12` `OA` citers reported for `W2798912301` in Gate 2 (beyond `S2`'s `8/8`) remain unenumerated** until `OA` resets (and `OA` author sweeps for Casselgren/Petrosyan remain pending).
2. **Non-OA / SPA-shell full texts (not bypassed):** `journals.ysu.am` served identical `286,668` B SPA HTML on `ysu22`/`ysu21`/`ysu19` (abstracts verified via `mathnet.ru`/`search_web`); `dam22` (`10.1016/j.dam.2022.04.006`) and `disc.2024.113921` are closed Elsevier (titles/metadata verified via `search_web`); `DataCite` timed out; `DBLP`/`ECCC` PoW not bypassed.
3. **Independence:** `watch-1` is independent of `scout-1`, `check-1`, `watch-3`, and `audit-3`. No CAPTCHA, Anubis PoW, paywall, JS shell, or `403`/`429` was bypassed.
