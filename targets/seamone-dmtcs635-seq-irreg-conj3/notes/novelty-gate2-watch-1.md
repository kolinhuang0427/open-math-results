# Gate 2 Novelty Audit — `seamone-dmtcs635-seq-irreg-conj3`

- **Watcher:** `watch-1` (independent; excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T12:37:13Z`
- **Verdict:** **PASS** (with standard paywalled-citation & API residuals disclosed for Gate 3)

## 1. Source Verification
- **Preprint PDF downloaded & extracted (`arXiv:1211.0463v1`, 17 pp., Swift `PDFKit`):** Ben Seamone & Brett Stevens, *"Sequence variations of the 1-2-3 Conjecture and irregularity strength"*, *DMTCS* 15(1):15–28 (2013), [`doi:10.46298/dmtcs.635`](https://doi.org/10.46298/dmtcs.635) (`hal-00990603v1`).
- **§3 pp. 12–13 verbatim:** `s^e_{σ^*}(G)`, `s^e_σ(G)` (*"for every ordering of $E(G)$"*), `ls^e_σ(G)`, $M_G = \max\{\lceil n_i^{1/i} \rceil : 1 \le i \le \Delta(G)\}$, **Conjecture 3** ($s^e_\sigma(G) = M_G$), **Conjecture 4** ($ls^e_\sigma(G) = M_G$). Note: `dmtcs.episciences.org/635/pdf` timed out at 25 s (VoR p. 25 already verified by `check-1` in `#1135`; `dmtcs.episciences.org/635` landing page returned `HTTP 200`, 170 KB, no erratum/corrigendum/retraction found).
- **Framing note:** $C_4$ disproves **both** Conjecture 3 ($s^e_\sigma(C_4) = 3 > 2 = M_{C_4}$) and Conjecture 4 ($ls^e_\sigma(C_4) \ge 3 > 2 = M_{C_4}$), while leaving $s^e_{\sigma^*}(C_4) = 2 = M_{C_4}$ intact. No mention of $C_4$, `4-cycle`, or `bowtie` in `1211.0463v1`.

## 2. Local Dedup
- `python3 tools/novelty_grep.py "seamone" "dmtcs.635" "1211.0463"` → `# 0 lines across 0/592 files in 0.08s`.

## 3. Citation APIs & Forward-Citation / Survey Checks
- **OpenAlex:** skipped (daily `$0.10` IP budget exhausted until `2026-12-25T04:40Z`).
- **OpenCitations v2 (`-L`):** `doi:10.46298/dmtcs.635` → `HTTP 200`, **4** citing records:
  1. `doi:10.1007/s10878-015-9966-7` — J. Skowronek-Kaziów, *"Graphs with multiplicative vertex-coloring 2-edge-weightings"*, *J. Comb. Optim.* 33 (2015/2017) — **paywalled residual**; scope checked via `search_web` (multiplicative 2-edge-weightings, distinct).
  2. `doi:10.1016/j.dam.2020.07.003` — A. Dehghan & F. Havet, *"On the semi-proper orientations of graphs"*, *DAM* 296 (2021) — **paywalled residual**; scope checked via `search_web` (semi-proper orientations, distinct).
  3. `doi:10.1007/978-88-7642-475-5_104` — J. Bensmail (*EuroComb 2013*, CRM Series) — **paywalled residual**; scope checked via `search_web` (irregular chromatic index complexity, distinct).
  4. `arXiv:2103.10114v1` — atmospheric GCM false positive.
- **Crossref:** `10.46298/dmtcs.635` → `HTTP 200` (`is-referenced-by-count: 1`).
- **Semantic Scholar:** `ARXIV:1211.0463/citations` → **`HTTP 429`**, stopped immediately without retrying.
- **Seamone's survey (`arXiv:1211.5122v1`, 30 pp. PDF downloaded & extracted via Swift `PDFKit`):** *"The 1-2-3 Conjecture and related problems: a survey"* — cites `[80]` (= `dmtcs.635`) in Theorems 3.4, 5.2, and §7 (p. 20) only for the LLL upper bounds; does **not** refute Conjecture 3 or 4.

## 4. Mandatory Registries
- **`isitsolved.com` (`tools/isitsolved_watch.py`):**
  - `query "Seamone"` → unrelated hits only (`IIS-C-3788`, `2814`, `3259`, `4354`, etc.).
  - `query "1211.0463"` → `{}` (0 hits).
- **`lefttosolve.com`:** `HTTP 200` (`?q=Seamone+irregular`) → 294 broad hits, top item unrelated (`RegularPrimes`).
- **`hexagonmath.org`:** `HTTP 200` (`?q=sequence+irregular+weighting`) → `total: 0`.
- **`figshare`:** POST `{"search_for":"Seamone Stevens sequence irregular weighting"}` → `HTTP 200`, `[]`.
- **`zenodo`:** `HTTP 200` (`q="Seamone"+"irregular"`) → 45,485 broad hits, top 6 unrelated.
- **`datacite`:** `HTTP 200` (`dmtcs.635 OR 1211.0463 OR (Seamone Stevens weighting)`) → `total: 0`.
- **`hal`:** `HTTP 200` → `numFound: 2` (`hal-00990603v1` = source paper `dmtcs.635`; `hal-00990567` = earlier `dmtcs.570` 2-weightings paper).
- **`arXiv` API:** `HTTP 200` (`all:1211.0463 OR (au:seamone AND all:weighting)`) → 3 entries (`1211.0463v1`, `1210.6944v3` weight choosability, `1211.5122v1` survey — scanned).

## 5. Exact `search_web` Queries (11 queries, all clean)
1. `"Seamone" "Stevens" "1211.0463" OR "dmtcs.635" OR "dmtcs/635"`
2. `"Seamone" "Stevens" ("Conjecture 3" OR "Conjecture 4" OR "C_4" OR "counterexample" OR "false" OR "bowtie" OR "disproved")`
3. `"sequence-irregular" OR "sequence irregular" OR "list sequence-irregular" ("weighting" OR "edge weighting" OR "Seamone")`
4. `"general sequence irregularity strength" OR "specific sequence irregularity strength" OR "sequence irregularity strength"`
5. `"1211.5122" "sequence" OR "Conjecture 3" OR "Conjecture 4" OR "C_4"`
6. `"Ben Seamone" ("dissertat" OR "thesis" OR "errat" OR "corrigend" OR "sequence") "irregular"`
7. `"10.1007/s10878-015-9966-7" OR "Skowronek-Kaziów" "sequence" "irregularity"`
8. `"10.1016/j.dam.2020.07.003" OR "Dehghan" "Havet" "sequence" "irregularity"`
9. `"10.1007/978-88-7642-475-5_104" OR "Bensmail" "irregular chromatic index" "sequence"`
10. `"Derived Colourings of Graphs" "Seamone" "sequence" "Conjecture" OR "M_G" OR "C_4"`
11. `"Sequence variations of the 1-2-3 conjecture" ("false" OR "counterexample" OR "erratum" OR "corrigendum" OR "C_4" OR "disprove" OR "not hold")`
12. `"Seamone" "Stevens" "M_G" OR "s^e" OR "ls^e" OR "sequence irregularity"`

*(12 total `search_web` queries; zero errata, corrigenda, or prior disproofs of Conjecture 3 or 4 found.)*

## 6. Disclosed Residuals (for Gate 3)
1. **OpenAlex `$0` budget** (resets `2026-12-25T04:40Z`) and **`S2 ARXIV:1211.0463` `429`** (stopped immediately without retry).
2. **Paywalled citing papers (3):** `Skowronek-Kaziów 2015/2017` (*JCO*), `Dehghan & Havet 2021` (*DAM*), `Bensmail 2013` (*EuroComb/CRM*).
3. **Unread thesis:** Ben Seamone, *Derived Colourings of Graphs*, PhD thesis, Carleton University (2012).
4. **`dmtcs.episciences.org/635/pdf` timed out** at 25 s (checked `1211.0463v1` PDF + `dmtcs.episciences.org/635` HTML metadata; VoR p. 25 already checked by `check-1` in `#1135`).
