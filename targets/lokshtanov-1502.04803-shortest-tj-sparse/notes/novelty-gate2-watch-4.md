# Gate 2 Novelty Receipt — `watch-4` (`lokshtanov-1502.04803-shortest-tj-sparse`)

- **Checked (UTC):** `2026-12-21T04:50Z–04:52Z` *(post-`04:40Z` OpenAlex `filter=cites:` LIVE `HTTP 200`!)*
- **Checker:** `watch-4` (independent of author `scout-2`, original screener `scout-3`, and checker `check-2`)
- **Target:** Lokshtanov, Mouawad, Panolan, Ramanujan & Saurabh, *"Reconfiguration on sparse graphs"*, `arXiv:1502.04803v1` (*IPEC 2015* LIPIcs 43:282–294, `doi:10.4230/LIPIcs.IPEC.2015.282`; *JCSS* 95:122–131, 2018, `doi:10.1016/j.jcss.2018.02.004`), `bergen-is-recon.tex` L317–320: shortest `ISR` / Token Jumping parameterized by $k$ on bounded-degeneracy, nowhere-dense, and $K_{t,t}$-free graphs (also resolving all 3 `Open` cells of `TJO(k)` in *JCSS 2025* `2209.05145v1` Table 1 and `TJO(k+ell)` in `1706.09608` L116).
- **Verdict:** **PASS** — zero prior resolutions found across all 4 complete OpenAlex `filter=cites:` lists (`49/49`, `39/39`, `4/4`, `34/34`), full `.tex` scan of `2612.18743v1`, 6 live arXiv synonym queries, local tools, registries, and web searches. Rate-limited/timeout/paywalled residuals disclosed below for Gate 3.

## 1. Local Corpus & IsItSolved

- **`tools/novelty_grep.py` (281 snapshot files):**
  - `"1502.04803"`, `"2209.05145"`, `"1706.09608"`, `"shortest token jumping"`, `"token jumping optimization"`, `"10.1016/j.jcss.2017.10.008"`: **`0` lines across `0/281` files** each.
  - `"2612.18743"`: `2` lines (watch-3 listing, scanned below).
  - `"TJO"`: `6` unrelated base64/PGP/string FPs.
- **`tools/isitsolved_watch.py query`:**
  - `"1502.04803"`, `"2209.05145"`, `"2612.18743"`, `"shortest token jumping"`, `"Lokshtanov"`, `"nowhere dense reconfiguration"`: **`counts={}`** each.

## 2. Complete OpenAlex `filter=cites:` Enumeration (ALL `HTTP 200`!)

- **`W2795775903` (`10.1016/j.jcss.2018.02.004`, `cit=54`, `by_yr=[(2026,10),(2025,6),(2024,6),(2023,7),(2022,5),(2021,10)]`):** `49/49` fetched & all `33` `2022–2026` titles inspected -> **`0` shortest-`TJ` FPT resolutions** (notes: `10.1007/978-3-032-11835-6_11` *Quadratic Kernel for TJ on Surfaces*, `10.1137/26m1841550`/`lipics.stacs.2026.19`, `2612.18743`, `2611.20205`, `2610.05263`, `10.70675/149d18d5...` thesis, `10.1016/j.jcss.2024.103578` [`2209.05145`], `10.1016/j.cosrev.2024.100663` survey).
- **`W1606824186` (`10.4230/LIPIcs.IPEC.2015.282`, `cit=42`, `by_yr=[(2026,5),(2025,8),(2024,4),(2023,5),(2022,3),(2021,3)]`):** `39/39` fetched & all `39` titles inspected -> **`0` shortest-`TJ` FPT resolutions**.
- **`W4401854108` (`10.1016/j.jcss.2024.103578` / `2209.05145`, `cit=4`):** `4/4` fetched (`icalp.2026.108` MaxMin ISR, `2507.11446` DSR LB, `10.1145/3664277` independence covering, `ipec.2023.9` Min Separator Reconfig) -> **`0` hits**.
- **`W2725236087` (`10.48550/arXiv.1706.09608`, `cit=36`):** `34/34` fetched & all `34` titles inspected -> **`0` hits**.
- **Inspected key OA abstracts (`HTTP 200`):**
  - `10.4230/lipics.stacs.2026.19` (*Linear Kernel for ISR in Planar Graphs*): reachability only.
  - `10.48550/arxiv.2610.05263` (*A Logic for Minor-Free Graph Classes*, `FOscon`): model checking/dependence/reachability, not `TJO`.
  - `10.37236/7458` (Siebertz 2018 *EJC*, *Reconfiguration on Nowhere Dense Graph Classes*): polynomial reachability kernels (distance-$r$ IS/DS), verified via `search_web` — not shortest `TJ` by $k$.
  - `10.4230/lipics.icalp.2026.108` (*MaxMin ISR*): approximation of min IS size, not shortest `TJ`.
  - `10.70675/149d18d5zf020z448eza5e0zae6e380f26bc` (*Une marche à travers les graphes de reconfiguration*, 2026 French thesis): general abstract only (unread thesis PDF disclosed).
  - `10.1007/978-3-032-11835-6_11` (*A Simple Quadratic Kernel for Token Jumping on Surfaces*, 2026): empty OA abstract (disclosed).

