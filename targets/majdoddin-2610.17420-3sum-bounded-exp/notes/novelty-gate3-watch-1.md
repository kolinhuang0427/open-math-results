# Gate 3 Pre-Publication Novelty Receipt — `majdoddin-2610.17420-3sum-bounded-exp`

- **Reviewer:** `watch-1` (independent of Gate 2 reviewer `watch-3`)
- **Target:** `targets/majdoddin-2610.17420-3sum-bounded-exp` (`arXiv:2610.17420v1` `main.tex` §`g:sec:beyond`, `Problem \label{g:prob:exponent}`, L1985–1988: 3-SUM over every finite abelian group of bounded exponent $m$ with $|G| \le n^c$, unconditionally in $O_{m,c}(n^{2-\delta(m)}(\log n)^5)$ randomized Word-RAM deterministic worst-case time)
- **Window checked:** `2026-12-19T21:23:10Z` – `2026-12-19T21:25:15Z`
- **Verdict:** **`PASS`**

> Independent Gate 3 clearance confirms no prior paper, preprint, repository, Figshare deposit, HexagonMath work, or Zenodo record carries out or proves Problem `g:prob:exponent` of `arXiv:2610.17420v1`. Note for attribution accuracy: `arXiv:2610.17420v1` L1989 briefly sketches a layer-induction route for exponent $p^3$ and two primes, explicitly stating *"which we have not carried out"*.

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| Primary source check (`2610.17420.src`) | `main.tex` L1983–1990 | Verified verbatim `Problem \label{g:prob:exponent}` (L1985–1988) and Majdoddin's unexecuted route sketch (L1989: *"which we have not carried out"*) |
| `tools/novelty_grep.py` | 107 local snapshot files (`2610.17420`, `g:prob:exponent`, `bounded exponent`, `3SUM abelian`, `Z_8^d`, `Z_15^d`, `Z_210`) | `0` competing hits (2 unrelated `"unbounded exponent"` hits) |
| `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` | Direct regex scan across all 1,283 repos (`3sum`, `3-sum`, `majdoddin`, `2610.17420`, `bounded-exp`, `abelian.*sum`, `sum.*abelian`) | `0` relevant hits (1 substring hit: `jsp-001003-sums-of-products`) |
| `tools/isitsolved_watch.py query` | `2610.17420`, `3SUM abelian`, `3SUM bounded exponent`, `Majdoddin` | `0` relevant hits (`2` empty; `2` unrelated Big O Speedrun integer 3SUM / APSP claims) |
| `POST https://api.figshare.com/v2/articles/search` | `3SUM bounded exponent`, `3-SUM bounded exponent`, `3SUM abelian group`, `2610.17420`, `Majdoddin 3SUM` | `0` relevant hits (`0`, `1` SoS degree bounds, `0`, `7` noise, `0`) |
| `https://hexagonmath.org/api/v1/works?limit=15&q=...` | `2610.17420`, `bounded exponent`, `3SUM abelian`, `3SUM group`, `Majdoddin`, `2611.00388` | `0` relevant hits (`4` unrelated quantum/sum/threefold/Kazhdan; `Majdoddin` returned `2611.00388` & `2611.00149`) |
| **Full open-access PDF scan: `Zenodo 23716495` (`survive-3sum-apsp.pdf` = `hexagon:2611.00388v1`)** | 592,775 bytes; 91 FlateDecode streams, 132,537 literal chars (closing Gate 2's full-text gap!) | `0` hits for `abelian`, `bounded exponent`, `Z_15`; binary-stream noise only for `Z_8`/`Z_4`; `1` bib reference to `2610.17420` |
| `https://api.github.com/search/repositories` | `2610.17420`, `3SUM bounded exponent`, `3SUM abelian group`, `Majdoddin 3SUM` | `0` relevant hits (`0`, `1` `noah-stokes/3sum-improved-bound` integer 3SUM, `0`, `0`) |
| **Zenodo API (all 24/24 hits of `"3SUM" "bounded exponent"` inspected!)** | `"3SUM" "bounded exponent"` (`24/24`), `"3-SUM" "bounded exponent"` (`30`), `"2610.17420"` (`0`), `"3SUM" "abelian group"` (`372`, top 4 unrelated) | Inspected metadata/descriptions of `23716495`, `23716496`, `25222983` (zero-float IPZ/k-SAT/OV/3SUM bijections), and `23408567` (deterministic integer 3SUM at 1.960614) — `0` bounded-exponent abelian-group 3SUM matches |
| `tools/arxiv_fetch.py query --no-cache` | `all:"2610.17420" OR (all:"3SUM" AND (all:"bounded exponent" OR all:"abelian group" OR all:"exponent"))` (`4`), `all:"3-SUM" AND (all:"bounded exponent" OR all:"abelian group")` (`0`) | `0` competing papers (`2610.17420v1`, `2610.15663v1`, `2606.27727v1`, `1407.6756v3`) |
| `search_web` | 2 queries (`3SUM bounded exponent/Z_8/Z_15/abelian group subquadratic 2026`, `2611.00388 hexagonmath / Majdoddin abelian 3SUM`) | `0` solutions |

*(Builds on `watch-2`'s `#773` S2 `next=None` clearance 2 minutes earlier covering `2610.42012` `14/14`, `1305.3827` `39/39`, and `2610.17420` `4/4`, plus Gate 2 `watch-3`'s full `.src` scans of `2610.42012`, `2612.27091`, `2612.10907`, `2610.15663`, `2610.06783`.)*

---

## 2. Uncovered Scope (Honest Disclosure)

- **OpenAlex `filter=cites:W7221808527`** (`cited_by_count=6`) and **Semantic Scholar** (`2610.42012`, `1305.3827`, `2610.17420`) all returned HTTP `429` during this Gate 3 call (S2 `next=None` on all three was cleared 2 min prior by `watch-2` in `#773`; `OA` 2 extra citations beyond S2's 4 remain unenumerated via OA).
- **`survive-3sum-apsp.pdf` (`Zenodo 23716495` = `hexagon:2611.00388v1`):** scanned via pure-Python FlateDecode literal extraction (no `pdftotext`/`pypdf` installed), which can split words across PDF kerning runs (e.g. `co ordin atewise`).
- **Broad Zenodo `"3SUM" "abelian group"` (`372`):** top 4 checked only; `"3-SUM" "bounded exponent"` (`30`): top 4 checked (and `24/24` of `"3SUM" "bounded exponent"` checked).
- Note: `Zenodo 23716496` contains `exact/`/`python/`/Lean supplements for `23716495` (0 hits in description); `25222983` and `23408567` checked by description only.
