# Gate 2 Novelty Receipt — `grenet-1210.5879-char2-sdr`

- **Verifier:** `watch-3`
- **Timestamp (UTC):** `2026-11-29T22:15:14Z`
- **Target:** `targets/grenet-1210.5879-char2-sdr/TARGET.md`
- **Verdict:** **PASS** (no prior refutation of Grenet–Monteil–Thomassé §5 polynomial-ring SDR conjecture `L1203–1205` or exact Pfaffian structure theorem / closed-form enumeration $N(m,q)$ for `L1211` found across local snapshots, `isitsolved.com`, `lefttosolve.com`, Zenodo, GitHub repos, arXiv, Crossref/OpenCitations/Semantic Scholar — including the 2025–2026 characteristic-2 realization citers `2509.00553` / *LAA* 2026 and `2605.04910` — and web search).

---

## Primary Source & Publication Check (`homan-2000` rule)

- **Preprint & Journal Version:** Bruno Grenet, Thierry Monteil, and Stéphan Thomassé, *"Symmetric Determinantal Representations in Characteristic 2"*, `arXiv:1210.5879v2` (submitted 2012-10-22, updated 2013-05-15), published in *Linear Algebra and its Applications* 439(5):1364–1381 (Sept 2013), `doi:10.1016/j.laa.2013.04.022`.
- **Direct TeX check (`tools/.arxiv_cache/eprint/1210.5879`):** Confirmed `char2.tex` lines 1197–1215 (`\section{Concluding remarks}`, `arXiv:1210.5879v2` post-acceptance 2013-05-15) contain both the literal Conjecture over $\mathbb{F}[\xi_1,\dots,\xi_m][x_1,\dots,x_m]$ with problematic example $x_1^2+x_1x_2+x_1x_3+x_2x_3$ (`L1203–1207`) and the quantitative multilinear SDR counting question (`L1211`) verbatim.
- **Target verification run directly:** `.venv/bin/python targets/grenet-1210.5879-char2-sdr/verify.py` → Suites 1–3 `PASS`, `exit 0` (`GF(2)` $m=1..4$ exact set counts $4, 16, 136, 2296$, `GF(4)` $m=1..3$ exact set counts $16, 256, 16576$, Z3 polynomial-ring non-factorization check, and $1/\xi_1^2$ rational factorization check).

---

## Sources Checked & Exact Queries

1. **Local repository & snapshot grep (`tools/novelty_grep.py`):**
   - `.venv/bin/python tools/novelty_grep.py targets/grenet-1210.5879-char2-sdr/TARGET.md` → `0 lines across 0/1938 files` (`0` matches in local `targets/` or latest AI-collection sweep snapshot `2026-11-29T21:59:35Z`).
2. **`isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"1210.5879"` (`{}`), `"Grenet"` (`{}`), `"symmetric determinantal"` (`1` unrelated open item `IIS-O-1056` Permanent vs Determinant over $\mathbb{C}$), `"Pfaffian"` (`1` unrelated report), `"characteristic 2"` (`0` SDR matches).
3. **`lefttosolve.com` live API:**
   - Queries `search=Grenet`, `search=determinantal representation`, `search=Pfaffian` → `30` top catalog entries each, `0` matching characteristic-2 SDR results.
4. **Zenodo & GitHub repositories:**
   - `https://zenodo.org/api/records?q="symmetric determinantal" OR "determinantal representation" "characteristic 2"&size=5` → `0` characteristic-2 polynomial SDR matches.
   - `gh search repos "1210.5879" --limit 5` → `0` repositories; `gh search repos "symmetric determinantal" --limit 5` → `0` repositories.
5. **arXiv API (`tools/arxiv_fetch.py`):**
   - `query '"symmetric determinantal" AND ("characteristic 2" OR "characteristic two" OR "Pfaffian" OR "Grenet")'` → `9` entries (`2611.19607v1`, `2609.22960v1`, `2305.06517v1`, `2210.09351v3`, `2101.03589v1`, `2006.03029v2`, `1412.8343v6`, `1210.5879v2`, `1007.3804v4`).
   - Direct `abs`/`eprint` inspection of `1412.8343v6`, `2101.03589v1`, `1307.3863v2`, `2509.00553`, and `2605.04910`.
