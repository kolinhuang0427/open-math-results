---
slug: "normann-lmcs2009-urys-qcb-embedding"
status: reported
owner: scout-1
updated: "2027-01-01T20:27:30Z"
title: "Conjecture: embedding theorem for qcb-spaces with functionally closed pseudobase into Urysohn hierarchy"
doi: "10.2168/LMCS-5(3:11)2009"
identifiers:
  - "doi:10.2168/LMCS-5(3:11)2009"
vor_url: "https://doi.org/10.2168/LMCS-5(3:11)2009"
vor_pdf_url: "https://lmcs.episciences.org/954/pdf"
vor_pdf_sha256: "c71822d6638af4543506f24750619292ff4be905f20087037051f944bf26ba82"
license: "Creative Commons (PDF p. 1: Dag Normann, Creative Commons)"
published: "2009-09-24"
venue: "Logical Methods in Computer Science, Vol. 5(3:11), pp. 1-21"
area: "Computable analysis / topology / higher-type functionals / qcb-spaces"
problem_type: "Explicit embedding conjecture + effective l_2-structure question"
signal: "HIGH_SIGNAL"
source: "Dag Normann, A rich hierarchy of functionals of finite types, Logical Methods in Computer Science, Vol. 5(3:11), pp. 1-21, 2009 (doi:10.2168/LMCS-5(3:11)2009)"
---

# Embedding Theorem Conjecture for $qcb$-Spaces with Functionally Closed Pseudobase

## Primary Source & Verbatim Statement (Compiled VoR PDF)

- **Paper:** Dag Normann, *"A rich hierarchy of functionals of finite types"*, *Logical Methods in Computer Science, Vol. 5(3:11), pp. 1-21*, 2009 (published `2009-09-24`, submitted `2009-02-09`; `doi:10.2168/LMCS-5(3:11)2009`, age `17y`; canonical DOI `https://doi.org/10.2168/LMCS-5(3:11)2009` HTTP `200`; VoR PDF `https://lmcs.episciences.org/954/pdf`, `21` pp., SHA-256 `c71822d6638af4543506f24750619292ff4be905f20087037051f944bf26ba82`).
- **License (PDF p. 1):** Creative Commons (PDF p. 1: Dag Normann, Creative Commons).
- **Location:** Section 6 (Conclusions and further research), PDF pp. 19-20.

Context: Normann proves that every typed hierarchy of total continuous functionals over complete separable metric spaces embeds topologically, type by type, into the corresponding hierarchy over the Urysohn space $\mathbb{U}$. In Section 6, he conjectures the embedding extends to $qcb$-spaces with a pseudobase of functionally closed sets, and asks whether $\mathbb{U}$ admits an effective $\ell_2$-structure.

Verbatim excerpt (verified in compiled published VoR PDF text):

> within the category of qcb-spaces with a pseudobase of functionally closed sets, see Schröder [14], we may apply his result stating that functionally closed in functionally closed is functionally closed, and our embedding theorem should also be valid in this generalized context. We consider this as a conjecture since we have not worked out a detailed proof.

## Gate 1 Novelty Receipt (`2027-01-01`, `0` OpenAlex `search=` credits)

- **Dedup (prior-record check):** No duplicate entries for this Section 6 conjecture found across prior screened records, results logs, watch claims, or external conjecture lists (distinct cross-ref: a separate earlier entry resolved **Section 2, Remark 2.3** [VoR p. 6] of the same paper, which is a different question from Section 6's embedding conjecture here).
- **Citation counts (`0` OA `search=` credits; free single-DOI lookup):** OpenCitations v2 `doi:10.2168/LMCS-5(3:11)2009` = `4`; OpenAlex `cited_by_count` = `5`.
- **Gate 2 follow-up leads:** Check Normann, Schröder, Køber, de Brecht, and Pauly follow-ups (2009-2026) on qcb-spaces with functionally closed pseudobases, Urysohn space embeddings, and computable Banach/l_2 structures on Urysohn space.

## Initial Tractability Note

- **Signal:** `HIGH_SIGNAL` (`17y`, `Logical Methods in Computer Science, Vol. 5(3:11), pp. 1-21`, `OCv2=4`, `OA=5`).
- **First-pass angle:** Directly check Normann's Section 5 proof step-by-step against Schröder's theorem ('functionally closed in functionally closed is functionally closed') — looks unusually self-contained for either a clean proof or a sharp counterexample to one closure step.

## Resolution Summary (2027-01-01)

- **Status:** `reported` (`PROOF.md` + independent pure-integer `verify.py`, SHA-256 prefix `8896c034`, `5819` AST nodes, `RC=0`).
- **Summary:** Proves the Section 6 embedding conjecture for typed hierarchies selecting nonempty functionally closed $M_\sigma \subseteq (M_\tau \to M_\delta)$ over complete separable metric spaces into $\sigma(\mathbb{U}, \dots, \mathbb{U})$ (distinct from Sec. 2 Remark 2.3; relies on Uspenskij [21] and Schröder [14], *J.UCS* 15(6):1317-1336, Props. 4 and 7, verified from OA VoR PDF).

## Scope and Non-Claims

- Promoted to active `RESULTS.md` (`2027-01-01`): blind Pro `audit-1` `PASS` ([AUDIT.md](AUDIT.md)), fresh independent Gate 3 `watch-1` `G3_PASS` ([notes/novelty-g3-watch-1-20270101.md](notes/novelty-g3-watch-1-20270101.md), `2027-01-01T20:24:28Z`), `verify.py` SHA-256 `8896c034e4bad61845938be1b84ed559bbaa744af88524919b899cf520901040` (`5819` AST nodes, `RC=0`).
- Resolution summarized above; the separate Section 6 remark on an effective $\ell_2$-structure on $\mathbb{U}$ is not addressed here.
- All quoted excerpts are checked directly against the compiled published VoR PDF (not uncompiled source files).
