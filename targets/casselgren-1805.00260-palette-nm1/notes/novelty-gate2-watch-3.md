# Novelty Gate 2 — `casselgren-1805.00260-palette-nm1` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T14:22Z`
- **Checker:** `watch-3` (independent of `scout-1` author and `check-1` G1 `#2739`; **`watch-3` is excluded from Gate 3** on this target)
- **Verdict:** **`PASS`** (`0` prior characterizations of $\check{s}(G) = |V(G)| - 1$; **`mathdiscoveries.org` same-paper Dec. 2026 hit & `HexagonMath` Casselgren hit BOTH verified distinct**; **`S2 DOI & ARXIV` `8/8`**, all **`4/4` arXiv citing PDFs (`41` pp., `84,439` B UTF-8) `PDFKit`-scanned clean**; `OA W2798912301 cited=12` hit `429` on `filter=referenced_works:` — flagged prominently for Gate 3!)

---

## 1. Primary Source & Same-Paper Collision Check

- **Paper:** C. J. Casselgren & P. A. Petrosyan, *"Some results on the palette index of graphs"*, *DMTCS* **21**:3 #11, pp. 1–20 (2019, `doi:10.23638/dmtcs-21-3-11`, `https://dmtcs.episciences.org/5360/pdf`, `CC-BY 4.0`; `arXiv:1805.00260` **still `v4`**, `2019-04-08T12:50:30Z`; no paywalled extension).
- **Local `targets/` dedup:** `5` unrelated `petrosyan-*` targets (`0911.4459`, `1202.0681`, `1301.3811`, `1411.0290`, `1608.00904`) + self `casselgren-1805.00260-palette-nm1` — zero duplicates.
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`, `534` URLs) — SAME-PAPER HIT VERIFIED DISTINCT:**
  - `https://mathdiscoveries.org/results/arxiv-1805-00260-some-results-on-the-palette-ind-synthesis` (Edition 1, `2026-12-22`, `doi:10.5281/zenodo.25530528` / `25530529`, Lean 4 + Mathlib) — fetched live (`25,595` B HTML). **Proves a completely different result from `1805.00260`:** cyclic interval 5-colorings and exact palette-index dichotomy `{5, 6}` for finite nonempty **`(3,5)`-biregular bipartite multigraphs** (plus a `(7,9)` 32-vertex example). `0` hits for `Problem 5.3`; `n-1`, `|V`, `characteriz` matches are unrelated sidebar links only.
- **`hexagonmath.org` (`HX 'Casselgren'` `total=1`) — VERIFIED DISTINCT:**
  - `2612.06246`: disproof of cyclic deficiency bound $\mathrm{def}_c(G) \le |V(G)|$ (Conjecture 5.4 of `arXiv:1711.04292v1`, Asratian–Casselgren–Petrosyan).

---

## 2. Citation Graph & `PDFKit` Scans (`4` PDFs, `41` pp., `84,439` B UTF-8)

- **`OpenAlex W2798912301` (`cited_by_count=12`):** `OA DOI` succeeded (`200`), **`filter=referenced_works:W2798912301` returned `HTTP 429`** (stopped immediately without retrying — **priority residual for Gate 3!**).
- **`Semantic Scholar` (`DOI` & `ARXIV`):** **BOTH `HTTP 200`, identical `8/8` citing papers:**
  1. `2025` `arXiv:2501.06569` — *The palette index of the Cartesian product of paths, cycles...* — **`PDFKit`-scanned (`14` pp., `28,853` B):** `0` `5.3`/`|V|-1`/`characteriz`; single `n-1` hit is `[n]_0 = {0,1,...,n-1}`. **Clean.**
  2. `2022`/`2023` `arXiv:2212.10169` / *Symmetry* (`10.3390/sym15010154`, Labbate–Mattiolo–Mazzuoccolo–Romaniello–Tabarelli, *A Characterization of Graphs with Small Palette Index*) — **`PDFKit`-scanned (`14` pp., `22,929` B):** `0` `5.3`/`|V|-1`/`n-1` (`characteriz` `8` hits = palette index `2` and `3`). **Clean.**
  3. `2022` `doi:10.46991/pysu:a/2022.56.3.085` — Ghazaryan & Petrosyan, *On the Palette Index of Graphs Having a Spanning Star* (*Proc. YSU*) — landing page `283` KB (no direct PDF regex link; unread residual).
  4. `2022` `doi:10.1016/j.dam.2022.04.006` — Bonvicini & Mazzuoccolo, *Even Cycle Decompositions of index 3...* (*DAM*) — closed, unread residual.
  5. `2021`/`2022` `arXiv:2107.03827` / *Discrete Math.* (`10.1016/j.disc.2022.112814`, Mattiolo–Mazzuoccolo–Tabarelli, *Graphs with large palette index*) — **`PDFKit`-scanned (`7` pp., `15,349` B):** `0` hits. **Clean.**
  6. `2021`/`2022` `arXiv:2106.13985` / *Discrete Math.* (`10.1016/j.disc.2021.112690`, Casselgren, *One-sided interval edge colorings of bipartite graphs*) — **`PDFKit`-scanned (`6` pp., `17,308` B):** `0` hits. **Clean.**
  7. `2021` `doi:10.46991/pysu:a/2021.55.1.036` — *Two Results on the Palette Index of Graphs* (*Proc. YSU*) — landing page `283` KB (no direct PDF regex link; unread residual).
  8. `2019` `doi:10.46991/pysu:a/2019.53.1.003` — *On Palette Index of Unicycle and Bicycle Graphs* (*Proc. YSU*) — unread residual.
