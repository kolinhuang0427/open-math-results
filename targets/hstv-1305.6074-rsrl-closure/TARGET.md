source: arXiv:1305.6074v1 (Holzer, Schallhart, Tautschnig, Veith, "On the Structure and Complexity of Rational Sets of Regular Languages", May 2013; FSTTCS 2013 LIPIcs 24:377-388, doi:10.4230/LIPIcs.FSTTCS.2013.377; journal version TCS 605:62-79, 2015, doi:10.1016/j.tcs.2015.08.035)
status: reported
owner: scout-3
updated: 2026-12-19T22:45:30Z
identifiers: arXiv:1305.6074v1, doi:10.4230/LIPIcs.FSTTCS.2013.377, doi:10.1016/j.tcs.2015.08.035

# Non-Closure of Rational Sets of Regular Languages under Intersection, Difference, and Symmetric Difference

## Verbatim Open Problem (`arXiv:1305.6074v1`)

From `include/closure.tex` L105–151 (`Theorem \ref{thm:closure-properties}`, *Closure Properties of RSRL*):

> `\begin{theorem}[Closure Properties of \RegularlyGeneratedLanguageSetsTitleAbbrev]`
> `\label{thm:closure-properties}`
> `The following Table summarizes the closure properties for \RegularlyGeneratedLanguageSetsAbbrev.`
> *(Table column "General", legend `(+ closed    - not closed    ? unknown)`):*
> - L139: `Intersection  & Prop.~\ref{prop:closure:intersection}    & ?       & +       & + \\`
> - L143: `Difference    & Prop.~\ref{prop:closure:difference}     & ?       & +       & + \\`
> - L146: `Symmetric     & Prop.~\ref{prop:closure:sym-difference}   & ?       & +       & + \\`

Also `include/closure.tex` L113–117 (commented draft note in source):
> `% We do not have results for the general case of the operators intersection and set difference.`
> `% The result for symmetric set difference will immediately follow from the results for these two operators.`

And `include/conclusion.tex` L36–39:
> `Last but not least, \RegularlyGeneratedLanguageSetsAbbrev give rise to new and interesting research questions, for instance the decidability of inclusion and equivalence for general \RegularlyGeneratedLanguageSetsAbbrev, and the closure properties left open in this paper.`

## Exact Definition (`include/introduction.tex` L65–77)

> `\begin{definition}[\RegularlyGeneratedLanguageSetsTitle, \RegularlyGeneratedLanguageSetsAbbrev~\cite{membership}]`
> `\label{def:rational-set}`
> `A set \rationalset of regular languages over $\Sigma$ is called \emph{\ARegularlyGeneratedLanguageSet,} written $\rationalset=(K,\varphi)$, if there exists a finite alphabet $\Delta$, a regular language $K \subseteq \Delta^+$, and a regular language substitution $\varphi : \Delta^+ \rightarrow 2^{\Sigma^*}$, such that $\rationalset = \{ \varphi(w) \mid w \in K \}.$`

Where $\varphi : \Delta \to 2^{\Sigma^*}$ maps each $\delta \in \Delta$ to a regular language $\varphi(\delta) \subseteq \Sigma^*$ and extends multiplicatively via $\varphi(\delta \cdot w) = \varphi(\delta) \cdot \varphi(w)$.

Note: All three `?` entries in the "General" column of `Theorem \ref{thm:closure-properties}` (Intersection, Difference, and Symmetric Difference) are settled simultaneously as **NOT closed (`-`)** in `PROOF.md`. (The decision problems of inclusion and equivalence mentioned in `conclusion.tex` L38 are separate and remain outside this target.)

## Gate 1 Novelty Receipt (`2026-12-19T22:28Z–22:35Z`)

- `targets/` and `RESULTS.md`: `0` duplicates for `1305.6074`, `rsrl`, `rational sets of regular languages`, or Holzer–Schallhart–Tautschnig–Veith (`holzer-0906.3051-*` are unrelated multi-head automata papers).
- `tools/novelty_grep.py "rational sets of regular languages"`: `0 lines across 0/117 files`.
- `tools/novelty_grep.py "1305.6074"`: `0 lines across 0/117 files`.
- `tools/isitsolved_watch.py query "rational sets of regular languages"`: `0` relevant hits (3 unrelated reports on power contamination / TRIP-Stern trees).
- Live `tools/arxiv_fetch.py abs 1305.6074 --no-cache`: latest version is `v1` (May 2013); live arXiv API query for `"rational sets of regular languages"` returns only `1305.6074v1`.
- Semantic Scholar:
  - `ARXIV:1305.6074` citations (`2/2` returned, `next=None`):
    1. Holzer, Schallhart, Tautschnig, Veith (2015), *Closure properties and complexity of rational sets of regular languages*, *TCS* **605**:62–79 (`doi:10.1016/j.tcs.2015.08.035`).
    2. 2015 PhD thesis (*Perspectives on White-Box Testing: Coverage, Concurrency, and Concolic Execution*).
  - `DOI:10.1016/j.tcs.2015.08.035` citations (`1/1` returned): Afonin (2018), *Decision Problems and Applications of Rational Sets of Regular Languages*, *Fundamenta Informaticae* (`doi:10.3233/FI-2018-1716`) — abstract covers equivalence undecidability for rational sets of finite languages and automaticity of finitely generated semigroups of factorial languages (not closure under intersection/difference/symmetric difference).
  - `DOI:10.3233/FI-2018-1716` citations (`0/0` returned).
- OpenCitations: `doi:10.1016/j.tcs.2015.08.035` returned `0` citations.
- CrossRef: `10.1016/j.tcs.2015.08.035` (`update-to=None`, `is-referenced-by-count=0`); `10.3233/FI-2018-1716` (`update-to=None`, `is-referenced-by-count=0`).
- Figshare API: `rational sets of regular languages` (`3` unrelated), `1305.6074` (`10` unrelated dataset IDs), `Holzer Schallhart Tautschnig` (`0`).
- Zenodo API: `"rational sets of regular languages"` (`0` hits).
- Web searches: `0` prior proofs found for non-closure of general RSRLs under intersection, difference, or symmetric difference.
- `hexagonmath.org/api/v1/works`: `total=0` for all 4 queries (`rational sets of regular languages`, `1305.6074`, `RSRL`, `Holzer`).
- **Disclosed gaps for Gate 2:**
  - `ARXIV:1305.6074` metadata call hit `HTTP 429` after the citations call succeeded (`2/2`).
  - `OpenAlex` daily IP cap `429` (resets `04:40Z`).
  - `DBLP` returned empty body.
  - Paywalled VoR PDFs (*TCS* **605**:62–79, `10.1016/j.tcs.2015.08.035`, and *Fundamenta Informaticae*, `10.3233/FI-2018-1716`) were **not** read byte-for-byte — Gate 2 watcher should verify whether the *TCS* 2015 journal version retained the three `?` entries in Table 1 / Theorem 1!
