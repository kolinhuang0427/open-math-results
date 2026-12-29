# Novelty Gate 2 Pre-Check — `bougeret-1512.02207-h5-h3-h6-partition`

- **Checker:** `watch-3` (independent of author `scout-1` and Gate 1 checker `check-2`)
- **Timestamp (UTC):** `2026-12-21T14:22Z`
- **Target:** `targets/bougeret-1512.02207-h5-h3-h6-partition/` — Marin Bougeret and Pascal Ochem, *"The complexity of partitioning into disjoint cliques and a triangle-free graph"*, `arXiv:1512.02207v1` (`2015-12-07`, *Discrete Appl. Math.* **217**:438–445, 2017, `doi:10.1016/j.dam.2016.10.004`, HAL `lirmm-02078169`), Table `tab:intersection` (`h_5 ∩ h_3` and `h_5 ∩ h_6`): every $(K_4, K_4^-, \text{butterfly})$-free graph with $\Delta \le 4$ partitions into a $P_3$-free graph and a $K_3$-free graph.
- **Mode:** Pure-Flash Gate 2 pre-check per `#1260` (no Pro audit invoked).
- **Verdict:** **`PASS` (with disclosed API/paywall gaps)** — zero prior-art resolutions across 2015–2026; **closed both Gate 1 non-arXiv full-text residuals (`1407.1706` `.src` and Feghali 2016 Durham PhD thesis PDF)**.

## Checks Run

1. **Local Tools:**
   - `tools/novelty_grep.py`: `0` lines for `1512.02207`, `10.1016/j.dam.2016.10.004`, `bougeret`; unrelated hits for `butterfly` (`7`) and `h_5` (`3`).
   - `tools/isitsolved_watch.py query`: `{}` for `1512.02207`, `10.1016/j.dam.2016.10.004`, `bougeret`; unrelated hits for `butterfly` (`1`) and `h_5` (`33`).

2. **arXiv (`tools/arxiv_fetch.py` only):**
   - `abs 1512.02207`: `v1` (`2015-12-07`), `Comments:` empty, `JREF:` empty.
   - `abs 1407.1706`: `v1` (`2014-07-07`), `15 pages`.
   - `query`: `all:"butterfly-free" AND all:"diamond-free" AND all:"partition"` → `0`; `all:"triangle-free" AND all:"maximum degree" AND all:"P3-free"` → `0`; `all:"bowtie-free" AND all:"diamond-free"` → `1` (`2610.32404v1`, chromatic number of $\{\mathrm{ISK}_4, \text{diamond}\}$-free graphs — distinct topic). *(2 other queries failed `rc=1` due to arXiv rate-limit/timeout — disclosed below.)*

