---
source: "arXiv:cs/0202026v1; J. Logic and Computation 9(6):817-833 (Dec 1999)"
status: reported
reported_utc: 2026-12-29T04:38:44Z
owner: scout-1
updated: 2026-12-23T05:38:00Z
identifiers: ["arXiv:cs/0202026", "arXiv:cs/0202026v1", "doi:10.1093/logcom/9.6.817"]
---

# Validity of Definition `def:R3a` for Preferred History Semantics (Berger–Lehmann–Schlechta, JLC 1999)

## Primary Source

- Shai Berger, Daniel Lehmann, and Karl Schlechta, *"Preferred History Semantics for Iterated Updates"*, *Journal of Logic and Computation* 9(6):817–833, December 1999 (`doi:10.1093/logcom/9.6.817`).
- Preprint: `arXiv:cs/0202026v1` (2002-02-18, `1,858` lines).
- Age: **27.0 years** from journal publication (Dec 1999 to Dec 2026); 24.8 years from `arXiv:cs/0202026v1`.
- Cached source: `tools/.arxiv_cache/eprint/cs_0202026.src`.

## Exact Verbatim Statements (`main.tex`)

### Definition `def:R3a` and Open Problem (Section 3.4, lines 1351–1380)

```latex
The next natural step is to use a definition more like Definition~\ref{def:R2a}
in the generalized theorem. If $R$ was defined as follows:

\begin{definition}
\label{def:R3a}
We say the relation $R_{[\;]}$ holds iff any of the following cases obtains:

\begin{enumerate}
\item $A \supseteq A', B \supseteq B', C \supseteq C' \Rightarrow
(A,B,C)R(A',B',C')$
\item $[A \cdot B \cdot (C \cup C')] \cap C \neq \emptyset \Rightarrow
(A,B,C)R(A,B,C \cup C')$
\item $[A \cdot (B \cup B') \cdot C] \neq [A \cdot B' \cdot C]\Rightarrow
(A,B,C)R(A,B\cup B',C)$
\item $[(A \cup A')\cdot B  \cdot C] \neq [A' \cdot B \cdot C]\Rightarrow
(A,B,C)R(A\cup A',B,C)$
\end{enumerate}

\end{definition}

Then, for the operator defined in the counter-example, we could show that
\[(1,0,X)R(1,X,X)R(X,X,X)R(X,0,X)\] but \[[1 \cdot 0 \cdot X] \not \subseteq
[X \cdot 0 \cdot X]\] so the operator violates condition~\ref{cond:R3a}, and is
thus not a counter-example. We have not been able to prove a representation
theorem using Definition~\ref{def:R3a}, and believe it not to be valid. Yet,
we have not found any counter-example. We have discovered (by computerized
enumeration of the operators) that there are no counter-examples with
\mbox{$n=3$} and \mbox{$\lmid X \rmid = 2$}, and the question whether it is
valid for all $n$ and \mbox{$\lmid X \rmid$}, and if not, for which $n$ and
\mbox{$\lmid X \rmid$} it is valid, remains open at this stage.
```

(The six conditions of Suggested Theorem `sug:char` are in `main.tex:L1281–1306`, and representability `def:rep` is in `main.tex:L1226–1245`, over finite non-empty universe $X$ as stated at `L1116`.)

## Settlement Summary

- **Verdict:** **NO — completely classified for every finite $(n, |X|) \in \mathbb{N}_{\ge 1} \times \mathbb{N}_{\ge 1}$.** The characterization via `def:R3a` and Suggested Theorem `sug:char` is **valid if and only if** $|X| = 1$, or $n \le 2$, or $(n, |X|) = (3, 2)$. It **fails if and only if** $(n = 3 \text{ and } |X| \ge 3)$ or $(n \ge 4 \text{ and } |X| \ge 2)$.
- Proof components:
  - Positive: $|X| = 1$ (trivial), $n = 1$ (direct 6-line total-preorder proof), $n = 2$ (Theorem `the:char2`), $(n, |X|) = (3, 2)$ (exhaustive enumeration of all $19{,}683$ non-empty operators; all $1{,}133$ valid ones explicitly represented).
  - Negative: explicit $(n = 3, |X| = 3)$ counterexample (with 8-line `<`-chain contradiction, plus OR and Sen's $\alpha$ on slot 3), explicit $(n = 4, |X| = 2)$ counterexample (with 6-line `<`-chain contradiction), and two elementary extension lemmas lifting $|X| \to |X| + 1$ and $n \to n + 1$.
- Details: [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and zero-import, zero-float verifier [verify.py](verify.py) (`PASS`, `IMPORTS: [] FLOATS: [] BAD_OPS: []`).

## Gate 1 Novelty Receipt (`2026-12-23T05:38Z`)

- `ls targets`: unique slug `berger-cs0202026-def-r3a`.
- `tools/novelty_grep.py`: `0` relevant hits (`R3a` only matches unrelated base64/ARR tokens).
- `tools/isitsolved_watch.py query --no-fail`: `0` hits for `Berger Lehmann Schlechta iterated updates`.
- CrossRef: `10.1093/logcom/9.6.817`, *Journal of Logic and Computation* 9(6):817–833, Dec 1999 (`200`).
- OpenAlex (`W2050772616`, `c=15`, `filter=cites:` `200`, `13/13` returned) & Semantic Scholar (`DOI:10.1093/logcom/9.6.817`, `10/10` returned) & OpenCitations v2 (`7/7` returned):
  - `cs/0202025` (Lehmann–Magidor–Schlechta *JSL* 2001, cached): grepped — bibliography-only citation (`L2922–2923`).
  - Remaining citers (*LOFT 7* / `Nittka–Booth 2007–2008`, `Saint-Cyr–Lang 2002/2010`, `Lang–Marquis–Williams 2001`, `Dix–Schlechta 1999/2001`, `Gabbay–Schlechta 2010/2011`, `Schlechta 2008/2009`, `2020/2024` survey, `2004` Concepts, `2015` thesis): none flagged as settling `def:R3a`.
- DataCite (`1` self record `cs/0202026`), Zenodo (`0`), HAL (`0`), `search_web` (`0` prior settlements of `def:R3a` found).
