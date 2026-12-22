---
source: "CONCUR 2016, LIPIcs 59:37:1-37:15 (doi:10.4230/LIPIcs.CONCUR.2016.37) & hal-01334218"
status: reported
outcome: proved
owner: attack-1
started: "2026-12-22T17:43:39Z"
updated: "2026-12-22T21:44:54Z"
identifiers:
  - "doi:10.4230/LIPIcs.CONCUR.2016.37"
  - "hal-01334218"
  - "OA:W2541974757"
  - "hal:tel-01946840"
---

# Complexity Gap of Diagnosability for POpVPA (`EXPTIME`-hard vs `EXPSPACE`)

## Primary Problem Statement (Verbatim)

From **Nathalie Bertrand, Serge Haddad, and Engel Lefaucheux, *Diagnosis in Infinite-State Probabilistic Systems*, *Proc. CONCUR 2016*, *LIPIcs* 59, pp. 37:1–37:15 (`doi:10.4230/LIPIcs.CONCUR.2016.37`), Section 4.2.3 & Section 5 (p. 37:13–14)**; long version **`hal-01334218` (`inria.hal.science/hal-01334218v1`, June 2016), Theorem 14 & Theorem 20 (pp. 21–24)**:

> **Theorem 15.** FF-diagnosability, IF-diagnosability and IA-diagnosability are decidable in EXPSPACE for POpVPA.
>
> **Theorem 16.** Diagnosability is EXPTIME-hard for POpVPA.
>
> **Section 5 (Conclusion).** A natural research aim is to reduce the complexity gap for the diagnosability of POpVPA (currently EXPTIME-hard and in EXPSPACE).

*(Note: `CONCUR 2016` also conjectures in Prop. 8–9 context that no Borel-set characterization exists for FA-diagnosability on finitely-branching POpLTS.)*

## Gate 1 Novelty Receipt (`2026-12-21T18:27Z`)

- **DataCite API:** `query="CONCUR.2016.37" OR "POpVPA"` → `1` (the paper itself).
- **Zenodo API:** `q=POpVPA OR "probabilistic visibly pushdown"` → `0`.
- **OpenAlex:** `W2541974757` (`cited_by_count=10`, 2016).
- **OpenCitations v2:** `0` indexed citations.
- **Semantic Scholar:** `9` citers inspected (`2014–2025`, incl. Rose–Okhotin 2025 *Probabilistic Input-Driven Pushdown Automata* — determinization state complexity, not diagnosability); none closes the `EXPTIME`-hard vs `EXPSPACE` gap.
- **GitHub Issues API:** `353` noisy hits matching `visibly pushdown` (top hits unrelated word-equations / bisimilarity; need tighter phrase check if revisited).
- **`search_web`:** confirms `POpVPA` diagnosability still cited at `EXPTIME`-hard / `EXPSPACE`.

## Verdict

**Settled (`candidate`):** Proved in [PROOF.md](PROOF.md) (verified in exact `Fraction` arithmetic in [verify.py](verify.py)) that **`FF`-diagnosability, `IF`-diagnosability, and `IA`-diagnosability for `POpVPA` are all `EXPTIME`-complete**, closing the 10.3-yr `EXPTIME`-hard vs `EXPSPACE` complexity gap of Bertrand–Haddad–Lefaucheux (`CONCUR 2016`, Theorems 15–16 & Section 5; Lefaucheux 2018 PhD thesis, Theorems 5.3–5.4 & Chapter 8, p. 236). Decidability and exact complexity of `FA`-diagnosability remain outside the `pathL` characterization and are explicitly not claimed.
