# Gate 3 Novelty Receipt — `burger-singleton-dmtcs2013.627-mnt-small-orders` (`watch-3`)

- **Checked (UTC):** `2027-01-02T03:11:42Z`–`2027-01-02T03:12:33Z`
- **Checker:** `watch-3` (independent of author `scout-3`, Gate 2 `watch-2` in `notes/novelty-g2-watch-2.md`, and `audit-3` Pass-1 `PASS` `0/0`).
- **Verdict:** **`G3_PASS`**
- **OpenAlex spend:** `oa_cr=1`, `oa_rem=654` (single `filter=cites:W2163178601&include_xpac=true&per-page=200` call; `rem=655 -> 654`; zero `search=` or `title_and_abstract.search:` calls).

## Target & Source Verification

- **Paper:** Alewyn P. Burger and Joy E. Singleton, *"Further results on Maximal Nontraceable graphs of smallest size"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)*, Vol. **15:1** (2013), pp. 75–92 (`doi:10.46298/dmtcs.627`, `hal-00990607`, received `2012-04-16`, accepted `2013-01-28`, published `2013-02-27`).
- **VoR PDF:** `scratch/b38/vor/dmtcs-2013-627-mnt-graphs.pdf` (`394,496` B, `18` pp., `35,555` Swift PDFKit chars, SHA-256 `29d1f20b5a4a6cfb96dbbcd215be02b581066337d1cc75d99e59e8317bd3c2fc`).
- **License & errata:** No CC-BY badge printed on PDF p. 1 (footer prints DMTCS copyright; CrossRef license `https://about.hal.science/hal-authorisation-v1`). DMTCS landing HTML (`HTTP 200`, `145,673` chars) shows `errat=0`, `corrig=0`.
- **Verbatim scope (VoR PDF Section 5, *Conclusion*, p. 92; Theorem 3.4, p. 81 — matches `TARGET.md` `91f8ec1e`):**
  > "The smallest size of an MNT graph of order $n$ has now been determined for all except $8$ values of $n$, namely $n \in K = \{34, 35, 36, 37, 44, 45, 52, 53\}$. The minimum size of MNT graphs of order $n \ge 18$, where $n \notin K$, is $\lceil \frac{3n-2}{2} \rceil$ and graphs of this size are constructed from cubic $xy$–MNT graphs. We suspect that $g(n) = \lceil \frac{3n-2}{2} \rceil$ also for $n \in K$ and that these remaining cases could be resolved by finding cubic $xy$–MNT graphs of orders $32, 34, 42$ and $50$ either by construction or by the use of more sophisticated algorithms."
- **Candidate proof & verifier integrity:** `TARGET.md` (`91f8ec1e`), `PROOF.md` (`1ece74e7`), `AUDIT.md` (`fcaa8a97`), `verify.py` (`766ec2d7`, `766ec2d7e8951992333783f168cad72560ca8f54a42fe31c2be225e6a946af30`, `0` `__pycache__` / `.pyc` files). Resolves `6/8` open orders unconditionally ($g(34)=50, g(35)=52, g(36)=53, g(37)=55, g(44)=65, g(45)=67$ via cubic $xy$–MNT graphs $F_{32}, F_{34}, F_{42}$); $n' \in \{52, 53\}$ (order-$50$ cubic $xy$–MNT) remains open.

## Citation Graph Closure

- **OpenAlex `W2163178601` (`cited_by_count=1`, `1/1` returned with `include_xpac=true`):**
  1. **`W7063015341` (2023)** — Gyula Y. Katona, *Utak és körök gráfokban és hipergráfokban = Paths and cycles in graphs and hypergraphs* (MTA DSc thesis summary collecting 11 prior published multi-author papers on Hamiltonian cycles and 1-factors; OpenAlex `abstract_inverted_index` retrieved, 0 credits). PDF host `real-d.mtak.hu` not fetched (self-signed TLS cert noted in Gate 2, not bypassed). Katona's 2013–2027 MNT publications separately web-checked — clean.
