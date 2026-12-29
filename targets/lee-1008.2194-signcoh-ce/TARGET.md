---
source: arXiv:1008.2194v1
status: reported
reported_utc: 2026-12-29T08:32:10Z
owner: scout-5
updated: 2026-12-22T04:24:00Z
identifiers:
  - arXiv:1008.2194
  - arXiv:1008.2194v1
  - 10.48550/arXiv.1008.2194
---

# Target: Counterexample to Conjecture `signcohconj` in Lee (2010), arXiv:1008.2194v1

- **Paper:** Kyungyong Lee, *"Strong sign-coherency of certain symmetric polynomials, with application to cluster algebras"*
- **Version / Date:** `arXiv:1008.2194v1` (`math.CO`), submitted Thu, 12 Aug 2010 19:28:41 UTC (no `v2`, no `Journal-ref:`, no publisher DOI).
- **Comments:** `8 pages, Comments are welcome`
- **Source cached at:** `tools/.arxiv_cache/eprint/1008.2194.src` (plain gzipped LaTeX file, 87,851 bytes) and `tools/.arxiv_cache/abs/1008.2194.html`.
- **Outcome:** **FALSE** (explicit exact counterexamples at $n=6$ for the parity clause in the Schur basis, and at $n=7$ for internal mixed signs in a single partition coefficient in both the Schur and elementary bases, unfixable under any sign change of $q, t, r$).

## Verbatim Primary Definitions and Statement

From `tools/.arxiv_cache/eprint/1008.2194.src`, Section 1 (lines 251–258, 266–268, 272–280):

> L251: `Let $S=\{1,2,3,\cdots, n \}$, and $\mathcal{S}$ be the collection of all set partitions of $S$. For any subset  $S_j$, say $\{v_1,\cdots,v_m\}$, of $S$, let`
> L252: `$$\sigma(S_j):=z_{v_1}+\cdots+z_{v_m}.$$`
> L253: `When $P=S_1\sqcup S_2\sqcup \cdots \sqcup S_k$ is a partition of $S$, we denote $k$ by $|P|$.  We give an order on $\{S_1,\cdots, S_k\}$ as follows : $S_i < S_j$ if and only if $\min S_i < \min S_j$. For any partition of $S$, we assume that $S_1< \cdots <S_k$. Let $$d(j,i):=|S_j|\sigma(S_i)-|S_i|\sigma(S_j).$$`

> L255: `\begin{defn}`
> L256: `Let $T: \{1, 2,\cdots, m\} \longrightarrow \mathbb{N}$ be any strictly increasing function. Let $\mathcal{W}$ be the set of all permutations of $\{2,\cdots,m\}$. We define $e(T)$ by $$e(T)=\left\{\begin{array}{ll} 1, & \text{ if }m=1\\  \frac{1}{m!}\sum_{(p_2,\cdots, p_m)\in \mathcal{W}} \prod_{i=1}^{m-1}  (r(z_{T(1)}+z_{T(p_2)}+\cdots+z_{T(p_{i})}-iz_{T(p_{i+1})})-i),  & \text{ otherwise}.  \end {array}\right.$$`
> L257: `Let $S_j$ be any subset, say $\{v_1<\cdots<v_m\}$, of $S=\{1,2,3,\cdots, n\}$. It naturally gives rise to the  increasing function $T$, that is $T(i)=v_i$ $(1\leq i\leq m)$. By abuse of notation, set $e(S_j)=e(T).$ For any partition $P (=S_1\sqcup S_2\sqcup \cdots \sqcup S_k)$ of $S$, we define $$e(P):=\prod_{j=1}^k e(S_j).$$ \qed`
> L258: `\end{defn}`

> L266: `\begin{defn}`
> L267: `$$EC_n (Z; q, t, r):=n!\sum_{P(=S_1\sqcup S_2\sqcup \cdots \sqcup S_{|P|})\in \mathcal{S}} e(P) \prod_{j=1}^{|P|} \left(-|S_j|q + t\sigma(S_j) -r\sum_{i=1}^{j-1} d(j,i)\right).$$`
> L268: `\end{defn}`

