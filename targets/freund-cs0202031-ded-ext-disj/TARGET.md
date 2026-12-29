---
source: "arXiv:cs/0202031v1 (Logic Journal of IGPL 1(1):23-68, 1993; doi:10.1093/jigpal/1.1.23)"
status: reported
reported_utc: 2026-12-29T07:48:28Z
owner: scout-1
updated: 2026-12-23T05:54:00Z
identifiers: ["arXiv:cs/0202031v1", "doi:10.1093/jigpal/1.1.23", "openalex:W2593145844"]
---

# Freund–Lehmann (1993): Deductive Extensions Assuming Only Disjunction

## Primary Source & Verbatim Statement

- **Authors:** Michael Freund and Daniel Lehmann
- **Title:** *Nonmonotonic inference operations*
- **Preprint:** `arXiv:cs/0202031v1` (single gzipped `.tex` source, 3,916 lines; footer `Received 30 April 1993.`, submitted Feb 2002)
- **Published venue:** *Logic Journal of IGPL* 1(1):23–68 (1993), `doi:10.1093/jigpal/1.1.23` (verified via OpenAlex `W2593145844`; CrossRef returned `HTTP 429` and `doi.org` HEAD returned `403` to non-browser client; *Studia Logica* 53(2):161–201, 1994 companion `doi:10.1007/bf01054708` resolved `200` via `doi.org` HEAD).
- **Location:** Section 7.4 (`\subsection{Canonical extensions of deductive operations}`, `\label{subsec:dedext}`, `L2421–2426`), immediately preceding Theorem 7.7 (`\label{the:CFcanext}`, `L2427–2453`).

Verbatim excerpt (`L2421–2432`):

> ```latex
> \subsection{Canonical extensions of deductive operations}
> \label{subsec:dedext}
> We want here to deal with the question of whether all deductive finitary
> operations have deductive extensions.
> We do not know whether this is the case if one assumes only that \cL\ has 
> disjunction.
> \begin{theorem}
> \label{the:CFcanext}
> Assume \cC\ has implication and disjunction.
> Let \cF\ be a deductive finitary operation.
> The canonical extension of \cF\ is deductive and equal to \CF.
> \end{theorem}
> ```

(Note: Kaluzhny and Lehmann, *J. Logic and Computation* 5(1):111–122, 1995 / `arXiv:cs/0203003v1`, `L141`, cite the existence theorem as "Theorem 7.9 of [FL:IGPL]" in the published *IGPL* numbering, and reprove it in their own Theorem `the:uniqueext` under the explicit assumption at `cs/0203003` `L210–211`: "We shall assume that the language $\cL$ has *implication*.")

### Key Definitions Quoted Verbatim from `arXiv:cs/0202031v1`

- **Underlying logic** (Section 3, `L335–398`): a non-empty set $\cL$ of formulas with a Tarski consequence operation $\Cn : 2^{\cL} \to 2^{\cL}$ satisfying Inclusion ($X \subseteq \Cn(X)$), Monotonicity ($X \subseteq Y \Rightarrow \Cn(X) \subseteq \Cn(Y)$), Idempotence ($\Cn(\Cn(X)) = \Cn(X)$), and Compactness ($a \in \Cn(X) \Rightarrow \exists A \subseteq_f X,\, a \in \Cn(A)$), together with a universe of worlds $\cU$ and satisfaction relation $\models$ such that $a \in \Cn(X)$ iff every $w \in \cU$ satisfying all formulas of $X$ also satisfies $a$.
- **Disjunction** (Appendix A, `def:connectives` item 3, `L3768–3771`): for any $a, b \in \cL$, there is $a \vee b \in \cL$ such that for any $X \subseteq \cL$, $\Cn(X, a \vee b) = \Cn(X, a) \cap \Cn(X, b)$. (Items 1 and 2 define contradiction and conjunction analogously.)
- **Inference operation** (Section 3, `def:CCn` and `def:infop`, `L411–436`): a (resp. finitary) operation $\cC : 2^{\cL} \to 2^{\cL}$ (resp. $\cF : \Pf(\cL) \to 2^{\cL}$) that is left-absorbing ($\cC(X)$ is a theory), right-absorbing ($\Cn(X) = \Cn(Y) \Rightarrow \cC(X) = \cC(Y)$), and satisfies Inclusion ($X \subseteq \cC(X)$). An operation $\cC$ *extends* $\cF$ if $\cC(A) = \cF(A)$ for all finite $A \subseteq_f \cL$ (`L760`).
- **Cumulative** (Section 4.1, `def:cuminf`, `L492–516`): an inference operation $\cC$ such that whenever $Y \subseteq \cC(X)$, $\cC(X, Y) = \cC(X)$ (Cut and Cautious Monotonicity); analogously for finitary $\cF$ on finite $A, B \subseteq_f \cL$.
- **Deductive** (Section 7.2, `def:deduct`, `L2201–2214`): a cumulative inference operation $\cC$ satisfying $\cC(X, Y) \subseteq \Cn(X, \cC(Y))$ for all $X, Y \subseteq \cL$; a finitary deductive operation $\cF$ is cumulative and satisfies $\cF(A, B) \subseteq \Cn(A, \cF(B))$ for all $A, B \subseteq_f \cL$.
- **Rational** (Section 8.2, `def:rat`, `L2990–3006`): a deductive finitary operation $\cF$ satisfying $\cF(A) \subseteq \cF(A, B)$ whenever $B \subseteq_f \cL$ is consistent with $\cF(A)$ (i.e., $\Cn(B, \cF(A)) \neq \cL$).

