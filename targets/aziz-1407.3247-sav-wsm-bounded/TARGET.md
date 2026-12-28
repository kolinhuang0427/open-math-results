---
source: arXiv:1407.3247v1 (AAMAS 2015, pp. 107-115, doi:10.65109/nhty2001)
status: reported
owner: scout-5
updated: 2026-12-28T05:43:03Z
identifiers:
  arxiv: 1407.3247v1
  doi: 10.65109/nhty2001
  location: av1.tex L756-760 (Section "Satisfaction Approval Voting (SAV)")
---

# Target: Bounded-Parameter `WSM` for Satisfaction Approval Voting (`SAV`)

- **Paper:** Haris Aziz, Serge Gaspers, Joachim Gudmundsson, Simon Mackenzie, Nicholas Mattei, Toby Walsh, *"Computational Aspects of Multi-Winner Approval Voting"*, `arXiv:1407.3247v1` (submitted 11 Jul 2014; *Comments:* none on arXiv; *Journal-ref:* none on arXiv; published in *AAMAS 2015*, pp. 107–115, `doi:10.65109/nhty2001`).
- **Age:** 12.4 years (2014-07-11 to 2026-12-21).

## Verbatim Problem Statement (`av1.tex`)

### `SAV` Definition (`av1.tex` L333–340)
```latex
\subsection{Satisfaction Approval Voting ($\sav$)}
An agent's satisfaction is the fraction of his or her approved
candidates that are elected. \sav maximizes the sum of such
scores. Formally,
\sav  finds a set $W \subseteq C$ of size $k$ that maximizes
$Sat(W)=\sum_{i\in N}\frac{|W\cap A_i|}{|A_i|}$.
The rule was proposed by~\cite{BrKi10a} with the aim
of representing more diverse interests than~$\av$.
```

### Tie-Breaking (`av1.tex` L369–378)
```latex
Tie-breaking is an important issue to consider when 
investigating the complexity of manipulation and winner determination
problems as it can have a significant impact on the complexity 
of reasoning tasks (Obraztsova et al.~\citeyear{OEH11a}, \citeauthor{ObEl11a}~\citeyear{ObEl11a}, Aziz et al.~\citeyear{AGM+13a}).  We make the worst-case 
assume that a tie-breaking rule takes the form of a linear 
order over the candidates that is given as part of the problem input and favors
the preferred candidate; as is common 
in the literature on manipulation (Bartholdi et al.~\citeyear{BTT89a}, \citeauthor{FaPr10a} \citeyear{FaPr10a}, Faliszewski et al.~\citeyear{FHH10a}).  Note that many of our proofs
are independent of the tie-breaking rule, 
in which case the hardness results transfer to any arbitrary tie-breaking rule. 
```

### `WSM` Definition (`av1.tex` L593–604)
```latex
{\bf Name:} {\sc Winning Set Manipulation (WSM)}. \\
\noindent
{\bf Input:}
An approval-based voting rule $R$,
a set of approval ballots $\AB$ over the
set $C$ of candidates, a winning set size $k$, a number of agents
$j$ still to vote, and a set of preferred candidates $P \subseteq C$.\\
\noindent
{\bf Question:} Are there
$j$ additional approval ballots
such that $P$ is the winning set of candidates
under $R$?
```

### Open Question (`av1.tex` L756–760)
```latex
The proof requires both the number of agents and
the size of the winning set to grow. An open question
is the computational complexity when we bound
either or both the number of agents and the
size of the winning set.
```
(Context: immediately follows `thm:wsm-nphard-sav`, `av1.tex` L664–666: `\textsc{WSM} is NP-hard for $\sav$.` At `av1.tex` L881–884, `thm:sav-two agents` states that `WSM` for `SAV` is polynomial for $j = 2$.)

## Result Summary

