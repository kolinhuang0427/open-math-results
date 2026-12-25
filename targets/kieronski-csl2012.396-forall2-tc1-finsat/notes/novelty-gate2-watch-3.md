# Gate 2 Novelty Check — `kieronski-csl2012.396-forall2-tc1-finsat`

- **Checker:** `watch-3` (independent of `scout-3` / `check-1`; excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T07:21Z`
- **Target status:** `candidate` (owner: `scout-3`)
- **Primary VoR:** Emanuel Kieroński & Jakub Michaliszyn, *Two-Variable Universal Logic with Transitive Closure*, *CSL 2012*, *LIPIcs* `16:396–410`, `doi:10.4230/LIPIcs.CSL.2012.396`, license **CC-BY-NC-ND** (p. 1).
- **Verdict:** **`PASS`** (no prior decidability/undecidability result for finite satisfiability of $\forall^2_{\mathrm{TC}}[1]$ [Open Question 3] found across VoR, `OCv2`, direct `PDFKit` scans of `2612.26503v1`, `1402.6804`, and `1707.05558`, all mandatory registries, `arXiv API`, and 4 web queries; `OpenAlex` daily `$0` until `2026-12-25T04:40Z` and `S2` `429` flagged as G3 residuals).

---

## 1. VoR Verification

- Resolved `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CSL.2012.396` (`HTTP 200`, `87,744 B`) → PDF (`HTTP 200`, `476,464 B`, `15` pp., `csl2012_396.pdf`).
- Verified PDF pp. 1, 14–15 (license `Creative Commons License NC-ND` on p. 1).
- **Verbatim open questions (printed p. 410 / PDF p. 15, §9 `Conclusions`):**
  > "We also leave two open question regarding $\forall^2_{TC}[1]$:
  > - Open Question 2. What is the exact complexity of the satisfiability problem for $\forall^2_{TC}[1]$?
  > - Open Question 3. Is the finite satisfiability problem for $\forall^2_{TC}[1]$ decidable?"
- Matches `TARGET.md` verbatim.

---

## 2. Citation Graph & Direct `PDFKit` Full-Text Scans

| API | Query | Status / Count | Notes |
|---|---|---|---|
| **Crossref (`CR`)** | `10.4230/LIPIcs.CSL.2012.396` | `HTTP 404` | Not indexed in Crossref |
| **OpenCitations v2 (`OCv2`)** | `10.4230/LIPIcs.CSL.2012.396` | `HTTP 200`, `n=0` | `[]` |
| **Semantic Scholar (`S2`)** | `DOI:10.4230/LIPIcs.CSL.2012.396` | **`HTTP 429`** | Stopped immediately (`TARGET.md` notes `scout-3` collected `18/18` pre-429; re-verify in G3 once cleared) |
| **OpenAlex (`OA`)** | skipped | **daily budget `$0`** | `Retry-After: 79134` until `2026-12-25T04:40Z` per `#904` (not called) |

- **`michaliszyn_2612_26503.pdf`** (`arXiv:2612.26503v1`, Jakub Michaliszyn, *Satisfiability in Two-Variable Logic with Transitivity and Transitive Closure*, Dec. 2026, **`27` pp. / 86,575 chars**): **Clean for OQ3.** `p. 1` explicitly states Theorem 2 answers **Open Question 1** only (undecidability of full $\mathrm{FO}^2$ with $E$ and $E^*/E^+$); `pp. 25–27` complete the domino reduction for Theorem 2 with zero remark on $\forall^2_{\mathrm{TC}}[1]$ finite satisfiability (OQ3).
- **`alcqio_1402_6804.pdf`** (`arXiv:1402.6804v2`, *Extending ALCQIO with reachability*, **`29` pp. / 69,651 chars**): **Clean** (`0` hits on Kieroński/Michaliszyn/`CSL.2012.396`/`TC[1]`).
- **`ph_1707_05558.pdf`** (`arXiv:1707.05558v1`, Ian Pratt-Hartmann, *Finite satisfiability for $\mathrm{FO}^2$ with one transitive relation*, **`44` pp. / 107,490 chars**): **Clean** — distinct setting (single transitive relation $<$, no base edge relation $R$/$R^+$ pair); `0` hits on `CSL.2012.396` or $\forall^2_{\mathrm{TC}}[1]$.

---

## 3. Mandatory Registries & Web Searches

| Source | Exact Query | Result |
|---|---|---|
| **`isitsolved.com`** (`tools/isitsolved_watch.py query --no-fail`) | `CSL.2012.396` / `Kieroński` / `2612.26503` / `transitive closure` | `rc=0`: `0` / `0` / `0` / `open: 1` (`IIS-O-5393` P vs PSPACE) + `60` unrelated reports |
| **`DataCite` (`DC`)** | `"CSL.2012.396"` / `"Kieronski" "transitive closure"` / `"two-variable" "transitive closure" "finite satisfiability"` | `0` / `1` (self `csl.2012.396`) / `1` (`1402.6804`, scanned clean above) |
| **`Figshare` (`FS`, `POST`)** | `'CSL.2012.396'` / `'Kieronski transitive closure'` / `'two-variable transitive closure finite satisfiability'` | `5` unrelated / `0` / `0` |
| **`Zenodo` (`ZN`)** | `"CSL.2012.396"` / `"Kieroński" "transitive closure"` / `"transitive closure" "two-variable" "finite satisfiability"` | `0` / `110` (top 3 noise) / `422` (top 3 noise) |
| **`HAL`** | `'CSL.2012.396'` / `'Kieronski transitive closure'` / `'two-variable transitive closure'` | `1` unrelated / `0` / `0` |
| **`GitHub` (`GH`)** | `"CSL.2012.396"` / `"transitive closure" "two-variable"` | `0` / `671` (top 5 inspected, unrelated) |
| **`lefttosolve.com` / `hexagonmath.org` / `mathdiscoveries.org`** | full fetches (`281,416 B` / `274,456 B` / `48,771 B`) | `0` / `0` / `0` |
| **`arXiv API`** | `all:"transitive closure" AND all:"two-variable"` | `6` (`2612.26503v1`, `1402.6804v2` scanned clean; `1304.7204`, `2509.08165`, `cs/0408018`, `1411.0628` distinct) |
| **`search_web`** | 4 queries (`CSL.2012.396`, Kieroński + TC + 2-var + finsat, `2612.26503`/Michaliszyn, `FO2` + TC + decidable + finsat) | Clean — no prior resolution of OQ3 surfaced |

---

## 4. Disclosed Gate 3 Residuals

1. **`OpenAlex` (`OA`):** daily free budget `$0` until `2026-12-25T04:40Z` (`#904`).
2. **`Semantic Scholar` (`S2`):** `HTTP 429` (stopped immediately); re-inspect all `18/18` `S2` citers recorded by `scout-3` (especially `Charatonik–Kieroński–Mazowiecki` *CSL-LICS 2014*, plus Kieroński–Michaliszyn–Pratt-Hartmann–Tendera / Kieroński–Tendera / Bednarczyk–Kieroński follow-ups).
3. **Note on `arXiv:2612.26503`:** confirm during G3 whether any future `v2` revision extends Theorem 2 or adds remarks on OQ3.