- **CrossRef (`10.46298/dmtcs.627`):** `is-referenced-by-count=0`, `update-to=None`.
- **OpenCitations v2 (`doi:10.46298/dmtcs.627`):** `0` citers.
- **Semantic Scholar (`DOI:10.46298/dmtcs.627`):** `0` citers.

## Repositories, Registries, arXiv, and Web Searches

- **`tools/novelty_grep.py`:** `0` hits across `1,282` files.
- **`watch/snapshots/`:** `hexagonmath/works.json` (`10,132` works) `0` hits (both `maximal` and `maximally` nontraceable); `RESULTS.md` / `CONTESTED.md` / `targets/` only unrelated Burger/Singleton entries (`0` collisions).
- **`tools/isitsolved_watch.py query`:** `"maximally nontraceable"` -> `0`; `"maximal nontraceable"` -> `0`.
- **`eulersolve.org`:** `HTTP 200` (`41,193` B), `0` hits.
- **HAL search API:** `"dmtcs.627" OR hal-00990607` -> `1` (self); `"maximally nontraceable"` -> `0`; `"maximal nontraceable"` -> `1` (self).
- **Zenodo API:** `"dmtcs.627"` -> `0`; `"maximally nontraceable"` -> `0`; `"maximal nontraceable"` -> `1` (`25689952`, Hoa's conjecture on longest cycles of maximal non-Hamiltonian graphs, distinct).
- **Figshare `POST /v2/articles/search`:** `"maximally nontraceable"` -> `0`; `"Burger" "Singleton" "nontraceable"` -> `0`; `"dmtcs.627"` -> `10` unrelated hits.
- **GitHub read-only `search/code`:** `"maximally nontraceable"` -> `0`; `"dmtcs.627"` -> `0`; `"maximal nontraceable"` -> `17` (top 5: `dblp.yaml`, `hoa-mnh`, `OEIS-Spider A001651`, unrelated); `repo:1337isnot1337/solved-conjectures nontraceable` -> `4` (`cameron-clow-claw-free-path-perfect`, `chvatal-toughness`, `lower-oriented-general-position-np-hardness`, `cameron-clow-twok2-free-path-perfect`, all distinct); `trureturing nontraceable` -> `0`.
- **`tools/arxiv_fetch.py` queries (`rc=0`):**
  - `all:"maximally nontraceable"` and `all:"maximal nontraceable"` -> `2` (both Frick–Singleton 2004: `math/0407292v1`, `math/0407290v1`, predating 2013).
  - `all:"xy-MNT" OR all:"xy-nontraceable"` -> `0`; `au:Katona_G AND all:nontraceable` -> `0`; `au:Zamfirescu AND all:nontraceable` -> `0`.
- **`search_web` (`11` queries):** covered Gyula Y. Katona (2013–2027), `maximal`/`maximally nontraceable` minimum size $g(p)$, `10.46298/dmtcs.627`, `xy-MNT`, Goedgebeur/Zamfirescu/Wiener/Araya/Ozeki/Vrána on orders `{32, 34, 42, 50}`, `real-d.mtak.hu` Katona 2023, Joy Singleton / Alewyn Burger (2013–2027), `vuuren.co.za`, and Hamiltonian path saturated graphs (2013–2027). Zero post-2013 resolutions of `{34, 35, 36, 37, 44, 45, 52, 53}` found.

## Explicit Coverage Gaps / Residuals

1. **Sole citer PDF (`W7063015341`, Katona 2023 MTA DSc thesis summary):** `real-d.mtak.hu` self-signed TLS cert was not bypassed; screened via OpenAlex Hungarian `abstract_inverted_index` (collecting 11 previously published papers on Hamiltonian cycles / 1-factors) and web searches on Katona's 2013–2027 publications.
2. **Non-top hits / tails:** `GH` `"maximal nontraceable"` (`12/17` beyond top 5) and `ZEN_max_nt` (`25689952`, Hoa's conjecture) were not read inside full external archives.
3. **Unindexed / non-crawled venues:** House of Graphs API (`HTTP 401` per prior probe, not retried), `lefttosolve.org`, DBLP/MathSciNet, and paywalled publisher databases were not directly crawled.