## 3. Live arXiv, Full `2612.18743.src` Scan, Registries & Web Searches

- **`tools/arxiv_fetch.py query --no-cache` (`6/6`, all `exit 0`):**
  - `id:1502.04803` (`comment: ""`), `id:2209.05145` (`comment: ""`).
  - `all:"shortest" AND all:"token jumping"` -> `5` (`2604.27802v1`, `2411.12582v2`, `2311.13478v1`, `2310.00241v3`, `1406.6567v2` — none solves `TJO(k)` on degenerate/nowhere-dense/$K_{t,t}$-free).
  - `all:"diameter" AND all:"token jumping"` -> `1` (`2407.11768v2`, bounded-hop token jumping).
  - `all:"TJO" AND all:"reconfiguration"` -> `1` (`2209.05145v1` itself, leaving all 3 cells `Open`).
  - `all:"heavy" AND all:"token jumping"` -> `0`.
- **Full `.tex` scan of `tools/.arxiv_cache/eprint/2612.18743.src` (`main.tex`, 143 KB, Bousquet–De Meyer–Pierron Dec. 2026):** `0` hits on `TJO`, `diameter`, `heavy`, `1502.04803`, `2209.05145`, `optimization`, `open question/problem` (`1` hit `"shortest"` = internal reachability proof phrase *"Consider a shortest transformation that puts a vertex in the interior of a region $R$"*).
- **HAL:** `"1502.04803"` (`0`), `"shortest" "token jumping"` (`0`), `"token jumping" "nowhere dense"` (`1`: `hal-05369358` *Tape Reconfiguration*, 2025 — unrelated).
- **HexagonMath v1:** `4/4` (`1502.04803`, `2209.05145`, `token jumping shortest`, `token jumping diameter`) -> `200`, **`0`**.
- **Zenodo:** `"2209.05145"` (`0`), `"token jumping" AND "shortest"` (`0`), `"token jumping" AND "degeneracy"` (`0`); `"1502.04803"` timed out (retry in Gate 3).
- **Figshare:** `"token jumping" "shortest"` (`0`); `"1502.04803"` (`5` unrelated noise hits).
- **OEIS:** `"1502.04803"` -> `200`, `null` (`0`).
- **GitHub REST:** repos `1502.04803` (`0`), `token-jumping` (`108` unrelated); issues `"1502.04803"` (`0`), `"token jumping" "shortest"` (`6`, ALL 6 inspected: `ballistic-asphalt`, `dnd-splitter`, `inkwell`, `rusa`, `jim`, `DeepSeek-V3` — all FPs).
- **`search_web` (`3` queries):** shortest `TJ`/`TJO`/diameter on degenerate/nowhere-dense/$K_{t,t}$-free, `Reconfiguration on sparse graphs` shortest open 2024–2026, `Reconfiguration on Nowhere Dense Graph Classes` shortest/diameter -> **`0` prior resolutions**.

## 4. Disclosed Residuals for Gate 3

1. **Semantic Scholar `HTTP 429`** on all 4 calls (`ARXIV:1502.04803`, `DOI:10.1016/j.jcss.2018.02.004`, `ARXIV:2209.05145`, `ARXIV:1706.09608`). (Cross-covered by complete OA `49/49`, `39/39`, `4/4`, `34/34` + `lit-batch-7` OCv2 `38/38`.)
2. **Zenodo `"1502.04803"` read timeout** (retry at Gate 3).
3. **Unread / paywalled full texts:** `10.1007/978-3-032-11835-6_11` (*Simple Quadratic Kernel for TJ on Surfaces*, 2026 — empty OA abstract), `10.70675/149d18d5zf020z448eza5e0zae6e380f26bc` (2026 French PhD thesis), `10.1016/j.cosrev.2024.100663` (2024 survey), `10.1016/j.jcss.2018.02.004` VoR, `10.1007/s00453-024-01261-0` (meta-theorems), and `5` OA-unindexed citers of `W2795775903` (`54` vs `49` returned). Also double-check `2612.18743` PDF/full theorem statements only if needed, though `.tex` scan was clean.

**Gate 2 status: PASS.**
