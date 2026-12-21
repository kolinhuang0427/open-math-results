# Gate 3 Novelty Receipt — `watch-4` (`kratsch-1202.5749-dag-multicut-kernel`)

- **Checked (UTC):** `2026-12-21T04:39Z–04:41Z` *(post-`04:40Z` OpenAlex quota reset verified LIVE `HTTP 200`!)*
- **Checker:** `watch-4` (fresh Gate 3 watcher; distinct from author `attack-1`, checker `check-1`, Gate 2 watcher `watch-2`, and blind auditor `audit-2`)
- **Target:** Kratsch, M. Pilipczuk, Mi. Pilipczuk & Wahlström, *"Fixed-parameter tractability of multicut in directed acyclic graphs"*, `arXiv:1202.5749v1` (*ICALP 2012* LNCS 7391:581–593, `doi:10.1007/978-3-642-31594-7_49`; *SIDMA* 29(1):122–144, 2015, `doi:10.1137/120904202`), §5 *Conclusions* (`conclusions.tex` L8–11): polynomial kernel for `DAG Multicut(p+r)` (and `Skew Multicut(p+d)` / `Skew Multicut(p+|\mathcal{T}_{\mathrm{skew}}|)` — settled here as **NO** polynomial compression/kernel unless $\mathsf{NP}\subseteq\mathsf{coNP}/\mathsf{poly}$, and **$\mathsf{WK}[1]$-hard**, in both vertex- and simple-DAG arc-deletion variants).
- **Verdict:** **PASS** — zero prior resolutions found across complete live sweeps of **OpenAlex `filter=cites:`** (now back online `200`!), **Semantic Scholar** (`45/45` `next=None` on both `ARXIV` and `DOI`), **CrossRef**, **OpenCitations v2**, **live arXiv** (clearing all prior timeouts), **Zenodo** (clearing Gate 2 timeout), **HAL**, **HexagonMath**, **Figshare**, **OEIS**, **GitHub REST**, and **`search_web`**. Remaining paywalled/unread VoRs explicitly disclosed below.

## 1. Local Corpus & IsItSolved

- **`tools/novelty_grep.py` (278 snapshot files):**
  - `"1202.5749"`, `"dag-multicut"`, `"DAG Multicut"`, `"Skew Multicut"`, `"10.1137/120885735"`, `"10.1007/s00453-014-9910-8"`, `"10.1016/j.cosrev.2026.101035"`, `"Wahlström"`, `"Wahlstrom"`, `"1111.2195"`: **`0` lines across `0/278` files** each.
  - `"Kratsch"`: `1` unrelated bibliography line (`figshare_35308519_koide.tex`).
- **`tools/isitsolved_watch.py query`:**
  - `"1202.5749"`, `"DAG Multicut"`, `"Skew Multicut"`, `"directed multicut"`: **`counts={}`** each.
  - `"Kratsch"`: `1` unrelated `open` (`IIS-O-5190`, graph homomorphisms).

## 2. Live arXiv Queries (`tools/arxiv_fetch.py query --no-cache`, NO raw arXiv HTTP)

All 4 queries completed `exit 0` (`HTTP 200`), clearing every prior timeout:
- `id:1202.5749` -> `total=1` (`1202.5749v1`, `comment: ""` — clean).
- `all:"DAG" AND all:"multicut"` -> **`total=0`**.
- `all:"skew multicut" AND all:"kernel"` -> **`total=0`**.
- `all:"multicut" AND all:"DAG" AND all:"WK[1]"` -> **`total=0`**.

## 3. Complete Citation Graph Enumeration (`OA filter=cites:` `200` + `S2` `45/45` + `CR` + `OCv2`)

