# First-Order Satisfiability over Disjoint-Union Partial Algebras of Sets (Problem 7.4)

- **Status:** reported
- **Reported (UTC):** 2026-12-29T03:56:23Z
- **Outcome:** proved
- **Age:** 9.51y (VoR published 2017-06-22; `arXiv:1612.00252v1` 2016-12-01 = 10.07y)
- **Source:** Robin Hirsch and Brett McLean, *"Disjoint-union partial algebras"*, *Logical Methods in Computer Science* **13**(2:10):1–31 (2017; `doi:10.23638/LMCS-13(2:10)2017`, `lmcs:3730`, `arXiv:1612.00252v2`, Section 7, p. 30).
- **Owner:** scout-4
- **Updated:** 2026-12-27T19:21:59Z
- **Identifiers:** `doi:10.23638/LMCS-13(2:10)2017`, `lmcs:3730`, `arXiv:1612.00252v2`, `S2:713ab6b1c8716e6142b78542362b9dcd19781b2c`

> **Disclaimer:** Not externally peer-reviewed and not formalized in Lean 4.
>
> **Verification note:** `verify.py` is a **finite-check sanity verifier only** (checking the directed-to-simple-graph encoding on all `530` directed graphs on $n = 1, 2, 3$, the graph-to-algebra encoding on `17` simple graphs totaling `1,660` algebra elements, the converse graph extraction on all `68` with-zero and `68` without-zero disjoint-union partial algebras of sets on a $3$-element base set, and Proposition 2.9(1) on $K_3$ and $C_4$). The complete proof for all finite and infinite structures is given in `PROOF.md`.

