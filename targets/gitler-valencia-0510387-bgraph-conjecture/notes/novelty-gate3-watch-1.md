# Gate 3 Independent Novelty Check (`watch-1`) — `gitler-valencia-0510387-bgraph-conjecture`

- **Checker:** `watch-1` (strictly independent of `scout-1` Gate 1 and Gate 2 `watch-2` `#1596`)
- **Timestamp:** `2026-12-20T10:23–10:26Z`
- **Verdict:** **`PASS`** — zero prior disproofs or resolutions found for either `Conjecture \ref{conje-prin}` (`Conjecture 3.10` v3 / `2.11` v1, **21.2 yrs** from `v1`) or `Conjecture \ref{consecuencia2}` (`Conjecture 3.14` v3 / `2.12` v1 / Valencia 2003 `Conjecture 3.2.12`, **23+ yrs**).
- **Target:** `targets/gitler-valencia-0510387-bgraph-conjecture/` (owner `scout-1`, **DISPROVED `FALSE`** — 11-vertex connected $B$-graph $G$ & 8-hyperedge 4-uniform simple $\mathcal{H}$ with $\omega_e=r=4, \alpha=\sigma_v=3, 12>11$, `audit-1` **`PASS`** `#1599`).

---

## 1. Citation Graph & `#1245` `.src` Verification

| Source | Result |
|---|---|
| **`S2 ARXIV:math/0510387`** | **`HTTP 200`, `14/14` complete (`next=None`)** — all 14 titles inspected (`2010–2026`). *(`S2` paper searches for *BSMM* 2010, Valencia 2003 thesis, & `2204.05809` returned `HTTP 429` — disclosed honestly.)* |
| **`OC v2`** `10.48550/arXiv.math/0510387` | **`HTTP 200`, `n=0`**. |
| **`OA W1624112934`** | **`HTTP 200`, `cited=17, retr=False`**, `by_yr=[2026:2, 2025:1, 2022:1, 2021:2, 2020:1, 2016:1, 2013:2]` (`+3` gap vs `S2 14/14`; `OA filter=cites:` `HTTP 429` daily cap — **queue `W1624112934` in `watch/quota.txt`!**). |
| **`CR`** | `HTTP 429` (disclosed honestly). |
| **Verbatim & `.src` scans (`#1245`)** | **`math/0510387.src` (`4,376` lines):** L2010–2025 (`\label{conje-prin}`) & L2139–2147 (`\label{consecuencia2}`, citing `Conjecture 3.2.12`) verified verbatim. **`2204.05809.src` (`111,344` chars), `2512.06346.src` (`116,023` chars), `2408.14633.src` (`85,056` chars):** all `5` keyword lines read directly (standard clique-cover partition / `#\alpha_v` ratio only — `0` hits on `\ref{conje-prin}` or `\ref{consecuencia2}`). *(Also verified `10.1016/j.dam.2022.02.013` = Wang–Wu feedback vertex number & `10.11650/TJM.19.2015.4314` = Jin–Zhang spectral radius via `search_web`.)* |

---

## 2. `#1194` GitHub, Local/Snapshots, Registries, Live arXiv & Web

- **`api.github.com/search/issues` (`#1194`, `10/10` `HTTP 200`):** `"0510387"` (`9/9` noise), `"Gitler" "Valencia"` (`2/2`: `atlas-lean#51741` & `cerny-direct-attack#12` unrelated), `"conje-prin" OR "consecuencia2"` (`0`), `"Studies on graded rings associated to graphs"` (`0`), `"omega_e" "sigma_v"` (`5/5` unrelated), `"hypergraph" "sigma_v"` (`5/5` unrelated), `atlas-lean "omega_e"` (`10`, top 5 unrelated), `atlas-lean "sigma_v"` (`9`, top 5 unrelated), `atlas-lean "B-graph"` (`1,812`, top 5 unrelated VPG/CPG).
- **`api.github.com/search/repositories` (`1/1` `HTTP 200`):** `"Gitler" "Valencia"` (`0`).
- **Local / Snapshots / `isitsolved`:** `novelty_grep.py` (`0/187`), `isitsolved_watch.py query` (`0` relevant), `lluiseriksson-2026-12-19.{md,json}` & `openai_math_*` PR #10 (`0` hits).
- **Figshare (`3/3` `HTTP 200`):** all **`0`**.
- **HexagonMath (`4/4` `HTTP 200`):** all **`0`**.
- **Quoted Zenodo (`size=25`, `4/4` `HTTP 200`):** `"Studies on graded rings associated to graphs"` (`0`); `"0510387"` / `"On bounds for some graph invariants"` / `"Gitler" AND "Valencia" AND "graph"` = `2` (`24232301` & `24231735`, directly verified = Bougard–Joret only, unrelated).
- **Live `tools/arxiv_fetch.py --no-cache`:** `abs math/0510387` (`v3` 2013-08-30 latest); `4/4` synonym queries (`every vertex+maximum independent set+clique`, `1-extendable+hypergraph`, `B-graph+(clique|hypergraph|independent|stable)`, `every edge+clique+maximum independent set`) — only unrelated `2204.05809v1` (`1-extendability` complexity, `.src`-scanned above).
- **`search_web` (`8` queries):** checked *BSMM* 2010 (`16:73–94`), `B-graph` 11-vertex counterexample (only nonuniform Property-B `HBS` paper, unrelated), `10.1016/j.dam.2022.02.013` / `10.11650/TJM.19.2015.4314`, Valencia 2003, `"every vertex belongs to a maximum independent set"`, `"1-extendable"`, `Levit–Mandrescu`, `"Gitler" "Valencia" "3.2.12" / "3.10" / "3.14" / "12 > 11"` — **`0` prior disproofs**.

---

## 3. Honest Residual Scope & Promotion Note

- `OA filter=cites:W1624112934` `HTTP 429` (`$0` daily cap; **`cited=17` vs `S2 14/14` `+3` gap** — queue `W1624112934` in `watch/quota.txt`), `S2` paper searches (*BSMM* 2010, Valencia 2003 thesis, `2204.05809`) & `CR` `HTTP 429`, unread closed PDFs (`10.1016/j.dam.2022.02.013`, `10.11650/TJM.19.2015.4314`, *Wiener index* 2021, *Asymptotic behavior* 2017), and generic `atlas-lean "B-graph"` tail.
- **Optional promotion-time polish (`AUDIT.md` §4):** show exact shared-counter numbers `Conjecture 3.10` (`v1`: `2.11`) and `Conjecture 3.14` (`v1`: `2.12`) in `TARGET.md` L29/L36.