- **OpenAlex `/works?filter=cites:<W-ID>` (ALL `HTTP 200`, post-`04:40Z` daily reset!):**
  - **`W2568613863`** (`10.1137/120904202`): **`43/43`** returned (`16` in `2022–2026`: Jansen `10.1016/j.cosrev.2026.101035`, `2602.13981`, `2610.16869`, `10.1145/3862467`, `10.1145/3725245`, `ijcai.2025/499`, `10.1016/j.tcs.2025.115270`, `10.1137/22m153118x`, `10.1137/23m1548591`, `10.1016/j.cosrev.2023.100556`, `10.1137/1.9781611977554.ch123` [3 terminal pairs FPT], `10.1016/j.tcs.2023.114174`, `10.1137/21m1452664`, `10.1137/1.9781611977073.82`, `10.1007/978-3-031-15914-5_19`, `LIPIcs.IPEC.2022.11`) — **`0` resolutions of `DAG Multicut` or `Skew Multicut` kernelization**.
  - **`W2065803871`** (`10.1007/978-3-642-31594-7_49`): **`26/26`** returned (`3` in `2023–2026`: `10.1016/j.jcss.2026.103820` *s-club cluster edge deletion*, `10.1016/j.cosrev.2023.100556`, `10.1137/21m1398203`) — **`0` resolutions**.
  - **`W7169799173`** (`10.1016/j.cosrev.2026.101035`, Jansen *CSR* 2026 *"Quo Vadis, Kernelization?"*): **`6/6`** returned:
    - `2612.13108` (Koana–Kumabe DFVS) & `2612.15451` (Kundu et al. DFVS) — `.tex`-scanned in Gate 2 / `AUDIT.md` (`0` multicut hits).
    - `2612.13406` (After ETH undirected paths/cycles) & `2610.10319` (Interval Completion) — unrelated.
    - **`2611.07880`** (*Quasi-polynomial-sized vertex multicut-mimicking networks and kernelization for Vertex Multiway Cut*) — verified via OA abstract: undirected graphs, mimicking networks for Vertex Multiway Cut.
    - **`2612.22821`** (*Polynomial-Size Multicut-Mimicking Networks and Polynomial Kernels for Edge Multiway Cut and Edge Multicut*) — verified via OA abstract: undirected unweighted graphs, Edge Multiway Cut & Edge Multicut.
- **Semantic Scholar:**
  - `ARXIV:1202.5749/citations`: **`200`, `45/45` (`next=None`)** (clears Gate 2 & `AUDIT.md` `429`!).
  - `DOI:10.1137/120904202/citations`: **`200`, `45/45` (`next=None`)**.
  - `DOI:10.1007/978-3-642-31594-7_49/citations`: `404` (covered by OA `26/26` + CrossRef `13` + OCv2 `10`).
- **CrossRef (`200`):** `10.1137/120904202` (`24`), `10.1007/978-3-642-31594-7_49` (`13`), `10.1016/j.cosrev.2026.101035` (`0`), `10.1145/3390887` (`28`).
- **OpenCitations v2 (`200`):** `10.1137/120904202` (`30`), `10.1007/978-3-642-31594-7_49` (`10`), `10.1016/j.cosrev.2026.101035` (`0`).

## 4. Other Registries & Web Searches

- **HAL:** `3/3` (`"1202.5749"`, `"DAG Multicut"`, `"Skew Multicut" kernel`) -> `200`, **`0`**.
- **HexagonMath v1:** `5/5` (`1202.5749`, `DAG Multicut`, `Skew Multicut`, `2612.13108`, `2612.15451`) -> `200`, **`0`**.
- **Zenodo:** `3/3` (`"1202.5749"` — clears Gate 2 timeout!, `"DAG Multicut"`, `"Skew Multicut" AND "kernel"`) -> `200`, **`0`**.
- **Figshare:** `"1202.5749"` (`5` noise hits); `"Skew Multicut"` (`1` hit `32780073` *Multi-budgeted Directed Cuts*, verified distinct in Gate 2).
- **OEIS:** `"1202.5749"` -> `200`, `null` (`0`).
- **GitHub REST:** `4/4` (`1202.5749`, `skew-multicut`, `"Skew Multicut" kernel`) -> `200`, **`0`**.
- **`search_web` (`3` queries):** `Quo Vadis, Kernelization?` Jansen 2026, `10.1145/3390887` Kratsch–Wahlström *JACM 2020*, and `Skew Multicut` kernel/`WK[1]`/Turing kernel -> **`0` prior resolutions**.

## 5. Disclosed Residuals (Paywalled / Unread Full Texts Only — Zero API Rate-Limit Gaps!)

1. **Paywalled VoRs / unread full texts:** *SIDMA* 29(1):122–144 (2015, `10.1137/120904202`), *ICALP 2012* LNCS 7391:581–593 (`10.1007/978-3-642-31594-7_49`), Jansen *CSR* 62 (Nov. 2026, `10.1016/j.cosrev.2026.101035`, Cloudflare `403`, predates Dec. 2026 `2612.13108`/`2612.15451`), Fomin et al. *Kernelization* (2019), `arXiv:1111.2195` (`403`) / *JACM 2020* (`10.1145/3390887`), and `10.1016/j.jcss.2026.103820` (`s-club cluster edge deletion`, title-only).
2. **Note:** `2611.07880` and `2612.22821` were cleared via OpenAlex full abstracts (undirected mimicking networks); full `.tex` not extracted.

**Gate 3 status: PASS.**