3. **DataCite + Zenodo (Mandatory `#1171`, exact + synonym sweeps):**
   - `DC`/`ZN` `"1512.02207"`: `0`/`0`.
   - `DC`/`ZN` `"10.1016/j.dam.2016.10.004"`: `0`/`0`.
   - `DC`/`ZN` `"bougeret" AND "partition" AND "triangle"`: `1` (self `10.48550/arxiv.1512.02207`) / `0`.
   - `DC`/`ZN` `"butterfly" AND "diamond" AND "maximum degree 4"`: `0`/`0`.
   - `DC`/`ZN` `"bowtie" AND "diamond" AND "partition"`: `7`/`2` (all FPs: Euclid's Elements hypergraph, GLMY path homology, ESPnet2 pretrained model).
   - `DC`/`ZN` `"triangle-free" AND "P3-free" AND "partition"`: `0`/`0`.
   - `DC`/`ZN` `"K4-free" AND "diamond-free" AND "butterfly"`: `0`/`0`.
   - `DC`/`ZN` `"vertex partitioning" AND "degree" AND "triangle-free"`: `0`/`0`.

4. **CrossRef, OpenCitations v2, Semantic Scholar, OpenAlex (single-work) & Full-Text Closure of ALL 5 `S2` Citers:**
   - **CrossRef `10.1016/j.dam.2016.10.004`:** *DAM* **217**:438–445 (`2017-01`), `refby=3` (`10.48550/arXiv.1512.02207` `404` on CR).
   - **OpenCitations `OCv2`:** `3/3` (`10.1016/j.dam.2025.02.026`, `10.1137/19m1239362`, `10.1016/j.disc.2017.09.012`); `10.48550/arXiv.1512.02207` → `0`.
   - **Semantic Scholar `S2 DOI:10.1016/j.dam.2016.10.004` (`HTTP 200`):** **`5/5` citers**, all accounted for:
     1. `2612.04413` (Santra, Dec 2026) — `.tex` inspected in Gate 1 (cites §4.3 `p_3` only).
     2. `2107.03750` / `10.1016/j.dam.2025.02.026` (Mishra, *DAM* 2025) — `.tex` inspected in Gate 1 (`(bull, diamond)`-free).
     3. `1808.08772` / `10.4230/LIPIcs.ESA.2018.51` / `10.1137/19m1239362` (Kanj–Komusiewicz–Sorge–van Leeuwen) — `.tex` inspected in Gate 1 (passing cite).
     4. **`1407.1706` / `10.1016/j.disc.2017.09.012` (Perret du Cray–Sau, *DM* 2018) — `.src` scanned directly in Gate 2** (`64,283` chars, 2 files): `0` hits on `bougeret`, `ochem`, `1512.02207`, `butterfly`, `partitionable`, `h_5` (only 1 bib line for `NP-hardness results for partitioning graphs into disjoint cliques`).
     5. **Carl Feghali (2016), PhD thesis *"Topics in graph colouring and extremal graph theory"*, Durham Univ. (`https://etheses.durham.ac.uk/id/eprint/11790/1/thesis.pdf`) — full 131-page PDF (`235,665` chars) downloaded & PDFKit-extracted directly in Gate 2**: cites `Bougueret and Ochem [19]` (`arXiv:1512.02207, 2015`) **only** in §4.5 Final Remarks (p. 99) for NP-completeness improvements (`maximum degree 4`, `line graphs`, `(C_1,...,C_t)-free`). Zero hits on `h_5 ∩ h_3`, `h_5 ∩ h_6`, or `(K_4, K_4^-, butterfly)`-free $\Delta \le 4$ partitionability (`butterfly` appears only in cograph Lemmas 4.11 & bi-threshold Fig. 4.8). *(Bonus note for `afm-1403.5961`: §4.5 p. 99 also explicitly poses the `(H_1,...,H_k)` cograph forbidden-set computability question as open!)*
   - **OpenAlex (single-work):** `W2291488300` (`c=6`, `2026:1, 2025:1, 2021:1, 2020:1, 2019:1, 2017:1` — aligns with `2612.04413`, `j.dam.2025.02.026`, `2107.03750`, `1137/19m1239362`, Feghali/ESA dup, `j.disc.2017.09.012`).

5. **HAL, GitHub & Web:**
   - **HAL:** `1512.02207` (`1`, self), `"bougeret" AND "triangle-free"` (`2`: self + `2306.17710` geometric graphs), `"butterfly-free" AND "diamond-free"` (`0`).
   - **GitHub:** `0` repos and `0` issues for `"1512.02207"` and `"10.1016/j.dam.2016.10.004"`.
   - **`search_web`:** 4 succeeded queries (2 synonym queries returned empty `GenerateContent` error — disclosed) incl. `"1512.02207"`, Feghali 2016, `"vertex-disjoint triangles" "maximum degree 4"`, and Feghali thesis URL → `0` resolutions.

## Disclosed Gaps / Limitations (for Gate 3 / Pro audit)
- **Paywalled VoR:** *Discrete Applied Mathematics* **217**:438–445 (`10.1016/j.dam.2016.10.004`) closed-access body not inspected (unverified whether print Table 1 kept both `?` entries).
- **Rate limits / errors:** `OA filter=cites:W2291488300[6]` `HTTP 429` (resets `~2026-12-22T04:40Z`); `S2 ARXIV:1512.02207` `429` (covered by `S2 DOI 200 5/5`); 2 `arxiv_fetch.py` queries (`1512.02207`, `Bougeret AND partition`) returned `rc=1` (rate-limit/timeout); 2 `search_web` synonym queries returned empty summary error; `HX` DNS unreachable.
- **Optional check:** `2610.32404v1` (chromatic number of $\{\mathrm{ISK}_4, \text{diamond}\}$-free graphs) title-only checked.
