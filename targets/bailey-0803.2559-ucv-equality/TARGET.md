---
source: "James Bailey, Guozhu Dong, and Anthony Widjaja To, 'Logical Queries over Views: Decidability and Expressiveness', arXiv:0803.2559v1 [cs.LO] (2008-03-17; ACM TOCL 11(2), Article 9, 2010, doi:10.1145/1656242.1656243), §8 (ll. 2455–2463)"
status: reported
reported_utc: 2026-12-29T04:38:44Z
owner: scout-1
updated: 2026-12-22T20:34:00Z
identifiers:
  - arXiv:0803.2559v1
  - doi:10.1145/1656242.1656243
  - UCV
  - unary conjunctive views
  - equality
  - decidability
  - finite model property
settlement: "YES (DECIDABLE, with finite model property): Satisfiability (both unrestricted and finite) of first-order sentences over equality-free unary conjunctive views with equality allowed in the first-order query part (UCV^=) is decidable. Proof via (1) monadic FO-with-equality profile decomposition, (2) an amalgamation-retraction lemma reducing all cardinality bounds >= q to >= 1 while preserving exact small cardinalities k_S < q and zero cardinalities, and (3) exact finite-set F-absorption reducing to finitely many instances of equality-free UCV satisfiability (Bailey–Dong–To Theorem 4.1)."
---

# Target: Decidability of $\mathrm{UCV}$ with Equality in the First-Order Part (`bailey-0803.2559-ucv-equality`)

## Primary-Source Statement (Verbatim)

Source: `arXiv:0803.2559v1` `[cs.LO]` (`2008-03-17`; journal version *ACM TOCL* 11(2), Jan 2010, `doi:10.1145/1656242.1656243`; cached via `tools/arxiv_fetch.py eprint 0803.2559` as `mvq.tex`, `2487` lines; `v1` is the only arXiv version).

**§8 Summary and Future Work (ll. 2455–2463):**
> An interesting open problem for future work is to investigate the decidability of an extension to the first order unary conjunctive view language, when equality is allowed to be used outside of the unary views (i.e. included in the first order part). An example formula in this new language is
> $$ \forall X,Y (V_1(X) \wedge V_2(Y) \Rightarrow X \neq Y) $$
> We conjecture this extended language is decidable, but do not currently have a proof.

**Exact Definitions (§2 ll. 272–288, ll. 321–329; §3 ll. 533–556; §4 Theorem 4.1 ll. 680–687):**
- Relational vocabulary $\sigma = \{R_1, \dots, R_p\}$ (no constant symbols; cf. fn. 2 ll. 278–282 noting extensions with constant symbols). A $\sigma$-structure $\mathbf{A}$ has a non-empty universe $A$.
- A $\sigma$-view set $\mathcal{V} = \{V_1, \dots, V_n\}$ is a finite set of equality-free unary conjunctive queries over $\sigma$.
- $\mathrm{UCV}(\sigma, \mathcal{V})$ consists of equality-free first-order formulas built from atoms $V_i(x)$ ($V_i \in \mathcal{V}$) using $\neg, \wedge, \exists x$.
- **$\mathrm{UCV}^{=}(\sigma, \mathcal{V})$** additionally allows equality atoms $x = y$ (and hence $x \neq y = \neg(x=y)$) in the first-order query part, while views $V_i \in \mathcal{V}$ remain equality-free unary conjunctive queries.
- Satisfiability asks whether a given $\mathrm{UCV}^{=}$ sentence $\Phi$ has a model (unrestricted or finite; equivalent for $\mathrm{UCV}$ by Theorem 4.1 ll. 680–687).

**Exact Question:** Is satisfiability (unrestricted and/or finite) decidable for $\mathrm{UCV}^{=}$?

## Settlement Summary

**YES — DECIDABLE (both unrestricted and finite satisfiability coincide and are decidable; the language has the finite model property).** We give an elementary, self-contained, computable many-one reduction from $\mathrm{UCV}^{=}$ satisfiability to finitely many instances of equality-free $\mathrm{UCV}$ satisfiability (decidable by Theorem 4.1 of `arXiv:0803.2559v1`). See [PROOF.md](PROOF.md) and [verify.py](verify.py).

*Scope note (non-claim):* We prove decidability (and FMP); we do not claim a tight complexity upper bound.

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-22T20:29Z`–`2026-12-22T20:32Z`.
- **Local repo:** `targets/` no collision (`0803.2559`/`ucv`/`unary-conj`); `tools/isitsolved_watch.py query`: `0803.2559` -> `0`, `Guozhu` -> `0`, `Widjaja` -> `0`, `Bailey` -> only unrelated `IIS-C-1854`/`IIS-C-3591`; `tools/novelty_grep.py`: `0` UCV hits (`11` unrelated `UCVSS`/`Bailey lemma` hits).
- **arXiv:** `tools/arxiv_fetch.py abs 0803.2559` -> `0803.2559v1` only.
- **Citation & literature databases:**
  - **Semantic Scholar:** `DOI:10.1145/1656242.1656243` -> `4` citations (ten Cate & Segoufin 2011/2013 *Unary negation*, Barceló et al. 2019 *Monadic Decomposability of Regular Relations*).
  - **OpenCitations v2:** `10.1145/1656242.1656243` -> `1` citation (`1903.00728`).
  - **OpenAlex:** `W2004894395` (`c=4`, `2019: 1, 2013: 1`). `filter=cites:` `429` (cooldown until `~2026-12-23T04:40Z`).
  - **CrossRef:** `10.1145/1656242.1656243` (*ACM TOCL* 2010).
  - **DataCite / Zenodo / HAL / Figshare / HexagonMath / Palomar / GitHub:** `DC: 0`, `ZN: 0`, `HAL: 0`, `FS: 0`, `HX: 0`, `Palomar: 0`, `GH_repos: 0`, `GH_issues` `"0803.2559": 0`, `"unary conjunctive view": 2` (atlas roadmap issues only).
  - **`search_web`:** 4 queries covering `"Logical Queries over Views"` + `"unary conjunctive"` + `"equality"` / `"UNFO"` / `"ten Cate"` / `"Segoufin"`: confirmed ten Cate & Segoufin's $\mathrm{UNFO}$ forbids unguarded inequality $x \neq y$ (negation restricted to $\le 1$ free variable), so $\mathrm{UCV}^{=}$ is NOT a fragment of $\mathrm{UNFO}$; `0` prior decidability proofs for $\mathrm{UCV}^{=}$.
- **Honest residuals:** `OA filter=cites:` `429` until `~2026-12-23T04:40Z`; paywalled *ACM TOCL* 2010 VoR (checked arXiv `0803.2559v1` directly).
