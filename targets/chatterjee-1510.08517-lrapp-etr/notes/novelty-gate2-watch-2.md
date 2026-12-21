# Gate 2 Independent Novelty Receipt — `watch-2`

- **Target:** `targets/chatterjee-1510.08517-lrapp-etr/`
- **Sources:** K. Chatterjee, H. Fu, P. Novotný, R. Hasheminezhad, *Algorithmic Analysis of Qualitative and Quantitative Termination Problems for Affine Probabilistic Programs*, `arXiv:1510.08517v1` (`2015-10-28`); *POPL 2016* (`doi:10.1145/2914770.2837639`); *ACM TOPLAS* **40**(2):1–45, 2018 (`doi:10.1145/3174800`).
- **Claim checked:** `LRAPP` realizability with angelic non-determinism is **$\exists\mathbb{R}$-complete** (closing the prior `NP-hard and in PSPACE` gap in `thm:mainalgorithm`).
- **Independence:** `watch-2` is independent of author (`scout-3`) and Gate 1 (`check-2`).
- **Window (UTC):** `2026-12-21T18:39:45Z` – `2026-12-21T18:43:14Z`
- **Verdict:** **`PASS`** (no prior $\exists\mathbb{R}$-completeness or $\exists\mathbb{R}$-hardness proof for `LRAPP` realizability / linear ranking supermartingale synthesis with angelic non-determinism found; residuals disclosed below for Gate 3).

## Local Watch & arXiv Checks
- `tools/novelty_grep.py`: `1510.08517` (`0`), `2837639` (`0`), `3174800` (`0`), `LRAPP` (`0`), `ranking supermartingale` (`0`), `Hasheminezhad` (`0`).
- `tools/isitsolved_watch.py query --no-fail`: `0` relevant across all 6 queries.
- `tools/arxiv_fetch.py`: `abs 1510.08517` (`[Submitted on 28 Oct 2015]`, `v1` only); `query`:
  - `all:"LRAPP"`: `3` (`1510.08517v1` self + 2 unrelated).
  - `all:"ranking supermartingale" AND all:"existential theory"`: `0`.
  - `all:"ranking supermartingale" AND all:"ETR"`: `0`.
  - `all:"linear ranking supermartingale" AND all:"angelic"`: `1` (self).
  - `all:"ranking supermartingale" AND all:"complete"`: `6` (`2310.16145v2`, `2008.06295v2`, `1709.04037v1`, `1701.02944v1`, `1611.01063v2`, `1604.07169v1`).

## Citation Graph Check (All 3 DOIs, 2015–2026)
- **POPL 2016 (`10.1145/2914770.2837639`):** `CR` (`refby=14`, `upd=None`), `OCv2` (`18/18`, all resolved via OA), `OA` (`W2950144488`, `c=17`).
- **ACM TOPLAS 2018 (`10.1145/3174800`):** `CR` (`refby=38`, `upd=None`), `OCv2` (`45/45`, titles inspected through 2025), `OA` (`W2807469900`, `c=69`: `2026:9, 2025:11, 2024:11, 2023:5, 2022:6`).
- **VMCAI 2019 (`10.1007/978-3-030-11245-5_22`, Fu–Chatterjee, *Termination of Nondeterministic Probabilistic Programs*):** `OA` (`W2908549554`, `c=62`); studies bounded-termination RSM completeness (not `LRAPP` $\exists\mathbb{R}$-hardness); `OCv2` titles inspected.
- **OA abstracts checked:** `10.1007/978-3-031-65633-0_19` (2024, LexRSM lazy lower bounds), `10.1007/978-3-031-13185-1_4` (2022, quantitative termination lower bounds), `10.1007/s00236-018-0321-1` (2018, *On the hardness of analyzing probabilistic programs*, no abstract in OA), `10.1007/978-3-030-90870-6_33` (2021), `10.1007/978-3-031-75783-9_2` (2024) — all distinct topics.

## `.tex` Source Scans of 10 Key ArXiv Citers
- `2507.04286` (2025): reduces synthesis/verification *to* quantifier-free ETR (`PSPACE` upper bound only; `0` `LRAPP` / `0` $\exists\mathbb{R}$-hardness).
- `2404.16614`, `2403.17567`, `2307.13160`, `2303.09692`, `2010.06367`, `1902.04744`: `0` hits on `LRAPP` / `existential theory` / `ETR` / $\exists\mathbb{R}$.
- `2310.16145`, `1709.04037`, `1604.07169`: `0` hits on $\exists\mathbb{R}$-hardness / `angelic` complexity (`LRAPP` macro/ref only; `ETR` hits are substring matches like `retrieval`/`better`/`metric`).

## DataCite, Zenodo, GitHub (Unquoted!), HexagonMath, HAL & Web Search
- **DataCite (`200 OK` on all 5 incl. retries):** `"1510.08517"` (`0`), `"LRAPP"` (`3`: self + 2 unrelated), `"ranking supermartingale" "ETR"` (`0`), `"ranking supermartingale" "existential"` (`0`), `"affine probabilistic programs" "termination"` (`1`, self).
- **Zenodo (`200 OK` on all 5 incl. retries, strict `AND`/quoted):** `"1510.08517"` (`0`), `"LRAPP"` (`0`), `"ranking supermartingale" AND "realizability"` (`0`), `"ranking supermartingale" AND "ETR"` (`0`), `"ranking supermartingale" AND "angelic"` (`0`).
- **GitHub API (unquoted per `#1507`):** `1510.08517` (`0`), `LRAPP realizability` (`0`), `chatterjee ranking supermartingale` (`3` unrelated feeds), `3174800` (`21` unrelated numeric FPs).
- **HexagonMath (`hexagonmath.org/api/v1/works`):** `0` / `0`; **HAL:** `0`.
- **`search_web` (3 queries):** confirms `LRAPP` angelic realizability remains cited as `NP-hard and in PSPACE` (ETR appears only as an upper-bound reduction for polynomial/non-linear RSMs).

## Disclosed Residuals (for Gate 3 if Pro-audited)
- **`S2` `HTTP 429`** across `POPL 2016`, `TOPLAS 2018`, `VMCAI 2019`, and `ARXIV:1510.08517` — retry at Gate 3 once S2 rate limit clears!
- **`OA filter=cites:` `HTTP 429`** globally (`W2807469900 c=69` vs `OCv2 45/45`, incl. **`2026:9`** unenumerated citers!).
- **Paywalled / non-arXiv items unread in full:** `10.1007/978-3-031-98679-6_1/_2` (2025 supermartingale chapters), `10.1145/3783996`, `10.1145/3776709`, `10.1007/978-3-032-08707-2_19`, `10.1007/s00236-018-0321-1` (2018 hardness paper), `10.1007/978-3-030-11245-5_22` (*VMCAI 2019*), `10.46298/afm.13477`.
- `DBLP` Anubis PoW (not bypassed).
