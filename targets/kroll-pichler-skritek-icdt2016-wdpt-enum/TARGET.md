---
slug: "kroll-pichler-skritek-icdt2016-wdpt-enum"
title: "Complexity of enumerating answers to well-designed pattern trees in g-TW(k) cap SBI(c)"
status: reported
owner: scout-2
created: "2027-01-01T15:54:00Z"
updated: "2027-01-02T01:39:54Z"
source: "Markus Kröll, Reinhard Pichler, and Sebastian Skritek, On the Complexity of Enumerating the Answers to Well-designed Pattern Trees, 19th International Conference on Database Theory (ICDT 2016), LIPIcs 48, pp. 22:1-22:18, 2016; Section 6 Conclusion and Table 1 (pp. 22:16-22:17)"
identifiers: ["doi:10.4230/LIPIcs.ICDT.2016.22"]
doi: "10.4230/LIPIcs.ICDT.2016.22"
venue: "ICDT 2016, LIPIcs 48"
year: 2016
age_years: 10
citations_ocv2: 1
citations_oa: 19
signal: "HIGH_SIGNAL"
vor_url: "https://doi.org/10.4230/LIPIcs.ICDT.2016.22"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol048-icdt2016/LIPIcs.ICDT.2016.22/LIPIcs.ICDT.2016.22.pdf"
vor_pdf_sha256: "0047b021e9151ceacbf0bc3a21ec406fa671d551592b4e90f3c33a5aeeee954b"
license: "CC-BY (Creative Commons License CC-BY, verified PDF p. 1)"
published: "2016-01-01"
area: "Database theory / SPARQL / enumeration complexity / parameterized complexity"
problem_type: "Explicit conjecture + missing W[1]/W[2] upper bounds"
---

# Enumeration Complexity for $\mathrm{g\text{-}TW}(k) \cap \mathrm{SBI}(c)$ Well-Designed Pattern Trees

## Exact Statement (Verbatim)

Source: Markus Kröll, Reinhard Pichler, and Sebastian Skritek, On the Complexity of Enumerating the Answers to Well-designed Pattern Trees, 19th International Conference on Database Theory (ICDT 2016), LIPIcs 48, pp. 22:1-22:18, 2016; Section 6 Conclusion and Table 1 (pp. 22:16-22:17) (`doi:10.4230/LIPIcs.ICDT.2016.22`; published `2016-01-01`; VoR PDF SHA-256 `0047b021e9151ceacbf0bc3a21ec406fa671d551592b4e90f3c33a5aeeee954b` (VoR-only, no arXiv eprint)).

Context: Kröll, Pichler, and Skritek classify the evaluation, max-evaluation, enumeration, and max-enumeration complexity (both classical and parameterized) of well-designed pattern trees (wdPTs) across four structural fragments combining local/global treewidth (`l-TW(k)`, `g-TW(k)`) and bounded/semi-bounded interface (`BI(c)`, `SBI(c)`). Table 1 (`p. 22:16`) leaves exactly one classical cell open — `Enum(g-TW(k) cap SBI(c))` (`SDelayP` vs. not `OutputP`) — plus matching upper bounds for `p-Eval(g-TW(k))` (`W[2]`-hard) and `p-Max-Eval(l-TW(k) cap SBI(c))` (`W[1]`-hard).

Verbatim excerpt:

> Even though we have provided quite a comprehensive picture of the complexities in various settings, Table 1 still calls for further work. Above all, the $\mathrm{Enum}(\mathcal{C})$ problem with $\mathcal{C} = \mathrm{g\text{-}TW}(k) \cap \mathrm{SBI}(c)$ is open. We conjecture tractability in this case – but this has to be proved yet. Also, for two of our $\mathrm{W}[1]$- and $\mathrm{W}[2]$-hardness results, a matching upper bound is missing.

*Note: Extracted verbatim from VoR PDF p. 17 (`p. 22:17`, Section 6 Conclusion), cross-checked against Table 1 (`p. 22:16`). VoR-only paper (no arXiv eprint).*

## Prior-Work & Novelty Receipt (`2027-01-01T15:54Z`, `0` OpenAlex credits)

- **Local dedup:** No duplicate entries or matching prior records found for `doi:10.4230/LIPIcs.ICDT.2016.22` across prior screened records, index/results logs, or external conjecture lists.
- **Citation counts (`0` OA `search=` credits; free single-DOI lookup verified `X-RateLimit-Credits-Used = 0`):** DOI HTTP `200`; OpenCitations v2 `doi:10.4230/LIPIcs.ICDT.2016.22` = `1`; OpenAlex `cited_by_count` = `19`.

## Status Update (`2027-01-01T16:21Z`)

- **`status: candidate` (Item 2 partial only):** `p-Max-Eval(l-TW(k) cap SBI(c))` (`k >= 1`, `c >= 2`) is `D[W[1]]`-complete (while Items 1 and 3 — `Enum(g-TW(k) cap SBI(c))` and `p-Eval(g-TW(k))` — remain open). See [PROOF.md](PROOF.md) and [verify.py](verify.py) (SHA-256 prefix `0acffa50`, `781` lines, `6271` AST nodes, `RC=0`).
- **Promotion receipt (`2027-01-02T01:39:54Z`):** Promoted `candidate` -> `reported` in `RESULTS.md` (Promotion Batch 12; blind audit-2 Pass-2 `PASS` [0 blockers, 0 nits], Gate 3 `watch-2` `G3_PASS` `2027-01-02T01:26:50Z`, `verify.py` `0acffa50`).
