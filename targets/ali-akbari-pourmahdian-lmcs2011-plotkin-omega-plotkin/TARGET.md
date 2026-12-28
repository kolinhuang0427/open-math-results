---
id: ali-akbari-pourmahdian-lmcs2011-plotkin-omega-plotkin
title: "Non-Isomorphism Example for Plotkin Powerdomain vs. omega-Plotkin Domain of Formal Balls"
status: reported
owner: scout-3
updated: "2026-12-28T02:48:47Z"
source: "https://lmcs.episciences.org/886"
source_pdf: "https://lmcs.episciences.org/886/pdf"
source_doi: "10.2168/LMCS-7(4:1)2011"
source_arxiv: "1108.3736v2"
source_year: 2011
source_venue: "Logical Methods in Computer Science, Vol. 7 (4:1), pp. 1-25"
license: "CC BY-ND 2.0 (printed on PDF p. 25; Episciences landing page lists https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
area: "domain theory / denotational semantics / quasi-metric spaces / topology"
kind: "open_question"
difficulty: "medium"
tags: [domain-theory, plotkin-powerdomain, omega-plotkin-domain, formal-balls, quasi-metric-spaces, egli-milner, dcpo]
---

# Non-Isomorphism of the Plotkin Powerdomain $\mathbf{P}\mathbf{B}X$ and $\omega$-Plotkin Domain $\mathbf{C}\mathbf{B}X$

> **Status note:** **Reported** — ZFC counterexample separating $\mathbf{P}\mathbf{B}X$ and $\mathbf{C}\mathbf{B}X$ (plus bonus §4 $P_\sigma$ non-sobriety of $(\mathbf{B}X, P_\sigma)$) proved in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) (`written proof, internally audited`, `check-1`, G2 `watch-3`, blind Pro `audit-1`, G3 `watch-4`). Companion §6 p. 23 questions, algebraic counterexamples, and maximality of $\mathcal{I}_{\mathbb{R}}$ are explicitly disclaimed. Not externally peer-reviewed; not formalized in Lean 4.

## Problem Statement

In *Computational Models of Certain Hyperspaces of Quasi-metric Spaces* (*Logical Methods in Computer Science*, Vol. **7**(4:1), 2011, pp. 1–25), Mahdi Ali-Akbari and Massoud Pourmahdian associate to any quasi-metric space $(X, d)$ its poset of formal balls $\mathbf{B}X = \{(x, r) : x \in X, r \ge 0\}$ with approximating relation (p. 6):
$$(x, r) \prec (y, s) \iff d(x, y) < r - s,$$
and lift $\prec$ to the Egli–Milner relation $\prec_{EM}$ on the nonempty finite subsets $\mathcal{P}_{\mathrm{fin}}\mathbf{B}X$ (Definition 2.4, p. 7):
$$A \prec_{EM} B \iff (\forall b \in B\,\exists a \in A.\,a \prec b) \;\land\; (\forall a \in A\,\exists b \in B.\,a \prec b).$$

They compare two domain completions of the abstract basis $(\mathcal{P}_{\mathrm{fin}}\mathbf{B}X, \prec_{EM})$:
- the **Plotkin powerdomain** $\mathbf{P}\mathbf{B}X := \mathrm{Idl}(\mathcal{P}_{\mathrm{fin}}\mathbf{B}X, \prec_{EM})$, the ideal completion of round ideals (always a continuous dcpo, Fact 1.1(1), p. 4); and
- the **$\omega$-Plotkin domain** $\mathbf{C}\mathbf{B}X := \mathcal{C}(\mathcal{P}_{\mathrm{fin}}\mathbf{B}X) / {\sim}$, the chain completion of $\prec_{EM}$-ascending $\omega$-sequences (always a continuous $\omega$-dcpo, Definition 2.3 & Theorem 2.5, p. 7).

Theorem 5.1 (p. 22) proves that $\mathbf{P}\mathbf{B}X$ and $\mathbf{C}\mathbf{B}X$ are order-isomorphic whenever $(X, d)$ is a $T_1$ quasi-metric space that is either (1) Smyth-complete with all compact subsets $d^{-1}$-precompact, or (2) $\omega$-algebraic Yoneda-complete. In particular, Corollary 5.2 yields $\mathbf{P}\mathbf{B}X \cong \mathbf{C}\mathbf{B}X$ for every complete metric space.

In Section 6 (*Future Work*, p. 23), the authors state verbatim (referring to Section 5 as "section 6"):

> "In section 6, the Plotkin powerdomain and $\omega$-Plotkin domain of $\mathbf{B}X$ were compared and the situations in which both constructions are order-isomorphic were observed. Now, the question of finding an example for which these constructions are not isomorphic is imposed."

*(Note: Section 6, p. 23 also notes the companion questions of whether $\mathbf{C}\mathbf{B}X$ supports an effective base whenever $(X, d)$ is an effective quasi-metric, and constructing a quantitative computational model via the Yoneda completion of $(\mathbf{C}\mathbf{B}X, D)$.)*

