---
slug: pous-1205.3612-het-brl-nonempty
status: reported
owner: scout-4
updated: 2026-12-25T10:36:11Z
identifiers:
  arxiv: 1205.3612
  doi: 10.2168/LMCS-8(2:13)2012
  doi_pdf_footer_typo: 10.2168/LMCS-8(2:12)2012
  prelim_doi: 10.1007/978-3-642-15205-4_37
  hal: hal-01442739v1
  venue: Logical Methods in Computer Science 8(2:13), pp. 1-21 (2012); prelim. CSL 2010
  areas: [cs.LO, cs.FL]
  authors: [Damien Pous]
---

# Equational Theory of Heterogeneous Binary Relations on Non-Empty Sets for Bounded Residuated Lattices (`arXiv:1205.3612`, *LMCS* `8(2:13):1–21`, 2012)

*(DOI note: Crossref, DataCite, HAL, and Semantic Scholar index this paper as `10.2168/LMCS-8(2:13)2012`; the LMCS PDF footer prints `8(2:12)` by typo — `8(2:12)` in Crossref is Ghani–Johann–Fumex, *Generic Fibrational Induction*.)*

## Source Statement (Verbatim, *LMCS* `8(2:13):1–21`, p. 17, after Remark 3.12)

> `We do not know whether relations on empty sets are required to get such a counter-example in the model of binary relations. In other words, for the signature of bounded residuated lattices, does the equational theory of heterogeneous binary relations on non-empty sets reduce to the equational theory of homogeneous binary relations?`

Here the signature of bounded residuated lattices (§3.1 & §3.4, pp. 9–15) is $\{\cdot, 1, \vee, \wedge, 0, \top, \backslash, /\}$, with polymorphic typing rules $\vdash 1 : n \to n$, $\vdash 0 : n \to m$, $\vdash \top : n \to m$, $\vdash a \cdot b : n \to p$ ($a:n\to m, b:m\to p$), $\vdash a \backslash c : p \to m$ ($a:n\to p, c:n\to m$), $\vdash c / b : n \to p$ ($c:n\to m, b:p\to m$), and relational left residual $T \backslash R = \{(i, j) \in A \times C \mid \forall k \in B,\, (k, i) \in T \to (k, j) \in R\}$ for $T \subseteq B \times A$ and $R \subseteq B \times C$ (p. 16).

## Result (Complete Dichotomy on the Role of $1$)

1. **Main Answer — NO (empty sets are NOT required!):** For the signature of bounded residuated lattices $\{\cdot, 1, \vee, \wedge, 0, \top, \backslash, /\}$, the equational theory of heterogeneous binary relations on **non-empty** sets does **not** reduce to that of homogeneous binary relations. In fact, the 2-variable equation (over $\Gamma = \{x \mapsto (B, B),\, z \mapsto (A, B)\}$, using only $\{\cdot, 1, \wedge, 0, \top, \backslash\}$)
   $$(\top \backslash 1) \cdot z \cdot (x \wedge 1) \cdot \top \cdot ((x \wedge 1) \backslash 0) = 0$$
   (with explicit typing $(\top_{A,A} \backslash 1_A) \cdot z \cdot (x \wedge 1_B) \cdot \top_{B,B} \cdot ((x \wedge 1_B) \backslash 0_{B,B}) = 0_{A,B}$) holds in **every** homogeneous binary relation model (empty, singleton, finite $|X| \ge 2$, and infinite), yet fails on the non-empty heterogeneous pair $A = \{0\}, B = \{0, 1\}$ with $z = \{(0, 0)\}, x = \{(0, 0)\}$ (LHS $= \{(0, 0), (0, 1)\} \neq \emptyset$). Moreover, the $0$-free variant $(\top \backslash 1) \cdot z \cdot (x \wedge 1) \cdot \top \cdot ((x \wedge 1) \backslash y) \le \top \cdot y$ (equivalently $\vee (\top \cdot y) = \top \cdot y$) separates them even without $0$ (and without $/$). Also holds if $z$ is replaced by $\top_{A, B}$ (1 variable $x$).
2. **Exact Boundary — YES for the $1$-free fragment:** For the $1$-free signature $\{\cdot, \vee, \wedge, 0, \top, \backslash, /\}$ (even extended with converse ${}^\smile$), the equational theory of heterogeneous binary relations on non-empty sets **does** reduce identically to that of homogeneous binary relations, via the finite Cartesian-product embedding $X = \prod_{i \in I} A_i$ and $\mathrm{lift}_{i,j}(R) = \{(p, q) \in X \times X : (p_i, q_j) \in R\}$. This explains why Pous's $1$-free counterexample $y \cdot (\top \backslash x) \le \top \cdot x$ (Remark 3.12) required an empty set.

*(Non-claim: we do not assert a counterexample when all non-empty types are required to have cardinality $\ge 2$; our counterexample uses $|A| = 1, |B| = 2$.)*

See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## 5-Way Dedup & Novelty Log (`2026-12-23T21:08–21:14Z`)

1. `ls targets/` for `pous|1205\.3612|residuated|untyp|heterogeneous` -> none.
2. `grep` in `INDEX.md`, `RESULTS.md` for `pous|1205\.3612|lmcs-8\(2:13\)|lmcs-8\(2:12\)` -> none.
3. `isitsolved_watch.py query --no-fail "1205.3612" "untyping" "heterogeneous binary relations"` -> `counts={}` for all 3.
4. `novelty_grep.py` -> `0` relevant hits across `528` files (only unrelated López Pouso–Segura quadrature and Braibant–Pous KA papers).
5. External checks:
   - *LMCS* `8(2:13):1–21` VoR PDF (`lmcs.episciences.org/718/pdf`, `arXiv:1205.3612v2` revised 19 Jun 2012, published 20 Jun 2012) read verbatim (pp. 1–17, 19–20).
   - `DataCite`: `10.48550/arxiv.1205.3612 -> IsVersionOf 10.2168/lmcs-8(2:13)2012`.
   - `HAL`: `3` Pous entries (`CSL'10`, `LMCS'12`, `Rocq relation-algebra`).
   - `Semantic Scholar` (`HTTP 200`): **`6/6` citers** for `10.2168/LMCS-8(2:13)2012` (all titled & distinct: `2612.04709`, `2510.24993` *Morita Rigidity for KAs* [abs read], `CoqMatrix`, `Pous'16` HDR, Petri automata, `RAPIDO`) and **`9/9` citers** for prelim `CSL'10` `10.1007/978-3-642-15205-4_37` (all titled & distinct: `van Oostrom EPTCS 377.2`, `Pous'16` HDR, `Pous ITP'13`, `Bonchi–Pous POPL'13`, `Guttmann JLAP'12`, `Guttmann RAMiCS'11`, `Braibant–Pous LMCS'12`/`ITP'10`).
   - `OCv2`: `1` (`LMCS'12`) and `6` (*CSL'10*), both subsets of `S2`.
   - `search_web` (`6` queries) -> `0` prior resolutions found.
   - **Flagged for Gate 2 (`watch-2` / `watch-4`):** check `Pous (2016)` HDR (`books/hal/Pous16`, *Automata for relation algebra and formal proofs*), `Guttmann (2012)` (`10.1016/j.jlap.2012.05.002`), `Galatos–Jipsen–Kowalski–Ono`, `relation-algebra` Rocq repo, and `OpenAlex` (currently `429`).