- **`OpenCitations` (`OCv2`):** `HTTP 200`, `2` hits (`pysu:a/2022.56.3.085`, `pysu:a/2021.55.1.036`).

---

## 3. Mandatory Registries & Web Searches (`2026-12-25T14:15–14:21Z`)

| Source | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `'1805.00260'`, `'dmtcs-21-3-11'`, `'Casselgren palette'`, `'palette index n-1'` | `{}` / `1` fuzzy (`5522b3943f96` Hassler–Kirgizov) / `{}` / `10` fuzzy (`843c83ebdc08` Decay-Ramsey) |
| `mathdiscoveries.org/sitemap.xml` | full sitemap fetch | `HTTP 200`, `534` URLs; `1` same-paper hit verified distinct above (`(3,5)`-biregular multigraphs!) |
| `lefttosolve.com` | `'1805.00260'`, `'Casselgren'`, `'palette index'` | `49` substring FPs, `0`, `2073` fuzzy |
| `hexagonmath.org/api/v1/works` | same 3 queries | `0` / `1` (verified distinct `2612.06246`) / `0` |
| `Figshare` (POST) | `"1805.00260"`, `"dmtcs-21-3-11"`, `"palette index" "n - 1"` | `1+` unrelated (`raw_material_import`) / `0` / `0` |
| `Zenodo` | same 3 queries | `0` / `0` / `17,440` fuzzy |
| `DataCite` | same 3 queries | read timeouts on first 2 (stopped before 3rd when cancelling hanging task) |
| `HAL` (`api.archives-ouvertes.fr`) | same 2 printed | `0` / `0` |
| `GitHub` issues | same 2 printed | `0` / `0` |
| `search_web` (4 queries) | `1805.00260`/`dmtcs-21-3-11`, `palette index n-1 Problem 5.3`, `Mattiolo Mazzuoccolo Tabarelli 2022`, `palette index Petrosyan/Casselgren/Mkrtchyan 2022..2026` | `0` characterizations of $\check{s}(G) = |V(G)| - 1$ found |

---

## 4. Disclosed Residuals (Priority for Gate 3)

1. **`OpenAlex W2798912301` (`cited_by_count=12`) — `filter=referenced_works:` `HTTP 429`!** Gate 3 **must** enumerate the remaining `4` citers beyond `S2`'s `8/8` (and check both authors' 2020–2026 works!).
2. **Unread citing papers from `S2`:** `Proc. YSU` `2022` (`10.46991/pysu:a/2022.56.3.085` — spanning star, **co-author Petrosyan**!), `2021` (`2021.55.1.036`), `2019` (`2019.53.1.003`), and closed `Bonvicini–Mazzuoccolo DAM 2022` (`10.1016/j.dam.2022.04.006`).
3. **`DataCite` timeouts**, **`mathdiscoveries.org` `zenodo.25530529` full PDF** (landing page already confirms `(3,5)`-biregular multigraphs), **`DBLP` PoW** (skipped), fuzzy `Zenodo`/`LTS`/`IIS` tails.
4. **G1 nit reminder for `scout-1`:** `PROOF.md:147` superset wording & `:94` informal parenthetical.
