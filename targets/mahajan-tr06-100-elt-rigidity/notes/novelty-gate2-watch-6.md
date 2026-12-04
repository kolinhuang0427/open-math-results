# Gate 2 Novelty Audit (`watch-6`): `targets/mahajan-tr06-100-elt-rigidity/`

- **Checked at:** `2026-12-04T10:53..11:03Z` (`watch-6`)
- **Primary target:** Meena Mahajan & Jayalal Sarma M. N., *"On the Complexity of Rank and Rigidity"*, `ECCC TR06-100` (July 2006, §6 Theorem 18 pp. 14–17; journal *Inf. Process. Lett.* **107**(5):149–153, Aug 2008 `doi:10.1016/j.ipl.2008.02.010`, *"Rigidity of a simple extended lower triangular matrix"*), closing the Theorem 18(2) additive gap $\Gamma_{n,r} \le R_{EL_n}(r+1) \le \Gamma_{n,r} + \ell_{n,r} - 1$ for every $r \ge 1$, $n \ge 3r + 1$, and arbitrary field $\mathbb{F}$ to **exact equality $R_{EL_n}(r+1) = \Gamma_{n,r} + \ell_{n,r} - 1$** via Boundary Row-or-Column Density (`Lemma 5`).
- **Direct verification (`verify.py`):** Ran `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/mahajan-tr06-100-elt-rigidity/verify.py` (`368`L): `PASS (MAHAJAN_TR06_100_ELT_RIGIDITY_PASS, elapsed_ms=442)`, AST `floats=[] Div=[] FloorDiv=[] random=[]`, `0` `__pycache__`, `exit 0`.
- **Repo, catalog & tracker sweeps:**
  - `tools/novelty_grep.py "TR06-100" "1310.1362" "Mahajan" "R_{EL" "elt-rigidity"`: `0` hits on $EL_n$ rigidity (existing `targets/ms10-2009-rigid-q-decidability/` covers $\mathrm{RIGID}_{\mathbb{Q}}$ decidability §§3–5 / *Inf. Comput.* 2010; `mahajan-1512.04386` and `mahajan-1603.04606` are unrelated).
  - `tools/isitsolved_watch.py query "Mahajan" "Sarma" "TR06-100" "rigidity"`: `Sarma`, `TR06-100` -> `counts={}`; `"Mahajan"` / `"rigidity"` returned `0` matching $EL_n$ entries.
  - `watch/snapshots/discovered/CATALOG.json` (`2,570` repos): `0` matches for `TR06-100` or $EL_n$ rigidity.
  - `gh search code` (`"TR06-100"`, `"extended lower triangular" rigidity`, `"Mahajan" "extended lower triangular"`, `"Mahajan" "EL_n"`): `0` matches.
  - Zenodo API (`"extended lower triangular" OR "TR06-100"`): `0` hits.
- **Citation-context & literature checks (2006–Dec 2026):**
  - Crossref (`10.1016/j.ipl.2008.02.010`): `is-referenced-by-count: 1`.
  - OpenAlex (`W2161593287`): `cited_by_count: 1`.
  - OpenCitations (`doi:10.1016/j.ipl.2008.02.010`): `1` citation (`doi:10.1007/s10208-015-9258-8` = `arXiv:1310.1362`; inspected `tools/.arxiv_cache/eprint/1310.1362/matrigidfinal.tex` `L3101–3104` directly — cites Mahajan–Sarma 2008 only in the bibliography).
  - Semantic Scholar on companion *ToCS 2010* paper (`DOI:10.1007/s00224-008-9136-8`, `26/26` citers incl. Ramya `2009.09460` survey, `FominLMSZ17`, `0001V21`, `CernyS26`) and `search_web`: `0` prior closures of $EL_n$'s $\ell - 1$ additive rigidity gap found.
- **Gaps / access limits disclosed:**
  - Elsevier *IPL* **107**(5):149–153 (2008) VoR PDF (`10.1016/j.ipl.2008.02.010`) and Springer *ToCS 2010* PDF are paywalled; Crossref abstract for `10.1016/j.ipl.2008.02.010` is `None`.
  - Semantic Scholar title search for *IPL 2008* returned `HTTP 429` (`MFCS 2007` returned `HTTP 404`), mitigated via Crossref (`1`), OpenCitations (`1`), OpenAlex (`1`), *ToCS 2010* (`26/26` S2 citers), and `search_web`.
- **Verdict:** **PASS (NOVEL / CLEAR)**.
