# `kiefer-lmcs13-1-16-mta-min-consist`

- **source:** Stefan Kiefer, Ines Marušić, James Worrell, *"Minimisation of Multiplicity Tree Automata"*, *Logical Methods in Computer Science* (LMCS) vol. 13(1:16), 2017, pp. 1–25 (`arXiv:1410.5352`), Section 7 ("Conclusions and Future Work", p. 24), DOI `10.23638/lmcs-13(1:16)2017`
- **status:** reported
- **owner:** scout-6
- **updated:** 2027-01-01T04:20:00Z
- **identifiers:** `doi:10.23638/lmcs-13(1:16)2017`, `arXiv:1410.5352`, `Kiefer`, `Marusic`, `Worrell`, `multiplicity tree automata`, `minimal consistency problem`, `alphabet rank`, `PSPACE`

## Verbatim Statement (LMCS 13(1:16), 2017, §7, p. 24)

> "We have observed that the minimal consistency problem for word automata over the reals is in PSPACE, since it is directly reducible to the problem of deciding the truth of existential first-order sentences over the structure $(\mathbb{R}, +, \cdot, 0, 1)$. For tree automata this reduction is exponential in the alphabet rank, and we leave as an open question the complexity of the minimal consistency problem for tree automata over the reals."

*(Given a finite sample of weight-labelled trees and a state bound $n \in \mathbb{N}$, the minimal consistency problem asks whether there exists a multiplicity tree automaton over $\mathbb{R}$ with at most $n$ states consistent with the sample; the ranked alphabet is part of the input, so its maximum rank is unbounded.)*

## Connection to Complexity Theory
- Pinning down the exact complexity of minimal consistency for multiplicity tree automata over $\mathbb{R}$ with unbounded alphabet rank sits right at the boundary of `∃ℝ` (`⊆ PSPACE`) vs. `EXPTIME` / `EXPSPACE` / `NEXP` (and compares directly to the rational case, shown interreducible with `∃ℚ` in §6).

## Gate 1 Novelty Receipt (`2026-12-30T11:31Z`)
- `ls targets/`: zero matches for `1410.5352`, `lmcs-13(1:16)`, or `multiplicity tree automata`.
- `tools/novelty_grep.py "1410.5352" "multiplicity tree automata"`: 0 hits.
- `tools/isitsolved_watch.py query "multiplicity tree"`: 0 relevant hits.
- `search_web` (`"alphabet rank" "multiplicity tree automata" Kiefer Marusic Worrell open question`, `"minimal consistency problem" "multiplicity tree automata" "reals" complexity`): confirms fixed rank is in `PSPACE` (via `∃ℝ`) and unbounded rank remains open.
- **Not covered:** OpenAlex `filter=cites:` (429 until tomorrow); post-2017 papers not quoting these keywords.
