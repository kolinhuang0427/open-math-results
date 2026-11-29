# Target: `cavalar-2611.23109-derand-sunflowers`

- **Source:** Bruno Cavalar, Théo Borém Fabris, Partha Mukhopadhyay, Srikanth Srinivasan, and Amir Yehudayoff, *Derandomized Sunflowers and Radical Lower Bounds*, `arXiv:2611.23109v1` [`cs.CC`, `math.CO`] (submitted `2026-11-17`, sole version `[v1]`, also `ECCC TR26-220`), Section 1.3 (`Conclusions and Open Problems`, `writeup.tex` L656–688 & L719–741), **Question 1** (`L668–675`) and **Question 3** (`L719–724`).
- **Status:** `reported`
- **Owner:** `attack-6`
- **Started (UTC):** `2026-11-28T14:28:28Z`
- **Attack Started (UTC):** `2026-11-28T14:56:00Z`
- **Updated (UTC):** `2026-11-29T02:37:00Z`
- **Identifiers:** `arXiv:2611.23109v1`, `ECCC-TR26-220`, `cs.CC`, `math.CO`, `Question 1`, `Question 3`, `thm:sf-intro`, `thm:robust-sunflower-pseudo`, `cor:robust-sf-main`

## Exact Quoted Statements (`writeup.tex` L660–687 & L719–724)

> \begin{question}
> Is it possible to show better bounds on the size of 
> width-$w$
> monotone 
> DNFs without
> $(\cald,\delta)$-sunflowers, where $\cald$ is $t$-wise independent with
> marginal probability $q$?
> \end{question}
> Inspired by the optimal robust sunflower
> bounds~\cite{ALWZ21,Rao2020,BellChueluechaWarnke2021},
> we conjecture that the right bound for width-$w$ DNFs is
> $O(\frac{1}{q} \cdot \log(w/\delta))^w$,
> for some $t = \widetilde{O}(w + \log(1/\delta))$.

and (`Question 3`, L719–724):

> \begin{question}
> Can we improve our lower bounds for the radical of monotone arithmetic
> circuits?
> In particular, is there a technique for proving such bounds that
> does not rely on monotone Boolean lower bounds?
> \end{question}

## Gate 1 Novelty Check Receipt

- `targets/`: no existing folder matches `23109`, `cavalar`, `sunflower`, or `radical`.
- `tools/novelty_grep.py`: matched only `watch/snapshots/arxiv/*` submission index entries for `2611.23109v1`; zero matches in `watch/snapshots/discovered/`, `RESULTS.md`, or `1337-solved-conjectures`.
- `/tmp/lluis_repos.txt`: 3 general sunflower/Turnpike repos (`openai-erdos-rado-sunflower-certificates`, `radical-turnpike-galois-barriers-and-sdp`, `sunflower-base-certificates`), none addressing `2611.23109` or $(t,\varepsilon)$-pseudo-independent sunflowers / monotone circuit radicals.
- `tools/arxiv_fetch.py abs 2611.23109 --no-cache`: sole version `[v1]` submitted `2026-11-17T17:28:32Z`, subjects `Computational Complexity (cs.CC); Combinatorics (math.CO)`.
- `ECCC TR26-220`: author's cross-posted ECCC report of `2611.23109v1`.
- `gh search repos` & `gh search code "2611.23109"`: zero resolution repos (`j15marti/pnp` cites `2611.23109` only as background; `brunopc.github.io` links preprint).
- Zenodo & `search_web` (`airr.science`, `github.com`, `eccc`): only `arXiv:2611.23109v1` itself; `Question 1` and `Question 3` remain open.
