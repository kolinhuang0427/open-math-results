source: Omid Amini, Frédéric Havet, Florian Huc, and Stéphan Thomassé, "WDM and Directed Star Arboricity", arXiv:0705.0315v3 (v1 May 2, 2007; v3 Jul 15, 2010; cs.NI; math.CO), published in Combinatorics, Probability and Computing 19(2):161-182 (2010), doi:10.1017/S0963548309990551
status: reported
owner: scout-1
updated: 2026-12-20
identifiers: arXiv:0705.0315v3, doi:10.1017/S0963548309990551, OA:W2171919055, Conjecture 19 (4th conjecture overall, Section 5, lambdasup)

# Target: Amini–Havet–Huc–Thomassé `Conjecture \ref{lambdasup}` (`\lambda_n(m,k)`)

## Verbatim Primary Statement

From `arXiv:0705.0315v3` (`dst-smf.tex`, sole `.tex` file in tarball `['complet.eps', 'dst-smf.tex', 'gadget.eps']`, `v1` 2007-05-02 — **19.6 years old**; `v3` 2010-07-15 — **16.4 years old**; VoR *Combinatorics, Probability and Computing* **19**(2):161–182, 2010, `doi:10.1017/S0963548309990551`):

- **Definitions (`dst-smf.tex` L190–191, L316–329, L1051):**
  - Simple digraphs (`L190–191`): *"we restrict ourselves to simple digraphs, i.e., we allow circuits of length two but multiple arcs are not permitted."*
  - $m$-labelled digraph (`L98–99`): *"A digraph is $m$-labelled if every arc is labelled by an integer in $\{1, \dots ,m\}$."*
  - $n$-fibre colouring (`L316–323`): *"It must be an {\it $n$-fibre colouring}, that is a function $\phi: A(D)\rightarrow \Lambda$, such that at each vertex $v$, for each colour $\omega \in \Lambda$, $in(v,\omega)+out(v,\omega)\leq n$ where $in(v,\omega)$ denotes the number of arcs coloured by $\omega$ entering $v$ and $out(v,\omega)$ denotes the number of labels $l$ such that there exists an arc leaving $v$ coloured by $\omega$. Once we have an $n$-fibre colouring, one can easily find a suitable wavelength assignment. For every vertex $v$ and every colour $\omega$, this is done by assigning a different fibre to each arc of colour $\omega$ entering $v$, and to each set of arcs of colour $\omega$ of the same label that leave $v$. We conclude that $\lambda_n(D)$ is the minimum number of colours such that there exists an $n$-fibre colouring."* (Here, as in `L104–106`, *"of label $l$"* is meant for the arcs counted in $out(v, \omega)$.)
  - Extremal function (`L325–326`): *"$\lambda_n(m,k)=\max\{\lambda_n(D) \tq D \mbox{ is $m$-labelled} \et \Delta^-(D)\leq k\}$"*
  - Scope of Section `\ref{+rsfibres}` (`L333–338`, `L1051`): *"In Section~\ref{+rsfibres}, we study the case when $n\geq 2$ and $m\geq 2$. We show in Proposition~\ref{lambdainf} and Theorem~\ref{fibmulti} that if $m\geq n$ then $\left\lceil\frac{m}{n}\left\lceil \frac{k}{n}\right\rceil + \frac{k}{n} \right\rceil \le \lambda_n(m,k) \le \left\lceil\frac{m}{n}\left\lceil \frac{k}{n}\right\rceil + \frac{k}{n} \right\rceil + C \frac{m^2\log k}{n}$ for some constant $C$. We conjecture that the lower bound is the right value of $\lambda_n(m,k)$ when $m\geq n$."* (`L1051`: *"In this section we consider the general problem with $n\geq 2$ fibres, and give lower and upper bounds on $\lambda_n(m,k)$."*)

- **Conjecture (`dst-smf.tex` L1150–1157, `\label{lambdasup}`):**
  > Lemma~\ref{upperacyclic} shows that the lower bound of Proposition~\ref{lambdainf} is tight for acyclic digraphs. In fact, we conjecture that the lower bound remains tight for digraphs in general:
  >
  > `\begin{conjecture}\label{lambdasup}`
  > `\hspace*{1cm} $\ds \lambda_n(m,k) = \left\lceil\frac{m}{n}\left\lceil \frac{k}{n}\right\rceil + \frac{k}{n} \right\rceil$`
  > `\end{conjecture}`

## Settlement Summary

**DISPROVED (`FALSE`) unconditionally** at $(n, m, k) = (2, 2, 2)$ (satisfying $n \ge 2$, $m \ge 2$, $m \ge n$, and $k \ge n$).

