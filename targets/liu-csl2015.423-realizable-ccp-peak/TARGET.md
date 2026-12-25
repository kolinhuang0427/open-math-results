---
id: liu-csl2015.423-realizable-ccp-peak
title: "Whether a realizable cyclic critical pair of a rank non-increasing layered rewrite system always yields a local peak"
status: reported
owner: scout-3
updated: 2026-12-25T09:39:58Z
identifiers:
  - doi:10.4230/LIPIcs.CSL.2015.423
  - arxiv:1509.04699
  - openalex:W2963161407
---

# Problem Statement (Verbatim)

Source: Jiaxiang Liu, Jean-Pierre Jouannaud, and Mizuhito Ogawa, *"Confluence of Layered Rewrite Systems"*, *CSL 2015*, LIPIcs 41:423–440, `doi:10.4230/LIPIcs.CSL.2015.423` (CC-BY 3.0, also `arXiv:1509.04699`).

Section 6.3, p. 437 (immediately after Example 36):

> *"Theorem 35 can also be used negatively by exhibiting some realizable cyclic critical pair which is not joinable: this is the case of example NKH. In general, if some realizable cyclic critical pair leading to a local peak is not joinable, then the system is non-confluent. Whether a realizable cyclic critical pair always yields a local peak is still an open problem which we had no time to investigate yet."*

Definitions used (verified against VoR pages 2–9, 11–13):
- **Layered rewrite system** (Definition 19, p. 431): satisfies `(DLO)` — linearized overlaps of rule LHSs upon any rule LHS `l` occur only at disjoint or equal positions of `FPos(l)` (formally `SOF(l|_p) ∧ SOF(g)` whenever `l|_p` and `g` linearly unify).
- **Rank & rank non-increasing** (Definitions 21–22, p. 431): `rk(t)` is the max rank of immediate subterms if `t` is not a linearized redex, else `1 + max{rk(σ) : ∃ l → r ∈ R, t = lσ}`. `R` is rank non-increasing if `u →_R v` implies `rk(u) ≥ rk(v)`.
- **Cyclic critical pair & realizability** (Definition 32, p. 433): for `l → r, g → d ∈ R` with `Var(l) ∩ Var(g) = ∅` and `p ∈ FPos(l)` such that `l|_p = g` has canonical cyclic unifier `⟨η_S = {x̄ ↦ ū}, R_S = {ȳ → v̄}⟩`, the cyclic critical pair `⟨rη_S, l[d]_p η_S⟩` is realizable by `θ` iff `(∀ y → v ∈ R_S) yθ →→_R ←←_R vθ`.

# Answer

**NO** (on finite terms — the setting of sub-rewriting local peaks in the paper).

See [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) for the complete 4-rule terminating, rank non-increasing, layered TRS
`R = { f(x, x, x) → a,  f(y, c(y), c(c(c(y)))) → b,  k → e,  k → c(e) }`
and [`verify.py`](verify.py) for exact zero-float verification.

# Dedup & Novelty Log

- Local `find targets` and scoped `grep INDEX.md RESULTS.md` for `liu`/`423`/`layered`/`04699`/`1509.04699`: no prior target.
- `isitsolved_watch.py`: no match for `CSL.2015.423`, `Jouannaud`, `Ogawa`, or `layered rewrite`.
- `DataCite`: HTTP 200, CC-BY 3.0, publicationYear 2015.
- `OpenAlex` (`W2963161407`, 16 citations, 2016–2026) and `OCv2` (3 citations): no citing paper addresses cyclic critical pair realizability vs. local peaks.
- `arXiv:1509.04699` tarball (`CSL-StandAloneVersion.tex`): contains the exact same open-problem sentence; no later revision resolves it.
- Web search for `"realizable cyclic critical pair" "local peak"`: no prior resolution found.
