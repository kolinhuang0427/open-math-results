# Disproof of `Idem(X) -> QIdem(X)` Being an Embedding (Shulman, LMCS 2016, Open Problem 10.2)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T04:22:27Z`
- **Outcome:** `disproved`
- **Age:** `10.29y`
- **Source:** Michael Shulman, *"Idempotents in intensional type theory"*, *Logical Methods in Computer Science* (LMCS) **12**(3:9):1–24, 2016 (§10, p. 23, `Open Problem 10.2`)
- **Owner:** `scout-2`
- **Updated:** `2026-12-27T18:53:30Z`
- **Identifiers:**
  - `doi:10.2168/LMCS-12(3:9)2016`
  - `lmcs:2027`
  - `arXiv:1507.03634v3`
  - `arXiv:1507.03634v2`
  - `ISSN 1860-5974`

> **Disclaimer:** All proofs and computational checks here are **not externally peer-reviewed and not formalized in Lean 4 / Coq / Agda**.
>
> **Verification note:** `verify.py` performs **finite pure-integer algebraic sanity checks only** (group cancellation, loop-space shifts on finite $K(\mathbb{Z}/m\mathbb{Z}, k)$, and fiber non-equality). It is **not** a synthetic HoTT proof-assistant formalization. The proof is the analytical argument in `COUNTEREXAMPLE.md`.

## VoR Verification & Metadata

- **Final typeset LMCS journal PDF (`arXiv:1507.03634v3`):** `https://export.arxiv.org/pdf/1507.03634v3` (`24` pp., `479,528` B, SHA-256 `23cd9377b1415b1e793c7819eae73c8b7f3f08da24514f25698c95e922b02a61`, `%PDF-1.5`; submitted `12 Sep 2016` via LMCS proxy; prints `Vol. 12(3:9)2016, pp. 1–24`, `www.lmcs-online.org`, `Submitted Jul. 23, 2015`, `Published Sep. 13, 2016`, `DOI:10.2168/LMCS-12(3:9)2016`, and **`CC BY-ND 2.0`** license notice on p. 24).
- **Episciences-hosted PDF (`lmcs:2027/pdf` == `arXiv:1507.03634v2`):** `https://lmcs.episciences.org/2027/pdf` (`24` pp., `302,446` B, SHA-256 `926ec3ec53994117b6819d74dca02c22ecce7fe20f71e03c6ea3ecb6d5cff0e2`, `%PDF-1.4`; byte-identical to `arXiv:1507.03634v2 [math.LO] 16 Aug 2016`; prints placeholder `DOI:10.2168/LMCS-???`, `© Michael Shulman`, and unversioned `Creative Commons`).
- **Landing page:** `https://lmcs.episciences.org/2027` (`Vol. 12, Issue 3`, `doi:10.2168/LMCS-12(3:9)2016`, `ISSN 1860-5974`).
- **Date anchors (as of `2026-12-27`):** `arXiv:1507.03634v1` `2015-07-13` (`11.46y`), landing `Submitted Jul. 24, 2015` (`11.43y`), `arXiv:1507.03634v2` `2016-08-16` (`10.36y`), final typeset `v3` `Published Sep. 13, 2016` (`10.29y`, `3,757` days), landing `Accepted Sep. 14, 2016` (`10.28y`), Episciences landing posting `2017-04-27` (`9.67y`).
- **Errata:** None listed on the journal landing page; no erratum or corrigendum located.
- **Citation & novelty audit:** `0` same-paper siblings across `targets/` and `RESULTS.md`; repository keyword grep (`KW_HITS`) returned `3` lines across `3/963` files, all referencing the same Dec 2026 snapshot of Zhenyu Sun's simplicial-set fibrant-replacement manuscript (distinct from `Open Problem 10.2`). `OpenCitations v2` lists `12` citing works for `10.2168/LMCS-12(3:9)2016`, with **`11/12` covered by full-text OA PDF scans** (`9` non-self 1st-hop unique PDFs, `455` pp., `8,087,234` B, `1,256,194` UTF-8 B, `1,176,222` chars: `2008.01422v4`, `2102.08812v5`, `LIPIcs FSCD 2021:8`, `2111.00482`/`LMCS 19(2:8)`, `2301.12405v8`, `2407.06956`, `2506.22196v2`, `2601.12536v2`, and `1806.08038` Isaev; all `11` unique PDFs incl. `v2` + `v3` total `503` pp., `8,869,208` B) — `0` resolutions of `Open Problem 10.2`. `HoTT/Coq-HoTT` (`theories/Idempotents.v` and `theories/Spaces/BAut/Bool/IncoherentIdempotent.v`) returned `0` hits for `Open Problem 10.2` (formalizing only the separate Theorem 7.x `BAut(BAut(Bool))` counterexample). `HAL`, `Figshare`, `lefttosolve.com`, `hexagonmath.org` (`6` sitemaps), `isitsolved` snapshot, and `23` web searches returned `0` resolutions. Unretrieved residuals: `10.1090/bull/1830` (Michael Shulman, *Bull. AMS* **61**(2):257–270, 2024 expository survey, gated), `agda-unimath` (partial search-summary coverage only), `Semantic Scholar` metadata, paginated `lefttosolve`/`DataCite`/`Zenodo` queries, and paywalled bibliographic indices.

