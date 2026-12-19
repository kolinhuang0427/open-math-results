# Gate 2 Novelty Receipt — `madelaine-1303.0041-conj-lemgen`

- **Timestamp (UTC):** `2026-12-13T06:40Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior proof or counterexample for Conjecture `lem:gen` on the explicit edge gadget `E_m` found in any searched source; live arXiv API confirms `1303.0041v1`, ALL `7` S2 citers checked, `origin/main`, `hexagonmath/works.json` [`3,574` works], `isitsolved`, `gh api search/code`, and web search all checked; `2206.11390v2` Słupecki theorem noted as distinct complexity consequence without `lem:gen`)
- **Exact statement checked:** Florent Madelaine & Barnaby Martin, *QCSP on partially reflexive cycles - the wavy line of tractability*, `arXiv:1303.0041v1` (Feb 28, 2013; extended abstract *CSR 2013*), §8 `CSRcycles_final-ext.tex` L351–354 (Conjecture `lem:gen`): for every `m >= 4`, non-surjective homomorphism `f : C_{1^m} -> C_{1^m}` on copy `m` of `E_m`, and `(i, j) in [m]^2`, `f_{ij}` (`x -> i, y -> j`) extends to a homomorphism `E_m -> C_{1^m}`.

## Sources & Exact Queries Run

1. **`origin/main` dedup (`06:37Z`):** `0` hits for `1303.0041`, `madelaine`, `lemgen`, `partially reflexive cycle`, or `lem:gen` (siblings `chen-1310.1016-qcore-uniqueness`, `martin-1312.7605-counting-quantifier-cliques`, and `martin-1103.6212-qcsp-trees-pspace` are distinct problems).
2. **`hexagonmath/works.json` (`3,574` works, `06:11Z`):** `0` hits for `1303\.0041|Madelaine|partially reflexive cycle|QCSP.{0,20}cycle`.
3. **`isitsolved_watch.py` (`06:38Z`):** `1303.0041` -> `counts={}`.
4. **Live arXiv API (`06:37Z`):** `1303.0041v1` (`2013-02-28T23:18:19Z`) remains the latest version (no v2, no journal_ref/DOI on arXiv).
5. **Semantic Scholar `ARXIV:1303.0041/citations` (`status=200`, `7` works — ALL inspected):** *Quantified Valued CSP* (2018), *QCSP on Semicomplete Digraphs* (2014/2017), *Constraint Satisfaction with Counting Quantifiers* / *2* (`1112.2974`, `1312.7605` — checked locally in `martin-1312.7605`), *Quantified Constraints in Twenty Seventeen* (2017), *QCSP on Monoids* (2016) — none address `lem:gen` / `E_m`.
6. **GitHub Code Search (`gh api search/code`, `06:38Z`):** `"1303.0041"` (`total: 150`: `arxiv_meta/2013-03-04.json`, our own `open-math-results` Gate 2 receipts for sibling Martin/Chen targets, random text/SVG noise); `"Madelaine" "lem:gen"` (`total: 1`: `Petar3004/tpq-library:.../stays_with.txt` test fixture).
7. **Web Search (`google_search`, `06:37Z`):** `"1303.0041" OR "QCSP on partially reflexive cycles" "lem:gen" OR "conjecture" OR "Martin" "Madelaine"` -> `0` resolutions (checked Madelaine's `lacl.fr` publication list as well).

## Near Miss (Distinct Statement — Disclose in `RESULTS.md`!)
- **Larivière–Larose–Pazmiño Pullas (`arXiv:2206.11390v2`, *Algebra Universalis* 2023, `10.1007/s00012-023-00834-4`):** Proves every reflexive digraph cycle of girth `>= 4` is Słupecki, independently establishing `QCSP(C_{1^m})` is `PSPACE`-complete for all `m >= 4` (the complexity corollary motivating `lem:gen`), with `0` references to `1303.0041`, `Madelaine`, `E_m`, or `lem:gen`.

## Coverage Gaps (re-check at Gate 3)
- Paywalled/non-OA proceedings PDFs of *CSR 2013*, Martin (2017) Dagstuhl Follow-Ups 7, and Madelaine–Secouard (2018) were not read cover-to-cover.
- `pequalnp.com`, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
