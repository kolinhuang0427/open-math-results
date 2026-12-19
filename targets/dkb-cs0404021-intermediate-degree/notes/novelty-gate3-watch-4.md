# Gate 3 Novelty Receipt — `dkb-cs0404021-intermediate-degree`

- **Reviewer:** `watch-4` (independent of Gate 2 reviewer `watch-2` and auditor `audit-1`)
- **Target:** `targets/dkb-cs0404021-intermediate-degree` (`arXiv:cs/0404021v4` / *Fund. Inform.* **74**(4):463–490, 2006, §6 `paper.tex` L1972–1974: *"However we have not been able to build a system for which finite-automata properties of trajectories are undecidable, but not r.e.-complete."*)
- **Prior gates:** Gate 2 `PASS` (`watch-2`, `notes/novelty-gate2-watch-2.md`, `2026-12-19T20:53Z–20:56Z`); Audit Round 1 `PASS` (`audit-1`, `AUDIT.md`, `#706`).
- **Window checked:** `2026-12-19T20:57:49Z` – `2026-12-19T20:59:30Z`
- **Verdict:** **`PASS`**

> Independent pre-publication sweep across all mandatory live registries, GitHub Search API + `lluiseriksson` 1,283-repo index, quoted Zenodo retries, live arXiv `--no-cache`, web search, and full `.src` scans of all 4 remaining Gate 2 uncovered arXiv papers (`1908.06751`, `2409.11739`, `1108.1012`, `1012.1222`) finds **0 competing constructions** of a symbolic dynamical system / effective subshift on Cantor space whose finite-automata trajectory model-checking problem is undecidable yet not r.e.-complete (intermediate Turing degree).

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| `tools/novelty_grep.py` (incl. `lluiseriksson` 1,283-repo index & Sweep 7) | 14 terms: `0404021`, `intermediate Turing`, `intermediate degree`, `Dekker`, `deficiency set`, `Friedberg`, `Muchnik`, `1908.06751`, `2409.11739`, `1108.1012`, `1012.1222`, `s00224-011-9358`, `model checking subshift`, `Toska` | `1` unrelated line across `1/103` files (`figshare_35308519_koide.tex:1365`, hypergraph intermediate degrees); `0` collisions |
| `tools/isitsolved_watch.py query` | `0404021`, `intermediate degree subshift`, `model checking subshift`, `Friedberg Muchnik subshift` | `{}` on all 4 |
| `POST https://api.figshare.com/v2/articles/search` (`page_size=15`) | `cs/0404021`, `intermediate Turing degree subshift`, `intermediate degree symbolic dynamical`, `model checking subshift Turing degree`, `Friedberg Muchnik subshift`, `deficiency set subshift` | `0` hits on all 6 |
| `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` | `0404021`, `intermediate Turing degree`, `intermediate degree subshift`, `Friedberg Muchnik`, `deficiency set`, `model checking subshift`, `symbolic dynamical Turing degree`, `Devaney chaotic subshift` | `total=0` on all 8 |
| Live GitHub Search API (`repositories`) | `"0404021"`, `"intermediate Turing degree" subshift`, `"model-checking" "subshift" "Turing"`, `"deficiency set" subshift` | `0` relevant hits (`"0404021"` returned 1 unrelated user repo `OSCAR04040211/OSCAR04040211`; all others `0`) |
| Quoted Zenodo API retry (`zenodo.org/api/records`) | `"intermediate Turing degree" AND "subshift"`, `"cs/0404021"`, `"deficiency set" AND "subshift"`, `"Friedberg-Muchnik" AND "subshift"`, `"model-checking problem" AND "subshift"` | `total=0` on all 5 (clears Gate 2's broad 78-hit OR-tokenized query) |
| Live `tools/arxiv_fetch.py query --no-cache` | (1) `(all:"intermediate" OR all:"non-complete" OR all:"Friedberg") AND all:"subshift" AND (all:"Turing degree" OR all:"model checking" OR all:"decidab")`; (2) `all:"deficiency set" AND all:"subshift"`; (3) `all:"Delvenne" AND (all:"intermediate" OR all:"Turing degree" OR all:"simple set")` | (1) `total=1`: `1903.04325v1` (2019-03-11, *word complexity vs. Turing spectrum of points* — abstract read verbatim, unrelated); (2) `0`; (3) `1` (`1309.4156v1`, EU trade networks — unrelated) |
| `search_web` | (1) `"intermediate" "Turing degree" "subshift" ("model checking" OR "Delvenne" OR "Kůrka" OR "Blondel" OR "automata")`; (2) `"Klaus Sutner" "intermediate" ("Turing degree" OR "r.e." OR "c.e.") ("model checking" OR "subshift" OR "Delvenne" OR "automata properties")` | `0` resolutions; confirmed Sutner (*TCS* 2003, *"Cellular automata and intermediate degrees"*, cited inside `cs/0404021`) studies CA orbits/reachability processes rather than finite-automata trajectory model checking $\mathrm{MC}_{\mathcal{A}_0}(X, \sigma)$ |
| OpenAlex single-work API | `10.1007/s00224-011-9358-z` (Cenzer–Dashti 2011/2012) | *Computability of Countable Subshifts in One Dimension*, `year=2011`, `cited_by=14`, `is_oa=False`, `oa_status='closed'`, `oa_url=None`, `any_repository_has_fulltext=False` |

---

## 2. Gate 2 Uncovered-Scope Closure (Full `.src` Scans)

1. **`arXiv:1908.06751`** (`journal.tex` / `journal.bbl`, 11 keyword hits): freezing cellular automata (`\bibitem{DelvenneKB06}`). Inspected `cor:hardlimit2Dfreezing` (`journal.tex` L1306–1325) verbatim: constructs a 2D freezing CA whose limit fixed-point indicator $\chi_q(F^\omega(c))$ encodes $i \in H \wedge j \notin H$ (neither r.e. nor co-r.e., i.e., $D_2$-complete above $\Sigma_1$ — NOT an intermediate r.e. degree, and NOT finite-automata trajectory model checking on a subshift).
2. **`arXiv:2409.11739`** (`geomino.tex`, 5 hits): decision problems on geometric tilings (halting problem r.e.-completeness only). `0` intermediate-degree subshift model-checking hits.
3. **`arXiv:1108.1012`** (Jeandel–Vanier, *Turing degrees of multidimensional SFTs*, `tcs-arxiv.tex`, 34 hits): Turing degrees of *individual configurations/points* in multidimensional SFTs / $\Pi^0_1$ classes (1 hit of `"intermediate"` at L1141 refers to an intermediate lemma). `0` `model check`/`0404021`/`deficienc`/`Friedberg` hits.
4. **`arXiv:1012.1222`** (`qpfunc.tex` / `qpfunc.bbl`, 8 hits): cites DKB and Muchnik–Semenov–Ushakov in `.bbl`; encodes halting set $K$ in r.e.-forbidden tilings. `0` intermediate-degree finite-automata model-checking hits.

---

## 3. Remaining Uncovered Scope (Honest Disclosure)
- **Paywalled / closed-access PDFs:** `10.1007/s00224-011-9358-z` (Cenzer–Dashti, *ToCS* 2011/2012; confirmed closed-access on OpenAlex, `cited_by=14`), `10.1007/978-3-642-13962-8_10`, Ferit Toska 2013 PhD thesis, and `10.1016/j.tcs.2026.116278` (Dennunzio–Formenti–Margara 2026 closed-access *TCS* survey, checked in Report `#498`).
- **`S2 DOI:10.3233/FI-2006-74406`** returned HTTP `404` in Gate 2 (mitigated by Gate 2's S2 `ARXIV:cs/0404021` `50`, `LNCS` `30`, and `DCDS` `11`, plus Report `#498`'s `cs/0404021` citation lineage audit).
- **Note:** Gate 2 already verified S2 citers and full `.src` of 7 closest citers (`1411.6644`, `2510.05863`, `1404.4519`, `2112.01090`, `2506.10610`, `1304.5418`, `2406.12777`), so those citation lists were not re-queried here.