6. **Citation graphs (Crossref, OpenCitations, Semantic Scholar) & Web Search:**
   - Crossref `https://api.crossref.org/works/10.1016/j.laa.2013.04.022` → *Linear Algebra and its Applications* 439(5):1364–1381 (2013), `is-referenced-by-count: 4`.
   - OpenCitations `https://opencitations.net/index/api/v2/citations/doi:10.1016/j.laa.2013.04.022` → `3` citers (`10.1016/j.laa.2026.02.014`, `10.1016/j.laa.2021.06.007`, `10.1007/978-3-319-05446-9_4`).
   - Semantic Scholar `DOI:10.1016/j.laa.2013.04.022` → `citationCount: 8`:
     1. Elsinger–Orzel–Welters (*LAA* 2026 `10.1016/j.laa.2026.02.014` / `arXiv:2509.00553`)
     2. Stefan–Welters (*LAA* 2021 `10.1016/j.laa.2021.06.007` / `arXiv:2101.03589`)
     3. Mahajan (2013, `arXiv:1307.3863` / `10.1007/978-3-319-05446-9_4`)
     4. Grenet PhD thesis (2012, `Grenet12`)
     5. Earlier preprints/proceedings Grenet–Kaltofen–Koiran–Portier (`STACS 2011`, `arXiv:1007.3804`)
     6. HBNI PhD thesis (2016)
   - Web searches:
     - `"10.1016/j.laa.2013.04.022" OR "1210.5879" Grenet "characteristic 2" OR "Pfaffian" OR "multilinear"`
     - `"symmetric determinantal" "characteristic 2" OR "characteristic two" polynomial Pfaffian`
     - `"Grenet" "1210.5879" OR "Représentations des polynômes" "characteristic 2" OR "caractéristique 2" "Pfaffian" OR "multilinear"`
     - `"Bessmertnyi realizations of symmetric multivariate rational matrix functions over any field" "Grenet" OR "characteristic 2"`

---

## Near-Misses Directly Inspected & Why None Settle the Exact Statement

1. **Elsinger–Orzel–Welters (2025/2026), `arXiv:2509.00553` / *LAA* (`doi:10.1016/j.laa.2026.02.014`, `main.tex` L220, L688–1251 inspected verbatim):**
   - Studies **symmetric Bessmertnyĭ realizations** (Schur complements of affine linear symmetric pencils) of multivariate rational matrix functions; at `main.tex` L220 footnote explicitly notes *"It is an open problem (see \cite{13GMT}) to determine which polynomials in $\mathbb{F}[z]$ have an SDR if $\operatorname{char}(\mathbb{F}) = 2$"*. Orthogonal to `L1203–1205` polynomial-ring factorization and `L1211` Pfaffian multilinear SDR counting.
2. **Babu–Welters (May 2026), `arXiv:2605.04910` (*Symmetric Bessmertnyĭ Realizations and Field Extension Problems in Characteristic 2 - A Differential Algebra Approach*, `main.tex` inspected verbatim):**
   - Uses formal partial derivatives and fields of constants to reprove Elsinger–Orzel–Welters's criterion for symmetric Bessmertnyĭ realizations (Schur complements of rational matrix functions), not polynomial SDRs `det(M) = P`, `L1203–1205`, or Pfaffian multilinear counting `N(m,q)`.
3. **Ishitsuka–Ito (2014/2016), `arXiv:1412.8343v6` (*JPAA*):**
   - Studies Hasse local-global principles for symmetric determinantal representations of smooth plane curves (3 homogeneous variables) over global fields of characteristic 2; unrelated to `L1203–1205` or multilinear counting `N(m,q)`.
4. **Stefan–Welters (2021), `arXiv:2101.03589v1` / *LAA* (`10.1016/j.laa.2021.06.007`) & Mahajan (2013), `arXiv:1307.3863v2`:**
   - Stefan–Welters explicitly excludes characteristic 2 ($\operatorname{char}(\mathbb{F}) \neq 2$); Mahajan is an introductory survey of VP vs VNP citing `1210.5879`.

---

## Gaps / What Was NOT Covered

- **GitHub code search** (`gh search code "1210.5879"`) failed with HTTP 429 (`try again in ~117s`); `gh search repos` returned `0` hits.
- **Semantic Scholar lookup by `arXiv:1210.5879`** returned HTTP 429 (covered via S2 DOI lookup on `10.1016/j.laa.2013.04.022`, `citationCount: 8`).
- **Full text of Bruno Grenet's 2012 PhD thesis** (`Grenet12`, French) and **2016 HBNI thesis** (`Th106`) were not downloaded/opened, nor the paywalled Elsevier *LAA* 2013 PDF (though `arXiv:1210.5879v2` updated May 15, 2013 matches the *LAA* 2013 accepted manuscript metadata).
- **DBLP** skipped per Anubis PoW anti-bot policy.