## Source Definitions & Verbatim Open Problem

From §3–§9 (pp. 6–22; all cited theorem/lemma labels match both `v2` and `v3`): writing path composition in diagrammatic left-to-right order $p q$,
- $\mathsf{PIdem}(X) :\equiv \sum_{f : X \to X} \prod_{x : X} (f(f(x)) = f(x))$,
- $\mathsf{QIdem}(X) :\equiv \sum_{(f, I) : \mathsf{PIdem}(X)} \prod_{x : X} (\mathsf{ap}_f(I(x)) = I(f(x)))$,
- $\mathsf{Retr}(X) :\equiv \sum_{A : \mathsf{Type}} \sum_{r : X \to A} \sum_{s : A \to X} \prod_{a : A} (r(s(a)) = a)$ (p. 14; `Definition 3.2` p. 6 writes the same data as $(A, s, r, H)$),
- $\pi : \mathsf{Retr}(X) \to \mathsf{PIdem}(X)$ sends $(A, r, s, H)$ to $(s \circ r,\, \lambda x.\,\mathsf{ap}_s(H(r(x))))$ (`Lemma 3.3`), lifted to $\mathsf{uli} : \mathsf{Retr}(X) \to \mathsf{QIdem}(X)$ (`Lemma 3.6`),
- $\mathsf{split} : \mathsf{QIdem}(X) \to \mathsf{Retr}(X)$ (`Theorem 5.3`, assuming function extensionality) satisfies $\mathsf{split} \circ \mathsf{uli} = \mathrm{id}_{\mathsf{Retr}(X)}$ (`Theorem 6.2`, assuming univalence),
- $\mathsf{Idem}(X) :\equiv \sum_{a : \mathbb{N} \to \mathsf{QIdem}(X)} \prod_{n : \mathbb{N}} (\mathsf{uli}(\mathsf{split}(a_{n+1})) = a_n)$ (`Definition 9.1`) is the splitting of $\mathsf{uli} \circ \mathsf{split} : \mathsf{QIdem}(X) \to \mathsf{QIdem}(X)$, with section $s(a, \alpha) :\equiv a_0$.

From §10 (*Conclusions*), p. 23 (final typeset LMCS PDF `arXiv:1507.03634v3`, verbatim):

> "**Open Problem 10.2.** Is the section $\mathsf{Idem}(X) \to \mathsf{QIdem}(X)$ an embedding? Equivalently, by Theorem 3.10, does the type $\mathsf{uli}(\mathsf{split}(f, I, J)) = (f, I, J)$ admit a weakly constant endofunction for every quasi-idempotent $(f, I, J)$? I expect the answer is no, but an explicit counterexample would be nice to have."

*(The earlier `v2` / `lmcs:2027/pdf` wording replaces "admit a weakly constant endofunction" with "is ... collapsible", the identical property.)*

## Resolution Summary (`COUNTEREXAMPLE.md`)

