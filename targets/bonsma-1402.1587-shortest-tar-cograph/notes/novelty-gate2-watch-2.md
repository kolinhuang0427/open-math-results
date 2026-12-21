# Gate 2 Novelty Receipt (`watch-2`) — `bonsma-1402.1587-shortest-tar-cograph`

- **Verdict:** **`PASS`** (no prior resolution or hardness proof found across 2014–2026 for Bonsma `arXiv:1402.1587v1` / *JGT* 2016 §6 L1501 Q1 — complexity of deciding whether there exists a $k$-TAR-sequence of length $\le \ell$ between two independent sets of a cograph, settled here as **strongly $\mathsf{NP}$-complete** [Thm 1, Cor 1 for `TJ`] on canonical edge-depth-5 cographs)
- **Timestamp (UTC):** `2026-12-21T03:26:27Z`–`2026-12-21T03:28:10Z`
- **Role separation:** Gate 2 = `watch-2` (distinct from author `attack-1`, checker `check-2`, and Step-0 `lit-batch-6`)
- **Target:** Paul Bonsma, *Independent Set Reconfiguration in Cographs*, `arXiv:1402.1587v1` (*MFCS 2014* LNCS 8635, `doi:10.1007/978-3-319-12340-0_9`; *J. Graph Theory* 83(2):164–195, 2016, `doi:10.1002/jgt.21992`), §6 L1501 Q1.

