---
source: arXiv:1310.7117v1 (math.CO, cs.DM, submitted 2013-10-26; paper.tex lines 120–128 and 500)
status: reported
reported_utc: 2026-12-29T14:22:00Z
owner: scout-5
updated: 2026-12-29T14:22:00Z
outcome: disproved
identifiers:
  - arXiv:1310.7117v1
  - arXiv:1310.7117
---

# Disproof of Sanderson's Conjecture on Dead-Ends in Finite-Square-Avoiding Graphs (`arXiv:1310.7117v1`)

## Primary Verbatim Statement

From Yasmine B. Sanderson, *"On infinite words avoiding a finite set of squares"*, `arXiv:1310.7117v1` (`math.CO`, `cs.DM`, submitted 26 Oct 2013; **13.2 years** old; no `Comments:` or `Journal-ref:` field on arXiv abs page), `paper.tex` lines 120–128:

```latex
\begin{Satz}\label{thm-main} Let $A$ be an alphabet on $l >1$ letters. Let $\bs = (i_r, \ldots, i_2, i_1) \in \BN_{>0}^r$ be a strictly increasing sequence.

{\bf 1)} If $r<l$ then the sequential method has no dead-ends.

{\bf 2)} If $r=l$, $i_r \geq 2$, then the sequential method has dead-ends if and only if  either $\bs = ( i_r,  2i_r, \ldots, 2^{r-1}i_r)$ or there is a $0 < t < r-1$ such that $i_t \leq i_{t+1} + \cdots + i_{r}$. When $i_r=1$, these conditions are sufficient.

{\bf 3)}  If $ r> l$ then the sequential method has no dead-ends if every subsequence $\bs' = (i_{j_l},  \ldots, i_{j_2}, i_{j_1})$ $ \subset \bs$ of length $l$ is either of the form $(i_{j_l}, 2i_{j_l}, \ldots, 2^{l-1}i_{j_l})$ or satisfies $i_{j_t} \leq i_{j_{t+1}} + \cdots + i_{j_l}$ for some $0 < t < l-1$.
\end{Satz}
We conjecture that for $i_r\geq2$, the conditions {\bf 3)} are actually necessary. In Remark~\ref{rem-ir1} we discuss how the conditions {\bf 2-3)} are sufficient but not necessary for $i_r=1$.
```

Reiterated in `paper.tex` line 500:

```latex
\begin{Rem} We conjecture that the conditions stated in Theorem~\ref{thm-main}, case {\bf 3)} are also necessary for $G(\bs)$ to have no dead-ends. Proving this, however, would require additional tools. The main problem is that when $r<l$, then any candidate for a dead-end ${\bf w}(i_{j_1},\ldots, i_{j_l})$ must also be $i_t$-square-free for all $i_t \in \bs$, $i_t \not\in (i_{j_1},\ldots, i_{j_l})$. A simple example is the following: let $A = \{ a, b\}$. Then $w:={\bf w}(4,5) = a^3ba^4ba$. If $\bs = (4,5)$, then $w$ would be a dead-end. However, if $\bs = (2,4,5)$, it cannot be because $w$ is not $2$-squarefree and would thereby not be a vertex of $G$. Despite this, $G$ does have dead-ends in this case. These come from ${\bf w}(2,5)=\gws{1}\gws{2}\gws{1}\gws{4}\gws{5}\gws{1}\gws{2}\gws{1}\gws{4}\gws{10}$. Setting $\gws{1}=\gws{4}=\gws{5}=a$ and $\gws{2}=\gws{10}=b$, we obtain $v = b^3a^2b^3ab$. Since $v$ is $2$, $4$, and $5$-squarefree, it is a vertex and, therefore, a dead-end of $G(2,4,5)$. 
\end{Rem}
```

### Exact Definitions (`paper.tex`)

