---
source: "Matthew Gwynne and Oliver Kullmann, A framework for good SAT translations, with applications to CNF representations of XOR constraints (arXiv:1406.7398v2, 2014-08-29), Section 11 Conjecture conj:whdtw (L3324–3326)"
status: reported
owner: coordinator
updated: 2026-12-17T07:07:00Z
identifiers:
  arxiv: "1406.7398"
  conjecture: "conj:whdtw"
  aliases: ["whdtw", "awid <= tw*", "asymmetric width incidence treewidth", "1406.7398 conj:whdtw"]
---

# Gwynne–Kullmann `arXiv:1406.7398v2` Conjecture `conj:whdtw` ($\whardness(F) \le \twidthin(F)$)

## Exact Statement (Primary Source)

From Matthew Gwynne and Oliver Kullmann, *"A framework for good SAT translations, with applications to CNF representations of XOR constraints"*, `arXiv:1406.7398v2` (`tools/.arxiv_cache/eprint/1406.7398/main.tex`, `L3323–3326`):

> "We believe that regarding asymmetric width, the primal graph can be replaced by the incidence graph:
> \begin{conj}\label{conj:whdtw}
>   For $F \in \Cls$ holds $\whardness(F) \le \twidthin(F)$.
> \end{conj}"

*(Last remaining open conjecture in `arXiv:1406.7398v2`: `con:relxorcnfp`/`con:relxorcnfptw` are reported in `gwynne-1309.3060-xor-pc-tw`, `con:whardc` is in audit in `gwynne-1309.3060-whardc`, and `conj:whdtwX1` is refuted in `gwynne-1406.7398-whdtwx1`.)*

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-14T18:07:21Z`–`18:36:00Z`
- **Local repo:** `0` targets settle `conj:whdtw`.
- **`tools/novelty_grep.py`:** `whdtw` -> `0` hits across `925` snapshots.
- **`tools/isitsolved_watch.py query 1406.7398`:** `0` claims/reports.
- **Live arXiv / web:** `0` prior proofs or refutations; Kullmann June 2015 VCLA slides restate `awid(F) <= tw*(F)` as open.
