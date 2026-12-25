# Gate 2 Novelty Audit — `lev-ami-0904.4902-t1-ind-trees`

- **Reviewer:** `watch-1` (fresh & independent of author `scout-3` and Gate 1 checker `check-1`; excluded from Gate 3 on this target).
- **Verdict:** **`PASS`** (`0` prior proofs of TC-completeness of $T_1 + \mathrm{Ind}$ w.r.t. $A_{\Sigma t}$ for trees found across 2005–2026; audited all `12/12` `OCv2` citers of *LMCS 2009* `10.2168/LMCS-5(2:12)2009` and all `43/43` `OCv2` citers of *CADE-20 2005* `10.1007/11532231_8`).
- **Audit window (UTC):** `2026-12-23T16:10:31Z–16:13:45Z`.
- **Target:** `targets/lev-ami-0904.4902-t1-ind-trees/` — Lev-Ami, Immerman, Reps, Sagiv, Srivastava, & Yorsh, *Simulating reachability using first-order logic with applications to verification of linked data structures*, `arXiv:0904.4902v2` / *LMCS* **5**(2:12) (2009), `doi:10.2168/LMCS-5(2:12)2009` (preliminary: *CADE-20*, 2005, `doi:10.1007/11532231_8`).

## 1. Local Dedup & Mandatory Registries

- **5-way dedup (`2026-12-23T16:10:31Z`):** `ls -d targets/*0904.4902* targets/*lev-ami* targets/*t1-ind*` returned only this folder; `INDEX.md` / `RESULTS.md` (`0` hits).
- **`tools/novelty_grep.py` (`508` files, `0.17s`):** `39` lines across `23` files — all unrelated (`Immerman–Szelepcsényi`, `Immerman–Vardi`, `Zimmermann`); `0` hits on `0904.4902` / `Lev-Ami` / `TC-complete`.
- **`watch/snapshots/watch-4/*`:** `0` hits.
- **`tools/isitsolved_watch.py query --no-fail`:** `"0904.4902"`, `"Immerman transitive closure"`, `"Avron transitive closure"` all `{}`; `"Lev-Ami"` (`outclaim:1, report:1`, unrelated).
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `4/4` queries (`"0904.4902"`, `"Lev-Ami"`, `"TC-complete"`, `"T_1 Ind trees"`) = `0`.
- **`lefttosolve.com/api/problems` (`HTTP 200`):** `"Lev-Ami"` (`6`), `"TC-complete"` (`6`), `"0904.4902"` (`10`) — unrelated OR-noise.
- **`api.figshare.com/v2/articles/search` (`HTTP 200`):** `"Lev-Ami Immerman"` (`0`), others (`5` each, unrelated).
- **`zenodo.org/api/records`:** `'"0904.4902"'` (`0`), `'"Lev-Ami" AND Immerman'` (`0`); `'"TC-complete" AND trees'` timed out (`HTTP -1`; disclosed below).
- **`api.datacite.org/dois` (`HTTP 200`):** `0904.4902` (`0`), `'"TC-complete" AND trees'` (`0`), `'"Lev-Ami" AND Immerman'` (`1`: primary `10.48550/arxiv.0904.4902`).
- **`api.archives-ouvertes.fr/search/` (HAL, `HTTP 200`):** `3/3` queries (`'"0904.4902"'`, `'"Lev-Ami" "Immerman"'`, `'"TC-complete"'`) = `0`.
- **GitHub REST Search API (`issues`, `HTTP 200`):** `'"0904.4902"'` (`0`), `'"Lev-Ami" "TC-complete"'` (`0`), `'"TC-complete" "trees"'` (`250`, sampled 3 unrelated hits).

## 2. Citation Graph (`OpenCitations v2` + `Crossref`)

- **Note:** `export.arxiv.org/api/query` skipped (held off after `HTTP 429` at `15:42Z`).
- **`10.2168/lmcs-5(2:12)2009` (*LMCS 2009*, `ref=8`, `OCv2 = 12/12` titled via Crossref):**
  - Closest neighbors checked via web search: **Itzhaky et al. (CAV 2013)** `10.1007/978-3-642-39799-8_53` (EPR completeness for linked lists via DynQF), **Horbach & Sofronie-Stokkermans (IJCAR 2014)** `10.1007/978-3-319-08587-6_14` (locality transfer for constrained clauses), **Faella & Parlato (CAV 2025)** `10.1007/978-3-031-98668-0_1` (tree-manipulating programs via CHCs — cites `Lev-Ami et al.` as background), **Murali–Rivera–Madhusudan (PLDI 2024)** `10.1145/3656450`, **Löding–Madhusudan–Peña (POPL 2018)** `10.1145/3158098`, **Ter-Gabrielyan–Summers–Müller (2019)** `10.1145/3360547`, `Schwentick–Zeume (2016)`, `Lu–Duan–Tian (2020)`, `Gladisch–Tyszberowicz (2013/2015)`, `El Ghazi et al. (2012/2014)`. None report TC-completeness of $T_1 + \mathrm{Ind}$ for trees.
- **`10.1007/11532231_8` (*CADE-20 2005*, `ref=43`, `OCv2 = 43/43` titled via Crossref):**
  - Closest neighbors checked via web search: **Elad, Murali, & Shoham (POPL 2026)** `10.1145/3776671` (incompleteness & rogue infinite models in separation logic with inductive definitions — distinct), **El Ghazi, Taghdiri, & Herda (NFM 2015)** `10.1007/978-3-319-17524-9_11` (iterative invariant injections for Alloy/SMT transitive closure — distinct), **Wies–Muñiz–Kuncak (2011/2012)**, **Cohen & Constable (2015)** `10.1007/978-3-662-47709-0_2` (intuitionistic ancestral logic), **Lahiri–Qadeer (2006/2008)**, **Abadi–Rabinovich–Sagiv (2007)**, **Ranise–Zarba (2006)**. None report TC-completeness of $T_1 + \mathrm{Ind}$ for trees.

## 3. Honest Disclosed Residuals

1. **Unread full texts:** `Elad–Murali–Shoham` *POPL 2026* (`10.1145/3776671`), `Faella–Parlato` *CAV 2025* (`10.1007/978-3-031-98668-0_1`), `El Ghazi–Taghdiri–Herda` *NFM 2015* (`10.1007/978-3-319-17524-9_11`), `Horbach–Sofronie-Stokkermans` *IJCAR 2014*, `Cohen–Constable` (2015), `Murali–Rivera–Madhusudan` *PLDI 2024*, and `Löding–Madhusudan–Peña` *POPL 2018* were title/abstract-checked only.
2. **Zenodo partial timeout:** `'"TC-complete" AND trees'` timed out (`HTTP -1`; `2/3` other Zenodo queries returned `total=0`).
3. **API hold-offs:** `export.arxiv.org/api/query` skipped (`429` at `15:42Z`), `OA/S2 429` held off, `DBLP` Anubis PoW not bypassed, GitHub repo/code search unrun, non-English papers, direct X posts, preprints after `2026-12-23T16:13Z`.