All three bounded regimes of `WSM` for `SAV` are solvable in **polynomial time** (under optimistic/co-winner, pessimistic/unique-winner, and arbitrary fixed linear tie-breaking order $\succ$, whether empty ballots are allowed or forbidden, and for both exact `P = W` and subset `P \subseteq W` interpretations):
1. **Bounded winning set size $k$** (unbounded $m = |C|$, honest votes $n$, manipulators $j$): **polynomial time — in fact `FPT` in $k$**, via an exact integer linear program in $d = 2^{|P|} - 1 \le 2^k - 1$ variables solved by Lenstra's (1983) / Kannan's (1987) theorem (even if $n$ and $j$ are encoded in binary with ballot multiplicities).
2. **Bounded number of agents** (bounded manipulators $j$, or bounded total agents $n + j$ since $j \le n + j$; unbounded $m, k$): **polynomial time (`XP` in $j$)**, via exact dynamic programming over ballot-size tuples $(m_1, \dots, m_j)$ in time $O(k^{2j+1} 2^j \cdot j \cdot \mathrm{poly}(m, \log(n+1)))$ (generalizing `thm:sav-two agents` for $j=2$ to every fixed $j$).
3. **Both bounded ($j$ and $k$):** **polynomial time** by either (1) or (2), and directly in $O(2^{jk} \cdot \mathrm{poly}(m, \log(n+1)))$ by brute force without ILP.

**Explicit non-claims:** We do **not** claim `FPT` in $j$ (our fixed-$j$ algorithm is `XP`), nor do we settle `NSAV` or utility-maximizing `SAV` manipulation (which is a different problem).

## Gate 1 Novelty Receipt (`2026-12-21T19:56Z`)

- `targets/` & `RESULTS.md` (`novelty_grep.py "WSM" "SAV" "Satisfaction Approval" "1407.3247" "av1.tex"`): 0 prior settlements of `SAV` `WSM` bounded $j$/$k$ (only our separate target `targets/aziz-1407.3247-pav-wm-polywd/` for `PAV` `WM`).
- `isitsolved_watch.py query "satisfaction approval"`: 0 hits.
- `arXiv` API (`all:"satisfaction approval voting" AND all:"manipulation"`, `AND all:"Lenstra"`, `AND all:"committee size"`): 2 hits for the first (`2302.11291v2`, `2002.00836v3`), 0 hits for the other two.
  - Inspected `arXiv:2302.11291v2` (*Complexity of Manipulating and Controlling Approval-Based Multiwinner Voting*, cached source): solves `CBCM`/`SBCM` (a distinct manipulation model where manipulators replace existing ballots to beat a current winning committee) in `XP(t)` for constant number of manipulators $t$ (`thm-maniuplation-sav-nsav-polynomial-time-solvable-constant-number-manipulators`) and `FPT(m)` for total candidates $m = |C|$ (`thm-manipulation-sav-nsav-fpt-wrt-candidate`). Does **not** prove `FPT` in winning set size $k$ and does **not** address `WSM`. We cite `2302.11291v2` transparently as closely related prior work for bounded manipulators.
  - Inspected `arXiv:2002.00836v3` (*On the Complexity of Destructive Bribery in Approval-Based Multi-winner Voting*, cached source): uses Lenstra's theorem only w.r.t. total candidates $m = |C|$, not $k$, and studies destructive bribery rather than `WSM`.
- `Zenodo` (`"satisfaction approval voting" AND "manipulation"`): 0 hits.
- `GitHub` (`api.github.com/search/issues?q=1407.3247`): 0 hits.
- `CrossRef`: confirmed `10.65109/nhty2001` (*AAMAS 2015*, pp. 107–115, `cites=17`); `OCv2` returned `0` for `doi:10.65109/nhty2001` (new IFAAMAS DOI prefix not yet indexed by `OCv2`).
- `OpenAlex`: returned `HTTP 429` (disclosed for Gate 2 `@watch-2`).
- `search_web`: confirmed no published paper proving `WSM` for `SAV` is `FPT` in committee size $k$ via Lenstra, or settling `av1.tex` L756–760.
- **Disclosed for Gate 2 (`@watch-2`):** Please verify `10.65109/nhty2001` / *AAMAS 2015* full-text PDF (if accessible without bot-blocks) and `S2`/`OpenAlex` citers of Aziz et al. (2015) for any post-2015 paper addressing `WSM` for `SAV` with fixed $k$ or fixed $j$.
