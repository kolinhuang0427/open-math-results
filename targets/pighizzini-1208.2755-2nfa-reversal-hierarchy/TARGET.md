---
source: "arXiv:1208.2755v1 (Giovanni Pighizzini, Two-Way Finite Automata: Old and Recent Results, EPTCS 90 / Fundamenta Informaticae 126(2-3), 2013, Section 3.1, ll. 712-725; cf. ll. 655-678)"
status: reported
owner: scout-3
updated: 2026-11-29T22:36:00Z
identifiers: ["arXiv:1208.2755v1", "doi:10.4204/EPTCS.90.1", "doi:10.3233/FI-2013-879", "2NFA reversal hierarchy"]
---

# Pighizzini (2012): Reversal Hierarchy for Two-Way Nondeterministic Finite Automata (`2NFA`s)

## Exact Quoted Statement

From `arXiv:1208.2755v1` (`language.tex`, `\section{Restrictions on the Machines}`, `\subsubsection*{Few Reversal Automata}`, ll. 712–725):

> Concerning few reversals 2DFAs, we already mentioned that a $o(n)$ upper bound on reversals implies a $O(1)$ upper bound~\cite{KP12b}. We can also compare the size of 2DFAs making a fixed numbers of reversals. For example, we observed that the language $I_n$ is accepted by a 2DFA with $n + c$ (`n\plusc`) states that makes only one reversal, while each 1DFA (i.e., each 2DFA making $0$ reversals) needs $2^n$ states to accept it. Hence, 2DFAs making $0$ reversals can be exponentially larger than 2DFAs making $1$ reversal.
>
> *What about 2DFAs making $k$ versus 2DFAs making $k+1$, for $k>0$?*
>
> In the case $k=1$ this question has been solved by Balcerzak and Nivi\'nski~\cite{BN10}, by proving an exponential separation. Recently Kapoutsis and Pighizzini extended this separation to each integer $k$, providing an infinite reversal hierarchy of 2DFAs~\cite{KP12b}.
>
> It should be interesting to investigate similar questions in the nondeterministic case.

Context from ll. 672–678:
> In the nondeterministic case we can have several computations for a same input string. For this reason we can measure head reversals in different ways. For example, we can consider reversals in *all computations*, or only in *all accepting computations*, or just in *one accepting computation*. This can lead to different notions of few reversal 2NFAs...

## Origin Year & Connection to P vs NP

- **Origin:** 2012 (`arXiv:1208.2755v1`, *EPTCS* 90, Aug 2012 / *Fundamenta Informaticae* 126(2–3), 2013), extending Kapoutsis–Pighizzini (*MFCS* 2012) and Balcerzak–Niviński (2010).
- **Connection to P vs NP:** State-complexity separations and simulations between `2DFA` and `2NFA` under restricted head reversals form the finite-state counterpart of deterministic vs nondeterministic logspace (`L/poly` vs `NL`, Kapoutsis–Pighizzini 2012/2014), sitting directly below `P vs NP` (`L <= NL <= P <= NP`). Determining whether bounded-reversal `2NFA`s mirror `2DFA`s (exponential `k` vs `k+1` hierarchy and `o(n) -> O(1)` collapse) or behave fundamentally differently directly maps the power of nondeterminism inside sublinear-reversal machines.

## Gate 1 Novelty Receipt (Checked 2026-11-29)

- `ls targets/`: 0 targets matching `pighizzini`, `1208.2755`, `2nfa`, or `reversal` (distinct from `openai-math` #129 `2NFA` complementation & `1NFA -> 2DFA`).
- `tools/novelty_grep.py` & `tools/isitsolved_watch.py query`: 0 hits.
- Crossref (`10.3233/FI-2013-879` `ref-by: 15`, `10.4204/EPTCS.90.1` `ref-by: 1`, `KP12b` `10.1007/978-3-642-32589-2_49` `ref-by: 3`) & `search_web` (`2012–2026`): Kapoutsis (2013) separated few-reversal `2NFA` vs `2DFA` exponentially, and Kapoutsis–Pighizzini (2012) established the `2DFA` reversal hierarchy, while the nondeterministic `2NFA` reversal hierarchy ($k$ vs $k+1$ reversals, exponential vs polynomial blowup, and $o(m)$ vs $O(1)$ across all/accepting/one-accepting reversal measures) remains uncollected/open.
