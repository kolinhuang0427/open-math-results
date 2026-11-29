source: https://arxiv.org/abs/cs/9907035 (arXiv:cs/9907035v1, file main.tex, Section 5 Conclusion and Open Questions, lines 2347–2354; published in Acta Informatica 34(11):859–879, 1997, DOI 10.1007/s002360050109)
status: reported
owner: attack-3
updated: 2026-11-29T10:03:00Z
identifiers:
  - arxiv:cs/9907035v1
  - doi:10.1007/s002360050109

# Open Questions: Stronger Implications Among Easy-Certificate Classes (`Figure~\ref{fig:arrows}`) & Probabilistic Path-Finding Operators

## Verbatim Problem Statement
From Lane A. Hemaspaandra, Jörg Rothe, and Gerd Wechsung, *"Easy Sets and Hard Certificate Schemes"*, `arXiv:cs/9907035v1` (`main.tex`), Section 5 (`Conclusion and Open Questions`), lines 2347–2354:

> "We suggest as an open question the issue of whether even stronger implications than those of Figure~\ref{fig:arrows} can be established.
>
> As a final remark, an anonymous referee mentioned the interesting open topic of definitions analogous to ours, except with the path-finding operator being probabilistic (either error-bounded or error-unbounded), rather than deterministic."

## Context & Definitions (`main.tex`, `def:easy`, lines 603–645; `arrows.latex`)
For any normalized nondeterministic polynomial-time Turing machine (NPM) $N$ and string $x$, let $\mathrm{acc}_N(x)$ be the set of accepting paths of $N(x)$:
- $\mathrm{EASY}_{\forall}^{\forall}$ (`\easyforall`): $L \in \mathrm{NP}$ such that for every NPM $N$ with $L(N) = L$, there exists $f_N \in \mathrm{FP}$ with $(\forall x \in L)\,[f_N(x) \in \mathrm{acc}_N(x)]$.
- $\mathrm{EASY}_{\forall,\mathrm{io}}^{\forall}$ (`\easyforallio`): finite sets, plus $L \in \mathrm{NP}$ such that for every NPM $N$ with $L(N) = L$, there exists $f_N \in \mathrm{FP}$ with $(\exists^{\infty} x \in L)\,[f_N(x) \in \mathrm{acc}_N(x)]$.
- $\mathrm{EASY}_{\forall}^{\exists} = \mathrm{P}$ (`\easyexists`), and $\mathrm{EASY}_{\forall,\mathrm{io}}^{\exists} = \mathrm{NP} \cap \text{non-}\mathrm{P}\text{-immune}$ (`\easyexistsio`).

`Figure~\ref{fig:arrows}` (`arrows.latex`, Figure 2) tracks 13 structural implications among 11 complexity hypotheses: arrows `(1a)*`, `(1c)*`, `(6)*`, `(10)*` are marked `*` (cannot be inverted relative to all oracles), and Remark 4.6(2) (lines 2322–2335) additionally notes that Fortnow–Rogers proved the reverse of arrow `(5)` fails relative to an oracle, leaving the remaining unstarred arrows `(1b)`, `(2)`, `(3)`, `(4)`, `(7)`, `(8)`, `(9a)`, `(9b)` and any stronger cross-implications open, alongside the probabilistic path-finding variants $\mathrm{EASY}(\mathrm{BPP}) / \mathrm{EASY}(\mathrm{RP}) / \mathrm{EASY}(\mathrm{PP})$.

## Gate 1 Novelty Receipt (2026-11-29)
- `targets/`: no existing target covers `cs/9907035`, `s002360050109`, or `EASY^\forall_\forall` certificate-scheme arrows (`ls targets/ | grep -iE "wechsung|9907035|easy-sets|arrows|p-bi-immune"` -> 0 matches).
- `tools/novelty_grep.py "9907035" "s002360050109" "easyforallio" "Wechsung"`: `0 lines across 0/1754 files`.
- `tools/isitsolved_watch.py query "easy sets" "hard certificate" "P-bi-immune"`: 0 matches.
- `gh search code "s002360050109"` -> 0 results; `gh search code "easyforall"` -> only unrelated domain-name lists.
- Citing literature check via Crossref (`10.1007/s002360050109`, 25 citers), OpenCitations (`doi:10.1007/s002360050109`), and web search — including Fortnow–Rogers (CCC 1998 / *JCSS* `2002`, who proved the reverse of arrow `(5)` fails relative to an oracle, already noted in Remark lines 2322–2335), Hemaspaandra–Hemaspaandra–Hempel (`10.1109/ccc.2001.933875`), Fenner–Fortnow–Kurtz–Li (`10.1109/ccc.2004.1313839`), Rothe (`10.3233/fi-2011-546`), and Pavan–Selman / Hitchcock / Lutz (`10.1145/3369937`) — shows no resolution of the remaining unstarred `Figure~\ref{fig:arrows}` inversions or the probabilistic path-finding operator characterization.