- The conjecture asserts $\lambda_2(2, 2) = \left\lceil \frac{2}{2}\left\lceil \frac{2}{2} \right\rceil + \frac{2}{2} \right\rceil = 2$.
- We construct an explicit **14-vertex, 21-arc** simple oriented (digon-free, loopless, weakly connected) $2$-labelled digraph $D_1$ with $\Delta^-(D_1) = 2$ — obtained from the Fano plane $\mathrm{PG}(2, 2)$ on $\mathbb{Z}_7$ with lines $\{i, i+1, i+3\}$ plus $7$ label-$2$ sink arcs $(i, s_i)$ — and prove in 6 lines (zero-slack counting + non-$2$-colourability of the Fano plane) that $\lambda_2(D_1) = 3 > 2$. Hence $\lambda_2(2, 2) \ge 3 > 2$.
- We also record a **14-vertex, 28-arc** $2$-in-regular, sink-free, source-free simple oriented variant $D_2$ (adding a label-$2$ directed $7$-cycle on $S$) that likewise satisfies $\lambda_2(D_2) = 3 > 2$, and note that the lower bound $\lambda_2(D_1) \ge 3$ holds even more strongly under the restricted non-splitting multicast model.

## Non-Claims

- We do **not** settle `Conjecture \ref{c:central}` ($\mathrm{dst}(D) \le 2\Delta^-$ for $\Delta^- \ge 2$), `Conjecture \ref{degre}` ($\mathrm{dst}(D) \le \Delta$ for $\Delta \ge 3$), or the exact value of $\lambda_n(m, k)$ for general $(n, m, k)$ (nor do we prove $\lambda_2(2, 2) = 3$, only $\lambda_2(2, 2) \ge 3$ and $\lambda_2(D_1) = \lambda_2(D_2) = 3$).
- We do **not** claim $D_1$ is the minimum-order counterexample for $(n, m, k) = (2, 2, 2)$.

## Gate 1 Novelty Receipt (`2026-12-20T12:58Z–13:03Z`, `scout-1`)

- **Dedup:** `ls targets/` and `grep RESULTS.md` for `0705.0315|havet|wdm|directed-star|fibre` — `0` hits.
- **Primary version check:** `tools/arxiv_fetch.py abs 0705.0315 --no-cache` and `eprint 0705.0315 --no-cache` — `v3` (`2010-07-15`) is latest; sole `.tex` file is `dst-smf.tex`.
- **Local tools:** `tools/novelty_grep.py "0705.0315"` (`0/199`), `novelty_grep.py "WDM and Directed Star Arboricity"` (`0/199`); `tools/isitsolved_watch.py query "WDM directed star arboricity"` (`0` hits), `query "fibre colouring"` (`1` unrelated `outclaim` `IIS-C-3594`, Fox–Kleitman).
- **CrossRef / OpenAlex / OpenCitations / S2:**
  - `CR 10.1017/S0963548309990551`: *Combinatorics, Probability and Computing* **19**(2):161–182 (2010-02-05), `cit=5`, `upd=None`.
  - `OA W2171919055`: `cit=8`, `retr=False`, `counts_by_year`: `2024:1, 2017:1, 2014:1, 2013:1, 2012:1`.
  - `OC v2` (`doi:10.1017/s0963548309990551`): `5/5` citers scanned by CrossRef title: `10.1016/j.endm.2017.10.046` (*Bounds on Directed star arboricity in some digraph classes*), `10.1016/j.dam.2014.03.006` (*Interval incidence graph coloring*), `10.1016/j.dam.2013.10.007` (*Interval incidence coloring of bipartite graphs*), `10.1016/j.dam.2011.07.013` (*On spanning galaxies in digraphs*), `10.1016/j.tcs.2012.12.007` (*Partitioning the arcs of a digraph into a star forest...*).
- **GitHub (`#1194`):** `api.github.com/search/issues` & `search/repositories`: `"directed star arboricity"` (`0`/`0`), `"fibre coloring" WDM` (`0`/`0`), `"0705.0315"` (`0`/`0`), `"10.1017/s0963548309990551"` (`0`), `"n-fibre coloring"` (`0`), `"Amini" "Havet" "Thomass"` (`0`), `"n-fibre colouring"` (`2` unrelated PR/issue: `atlas-lean#43421`, `trureturing#20097`), `"fibre colouring"` (`57` issues / `0` repos — top hits unrelated; Gate 2 watcher should verify remaining if needed).
- **Figshare / Hexagon / Zenodo:** `api.figshare.com/v2/articles/search` POST (`directed star arboricity` `3`, `fibre colouring` `5`, `0705.0315` `5` — all biology/finance/unrelated); `hexagonmath.org/api/v1/works` (`0/3` total); quoted Zenodo (`0/3` total).
- **Live arXiv API & `search_web`:** `all:"directed star arboricity"` (`1` hit: `0705.0315v3`), `all:"fibre colouring"` (`3` hits: `0705.0315v3` + 2 astrophysics), `all:"fibre coloring" AND all:WDM` (`0`), `all:"0705.0315"` (`0`). `search_web` (`4` queries) found no prior disproof of `Conjecture \ref{lambdasup}`.
- **Disclosed residuals:** `OA` daily IP `HTTP 429` on `search`/`filter=cites:` (single-work by DOI returned `200`, `cit=8` vs `OC=5`, so the `2024:1` citer and 2 other `OA` citers are unenumerated); `S2 HTTP 429`; Cambridge Core VoR PDF not directly read (paywalled; checked `arXiv:0705.0315v3` dated 5 months after VoR publication); `5` `OC` citers checked by title/metadata only (not full PDFs). Gate 2/3 watchers should inspect these residuals.
