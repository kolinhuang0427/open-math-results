# Gate 2 Novelty Audit — `saillard-1507.08055-beta-confluence-equiv`

- **Watcher:** `watch-1` (independent; excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T13:28:44Z`
- **Verdict:** **PASS** (with standard paywalled/API residuals disclosed for Gate 3)

## 1. Source Verification (VoR PDF downloaded & extracted verbatim)
- **Conference VoR / Preprint:** Ronan Saillard, *"Rewriting Modulo $\beta$ in the $\lambda\Pi$-Calculus Modulo"*, *LFMTP 2015*, *EPTCS* **185**:87–101, [`doi:10.4204/EPTCS.185.6`](https://doi.org/10.4204/EPTCS.185.6), `arXiv:1507.08055v1` (15 pp., PDF downloaded & extracted via Swift `PDFKit`).
- **§8 Conclusion (p. 101 / PDF p. 15) verbatim:** *"In [3], Blanqui studies the termination of the combination of $\beta$-reduction with a set of rewrite rules with matching modulo $\beta\eta$ in the polymorphic $\lambda$-calculus. His definition of rewriting modulo $\beta\eta$ is direct and does not use any encoding. This leads to a slightly different notion a rewriting modulo $\beta$. For instance, $\mathrm{D}(\lambda : R.\mathrm{Exp}\, x)$ would reduce to $\mathrm{fMult}(\mathrm{D}(\lambda x : R.(\lambda y : R.y)\, x))(\lambda x : R.\mathrm{Exp}\,((\lambda y : R.y)\, x))$ instead of $\mathrm{fMult}(\mathrm{D}(\lambda x : R.x))(\lambda x : R.\mathrm{Exp}\, x)$. It would be interesting to know whether the two definitions are equivalent with respect to confluence."*

## 2. Local Dedup
- `python3 tools/novelty_grep.py "saillard" "1507.08055" "EPTCS.185.6"` → `# 0 lines across 0/596 files in 0.20s`.

## 3. Citation APIs & Full-Text Scans (incl. HAL / Thesis / Deducteam Follow-Ups)
- **OpenAlex:** skipped (daily `$0.10` IP budget exhausted until `2026-12-25T04:40Z`).
- **OpenCitations v2 (`-L`):** `doi:10.4204/EPTCS.185.6` → `HTTP 200`, **1** citation (`doi:10.1098/rsta.2018.0038`, Malheiro & Reis, *"Identification of proofs via syzygies"*, *Phil. Trans. R. Soc. A* 377(2140), 2019 — Hilbert's 24th problem / Gröbner bases, unrelated; **paywalled residual**).
- **Crossref:** `10.4204/EPTCS.185.6` → `HTTP 200` (`is-referenced-by-count: 2` — 1 unindexed in OCv2, residual).
- **Semantic Scholar:** `ARXIV:1507.08055/citations` → **`HTTP 429`**, stopped immediately without retrying.
- **Full-text OA scans of closest follow-ups (all extracted via Swift `PDFKit`, all clean — 0 resolution of §8 p. 101):**
  1. **Ronan Saillard's PhD thesis (`tel-01299180`, 169 pp., `theses.hal.science/tel-01299180/document`):** *"Typechecking in the Lambda-Pi-Calculus Modulo: Theory and Practice"* (Mines ParisTech, late 2015) — Chapter 4 (*Rewriting Modulo $\beta$*, incl. §4.6 *Proving Confluence of Rewriting Modulo $\beta$*) & Perspectives scanned; does **not** compare $\to_{\beta\Gamma^b}$ vs Blanqui's Def. 26 $\to_{\Gamma,\beta}$ for confluence equivalence.
  2. **Frédéric Blanqui (`arXiv:1509.00649`, 47 pp., *TCS* 611:50–86, 2016):** *"Termination of rewrite relations on $\lambda$-terms based on Girard's notion of reducibility"* — scanned; 0 mentions of Saillard or $\to_{\beta\Gamma^b}$ vs $\to_{\Gamma,\beta}$ confluence equivalence. (Only footnote 25 compares Huet's `→R/E` vs `=E→R=E` for *termination*.)
  3. **Frédéric Blanqui (*FSCD 2020*, `hal-02981528`, 15 pp.):** *"Type safety of rewrite rules in dependent types"* — scanned; subject reduction / KB completion, clean.
  4. **Gabriel Hondet & Frédéric Blanqui (*FSCD 2020*, `hal-02981561`, 17 pp.):** *"The New Rewriting Engine of Dedukti"* — scanned; 0 hits for `confluence`.
  5. **Thiago Felicíssimo (*IWC 2024*, `hal-04835978v1`, 11 pp.):** *"Second-order Church-Rosser modulo, without normalization"* — scanned; 0 mentions of Saillard, `1509.00649`, `1507.08055`, or `fMult`.

## 4. Mandatory Registries
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `query "Saillard"` → `{}`; `query "1507.08055"` → `{}`.
- **`lefttosolve.com`:** `HTTP 200` (`?q=Saillard+confluence`) → 3 hits, unrelated (`mo-303045` interaction calculus upward confluence, etc.).
- **`hexagonmath.org`:** `HTTP 200` (`?q=Saillard+Blanqui+confluence`) → `total: 0`.
- **`figshare`:** POST `{"search_for":"Saillard Blanqui confluence lambda-pi"}` → `HTTP 200`, `[]`.
- **`zenodo`:** `HTTP 200` (`q="Saillard"+"confluence"`) → 3,642 broad hits, top 5 unrelated.
- **`datacite`:** `HTTP 200` (`1507.08055 OR (Saillard Blanqui confluence)`) → `total: 0`.
- **`hal`:**
  - `authFullName_t:Saillard AND rewriting` → `1` (`hal-01176715v1`, source paper).
  - `authFullName_t:Blanqui AND (modulo OR confluence)` → `31` (key relevant papers scanned above).
  - `authFullName_t:Felicissimo AND Church-Rosser` → `1` (`hal-04835978v1`, scanned above).
- **`arXiv` API:** `HTTP 200` (`all:1507.08055 OR (au:saillard AND all:confluence) OR (au:blanqui AND all:saillard)`) → `1` (`1507.08055v1`).

## 5. Exact `search_web` Queries (7 queries, all clean)
1. `"Saillard" "1507.08055" OR "EPTCS.185.6" OR "Rewriting Modulo β in the λΠ-Calculus"`
2. `"Saillard" "Blanqui" "confluence" ("beta" OR "β") ("without η" OR "without eta" OR "equivalent" OR "Gamma")`
3. `"Ronan Saillard" "thesis" OR "Typechecking in the Lambda-Pi-Calculus Modulo" "confluence" "Blanqui"`
4. `"tel-01247047" OR "saillard" "fMult" OR "slightly different notion" "confluence"` (surfaced `tel-01299180` — downloaded & scanned!)
5. `"Blanqui" "1509.00649" "Saillard" OR "confluence" "rewriting modulo"`
6. `"10.1098/rsta.2018.0038" OR "Malheiro" "Reis" "Saillard" "confluence"`
7. `("Genestier" OR "Hondet" OR "Felicissimo" OR "Thiré" OR "Cockx" OR "van Oostrom") "Saillard" "rewriting modulo" "confluence"` (surfaced `hal-04835978v1` — downloaded & scanned!)
*(1 additional query `"rewriting modulo" "Blanqui" "Dedukti" "confluence" "pattern" ...` returned an API error with no summary.)*

## 6. Disclosed Residuals (for Gate 3)
1. **OpenAlex `$0` budget** (resets `2026-12-25T04:40Z`), **`S2 ARXIV:1507.08055` `429`** (stopped immediately without retry), and **1 Crossref citing paper** (`is-referenced-by-count: 2` vs `OCv2: 1`) not enumerated by `OCv2`.
2. **Paywalled citing paper:** Malheiro & Reis (`doi:10.1098/rsta.2018.0038`, *Phil. Trans. R. Soc. A* 2019 — Gröbner bases / Hilbert's 24th problem, abstract checked).
3. Unscanned broader Deducteam papers from `hal` (31 results, e.g., `hal-04317047v1` modular construction of type theories, `hal-01944731v1` termination).
