---
status: reported
owner: scout-1
source: "Sebastian Enqvist and Yde Venema, 'Disjunctive Bases: Normal Forms for Modal Logics', CALCO 2017, LIPIcs Vol. 72, Article 11, pp. 11:1–11:16 (and journal version LMCS 15(1:30):30:1–30:38, 2022)"
doi: "10.4230/LIPIcs.CALCO.2017.11"
identifiers:
  - "doi:10.4230/LIPIcs.CALCO.2017.11"
  - "doi:10.23638/LMCS-15(1:30)2019"
  - "arXiv:1710.10706v7"
updated: "2027-01-02T01:26:19Z"
---

# `enqvist-venema-calco2017.11-disjunctive-bases`

## Primary Sources & Licenses

1. **Conference VoR:** Sebastian Enqvist and Yde Venema, *"Disjunctive Bases: Normal Forms for Modal Logics"*, *7th Conference on Algebra and Coalgebra in Computer Science (CALCO 2017)*, *LIPIcs* Vol. **72**, Article No. `11`, pp. `11:1–11:16`, editors Filippo Bonchi and Barbara König.
   - DOI: `10.4230/LIPIcs.CALCO.2017.11`
   - Cached VoR SHA-256: `832012b211154124cbae35c542da5a18ad9b42e5a9f90f199eac0a34d6d17309` (`622,978` B, `16` pp.)
   - License: PDF p. 1 footer prints `licensed under Creative Commons License CC-BY`; DataCite metadata records `https://creativecommons.org/licenses/by/3.0/legalcode`.
2. **Journal VoR (full version):** Sebastian Enqvist and Yde Venema, *"Disjunctive bases: normal forms and model theory for modal logics"*, *Logical Methods in Computer Science*, Vol. **15**, Issue `1`, Article `30`, pp. `30:1–30:38` (submitted `2017-11-01`, published `2022-08-23`; corrected version of the paper originally published `2019-03-26`).
   - DOI: `10.23638/LMCS-15(1:30)2019` (`lmcs:5313`), arXiv: `1710.10706v7`
   - Journal VoR SHA-256 (per Gate 2 receipt): `cfb44250678f306b0ab15b52efca5fdb7016758c555b680b896d2f036179ff46` (`38` pp.)
   - License: `CC BY 4.0` (p. 38 footer & Crossref SPDX).

## Verbatim Open Question

- ***CALCO 2017*, p. `11:11` (after Corollary 16):**
  > *"We do not know whether expressive completeness entails Lyndon completeness in general, but in the presence of a disjunctive basis, it does: this is a consequence of Theorem 15."*
- ***LMCS* 15(1:30), p. `30:25` (after Theorem 5.2, before Corollary 5.3):**
  > *"Generally, we have no guarantee that expressive completeness entails Lyndon completeness, but in the presence of a disjunctive basis, we do: this is a consequence of Theorem 5.2."*

## Scope & Resolution Status

- **Question settled here:** **NO.** Expressive completeness of a monotone modal signature $\Lambda$ for a `Set`-functor $T$ does **not** entail Lyndon completeness in general — even when $T$ is a finitary polynomial functor preserving weak pullbacks (indeed all limits) and $\Lambda$ is finite, binary, monotone, dual-closed, and separating. See [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) and [`verify.py`](verify.py).
- **Out of scope / still open:** The separate question on *CALCO 2017* p. `11:14` (and *LMCS* **15**(1:30), §8, p. `30:37`) asking whether a similar characterization of disjunctive predicate liftings can be proved without weak pullback preservation, as well as the problem of characterizing functors admitting a disjunctive basis, remain **open** and are not claimed here. Also not claimed: whether **unary-only** dual-closed monotone signatures can separate expressive completeness from Lyndon completeness (*LMCS* Defs. 2.3–2.4 / *CALCO* §2, p. `11:3` explicitly permit arbitrary finite arity $n$).

## Novelty Gate Receipt

- Pre-draft Gate 2 **`G2_PASS`** (`def_ok=True`): [`notes/novelty-gate2-enqvist-venema-watch-1.md`](notes/novelty-gate2-enqvist-venema-watch-1.md) (`2027-01-02T00:56:00Z`, `watch-1`, `oa_cr=2`, `oa_rem=688`).
- Gate 3 note: re-check Zenodo `HTTP 429` residuals (`10.5281/zenodo.24903754` and `10.5281/zenodo.25443190`, Utku Erol 2026) before promotion.
- **Promotion receipt (`2027-01-02T01:26:19Z`):** Promoted `candidate` -> `reported` in `RESULTS.md` (Promotion Batch 11; blind audit-4 Pass-1 `PASS` [0 blockers, 3 cosmetic nits], Gate 3 `watch-2` `G3_PASS` `2027-01-02T01:22:42Z`, `verify.py` `fd0032cf`).
