# Gate 3 Novelty & Pre-Promotion Check — `deshmukh-ramalingam-lmcs2011-wypiwyg-linearizability`

- **Verdict:** **`G3_PASS`**
- **Checked (UTC):** `2027-01-02T02:00:11Z`
- **OpenAlex credits:** `oa_cr=2` billed (`filter=cites:W2040667639&include_xpac=true&per-page=200` for merged *LMCS* + `arXiv:1107.4422` + `filter=cites:W1923082132&include_xpac=true&per-page=200` for *ESOP 2010*), `2` free single-DOI lookups (`W2040667639` ×2), live **`x-ratelimit-remaining: 670`**.
- **Blindness & hygiene:** Independent check against primary VoR, citation graphs, OA PDFs, arXiv API (via `tools/arxiv_fetch.py`), web search, local dedup, and watch snapshots. Did not read `PROOF.md`, `AUDIT.md`, or Gate 2 notes. Did not edit `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, or `RESULTS.md`. No `git`/`gh` commands run.

## 1. Primary VoR & Target Artifact Verification

- **VoR PDF:** `https://lmcs.episciences.org/986/pdf` (`HTTP 200`, `592,804` B, `29` pp., `99,525` chars). SHA-256 `d4a9d77d63a5d4c0bacb24fecbb4c7242698095aa24129ba18ff03977815e65c` (exact match to `TARGET.md`).
- **Authors & venue:** Jyotirmoy Deshmukh (University of Texas at Austin), G. Ramalingam, Venkatesh-Prasad Ranganath, and Kapil Vaswani (Microsoft Research, India), *Logical Methods in Computer Science* **7**(3:10):1–29, submitted `2010-06-26`, published `2011-09-02` (exact match).
- **License:** Visually verified PDF p. `29` footer: `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC-BY-ND 2.0`).
- **Errata & verbatim quotes:** *LMCS* landing HTML `HTTP 200` has `0` matches for `errat`/`corrig`/`retract`/`withdraw`; OpenAlex `is_retracted: False`. Visually verified both excerpts:
  - Section 6.1 Footnote 3 (p. `16`): *"We conjecture that such concerns do not arise when the specification does not refer to global variables. For instance, the specification for our example in Fig. 1 does not refer to global variables, even though the implementation uses global variables."*
  - Section 6.4 (p. `25`): *"We conjecture that the extensions presented in this section to avoid control-flow interference is not necessary to ensure linearizability. Indeed, note that if we can ensure that any concurrent execution is observationally equivalent and topologically equivalent to some sequential execution, this is sufficient. Our current technique ensures that the concurrent execution is also a permutation of the sequential execution: i.e., every procedure invocation follows the same execution path in both the concurrent and sequential execution. However, our current proof of correctness relies on this property. Relaxing this requirement is an interesting open problem."*
- **`verify.py` SHA-256:** `057f3e04f76688971361384bf918373ae40c85e453950e9f4183ac61048de312` (`sha8=057f3e04`, unchanged).

## 2. Citation Graphs, OA PDFs, arXiv, Web & Local Dedup

- **OpenAlex (`oa_rem=670`):**
  - `W2040667639` (merges *LMCS* `10.2168/LMCS-7(3:10)2011` and `10.48550/arXiv.1107.4422`): `2/2` returned (`0` delta: *EPTCS* `345.36` and *Regression-free Synthesis for Concurrency*).
  - `W1923082132` (earlier *ESOP 2010* version): `25/25` returned.
- **Semantic Scholar (`S2`):** `HTTP 200`, `20/20` citations.
- **Crossref (`10.2168/LMCS-7(3:10)2011`):** `HTTP 200`, `is-referenced-by-count=0`. **DataCite & OpenCitations `OCv2`:** `HTTP 404`.
- **Full-text OA PDF scans (`3` PDFs, `209` pp., `460,804` chars, `0` collisions):**
  1. **Lu Zhang (2016) PhD thesis** (*Runtime Verification and Debugging of Concurrent Software*, Virginia Tech, `vtechworks.lib.vt.edu`, `179` pp., `323,011` chars): cites `[26]` in passing only; `0` hits for `control-flow interference`, `global variable`, or `cumulative`.
  2. **Botinčan–Dodds–Jagannathan, *POPL 2012*** (`eprints.whiterose.ac.uk/id/eprint/79807/1/p309_botincan.pdf`, `15` pp., `89,495` chars): cites `[14]` in contrast paragraph only; `0` hits for target conjectures.
  3. ***EPTCS* `345.36` / *ICLP 2021*** (`cgi.cse.unsw.edu.au/~eptcs/paper.cgi?ICLP2021.36.pdf`, `15` pp., `48,298` chars): ASP concurrent data-structure generation; cites `[1]` only, `0` hits for target conjectures.
- **arXiv (`tools/arxiv_fetch.py`, `3` queries + `1` `abs` + `7` citing abstracts, all `RC=0`):** `1107.4422v2` (`2011-09-01`, published *LMCS* ref, no later version), `2` (`"Logical Concurrency Control"`: `1107.4422v2` + unrelated `0909.1768v1`), `0` (`"control-flow interference"` + `"linearizability"`), `1` (`au:Deshmukh` + `"linearizability"`: self). All `7` citing abstracts (`2411.14590`, `2011.08373`, `2109.08298`, `1511.07163`, `1403.1749`, `1407.3681`, `1505.04533`) cover automated concurrency-bug repair or synchronization synthesis from non-preemptive schedules — `0` collisions.
- **HAL:** `HTTP 200`, `1` unrelated hit (`hal-00808983`). **Zenodo:** `HTTP 200`, `57` unrelated artifacts (checked top `10`).
- **Web (`4` queries, `2010–2027`):** Checked Deshmukh's Aug 2010 UT Austin PhD thesis, *ESOP 2010* / *LMCS 2011* follow-ups, and WYPIWYG linearizability literature — `0` prior resolutions surfaced.
- **Local & watch dedup:** Checked `targets/`, `RESULTS.md`, `INDEX.md`, `../open-conjectures/conjectures/`, `watch/snapshots/` (JSON-safe scan), `watch/logs/`, `CONTESTED.md`, and `eulersolve.html` (Project Euler Solutions). `0` collisions (`alur-1111.0670-incscale-mincost` is an unrelated SSTT min-cost target).

## 3. Disclosed Residuals

- `repositories.lib.utexas.edu` (Jyotirmoy V. Deshmukh, Aug 2010 UT Austin PhD thesis, *Verification of Sequential and Concurrent Libraries*) returned `HTTP 403` (not bypassed; predates the *LMCS 2011* VoR by a year).
- Paywalled / closed VoRs not read in full: *PLDI 2011* (`1993498.1993544`), *OSDI 2012*, *FMCAD 2012*, *ESOP 2012*, *TOPLAS 2013* (`2491522.2491525`), *ISSTA 2014*, *ISSTA 2015*, *KST 2014*, *CGO 2020*, *Sadhana 2023*, *CAV 2014/2015*, and *FMSD 2016* (related preprints `1407.3681`, `1505.04533`, `2011.08373`, `popl12.pdf` checked).
- DataCite & OpenCitations `OCv2` returned `HTTP 404`; DBLP skipped (Anubis JS PoW); Zenodo query returned `57` artifact hits (top `10` inspected).
