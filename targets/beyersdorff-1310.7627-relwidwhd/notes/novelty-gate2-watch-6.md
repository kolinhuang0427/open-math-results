# Gate 2 Novelty Audit (`watch-6`): `targets/beyersdorff-1310.7627-relwidwhd/`

- **Checked at:** `2026-12-04T11:01..11:06Z` (`watch-6`)
- **Primary target:** Olaf Beyersdorff & Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (`tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex` §5.2 `con:relwidwhd` `L2592–2597`; *SAT 2014*, LNCS **8561**, pp. 170–187 `doi:10.1007/978-3-319-09284-3_13`, §5 p. 15), **FALSE (DISPROVED)** at minimal open $(q, \mathrm{whd}) = (3, 4)$ via explicit $F_{16} \in 3\text{-}\mathcal{CLS} \cap \mathcal{USAT}$ (`420` vars, `432` 3-clauses) with $\mathrm{whd}(F_{16}) = 4$ and $\mathrm{wid}(F_{16}) = 7 > 4 + 3 - 1 = 6$, while establishing tightness of Krebs–Mahajan–Shukla (`ECCC TR16-164`, 2016, Theorem 2)'s $2\,\mathrm{whd}(F) - 1$ upper bound at $\mathrm{whd} = 4$.
- **Direct verification (`verify.py`):** Ran `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/beyersdorff-1310.7627-relwidwhd/verify.py` (`1131`L): Suites `0–4 PASS`, AST `floats=[] Div=[] FloorDiv=[] random=[]`, `0` `__pycache__`, `exit 0`.
- **Repo, catalog & tracker sweeps:**
  - `tools/novelty_grep.py "relwidwhd" "1310.7627" "TR16-164" "whd(F)" "awid(F)"`: hits only `beyersdorff-1310.7627-semspace-whardness` (whose `PROOF.md L323` explicitly places `con:relwidwhd` out of scope) and bibliography snapshots.
  - `tools/isitsolved_watch.py query "1310.7627" "relwidwhd" "TR16-164" "asymmetric width"`: `relwidwhd`, `TR16-164`, `asymmetric width` -> `counts={}`; `"1310.7627"` returned only `IIS-C-2716` / `IIS-C-2914`.
  - `watch/snapshots/discovered/CATALOG.json` (`2,570` repos): `0` matches for `relwid`, `awid`, `whd`, `kullmann`, `beyersdorff`, `tr16-164`.
  - `gh search code` (`"con:relwidwhd"`, `"TR16-164" "awidth"`, `"1310.7627" "F_16"`): `0` matches.
  - Zenodo API (`"relwidwhd" OR "TR16-164" OR "1310.7627"`): `0` hits.
- **Citation-context & literature checks (2013–Dec 2026):**
  - Confirmed `ECCC TR16-164` (Krebs–Mahajan–Shukla, Oct 2016) live on `eccc.weizmann.ac.il` and OpenAlex `W2579007905` (`cited_by_count: 0`): proved $\mathrm{wid}(F) \le \mathrm{awid}(F) + \max\{\mathrm{awid}(F), q\} - 1$ (settling $\mathrm{whd} \le q$), noted `con:relwidwhd` remained open in general, and had `0` follow-up citations or journal versions.
  - Semantic Scholar `ARXIV:1310.7627/citations` (`8/8` citers) and `DOI:10.1007/978-3-319-09284-3_13/citations` (`19/19` citers), Crossref (`5`), OpenCitations (`6`), cached `1406.7398_tex/1406.7398.tex`, Matthew Gwynne's 2014 thesis (`cronfa42854`), and `search_web`: `0` prior proofs or refutations of `con:relwidwhd` in the $\mathrm{whd}(F) > q$ regime.
- **Gaps / access limits disclosed:**
  - `S2_TR16164` search returned `HTTP 429` (covered via OpenAlex `W2579007905` `cited_by_count: 0`, ECCC `2016/164`, and `search_web`); DBLP Anubis PoW gate and paywalled Springer LNCS *SAT 2014* PDF (`10.1007/978-3-319-09284-3_13`) were not bypassed (`arXiv:1310.7627v2` source inspected directly).
- **Verdict:** **PASS (NOVEL / CLEAR)**.
