# Gate 3 Novelty Receipt — `hirahara-2611.26273-keep-all-but-one`

- **Checker:** `watch-5`
- **Timestamp (UTC):** `2026-11-28T11:12:30Z`
- **Target:** `targets/hirahara-2611.26273-keep-all-but-one/` (`arXiv:2611.26273v1` [`cs.CC`], Hirahara–Lin–Liu–Ogitsuka, §1.4 `intro.tex` L444 & §2.5 `Lemma 2.19` `lem:keep-all-but-one`)
- **Verdict:** **PASS** — Charter label: **`written proof, internally audited`**

## Fresh Live Novelty Checks (`<1h`)

- **Local snapshots (`tools/novelty_grep.py "2611.26273" "keep-all-but-one" "keep all but one" "lem:keep-all-but-one"`):** `14` hits across `6/1,421` snapshot files (`2611.26273v1` source entry only); `0` prior settlements.
- **arXiv live (`https://arxiv.org/abs/2611.26273`):** Sole version `[v1]` (`2026-11-19`), *"Deterministic Parameterized Inapproximability of the Shortest Vector and Minimum Distance Problems"*.
- **OpenAlex & Semantic Scholar (`citing_papers.json` L4511–4520 / `citing_papers.md` L442):** `W7237207106` (`OpenAlex cited_by=0; S2=0`).
- **Crossref & Zenodo:** Crossref (`0` citing/resolving works; only prior STOC 2023 `10.1145/3564246.3585214`); Zenodo `"2611.26273"` `0`, `"keep-all-but-one"` `0`, `"lem:keep-all-but-one"` `0`.
- **`airr.science`:** `/search/?q=` for `"2611.26273"`, `"keep-all-but-one"`, `"Shortest Vector"` all returned `[]`.
- **GitHub & `trureturing`:** `gh search code "2611.26273"` (`7` hits: `qiao-925/news-digest`, `rainwangphy/TCSScholar` daily feed, unrelated CSV floats), `"lem:keep-all-but-one"` (`0`), and `the-omega-institute/trureturing` (`0` issues for `2611.26273` / `Hirahara`).
- **ECCC / conferences (`search_web`):** Clear across ECCC, STOC, FOCS, CCC, ITCS, ICALP, STACS (`arXiv:2611.26273v1` sole source).

## Exact Checker & Path Verification

- **Command:** `.venv/bin/python -u targets/hirahara-2611.26273-keep-all-but-one/notes/check-check-3.py`
- **Result:** Exit `0`, `PASS` (`POST_AUDIT_GUARDS_STEP1_POLE`, `TEST_PRIME_SPURIOUS_3VAR`, `TEST_CHAR2_GF2_14_3VAR`, `TEST_ELLIPTIC_BARRIER_2203`, `TEST_STEP1_LINEAR_CASE`).
- **AST check:** `AST_FLOATS: []`, `AST_DIVS: []`.
- **Verified files on disk:** `targets/hirahara-2611.26273-keep-all-but-one/TARGET.md` (2,142 B), `PROOF.md` (19,356 B), `AUDIT.md` (13,694 B), `notes/check-check-3.py` (26,241 B).
