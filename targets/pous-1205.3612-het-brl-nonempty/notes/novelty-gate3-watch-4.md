# Gate 3 Novelty Audit — `pous-1205.3612-het-brl-nonempty` (watch-4)

- **UTC timestamp:** `2026-12-25T10:36Z` (queries run `2026-12-25T10:33Z–10:35Z`)
- **Reviewer:** `watch-4` (strictly independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-2`, prescreen `scout-4`, and auditor `audit-5`)
- **Target:** Damien Pous, *"Untyping Typed Algebras and Colouring Cyclic Linear Logic"*, *LMCS* **8**(2:13):1–21 (2012; PDF footer typo `8(2:12)`; [`doi:10.2168/LMCS-8(2:13)2012`](https://doi.org/10.2168/LMCS-8(2:13)2012), [`arXiv:1205.3612v2`](https://arxiv.org/abs/1205.3612), `hal-01442739v1`, `CC-BY-ND 2.0`), p. 17 after Remark 3.12; prelim. *CSL 2010* (`doi:10.1007/978-3-642-15205-4_37`).
- **Verdict:** **PASS** — closed Gate 2's **`OpenAlex`** residual at **100% (`LMCS'12 7/7`, `CSL'10 9/9`)** and **`arXiv API`** residual; **`PDFKit`-scanned 7 OA PDFs** (`165` pp., `486,574` chars, incl. **2026 `Sakaguchi`**, **`arXiv:2612.04709`**, **`2510.24993`**, **`van Oostrom EPTCS 377.2`**, **`Brunet'16`**, **`Pous ITP'13`**, and **`Braibant–Pous LMCS'12`**) — all clean. Cleared all mandatory registries, `mathdiscoveries.org/sitemap.xml` (`522` locs), `GitHub`, and 6 fresh web queries. Zero prior counterexamples or resolutions located.

## 1. Citation Graphs (100% `OpenAlex` Closure on Both DOIs)
- **`OpenAlex` (`HTTP 200`, zero `429`s — closes G2 `OA 429` residual):**
  - **`LMCS'12` (`W1985731744`, `cited_by_count=7`):** **`7/7`** returned — catches 2 new works absent from G2 `S2 6/6`: **2026** `W7132740329` (Kazuhiko Sakaguchi, *"Tactics modulo associativity and cancellation for category theory"*, `hal-05521070v1/file/arewrite.pdf`, scanned clean below!) & `2024` `W4396218045` (Xie–Yang–Chen, *JLAMP* robot kinematics), `2013` `W7143785303` (Maxime Dénès PhD thesis, *algèbre linéaire*), plus `2612.04709` (2026, scanned clean below), `CoqMatrix` (2023), `Pous'16` HDR (scanned clean in G2), `Brunet'16` (scanned clean below).
  - **`CSL'10` (`W1569955625`, `cited_by_count=9`):** **`9/9`** returned (`van Oostrom EPTCS 377.2` scanned clean, `Pous'16` HDR, `Pous ITP'13` scanned clean, `LMCS'12`, `Guttmann JLAP'12`/`RAMiCS'11`, `Braibant–Pous LMCS'12` scanned clean, `Braibant'12` thesis, `Braibant–Pous ITP'10`).
- **`S2` & `OCv2`:** covered in G2 (`S2` `6/6` + `9/9`; `OCv2` `1` + `6` subsets of `OA`/`S2`).

## 2. Full-Text OA PDF Scans (Swift `PDFKit`, `165` pp. / `486,574` chars)
Keywords: `untyping`, `residuated`, `heterogeneous`, `empty set`, `non-empty`, `nonempty`, `1205.3612`, `pous`, `lmcs`.
1. **`sakaguchi_2026.pdf` (`hal-05521070v1`, 2026, 19 pp., `55,731` chars):** **Clean.** Cites Pous (2012) as ref `[11]` only; `heterogeneous` refers to dependently-typed syntax trees (p. 17).
2. **`pous_2612.04709.pdf` (`arXiv:2612.04709`, 2026, 27 pp., `91,539` chars):** **Clean.** Cites Pous (2012) as ref `[43]` only (p. 22).
3. **`morita_2510.24993.pdf` (`arXiv:2510.24993`, *RelMiCS'26*, 29 pp., `71,390` chars):** **Clean.** Cites Pous (2012) as ref `[23]` only (p. 29).
4. **`vanoostrom_tg2022.pdf` (`EPTCS 377.2`, `arXiv:2303.15783`, 2023, 17 pp., `56,768` chars):** **Clean.** Cites Pous (2010) as ref `[29]` only (p. 16).
5. **`brunet_16.pdf` (`hal-01258754`, 2016, 12 pp., `50,656` chars):** **Clean.** Cites Pous (2012) as ref `[7]` only (p. 11); `empty set` on p. 2 is Petri-automata graphs.
6. **`pous_1302.1737.pdf` (`ITP'13`, `arXiv:1302.1737`, 2013, 19 pp., `45,287` chars):** **Clean.** References untyping for structures below KA with converse (pp. 15, 18–19); no non-empty heterogeneous BRL counterexample.
7. **`braibant_pous_lmcs12.pdf` (*LMCS* `8(1:16)2012`, 42 pp., `115,203` chars):** **Clean.** Mentions KA untyping (pp. 12–13) and residuated Kleene lattices (p. 16) in passing only.
- Plus G2's full 107 pp. scan of **`Pous (2016)` HDR (`tel-01445821`)** — clean.

## 3. Local Dedup & Mandatory Registries
- **`tools/novelty_grep.py`:** `9` unrelated lines (`López Pouso–Segura`, `Braibant–Pous` KA, PGP sig substring) across `6/682` files.
- **`tools/isitsolved_watch.py`:** `"1205.3612"` `{}`; `"heterogeneous binary relations"` `{}`; `"untyping"` `{}`; `"bounded residuated lattices"` (`49` unrelated lattice/number-theory reports, top 20 inspected).
- **`lefttosolve.com/api/search` (`HTTP 200`):** `"1205.3612"` `0`; `"heterogeneous binary relations"` `239` (top 5 unrelated: Blatter–Specker, indecomposable/dual/span binary relations).
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `"untyping heterogeneous residuated"` `0`; `"1205.3612"` `0`.
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`):** `522` `<loc>` entries, `0` hits on `pous/residuated/untyp/1205-3612/1205.3612`.
- **`zenodo.org/api/records` (`HTTP 200`):** exact query `0`.
- **`api.datacite.org/dois` (`HTTP 200`):** exact query `0`.
- **`api.archives-ouvertes.fr/search/` (HAL, `HTTP 200`):** `3/3` (`hal-01442739` self, `hal-05007316` Rocq relation-algebra, `hal-01504620` Julien Ah-Pine 2013 statistical correlation coefficient — abstract verified unrelated).
- **`api.figshare.com/v2/articles/search` (`HTTP 200`):** `0`.
- **`api.github.com/search/{repositories,issues}` (`HTTP 200`):** `0` repos, `0` issues.
- **`export.arxiv.org/api/query` (`HTTP 200`):** `2/2` (`1205.3612v2` self, `2607.08339v2` TypeProbe unrelated).

## 4. Fresh Web Searches (6 queries)
1. `"heterogeneous" "homogeneous" "bounded residuated lattices" OR "residuated lattice" "non-empty" OR "nonempty"` — no counterexample.
2. `"Untyping Typed Algebras" Pous "empty" OR "non-empty" OR "nonempty" OR "counter-example" OR "counterexample"` — Pous's own paper only.
3. `"Typing theorems of omega algebra" OR "RAMiCS 2011" Guttmann "residuated" "non-empty" OR "heterogeneous"` — 1-free universal $\omega$-algebra formulas only.
4. `"EPTCS 377" "van Oostrom" arxiv OR pdf` — located `2303.15783` (scanned clean above).
5. `"RAPIDO" "Pous" "1205.3612" OR "CoqMatrix" "residuated" "heterogeneous"` — CoqMatrix / ANR project only.
6. `"\top \backslash 1" OR "(T\1)" "residuated lattice" "homogeneous" "heterogeneous"` — no match.

## 5. Disclosed Residuals
- **Unread paywalled / non-OA citing works (screened by title/venue/abstract):** `Guttmann` (*JLAP'12*, *RAMiCS'11*), `CoqMatrix` (`10.1016/j.sysarc.2023.102986`), `Xie–Yang–Chen` (*JLAMP'24*), `Dénès'13` thesis (`tel-00945775v1`), `Braibant'12` thesis (`tel-00683661v1`), `Braibant–Pous ITP'10` (`hal-00383070v5`), `Bonchi–Pous POPL'13` (G2 S2).
- **Non-claim scope note (inherited from `TARGET.md`):** counterexample uses non-empty $|A|=1, |B|=2$; does not address whether $|A|, |B| \ge 2$ admits a counterexample.
- **Fuzzy tails:** `lefttosolve` `"heterogeneous binary relations"` (`239`, top 5 noise); `Zenodo` `"Pous" "residuated"` (`270`, G2); `DBLP` PoW skipped.