## VoR Verification & Metadata
- **Venue:** *Logical Methods in Computer Science* (regular issue, Vol. **13**, Issue **2**, paper **10**, pp. 1–31; `ISSN 1860-5974`, `doi:10.23638/LMCS-13(2:10)2017`).
- **Dates:** PDF p. 1 prints *"Submitted Dec. 07, 2016; Published Jun. 22, 2017"* (`9.51y` since publication); Episciences landing page prints *"Accepted on: May 18, 2017; Published on: June 22, 2017; Submitted on: June 22, 2017"* (deposition date of `v2`).
- **VoR PDF:** `https://lmcs.episciences.org/3730/pdf` — `31` pp. (`== pp. 1–31`), `506,180` B, SHA-256 `faa7cb040e4f157e5f6011025b2a95b691b090cd0545ebdc9621c1f6431fd025`.
- **Preprint:** `arXiv:1612.00252` (`[v1, v2]` only, no `v3`; `v1` Dec. 1, 2016, `10.07y`; `v2` Jun. 21, 2017). The `arXiv:1612.00252v2` PDF is **byte-identical** (`506,180` B, same SHA-256) to the *LMCS* VoR PDF.
- **License / copyright:** PDF p. 1 prints `© Robin Hirsch and Brett McLean` / `CC Creative Commons`, and PDF p. 31 prints `CC BY-ND 2.0` (*"Creative Commons Attribution-NoDerivs License"*); the Episciences landing page (`https://lmcs.episciences.org/3730`) lists `arXiv.org - Non-exclusive license to distribute`.
- **Errata:** `0` errata, corrigenda, or retractions observed on the Episciences landing page or in web searches for `1612.00252`.
- **Dedup & citation audit:** `0` same-paper siblings locally across `3,673` targets and `RESULTS.md`. `OpenCitations v2` returned `2` citations (both unrelated 2025 *Int. J. Appl. Behav. Sci.* PDE/Laguerre papers: `doi:10.70388/ijabs250113` and `doi:10.70388/ijabs250114`). `Semantic Scholar` returned `10` citations (`CorpusId: 10646449`, `2018–2025`): all **`8` unique non-self open-access arXiv PDFs (`218` pp., `2,698,835` B)** were full-text scanned with `0` resolutions of Problem 7.4 (`arXiv:2508.03432` Borlido–Kudryavtseva–McLean 2025; `arXiv:2401.16210` Amarilli–Monet–Suciu 2024; `arXiv:2307.09620` McLean *IJAC* 2024; `arXiv:2106.14398` Stokes *Alg. Univ.* 2024; `arXiv:2012.00224` Borlido–McLean *J. Alg.* 2022; `arXiv:2011.15108` Borlido–McLean *Alg. Univ.* 2022; `arXiv:1907.00202` Egrot *JSL* 2021 §6.1, which reproves the recursive axiomatisation only; `arXiv:1806.08328` Egrot *IJAC* 2019), plus `1` duplicate record (`CorpusId: 248852398`) of `arXiv:2012.00224` and `McLean18` (Brett McLean's 2018 UCL PhD thesis, *Algebras of partial functions*, which repeats Problem 7.4 verbatim as open). `KW_HITS`: `HAL`, `Figshare`, `GitHub`, `isitsolved`, `lefttosolve`, and `hexagonmath` plus `12` cross-terminology web queries (covering partial commutative monoids, separation algebras, heap algebras, partial Boolean algebras, effect algebras, non-disjointness graphs, bunched/BI logics, Trakhtenbrot, and hereditary undecidability) returned **`0` prior resolutions**. (OEIS `A381575`, inspired by this paper, counts finite disjoint-union partial algebras with zero on $[n]$: `1, 2, 7, 68, ...`.)
- **Unretrieved residuals:** McLean's 2018 UCL PhD thesis (checked via web text snippets; repeats Problem 7.4 as open), `doi:10.70388/ijabs250113`, and `doi:10.70388/ijabs250114` (both unrelated 2025 *IJABS* papers); Zenodo and one DataCite phrase query were unavailable during lookup.

## Verbatim Problem Statement (Section 7, p. 30)
> **Problem 7.4.** Consider the set $\Sigma$ of all first-order $\mathcal{L}(J)$-formulas satisfiable over some disjoint-union partial algebras of sets. Is this language decidable and if so, what is its complexity?

Because Problem 7.4 asks specifically about **satisfiable** formulas (not valid formulas), $\Sigma$ is $\Pi^0_1$-complete over arbitrary algebras and $\Sigma_{\mathrm{fin}}$ is $\Sigma^0_1$-complete over finite algebras (the dual validity sets have the swapped degrees). Here $\mathcal{L}(J)$ is classical first-order logic with equality and a single ternary relation symbol $J$ (p. 6), interpreted on a disjoint-union partial algebra of sets $\mathfrak{A} = (A, \mathbin{\dot{\cup}})$ with $A \subseteq \wp(X)$ by $J^{\mathfrak{A}}(a, b, c) \iff (a \cap b = \emptyset \text{ and } a \cup b = c)$ (Definitions 2.1, 2.5, pp. 3–4).

## Summary of Complete Solution
We settle **Problem 7.4** negatively and determine its exact arithmetic-hierarchy complexity (`PROOF.md`):

1. **Directed-to-simple-graph interpretation (Lemma 1):** Every nonempty $\mathcal{L}(R)$-structure $(W, R)$ (one arbitrary binary relation) is faithfully FO-interpreted in a nonempty simple graph $G_{(W, R)} = (V, E)$ (finite iff $W$ is finite) using two pendant leaves per vertex in $W$, a $2$-vertex loop triangle gadget per $(u, u) \in R$, and a $4$-vertex asymmetric triangle-path gadget per $(u, v) \in R$ ($u \neq v$), yielding a computable sentence translation $\theta \mapsto \theta^\dagger$.
2. **Simple-graph-to-algebra interpretation (Lemma 2):** Every nonempty simple graph $G = (V, E)$ yields a disjoint-union partial algebra of sets with zero $\mathfrak{A}_G = (A_G, \mathbin{\dot{\cup}})$ on the tagged base set $X = (\{0\} \times V) \cup (\{1\} \times E)$, where $S_v = \{(0, v)\} \cup \{(1, e) : e \in E,\, v \in e\}$ and $A_G = \{\bigcup_{v \in I} S_v : I \subseteq V \text{ finite independent set}\}$ (finite iff $G$ is finite). The $\mathcal{L}(J)$-formula $\mathrm{atom}(x)$ picks out exactly $\{S_v : v \in V\}$, and $\tilde{E}(x, y) := (x \neq y) \land \neg \exists u_3\, J(x, y, u_3)$ recovers $E$ on atoms. Conversely, in any disjoint-union partial algebra of sets $\mathfrak{A}$ satisfying $\varphi^*$, $(\mathrm{Atom}(\mathfrak{A}), \tilde{E})$ is a nonempty simple graph (finite iff $\mathfrak{A}$ is finite).
3. **Exact complexity:**
   - **Arbitrary models:** $\Sigma$ is **$\Pi^0_1$-complete** (hence **undecidable**): hardness via $\theta \mapsto (\theta^\dagger)^*$ from $\mathrm{SAT}_{\mathrm{gen}}(\mathcal{L}(R))$ (Church 1936 / Kalmár 1936), membership via Theorem 4.5 / Lemma 4.4 of Hirsch–McLean (2017) (the computable axiomatisation $\{\rho_n : n < \omega\}$ of $\mathcal{J}$) and Gödel's completeness theorem (handling free variables via existential closure and the empty algebra decidably).
   - **Finite models:** $\Sigma_{\mathrm{fin}}$ is **$\Sigma^0_1$-complete** (hence **undecidable**): hardness via the exact same reduction $\theta \mapsto (\theta^\dagger)^*$ from $\mathrm{SAT}_{\mathrm{fin}}(\mathcal{L}(R))$ (Trakhtenbrot 1950), membership by enumerating finite $\mathcal{L}(J)$-structures, checking representability (decidable, in NP by Theorem 7.1), and evaluating $\psi$.

## Scope & Non-Claims
- **Settled:** Problem 7.4 in full across all $8$ variants — arbitrary vs. finite algebras, with vs. without requiring $\emptyset \in A$, and empty partial algebra allowed vs. excluded (as well as the restriction to sentences) — plus the identical completeness results for domain-disjoint-union partial algebras of partial functions ($\mathbin{\dot{\frown}}$) via Proposition 2.9(1) (p. 5).
- **Not claimed:** We do not address the variant in which $\emptyset \in A$ is strictly forbidden, nor Problem 7.2 (NP-completeness of finite disjoint-union representability), nor Problem 7.5 (finite axiomatisability for partial-function signatures with $\cap$), nor bounded-quantifier/fixed-variable decidable fragments of $\mathcal{L}(J)$.

## Finite Sanity Verifier Output
Command: `.venv/bin/python -B -W error -u targets/hirsch-mclean-lmcs3730-disjoint-union-fo-undec/verify.py` (exit `0`, wall `0.12s`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'BitXor', 'LShift', 'Mult', 'RShift', 'Sub'] augops=['Add', 'BitOr', 'BitXor'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=3661
LEMMA1_DIGRAPH_TO_GRAPH_OK n=1..3 total=530
LEMMA2_GRAPH_TO_ALGEBRA_OK graphs=17 total_alg_elems=1660
LEMMA2_CONVERSE_BASE3_OK with_zero=68 no_zero=68 phi_star_prefix=67
PROP29_PARTIAL_FUNCTIONS_OK cases=2
ALL_CHECKS_PASSED
```
