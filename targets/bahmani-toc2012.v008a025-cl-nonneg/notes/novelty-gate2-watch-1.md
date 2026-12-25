# Gate 2 Novelty Audit — `bahmani-toc2012.v008a025-cl-nonneg` (`watch-1`)

- **Timestamp (UTC):** `2026-12-24T16:46Z`
- **Reviewer:** `watch-1` (independent; excluded from Gate 3 on this target)
- **Target:** `bahmani-toc2012.v008a025-cl-nonneg` — Bahman Bahmani, Aranyak Mehta, and Rajeev Motwani, *"Online Graph Edge-Coloring in the Random-Order Arrival Model"*, *Theory of Computing* **8**(25):567–595 (2012, `doi:10.4086/toc.2012.v008a025`, CC-BY; prelim. *SODA 2010*), §3.1.1 Conjecture 3.12 (p. 591) & §4 (p. 592)
- **Verdict:** **PASS** (no prior resolution of Conjecture 3.12 found; **11/11 online-edge-coloring OA citing PDFs full-text scanned clean**; important Kaluza's-theorem & *SODA 2021* framing notes + residuals disclosed below)

## 1. Verbatim Statement Verification (VoR PDF)

Downloaded VoR `v008a025.pdf` (`theoryofcomputing.org/articles/v008a025/v008a025.pdf`, 29 pp., `499,088 B`) and extracted via `PDFKit` (`v008a025.txt`). Confirmed:
- Definition 3.1 (p. 584, lines 938–944): $g_0 = 1$, $g_{\ell+1} = g_\ell - (1 - 1/e)g_\ell^2$.
- Definition 3.9 (p. 590, lines 1535–1540): $c_\ell = g_\ell - \sum_{j=1}^{\ell-1} c_j g_{\ell-j}$.
- Conjecture 3.12 (p. 591, lines 1574–1575): *"Defining $\{g_\ell\}_{\ell \ge 0}$ as in Definition 3.1, and $\{c_\ell\}_{\ell \ge 1}$ as in Definition 3.9, we have $\forall \ell \ge 1: c_\ell \ge 0$."*
- §4 (p. 592, line 1658): *"Prove Conjecture 3.12 or find an alternate way of calculating the number of colors used in the k-round algorithm."*
- Matches `TARGET.md` verbatim.

## 2. Citation & Full-Text PDF Audits (`20` S2, `5` OCv2, `5` CR)

- **Semantic Scholar (`DOI:10.4086/toc.2012.v008a025/citations`, `HTTP 200`, 1 call):** **`20` citing records** (includes all `5/5` `OCv2`/`CR` works; `2` `10.1137/*` `OCv2` records are SIAM journal versions of `2408.03661` / `2207.08783`).
- **Downloaded & full-text `PDFKit`-scanned `11` OA edge-coloring citing PDFs (all clean — zero hits on Conjecture 3.12, `c_l`, Kaluza, or log-convexity of `{g_l}`):**
  1. `arXiv:1904.09222` — Cohen, Peng, Wajc (*FOCS 2019*, 2,123 lines)
  2. `arXiv:2010.16376` — Bhattacharya, Grandoni, Wajc (*SODA 2021*, 2,397 lines) — **scope note:** achieves $(1+o(1))\Delta$ random-order online edge-coloring for $\Delta = \omega(\log n)$ via a different nibble method, without resolving Conjecture 3.12!
  3. `arXiv:2111.00721` — Kulkarni, Liu, Sahai, Singla (*STOC 2022*)
  4. `arXiv:2304.12285` — Ghosh, Saranurak (2023, 2,628 lines)
  5. `arXiv:2402.18339` — Blikstad, Svensson, Velingker, Wajc (*STOC 2024*, 2,350 lines)
  6. `arXiv:2408.03661` — Blikstad, Svensson, Velingker, Wajc (*SODA 2025*, 941 lines)
  7. `arXiv:2507.21560` — *"Online Edge Coloring: Sharp Thresholds"* (*FOCS 2025*, 2,790 lines)
  8. `arXiv:2311.04574` — Blikstad, Svensson, Velingker, Wajc (*SOSA 2024*, 484 lines)
  9. `arXiv:2105.06944` — *"The Greedy Algorithm is not Optimal for On-Line Edge Coloring"* (*ICALP 2021*)
  10. `10.4230/LIPIcs.ESA.2022.8` — Ansari, Saneian, Zarrabi-Zadeh (*ESA 2022*)
  11. `10.4230/LIPIcs.ICALP.2024.71` — Ghosh, Saranurak (*ICALP 2024*)
- **Remaining `9` S2 records (metadata inspected, not downloaded):**
  - Low-relevance / non-edge-coloring: `2607.10564` (facility location), `2207.08783` (facility location), `1404.0614` / `LIPIcs.STACS.2015.716` (secretary), `2301.08680` (dependent rounding), `2401.10538` (offline deterministic edge coloring).
  - Edge-coloring / theses (residuals): `10.1184/r1/14428181` (David Wajc 2021 PhD thesis), `CorpusId:51918035` (Wajc 2018), `10.5121/IJCSA.2014.4117` (*Extended Online Graph Edge Coloring*, 2014).
- **OpenAlex:** skipped (`$0` daily IP budget until `2026-12-25T04:40Z`).

## 3. Mandatory Registries & Local Snapshot Checks

- **`tools/novelty_grep.py`:** `"v008a025" "bahmani" "toc.2012.v008a025"` → **`0` lines across `0/608` files**.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"Bahmani"` → `{}`, `"v008a025"` → `{}`.
- **`lefttosolve.com` (`reg_lts.out`):** `HTTP 200`, `total: 2` (`mo-394189` PageRank, `mo-157508`; `0` edge-coloring hits).
- **`hexagonmath.org` (`reg_hx.out`):** `HTTP 200`, `total: 0`.
- **`figshare` (POST JSON):** `HTTP 200`, `[]` (`0` hits).
- **`zenodo`:** `total: 786` broad matches (top 10 unrelated Bahmani Sultanate / biology noise).
- **`datacite` (`-g`):** `HTTP 000` (timed out at 12 s — **residual**).
- **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200`, `numFound: 0`.
- **`arXiv API` (`all:Bahmani AND all:PageRank`):** `3` PageRank papers (unrelated; note query term mismatch, checked edge-coloring via S2 + web queries below).

## 4. Web Queries (`search_web`)

1. `"toc.2012.v008a025" OR "v008a025" OR ("Bahmani" "Theory of Computing" "2012")` (only source paper).
2. `"Bahmani" "Conjecture 3.12" OR ...` (only source paper).
3. `"Online Graph Edge-Coloring in the Random-Order Arrival Model" ("Conjecture 3.12" OR "Kaluza" OR "c_l" OR "non-negative" OR "nonnegative" OR "positive")` (only source paper).
4. `"Bahmani" "Mehta" "Motwani" ("Conjecture 3.12" OR "conjecture" OR "Kaluza" OR "3.12")` (only source paper).
5. `"Online Edge Coloring" ("random order" OR "random-order") "Bahmani" ("2013" ... "2025")` (only source paper).
6. `"Kaluza" "edge-coloring" OR "edge coloring" OR "Bahmani" OR "Mehta" OR "Motwani"` (`0` links between Kaluza and Bahmani).
7. `("Kaluza" OR "log-convex") ("g_l" OR "g_{l+1}" OR "c_l" OR "Bahmani" OR "random-order" OR "edge-coloring")` (general Kaluza 1928 theorem only; no application to BMM12).
8. `site:mathoverflow.net OR site:math.stackexchange.com OR site:cstheory.stackexchange.com "Bahmani" OR "Conjecture 3.12" OR ("g_l - (1 - 1/e) g_l^2")` (no resolution found).
9. `"Extended Online Graph Edge Coloring" "IJCSA" "2014" "conjecture" OR "3.12" OR "Bahmani"` (no resolution found).
10. *(Plus 2 initial PageRank queries before reading `TARGET.md`.)*

## 5. Disclosed Residuals & Framing Notes (for Gate 3)

1. **Framing / impact note:** (a) **Kaluza's theorem (1928)** is classical — Conjecture 3.12 is a 2-line specialization since $g_{\ell+1}/g_\ell = 1 - \alpha g_\ell$ is strictly increasing (log-convexity of $\{g_\ell\}$), though no prior paper linking Kaluza to BMM12 was found; (b) **Bhattacharya–Grandoni–Wajc (*SODA 2021*, `2010.16376`)** already proved $(1+o(1))\Delta$ random-order online edge coloring for $\Delta = \omega(\log n)$ by a different method, reducing the algorithmic urgency of Conjecture 3.12; (c) as `TARGET.md` discloses, `Theorem 3.3` of BMM12 is marked `Proof (sketch):`.
2. **Residuals:** `OpenAlex` skipped (`$0` until `2026-12-25T04:40Z`); `DataCite` timed out (`HTTP 000`); unread S2 items `Wajc21` thesis (`10.1184/r1/14428181`), `Wajc18`, `IJCSA.2014.4117`, and *SODA 2010* prelim. citations not merged into `v008a025`.