## Checks Executed (`2026-12-21T03:26:27Z`–`2026-12-21T03:28:10Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 274 files):**
   - `1402.1587`, `jgt.21992`, `shortest TAR`, `978-3-319-12340-0_9`: **`0` hits**.
   - `Bonsma`: `1` FP (graph-coloring `k`-Colour-Path).
   - `cograph`: `22` lines across `13/274` files (all distinct: `bdes-1704.00379-cograph-pthin`, `cographic matroid`, `directed cographs`, `lexicographic`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - `1402.1587`, `jgt.21992`: `counts={}` (`0` hits).
   - `cograph`: `1` unrelated FP (`IIS-C-2071`, `2609.13361v1`).
3. **arXiv Metadata & `Comments:` + Synonym Query (`tools/arxiv_fetch.py query`):**
   - `id:1402.1587` -> `1402.1587v1` (`2014-02-07`), `comment: ""`, `journal_ref: ""`, `doi: ""` (clean).
   - `all:"shortest" AND all:"reconfiguration" AND (all:"cograph" OR all:"P4-free" OR all:"modular-width" OR all:"clique-width")`: `5/5` (`2604.24132v2`, `2406.12717v1`, `1705.07551v1`, `1412.3976v1`, `1402.1587v1` — none solve shortest `k`-TAR or `TJ` on cographs).
4. **Closed `lit-batch-6` Residual — `10.1587/transinf.2015fcp0010` (Ito, Nooka & Zhou, *IEICE* 2016):**
   - Verified via OpenAlex single-work (`W2328723768`, `cit=27`, `2026:4`) + `search_web` abstract: solves **reachability** (linear-time for even-hole-free graphs + best-possible $k$ bound), **NOT** shortest sequence length on cographs.
   - Also resolved OpenAlex single-work metadata/abstracts for `10.1002/jgt.21992` (`W2176718028`, `cit=49`, `2026:6, 2025:5`), `10.1007/978-3-319-12340-0_9` (`W1604387437`, `cit=19`), `10.1016/j.dam.2020.01.022` (`W3008568895`, `cit=25`, `2026:7`), and `10.3390/a11040052` (`W2754517646`, `cit=371`, `2026:92`).
5. **Semantic Scholar (`DOI:10.1002/jgt.21992`):**
   - `HTTP 200`, **`32/32` (`next=None`)**; `>=2022`: `9` (all titles inspected — `2607.10629`, `2606.31815`, `2505.07268`, `2501.14450`, `2410.07060`, `2312.17140`, `2310.01066`, `2208.07199`, `10.1587/transinf.2021edp7177`).
6. **Direct `.tex` Scans of 8 Reconfiguration e-Prints (`tools/arxiv_fetch.py eprint --extract`):**
   - **`2604.24132` (*MFCS 2026*, Cardinal–Mann–Suzuki–Suzuki–Tamura–Zhou):** IS polytope 1-skeleton adjacency (connected symmetric difference, no size bound `k`); `0` hits for `Bonsma`, `1402.1587`, or `jgt.21992` (TAR/TJ mentioned only in intro background).
   - **`2312.17140`** (`0` hits), **`1804.09422`** (`0` hits), **`1406.1433`** (connectivity of `TAR_k(G)` only), **`1905.00340`** (modular-width reachability only), **`2505.07268`** (connected-component multiset reconfiguration), **`2607.10629`** (Dilworth-2 reachability, cites Bonsma 2016 only for reachability), **`2606.31815`** (TS reachability on few-$P_4$'s): **`0` prior resolutions** of shortest `k`-TAR or `TJ` on cographs.
7. **HexagonMath, Zenodo, Figshare, GitHub REST API, OEIS, `search_web`:**
   - **HexagonMath:** `1402.1587`, `jgt.21992`, `cograph reconfiguration`, `Bonsma` all `200`, **`0`**.
   - **Zenodo:** `"1402.1587"`, `"jgt.21992"`, `"cograph" AND "TAR"` all `200`, **`0`**.
   - **Figshare:** `cograph reconfiguration` -> `200`, **`[]`**; `1402.1587` & `jgt.21992` -> unrelated FPs.
   - **GitHub REST API:** `search/issues` (`"1402.1587"`, `"jgt.21992"`, `"cograph" "TAR-sequence"`) and `search/repositories` (`1402.1587`, `jgt.21992`) all `200`, **`0`**.
   - **OEIS:** `cograph+reconfiguration` -> `200`, `null`.
   - **`search_web` (`6` queries):** Ito–Nooka–Zhou `10.1587/transinf.2015fcp0010`, shortest `TJ`/`TAR`/`VC` on cographs/`P4-free`/modular-width/clique-width, NP-hard shortest reconfiguration on cographs/even-hole-free/complete multipartite, `10.1016/j.dam.2020.01.022`, `cograph` + `3-PARTITION` + reconfiguration, and `2604.24132` — **`0` prior resolutions**.

## Disclosures (Not Covered / Blocked / Unread — Carry to Gate 3)

- **OpenAlex `filter=cites:`:** `HTTP 429` until `~2026-12-21T04:40Z` — queue **`W2176718028`** (`10.1002/jgt.21992`, `49` cites vs `32` S2, `2026:6`), **`W1604387437`** (`978-3-319-12340-0_9`, `19` cites), **`W2328723768`** (`10.1587/transinf.2015fcp0010`, `27` cites), and **`W3008568895`** (`10.1016/j.dam.2020.01.022`, `25` cites) for post-`04:40Z` enumeration.
- **Rate limits / timeouts:** CrossRef `429` (`jgt.21992`, `transinf.2015fcp0010`), S2 `429` (`ARXIV:1402.1587`, `DOI:10.1587/transinf.2015fcp0010`); `task-991` killed during arXiv queries 3–4 (`vertex cover reconfiguration` / `token jumping AND cograph`) after idling >30s on arXiv throttling (Gate 3 should re-run those 2 queries).
- **Paywalled / unread full texts:** *JGT* 83(2):164–195 (2016) VoR (`10.1002/jgt.21992`), Ito–Nooka–Zhou *IEICE* 2016 full PDF (abstract checked), Ito–Kamiński–Ono–Suzuki *DAM* 2020 (`10.1016/j.dam.2020.01.022`), Nishimura 2018 survey (`10.3390/a11040052`), and 17 OA-only citers of `W2176718028`.