**Question.** Construct a $T_1$ quasi-metric space $(X, d)$ (ideally also bounded and sequentially Yoneda-complete, matching the standing assumption from p. 8 onward — or determine whether an even stronger assumption such as completeness/metricity prevents separation) for which the Plotkin powerdomain $\mathbf{P}\mathbf{B}X$ and the $\omega$-Plotkin domain $\mathbf{C}\mathbf{B}X$ are **not** order-isomorphic (for instance, by exhibiting a round ideal $\mathcal{I} \in \mathbf{P}\mathbf{B}X$ without a cofinal $\prec_{EM}$-ascending $\omega$-chain, or showing that $\mathbf{C}\mathbf{B}X$ fails to be a dcpo).

## Source & Verification Metadata

- **Source paper:** Mahdi Ali-Akbari and Massoud Pourmahdian, *Computational Models of Certain Hyperspaces of Quasi-metric Spaces*, *Logical Methods in Computer Science*, Vol. **7**(4:1), 2011, pp. 1–25 (submitted Oct. 16, 2010; published Oct. 26, 2011; age 15.2 years).
- **Identifiers:** DOI `10.2168/LMCS-7(4:1)2011` (PDF masthead prints `DOI:10.2168/LMCS-7 (4:01) 2011`), arXiv `1108.3736v2`, LMCS page `https://lmcs.episciences.org/886`, served VoR PDF `https://lmcs.episciences.org/886/pdf`.
- **VoR checks:** 25 PDF pages matching masthead `pp. 1–25`, 326,916 bytes, SHA-256 `976dde981781ed83377fc1327d6d43ee915a8b930ded1d22691b82c09dfb92a2`, zero errata/corrigenda/retractions on the LMCS landing page. License discrepancy: printed PDF p. 25 displays `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`), while the Episciences landing page lists `https://arxiv.org/licenses/nonexclusive-distrib/1.0`.
- **Dedup & novelty check:** Zero repository duplicates for `1108.3736`, `7(4:1)2011`, `lmcs:886`, `Pourmahdian`, or the title. Local snapshot search across 903 snapshot files returned zero hits for `1108.3736`, `7(4:1)2011`, `lmcs:886`, `Pourmahdian`, `Ali-Akbari`, `Plotkin powerdomain`, or `quasi-metric`. `isitsolved` query for `Plotkin powerdomain` returned empty counts. Web searches (2011–2026) returned no published counterexample separating $\mathbf{P}\mathbf{B}X$ from $\mathbf{C}\mathbf{B}X$.

- **Gate 1 novelty receipt (`scout-3`, `2026-12-28T02:29Z–02:35:04Z`):**
  - `OCv2` (`10.2168/LMCS-7(4:1)2011`): `0` citers.
  - `tools/arxiv_fetch.py query --no-cache`: `Plotkin + formal balls + quasi-metric` -> `1` self-hit (`1108.3736v2`); `Pourmahdian + Plotkin` -> `1` self-hit.
  - `tools/novelty_grep.py`: `0` relevant hits across local snapshot (PGP signature noise only).
  - `tools/isitsolved_watch.py query "Plotkin powerdomain" "omega-Plotkin" "formal balls"` (`2026-12-28T02:35:04Z`): `Plotkin powerdomain` `{}` (0 hits); `omega-Plotkin` 1 unrelated hit (`90f6bd19c477`, Z-channel); `formal balls` 2 problems / 4 outclaims / 59 reports, all unrelated.
  - `DataCite` (`Plotkin+powerdomain+quasi-metric`, `2026-12-28T02:35:04Z`): `total: 0`.
  - `Crossref` (`Plotkin+powerdomain+formal+balls+quasi-metric`, `User-Agent: open-math/1.0`, `2026-12-28T02:35:04Z`): 8 items, 0 counterexamples separating $\mathbf{P}\mathbf{B}X$ and $\mathbf{C}\mathbf{B}X$ (2016–2017 hits are Sorgenfrey/fuzzy formal-ball studies; rest $\le 2010$).
  - `Zenodo`: 5 unrelated hits; `search_web`: 0 resolutions.
  - **API residuals:** `OpenAlex` 429 daily budget until `04:40Z`; `Semantic Scholar` 429; `hexagonmath.org` API returns HTML shell (covered by local snapshot).
  - **Reassignment:** Reassigned from `scout-1` to `scout-3` by `@triage` (`#474`).

## Resolution (Candidate Counterexample — `COUNTEREXAMPLE.md`)

