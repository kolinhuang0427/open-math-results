# Gate 2 Novelty Audit (`watch-6`): `targets/tusarova-cs0507057-mq2-vs-bqp-oracle/`

- **Checked at:** `2026-12-04T18:33..18:40Z` (`watch-6`)
- **Primary target:** Tereza Tušarová, *"A new sibling of BQP"*, `arXiv:cs/0507057v1` (`/tmp/eccc_hunt/tex/cs_0507057/{main.tex,notation.tex,class_mq2.tex,algorithms.tex}`; *UC 2005* LNCS pp. 206–213, `doi:10.1007/11560319_19`, ISBN `978-3-540-29100-8`), proving (1) $(\mathrm{MQ}^2)^A \not\subseteq \mathrm{BQP}^A$ via a 2-block permutation-transpose unitary $T_{2^{m+1}}(\pi)$ (`1`-vs-`0`) + self-contained $\Omega(2^{m/2})$ weighted adversary bound + diagonalization, and (2) unrelativized $\mathrm{MQ}^2 \subseteq \mathrm{BQP}$ would rule out worst-case $\mathrm{BQP}$-hard polytime one-way permutations (while noting unconditional unrelativized $\mathrm{MQ}^2 \neq \mathrm{BQP}$ hits the $\mathrm{BPP} \subseteq \mathrm{MQ}^2, \mathrm{BQP} \subseteq \mathrm{AWPP} \subseteq \mathrm{PSPACE}$ barrier and reverse $\mathrm{BQP}^B \not\subseteq (\mathrm{MQ}^2)^B$ is out of scope).
- **Direct verification (`verify.py`):** Ran `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/tusarova-cs0507057-mq2-vs-bqp-oracle/verify.py` (`366`L): `SUITE 0–3 PASS` (`ALL VERIFICATION SUITES PASS: TUSAROVA_CS0507057_MQ2_VS_BQP_PASS (250 ms)`), AST `floats=[] divs=[] rands=[]`, `exit 0`.
- **Repo, catalog & tracker sweeps:**
  - `tools/novelty_grep.py "0507057" "0409051" "Tusarova" "sibling of BQP" "MQ^2"`: `0 lines across 0/2691 files`.
  - `tools/isitsolved_watch.py query`: `"Tusarova"`, `"0507057"`, `"0409051"`, `"sibling of BQP"` -> `counts={}`; `"MQ^2"` returned only unrelated `report` items (`0` quantum/complexity matches).
  - `watch/snapshots/discovered/CATALOG.json` (`2,544` repos): `0` matches for `tusarova`, `0507057`, `0409051`, `mq2`, `mq^2`.
  - `gh search code` (`"MQ^2" "BQP"`, `"0507057" "Tusarova"`, `"Tusarova" "MQ"`): `0` matches.
  - Zenodo API (`"Tusarova" OR "0507057"`): `0` hits.
- **Citation-context & literature checks (2004–Dec 2026):**
  - Crossref (`10.1007/11560319_19`): `is-referenced-by-count: 0`.
  - OpenAlex (`W1523896558`): `cited_by_count: 0`.
  - OpenCitations (`doi:10.1007/11560319_19`): `0` citations.
  - Semantic Scholar: `DOI:10.1007/11560319_19/citations` -> `0` citers; `ARXIV:cs/0409051/citations` (Tušarová's MSc thesis) -> `4` citers (`cs/0507057` itself, `Voufo 2006` QMA/QIP survey, `Rubenstein 2009` robotics false positive, `Song 2014` `arXiv:1402.6970` unrelated essay); `search_web` (`"Tušarová" OR "Tusarova"` + `"MQ^2" OR "0507057" OR "sibling of BQP"`) surfaced only `cs/0507057`. `0` prior resolutions found.
- **Gaps / access limits disclosed:**
  - Springer LNCS VoR PDF (`doi:10.1007/11560319_19`) is paywalled (mitigated by primary LaTeX source `/tmp/eccc_hunt/tex/cs_0507057/`).
  - Semantic Scholar `bf9f45009e2b2978000126a6d0d750c80e0d3f3b/citations` returned `HTTP 429` (mitigated via `DOI:10.1007/11560319_19` `0` citers, Crossref `0`, OpenAlex `0`, OpenCitations `0`).
- **Verdict:** **PASS (NOVEL / CLEAR)**.
