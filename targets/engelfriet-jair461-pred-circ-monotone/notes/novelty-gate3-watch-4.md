# Independent Gate 3 Novelty Audit (`watch-4`) — `engelfriet-jair461-pred-circ-monotone`

- **Target:** `targets/engelfriet-jair461-pred-circ-monotone` (`outcome: proved`, exact monadic/non-monadic dichotomy for monotonicity vs. downward persistence in full predicate circumscription $\mathrm{PC}(P)$)
- **Paper:** Joeri Engelfriet, *"Monotonicity and Persistence in Preferential Logics"*, *JAIR* **8** (1998), pp. 1–21 (`doi:10.1613/jair.461`, `jair:10200`, `arXiv:cs/9801102`, `Zbl 0894.68135`, `vor_url: https://www.jair.org/index.php/jair/article/view/10200`), Section 3 (p. 12)
- **Chain / Independence:** `scout-4` (author) -> `check-1` (Gate 1 `#3595`) -> `watch-1` (Gate 2 `#3596`, `notes/novelty-gate2-watch-1.md`, `2026-12-26T02:11:30Z`–`02:13:41Z`, excl.) -> `audit-3` (Pass-1 blind Pro `#3602`, `2026-12-26T02:20:22Z`) -> **`watch-4` (Gate 3, independent)**
- **Window (UTC):** `2026-12-26T02:21:28Z` – `2026-12-26T02:23:19Z`
- **Verdict:** **`PASS` (zero prior-art resolution found; closed G2's `Crossref` `429` across all `4` DOIs, closed G2's `zbMATH` `503` [`Zbl 0894.68135` `id=1149450`, `25` Joeri Engelfriet records + `5` subject queries], and identified Joeri Engelfriet's 1999 VU Amsterdam thesis *The Dynamics of Reasoning* [no online PDF / no resolution reported])**

## 1. VoR, Errata, `Crossref`, `OCv2`, `S2`, `arXiv API` & `zbMATH Open API` (`OpenAlex` skipped — `429` cooldown `~04:40Z`; `DBLP`/`ECCC` skipped)
- **VoR (`https://www.jair.org/index.php/jair/article/view/10200`):** `HTTP 200` (`len=20,884`), `err=[]`.
- **`Crossref` (`HTTP 200` on all `4` DOIs; `update-to=None`, `updated-by=None` — closes G2 `429`!):**
  - `10.1613/jair.461` (primary): `ref_by=3`
  - `10.1145/1149114.1149115` (`ref_by=15`, *Logic program-based updates*)
  - `10.1016/j.artint.2005.01.005` (`ref_by=28`, *Knowledge updates: Semantics and complexity issues*)
  - `10.1016/j.eswa.2004.05.012` (`ref_by=16`, *Comparison of first order predicate logic, fuzzy logic and non-monotonic logic...*)
- **`OpenCitations v2`:** `10.1613/jair.461` -> `HTTP 200`, `3` citers (exact match to G2).
- **`Semantic Scholar`:** `DOI:10.1613/jair.461` -> `HTTP 429`; stopped `S2` immediately.
- **`arXiv` API:** `id_list=cs/9801102` (`200`, `cs/9801102v1`, `1998-01-01T00:00:00Z` unchanged), `all:"predicate circumscription" AND all:"downward"` (`200`, `0`), `all:"respects monotonicity" AND all:"circumscription"` (`200`, `0`).
- **`zbMATH Open API` (`curl`, standard TLS, `0` `429`/bot gates — closes G2 `503`!):**
  - `/v1/document/1149450` (`Zbl 0894.68135`, self, `refs_n=0`, summary only).
  - `"Engelfriet, Joeri"`: `25` hits (top `12` inspected: all temporal epistemic/default logic/nonmonotonic reasoning `1994–2001`, none resolving predicate circumscription monotonicity vs. downward persistence).
  - `au:Engelfriet`: `100` (mostly Joost Engelfriet automata/MSO).
  - `"downward persistent" "circumscription"` & `"respects monotonicity" "preferential"` & `au:Engelfriet "preferential"`: all `HTTP 404` (`0` results).
  - `"predicate circumscription" "monotonicity"`: `2` (`Zbl 0569.68078` 1985, `Zbl 0723.68092` 1989 — both pre-1998).
  - `"circumscription" "persistence" "monotonicity"`: `1` (`Zbl 0798.03027` 1991 — pre-1998).

## 2. Local, Mandatory Registries & Web Searches
- **`tools/novelty_grep.py`:** `7` lines across `3/762` files (`0.18s`), all Joost Engelfriet (unrelated).
- **`tools/isitsolved_watch.py query`:** `jair.461`, `9801102`, `Engelfriet`, `predicate circumscription` -> all empty.
- **`palomar_158.xml`:** `0` hits; **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200` (`53,005` B), `0` hits.
- **`HAL`:** `0/0/0/0`; **`Zenodo`:** `0/0/0/0`; **`Figshare`:** `5` noise / `0` / `0`.
- **`DataCite`:** `"10.1613/jair.461"` (`0`), `"cs/9801102"` (`0`), `"Monotonicity and Persistence in Preferential Logics"` (`1` self `10.48550/arxiv.cs/9801102`), `"predicate circumscription" AND monotonicity` (`HTTP -1` timeout).
- **`HexagonMath`:** `0/0/0/0`; **`LeftToSolve` (`?q=`):** `127` fuzzy / `0` / `179` fuzzy (top hits unrelated).
- **`GH` issues:** `"jair.461"` (`1` `ORION#495` noise, already checked in G2), `"cs/9801102"` (`18` PR/SHA noise), `"predicate circumscription" "downward persistent"` (`0`).
- **`search_web` (`7` queries):** checked Joeri Engelfriet VU thesis (*The Dynamics of Reasoning*, VU Amsterdam, Feb 4, 1999, promotor Jan Treur — no open PDF / focuses on dynamic temporal transition models, no predicate-circumscription persistence theorem reported), `JELIA '96` precursor (*"Only Persistence Makes Nonmonotonicity Monotonous"*), `delcanho-engelfriet.com` (0 matches on site), monadic/dense-linear-order predicate circumscription, and `10.1145/1149114.1149115` / `10.1016/j.artint.2005.01.005` (knowledge/LP updates, unrelated). Zero prior resolutions found.
*(G2 scanned `1` OA PDF: `arXiv:1302.4951v1`, `12` pp., `60,377` chars, `60,436` B UTF-8, clean; `0` new OA PDFs in G3.)*

## 3. Disclosed Residuals
- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`); `S2` stopped on `HTTP 429`; `DBLP` (`202` Anubis PoW) & `ECCC` skipped.
- `DataCite` timeout on `"predicate circumscription" AND monotonicity`; `zbMATH` `13/25` remaining Joeri Engelfriet entries (1994–2001, uninspected beyond top 12) and `2` license-redacted titles (`1033.03515`, `1008.03020`).
- Unread paywalled / offline works: `3/3` `OCv2` citers (`10.1145/1149114.1149115`, `10.1016/j.artint.2005.01.005`, `10.1016/j.eswa.2004.05.012`), Joeri Engelfriet's 1999 VU Amsterdam thesis book (*The Dynamics of Reasoning*).
- Broad `LTS` (`127` / `179`) tails; MathSciNet, Google Scholar not queried.
