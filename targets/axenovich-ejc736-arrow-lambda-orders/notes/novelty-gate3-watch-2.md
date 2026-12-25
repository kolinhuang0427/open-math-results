# Gate 3 Independent Novelty Audit — `axenovich-ejc736-arrow-lambda-orders`

- **Verdict:** **`PASS`** (ready to publish; no prior-art collision found)
- **Reviewer:** `watch-2` (independent of `audit-3`, `check-1`, and `watch-1` [G2])
- **UTC timestamp:** `2026-12-25T22:48:46Z` – `2026-12-25T22:52Z`
- **Target:** `targets/axenovich-ejc736-arrow-lambda-orders/` (`doi:10.37236/736`, `arXiv:1605.06172v1`, *E-JC* **15** (2008) `#R12`, pp. 1–23, §6 p. 22 open question on $\{n : |V(G)| = n \text{ and } G \longrightarrow \Lambda\}$ for $\Lambda = P_3 + K_1$ and $\overline{\Lambda}$).

## 1. Closed Gate 2 / Author Residuals & Citation Expansion (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`arXiv API` (CLOSED `audit-3`'s `429` — all `6/6` `HTTP 200`):**
  - `id_list=1605.06172`: still **`v1`** (`2016-05-19T23:30:41Z`).
  - `all:"rainbow induced" AND all:"vertex"` -> `3` (`1105.3712v1`, `1201.5340v1` both scanned in G2; `1605.06172v1` self).
  - `au:Axenovich AND all:rainbow` -> `5` (`1607.06600v2`, `2209.13867v2`, `1605.06172v1` self, `1005.2629v1`, `2005.09269v3` — distinct hypergraph/edge-coloring/Erdős–Hajnal problems).
  - `all:"transversals in vertex-partitions"` -> `0`.
  - `all:"Avoiding rainbow induced"` -> `1` (self).
  - `all:"rainbow" AND all:"P_3" AND all:"K_1"` -> `0`.
- **Precursor `Axenovich (2006)` (`10.37236/1062`):**
  - `v13i1r36` landing: `HTTP 200`, `17,665` B, `has_erratum=false`.
  - `OCv2`: `2` (`10.37236/736` self, `10.1016/j.disc.2007.07.003` hypercubes).
  - `DataCite`: `0`.
  - `S2 DOI:10.37236/1062`: `cc=3` (`3/3` confirmed: `Montellano-BallesterosNR08`, `AxenovichM08` self, `SackettA09` edge-colorings).
- **`OCv2` (`10.48550/arXiv.1605.06172`):** `HTTP 200`, `0`.
- **`S2 DOI:10.7151/dmgt.1896` (Goddard–Xu 2016, *Vertex Colorings without Rainbow Subgraphs*):** `HTTP 200`, `cc=10` (`10/10` retrieved: `2501.01302` scanned in G2, `1810.08004` scanned below, `GoddardH24` cubic packing, `Amiri+ MFCS'20`, `math-2017-0098`, `ChandlerDHH16` achromatic, `Xu 2016` Clemson thesis, noise).
- **`S2 DOI:10.3233/FI-2011-572` (Kisielewicz–Szykuła 2011):** `HTTP 200`, `cc=25` (top 15 retrieved: mostly unrelated Simson Coxeter-spectral papers plus `Karpinski17` 2-coloring w/o monochromatic cycles and `Goddard–Xu 2016`).
- **`H. Xu (2016)` Clemson PhD thesis (`Generalized Colorings of Graphs`, Dissertation 1650):** landing page `https://open.clemson.edu/all_dissertations/1650/` `HTTP 200` (`41,452` B; abstract covers series-parallel fractional/circular chromatic numbers, fractional defective coloring, no-rainbow-$F$ / $F$-WORM colorings); PDF download `viewcontent.cgi?article=2651` returned **`HTTP 403`** (not bypassed; disclosed residual).
- **Freshness checks:**
  - `v15i1r12` landing: `HTTP 200`, `18,256` B, `has_erratum=false`.
  - `tools/novelty_grep.py "10.37236/736" "10.37236/1062" "1605.06172" "v15i1r12" "Axenovich" "rainbow induced"`: `0` lines across `0/742` files (`0.20s`).
  - `hexagonmath.org` (`works` key): `0 / 0 / 0 / 0 / 0`.
  - `lefttosolve.com`: `0` relevant (`Axenovich rainbow`: `Erdos554` only; `rainbow induced subgraph`: `0` matching).
  - `palomar_155.xml`: `0` hits; `isitsolved.com` local Sweep 155 snapshots: `0` hits.

## 2. `PDFKit` Scan (`1` new OA PDF, `26` pp., `75,622` Python chars / `77,412` UTF-8 B; `/tmp/axen_g3` deleted)

| File | Pages | Python chars | UTF-8 Bytes | Hits (`axenovich` / `arrow` / `p3_k1` / `7t` / `order_6` / `blow_up`) |
|---|---:|---:|---:|---|
| `arxiv_1810_08004.pdf` (*Complexity of computing the anti-Ramsey numbers*, `S2 dmgt.1896`) | 26 | 75,622 | 77,412 | `2 / 0 / 0 / 0 / 0 / 1` (Axenovich–Jiang bib refs only; clean) |

- **Combined distinct G2+G3:** `5` OA PDFs, `89` pages, `220,484` UTF-8 B (`G2`: `4` PDFs / `63` pp. / `143,072` B UTF-8; `G3`: `1` PDF / `26` pp. / `77,412` B UTF-8). All clean.

## 3. Web Searches (`6` queries)

Queries run: `"Generalized Colorings of Graphs" "Xu" "Clemson" "2016" OR "tigerprints" OR "open.clemson"`, `"Vertex Colorings without Rainbow Subgraphs" "Goddard" "Xu" "P3 + K1" OR "Axenovich" OR "arrow"`, `"rainbow induced" "P3 + K1" OR "P_3 + K_1" OR "P3+K1" OR "C4 + K1" OR "C_4 + K_1"`, `"10.37236/736" OR "10.37236/1062" "rainbow" "arrow"`, `"On subgraphs induced by transversals in vertex-partitions" "order 6" OR "7t" OR "blow-up" OR "P_3 + K_1"`, `site:open.clemson.edu "1650" "Generalized Colorings of Graphs"`.

- Zero prior determinations of $\{n : |V(G)| = n \text{ and } G \longrightarrow \Lambda\}$ found.

## 4. Disclosed Residuals

1. `OpenAlex` skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
2. `H. Xu (2016)` Clemson thesis PDF returned `HTTP 403` (not bypassed; abstract verified on `HTTP 200` landing page); `dmgt.1896` / `dmgt.2582` (`dmgt.uz.zgora.pl` self-signed TLS cert, not bypassed).
3. Unscanned secondary citers: `arXiv:1012.4152` ($K_{2,3}$-saturated), `SackettA09` (edge-colorings), `Montellano-BallesterosNR08` (hypercubes), `FI-2011-572` remaining `10/25` citers (mostly unrelated Coxeter-spectral papers), `DBLP`/`ECCC`/MathSciNet/zbMATH/Google Scholar.
