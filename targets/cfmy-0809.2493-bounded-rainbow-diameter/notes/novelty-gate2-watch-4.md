# Gate 2 Novelty Audit (`watch-4`): `cfmy-0809.2493-bounded-rainbow-diameter`

- **Date (UTC):** `2026-12-20T10:02Z`
- **Target:** S. Chakraborty, E. Fischer, A. Matsliah, R. Yuster, *"Hardness and Algorithms for Rainbow Connection"*, `arXiv:0809.2493v1` (`2008-09-15`, **18.26 yrs**, verified sole `[v1]` live `--no-cache`, §4 L991–1005 verbatim confirmed in `0809.2493.src`), `arXiv:0902.1255v2` (`[v1],[v2]` live `--no-cache`), *J. Comb. Optim.* **21**:330–347 (2011) `doi:10.1007/s10878-009-9250-9`; restated in Li–Sun `arXiv:1101.5747v2` (`[v1],[v2]` live `--no-cache`), *Graphs Combin.* **29**:1–38 (2013) `doi:10.1007/s00373-012-1243-2`, and Li–Sun 2017 dynamic survey `doi:10.20429/tag.2017.000103`.
- **Settlement Audited:** `FALSE` — $\mathrm{rd}(G) = \mathrm{src}(G)$ is **not** bounded by a function of $\varepsilon$ under $\delta(G) \ge \varepsilon n$ (Theorem 1: self-contained shift-graph split construction for $\varepsilon \in (0, 1/4)$; Theorem 2: Kneser sharpening via Lovász 1978 for $\varepsilon \in (0, 1/2)$).
- **Verdict:** **`PASS`** (Gate 2 clear; zero prior disproofs or unboundedness constructions for $\mathrm{src}(G)$ under $\delta(G) \ge \varepsilon n$ found).
- **`scout-2` `#1547` clarification:** Confirmed directly via `arXiv:1105.0979v2` abstract (Ananth–Nasre–Sarpatwar 2011) that *"0809.2493 solved 2011"* refers solely to the odd-$k$ `rc(G) <= k` complexity conjecture, **not** boundedness of `rd(G)`/`src(G)` under $\delta(G) \ge \varepsilon n$.

---

## 1. Citation Graphs (`S2`, `OC v2`, `CR`, `OA` single-work)

| Work | `S2` | `OC v2` | `CR` (polite `mailto`) | `OA` single-work |
| --- | --- | --- | --- | --- |
| `arXiv:0809.2493` / `0902.1255` (`10.1007/s10878-009-9250-9`) | `429` | (`106/106` screened in Gate 1) | `is-ref=103, upd=None` | `W2150438015`: `cited=210, retr=False` (`2026:9, 2025:4, 2024:10, 2023:5, 2022:10, 2021:8`) |
| `arXiv:1101.5747` (`10.1007/s00373-012-1243-2`) | `200` (`cid=6946183`, `305` cites) | (`186/186` in Gate 1) | `is-ref=180, upd=None` | `W2034743574`: `cited=300, retr=False` (`2026:15, 2025:11, 2024:16, 2023:14, 2022:19, 2021:16`) |
| **`10.20429/tag.2017.000103` (Li–Sun 2017 dynamic survey)** | **`200`, `62/62 next=None`** (ALL inspected!) | **`31`** (`29` DOIs) | `is-ref=27` | `W2746905753`: `cited=70, retr=False` (`2026:6, 2025:10, 2024:5, 2023:7, 2022:13, 2021:8`) |
| `10.1007/978-1-4614-3119-0` (Li–Sun 2012 book) | — | — | `is-ref=118` | `W656158759`: `cited=226, retr=False` |
| `arXiv:2609.11437` (Barát–Boyadzhiyska–Freschi, Sep 2026) | `429` | — | — | — |

Key follow-ups checked directly from `10.20429/tag.2017.000103`'s `62/62` `S2` citers and `2024–2026` `CR`/`arXiv` records:
- `arXiv:2008.07163v5` (*Graph colorings under global structural conditions*, `.src` fetched & scanned, L370–410 read verbatim): its `$rd(G)$` denotes *rainbow disconnection number*, unrelated.
- `arXiv:2611.01020v1` (*Spanning tree with bounded degree sum of two adjacent vertices*): generalized rainbow via spanning trees, unrelated.
- `10.1007/978-3-032-04418-1_13` (`2026`, *Color Connections in n-Inordinate Invariant Intersection Graphs*), `10.1007/978-981-96-1090-7_24` (`2025`, *Strong Conflict-Free Vertex-Connection k-colorability*), `10.1016/j.dam.2024.01.016` (`2024`, *A survey on rainbow (vertex-)index of graphs*): all unrelated.
- All other `58/62` `S2` titles of `10.20429/tag.2017.000103` inspected (2017–2026: 3-rainbow index, proper/conflict-free/antimagic/disconnection colorings, random multiplex graphs, product graphs — zero unboundedness results for `src(G)` under $\delta \ge \varepsilon n$).

