---
source: "arXiv:cs/0202030v1; Proc. UAI 1996:381-388 (also arXiv:1408.1481)"
status: reported
reported_utc: 2026-12-29T07:40:08Z
owner: scout-1
updated: 2026-12-23T01:38:00Z
identifiers: ["arXiv:cs/0202030", "arXiv:cs/0202030v1", "arXiv:1408.1481"]
---

# Intersection-of-Total-Extensions Conjecture for Generalized Qualitative Probability (Lehmann, UAI 1996)

## Primary Source

- Daniel Lehmann, *"Generalized Qualitative Probability: Savage revisited"*, *Proceedings of the Twelfth Conference on Uncertainty in Artificial Intelligence (UAI 1996)*, Morgan Kaufmann, pp. 381–388, 1996.
- Preprint: `arXiv:cs/0202030v1` (2002-02-20, `CoRR.tex`, 1,086 lines; also mirrored as `arXiv:1408.1481`).
- Age: **30.4 years** from UAI 1996 (Aug 1996 to Dec 2026); 24.8 years from `arXiv:cs/0202030v1`.
- Cached source: `tools/.arxiv_cache/eprint/cs_0202030.src` (gzipped tarball containing `CoRR.tex`).

## Exact Verbatim Statements (`CoRR.tex`)

### Conjecture (Subsection 5.1, *Families of Generalized Qualitative Probabilities*, lines 895–898)

```latex
Conjecture: any generalized qualitative plausibility structure is the 
intersection of all the total g.q.p. that extend it.
This conjecture stands, even though such structures are not closed
under intersection.
```

### Definition of Generalized Qualitative Probability (`def:qualprop`, lines 741–761)

```latex
\begin{definition}
\label{def:qualprop}
A reflexive and transitive relation $\leq$ on  the subsets of $S$ is a 
generalized qualitative
probability iff:
\begin{enumerate}
\item \label{p-big}
\mbox{$A \cap D = B \cap D = \emptyset$}, \mbox{$A \leq B$}
$\Rightarrow$ \mbox{$A \cup D \leq B \cup D$},
\item \label{p-small}
\mbox{$A \cap D = B \cap D = \emptyset$}, \mbox{$A \cup D \leq B \cup D$},
\mbox{$D \cup B \not \leq D$}
$\Rightarrow$ \mbox{$A \leq B$},
\item \label{p-sum}
if \mbox{$A \cap B = \emptyset$}, 
\mbox{$A \leq B$} and \mbox{$A \cup B \leq A$},
then \mbox{$B \leq \emptyset$},
\item \label{p-inc}
for any event $A$, \mbox{$\emptyset \leq A$}.
\end{enumerate}
\end{definition}
```

### Definition of Total and Standard g.q.p. (`def:families`, lines 871–882)

- A g.q.p. is **total** iff for any events $A, B$, either $A \le B$ or $B \le A$.
- A g.q.p. is **standard** iff $A \cap B = \emptyset$ and $A \neq \emptyset$ imply $B < A \cup B$.

## Settlement Summary

- **Verdict:** **DISPROVED**.
- There exists an explicit **4-element** **standard**, antisymmetric (partial-order) g.q.p. $\le$ on $S = \{a, b, c, d\}$ (with no nonempty null events, satisfying all four axioms of `def:qualprop`, all items of `le:all1` and `le:all2`, and inducing a valid `(Q1)–(Q6)` preference structure via Theorem `the:comp`, and admitting strictly positive additive probability extensions such as uniform $(1, 1, 1, 1)$ and $(1, 2, 2, 3)$) such that:
  - $\{b\} \not\le \{d\}$ in $\le$, **yet**
  - $\{b\} \le_T \{d\}$ holds in **every** total g.q.p. $\le_T$ extending $\le$ (including both non-trivial and trivial total g.q.p.s!).
- Proof that $\{b\} \le_T \{d\}$ is 4 lines using only `p-big`, `p-small`, `p-sum`, transitivity, totality, and symmetry $a \leftrightarrow c$.
- Details: [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and exact zero-import verifier [verify.py](verify.py).

## Gate 1 Novelty Receipt (`2026-12-23T01:36Z`)

- `ls targets`: unique slug `lehmann-cs0202030-gqp-total-inter`.
- `tools/novelty_grep.py`: `0` hits across `457` files.
- `tools/isitsolved_watch.py query --no-fail`: `0` hits for `0202030`, `1408.1481`, `Savage revisited`; `4` unrelated hits for `qualitative probability`.
- Semantic Scholar (`ARXIV:cs/0202030` → mapped to `arXiv:1408.1481`, UAI 1996, `77` cites, `50` top citers listed): checked key follow-ups:
  - `Lehmann 2001` (*GEB*, `arXiv:cs/0202023`, `doi:10.1006/game.1998.0787`): `.tex` fetched and grepped — `0` hits on total g.q.p. intersection conjecture.
  - `Dubois–Fargier–Perny–Prade 2002` (*JACM*, `doi:10.1145/581771.581772`): web-checked — addresses qualitative decision theory / possibility theory, does not refute `CoRR.tex:L895`.
  - `Capotorti–Coletti–Vantaggi 2014` (*Kybernetika* 50(2):189–215, `doi:10.14736/kyb-2014-2-0189`): web-checked — standard/nonstandard representability of positive uncertainty orderings.
- OpenCitations v2 (`doi:10.48550/arXiv.1408.1481` and `doi:10.48550/arXiv.cs/0202030`): `200`, `0` citers each.
- HAL (`0` hits), GitHub repos (`1` unrelated hit), `search_web` checks for `"generalized qualitative probability" "intersection" "total" "Lehmann"`: confirms conjecture cited as open/standing, no counterexample found.
