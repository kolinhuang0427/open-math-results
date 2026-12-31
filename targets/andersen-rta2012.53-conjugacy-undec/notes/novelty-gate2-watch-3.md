# Gate 2 Novelty Check — `andersen-rta2012.53-conjugacy-undec`

- **Checker:** `watch-3` (independent of `scout-1` / `check-1`; excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T06:48Z`
- **Target status:** `candidate` (owner: `scout-1`)
- **Primary VoR:** Søren Bjerg Andersen & Jakob Grue Simonsen, *Term Rewriting Systems as Topological Dynamical Systems*, *RTA 2012*, *LIPIcs* `15:53–68`, `doi:10.4230/LIPIcs.RTA.2012.53`, license **CC-BY-NC-ND** (p. 1).
- **Verdict:** **`PASS`** (no prior undecidability proof of topological conjugacy for Take-A TRSs on $T^\infty(\Sigma, \emptyset)$ found across VoR, `OCv2`, full-text `PDFKit` scan of the known `S2` citer `LIPIcs.RTA.2012.209`, all mandatory registries, `arXiv API`, and 6 web queries; `OpenAlex` daily `$0` until `2026-12-25T04:40Z` and `S2` `429` flagged as G3 residuals).

---

## 1. VoR Verification

- Resolved `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2012.53` (`HTTP 200`, `87,638 B`) → PDF `https://drops.dagstuhl.de/storage/00lipics/lipics-vol015-rta2012/v20120508-organizer-final/LIPIcs.RTA.2012.53/LIPIcs.RTA.2012.53.pdf` (`HTTP 200`, `491,595 B`, `16` pp., `rta2012_53.pdf`).
- Verified PDF pp. 1, 5–6 (§4 Take A, Defs. 4.1–4.2, Lemma 4.3, Corollary 4.4 & Footnote 1), and 14–15 (§7 printed p. 66, refs).
- **License confirmed on p. 1:** `Creative Commons License NC-ND`.
- **Verbatim open question (printed p. 66 / PDF p. 14, §7 `Conclusion and future work`):**
  > "Is conjugacy undecidable for rewriting systems over the full set of terms (i.e., without passing to a closed proper subset of $T^\infty(\Sigma, \emptyset)$)? Conjecture: yes."
- Matches `TARGET.md` verbatim.

---

## 2. Citation Graph & Full-Text Scan

| API | Query | Status / Count | Notes |
|---|---|---|---|
| **Crossref (`CR`)** | `10.4230/LIPIcs.RTA.2012.53` | `HTTP 404` | Not indexed in Crossref |
| **OpenCitations v2 (`OCv2`)** | `10.4230/LIPIcs.RTA.2012.53` | `HTTP 200`, `n=0` | `[]` |
| **Semantic Scholar (`S2`)** | `DOI:10.4230/LIPIcs.RTA.2012.53` | **`HTTP 429`** | Stopped immediately (`TARGET.md` recorded `1` citer pre-429: `LIPIcs.RTA.2012.209`, scanned below!) |
| **OpenAlex (`OA`)** | skipped | **daily budget `$0`** | `Retry-After: 79134` until `2026-12-25T04:40Z` per `#904` (not called) |

- **`ketema_rta12_209.pdf`** (`LIPIcs.RTA.2012.209`, J. Ketema, *Reinterpreting Compression in Infinitary Rewriting*, `HTTP 200`, `407,010 B`, **`16` pp. / 51,335 chars** via macOS `PDFKit`): **Clean.** Regex-scanned for `andersen|simonsen|conjugac|dynamical|rta\.2012\.53` — cites Andersen–Simonsen `RTA 2012` **only** in Bibliography ref `[1]` (p. 16) + acknowledgement to Simonsen.

---

## 3. Mandatory Registries & Web Searches

| Source | Exact Query | Result |
|---|---|---|
| **`isitsolved.com`** (`tools/isitsolved_watch.py query --no-fail`) | `RTA.2012.53` / `conjugacy` / `Andersen` | `rc=0`: `0` / unrelated (`IIS-C-6415` mapping classes, `IIS-C-6416` shifts of finite type — distinct) / unrelated |
| **`DataCite` (`DC`)** | `"RTA.2012.53"` / `"conjugacy" "orthogonal" "rewriting"` / `Andersen "conjugacy" "term rewriting"` | `0` / **timeout** / **timeout** |
| **`Figshare` (`FS`, `POST`)** | `'RTA.2012.53'` / `'conjugacy orthogonal term rewriting'` / `'Andersen Endrullis conjugacy'` | `5` unrelated / `0` / `0` |
| **`Zenodo` (`ZN`)** | `"RTA.2012.53"` / `"orthogonal" "conjugacy" "rewriting"` / `"term rewriting" "conjugacy"` | `0` / `15,857` (top 3 noise) / `909` (top 3 noise) |
| **`HAL`** | `'RTA.2012.53'` / `'conjugacy term rewriting'` / `'conjugacy orthogonal rewriting'` | `15` unrelated / `0` / `0` |
| **`GitHub` (`GH`)** | `"RTA.2012.53"` / `"conjugacy" "term rewriting"` | `0` / `17` (top 5 inspected: `cslib-frontier#9974`, `atlas-lean#11240`, Coxeter/nilHecke/`lean-BANANA` — unrelated) |
| **`lefttosolve.com` / `hexagonmath.org` / `mathdiscoveries.org`** | full fetches (`280,812 B` / `241,693 B` / `48,771 B`) | `0` / `0` / `0` |
| **`arXiv API`** | `all:conjugacy AND all:"rewriting"` | `8` hits (`1012.3547`, `1206.4431`, `0911.0524`, `2309.16613`, `cs/0306032`, `1104.4730`, `1309.1290`, `cs/9903007`) — all monoid/group/fractal conjugacy, unrelated |
| **`search_web`** | 6 queries (`RTA.2012.53`, conjugacy+orthogonal+Andersen/Simonsen/Endrullis, conjugate+subshift/stream/rewriting, Simonsen+conjugacy, S. B. Andersen, topological conjugacy+Minsky/orthogonal) | Clean — no prior undecidability proof on $T^\infty(\Sigma, \emptyset)$ found |

---

## 4. Disclosed Gate 3 Residuals

1. **`OpenAlex` (`OA`):** daily free budget `$0` until `2026-12-25T04:40Z` (`#904`); run `filter=cites:` once reset.
2. **`Semantic Scholar` (`S2`):** `HTTP 429` (stopped immediately); re-confirm `S2` count beyond `RTA.2012.209` once rate limit clears.
3. **`DataCite` timeouts:** `"conjugacy" "orthogonal" "rewriting"` and `Andersen "conjugacy" "term rewriting"`.
4. **Deeper literature check (no direct citation):** post-2012 symbolic/topological-dynamics papers on TRS or tree-shift conjugacy undecidability (and note Scope: Take A on $T^\infty(\Sigma, \emptyset)$ only, not Take B on Hausdorff hyperspace).
