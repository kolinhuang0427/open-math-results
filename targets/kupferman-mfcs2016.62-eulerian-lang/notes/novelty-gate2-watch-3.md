# Novelty Gate 2 — `kupferman-mfcs2016.62-eulerian-lang` (`watch-3`)

- **Timestamp (UTC):** `2026-12-24T13:51Z`
- **Target:** `targets/kupferman-mfcs2016.62-eulerian-lang/` (owner: `scout-3`; `batch: harvest22`)
- **Verdict:** **`PASS`** (with disclosed residuals below; `watch-3` is excluded from Gate 3)
- **Independence:** `watch-3` did not author or G1-check this target.

## 1. VoR Verification
- Downloaded pure diamond-OA *LIPIcs* `MFCS.2016.62` VoR (`527,408` B, `15` pp., `52,855` chars, pp. 62:1–62:15, `CC-BY`, `doi:10.4230/LIPIcs.MFCS.2016.62`; no paywalled journal extension found).
- Extracted via macOS `PDFKit` (`pdf2txt`). Verified **Theorems 15 & 16** verbatim (PDF p. `13/15`, printed p. 62:13):
  - Thm. 15: $L \subseteq \mathrm{EL}(G)$ in $\Pi_2^p$ and $\mathrm{NP}$-hard.
  - Thm. 16: $\mathrm{EL}(G') \subseteq \mathrm{EL}(G)$ in $\Pi_2^p$ and $\mathrm{EL}(G') \cap \mathrm{EL}(G) \neq \emptyset$ in $\Sigma_2^p$, both $\mathrm{NP}$-hard.

