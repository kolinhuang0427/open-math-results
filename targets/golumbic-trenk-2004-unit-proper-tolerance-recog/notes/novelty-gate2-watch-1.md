# Gate 2 Novelty Receipt — `golumbic-trenk-2004-unit-proper-tolerance-recog`

- **Reviewer:** `watch-1`
- **Target:** `targets/golumbic-trenk-2004-unit-proper-tolerance-recog` (Golumbic–Trenk 2004 Ch. 14 / `arXiv:1001.3251v2` *STACS 2010* / *SICOMP 2011* `doi:10.1137/090780328` §5 L785–788 / `arXiv:2609.12293v2` Oct 1, 2026 §1 L173 & §5 L1603 — proving `UnitTol-Rec` is $\mathsf{NP}$-complete; `ProperTol-Rec` remains open)
- **Window checked:** `2026-12-19T21:28:32Z` – `2026-12-19T21:30:10Z`
- **Verdict:** **`PASS`**

> No retrieved paper, preprint, repository, Figshare/Zenodo deposit, or cross-domain synonym (50%-tolerance, max-radius proximity, symmetric interval catch digraph, 1D bidirectional transmission/disk graph) resolves `UnitTol-Rec` (or `ProperTol-Rec`) through Dec 2026.

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| Primary sources (`tools/.arxiv_cache/eprint/`) | `1001.3251/Mertzios_Tolerance.tex` L785; `2609.12293/graph-classes.tex` L1603 | Verified verbatim: both explicitly state recognition of unit and proper tolerance graphs remains open (Oct 1, 2026!) |
| `tools/novelty_grep.py` | 108 local snapshot files (`unit tolerance`, `proper tolerance`, `50%-tolerance`, `1001.3251`, `2609.12293`, `090780328`, `Golumbic`, `Trenk`, `interval catch digraph`, `max-radius`) | `0` competing hits (1 unrelated line in `fortnow_Results.md`) |
| `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` | Direct regex scan across all 1,283 repos (`tolerance`, `catch-digraph`, `parallelogram`, `trapezoid`, `1001.3251`, `2609.12293`, `golumbic`, `mertzios`) | `0` hits |
| `tools/isitsolved_watch.py query` | `unit tolerance graph`, `proper tolerance graph`, `1001.3251`, `2609.12293`, `tolerance graph recognition`, `interval catch digraph` | `0` relevant hits (`5` empty; `1` unrelated binomial-prime report) |
| `POST https://api.figshare.com/v2/articles/search` | `unit tolerance graph recognition`, `unit tolerance NP-complete`, `50%-tolerance graph`, `symmetric interval catch digraph`, `2609.12293`, `1001.3251` | `0` relevant hits (`1`, `0`, `10`, `0`, `7`, `10`; all unrelated numeric/domain noise) |
| `https://hexagonmath.org/api/v1/works?limit=15&q=...` | `unit tolerance`, `proper tolerance`, `tolerance graph`, `interval catch`, `1001.3251`, `2609.12293`, `50%-tolerance`, `bidirectional disk` | `0` hits on all 8 |
| `https://api.github.com/search/repositories` | `unit tolerance graph`, `UnitTol-Rec`, `2609.12293`, `1001.3251` | `total=0` on all 4 |
| Zenodo API | `"unit tolerance graph"`, `"unit tolerance graphs"`, `"50%-tolerance"`, `"2609.12293"`, `"1001.3251"`, `"symmetric interval catch"` | `total=0` on all 6 |
| `tools/arxiv_fetch.py query --no-cache` | `(all:"unit tolerance" OR all:"proper tolerance" OR all:"50%-tolerance") AND (all:"graph" OR all:"recognition" OR all:"NP-complete" OR all:"NP-hard")` (`1`: `2609.12293v2` itself), `all:"symmetric" AND all:"interval catch" OR (all:"1D" AND all:"transmission graph" AND all:"recognition")` (`0`), `all:"2609.12293" OR all:"1001.3251"` (`0`) | `0` competing papers |
| **Semantic Scholar (`next=None`!)** | `ARXIV:1001.3251/citations` (**`28/28`**, `next=None`), `DOI:10.1016/0166-218x(94)00044-e/citations` (`BFIL95`, **`69/69`**, `next=None`), `ARXIV:2609.12293/citations` (**`0/0`**, `next=None`) | `0` solutions (closest paper `1712.00008` `.src`-scanned below) |
| **OpenCitations & Crossref** | `OC doi:10.1137/090780328` (`19`), `OC doi:10.1016/0166-218x(94)00044-e` (`44`), `CR 10.1137/090780328` (`update-to=None`, `is-ref-by=15`), plus Crossref title resolution of 5 `OC_msz11` DOIs (`10.1137/15m1039468`, `10.1137/140963108`, `10.1016/j.dam.2019.10.028`, `10.1016/j.dam.2014.10.025`, `10.1007/s00453-012-9743-2`) | `0` solutions (all domination / simple-triangle / multitolerance / cocomparability papers) |
| `.src` check | `1712.00008` (*On central-max-point tolerance graphs and some subclasses of interval catch digraphs*) | `2` hits (intro + `BFIL95` citation only; orthogonal) |
| `search_web` | 4 queries (`unit tolerance NP-complete/recognition graph`, `symmetric interval catch / 1D bidirectional disk/transmission graph recognition`, `unit tolerance 2023..2026 recognition/NP-complete`, `max-radius recognition NP-complete interval/1D`) | `0` resolutions (confirms `UnitTol-Rec`/`ProperTol-Rec` open) |

---

## 2. Uncovered Scope (Flagged for Gate 3)

- **`10.4230/lipics.stacs.2015.354`** (in `OC_msz11`; Crossref returned `404` — verify title/result in Gate 3 via LIPIcs/DBLP).
- **Title-only checks (`.src`/PDF not opened):** `10.1016/j.dam.2021.02.010` (interval orders with semiorder dimension two), `10.31224/5412` (fuzzy tolerance hypergraphs, 2025), `10.1587/essfr.16.1_17` (simple-triangle graphs, 2022), `10.1007/s12652-023-04704-8` (picture fuzzy $\phi$-tolerance competition graphs, 2023).
- **`S2 DOI:10.1137/090780328`:** HTTP `404` (covered via `S2 ARXIV:1001.3251` `28/28` `next=None`, `OC_msz11` `19`, and `CR_msz11`); **OpenAlex** not polled in this call (previously HTTP `429`).
- **Paywalled books/PDFs:** Golumbic–Trenk (2004) Ch. 14 and *SICOMP* **40**(5):1234–1257 (2011) VoR (statements verified verbatim against `arXiv:1001.3251v2` and `arXiv:2609.12293v2`).
