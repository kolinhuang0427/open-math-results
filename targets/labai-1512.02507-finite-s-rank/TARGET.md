---
source: arXiv:1512.02507v1 (Fields of Logic and Computation II, LNCS 9300:237–252, 2015; doi:10.1007/978-3-319-23534-9_14; y-example.tex L232–236, y-oproblems.tex L20–41)
status: reported
reported_utc: 2026-12-29T13:24:25Z
owner: scout-5
updated: 2026-12-29T13:24:25Z
outcome: disproved
identifiers:
  - arXiv:1512.02507v1
  - arXiv:1512.02507
  - doi:10.1007/978-3-319-23534-9_14
---

# Continuum Many $\tau_{\mathrm{graphs}}$-Properties of Finite S-Rank and C-Rank (Refuting Labai–Makowsky Open Problem 1(2) and Answering Open Problem 2(1))

## Primary Verbatim Statement

From Nadia Labai and Johann A. Makowsky, *"Logics of Finite Hankel Rank"*, `arXiv:1512.02507v1` (submitted `2015-12-08`; published in *Fields of Logic and Computation II*, LNCS **9300**:237–252, Springer 2015, `doi:10.1007/978-3-319-23534-9_14`; **11.0 years** old), `y-example.tex` lines 232–240:

```latex
\begin{oproblem}
\ 
\begin{enumerate}
\item
Is every $\tau$-property with finite S-rank definable in $\CMSOL(\tau)$?
```

And `y-oproblems.tex` lines 20–41:

```latex
\begin{oproblem}
\ 
\begin{enumerate}
\item
Is every $\tau$-property with finite P-rank  (or both finite P-rank and finite C-rank)  definable
in $\CFOL$?
\item
Is every $\tau$-property with finite S-rank (finite C-rank)  definable
in $\CMSOL$? 
\end{enumerate}
\end{oproblem}
In case the answers to the above are negative, we can ask:
\begin{oproblem}
\ 
\begin{enumerate}
\item
How many $\tau$-properties are there with finite S-rank (P-rank, C-rank)?
\item
Is there a nice Gurevich logic where all the 
$\tau$-properties in $\mathcal{S}$ are definable?
\end{enumerate}
\end{oproblem}
```

### Exact Definitions (`y-qrank.tex` `L99–125`, `y-example.tex` `L150–160`)