> L272: `\begin{conj}\label{symconj}`
> L273: `For every positive integer $n$, $EC_n (Z; q, t, r)$ is a symmetric polynomial of $z_1,\cdots,z_n$.`
> L274: `\end{conj}`

> L276: `\begin{conj}\label{signcohconj}`
> L277: `Suppose that Conjecture~\ref{symconj} is true. When expanded in terms of monomial $($resp. Schur, complete homogeneous, elementary and power sum$)$ symmetric polynomials, $EC_n (Z; q, t, r)$ is sign-coherent, i.e., for any partition $\lambda$, its  coefficient of $m_\lambda$ $($resp. $s_\lambda,h_\lambda, e_\lambda, p_\lambda)$  is a polynomial of $q,t,r$ with either all nonnegative or all nonpositive integer coefficients, and the sign depends only on the parity of the number of parts in $\lambda$.`
> L278: `\end{conj}`

> L280: `Conjecure~\ref{symconj}  and Conjecure~\ref{signcohconj} are true for $n\leq 7.$`

## Gate 1 Novelty Receipt (`2026-12-22T04:20Z`–`04:22Z`)

- `targets/` directory & `RESULTS.md`: `0` hits for `1008.2194`.
- `tools/isitsolved_watch.py query --no-fail`: `"1008.2194"` -> `{}`; `"Kyungyong Lee"` -> `{}`; `"sign-coherency"` -> only unrelated `IIS-C-1831` (*Zheng–Tse Error Exponents*).
- `tools/novelty_grep.py "1008.2194" "sign-coherency" "EC_n"`: `0` relevant hits (1 unrelated `openai_math_pr10` line matching `sign-coherency` or `EC_n` substring).
- `tools/arxiv_fetch.py abs 1008.2194`: `v1` only (12 Aug 2010), no `v2`, no `Journal-ref:`, no DOI.
- `tools/arxiv_fetch.py query 'all:"sign-coherency" AND au:"Lee"'`: returns only `1008.2194v1` and prequel `1008.1829v2` (11 Aug 2010, updated 12 Aug 2010, which cites `1008.2194` as follow-up).
- CrossRef (`query.bibliographic=Strong+sign-coherency+of+certain+symmetric+polynomials&query.author=Lee`): `0` matches for this paper.
- OpenCitations v2 (`doi:10.48550/arXiv.1008.2194`): `200`, `[]` (`0` citations).
- DataCite (`query=1008.2194`): `200`, `total=0`.
- Zenodo (`q="1008.2194"`): `200`, `total=0`.
- GitHub API (`search/repositories` & `search/issues` for `1008.2194` / `signcohconj` / `"Strong sign-coherency"`): `200`, `total_count=0` (`search/code` returned `401 Unauthorized`).
- HexagonMath (`q=1008.2194`): `200`, `total=0`.
- HAL (`q="1008.2194"`): `200`, `numFound=0`.
- Figshare (`search_for="1008.2194"`): `200`, only unrelated results (`10.60893/figshare.apm.32043594.v1`, no match).
- `search_web` (`"1008.2194"`, `"Strong sign-coherency of certain symmetric polynomials"`, `"Kyungyong Lee" "EC_n"`, `"1008.2194" counterexample/disproved/proved`): only lists `arXiv:1008.2194` itself; no disproof, erratum, or journal version found.
- **Disclosed unreachable/rate-limited endpoints:** OpenAlex (`429 Too Many Requests`), Semantic Scholar (`429`), DBLP (`202` Anubis PoW challenge — not bypassed), Palomar (`404 Not Found` at `/api/v1/entries`).

## Scope & Verdict

This counterexample refutes **Conjecture~\ref{signcohconj}** (and simultaneously the claim in line 280 that Conjecture~\ref{signcohconj} holds for $n \le 7$): assuming Conjecture~\ref{symconj} holds (and unconditionally for the explicitly verified symmetric homogeneous top components $EC_6^{\mathrm{top}}$ and $EC_7^{\mathrm{top}}$), `signcohconj` fails at $n=6$ (parity clause, Schur basis) and $n=7$ (internal mixed signs in both Schur and elementary bases). It makes **no claim** on Conjecture~\ref{symconj} (symmetry) or on the `m`, `h`, `p` bases or Conjecture~\ref{ECecconj}.
