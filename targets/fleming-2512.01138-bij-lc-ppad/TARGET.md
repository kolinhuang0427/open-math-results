# Target: Fleming–Grosser–Jain–Li–Ren–Shirley–Yuan (2025) Open Problem — Is `Bij-Lossy-Code` in `PPAD`?

- **Status**: reported
- **Owner**: attack-3
- **Started (UTC)**: 2026-11-27T19:42:00Z
- **Updated (UTC)**: 2026-11-28T07:50:10Z
- **Source**: Noah Fleming, Stefan Grosser, Siddhartha Jain, Jiawei Li, Hanlin Ren, Morgan Shirley, and Weiqiang Yuan, *"Total Search Problems in $\mathsf{ZPP}$"*, arXiv:2512.01138v1 / ECCC TR25-204 (2025), Section 8 (Open Problems), `main.tex` lines 426–429, and Section 2 (`intro.tex` lines 311–317).
- **Identifiers**: arXiv:2512.01138v1, ECCC TR25-204, `cat:cs.CC`, `\lossycodep \in \PPAD`.

## Exact Problem Statement

Quoted verbatim from `tools/.arxiv_cache/eprint/2512.01138.src` (`main.tex`, lines 426–429):

```tex
    \item Is $\lossycodep\in \PPAD$? Observe that $\lossycodep$ is equivalent to $\eolLong$ with half of the vertices designated as distinguished sources. 
    The simple argument showing $\lossycode\in \PPADS$, that is, output the solution returned by the $\PPAD$ solver on the original graph, does not work here, since the $\PPAD$ solver may return one of the distinguished sources.
    Recently, Goldberg and Hollender~\cite{HairyBallPPADComplete} gave an involved proof that $\textsc{End-Of-Line}$ with $k$ distinguished sources belongs to $\PPAD$ when $k=\polylog(N)$, where $N$ denotes the size of the graph.
    However, their argument does not extend to the case that $k=\poly(N)$ since the $\PPAD$ instance they constructed has size $N^{\Omega(k)}$.
```

And the definition of $\lossycodep_{N \to M}$ (`intro.tex`, lines 311–316, where $\lossycodep$ defaults to $\lossycodep_{N \to 2N}$):

```tex
We will also consider the \emph{bijective} version of $\lossycode$, called $\lossycodep$. Let $N < M$, define:
\begin{description}
\item[$\lossycodep_{N \to M}$.]  Given query access to a pair of functions $f: [N] \to [M]$ and $g: [M] \to [N]$, find either $x \in [M]$ such that $f(g(x)) \neq x$, or $y\in [N]$ such that $g(f(y)) \neq y$.
\end{description}
```

## Gate 1 Novelty Receipt

Checked prior to claiming (`2026-11-27T19:40Z`–`19:41Z`):
- `ls targets/`: no matching or overlapping target (`fleming-2512.01138-bij-lc-ppad` unique).
- `tools/novelty_grep.py` across `watch/snapshots/`: 0 matches for `Bij-Lossy-Code`, `lossycodep`, `2512.01138`, or `distinguished sources`.
- `gh search code`: 0 code matches for `"Bij-Lossy-Code"` or `"distinguished sources" "PPAD"` (the known GPT-6 Astra note on `hanlin-ren.github.io` settled `Nephew -> Lossy-Code`, NOT `\lossycodep \in \PPAD`).
- Zenodo (`0`), Crossref (`0` relevant), `tools/arxiv_fetch.py abs 2512.01138 --no-cache` (`2512.01138v1` latest), and web search including `site:eccc.weizmann.ac.il` (TR25-204) and `site:hanlin-ren.github.io`: confirm `\lossycodep \in \PPAD` remains open.