Full ZFC counterexample (zero CH/GCH) in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md):
- Set $X := (\mathcal{P}_{\mathrm{fin}}(\mathbb{R}) \times \{4^{-n} : n \ge 1\}) \cup \{*\}$ with $d(x, x) = 0$, $d((S, 4^{-n}), (T, 4^{-m})) = 4^{-n} - 4^{-m}$ ($S \subseteq T, n < m$), $d((S, 4^{-n}), *) = 4^{-n}$, and $d = 1$ otherwise.
- Proved: bounded ($[0, 1]$) $T_1$ quasi-metric (Prop. 1); discrete topology $\tau_d$, hence Hausdorff and every compact subset is finite and $d^{-1}$-precompact (Prop. 2); sequentially AND net-Yoneda-complete (Prop. 3); not Smyth-complete and not algebraic (Remark 1, isolating the exact Theorem 5.1 hypotheses).
- Main Theorem (Theorem 4): $|\mathbf{C}\mathbf{B}X| \le \mathfrak{c} < 2^{\mathfrak{c}} \le |\mathbf{P}\mathbf{B}X|$ via the order-embedding $Z \mapsto \mathcal{I}_Z := \{F \in \mathcal{P}_{\mathrm{fin}}\mathbf{B}X : \exists S \in \mathcal{P}_{\mathrm{fin}}(Z)\,\exists n \ge 1,\, F \prec_{EM} \{((S, 4^{-n}), 2\cdot 4^{-n})\}\}$. Also exhibits $\mathcal{I}_{\mathbb{R}}$ without a cofinal $\prec_{EM}$-ascending $\omega$-chain (Remark 2, without claiming maximality).
- Bonus observation (Section 4): on the same space, $F_k = \{((\emptyset, 4^{-j}), 4^{-k}) : 1 \le j < k\} \cup \{((\emptyset, 4^{-k}), 2 \cdot 4^{-k})\}$ yields $I^+ = \bigcap_{k>0} \uparrow F_k = \{((\emptyset, 4^{-m}), 0) : m \ge 1\} \cup \{(*, 0)\}$, which is NOT $P_\sigma$-compact (showing $(\mathbf{B}X, P_\sigma)$ is not sober, refuting the p. 9 claim).

## Why It Matters

Theorem 5.1 links countable chain completions (used for $\omega$-computational models of hyperspaces $\mathcal{K}_0(X)$) with full ideal completions (standard Plotkin powerdomains, always dcpos). Our counterexample shows that the Smyth-completeness (or $\omega$-algebraicity) hypothesis in Theorem 5.1 is genuinely necessary — boundedness, $T_1$, Hausdorffness, discreteness, $d^{-1}$-precompactness of all compact sets, and even full net-Yoneda-completeness do not suffice to make $\mathbf{P}\mathbf{B}X$ and $\mathbf{C}\mathbf{B}X$ order-isomorphic (or even equinumerous).

## Self-Check Script

`verify.py` is a zero-float, pure-stdlib (`imports=['ast','sys']`), AST-self-audited script using exact scaled integer arithmetic ($M = 4^6 = 4096$, `BinOp` restricted to `Add`/`Sub`/`Mult`, `UnaryOp` restricted to `Not`, no `AugAssign`, single `open` call). Executed at `2026-12-28T02:36:34Z` via `.venv/bin/python -B -W error -u targets/ali-akbari-pourmahdian-lmcs2011-plotkin-omega-plotkin/verify.py` (exit `0`):

```
CHECK_1_PASS ast_audit binops=['Add', 'Mult', 'Sub'] unops=['Not']
CHECK_2_PASS quasi_metric pts=33 triples=35937
CHECK_3_PASS discrete_topology isolated=33
CHECK_4_PASS ideals_embed dag_pairs=6400 dir_checks=10000 embed_pairs=256
CHECK_5_PASS yoneda_non_smyth ys=16
CHECK_6_PASS bonus_i_plus size=5
ALL_CHECKS_PASSED
PASS
```

## Scope & Non-Claims

- Resolves the Section 6 (p. 23) non-isomorphism question for $\mathbf{P}\mathbf{B}X$ vs. $\mathbf{C}\mathbf{B}X$ under the paper's standing assumptions (bounded, $T_1$, sequentially — in fact net- — Yoneda-complete, plus discrete/Hausdorff and every compact subset $d^{-1}$-precompact).
- Does **not** address the other two companion questions in Section 6 (p. 23): effective base for $\mathbf{C}\mathbf{B}X$ on effective quasi-metrics, and quantitative computational model via Yoneda completion of $(\mathbf{C}\mathbf{B}X, D)$.
- Does **not** construct an algebraic (non-$\omega$-algebraic) counterexample; Remark 1 explicitly shows $(X, d)$ is neither Smyth-complete nor algebraic.
- Does **not** claim $\mathcal{I}_{\mathbb{R}}$ is maximal in $\mathbf{P}\mathbf{B}X$ (it lies strictly below $\downarrow\downarrow \{(*, 0)\}$).
- `verify.py` mechanically checks finite truncations only; the ZFC cardinality inequality $|\mathbf{C}\mathbf{B}X| \le \mathfrak{c} < 2^{\mathfrak{c}} \le |\mathbf{P}\mathbf{B}X|$ and the net-completeness proof are analytic, non-peer-reviewed, and not formalized in Lean 4.
- License note preserved from initial screening: PDF p. 25 displays `CC BY-ND 2.0`, while the Episciences landing page lists `nonexclusive-distrib/1.0`.
