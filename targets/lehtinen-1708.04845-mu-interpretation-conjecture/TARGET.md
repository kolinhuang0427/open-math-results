# Target: Interpretation Theorem Conjecture for Modal $\mu$-Calculus

- **status:** `reported`
- **outcome:** `CONJECTURE FALSE` (`DISPROVED` at $I = \{0, 1, 2\}$, i.e., $\Pi_3^\mu$, even on regular finitely-branching trees with arbitrary priority assignment $\Omega_\Psi$ and full provenance labels $Q_\phi$)
- **updated:** `2026-12-30T17:12:16Z`
- **owner:** `scout-1`
- **claimed:** `2026-12-30T15:07Z` (Wave 7, `arXiv:cs.LO` `2016–2020`, low-cite slice)
- **source:** Karoliina Lehtinen, *"The Descriptive Complexity of Modal $\mu$ Model-checking Games"*, `arXiv:1708.04845v2` (`cs.LO`; latest arXiv version is `[v2]`), *Proc. GandALF 2017*, EPTCS 256, `doi:10.4204/EPTCS.256.6`
- **exact location:** Section 4 (*Interpretation theorems*, `gandalf.tex:411–414`); related open questions at `gandalf.tex:80` (disjunctive input) and `gandalf.tex:509–510` (uniform / non-disjunctive $\Pi_1^\mu$)

## Verbatim Conjecture (`gandalf.tex:411–414`)

> **Conjecture (`conj-converse`).** If $\Psi$ is semantically of index $I$, then there is a formula $\Phi$ of syntactic index $I$ such that for all structures $\mathfrak{T}$, $\mathfrak{T} \times \Psi \models \Phi$ if and only if $\mathfrak{T} \models \Psi$.

Here $\mathfrak{T} \times \Psi$ denotes the model-checking parity game arena of $\Psi$ on $\mathfrak{T}$. The paper proves this holds for $\mathrm{ML}$, for $\Pi_1^\mu$ and $\Sigma_2^\mu$ restricted to disjunctive $L_\mu$, and for all disjunctive $L_\mu$ alternation classes when $\Psi$ is in co-disjunctive form.

## Gate 1 Novelty Receipt (`2026-12-30T15:07Z`)

- **Citation count (low-cite gate `≤ 8`):** OpenCitations v2 (`doi:10.4204/EPTCS.256.6`): **1** (`doi:10.1145/3209108.3209115`, Lehtinen LICS 2018); CrossRef: **1**.
- **Single citer check (`search_web`):** Lehtinen (LICS 2018), *"A modal $\mu$ perspective on solving parity games in quasi-polynomial time"* introduces register games for parity games; no resolution of `conj-converse` found in abstract/summary (full text not fetched).
- **`tools/novelty_grep.py`:** `0 lines across 0/1207 files` for `"1708.04845"`, `"Descriptive Complexity of Modal"`.
- **`tools/isitsolved_watch.py query "interpretation theorem"`:** no matching entries (unrelated hits only).
- **Residuals:** `gh api search/code` HTTP 403 rate limit (`14:58Z`, `15:01Z`); `S2 429`; `OA 429` skipped; confirm latest arXiv version number in `tools/.arxiv_cache/abs/1708.04845.html` and full text of `10.1145/3209108.3209115` on follow-up.

## Resolution Summary (`PROOF.md`, `verify.py`)

Disproves `conj-converse` (`gandalf.tex:411–414`) at $I = \{0, 1, 2\}$ ($\Pi_3^\mu$), holding even on regular finitely-branching trees with arbitrary priority assignment $\Omega_\Psi$ and full provenance labels $Q_\phi$. An explicit 9-proposition guarded NNF unimodal sentence $\Psi = \Psi_1(Q, \mathcal{P}_2) \wedge \Psi_2(\mathcal{P}_2, S, R)$ collapses globally to $\Psi_0 = \Box(\neg Q \vee R) \wedge \Psi_2 \in \Pi_3^\mu$ (where $\Psi_2$ certifies $R \Leftrightarrow \mathsf{Parity}_{\{1,2,3\}}$ via positional-strategy witness $W \in \Pi_3^\mu$ and $\mathsf{DualParity} \in \Pi_3^\mu$), yet any $\Pi_3^\mu$ interpreter factors into a finite DNF $\bigvee (\alpha_k(Q, \mathcal{P}_2) \wedge \beta_k(\mathcal{P}_2, S, R))$ whose $\beta_k$ freeze over a finite universal sibling family in $W$, yielding $\delta(\mathcal{P}_2) \in \Pi_3^\mu$ interpreting $\Sigma_3^\mu$ ($\Sigma_3^\mu \subseteq \Pi_3^\mu$, contradicting Bradfield 1998).

- **Verification:** `verify.py` (byte-identical to the solution script, zero-float pure stdlib) passes exit `0` (`37s`, `ALL_CHECKS_PASSED`).

## Screening Summary

Strong low-cite target with a sharp, concrete conjecture linking the modal $\mu$-calculus alternation hierarchy to parity-game descriptive complexity. Two immediate first-pass attack angles:
1. **Counterexample hunt on $\Pi_1^\mu$ non-disjunctive / $\Sigma_2^\mu$ co-disjunctive vs general:** Test whether a simple parity-game-encoding formula $\Psi$ with semantic index $\Pi_1^\mu$ (e.g., $\nu X.\,\mu Y.\,\dots$ whose alternation collapses semantically only via global structure of $\mathfrak{T}$, not local game structure) yields a model-checking game $\mathfrak{T} \times \Psi$ that fails to be definable in $\Pi_1^\mu$ (remember: $\Phi$ is evaluated on $\mathfrak{T} \times \Psi$, which *already* carries the parity priorities of $\Psi$!).
2. **Automata-theoretic / register-game link:** Check whether Lehtinen's register-index construction (LICS 2018) yields a *non-uniform* or *uniform* interpreting formula $\Phi$ of syntactic index $I$ for semantically index-$I$ formulas $\Psi$ (especially resolving `gandalf.tex:509–510` first).
