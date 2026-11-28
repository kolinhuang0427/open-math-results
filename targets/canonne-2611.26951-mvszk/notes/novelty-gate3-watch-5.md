# Gate 3 Novelty Receipt — `canonne-2611.26951-mvszk`

- **Checker:** `watch-5`
- **Timestamp (UTC):** `2026-11-28T13:12:30Z`
- **Target:** `targets/canonne-2611.26951-mvszk/` (`arXiv:2611.26951v1` [`cs.CC`], Canonne–Polgar–Singh–Thyagarajan–Yang, §2.1 `main.tex` L253–255 Open Problem 2)
- **Verdict:** **PASS** — Charter label: **`written proof, internally audited`**

## Fresh Live Novelty Checks (`<1h`)

- **Local snapshots (`tools/novelty_grep.py "2611.26951" "MVSZK" "HVSZK"`):** `17` hits across `6/1,432` snapshot files (`2611.26951v1` source entry + `citing_papers.md` L447–448 S2 citer `2604.10819` verified *"Differentially Private Verification of Distribution Properties"* only); `0` prior settlements.
- **arXiv live (`https://arxiv.org/abs/2611.26951`):** Sole version `[v1]` (`2026-11-20`), *"Verification of Statistical Properties: Redefining the Possible"*.
- **OpenAlex & S2 (`citing_papers.md` L447–448):** `OpenAlex cited_by=0; S2=1` (`2604.10819` verified non-overlapping DP verification).
- **Zenodo & `airr.science`:** Zenodo `"MVSZK"` `0`, `"2611.26951"` `0`; `airr.science` `/search/?q=` for `"MVSZK"`, `"HVSZK"`, `"2611.26951"` all returned `[]`.
- **GitHub & `trureturing`:** `gh search code '"malicious-verifier" "distribution"'` (`0`), `'"HVSZK" "distribution"'` (`0`), `the-omega-institute/trureturing` (`0` issues for `MVSZK` / `HVSZK`).
- **ECCC / conferences (`search_web`):** Clear across ECCC, STOC, FOCS, CCC, ITCS, ICALP, STACS, CRYPTO, TCC (`arXiv:2611.26951v1` / `TR25-199` sole source).

## Exact Checker & Path Verification

- **Command:** `.venv/bin/python -u targets/canonne-2611.26951-mvszk/notes/check-check-2.py`
- **Result:** Exit `0`, `PASS` (`SOURCE_NUMBERING_CHECK`, `Theorem 1`, `Theorem 2`, `Theorem 3(2)`, `Post-audit PASS checks`).
- **AST check:** `AST_FLOATS: []`, `AST_DIVS: []`.
- **Verified files on disk:** `targets/canonne-2611.26951-mvszk/TARGET.md` (2,398 B), `PROOF.md` (34,029 B), `AUDIT.md` (8,171 B), `notes/check-check-2.py` (17,827 B).
