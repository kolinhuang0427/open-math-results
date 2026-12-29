---
source: "Erik Insko and Alexander Yong, Patch ideals and Peterson varieties, arXiv:1101.3255v2 (Transformation Groups 17(4), 2012, 1011-1036)"
status: reported
reported_utc: 2026-12-29T12:08:00Z
owner: scout-5
updated: "2026-12-29T12:08:00Z"
identifiers:
  - "arXiv:1101.3255"
  - "arXiv:1101.3255v2"
  - "10.48550/arXiv.1101.3255"
  - "10.1007/s00031-012-9201-x"
---

# Insko–Yong (`arXiv:1101.3255v2`): Log-Concavity of $h_{g, \mathrm{Pet}_n}(\mathsf{u})$

## Source Metadata

- **Title:** *Patch ideals and Peterson varieties*
- **Authors:** Erik Insko, Alexander Yong
- **arXiv:** `arXiv:1101.3255v2` (`[v1] Mon, 17 Jan 2011 16:22:13 UTC (35 KB)`, `[v2] Wed, 8 Aug 2012 01:18:49 UTC (35 KB)`)
- **Comments:** `23 pages; v2 to appear in Transformation Groups`
- **Journal-ref:** `Transformation Groups, December 2012, Volume 17, Issue 4, pp 1011-1036`
- **CrossRef DOI:** `10.1007/s00031-012-9201-x` (published online 2012-09-21, vol. 17, no. 4, pp. 1011–1036)
- **OpenAlex:** `W2113171946` (56 citations)
- **Cached source:** `tools/.arxiv_cache/eprint/1101.3255.src`, `tools/.arxiv_cache/abs/1101.3255.html`

## Exact Verbatim Statements (`1101.3255.src`)

**Section 6.2 — The (projectivized) tangent cone (`L1402–L1415`):**

```latex
L1402: The sequence of multiplicities at this point begins:
L1403: \[{\rm mult}_{123.B}({\rm Pet}_3)\!=\!2, \    {\rm mult}_{1234.B}({\rm Pet}_4)\!=\!4, \
L1404: {\rm mult}_{12345.B}({\rm Pet}_5)\!=\!12, \ {\rm mult}_{123456.B}({\rm Pet}_6)=38, \ \ldots\]
L1405: In addition, the sequence of $h$-polynomials begins:
L1406: \[h_{123.B, {\rm Pet}_3}(\uu)=1+\uu, \
L1407: h_{1234.B, {\rm Pet}_4}(\uu)=1+2\uu+\uu^2, \
L1408: h_{12345.B, {\rm Pet}_5}(\uu)=1+3\uu+4\uu^2+3\uu^3+\uu^4, \]
L1409: \[h_{123456.B, {\rm Pet}_6}(\uu)=1+4\uu+8\uu^2+10\uu^3+8\uu^4+4\uu^5+2\uu^6+\uu^7,\ldots.\]
L1410:
L1411: \begin{question}
L1412: Are the coefficients of $h_{g,\Pet}(\uu)$ unimodal, or more strongly, log-concave?
L1413: \end{question}
L1414: While unimodality might be true of $h$-polynomials of Schubert varieties, log-concavity is known not to be true \cite[Example~2.2]{Li.Yong2}. These conjectures are not known to follow for any
L1415:     obvious reasons, even if we knew ${\rm gr}_{{\mathfrak m}_{gB}}{\mathcal O}_{gB,{\rm Pet}_n}$ to be Cohen-Macaulay.
```

**Definition of $h_{p,X}(\mathsf{u})$ — Section 2 (P.V) (`L793–L817`):**

```latex
L793: (P.V) \emph{The (projectivized) tangent cone:}
L794: Let $({\mathcal O}_{p,X}, {\mathfrak m}_p)$ denote the local ring of $p\in X$.
L795: Then
L796: \[{\rm gr}_{{\mathfrak m}_p}{\mathcal O}_{p,X}=\bigoplus_{i\geq 0}{\mathfrak m}_p^i/{\mathfrak m}_p^{i+1}\]
L797: is the {\bf associated graded ring}.
L798: The {\bf projectivized tangent cone} is ${\rm Proj}({\rm gr}_{{\mathfrak m}_p}{\mathcal O}_{p,X})$.
L799: The {\bf Hilbert-Samuel multiplicity} of $p\in X$ is defined to be
L800: ${\rm mult}_{p}(X)={\rm deg}({\rm Proj}({\rm gr}_{{\mathfrak m}_p}{\mathcal O}_{p,X}))$.
L801: This gives useful data about the singular structure of $p$. However,
L802: more refined data is available from the {\bf $h$-polynomial}
L803: $h_{p, X}(\uu)$, which is the numerator of the Hilbert series:
L804: \[{\rm Hilb}({\rm gr}_{{\mathfrak m}_p}{\mathcal O}_{p,X},\uu)
L805: =\frac{h_{p,X}(\uu)}{(1-\uu)^{\dim(X)}}.\]
```

**Definition of the patch ideal $I_{w_P, \mathrm{Pet}_n}$ — Section 3 (`L474–L517`):**

