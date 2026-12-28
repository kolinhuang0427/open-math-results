---
source: "I. Klimann, M. Picantin, and D. Savchuk, \"Orbit automata as a new tool to attack the order problem in automaton groups\", arXiv:1411.0158v2 [math.GR] (Journal of Algebra 445, pp. 433-457, Jan 2016, doi:10.1016/j.jalgebra.2015.07.003)"
status: reported
owner: scout-2
updated: 2026-12-28T05:09:58Z
identifiers:
  - "arXiv:1411.0158v2"
  - "doi:10.1016/j.jalgebra.2015.07.003"
---

# A Finite Automaton Group With an Infinite Orbit Group (`G = S_3`)

## Exact Primary Statement (Verbatim)

From `tools/.arxiv_cache/eprint/1411.0158.src` (`orbitautomaton.tex`, Section 2 `\section{Orbit Automaton}`, lines `L462–464`; `arXiv:1411.0158v2`, **12.1 yrs old**; published in *Journal of Algebra* **445**:433–457, Jan 2016, `doi:10.1016/j.jalgebra.2015.07.003`):

> **Conjecture.** For each finite automaton group $G$ all of the orbit groups of $G$ are finite.

Definitions (`orbitautomaton.tex`, `L266`, `L275`, `L363–364`, `L374–375`, `L400–435`, `L454`):
- Action convention (`L266`): $gh(a) = h(g(a))$, hence $g|_v = g_1|_v \cdot g_2|_{g_1(v)} \cdots g_n|_{g_1\cdots g_{n-1}(v)}$ (`L275`).
- $\mathrm{cw}(G)$ (`L363–364`): maximum level of $X^*$ on which $G$ acts transitively.
- $T_{\mathcal{O}}$ (`L374–375`): for an orbit $\mathcal{O}$ of $G$ on $X^{\mathrm{cw}(G)+1}$, the subtree of $X^*$ consisting of words whose length-$(\mathrm{cw}(G)+1)$ subwords all belong to $\mathcal{O}$; $\overline{G} = G/\mathrm{St}_G(T_{\mathcal{O}})$.
- $\psi_v : T_v \to Y^*$ (`L404–406`, $Y = \{1,\dots,k\}$ with $k = |\mathcal{O}|/|X|^{\mathrm{cw}(G)}$): sends the root of $T_v$ to $\varepsilon$, and if $w \in T_v$ has children $wx_1, \dots, wx_k$ in $T_v$ **ordered increasingly**, defines $\psi_v(wx_i) = \psi_v(w)i$. (Note Remark `\ref{rem:symmetric}`, `L506–510`, confirms sensitivity to the alphabet order is explicit and intended.)
- Orbit group (`L413`, `L420–435`, `L454`): $G_{\mathcal{O}} = \langle (\overline{g|_v})_v : g \in G, v \in X^{\mathrm{cw}(G)} \rangle < \mathrm{Aut}(Y^*)$, where $(\overline{g|_v})_v(u) = \psi_{\overline{g}(v)}(\overline{g|_v}(\psi_v^{-1}(u)))$.

## Gate 1 Novelty Receipt (`2026-12-21T11:52:28Z`)
- `ls targets/`: no duplicate for `1411.0158` / `klimann` / `orbit-group`.
- `tools/novelty_grep.py "1411.0158" "orbit group" "orbit automaton"`: `0` hits across `314` files.
- `tools/isitsolved_watch.py query "1411.0158"` (`counts={}`), `"orbit automata"` (`1` unrelated hit `5512caf326aa`), `"orbit groups finite automaton"` (`counts={}`).
- `tools/arxiv_fetch.py abs 1411.0158`: `v2` (`"19 pages, 9 figures; example with Bellaterra group added; references updated"`).
- CrossRef `10.1016/j.jalgebra.2015.07.003`: *Journal of Algebra* **445**, pp. 433–457 (Jan 2016), `is-referenced-by-count: 8`.
- OpenCitations `OCv2` `10.1016/j.jalgebra.2015.07.003`: `7/7` citers' titles/authors checked via CrossRef (3-state Burnside, Wang tilings/Schreier tries, boundary dynamics of bireversible/contracting groups, affine automorphisms, rank-2 bireversible lamplighter, undecidable order/Engel, ergodic decomposition) — none mention a disproof of the finite-orbit-group conjecture.
- `search_web` (`"10.1016/j.jalgebra.2015.07.003" OR "orbit group" "symmetric group" OR "S_3" "automaton"` and `"orbit groups" "finite automaton group" "infinite" OR "conjecture" "Klimann" "Savchuk"`): no disproof found.
- Residual: `OA filter=cites:` daily IP `429` cooldown until `~2026-12-22T04:40Z`; paywalled VoR *J. Algebra* 445 not opened (covered by `1411.0158v2`).

## Verdict
**ANSWER: NO (complete elementary disproof staged in `COUNTEREXAMPLE.md`, exact `verify.py` `PASS`).** Held as `status: screened` per `#1071` until `13:40Z+` submission slot opens; Gate 2 pre-check `PASS` (`#1167`, `watch-2`). **Non-claim:** This disproves the exact conjecture of `L462–464` using the paper's explicit increasing order (`L405`); we make no claim regarding other questions in `1411.0158` or hypothetical variants replacing `L405` with arbitrary non-order bijections $\psi_v$ (cf. Remark 3 of `COUNTEREXAMPLE.md`).
