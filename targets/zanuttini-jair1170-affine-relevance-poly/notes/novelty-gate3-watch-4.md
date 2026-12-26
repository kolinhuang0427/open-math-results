# Independent Gate 3 Novelty Audit (`watch-4`) — `zanuttini-jair1170-affine-relevance-poly`

- **Target:** `targets/zanuttini-jair1170-affine-relevance-poly` (`outcome: proved`, polynomial-time relevance decision for Zanuttini 2003 Proposition 2 affine propositional abduction)
- **Paper:** Bruno Zanuttini, *"New Polynomial Classes for Logic-Based Abduction"*, *JAIR* **19** (2003), pp. 1–10 (`doi:10.1613/jair.1170`, `jair:10334`, `arXiv:1106.5263`, `Zbl 1026.68122`, `vor_url: https://www.jair.org/index.php/jair/article/view/10334`), Proposition 2 (p. 6) and Section 7 (p. 8)
- **Chain / Independence:** `scout-4` (author) -> `check-1` (Gate 1 `#3553`) -> `watch-1` (Gate 2 `#3556`, `notes/novelty-gate2-watch-1.md`, `2026-12-26T01:33:13Z`–`01:36:01Z`, excl.) -> `audit-2` (Pass-2 blind Pro `#3565`, `2026-12-26T01:45:12Z`, after Pass-1 `#3563` fixed `PROOF.md:88-94`) -> **`watch-4` (Gate 3, independent)**
- **Window (UTC):** `2026-12-26T01:46:05Z` – `2026-12-26T01:47:50Z`
- **Verdict:** **`PASS` (zero prior-art resolution found; closed G2's `Crossref` `429`, `S2` `31/31` citers, `hal-00995230` [Nordh & Zanuttini 2008 *AIJ*, p. 61 explicitly leaves relevance open], `arXiv:2610.32805` [Yukun Yang 2026], and `Wrona 2014` [`AAAI`], plus `4` additional OA PDFs and official `zbMATH Open API`)**

## 1. VoR, Errata, `Crossref`, `OCv2`, `S2` & `zbMATH Open API` (`OpenAlex` skipped — `429` cooldown `~04:40Z`; `DBLP`/`ECCC` skipped)
- **VoR (`https://www.jair.org/index.php/jair/article/view/10334`):** `HTTP 200` (`len=20,334`), `err=[]`.
- **`Crossref` (`HTTP 200` on all `4` DOIs; `update-to=None`, `updated-by=None` — closes G2 `429`):**
  - `10.1613/jair.1170` (primary): `ref_by=7`
  - `10.1016/j.artint.2008.02.001` (Nordh & Zanuttini 2008): `ref_by=26`
  - `10.1137/S0097539704446311` (Creignou & Zanuttini 2006): `ref_by=28`
  - `10.1017/s1471068425100215` (Schmidt–Maizia–Lagerkvist–Fichte 2025): `ref_by=1`
- **`OpenCitations v2` (`HTTP 200` on all `3` DOIs):**
  - `10.1613/jair.1170`: `8` citers (exact match to G2).
  - `10.1016/j.artint.2008.02.001` (`NZ08`): `50` citers (includes `10.1017/s1471068425100215`, `10.1093/logcom/exr012` = `arXiv:1006.4923`, `arXiv:1906.00703`, `arXiv:1701.08546v1`, `arXiv:1604.08229v1`, Cambridge Handbook chapters, `10.1016/j.apal.2024.103456`, etc.).
  - `10.48550/arXiv.1106.5263`: `0` citers.
- **`Semantic Scholar` (closes G2 `429` on primary DOI!):**
  - `DOI:10.1613/jair.1170`: `HTTP 200`, **`cc=31`, `returned=31`** — ALL `31` citer titles inspected! Relevant items scanned in full below (`2610.32805`, `2507.14962` [G2], `1006.4923`, `0912.3134` [G2], `hal-00995230`, `1405.2642`, `inria-00150745`, `Wrona 2014`); remaining entries are Horn/counting/Boolean games/compilability (`2000`)/knowledge compilation/degree-of-belief/unrelated theses & indexes.
  - `ARXIV:1106.5263`: `HTTP 429`; stopped `S2` immediately.
- **`zbMATH Open API` (`curl`, standard TLS, `0` `429`/bot gates; `8` search queries):**
  - `an:1026.68122` (`id=2000816`, self): `1`.
  - `an:1183.68600` (`id=5580284`, `NZ08`): `1`.
  - `"affine" "abduction" "relevance"` & `"relevance" "abducible"`: both `HTTP 404` (`0` results).
  - `"best explanation" "relevance" abduction`: `2` (philosophical logic: `1378.03006`, `1528.03053`).
  - `Zanuttini "best explanation"`: `1` (self).
  - `faceted abduction` & `Zanuttini "affine"`: `15s` timeouts.

## 2. Full-Text OA PDF Scans (`PDFKit` `pdf2txt`, `7` new OA PDFs: `168` pp., `478,066` chars, `494,610` B UTF-8)
1. **`hal-00995230`** (Nordh & Zanuttini 2008, *AIJ*, *"What Makes Propositional Abduction Tractable"*, `608,789` B, SHA-256 `bd8e301b0646097f85e26c104e4af07dbcc81ed440374aa64841bbb0454f5c3f`, `66` pp., `151,626` chars, `156,439` B UTF-8 — **closes G2 Anubis residual!**). Section 16 (*Conclusion and future work*, p. 61 = PDF p. 62) explicitly leaves deciding relevance/necessity of a hypothesis open as future work.
2. **`arXiv:1006.4923`** (*"Complexity Classifications for Propositional Abduction in Post's Framework"*, `478,137` B, SHA-256 `e4f74f95e3506ca7fa0ee35ce61e0294179cd67c647c4dd35d495170cfdbe4c5`, `26` pp., `61,258` chars, `63,949` B UTF-8) — clean (Post's lattice, zero relevance solution).
3. **`arXiv:2610.32805`** (Yukun Yang 2026, *"Choosing What to Observe: Higher-Order Obstructions in Horn Abduction"*, `306,886` B, SHA-256 `d373a6ef6fae44a07c17b81150a4b9f01b6ca98b7b545af7f7381fde6f25679f`, `9` pp., `40,954` chars, `41,504` B UTF-8 — **closes G2 snippet-only residual!**) — clean (Horn observation sufficiency, not affine Prop. 2 relevance).
4. **`arXiv:1906.00703`** (*"Parameterised Complexity of Abduction in Schaefer's Framework"*, `1,051,598` B, SHA-256 `31087395aba3a16cf9a6e69e0a88cb734e8461f28d0c20edb89af7ed6996f627`, `25` pp., `83,226` chars, `86,238` B UTF-8) — clean.
5. **`arXiv:1405.2642`** (*"An Abductive Framework for Horn Knowledge Base Dynamics"*, `263,504` B, SHA-256 `48e5a509329a2ec007f912860e39ed09fe2f7b61076a5288946ace55f82da238`, `24` pp., `56,823` chars, `59,174` B UTF-8) — clean (Horn KB dynamics).
6. **`inria-00150745`** (Florian Letombe & Bruno Zanuttini 2007, *"Une approche DPLL pour l'abduction"*, `280,764` B, SHA-256 `2224e0a994c1075a5d2db5ea3b13a761b38f3a172900a5bb522c7387b8eae930`, `11` pp., `47,283` chars, `49,509` B UTF-8) — clean (DPLL solver, cites Zanuttini 2003 only as background).
7. **`ojs.aaai.org/.../8861/8720`** (Wrona 2014, *"Local-to-Global Consistency Implies Tractability of Abduction"*, `873,701` B, SHA-256 `09991c8b129a3fe2c4f1c43836dc9b5bbb376e8b280e06b4067fa6e2715113d8`, `7` pp., `36,896` chars, `37,797` B UTF-8 — **closes G2 snippet-only residual!**) — clean (uses Zanuttini's Prop. 1 only).
*(Combined with G2 [`2` OA PDFs, `33` pp., `108,736` chars, `112,683` B UTF-8]: **`9` distinct OA PDFs, `201` pp., `586,802` chars, `607,293` B UTF-8**, all clean.)*

## 3. Local, Mandatory Registries & Web Searches
- **`tools/novelty_grep.py`:** `0` lines across `0/757` files (`0.30s`).
- **`tools/isitsolved_watch.py query`:** `jair.1170`, `1106.5263`, `Zanuttini`, `relevance abducible` -> empty; `affine abduction` -> `IIS-C-2776` & `IIS-C-2783` (positive-literal affine abduction, distinct).
- **`palomar_158.xml`:** `0` hits; **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200` (`53,005` B), `0` hits.
- **`HAL`:** `"jair.1170"` (`0`), `"hal-00995230"` (`1` scanned above), `"affine" "abduction" "relevance"` (`0`), `"Zanuttini" "abduction"` (`9`, incl. `hal-00995230`, `hal-00995237` self, `inria-00150745` scanned above, `tel-00995247` 2003 thesis, `hal-00995243` JNPC'02).
- **`Zenodo`:** `0/0/0/0`; **`Figshare`:** `5` noise / `0` / `0`; **`DataCite`:** `1` self / `0` / `3` (incl. `1906.00703` scanned above) / `0`.
- **`HexagonMath`:** `0/0/0/0`; **`LeftToSolve` (`?q=`):** `24` fuzzy / `0` / `1481` fuzzy (top hits unrelated).
- **`arXiv` API:** `all:"Zanuttini" AND all:relevance` (`0`), `all:affine AND all:abduction AND all:relevance` (`0`), `ti:"Choosing What to Observe"` (`2`, incl. `2610.32805v2` scanned above).
- **`GH` issues:** `"jair.1170"` (`0`), `"Zanuttini" "abduction"` (`0`), `"affine" "abduction" "relevance"` (`15` noise).
- **`search_web` (`4` queries):** checked Yukun Yang `2610.32805`, `10.1613/jair.1170`/`1106.5263`, `IsFacet`/faceted affine abduction 2025–2026, and `abduction relevance affine GF(2) Eiter Gottlob`. Zero prior resolutions found.

## 4. Disclosed Residuals
- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`); `S2` `ARXIV:1106.5263` `429` (after `DOI:10.1613/jair.1170` returned `31/31`); `DBLP` (`202` Anubis PoW) & `ECCC` skipped.
- `zbMATH`: `15s` timeouts on `faceted abduction` and `Zanuttini "affine"`.
- Unread paywalled / non-key citers: `Creignou & Zanuttini 2006` (`10.1137/S0097539704446311`), `6` Horn/counting/Boolean-games/disjunctive-closure `OCv2` DOIs, `NZ08`'s remaining `46` `OCv2` citers (incl. `1701.08546v1`, `1604.08229v1`, `apal.2024.103456`, Handbook chapters), `tel-00995247` (2003 French thesis), and `1501.06206` (Horn KB updates).
- Broad `LTS` (`1481`) & `GH` (`15`) tails; MathSciNet, Google Scholar not queried.
