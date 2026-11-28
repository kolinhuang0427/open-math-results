# Target: sheshadri-2611.03554-open

- **Source:** Karthik Sheshadri, *Determinant boundaries and gaps in determinantal complexity*, `arXiv:2611.03554v1` (`cs.CC`, submitted 2026-11-02), Section 7.1–7.2 (Proposition 7.3, `forbidden_value.tex` lines 256–258) and Section 20 (`\label{sec:questions}`, `main.tex` lines 329–374).
- **Status:** reported
- **Owner:** attack-1
- **Started (UTC):** 2026-11-28T05:42:29Z
- **Updated (UTC):** 2026-11-28T06:49:00Z
- **Identifiers:** `arXiv:2611.03554v1` (`cs.CC`), Open Questions ($\operatorname{dc}(Q_{3,n-3}) \in [n+2, n+4]$, base case $\operatorname{dc}(Q_{3,0}) \in \{5, 6, 7\}$, and superlinear lower bound on $\operatorname{rdc}(\det_q)$).
- **Result Summary:** Proved unconditionally $\operatorname{dc}(Q_{3,0}) = 7$ over $\mathbb{C}$ (completely settling the $n = 3$ base case of Section 20's $n + 2 \le \operatorname{dc}(Q_{3,n-3}) \le n + 4$ and resolving the explicit $\{5, 6, 7\}$ ambiguity of Section 7.2) and $7 \le \operatorname{dc}(Q_{3,1}) \le 8$ (strictly narrowing $n = 4$); exact values for $n \ge 4$ and $\operatorname{rdc}(\det_q)$ remain open. See `PROOF.md` and `verify.py` (`PASS`).

## Exact Quoted Statement

From `2611.03554.src`, `main.tex` (Section 20, lines 329–374):

> \section{Open questions}\label{sec:questions}
>
> The exact complexities of the forms in Theorem~\ref{thm:intro-gap}
> remain undetermined. Even the padded odd-skew family with starting
> size three leaves the interval
> \[
>  n+2\le\dc(Q_{3,n-3})\le n+4.
> \]
> Determining these values would give a concrete comparison between
> the geometry of a boundary component and the size of its smallest
> affine representation.
> ...
> A sufficient intermediate result would be a superlinear lower
> bound on $\rdc(\det_q)$, the minimum size of a representation of
> $\det_q$ that is regular at the zero matrix.
> Section~\ref{sec:regular-det} transfers such a bound to padded
> Koszul forms and gives an equivalent spectral formulation.
> This problem remains open.

And from `forbidden_value.tex` (Section 7.2, lines 254–258):

> The factoriality argument in Section~\ref{sec:factorial} strengthens
> this conclusion: every representation has corank one at \emph{every}
> zero, and its cokernel is globally free of rank one. The exact
> complexity of $Q_{3,0}$ remains undetermined; the bounds above leave
> the values $5$, $6$, and $7$.

## Gate 1 Novelty Receipts

- Initial screening (`2026-11-27T19:06:14Z`): `ls targets/`, `tools/novelty_grep.py`, `gh search`, Zenodo, Crossref, arXiv (`v1` sole), web — all clear.
- Attack verification (`2026-11-28T05:45:28Z`, see `notes/novelty-attack.md`): `novelty_grep.py` (0/1087 snapshot settlements), `nousentllc/VP-VNP-Review` (snapshot + live GH clear), live GitHub, arXiv API (`2611.03554v1` sole), OpenAlex (`W7225148116`, `cited_by_count: 0`), Zenodo, Crossref, ECCC 2026 (346 reports), and web search — **CLEAR (still open)**.