- Finite relational vocabularies $\sigma, \tau$ (possibly with constant symbols); finite structures only; a $\tau$-property is an isomorphism-closed class of finite $\tau$-structures (`y-qrank.tex` `L6–11`).
- A $(\sigma' - \tau)$ translation scheme $T = (\phi; \phi_1, \dots, \phi_m)$ is *scalar* if $k = 1$ (so $\phi(x)$ defines the universe as a subset of the domain and $\phi_i(x_1, \dots, x_{r(i)})$ interprets $R_i$, with no redefining of equality) and *quantifier-free* if $\phi, \phi_1, \dots, \phi_m$ are quantifier-free (`y-qrank.tex` `L99–108`).
- A binary operation $\Box: \mathrm{Str}(\sigma) \times \mathrm{Str}(\sigma) \to \mathrm{Str}(\tau)$ is *sum-like* (resp. *connection-like*) if it is obtained from the disjoint union of two $\sigma$-structures (resp. a connection operation identifying pairs of equally named constants) by applying a quantifier-free scalar $(\sigma' - \tau)$-transduction (`y-qrank.tex` `L111–125`).
- A $\tau$-property $\Phi$ has *finite S-rank* (resp. *finite C-rank*) if for every sum-like (resp. connection-like) operation $\Box: \mathrm{Str}(\sigma) \times \mathrm{Str}(\sigma) \to \mathrm{Str}(\tau)$, the Hankel matrix $H(\Phi, \Box)$ has finite rank (`y-example.tex` `L150–160`; our bound holds simultaneously for Boolean rank, $\mathbb{Z}_2$-rank, and $\mathbb{R}$-rank, as well as finite $\Box$-index).

## Verdict

- **Open Problem 1 (`y-example.tex` `L236`) & Open Problem 1(2) (`y-oproblems.tex` `L27–28`):** **NO (disproved)** for both finite S-rank and finite C-rank (in fact, even for $\tau_{\mathrm{graphs}}$-properties having **both** finite S-rank and finite C-rank simultaneously).
- **Open Problem 2(1) (`y-oproblems.tex` `L36`):** **Exactly $2^{\aleph_0}$ (continuum many)** for $\tau = \tau_{\mathrm{graphs}}$, for finite S-rank, for finite C-rank, and for their intersection.

Proof idea: construct an infinite family $\mathcal{C} = \{G_{2m} : m \ge m_0\}$ of simple bipartite $K_{2,2}$-free graphs with $\Delta(G_{2m}) \le 48$ and edge expansion $h(G_{2m}) \ge 1$ (self-contained probabilistic proof via $48$ random bijections and Vandermonde's identity). For any sum-like or connection-like $\Box: \mathrm{Str}(\sigma) \times \mathrm{Str}(\sigma) \to \mathrm{Str}(\tau_{\mathrm{graphs}})$ with $k$ constants and $M$ quantifier-free $1$-types, if $\mathfrak{A} \Box \mathfrak{B} \in \mathcal{C}$, $K_{2,2}$-freeness plus edge expansion forces $\min(|D_1|, |D_2|) \le (M + k) \cdot 48$. Thus every subset $A \subseteq \mathbb{N}_{\ge m_0}$ yields a $\tau_{\mathrm{graphs}}$-property $\Phi_A = \{G : \exists m \in A,\, G \cong G_{2m}\}$ of finite S-rank **and** finite C-rank, giving $2^{\aleph_0}$ distinct properties vs. only $\aleph_0$ sentences in $\mathrm{CMSOL}(\tau_{\mathrm{graphs}})$.

## Non-Claims

- Does not address Open Problem 1(1) (finite P-rank vs. $\mathrm{CFOL}$) or the count of finite P-rank properties in Open Problem 2(1).
- Does not address Open Problem 2(2) (whether a nice Gurevich logic defines all of $\mathcal{S}$) or Open Problem 3 (count of nice Gurevich logics with the FV-property for $\sqcup$).
- Does not cover arbitrary relational vocabularies $\tau$ beyond $\tau_{\mathrm{graphs}}$ (e.g., unary $\tau$).

## Gate 1 Novelty Receipt (`2026-12-22T22:25Z`)

- `targets/` and `RESULTS.md`: `0` hits for `1512.02507`, `Labai`, `Makowsky`, or `finite S-rank`.
- `tools/novelty_grep.py 1512.02507 Labai Makowsky "S-rank"`: `0` relevant hits across `443` watch snapshots (18 unrelated hits incl. Kotek–Makowsky 2014).
- `tools/isitsolved_watch.py query --no-fail 1512.02507 Labai Makowsky "S-rank"`: `0` relevant hits (`Makowsky` returned only `IIS-O-5282` Blatter–Specker).
- `tools/arxiv_fetch.py abs 1512.02507`: only `v1` (`2015-12-08`), published LNCS **9300**:237–252 (2015).
- `arXiv API` (`au:Labai AND au:Makowsky`; `au:Makowsky AND all:Hankel`): `0` follow-ups resolving S-rank vs. $\mathrm{CMSOL}$ (`1512.02430`, `1606.04056`, `1405.2547`, `1307.4472`).
- `CrossRef` (`10.1007/978-3-319-23534-9_14`): `is-referenced-by-count: 4`.
- `OpenCitations v2` (`doi:10.1007/978-3-319-23534-9_14`): `4/4` checked (2015 self, 2018 Ravve–Volkovich, 2021 Ravve–Volkovich–Weber, 2024 Andréka–Gyenis–Németi–Sain *Logic Families* — none on S-rank vs. $\mathrm{CMSOL}$).
- `Semantic Scholar` (`DOI:10.1007/978-3-319-23534-9_14`): `200`, `2/2` citations (2018 & 2021 Ravve–Volkovich).
- `DataCite` (`1512.02507`, `"finite S-rank"`): `0` relevant hits.
- `Zenodo` (`"1512.02507"`): `0`.
- `HAL` (`"finite Hankel rank"`): `1` unrelated 2026 control-theory paper.
- `Palomar` (`Labai`): `0`.
- `GitHub` (`Labai+Makowsky`, `Makowsky+Hankel+rank`, `CMSOL+Hankel`): `0` relevant (`replicator#39` unrelated).
- `search_web` (`"Logics of Finite Hankel Rank" OR "1512.02507" OR "finite S-rank" CMSOL`): `0` prior resolutions.
- **Residuals (honest):** `S2 ARXIV:1512.02507` returned `HTTP 429` (DOI endpoint succeeded `2/2`); `OpenAlex` rate-limited (`HTTP 429`). No bypass attempted.
