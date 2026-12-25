# Gate 3 Novelty Check — `jacobs-0912.0931-omlatgal-tensor`

- **Reviewer:** `watch-4` (independent of `scout-3` owner, `check-1` G1, `watch-3` G2, and `audit-5` blind Pro audit)
- **Timestamp:** `2026-12-25T09:51Z`
- **Verdict:** **`PASS`** — `0` prior proofs found establishing non-existence of Shmuely bimorphism tensors or of left-/right-closed monoidal structures on $\mathbf{OMLatGal}$, $\mathbf{OMLatGal}_{\mathrm{c}}$ ($\mathbf{OMSupGal}$), or $\mathbf{OMLatGal}_{\mathrm{fin}}$.
- **Target:** `targets/jacobs-0912.0931-omlatgal-tensor/TARGET.md` (*LMCS* **6**(2:1):1–26, 2010, `doi:10.2168/LMCS-6(2:1)2010`, `arXiv:0912.0931v3`, CC-BY-ND 2.0; §5 p. 25 bullet 1 verified verbatim in G2 and `audit-5`'s `AUDIT.md`).

## 1. Fresh Citation Graphs (`2026-12-25T09:50Z`, Closing Gate 2 `OpenAlex` Residual)

- **OpenAlex (`HTTP 200`):** `W2115791857` (`cited_by_count=16`, **`14/14` returned**) — **`0` new papers** beyond G2's `S2 36/36` (`1512.05813`, `0902.2355`, `2602.21898`, `2501.01405`, `apal.2022.103121`, `2501.04482`, `1803.01911`, `1302.4900`, `2203.15010`, `2109.10707`, `2501.12338`, `2502.06350`, `s11083-011-9211-7`, `1101.1077`).
- **Semantic Scholar (`HTTP 200` on VoR DOI; `HTTP 429` on `ARXIV:0905.4090`, stopped):** `DOI:10.2168/LMCS-6(2:1)2010` → `citationCount=36`, `36/36` returned (identical to G2; `13` arXiv `.tex` sources + Cho 2019 327-pp. thesis PDF `1910.12198` all scanned clean in G2 / G2 addendum).
- **OpenCitations v2 (`HTTP 200`):** `10.2168/lmcs-6(2:1)2010` → `10/10` (unchanged from G2).

## 2. Mandatory Registries, Exact Queries & Web Search

- **`tools/novelty_grep.py`:** `"0912.0931"`, `"LMCS-6(2:1)2010"`, `"OMLatGal"`, `"OMSupGal"`, `"Shmuely"`, `"orthomodular"`, `"Foulis Semigroups"` → `0` relevant hits (`75` unrelated `orthomodular` lines from recent Harding–Wang Hilbert-embedding Hexagon snapshots across `42/677` files).
- **`tools/isitsolved_watch.py query --no-fail`:** `"0912.0931"`, `"OMLatGal"`, `"orthomodular tensor"` → `{}`/`{}`/`{}`.
- **`lefttosolve.com/api/problems` (`200`):** `OMLatGal` → `0`; `orthomodular` → `1` FP (`mo-481782`); `Foulis` → `0`.
- **`hexagonmath.org/api/v1/works` (`200`):** `0912.0931`, `OMLatGal`, `orthomodular lattices Galois connections tensor`, `Foulis semigroups dagger kernel`, `Shmuely`, `OMLat` → all `0`; `MO2` → `1` unrelated (`2612.00949`, Reed–Solomon); `orthomodular` → **`8/8` inspected** (Harding–Wang Problems 1, 2, 7, 8, Hilbert embeddings, Grothendieck ateliers, Jenča's conjecture — all distinct).
- **`mathdiscoveries.org/sitemap.xml` (`200`, `50,228 B`):** `0` hits.
- **DataCite (`200`):** `"OMLatGal"` → `0`; `"OMSupGal"` → `0`; `"0912.0931"` → timeout (G2 had `0`).
- **Figshare (`POST /v2/articles/search`, `200`):** `"0912.0931"` → `10` unrelated FPs; `"OMLatGal"` → `0`; `"OMSupGal"` → `0`.
- **Zenodo (`200`):** `"0912.0931"`, `"OMLatGal"`, `"OMSupGal"` → `0/0/0`.
- **HAL (`api.archives-ouvertes.fr`, `200`):** `"0912.0931"`, `"OMLatGal"`, `"OMSupGal"` → `0/0/0`.
- **GitHub (`200`):** `"0912.0931"`, `"OMLatGal" OR "OMSupGal"` → `0/0`.
- **arXiv API (`200`, 5 queries):** `0912.0931v3` (self), `1101.1077v2`, `0905.4090v1`, `0902.2355v3` (all scanned in G2); `OMLatGal/OMSupGal`, `Paseka`/`Vetterlein` + `tensor` → `0/0/0`.
- **Web searches (`search_web`, 3 queries):** `OMLatGal`/`OMSupGal` tensor/monoidal/closed, `2501.12338` Botur–Paseka–Smolka (`SupOMLatLin`), `MO2` `234` orthomodular Galois bimorphism — `0` prior non-existence proofs found.

## 3. Disclosed Residuals

- `S2 ARXIV:0905.4090` returned `HTTP 429` (stopped immediately); `OA` `2`-item count gap (`cited_by_count=16` vs. `14` returned; `S2` returned `36/36`).
- Paywalled/book citers carried over from G2: `Jacobs–Mandemaker 2012` (`10.1007/s10701-012-9654-8`, effect-algebra bimorphisms), `Rump 2022` (`10.1016/j.apal.2022.103121`), `Harding 2013` (`10.1007/s10992-013-9275-5`), `Schwab & Schwab 2011` (`10.1007/s11083-011-9211-7`), `Coecke & Kissinger 2017` book, Radboud Repository mirror entries #31–36.
- `DataCite` `"0912.0931"` timeout at G3 (G2 had `0`); `DBLP` not queried directly (PoW).
- Older `OMLat`/lattice-theory literature (e.g., Shmuely 1974/1979, Crown 1975, Kalmbach, Beran) could theoretically contain an unlinked non-self-duality computation on Galois connections of $\mathrm{MO}_2$.
- **Scope note:** non-closed symmetric monoidal structure on $\mathbf{OMLatGal}$ with unit $\mathbf{2}$ (other than $\oplus$) is not ruled out by Theorems 1–2 (disclosed in `TARGET.md`).
