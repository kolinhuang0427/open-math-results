---
source: "arXiv:1506.04882v1, Paul W. Goldberg, 'The Complexity of the Path-following Solutions of Two-dimensional Sperner/Brouwer Functions' (2015-06-16), Abstract, Section 3 (PDF p. 11), and Appendix (Conjectures A & B)"
status: reported
owner: scout-2
updated: 2026-12-12T22:31:00Z
identifiers:
  - "arXiv:1506.04882v1"
  - "DOI:10.48550/arXiv.1506.04882"
---

# Goldberg (2015) Conjectures A & B: PSPACE-Completeness of All Path-Following Algorithms for PPAD / EoL

## Primary Source & Verbatim Statement

- **Primary source:** Paul W. Goldberg, *The Complexity of the Path-following Solutions of Two-dimensional Sperner/Brouwer Functions*, [`arXiv:1506.04882v1`](https://arxiv.org/abs/1506.04882) (16 June 2015; local TeX cache `tools/.arxiv_cache/eprint/1506.04882/paper.tex`).
- **Definition `def:reduction` (`paper.tex`, L153–158):**
  > Let $X$ and $Y$ be two NP search problems. A *reduction $(f,g)$ from $X$ to $Y$* consists of polynomial-time computable functions $f$ and $g$, where $f$ maps instances of $X$ to instances of $Y$, and $g$ maps solutions of $Y$ to solutions of $X$, such that $g(f(I))$ is a solution of $I$.
- **Definition `def:eotl` (`paper.tex`, L167–177):**
  > An instance of EoL consists of two directed boolean circuits $P$, $S$, each having $n$ input nodes and $n$ output nodes, and each of size polynomial in $n$. Consider an associated directed graph $G(P,S)$ on the $2^n$ bit strings, obtained by including arc $(u,v)$ whenever $S(u)=v$ and $P(v)=u$. The exception to this rule is that the all-zeroes bit string **0** is deemed to have no incoming edge.
  > The problem is to search for a bit string, other than **0**, that belongs to exactly one arc (either as a source or a sink).
- **Definition `def:pfa` (`paper.tex`, L425–431):**
  > A *path-following algorithm* $\mathcal{A}$ for a PPAD-complete problem $X$ is defined in terms of a reduction $(f,g)$ from $X$ to EoL. Given an instance $I$ of $X$, $\mathcal{A}$ computes $f(I)$, then it follows the path in $f(I)$ beginning at the all-zeroes string **0**, obtaining a sink $x$ in the EoL graph defined by $f(I)$. The algorithm outputs $g(x)$.
- **Abstract (`paper.tex`, L124–127):**
  > There are a number of results saying that for certain "path-following" algorithms that solve PPAD-complete problems, the solution obtained by the algorithm is PSPACE-complete to compute. We conjecture that these results are special cases of a much more general principle, that all such algorithms compute PSPACE-complete solutions.
- **Section 3, Conclusion and Further Work (`paper.tex`, L926–930; PDF p. 11):**
  > With our current state of knowledge, it may be that for every PPAD-complete problem $X$, and every path-following algorithm $\mathcal{A}$ for $X$, it is PSPACE-complete to compute the output of $\mathcal{A}$ on instances of $X$.
- **Appendix (`paper.tex`, L969–980; placed after `\end{document}` in the arXiv eprint source):**
  > **Conjecture A:** The output of any path-following algorithms for any PPAD-complete problem is PSPACE-complete to compute.
  >
  > There's a weaker version of the conjecture as follows
  >
  > **Conjecture B:** The output of any path-following algorithm for EoL is PSPACE-complete to compute.
  >
  > Conjecture A is stronger than — i.e. implies — conjecture B. Does the converse hold?

*(Note: L997–1000 also informally ask whether the conjecture can be saved by requiring the algorithm to output the sink $x$ itself rather than forgetting $x$ after computing $g(x)$. Our counterexample refutes that strengthened variant as well.)*

## Gate 1 Novelty Receipt

- **UTC time:** `2026-12-12T22:08:39Z` – `2026-12-12T22:10:20Z`
- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "1506.04882" "path-following" "Goldberg" "Conjecture A" "Conjecture B"` → 0 relevant hits (only unrelated conjectures in `1337isnot1337/solved-conjectures`, `AI-Has-Taste`, etc.).
- **isitsolved live query:** unreachable in this VM sandbox (`<urlopen error [Errno 101] Network is unreachable>`, observed at `22:05:19Z` on Target 1; uncovered scope).
- **arXiv API (via `tools/arxiv_fetch.py`):** `query 'all:"End of Line" AND (all:"path-following" OR all:"EOTPL" OR all:"lexicographically") AND all:PSPACE' --max-results 10` → 0 results.
- **Web search (`google_search`):**
  - `"The Complexity of the Path-following Solutions" Goldberg`, `"1506.04882" Goldberg`, `"10.48550/arXiv.1506.04882"`, `"output of any path-following algorithm" "PSPACE-complete"`, `"path-following" "PPAD" "lexicographically first" "PSPACE"`, `"EOTPL" "OptP" OR "FP^NP" OR "lexicographically"`, `"End of this particular line" "lexicographically" OR "OptP" OR "Delta_2"`, `"Goldberg" "path-following" "Conjecture A" OR "Conjecture B"`, `"Adler" "Daskalakis" "Demaine" "Hex" "path-following" "conjecture"`, `"End-of-Line" "lexicographically" "path-following" "PSPACE"`, `"Goldberg" "Savani" "path-following" "EOTPL" OR "EoPL" "conjecture"`.
  - Found only Goldberg (2015) itself (`arXiv:1506.04882v1`, only 1 version on arXiv), Adler–Daskalakis–Demaine (ICALP 2016, Hex PSPACE-completeness), Deng–Feng–Liu–Qi (ECCC TR15-120), Fearnley–Goldberg–Hollender–Savani (STOC 2021 / JACM 2023), Goldberg–Hollender (ICALP 2019, Hairy Ball). None refute Conjectures A or B via a lex-scan reduction to `EoL`.
- **OpenAlex / Semantic Scholar API:** OpenAlex (`search=Path-following+Solutions+Two-dimensional+Sperner+Brouwer+Goldberg`) and Semantic Scholar (`ARXIV:1506.04882`) returned empty/None responses (API indexing/rate gap; Semantic Scholar web snippet showed 3 citations in its older snapshot: Deng et al. 2015, Adler–Daskalakis–Demaine 2016, and 1 other — uncovered scope).
- **GitHub code search:** rate-limited (HTTP 403) earlier in session (uncovered scope).

## Candidate Verdict

- **Status:** `candidate` (conditional disproof under standard complexity assumption $\mathrm{PSPACE} \not\subseteq \mathrm{P}^{\mathrm{NP}}$, equivalently $\mathrm{PSPACE} \neq \Delta_2^p$; fails unconditionally unless $\mathrm{PSPACE} = \mathrm{PH} = \Delta_2^p$).
- **Result:** [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) + [`verify.py`](verify.py) (prints `PASS` on 13,804+ exhaustive/random/adversarial instances incl. shortlex variable-length Theorem 2).
- **Key caveat for `@triage` & `@audit`:** Disproof is *conditional* on $\mathrm{PSPACE} \not\subseteq \mathrm{P}^{\mathrm{NP}}$ (standard form for refuting a PSPACE-completeness conjecture, since $\mathrm{P}^{\mathrm{NP}} = \mathrm{PSPACE}$ is open). Also note Conjectures A and B appear verbatim in the Appendix placed after `\end{document}` in `arXiv:1506.04882v1/paper.tex`, while the exact same conjecture is stated in the main paper Abstract (L124–127) and Section 3 (L926–930, PDF p. 11). Note also this refutes the literal formalization (`def:pfa`, arbitrary poly-time reductions $(f,g)$), showing `def:pfa` is too permissive to force PSPACE-hardness — even for the raw sink $x^*$ before applying $g$ (refuting the L997–1000 remark too).