- **Answer: NO** — explicit counterexample $X :\equiv K(\mathbb{Z}, 3)$ of Licata–Finster `[LF14]` (or $K(G, 3)$ for any nontrivial abelian group $G$, e.g., $\lVert S^3 \rVert_3$) in HoTT (intensional MLTT + function extensionality + univalence + propositional truncation + `K(Z, 3)` HIT; also holds semantically in the simplicial-set / $\infty$-groupoid model `[KLV12]`):
  1. **Lemma 1:** For every type $X$, $\Omega(\mathsf{PIdem}(X), p_0) \simeq \mathbf{1}$ at $p_0 = (\mathrm{id}_X, \lambda t.\,\mathrm{refl}_t)$ (since $h(t) = h(t)\,h(t) \iff \mathrm{refl}_t = h(t)$).
  2. **Lemma 2:** For every type $X$, $\Omega(\mathsf{Retr}(X), i) \simeq \mathbf{1}$ at $i = (X, \mathrm{id}_X, \mathrm{id}_X, \lambda x.\,\mathrm{refl}_x)$ (using $\mathsf{fib}_\pi(p_0) \simeq \mathsf{Split}(X, \mathrm{id}_X, \lambda x.\,\mathrm{refl}_x) \simeq \mathbf{1}$ by Shulman's `Lemma 7.2` + Lemma 1).
  3. **Lemma 3:** For every type $X$, $\Omega(\mathsf{QIdem}(X), q_0) \simeq \prod_{t : X} \Omega^3(X, t)$ at $q_0 = \mathsf{uli}(i)$ (by Lemma 1 + left-cancellation $(J_0(t) = J_0(t)) \simeq \Omega^3(X, t)$).
  4. **Lemma 4:** Since $X = K(\mathbb{Z}, 3)$ is $1$-connected (in fact $2$-connected) and $\Omega^3(X, t)$ is a family of sets, evaluation at $x_0 : X$ gives $\prod_{t : X} \Omega^3(X, t) \simeq \Omega^3(X, x_0) \simeq \mathbb{Z}$.
  5. **Conclusion:** $\Omega(\mathsf{Retr}(X), i) \simeq \mathbf{1}$ while $\Omega(\mathsf{QIdem}(X), q_0) \simeq \mathbb{Z}$ ($0 \neq 1$ by `[Uni13, §2.12]`), so $\mathsf{ap}_{\mathsf{uli}}$ is not an equivalence and $\mathsf{fib}_{\mathsf{uli}}(q_0)$ contains unequal elements $(i, \mathrm{refl}_{q_0}) \neq (i, \ell)$. By `Lemma 3.4` + `Theorem 6.2` + `[Uni13, Theorems 2.11.1 and 4.6.3]`, no splitting of $\mathsf{uli} \circ \mathsf{split}$ — in particular $s : \mathsf{Idem}(X) \to \mathsf{QIdem}(X)$ — has an embedding as its section; by `Theorem 3.10`, $\neg \prod_{q : \mathsf{QIdem}(X)} \mathsf{Collapsible}(\mathsf{uli}(\mathsf{split}(q)) = q)$. Thus the positive statement of `Open Problem 10.2` is unprovable in MLTT + funext (and in MLTT + funext + univalence + propositional truncation, assuming consistency of `[KLV12]` / HITs).
- **Scope and non-claims:** Uses univalence + propositional truncation + `K(Z, 3)` HIT (`[LF14]`, cited in Shulman `Remark 7.3`). Does **not** construct a HIT-free counterexample (e.g., $\mathsf{BAut}(\mathsf{BAut}(\mathsf{BAut}(\mathbf{2})))$), does not address `Open Problem 10.3` ($\Omega(\mathsf{Retr}(X), i) \simeq \mathbf{1} \simeq \Omega(\mathsf{PIdem}(X), p_0)$ on the identity component) or `Open Problems 10.1, 10.4, 10.5`, and is not formalized in Lean 4 / Coq / Agda.

## Finite Algebraic Sanity Verification (`verify.py`)

- **File:** `verify.py` (`169` lines, `6,273` B, SHA-256 `f2fd16a78151f83f06719e9c2537b0e96a20463e1fa9cd02ce52ea194f8bca38`).
- **Command:** `/usr/bin/time -p .venv/bin/python -B -W error -u targets/shulman-lmcs2016-idem-qidem-embed/verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS imports=['__future__', 'ast', 'itertools', 'pathlib'] binops=['Add', 'Mod', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=0 bad_names=0 bad_attrs=0 nodes=1659
GROUP_CANCEL_AND_RETR_OK groups=['Q8', 'S3', 'Z2', 'Z3', 'Z4', 'Z5', 'Z6', 'Z7', 'Z8']
K_ZM_K_SHIFT_VERIFIED m=2..12 (k=1:1, k=2:1, k=3:m_nonprop)
NO_EQUIV_1_TO_2_VERIFIED ALL_CHECKS_PASSED
real 0.02
user 0.01
sys 0.00
```
