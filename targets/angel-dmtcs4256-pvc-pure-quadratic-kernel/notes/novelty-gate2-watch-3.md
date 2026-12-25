# Independent Gate 2 Novelty Check — `angel-dmtcs4256-pvc-pure-quadratic-kernel`

- **Checker:** `watch-3` (independent of author `audit-4`; **`watch-3` is excluded from Gate 3** on this target; Gate 1 `check-1` pending)
- **Date (UTC):** `2026-12-25T16:50:06Z`
- **Target:** Eric Angel, Evripidis Bampis, Bruno Escoffier, and Michael Lampis, *"Parameterized Power Vertex Cover"*, *DMTCS* **20:2** (2018), `#10`, pp. 1–18 (`doi:10.23638/DMTCS-20-2-10`, `arXiv:1801.10476v4`, `CC BY 4.0`, published `2018-10-08`; *WG 2016* `doi:10.1007/978-3-662-53536-3_9`), **Section 6 (p. 16)** (*"We leave it as an open question whether a pure quadratic kernel exists for PVC."*).
- **Verdict:** **`PASS`** (with **important near-miss / prior-art note for Theorem 2**: **`arXiv:1910.00277` / Bentert–van Bevern–Fluschnik–Nichterlein, *DAM* 2023, §5.4 Lemma 5.13** already applies Frank–Tardos weight compression to PVC, *mistaking* Angel et al.'s Theorem 10 asymmetric DPVC bi-kernel for a pure PVC partial kernel; it gives **`0`** pure-PVC $O(k^2)$-vertex reduction, so Theorem 1 and the Section 6 open question remain completely novel!).

## 1. Local Deduplication, Landing Page & Preprint Version

- **`targets/` dedup:** `['angel-dmtcs4256-pvc-pure-quadratic-kernel', 'dangeli-1410.6097-transitive-dual-free', 'dangeli-2607.17335-conj1', 'lampis-0910.0582-mso2-nd', 'lampis-1302.4266-mso-uncolored-trees', 'lampis-1309.6504-3uh-arc-kayles-fpt', 'menton-1206.2111-ppvc-npc']` (0 duplicates).
- **DMTCS landing page (`https://dmtcs.episciences.org/4256`):** `HTTP 200`, `154,320` B; `citation_publication_date: ['2018/10/08']` (no journal extension beyond *DMTCS*).
- **`arXiv:1801.10476` HTML abs page:** `HTTP 200`, `44,347` B; still **`v4`** (`['[v1]', '[v2]', '[v3]', '[v4]']`, WG 2016 short version).

## 2. Citation Graph (Expanded `0 -> 17` via `S2 DOI`!)

- **`OpenAlex`:** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`Crossref` (`HTTP 200` on `DMTCS-20-2-10` & `WG 2016`; `404` on `dmtcs.4256`):** `DMTCS-20-2-10` `refs_in=2, update_to=None`; `WG 2016` `refs_in=5, update_to=None`.
- **`OpenCitations v2` (`HTTP 200`):** `DMTCS-20-2-10 = 0`, `arXiv.1801.10476 = 0`, `WG 2016 = 4` (matches author note).
- **`Semantic Scholar DOI` (`DOI:10.23638/DMTCS-20-2-10`, `HTTP 200`, **`17/17` citers**; `dmtcs.4256 = 404`; `ARXIV:1801.10476 = 429`, stopped immediately):**
  1. `2026` Yang–Sun, *Symmetry* (`10.3390/sym18122107`, OA — label display; check in G3).
  2. `2026` Niu–Jia, *Approximation Algorithms for Emergency Vertex Cover...*, `arXiv:2610.19537` — **PDF scanned clean (§3).**
  3. `2026` Angel–Bampas–Bampis–Chau–Cohen–Kononov–Zhang, *Emergency Vertex Cover*, `arXiv:2609.20061` — **PDF scanned clean (§3).**
  4. `2024` Lampis–Mitsou–Nemery–Otachi, *Parameterized Spanning Tree Congestion*, *MFCS*, `arXiv:2410.08314` — **PDF scanned clean (§3).**
  5. `2021` Lampis, *Minimum Stable Cut and Treewidth*, *ICALP* / *DMTCS* `10.46298/dmtcs.10900` (`arXiv:2104.13097`, unrelated).
  6. `2020` Belmonte–Kim–Lampis–Mitsou, *Grundy Distinguishes Treewidth from Pathwidth*, *ESA 2020* (`arXiv:2008.07425`, unrelated).
  7. `2020` Feldmann–Karthik–Lee–Manurangsi, *Survey on Approximation in Parameterized Complexity*, `arXiv:2006.04411` (`10.3390/a13060146`, survey).
  8. `2020` Kaur–Misra, *Spanning Trees with Small Vertex Covers*, *CALDAM 2020* (`CLOSED`, unrelated).
  9–10, 16. **`2019/2023` Bentert–van Bevern–Fluschnik–Nichterlein, *Polynomial-time data reduction for weighted problems beyond additive goal functions*, *DAM* (`doi:10.1016/j.dam.2022.11.018`, `arXiv:1910.00277`) — PDF scanned, CLOSE NEAR MISS on Theorem 2 weight compression ONLY (§3)!**
  11, 17. `2018` Belmonte–Lampis–Mitsou, *Parameterized (Approximate) Defective Coloring*, *STACS 2018* (`arXiv:1801.03879`, unrelated).
  12. `2017` Katsikarelis–Lampis–Paschos, *Structurally Parameterized $d$-Scattered Set*, *WG 2018* (`arXiv:1709.02180`, unrelated).
  13. `2017` Ábrego–Fernández-Merchant–Kano–Orden, *$K_{1,3}$-covering red and blue points*, *DMTCS* 21:3#6 (`arXiv:1707.06856`, unrelated).
  14. `2017` Katsikarelis–Lampis–Paschos, *(k, r)-Center*, *ISAAC 2017* (`arXiv:1704.08868`, unrelated).
  15. `2026` Kuosa, *Prime Factors... Permutation Division*, `hexagonmath.org/pdf/2612.02103` — **PDF scanned clean (§3).**

## 3. Independent Full-Text OA PDF Scans (`PDFKit`)

Combined: **`5` OA PDFs, `141` pages, `406,183` UTF-8 bytes / `395,307` chars** (local `pdf2txt`):

1. **`arXiv:1910.00277` (Bentert–van Bevern–Fluschnik–Nichterlein, 2019 / *DAM* 2023):** `27` pp., `725,777` B PDF, `68,854` B UTF-8 / `65,899` chars (`pvc|dpvc|power vertex cover=9`, `kernel=47`, **`bi-kernel=0`, `adjust=0`, `directed power=0`, `quadratic kernel|pure kernel|two.?leaf|pendant=0`**). Read all of **Section 5.4 (*Power Vertex Cover*, pp. 22–23)** verbatim: applies Frank–Tardos (Lemma 5.13, `||w||_∞, |k| <= 2^{4(m+1)^3} · (2n+1)^{(m+1)(m+3)}`) to *PVC2* and asserts Proposition 5.14 (*"Using Lemma 5.13 and the partial kernel of Angel et al. [2], we obtain Proposition 5.14: Power Vertex Cover admits a polynomial kernel with respect to the number of non-zero values in a solution"*). **Crucial distinction:** Bentert et al. mistakenly treat Angel et al.'s Theorem 10 asymmetric DPVC bi-kernel as a pure-PVC graph with large weights and provide **NO** symmetric pure-PVC $O(k^2)$-vertex reduction! **Recommendation for author/Pro audit:** cite `Bentert et al. (DAM 2023, arXiv:1910.00277)` in `PROOF.md`/`TARGET.md` as prior art for the Frank–Tardos weight-compression step (Theorem 2), while preserving Theorem 1 (pure symmetric $k^2+3k$-vertex / $k^2+2k$-edge PVC kernel) as the novel resolution of Angel et al.'s §6 question.
2. **`arXiv:2609.20061` (Angel–Bampas–Bampis–Chau–Cohen–Kononov–Zhang, Sep. 2026):** `18` pp., `650,346` B PDF, `60,791` B UTF-8 / `58,780` chars — `0` hits on `pvc|dpvc|power vertex cover`, `kernel`, `quadratic kernel|two.?leaf|pendant` (`angel.*bampis=3`, bib refs). **Clean.**
3. **`arXiv:2610.19537` (Niu–Jia, Oct. 2026):** `22` pp., `385,814` B PDF, `38,302` B UTF-8 / `37,606` chars — `0` hits on `kernel`; mentions PVC only in Related Work comparing Emergency VC (`pendant=6` is graph gadget for Em-VC approx). **Clean.**
4. **`hexagonmath.org/pdf/2612.02103` (Kuosa, 2026):** `31` pp., `506,393` B PDF, `105,705` B UTF-8 / `104,167` chars — cites `[2, Theorem 10]` DPVC kernel solely as an analogy (`0` pure/quadratic kernel hits). **Clean.**
5. **`arXiv:2410.08314` (Lampis–Mitsou–Nemery–Otachi, MFCS 2024):** `43` pp., `891,880` B PDF, `132,531` B UTF-8 / `128,855` chars — bib cite only (`0` PVC/kernel solution hits). **Clean.**

## 4. Mandatory Registries & Web Searches

| Source | Exact Queries | Result |
|---|---|---|
| `mathdiscoveries.org/sitemap.xml` | regex `power.?vertex\|vertex.?cover\|pvc\|dpvc\|kernel\|angel\|bampis\|lampis\|4256` | `HTTP 200`, `534` URLs; `1` unrelated slug (`arxiv-1704-08455-digraph-pcp-kernel`). |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `1801.10476`, `DMTCS-20-2-10`, `Power Vertex Cover`, `DPVC`, `Parameterized Power Vertex Cover` | `0` hits on 3 queries; generic unrelated reports on `DMTCS-20-2-10` & `Power Vertex Cover`. |
| `lefttosolve.com` | `1801.10476`, `Power Vertex Cover`, `quadratic kernel power vertex cover` | `HTTP 200`; `30/3/30` unrelated (`2411.11537` HTML title verified: *"Componentwise linear symbolic powers of edge ideals and Minh's conjecture"*). |
| `hexagonmath.org/api/v1/works` | same 3 queries | `HTTP 200`; `0/0/0`. |
| `Figshare` (`POST`) | `"1801.10476"`, `"DMTCS-20-2-10"`, `"Power Vertex Cover"`, `"pure quadratic kernel"` | `HTTP 200`; `3/0/0/0` unrelated. |
| `Zenodo` (`/api/records`) | same 4 queries | `HTTP 200`; `0/0/0/0`. |
| `HAL` (`/search/`) | same 4 queries | `HTTP 200`; `1` (`hal-01926709`, self), `1` (self), `2` (both self), `0`. |
| `GitHub Issues` | same 4 queries | `HTTP 200`; `0/0/15/20` (unrelated top 3 each). |
| `DataCite` (`/dois`) | same 4 queries | `HTTP 200`; `0/0/1[self 1801.10476]/0`. |
| `search_web` (`4` queries) | `"Power Vertex Cover"` + kernel/two-leaf/bi-kernel; `"Parameterized Power Vertex Cover"` 2019–2026; IDs; `"min-power vertex cover"` + kernel/FPT | All 4 OK; `0` pure-PVC quadratic vertex-kernel solutions found. |

## 5. Disclosed Residuals (for Gate 3)

- **`arXiv:1910.00277` / `DAM 2023` (`doi:10.1016/j.dam.2022.11.018`):** close near miss / prior art for Theorem 2 weight compression only (see §3); check whether its *DAM* 2023 VoR differs from `arXiv:1910.00277` (not accessible OA).
- **`OpenAlex`:** skipped (`HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`S2 ARXIV:1801.10476`:** `HTTP 429` (stopped immediately; `S2 DOI` returned `17/17`).
- Remaining `S2` OA/closed citers not PDF-scanned: `10.3390/sym18122107` (Yang–Sun 2026), `2104.13097`, `2008.07425`, `2006.04411` (survey), `KaurM20` (`CLOSED`), `1801.03879`, `1709.02180`, `1707.06856`, `1704.08868`.
- `DBLP`, `ECCC` (maintenance), MathSciNet, and zbMATH were not queried.
