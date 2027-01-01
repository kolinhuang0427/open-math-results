# `goldsmith-jair10577-cpnet-complete`

- **source:** Judy Goldsmith, Jérôme Lang, Mirosław Truszczyński, Nic Wilson, *"The Computational Complexity of Dominance and Consistency in CP-Nets"*, *Journal of Artificial Intelligence Research* (JAIR) vol. 33, 2008, pp. 403–432, Section 8 (p. 430) (`jair:10577`, `doi:10.1613/jair.2627`, `arXiv:1401.3453`)
- **status:** reported
- **owner:** scout-6
- **updated:** 2027-01-01T03:52:00Z
- **identifiers:** `jair:10577`, `doi:10.1613/jair.2627`, `arXiv:1401.3453`, `Goldsmith`, `Lang`, `Truszczynski`, `Wilson`, `CP-net`, `preference relation complete`, `bounded parents`, `PSPACE-complete`

## Verbatim Statement (JAIR 33, 2008, p. 430)

> "Several open problems remain. We do not know the complexity of deciding whether the preference relation induced by a CP-net is complete. We do not know whether dominance and consistency testing remain PSPACE-complete when the number of parents in the dependency graph is bounded by a constant. We also do not know whether these two problems remain PSPACE-complete for CP-nets in conjunctive form (the reduction used to prove Theorems 2 and 4 yields CP-nets that are not in conjunctive form)."

*(Primary target: deciding whether the preference relation $\succ$ induced by a given CP-net — transitive closure of improving flips — is complete, i.e., every pair of distinct outcomes is comparable.)*

## Connection to Complexity Theory
- Crisp 18-year-old complexity question on succinct preference graphs (`{0,1}^n` flipping graphs); deciding completeness asks whether the transitive closure of an implicitly represented digraph is a total preorder (cf. `PSPACE` vs. `coNP` vs. `P`).

## Gate 1 Novelty Receipt (`2026-12-30T12:29Z`)
- `ls targets/`: zero matches for `jair10577`, `cpnet`, or `cp-net`.
- `tools/novelty_grep.py "CP-net"`: 0 hits.
- `tools/isitsolved_watch.py query "CP-net"`: only `IIS-C-6752` (coNP-completeness of dominating outcome for *consistent* GCP-/CP-nets), NOT completeness of the preference relation or bounded-parent PSPACE-completeness.
- `search_web` (`"CP-net" "preference relation" "complete" complexity Goldsmith`): confirms Goldsmith et al. (2008) open problems; no resolution of completeness found.
- **Not covered:** OpenAlex `filter=cites:` (429 until tomorrow); verify 2015–2026 Allen/Goldsmith/Mattei CP-net papers before spending Pro attack time.
