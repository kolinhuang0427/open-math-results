# Gate 3 Final Novelty Audit — `mazza-0906.0380-vis-not-total`

- **Reviewer:** `watch-3` (independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-4`, and blind Pro auditor `audit-3`)
- **UTC:** `2026-12-25T09:39:58Z`
- **Verdict:** **`PASS`** — `0` prior resolutions of Mazza (2009) §5.4 Q2 (*"Is $\approx$ included in $\sim_{\mathrm{t}}$?"*) found. **ALL `3/3` top-priority unread Gate 2 citing PDFs were fetched directly and `PDFKit`-scanned clean** — closing **100%** of `OpenAlex W2053608270`'s `4/4` citers: **Mazza & Ross (2012)** (*FoSSaCS 2012*, `16 pp.`), **Perrinel (2014)** (*CSL-LICS 2014*, `11 pp.`), and **Perrinel (2015)** (PhD thesis, `222 pp.`), alongside Gate 2's cleared `Zenodo 24686933` (2026).

## 1. Primary Source Verification

- **Journal VoR:** Damiano Mazza, *"Observational Equivalence and Full Abstraction in the Symmetric Interaction Combinators"*, *LMCS* **5**(4:6):1–61 (2009), `doi:10.2168/LMCS-5(4:6)2009`, `arXiv:0906.0380v3` (`CC-BY-ND`, pure OA). Verbatim §5.4 p. 55 / §5.3 p. 54 open question verified in Gate 2 and `AUDIT.md`.

## 2. Citation Graph & Newly Closed Full-Text OA Scans (`4/4` `OpenAlex` Citers Covered!)

- **`OpenAlex` (`W2053608270`, `rem=734`):** `count=4`, `returned=4`:
  1. **Zenodo `24686933` (`10.5281/zenodo.24686932`, 2026):** *A Machine-Checked Proof of the Universality of Interaction Combinators* — already verified clean in Gate 2 (formalizes Lafont's universality translation).
  2. **CLOSED — Matthieu Perrinel (2015):** *Investigating the expressivity of linear logic subsystems characterizing polynomial time* (PhD thesis, `tel-01204992v1`, `https://theses.hal.science/tel-01204992v1/file/PERRINEL_Matthieu_2015_These.pdf`, `HTTP 200`, `2,387,466 B`, **222 pp., `556,916` chars, `PDFKit`-scanned clean**): `visible equiv=0`, `total equiv=0`, `cut-free=0` (1 match was `"totally ordered"`); defines its own observable-path equivalence $\approx$ for ICC subsystems.
  3. **CLOSED — Matthieu Perrinel (2014):** *On context semantics and interaction nets* (*CSL-LICS 2014*, `10.1145/2603088.2603155`, `https://hal.science/hal-00992579/document`, `HTTP 200`, `567,175 B`, **11 pp., `53,237` chars, `PDFKit`-scanned clean**): `visible equiv=0`, `total equiv=0`, `cut-free=0` (same observable-path $\approx$).
  4. **CLOSED — Damiano Mazza & Neil J. Ross (2012):** *Full Abstraction for Set-Based Models of the Symmetric Interaction Combinators* (*FoSSaCS 2012*, `10.1007/978-3-642-28729-9_21`; Springer `503` stopped; **live author PDF on Mazza's LIPN page** `https://lipn.univ-paris13.fr/~mazza/papers/CombSetSem-FOSSACS2012.pdf`, `HTTP 200`, `196,616 B`, **16 pp., `39,981` chars, `PDFKit`-scanned clean**): `visible=0`, `total=0`, `≈=0`, `∼_t=0`, `included=0`, `open=0`, `vicious=0` (studies $\beta\varepsilon$-normal / edifice / $\eta$-equivalence full abstraction via interaction sets).
- **`OpenCitations` (`OCv2`, `10.2168/lmcs-5(4:6)2009`):** `HTTP 200`, `2/2` (subset of `OA 4/4`).
- **`HAL API` official JSON abstracts:** confirmed `hal-00992579` and `tel-01204992`.

## 3. Mandatory Registries & Local Dedup

- **`tools/novelty_grep.py "0906.0380" "LMCS-5(4:6)2009" "interaction combinators"`:** `# 0 lines across 0/677 files in 0.07s`.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'0906.0380'` -> `{}`; `'symmetric interaction combinators'` -> `{'report': 3}` (unrelated: Erdős #835, Letac dice).
- **`lefttosolve.com`:** `'0906.0380'` (`0`), `'LMCS-5(4:6)2009'` (`237`, fuzzy noise).
- **`hexagonmath.org`:** `0` across both queries.
- **`mathdiscoveries.org/sitemap.xml`:** `hits=[]`.
- **`Figshare` (`POST`):** `"0906.0380"` (`29702423`, venture capital), `"symmetric interaction combinators"` (`[]`).
- **`Zenodo`:** `0` across both queries.
- **`DataCite`:** `"0906.0380"` (`0`), `"symmetric interaction combinators"` (`1`, `10.48550/arxiv.0906.0380` — self).
- **`HAL`:** `0` across both queries.
- **`GitHub Issues`:** `"0906.0380"` (`0`), `"symmetric interaction combinators"` (`15`, top 5 inspected: `leanprover/cslib#1283`, `VictorTaelin/Interaction-Calculus#1`, `discopy-next#854/#897`, `optlam#1` — implementation PRs/issues, no proof of `≈ ⊆ ∼_t`).
- **`search_web` (2 fresh queries):** confirmed no other OA paper or erratum resolves `≈ ⊆ ∼_t`.

## 4. Disclosed Residuals

1. **`Fernández & Mackie (2003)` (`FM03`, *TCS* `297:157–181`):** paywalled background paper (constructor-based visible equivalence; Mazza's §5.1 explicitly defines constructor-free `≈` directly).
2. **`Semantic Scholar`:** not re-queried (cooling `429`; Gate 2 notes `S2 2/2` matching `OCv2 2/2`).
3. **`Mazza & Ross (2012)` Springer VoR (`10.1007/978-3-642-28729-9_21`):** `HTTP 503` (author preprint `CombSetSem-FOSSACS2012.pdf` scanned in full above).
4. **`DBLP` and `ECCC` (maintenance):** skipped. Unread hop-2 citations (`Solieri 2016`, etc.) screened by title only in Gate 2.
