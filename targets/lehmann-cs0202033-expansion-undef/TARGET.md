---
source: "arXiv:cs/0202033v1 (Unpublished, dated Aug 6, 1999; submitted 20 Feb 2002)"
status: reported
reported_utc: 2026-12-29T07:40:08Z
owner: scout-1
updated: 2026-12-23T06:18:30Z
identifiers: ["arXiv:cs/0202033v1", "doi:10.48550/arXiv.cs/0202033"]
---

# Lehmann (1999/2002): Soundness of Property (E) Without Definability of Unions

## Primary Source & Verbatim Statement

- **Author:** Daniel Lehmann (Hebrew University, Jerusalem)
- **Title:** *The logical meaning of Expansion*
- **Preprint:** `arXiv:cs/0202033v1` (manuscript dated August 6, 1999; submitted 20 Feb 2002; Comments: "9 pages. Unpublished"; **27.4 years old**; `main.tex`).
- **Companion source referenced:** Daniel Lehmann, *Nonmonotonic logics and semantics*, Technical Report TR-98-6 (May 1998), `arXiv:cs/0202018` (*J. Logic Comput.* 11(2):229–256, 2001).
- **Location:** `main.tex:L176–192` (open question at `L183–184`), `main.tex:L453–465` (Theorem `the:sound`).

Verbatim excerpt (`main.tex:L179–189`):

> ```latex
> we shall assume that the union of two definable sets is definable.
> The fact that such an assumption is needed indicates that
> Expansion is not a property that is as natural as the other 
> properties considered.
> The question of whether the result holds without
> this assumption is open.
>
> The property we propose to consider is:
> \[
> {\bf (E)} \ \ \ \ \ \cC(\bigcap_{F \supseteq A {\rm \ or \ } F \supseteq B} \cC(F)) \:\subseteq \: \cC(\cC(A) , \cC(B)).
> \]
> ```

Verbatim statement of Theorem `the:sound` (`main.tex:L453–465`):

> ```latex
> \begin{theorem}
> \label{the:sound}
> If \cM is a set of models and 
> \mbox{$\models \: \subseteq \cM \times \cL$} is such that the
> union of any two definable sets of models is definable, and if
> \mbox{$f : \cM \longrightarrow \cM$} is definability-preserving and
> satisfies Contraction, Coherence, Local Monotonicity, 
> Expansion and \mbox{$f(X) \subseteq f(\widehat{\overline{X}})$}, 
> then the operation defined by:
> \mbox{$\cC(A) = \overline{f(\widehat{A}})$} satisfies 
> Inclusion, Idempotence, Cautious Monotonicity, 
> Conditional Monotonicity, Threshold Monotonicity and property (E).
> \end{theorem}
> ```

*(Note: `f : \cM \longrightarrow \cM` at `L458` is a benign typo for `f : 2^{\cM} \longrightarrow 2^{\cM}`, matching `cs/0202018:L604`, `main.tex:L260`, and `main.tex:L460`. The choice-function axioms from `cs/0202018` are: Contraction `f(X) ⊆ X` [`L645`], Coherence `X ⊆ Y ⇒ X ∩ f(Y) ⊆ f(X)` [`L661`], Local Monotonicity `f(X) ⊆ Y ⊆ X ⇒ f(Y) ⊆ f(X)` [`L692–693`], Expansion `f(X) ∩ f(Y) ⊆ f(X ∪ Y)` [`cs/0202033:L140`], and non-emptiness is explicitly not required [`cs/0202018:L714–719`].)*

## Settlement

**YES — Theorem `the:sound` holds completely WITHOUT assuming that the union of two definable sets of models is definable** (and with no finiteness, compactness, non-emptiness, or Choice Axiom assumption). Combined with Theorem `the:completeness` (`L299–310`), this yields a full equivalence without union-definability.

- **Direct proof (bypassing `Lemma le:dist`):** Define $G := \{m \in \cM \mid m \in f(\{m\})\}$ and $X := (\widehat{A} \cup \widehat{B}) \cap G$. Contraction + Coherence + (`eq:incfhatbar`) give $\overline{X} = K := \bigcap_{F \supseteq A \text{ or } F \supseteq B} \cC(F)$ and $f(\widehat{A} \cup \widehat{B}) \subseteq f(X)$. Chaining Contraction, Expansion, Coherence, and (`eq:incfhatbar`) gives $f(\mathrm{Mod}(\cC(A) \cup \cC(B))) \subseteq f(\widehat{A}) \cap f(\widehat{B}) \subseteq f(\widehat{A} \cup \widehat{B}) \subseteq f(X) \subseteq f(\widehat{\overline{X}}) = f(\widehat{K})$, and applying $\overline{(\cdot)}$ yields $\cC(K) \subseteq \cC(\cC(A), \cC(B))$.
- **Companion Proposition 1:** Lehmann's intermediate lemma `le:dist` (`main.tex:L372–376`) genuinely **fails** without union-definability (5-model, 4-formula counterexample `Ex1`), while `(E)` still holds for all 256 pairs `(A, B)`.
- **Companion Proposition 2:** The hypothesis `f(X) ⊆ f(\widehat{\overline{X}})` (`eq:incfhatbar`, `L460`) **cannot** be dropped when union-definability is omitted (4-model, 3-formula strict partial order `Ex2`).

See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## Gate 1 Novelty Check Receipt (`2026-12-23T06:16Z–06:18Z`)

- `tools/novelty_grep.py` (`0202033`, `logical meaning of Expansion`, `Lehmann`, `union of two definable`): `0/464` files.
- `tools/isitsolved_watch.py query --no-fail` (`0202033`, `logical meaning of Expansion`): `0` hits.
- Semantic Scholar `ARXIV:cs/0202033/citations`: HTTP `200`, `0` citations (`next=None`).
- CrossRef bibliographic query (`Daniel Lehmann The logical meaning of Expansion`): HTTP `200`, unpublished manuscript (no published venue DOI returned).
- DataCite (`logical meaning of Expansion Lehmann`): HTTP `200`, `2` unrelated Yang–Mills Zenodo records (`0` relevant).
- Zenodo (`"0202033" OR "logical meaning of Expansion"`): HTTP `200`, `0` hits.
- HAL `api.archives-ouvertes.fr` (`"logical meaning of Expansion"`): HTTP `200`, `0` hits.
- Palomar CC0 API (`rev=3950`, `Expansion Lehmann`): HTTP `200`, `0` hits.
- GitHub repo search (`0202033 Lehmann Expansion`): HTTP `200`, `0` hits.
- `search_web` (3 queries): `0` hits resolving whether Theorem `the:sound` / property `(E)` holds without union-definability.
- **Honest residuals:** OpenAlex daily free-tier budget returned `HTTP 429` earlier in session (`~06:08Z`); Semantic Scholar title-search endpoint returned `HTTP 429` (direct `ARXIV:cs/0202033/citations` returned `200`, `0` citers); HexagonMath URL returned HTML rather than JSON API.
