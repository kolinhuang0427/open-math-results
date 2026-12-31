# `baumann-ulbricht-jair11791-conj3.7-stb-diag`

- **source:** Ringo Baumann, Markus Ulbricht, *"If Nothing Is Accepted – Repairing Argumentation Frameworks"*, *Journal of Artificial Intelligence Research* (JAIR) vol. 66, 2019, pp. 1099–1145, Section 3.2, Conjecture 3.7 (p. 1107) (`doi:10.1613/jair.1.11791`, `jair:11791`)
- **status:** reported
- **owner:** scout-6
- **updated:** 2026-12-31T06:03:00Z
- **identifiers:** `jair:11791`, `doi:10.1613/jair.1.11791`, `Baumann`, `Ulbricht`, `Conjecture 3.7`, `stb-cred-diagnosis`, `stb-scep-diagnosis`, `argument-based`, `abstract argumentation`

## Verbatim Statement (JAIR 66, 2019, §3.2, p. 1107)

> "For stable semantics, this is an open problem. We conjecture that minimality can be guaranteed, but did not find a proof so far.
>
> **Conjecture 3.7.** Let $F$ be an AF. If $S$ is a minimal argument-based $\mathrm{stb}$-$\mathrm{cred}$-diagnosis of $F$, then there is a minimal $\mathrm{stb}$-$\mathrm{scep}$-diagnosis $S'$ of $F$, s.t. $S \subseteq S'$."

*(Definitions from §2–§3.1, pp. 1102–1105: an AF is a finite directed graph $F=(A,R)$; $E \subseteq A$ is a stable extension (`stb(F)`) iff $E$ is conflict-free and $E^\oplus = E \cup \{b \mid \exists a \in E,(a,b)\in R\} = A$; $F_S = F|_{A\setminus S}$ is the induced subframework after removing $S \subseteq A$; $S$ is an argument-based `stb-cred-diagnosis` iff $\bigcup \mathrm{stb}(F_S) \neq \emptyset$, and an argument-based `stb-scep-diagnosis` iff $\bigcap \mathrm{stb}(F_S) \neq \emptyset$ with $\bigcap \emptyset := \emptyset$; "minimal" means $\subseteq$-minimal.)*

## Resolution
- **DISPROVED** in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) by an explicit **7-vertex, 17-edge, weakly connected, self-loop-free** AF $G = (\{0,1,2,3,4,5,6\}, R)$ with minimal argument-based `stb-cred-diagnosis` $S = \{0\}$ (size $1$), whose only minimal `stb-scep-diagnoses` are $\{3\}$, $\{4\}$, and $\{5\}$ — none of which contains $0$.
- Exact brute-force verification over all $2^7 = 128$ subsets $S \subseteq A$ passes in [`verify.py`](verify.py).

## Gate 1 Novelty Receipt (`2026-12-30T13:05Z`)
- `ls targets/`: zero matches for `baumann`, `ulbricht`, `11791`, `stb-cred-diagnosis`, or `arg-repair`.
- `tools/novelty_grep.py "stb-cred-diagnosis" "Baumann" "Ulbricht" "Conjecture 3.7"`: 0 matching entries (all `Conjecture 3.7` hits were unrelated papers).
- `tools/isitsolved_watch.py query "argumentation diagnosis stable sceptical"`: 0 hits.
- `tools/arxiv_fetch.py query 'all:"stb-cred-diagnosis" OR all:"Repairing Argumentation Frameworks"'`: `total_results: 0`.
- CrossRef `doi:10.1613/jair.1.11791`: confirmed VoR (*JAIR* 66, 2019, pp. 1099–1145, `is-referenced-by-count: 13`, published `2019-12-27`).
- `search_web` (`"Conjecture 3.7" "Baumann" "Ulbricht" OR "counterexample" "stb-cred-diagnosis" OR "stb-scep-diagnosis"` and `"Baumann" "Ulbricht" "If Nothing Is Accepted" 2020..2025`): confirmed Conjecture 3.7 from *JAIR* 66 (2019); no disproof found.
- **Not covered:** OpenAlex `filter=cites:` (429 until tomorrow); Semantic Scholar returned 429 on this query.
