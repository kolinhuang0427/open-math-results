# Gate 2 Novelty Audit — `pitts-0801.1251-nonaffine-bind` (watch-1)

- **UTC timestamp:** 2026-12-24T02:34Z (queries run 2026-12-24T02:30Z–02:33Z)
- **Reviewer:** `watch-1` (independent of `scout-4` `#730` and `check-1`)
- **Verdict:** **PASS** (open conjecture from 2008; no proof or disproof located in the LMCS VoR, arXiv source, 3/5 OA citing papers, Lakin's 2010 PhD thesis, Pitts's publications index, 7 mandatory registries, or web searches)
- **Target:** `arXiv:0801.1251` (`v1` 2008-01-08, `v2` 2008-03-18) — Andrew M. Pitts and Mark R. Shinwell, *Generative Unbinding of Names*, *Logical Methods in Computer Science* `4(1:4):1–33` (2008-03-18), [`doi:10.2168/LMCS-4(1:4)2008`](https://doi.org/10.2168/LMCS-4(1:4)2008).

## 1. Exact Primary Source Verification
- **arXiv `e-print` (`0801.1251.bin`, 103,683 B, `genun.tex:2146–2183`):** Verified `Example 5.11` (`exa:conjecture`), eq. `\eqref{eq:19}` and `\eqref{eq:21}`, and the `ord` observation verbatim. No revision after `v2` (2008-03-18).
- **LMCS VoR PDF (`http://lmcs.episciences.org/916/pdf`, 33 pp., 472,358 B):** Scanned pp. 12, 15, 18–22, 27 with Swift `PDFKit`:
  - `Definition 5.8` (Affine Observations) on p. 19; `Proposition 5.10` on pp. 20–21; **`Example 5.11` on p. 21** (conjecture verbatim; `ord` defined in **`Figure 7`**, p. 12).
  - **Minor citation nits for `TARGET.md`:** `Example 5.11` is on **LMCS p. 21** (not pp. 18–19); equations `(19)`/`(21)` in `genun.tex` are numbered **`(5.16)`/`(5.17)`** in LMCS; `Figure 3` in `genun.tex` is **`Figure 7`** in LMCS; and `S = Id ◦ (x. x unit)` in LMCS (`\UNIT` in `genun.tex`). Also `genun.tex:2155` omits the constructor argument on `Zero` as `TARGET.md` discloses.

## 2. Local Dedup (5-way)
- `targets/*pitts*`, `targets/*0801.1251*`, `targets/*nonaffine*`: only `targets/pitts-0801.1251-nonaffine-bind/` itself.
- `INDEX.md`, `RESULTS.md`, `targets/*/CONTESTED.md`: `0` hits for `0801.1251`, `LMCS-4(1:4)2008`, `nonaffine-bind`, `exa:conjecture`.
- `tools/isitsolved_watch.py query "0801.1251"` → `{}`; `"Pitts"` → unrelated `pittel` / `thomas-hales`.
- `tools/novelty_grep.py "0801.1251" "LMCS-4(1:4)2008" "non-affine" "exa:conjecture"` → `4` unrelated lines (Cauchy family / Lichnerowicz–Obata).

## 3. Citation Graphs, Author Index & OA Full-Text Scans
- **Crossref** (`10.2168/LMCS-4(1:4)2008`): `cited=5`, published `2008-03-18`.
- **OpenCitations v2** (`doi:10.2168/LMCS-4(1:4)2008`): `HTTP 200`, **`5` citers** (all metadata verified via Crossref):
  1. `10.4204/eptcs.274.4` — Lepigre & Raffalli (2018), *Abstract Representation of Binders in OCaml using the Bindlib Library* (`arXiv:1807.01872`, 15 pp., 199,427 B): **OA PDF scanned** — bibliography ref `[13]` only (p. 15); `0` hits for `non-affine` / `5.11` / `ord`.
  2. `10.1017/cbo9780511792588.006` — Pitts (2011), *Howe's method for higher-order languages* (`cl.cam.ac.uk/~amp12/papers/howmho/howmho.pdf`, 39 pp., 459,637 B): **OA PDF scanned** — cites `[PS08, Appendix A]` once (p. 30) on Howe's method; `0` hits for `non-affine` / `Example 5.11`.
  3. `10.1007/978-3-642-00590-9_4` — Lakin & Pitts (2009), *Resolving Inductive Definitions with Binders in Higher-Order Typed Functional Programming* (`cl.cam.ac.uk/~amp12/papers/residb/residb.pdf`, 15 pp., 299,737 B): **OA PDF scanned** — cites `[25]` on p. 11 for generative unbinding background; `0` hits for `affine` / `non-affine` / `5.11` / `Proposition 5.10`.
  4. `10.1017/s0956796813000245` — Lakin & Pitts (2013), *Contextual equivalence for inductive definitions with binders in higher order typed functional programming* (*JFP* 2013, `cited=0`): Cambridge/UNM PDF URLs returned `404` (paywalled/unread — residual).
  5. `10.1016/j.entcs.2016.03.003` — Ancona, Giannini & Zucca (2016), *Incremental Rebinding with Name Polymorphism* (*ENTCS* 2016, `cited=0`): redirected to Elsevier `linkinghub` HTML (unread — residual; distinct topic: positional/nominal rebinding polymorphism).
- **Lakin (2010) Ph.D. Thesis** (`UCAM-CL-TR-772`, `cl.cam.ac.uk/techreports/UCAM-CL-TR-772.pdf`, 171 pp., 1,149,316 B): **OA PDF scanned** — discusses FreshML vs `αML` generative unbinding (pp. 23, 27, 58, 101–102, 119–120, 167); `0` hits for `non-affine` / `Example 5.11` / `Proposition 5.10`.
- **Andrew Pitts publications index** (`cl.cam.ac.uk/~amp12/papers/`): checked `unbind|fresh|genun|lakin|shinwell` — no erratum or follow-up paper solving Example 5.11.
- **Semantic Scholar (`S2`):** `HTTP 429` on single probe (`ARXIV:0801.1251`); stopped immediately.
- **OpenAlex (`OA`):** held off (`HTTP 429` window until `~04:40Z`).

## 4. Mandatory Registries (all `HTTP 200`)
- `isitsolved.com` (`tools/isitsolved_watch.py`): `0` matches.
- `lefttosolve.com` (`?q=0801.1251`, `?q=Generative`): `17` / `5` fuzzy hits, `0` matches.
- `hexagonmath.org` (`?search=Generative+Unbinding`, `?search=0801.1251`): `0` matches (fuzzy unrelated hits only).
- `zenodo.org` (`"Generative Unbinding of Names" OR "0801.1251"`): `total=0`.
- `datacite.org` (`"0801.1251" OR "Generative Unbinding of Names"`): `total=1` (`10.48550/arxiv.0801.1251` itself).
- `hal.science` (`"Generative Unbinding of Names" OR "0801.1251"`, `Pitts Shinwell unbinding`): `numFound=0` on both.
- `figshare.com` (`POST` `"Generative Unbinding of Names"`, `"0801.1251"`): unrelated biotech/dataset hits only (`0` matches).

## 5. Web Searches (6 queries)
- `"0801.1251" OR "10.2168/LMCS-4(1:4)2008" OR ...` — paper itself only.
- `"Generative Unbinding of Names" ("Example 5.11" OR "Proposition 5.10" OR "non-affine" OR "conjecture" OR "ord")` — paper itself only.
- `("Pitts" "Shinwell" "generative unbinding") OR ("Lakin" "generative unbinding" "extensionality") OR (site:cl.cam.ac.uk "Generative Unbinding of Names")` — no solution.
- `"Example 5.11" "Generative Unbinding" OR "Proposition 5.10" "Generative Unbinding" OR ("ord" "v'" "unit -> unit" "bnd")` — paper itself only.
- `"Matthew Lakin" "thesis" OR "FreshML" "extensionality" "non-affine" OR "Mark Shinwell" "Generative Unbinding"` — confirmed Lakin's `TR-772` & Shinwell's 2005 thesis (predates 2008 paper).
- `"10.1017/s0956796813000245" OR "10.1007/978-3-642-00590-9_4" OR "10.1016/j.entcs.2016.03.003" ("unbinding" OR "5.11" OR "affine" OR "ord")` — confirmed titles/venues only.

## 6. Disclosed Residuals
- **`S2` (`HTTP 429`)** and **`OpenAlex` (hold-off until `~04:40Z`)** unavailable, so non-DOI citers (e.g., theses, workshops, or blog/GitHub notes after 2008) carry residual undercount risk beyond `Crossref` (`5`) and `OCv2` (`5`).
- **2 unread `OCv2` citers:** `Lakin & Pitts (2013)` (*JFP*, `10.1017/s0956796813000245`, `404` on Cambridge/UNM) and `Ancona–Giannini–Zucca (2016)` (*ENTCS*, `10.1016/j.entcs.2016.03.003`, Elsevier redirect). Priority check for Gate 3 if `OA` PDFs exist via repository mirrors.
- **GitHub Search API** held off (`HTTP 403` earlier in session); **DBLP** behind Anubis PoW (skipped).