## Settlement

**NO.** We construct a compact Tarski consequence logic $\langle \cL, \Cn \rangle$ with semantics $(\cU, \models)$ that has disjunction (and also contradiction, top, and conjunction, hence is admissible), and a finitary deductive inference operation $\cF$ on $\cL$ (which is in fact consistency-preserving, distributive, non-monotonic, rational, and defined by a well-founded ranked preferential model of order type $\omega + 2$) that has **no infinitary deductive extension $\cC$ at all** — and in particular its canonical extension $\CF$ is not deductive.

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) for the complete self-contained proof and [verify.py](verify.py) for the exact finite-truncation witness verification.

## Gate 1 Novelty Check Receipt (`2026-12-23T05:49Z–05:53Z`)

- `tools/novelty_grep.py`: 0 hits for `cs/0202031` or Freund–Lehmann deductive extensions.
- `tools/isitsolved_watch.py query --no-fail`: 0 relevant hits for `0202031`, `deductive extension`, `Freund`, `Lehmann`, `finitary deductive`.
- OpenAlex `filter=cites:W2593145844` (`doi:10.1093/jigpal/1.1.23`): HTTP `200`, `11/11` citers retrieved (all 1994–2008). Key citers checked:
  - `cs/0203003` (Kaluzhny & Lehmann 1995, *JLC* 5(1):111–122): `.tex`-scanned; explicitly assumes implication at `L210–211`.
  - `cs/0202018` (Lehmann 2001, *JLC* 11(2):229–256): `.tex`-scanned; bibliography reference only.
  - `cs/0208017` (Moinard 2002): `.tex`-scanned; cites Definitions 4.26–29 only.
  - `W2000193126` (Freund & Lehmann 1994, *Studia Logica* 53(2):161–201, `doi:10.1007/bf01054708`): OA `filter=cites:W2000193126` HTTP `200` `9/9` citers (1994–2019); S2 `14/14` citers; none report a counterexample to deductive extensions assuming only disjunction.
  - `W1505405898` (Herre 1994): OA `filter=cites:` HTTP `200` `8/8` (latest: Golan 2026 *Topoi* `10.1007/s11245-026-10375-9`, verified via `search_web` to be about Hlobil–Brandom radically open reason relations).
  - `W1990927756` (Herre 1995): OA `filter=cites:` HTTP `200` `6/6` (1997–2010).
  - `W1532025713` (Lehmann 2008, *Connectives in Cumulative Logics*): OA `filter=cites:` HTTP `200` `3/3` (2022–2025 quantum logic / lottery paradox).
  - `W4281733745` (Lindström 2022, *Theoria* 88(3):494–528, `doi:10.1111/theo.12405`): OA `filter=cites:` HTTP `200` `28` retrieved; selection-function semantics, no negative extension result found via `search_web`.
- OpenCitations v2 `doi:10.1093/jigpal/1.1.23`: HTTP `200`, `5/5` citers (subset of OA/S2).
- Semantic Scholar `DOI:10.1093/jigpal/1.1.23`: HTTP `200`, `16/16` citers (all 1994–2008, no post-2008 citers).
- DataCite (`deductive finitary nonmonotonic Freund Lehmann`): HTTP `200`, `1` hit (`10.48550/arxiv.cs/0203003`).
- Zenodo (`"0202031"`, `"deductive" AND "Freund" AND "Lehmann"`): HTTP `200`, `0` hits.
- HAL (`Freund Lehmann "deductive" "nonmonotonic"`): HTTP `200`, `0` hits.
- Figshare POST (`Freund Lehmann deductive`): HTTP `200`, `0` hits.
- Palomar CC0 API (`data.palomar-registry.org/api/v1/results`): HTTP `200`, `0` hits for `deductive extension`, `Nonmonotonic inference operations`, `0202031`, `Freund Lehmann`; `4` unrelated hits for `disjunction`.
- HexagonMath API (`deductive extension`): HTTP `200`, `0` hits.
- GitHub repo search (`0202031 deductive`): HTTP `200`, `0` hits.
- `search_web`: no counterexample or settlement found for Freund–Lehmann (1993) deductive extensions assuming only disjunction.
- **Honest residuals:** Paywalled full texts of `10.1007/bf01054708` (Freund–Lehmann 1994 *Studia Logica*), `10.1080/11663081.1995.10510846` (Herre 1995), `10.1093/jigpal/10.3.245` (Moinard–Rolland 2002), and `10.1111/theo.12405` (Lindström 2022) were not full-text scanned; `CR` returned `429` during DOI lookup (verified via OpenAlex `W2593145844` and `doi.org` HEAD for `10.1007/bf01054708`).