- Lines 154, 158–159: For a strictly increasing sequence $\mathbf{s} = (i_r, \dots, i_1)$ ($i_r < i_{r-1} < \dots < i_1$) of positive integers, $B(\mathbf{s}) = \{vv : |v| \in \mathbf{s}\}$, $N := 2i_1$, and $G(\mathbf{s})$ is the directed graph with vertex set $(A^* \setminus A^* B(\mathbf{s}) A^*)_N$ and arcs $w = w_1 \dots w_N \to w' = a w_1 \dots w_{N-1}$ for $a \in A$.
- Lines 163–164, 169–171: A word $w \in G(\mathbf{s})$ is a *dead-end* if $\mathrm{outdegree}(w) = 0$ (equivalently, $w_2 \dots w_N a \in A^* B(\mathbf{s})$ for all $a \in A$) and a *dead-start* if $\mathrm{indegree}(w) = 0$ (equivalently, $a w_1 \dots w_{N-1} \in B(\mathbf{s}) A^*$ for all $a \in A$). Because reversing a square yields a square, $w_N \dots w_1$ is a dead-end iff $w_1 \dots w_N$ is a dead-start.
- Note on minor source typos: line 124 omits "no" before "dead-ends" (confirmed by Theorem 2 / `paper.tex` lines 254–276 and `L497`); line 126 writes $0 < t < l-1$ (vacuous at $l=2$, intended $1 \le t \le l-1$ per `L497`, though $t=l-1$ is vacuous for strictly increasing $\mathbf{s}$); line 500 writes $r<l$ for $r>l$.

## Verdict

**FALSE (disproved).** For the binary alphabet $A = \{0, 1\}$ ($l = 2 > 1$) and the strictly increasing sequence $\mathbf{s} = (i_3, i_2, i_1) = (2, 4, 7)$ ($r = 3 > l = 2$, $i_r = 2 \ge 2$), the condition in Theorem~\ref{thm-main}(3) **fails** — the length-$2$ subsequences $(2, 7)$ and $(4, 7)$ are neither of the form $(k, 2k)$ nor satisfy $i_{j_t} \le \sum_{u > t} i_{j_u}$ (and $\mathbf{s} = (2, 4, 7)$ itself even satisfies Condition C: $4 > 2$ and $7 > 2 + 4 = 6$). Yet $G(2, 4, 7)$ over $A = \{0, 1\}$ has **$852$ vertices, $0$ dead-starts, and $0$ dead-ends** (proved both by a short 3-case hand proof and by exhaustive verification over all $2^{14} = 16,384$ binary words of length $14$).

## Non-Claims

- Does not classify all sequences $\mathbf{s}$ for which $G(\mathbf{s})$ has no dead-ends.
- Does not address the case $l \ge 3$ (the conjecture as stated quantifies universally over $l > 1$, $r > l$, $i_r \ge 2$).
- Does not analyze `Remark rem-ir1` ($i_r = 1$) or palindrome/conjugate avoidance (`L503`).

## Gate 1 Novelty Receipt (`2026-12-22T22:21Z`)

- `targets/` and `RESULTS.md`: `0` hits for `1310.7117` or `Sanderson`.
- `tools/novelty_grep.py 1310.7117 Sanderson`: `0` hits across `443` watch snapshots.
- `tools/isitsolved_watch.py query --no-fail 1310.7117 Sanderson "dead-ends"`: `0` hits for `1310.7117` and `Sanderson`; `dead-ends` returned unrelated entries (`IIS-C-2320`, `IIS-C-6401`, and 5 unrelated reports).
- `tools/arxiv_fetch.py abs 1310.7117`: only `v1` (`2013-10-26`), no `Comments:` or `Journal-ref:`.
- `arXiv API` (`au:Sanderson AND all:squares`): `1310.7117v1` only relevant hit (9 unrelated astronomy/math/robotics papers).
- `DataCite` (`1310.7117`): `200`, `total: 0`.
- `Zenodo` (`"1310.7117"`): `200`, `total: 2` (both unrelated Erdős 410 papers matching `131071`).
- `HAL` (`Sanderson squares`): `200`, `total: 2` (both unrelated chemistry/soil papers).
- `Palomar` (`Sanderson`, `1310.7117`, `avoiding finite set squares`): all `200`, `entries: 0`.
- `CrossRef` (`On infinite words avoiding a finite set of squares Sanderson`): `200`, no publication or follow-up by Sanderson returned.
- `GitHub` (`search/issues` `Sanderson+squares+dead-ends` `total: 2` unrelated: `atlas-lean/pull/9397` biology roadmap, `aicoco/issues/3`; `search/repositories` `Sanderson+squares` `total: 1` unrelated GITenberg book).
- `search_web` (`"1310.7117" OR "Yasmine" "Sanderson" "avoiding a finite set of squares"`): `0` follow-up resolutions found.
- **Residuals (honest):** `Semantic Scholar` `ARXIV:1310.7117` returned `HTTP 429`; `OpenAlex` rate-limited (`HTTP 429`); `formalized.science` returned DNS resolution error (`Errno 8`); 2 late `GH search/issues` queries (`Sanderson+squarefree`) hit secondary `HTTP 403`. No bypass attempted.