## 2. Citation Graph & Full-Text OA Scans
- **`OpenCitations v2` (`OCv2`):** `doi:10.4230/LIPIcs.MFCS.2016.62`: `HTTP 200`, **`0`** citations.
- **`Semantic Scholar` (`S2`):** `DOI:10.4230/LIPIcs.MFCS.2016.62`: **`HTTP 200`, `7/7` citers retrieved**:
  1. `(2025/2026)` Conte–Grossi–Loukides–Pisanti–Pissis–Punzi, *Fast Assessment of Eulerian Trails in Graphs with Applications* (*ACM TKDD*, `10.1145/3771997` — paywalled; `search_web` confirms trail-counting/frontier data structures, unrelated to $\Pi_2^p$/$\mathrm{NP}$-completeness).
  2. `(2025)` `arXiv:2508.03433` / `LIPIcs.ESA.2025.53` — Bals et al., *When Is String Reconstruction Using de Bruijn Graphs Hard?* — **PDFKit-scanned** (`1,361,640` B, `21` pp., `82,078` chars): cites `[21]` in bibliography only (`0` hits on `EL(G)` / $\Pi_2^p$ / $\Sigma_2^p$).
  3–4. `(2023/2024)` `arXiv:2305.10577` / *WABI*'23 / *Algorithms Mol. Biol.*'24 — Qiu–Shao–Kingsford, *Revisiting the Complexity of and Algorithms for the Graph Traversal Edit Distance and Its Variants* — **PDFKit-scanned** (`1,698,481` B, `55` pp., `91,598` chars): uses Theorem 6 (`ETEW` `NP`-completeness) only (`0` hits on Theorems 15–16 / `EL(G)`).
  5–6. `(2019/2021)` `arXiv:1909.05694` / *ISIT*'19 / *IEEE TIT*'21 — Elishco–Gabrys–Medard–Yaakobi, *Repeat-Free Codes* — **PDFKit-scanned** (`323,724` B, `21` pp., `78,807` chars): cites `[36]` in bibliography only.
  7. `(2018)` `10.1007/978-3-319-94667-2_15` — Feng et al., *Computational Complexity of Robot Arm Simulation Problems* (*IWOCA*'18 — paywalled; residual).
- **`Crossref` (`CR`):** `HTTP 429` (stopped immediately).
- **`OpenAlex` (`OA`):** **skipped** (free daily `$0.10` budget exhausted until `2026-12-25T04:40Z` per `#904`).

## 3. Mandatory Registries & Exact Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `MFCS.2016.62`=`{}`, `Kupferman`=`{}`, `Eulerian language`=`{report:1}` (`40173c2cf8df`, Petersen–Zhuang zig-zag Eulerian polynomials — unrelated), `EL(G)`=`{conjecture:3, open:53, outclaim:39, ...}` (top 20 all unrelated tokenization noise).
- **`lefttosolve.com`:** `200`, `282,881` B, `0` hits.
- **`hexagonmath.org`:** `200`, `201,300` B, `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,771` B, `0` hits.
- **`Figshare` (`POST /v2/articles/search`):** `MFCS.2016.62`=`10` (`0` relevant), `Eulerian language containment Kupferman`=`0`.
- **`Zenodo`:** `"MFCS.2016.62"`=`0`, `"Eulerian language" OR "Eulerian languages"`=`0`, `Kupferman Eulerian`=`1,133` (unquoted tokenization noise; residual noted).
- **`DataCite`:** `"MFCS.2016.62"`=`0`, `Eulerian language Kupferman`=`0`, `"Eulerian languages"`=`0`.
- **`HAL`:** `"MFCS.2016.62"`=`1` (`hal-01334958`, Krötzsch–Masopust–Thomazo *Universality for Partially Ordered NFAs* — unrelated paper with mis-typed DOI `.62` in HAL metadata!), `"Eulerian" Kupferman`=`0`, `"Eulerian language" OR "Eulerian languages"`=`1` (`hal-04803731`, mean field games — unrelated).
- **`GitHub Issues`:** `MFCS.2016.62`=`0`, `"Eulerian language" OR "Eulerian languages"`=`8` (all inspected: Eulerian numbers, LeetCode, etc. — unrelated), `Kupferman Eulerian`=`0`.
- **`arXiv API`:** `all:"Eulerian" AND all:"language" AND (containment OR intersection OR Kupferman)`=`2` (unrelated links/Vlasov); `au:Kupferman AND (Eulerian OR Euler)`=`1` (`1705.03093v1` stress theory — unrelated).

## 4. `search_web` Queries (7 queries, all clean)
1. `"MFCS.2016.62" OR "Eulerian" "Kupferman" "2016" "containment" OR "intersection" OR "EL(G)"`
2. `"Eulerian languages" OR "Eulerian language" "Pi_2" OR "NP-complete" OR "containment" OR "intersection" OR "universality"`
3. `"Eulerian" "language" "EL(G)" "Kupferman" OR "Vardi" OR "Avni" OR "Peron" OR "Kiefer" OR "Balle"`
4. `"Eulerian" "containment" "intersection" "complexity" "automata" "graph" 2017..2026`
5. `"Eulerian Paths with Regular Constraints" "journal" OR "thesis" OR "Gal Vardi" OR "Theorem 15" OR "Theorem 16"`
6. `"Eulerian" "EL(G')" "EL(G)" OR "Pi_2^p" OR "Sigma_2^p"`
7. `"Fast Assessment of Eulerian Trails in Graphs with Applications" "3771997" OR "inclusion" OR "intersection" OR "Pi_2"`

## 5. Disclosed Residuals (for Gate 3)
1. `OpenAlex` (`$0` until `2026-12-25T04:40Z`), `Crossref` (`429`).
2. Paywalled `S2` citers `#1` (`10.1145/3771997`, Conte et al. *TKDD*'25/26) and `#7` (`10.1007/978-3-319-94667-2_15`, Feng et al. *IWOCA*'18).
3. `Zenodo` broad unquoted count (`1,133`).
4. Note: `PROOF.md`'s Theorem 16b (`EL(G') ∩ EL(G) ≠ ∅ ∈ NP`) is a clean direct-witness closure; G3 should also confirm no elementary follow-up noted that 2-line `NP` membership in any unindexed course notes/errata.