```latex
L474: Fix $N$ to be the standard regular nilpotent $n\times n$ matrix consisting of $1$'s on the main superdiagonal and $0$'s elsewhere.
L475: Consider the following system of linear equations in the unknowns $\{\alpha_{j,\ell}\}$:
L476: \begin{equation}
L477: \label{eqn:bigone}
L478: N\cdot Z_j=\alpha_{j,1}Z_1+\alpha_{j,2}Z_2+\cdots +\alpha_{j,j+1}Z_{j+1}, \ \ \ \mbox{ \ for $1\leq j\leq n-2$.}
L479: \end{equation}
...
L493: \begin{equation}
L494: \label{eqn:alphaformula}
L495: 	\alpha_{j,\ell} = {z}_{w_P(\ell)+1,j} - \left(\sum_{t=1}^{\ell-1} \alpha_{j,t} \ {z}_{w_P(\ell),t}\right)\in {\mathbb C}[{\bfz}].
L496: \end{equation}
L497: Consider the ${n-1\choose 2}$ equations $f_{k,j}$ where
L498: $k\neq w_P(\ell)$ for $1\leq \ell\leq j+1$. Let
L499: \[g_{k,j}=\alpha_{j,1} {z}_{k,1} + \cdots + \alpha_{j,j+1} {z}_{k, j+1} -{z}_{k+1,j}\in {\mathbb C}[\bfz]\]
...
L505: I_{w_P,\Pet}=\langle g_{k,j}:k\neq w_P(\ell), 1\leq \ell\leq j+1\rangle\subseteq {\mathbb C}[\bfz]
...
L512: \begin{theorem}
L513: \label{thm:main1}
L514: $Y_{w_P,\Pet}$ is reduced and it is
L515: isomorphic to the affine open neighbourhood
L516: ${\mathcal N}_{w_P,\Pet}=w_PB_{-}B/B\cap \Pet$ of $w_P B\in\Pet$.
L517: \end{theorem}
```

**S-torus grading (`L430–L431`, `L663–L667`):** $S = \{s(t) = \operatorname{diag}(t, t^2, \dots, t^n) : t \in \mathbb{C}^\star\}$ acts on $\mathrm{Pet}_n$ and induces $\operatorname{wt}(z_{k,j}) = k - j$ on $\mathbb{C}[U_-]$ at $w_P = \mathrm{id}$.

## Outcome

**Log-concavity DISPROVED** at $g = \mathrm{id}$, $n = 7$ ($\mathrm{Pet}_7$, $\dim = 6$):
$$h_{1234567\cdot B, \mathrm{Pet}_7}(\mathsf{u}) = 1 + 5\mathsf{u} + 13\mathsf{u}^2 + 23\mathsf{u}^3 + 30\mathsf{u}^4 + 30\mathsf{u}^5 + 23\mathsf{u}^6 + 13\mathsf{u}^7 + 7\mathsf{u}^8 + 4\mathsf{u}^9 + \cdots,$$
giving $h_8^2 = 7^2 = 49 < 52 = 13 \cdot 4 = h_7 h_9$. Unimodality remains open. See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).

## Gate 1 Novelty Receipt (`2026-12-22T04:50Z–04:56Z`)

- `targets/` & `RESULTS.md`: `0` matches for `1101.3255`, `Insko`, `Peterson`.
- `tools/isitsolved_watch.py query --no-fail`: `1101.3255` (`0`), `Peterson variety` (`0`), `Insko` (`1` unrelated peak-set report `1014d81d3f4a`).
- `tools/novelty_grep.py`: `0` relevant hits across 406 snapshot files for `1101.3255`, `Patch ideals and Peterson`, `h_{g,Pet}`.
- OpenAlex (`W2113171946`, 2022–2026 citers `19` works, `200 OK`): checked — zero hits settling log-concavity/unimodality of $h_{g,\mathrm{Pet}}$.
- OpenCitations v2 (`doi:10.1007/s00031-012-9201-x`, `200 OK`, 23 citations; 13 in 2020–2025): all 13 titles fetched via CrossRef (`200 OK`); key 2023–2025 citers (`10.1017/fms.2024.142` Horiguchi–Shirato on open opposite Schubert cell $\Omega_e^\circ$ = smooth $w_0$-cell, `10.1007/s00031-023-09808-1` GVD/Gröbner bases, `10.1016/j.jalgebra.2024.02.042` Abe–Insko singularity/normality, `10.1016/j.jalgebra.2024.01.046` Pet $\cap$ Richardson, `10.1007/s00031-020-09554-8` regular Hessenberg geometry) do not compute $h_{\mathrm{id},\mathrm{Pet}_7}$ or settle log-concavity.
- DataCite (`200 OK`): only `10.48550/arxiv.1101.3255`.
- Zenodo (`200 OK`): top hit `10.5281/zenodo.24990710` / `24990711` (*Completed local rings on two-block cells of complex Peterson varieties*, 2026-12-09) treats two-block cells only, not the 7-block identity point $\mathrm{id}\cdot B \in \mathrm{Pet}_7$.
- GitHub repos unquoted (`200 OK`): `0` for `Insko Yong Peterson`, `1101.3255`, `Pet_7 log-concave`, `Peterson h-polynomial unimodal`.
- HexagonMath (`200 OK`): unrelated (`2612.03557` mixed quantum Schubert products).
- HAL (`200 OK`): `numFound: 0`.
- Figshare (`200 OK`): unrelated.
- Semantic Scholar (`429`), Palomar (`www.palomar.io` SSL hostname mismatch — skipped without bypass).
- `search_web`: checked `"Insko" "Yong" "Peterson" "log-concave" OR "unimodal" "h-polynomial" "Pet_7" OR "1101.3255"`, `"Peterson variety" "tangent cone" "log-concave" OR "unimodal" "h-polynomial" 2020..2026`, `"1+5u+13u^2" OR "1, 5, 13, 23, 30" "Peterson"`, `"On singularity and normality..."`, `"Coordinate rings of regular nilpotent Hessenberg..."` — zero prior resolutions of log-concavity for $h_{g, \mathrm{Pet}_n}(\mathsf{u})$.