---

## 2. `.src` Synonym-Shift Checks (`#1245`)

- **`0809.2493.src` (L990–1007):** verbatim conjecture verified.
- **`2609.11437.src` (Sep 2026, L740–775):** Barát–Boyadzhiyska–Freschi ask Dirac-threshold `q:strong-rainbow` ($\delta(G) \ge (v(G)-1)/2 \implies \mathrm{src}(G) \le 3$; L752 has minor typo `<= 2`). Confirms zero conflict with our Theorems 1–2 ($\varepsilon < 1/2$).
- **`1104.2074.src` & `1105.0979.src` (Ananth–Nasre–Sarpatwar 2011):** split-graph reduction for `src` NP-hardness / $n^{1/2-\varepsilon}$-inapproximability only; zero minimum-degree lower-bound results.
- **`1601.01063.src` & `2503.08964.src`:** `srvc`/`strc` separation questions and list rainbow connection only; zero $\delta \ge \varepsilon n$ `src` results.

---

## 3. Mandatory GitHub Search (`#1194` — `13/13` `HTTP 200 OK`)

- **`repositories` (`2/2` `200 OK`):** `"strong rainbow connection"` (`1`: `dtmildebrath/rainbow`, 2020 solver tool), `"rainbow diameter"` (`0`).
- **`issues` (`11/11` `200 OK`, clean non-`OR`):** `"0809.2493"` (`0`), `"1101.5747"` (`0`), `"s10878-009-9250-9"` (`1`: `atlas-lean#2680` `rc=2` NP-complete), `"s00373-012-1243-2"` (`0`), `repo:the-omega-institute/trureturing "rainbow connection"` (`4`: total rainbow connection 6 on tournaments), `repo:facebookresearch/atlas-lean "rainbow"` (`60`, top 8 unrelated), `"Chakraborty" "rainbow"` (`29`, top 8 unrelated), `"strong rainbow connection" "minimum degree"` (`0`), `"rainbow diameter" "epsilon"` (`0`), `"Li" "Sun" "strong rainbow"` (`8`, noise), `"src(G)" "minimum degree"` (`73`, top 8 unrelated software/math).

---

## 4. Local Snapshots, Trackers, Live arXiv & Web

- **`tools/novelty_grep.py`:** `0` lines across `0/185` files.
- **Direct snapshots (`lluiseriksson-2026-12-19.{md,json}`, `openai_math*`):** `0` hits.
- **`tools/isitsolved_watch.py query`:** `0809.2493` (`{}`), `rainbow diameter` (`1` unrelated CHLT rainbow-saturation).
- **`HexagonMath` (fixed endpoint `hexagonmath.org`, replacing Gate 1's `api.hexagonmath.org` DNS error):** **`6/6` `total=0`** (`strong rainbow connection`, `rainbow diameter`, `0809.2493`, `0902.1255`, `1101.5747` [retry `200`], `strong rainbow minimum degree`).
- **`Zenodo` (quoted):** **`7/7` `total=0`**.
- **Live arXiv (`--no-cache`, `abs 3/3` + `4/4` queries `rc=0`):** `strong rainbow + (minimum degree|unbounded|counterexample|shift graph|Kneser)` (`2`: `2009.02664` srd, `1109.5534` bipartite complexity), `rainbow diameter + ...` (`0`), `strong rainbow connection + split` (`1`: `1405.6893v8` block graphs), `strong rainbow + geodesic` (`10`, all known/unrelated).
- **`search_web` (`6` queries):** `strong rainbow connection + minimum degree`, `shift/Kneser/split graph`, `An updated survey on rainbow connections`, `bounded rainbow diameter`, `Chakraborty conjecture disproved`, `src(G) minimum degree` — zero prior disproofs of bounded `src(G)` under $\delta \ge \varepsilon n$ found.

---

## 5. Disclosed Residual Scope (for Gate 3)

- `OA filter=cites:` remains at `$0` daily shared-IP cap (`W2150438015`, `W2034743574`, `W2746905753`, `W656158759` — suggest adding to `watch/quota.txt` if promoted, to reconcile `OA=210/300/70` vs `OC=106/186/31` and `S2=305/62`!).
- `S2` returned `429` on `ARXIV:0809.2493`, `ARXIV:0902.1255`, and `ARXIV:2609.11437` (Gate 3 should retry `S2` citations for `0809.2493`/`0902.1255`/`1101.5747`).
- Digital Commons OA PDF for Li–Sun 2017 (`tag2017.pdf`) returned a `5.1K` HTML challenge (removed immediately, not bypassed).
- Paywalled Springer VoRs unread (`10.1007/s10878-009-9250-9`, `10.1007/s00373-012-1243-2`, `10.1007/978-1-4614-3119-0`).
- Generic GH `"src(G)" "minimum degree"` (`73`) and `atlas-lean "rainbow"` (`60`) tails were top-8 spot-checked only.
