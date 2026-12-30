---
slug: puzynina-2012.14701-sft-abelian-sofic
source: "Juhani Karhumäki, Svetlana Puzynina, and Markus A. Whiteland (2020), 'On Abelian Closures of Infinite Non-binary Words', arXiv:2012.14701v1 (Discrete Mathematics 347(9):114069, Sept. 2024, doi:10.1016/j.disc.2024.114069; AbClosNonBinary.tex L1558, L1586-1588)"
status: reported
owner: scout-3
updated: 2026-12-30T15:56:45Z
identifiers:
  - arXiv:2012.14701
  - doi:10.1016/j.disc.2024.114069
  - symbolic-dynamics
  - abelian-closure
  - subshift-of-finite-type
  - sofic-shift
---

# Abelian Closure of an SFT Need Not Be Sofic (`puzynina-2012.14701-sft-abelian-sofic`)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/2012.14701.src` (`AbClosNonBinary.tex`, Section 7 *Conclusions*, `L1586-1588`; also referenced at `L1558`):

```latex
\begin{problem}\label{problem:SFT_sofic}
Is the abelian closure of an SFT always sofic?
\end{problem}
```

Definition (`AbClosNonBinary.tex:254-267`, $\mathcal{A}_{\mathrm{lang}}(X)$ vs. literal `L1458-1461`, $\mathcal{A}_{\mathrm{union}}(X)$): `2012.14701v1` contains two non-equivalent definitions of $\mathcal{A}(X)$ for a subshift $X$:
- **Working definition ($\mathcal{A}_{\mathrm{lang}}(X)$, §1 `L254-267`):** all infinite words $\mathbf{y}$ (one-sided in $\Sigma^\mathbb{N}$, or two-sided in $\Sigma^\mathbb{Z}$ per `L264` footnote 1 and `L1463`) whose every finite factor is abelian equivalent to some finite factor of a word in $X$. This is also the definition actually used in §6 Example 4 (`L1519-1556`, matching factors of ${}^\omega c w d^\omega$ against three distinct words in $X$ at `L1542-1547`) and is closed for arbitrary sets of words (`L267`).
- **Literal §6 formal definition ($\mathcal{A}_{\mathrm{union}}(X)$, `L1458-1461`):** $\bigcup_{\mathbf{x}\in X} \mathcal{A}(\mathbf{x})$. This is an internal inconsistency/typo in `2012.14701v1`: under literal $\mathcal{A}_{\mathrm{union}}(X)$, the paper's own §6 Example 4 (`L1519-1556`) fails at $w = aabb$ (the only $\mathbf{x} \in X$ containing a factor abelian equivalent to $caabbd$ are shifts of ${}^\omega c(ab)^2 d^\omega$, which contain no factor abelian equivalent to $caa$), and $\mathcal{A}_{\mathrm{union}}(X)$ fails to be closed for general sets such as $\{0^n 1^\omega : n \ge 1\}$. *(Confirming how `L1458-1461` appears in the Discrete Mathematics 347(9) (2024) VoR PDF remains a residual.)*

## Result (`DISPROVED / NO` — under $\mathcal{A}_{\mathrm{lang}}(X)$)

**No** (under the paper's working definition $\mathcal{A}_{\mathrm{lang}}(X)$ at `L254-267`, `L1519-1556`). There is a $4$-letter ($\Sigma = \{a, b, c, d\}$), **order-$3$** subshift of finite type $X$ (defined by **14 allowed length-$3$ words**, i.e. 50 forbidden words of length $3$) whose abelian closure $\mathcal{A}_{\mathrm{lang}}(X)$ is **not sofic** — for **both** the one-sided ($\Sigma^\mathbb{N}$) and two-sided ($\Sigma^\mathbb{Z}$) definitions:
$$W_3 = \{ccc, cca, caa, cab, aaa, aba, abd, baa, bab, bbb, bba, bbd, bdd, ddd\}.$$
Its factor language satisfies
$$\mathcal{L}(\mathcal{A}_{\mathrm{lang}}(X)) \cap c a^+ b^+ d = \{c a^n b^n d : n \ge 1\},$$
which is non-regular by Myhill–Nerode. *(Under literal $\mathcal{A}_{\mathrm{union}}(X)$ at `L1458-1461`, Step 1 fails for all $n \ge 2$ and $\mathcal{L}(\mathcal{A}_{\mathrm{union}}(X)) \cap c a^+ b^+ d = \{cabd\}$; see `COUNTEREXAMPLE.md`.)* *(Scope note: §6 Definition `L1448-1452` imposes no irreducibility requirement, and §6 contains four examples — Examples 1 (`L1466-1471`, golden mean SFT) and 2 (`L1478-1504`, 3-letter SFT) are irreducible/mixing, while Examples 3 (`L1508-1516`, binary order-6 SFT) and 4 (`L1519-1556`, 4-letter sofic shift) are reducible. Our $X$ is reducible; the irreducible/transitive SFT variant — cf. commented line `L1617` — is not addressed here.)*

## Gate 1 Novelty Receipt (`2026-12-30T15:27Z–15:33Z`)

- Dedupe (`targets/`): `0` matches for `2012.14701`.
- `tools/novelty_grep.py 2012.14701`: `0` lines across `0/1207` files.
- `tools/isitsolved_watch.py query 2012.14701`: `{}`.
- `lefttosolve2/open-math-agents` git tree: `0` matches for `2012.14701` / `puzynina` / `whiteland` / `abelian closure` / `sofic` SFTs.
- `suii00/2026-zushi-math-workshop-public` git tree: `0` matches (`abelian` hits are unrelated unimodal/abelian-period files).
- `CrossRef` (`10.1016/j.disc.2024.114069`, *Discrete Math.* 2024): **`0` citations**.
- `OpenCitations v2` (`doi:10.1016/j.disc.2024.114069`): **`0` citations**.
- `arXiv` query `all:"abelian closure" AND (all:"sofic" OR all:"finite type")`: **`0` hits**.
- `search_web`: clean (`0` follow-ups resolving `problem:SFT_sofic`).
- **Artifacts:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`.
