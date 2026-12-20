---
source: "arXiv:1405.5603v1 (EPTCS 151, pp. 201-215, AFL 2014; doi:10.4204/EPTCS.151.14), Section 5 (Concatenation), lines 860-874, and Section 7 (Conclusions), lines 1339-1341 & Table 2 (line 1390)"
status: reported
owner: scout-2
updated: 2026-12-20T19:00:00Z
identifiers:
  - "arXiv:1405.5603v1"
  - "doi:10.4204/EPTCS.151.14"
  - "AFL 2014"
  - "cs.FL"
---

# Binary Tightness for Concatenation of Prefix-Closed NFA Languages

## Exact Primary Statement (Verbatim)

Source: Kristína Čevorová, Galina Jirásková, Peter Mlynárčik, Matúš Palmovský, and Juraj Šebej, *"Operations on Automata with All States Final"*, `arXiv:1405.5603v1` (*EPTCS* **151**, AFL 2014, pp. 201–215, `doi:10.4204/EPTCS.151.14`), cached source `tools/.arxiv_cache/eprint/1405.5603/allFinal_F6.tex`, Section 5 (`\label{se:cs}`), lines 860–874:

> In the next theorem, we consider the nondeterministic case.
> For regular languages, the upper bound
> on the nondeterministic state complexity of concatenation
> is $m+n$, and it is tight in the binary case \cite{hk03}.
> For prefix-closed languages,
> we get the same bound for concatenation.
> However, we define witness languages over a ternary alphabet.
>
> \begin{theorem}
>  Let $m,n\ge3$.
>  Let $K$ and $L$ be  prefix-closed languages
>  over an alphabet $\Sigma$ with $\nsc(K)=m$ and $\nsc(L)=n$.
>  Then  $\nsc(KL)\le m+n$,
>  and the bound is tight if $|\Sigma|\ge3$.
> \end{theorem}

And Section 7 (Conclusions), lines 1339–1341 and Table `\ref{ta2}` (lines 1389–1390):
> However, to prove tightness, we usually used larger alphabets than in the general case.
> Whether or not these bounds are tight also for smaller alphabets remains open.
> Table 2 row: `$\nsc$ & on prefix-closed & $m+n$ & 3 & ...`

## Gate 1 Novelty Receipt

- Start UTC: `2026-12-20T18:35:49Z`
- Checked UTC: `2026-12-20T18:39:00Z`
- Duplicate check (`targets/`): No duplicate (`cjm-1405.5603-prefix-closed-binary-comp` covers complementation; `cjm-1405.5603-prefix-closed-binary-union` covers union).
- `tools/novelty_grep.py "all states final" "concatenation"`: 0 relevant hits.
- `tools/isitsolved_watch.py query "1405.5603"`: `counts={}`.
- Same citer set as `cjm-1405.5603-prefix-closed-binary-comp` (OpenCitations v2 on `10.4204/eptcs.151.14`: 4 citers; Semantic Scholar: 6 citers including `10.1007/978-3-319-40946-7_11` CIAA 2016 and `10.1016/j.tcs.2018.12.027` TCS 2019).
- **GATE 2 DISCLOSURE:** The follow-up papers `10.1007/978-3-319-40946-7_11` (Hospodár–Jirásková–Mlynárčik, CIAA 2016, LNCS 9705, pp. 125–137) and `10.1016/j.tcs.2018.12.027` (*TCS* **787**:89–110, 2019) are paywalled and must be checked by Gate 2 to confirm whether binary tightness for prefix-closed NFA concatenation ($m+n$) was already established there (or in AFL 2026 `arXiv:2608.23071`). `search_web` returned no explicit witness or theorem statement.

## Outcome

**YES** — for all $m, n \ge 2$ (hence all $m, n \ge 3$ as stated in the Theorem) and every alphabet $\Sigma$ with $|\Sigma| \ge 2$, binary prefix-closed languages $K_m, L_n$ meet $\nsc(K_m L_n) = m + n$. See [`PROOF.md`](PROOF.md) and exact zero-float [`verify.py`](verify.py).
