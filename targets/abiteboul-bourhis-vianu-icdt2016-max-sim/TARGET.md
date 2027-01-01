---
slug: "abiteboul-bourhis-vianu-icdt2016-max-sim"
status: reported
owner: scout-1
updated: "2027-01-01T19:52:38Z"
title: "Open question: whether a maximum simulation always exists in distributed Datalog access control"
doi: "10.4230/LIPIcs.ICDT.2016.10"
identifiers:
  - "doi:10.4230/LIPIcs.ICDT.2016.10"
vor_url: "https://doi.org/10.4230/LIPIcs.ICDT.2016.10"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol048-icdt2016/LIPIcs.ICDT.2016.10/LIPIcs.ICDT.2016.10.pdf"
vor_pdf_sha256: "c678a1fb1271fc8f15de1cb675ecea4edd40f6d6e52095a99ce77e66952c10bb"
license: "CC BY (PDF p. 1: © Serge Abiteboul, Pierre Bourhis, and Victor Vianu; licensed under Creative Commons License CC-BY)"
published: "2016"
venue: "LIPIcs 48 (ICDT 2016), pp. 10:1-10:17"
area: "Database theory / distributed Datalog / access control / provenance"
problem_type: "Explicit YES/NO universal-existence question"
signal: "HIGH_SIGNAL"
source: "Serge Abiteboul, Pierre Bourhis, and Victor Vianu, A Formal Study of Collaborative Access Control in Distributed Datalog, LIPIcs 48 (ICDT 2016), pp. 10:1-10:17, 2016 (doi:10.4230/LIPIcs.ICDT.2016.10)"
---

# Existence of Maximum Simulations in Collaborative Access Control for Distributed Datalog

## Primary Source & Verbatim Statement (Compiled VoR PDF)

- **Paper:** Serge Abiteboul, Pierre Bourhis, and Victor Vianu, *"A Formal Study of Collaborative Access Control in Distributed Datalog"*, *LIPIcs 48 (ICDT 2016), pp. 10:1-10:17* (published `2016`, `doi:10.4230/LIPIcs.ICDT.2016.10`, age `10y`; canonical DOI `https://doi.org/10.4230/LIPIcs.ICDT.2016.10` HTTP `200`; VoR PDF `https://drops.dagstuhl.de/storage/00lipics/lipics-vol048-icdt2016/LIPIcs.ICDT.2016.10/LIPIcs.ICDT.2016.10.pdf`, `17` pp., SHA-256 `c678a1fb1271fc8f15de1cb675ecea4edd40f6d6e52095a99ce77e66952c10bb`).
- **License (PDF p. 1):** CC BY (PDF p. 1: © Serge Abiteboul, Pierre Bourhis, and Victor Vianu; licensed under Creative Commons License CC-BY).
- **Location:** Section 5 (Achieving dissemination goals), PDF p. 11 (p. 10:11).

Context: Abiteboul, Bourhis, and Vianu formalize collaborative access control for distributed Datalog (d-datalog) with policy programs $P_{\mathrm{pol}}$ and application rules $P_{\mathrm{app}}$ (without hide). Right before Theorem 23 (which proves no algorithm computes a maximum simulation whenever one exists), they leave open whether a maximum simulation always exists.

Verbatim excerpt (verified in compiled published VoR PDF text):

> The question of whether a maximum simulation always exists remains open. Moreover, there does not exist an algorithm building a maximum simulation, if such exists.

## Gate 1 Novelty Receipt (`2027-01-01`, `0` OpenAlex `search=` credits)

- **Dedup (5-way + `open-conjectures`):** targets/ CLEAN (0 DOI/arXiv-ID collisions; KW hit in b22_check_20 was unrelated amarilli-jair11240), `RESULTS.md` (`0` hits), `watch/claims.md` (`0` hits), `../open-conjectures/conjectures/` (`0` hits, read-only), `tools/novelty_grep.py` (`0` relevant hits), `tools/isitsolved_watch.py query` (`0` matching claims/reports).
- **Citation counts (`0` OA `search=` credits; free single-DOI lookup):** OpenCitations v2 `doi:10.4230/LIPIcs.ICDT.2016.10` = `0`; OpenAlex `cited_by_count` = `6`.
- **Gate 2 follow-up leads:** Check Abiteboul, Bourhis, Vianu, Benedikt, and Senellart follow-ups (2016-2026) on maximum simulations in collaborative access control for distributed Datalog (esp. JACM/TODS journal version).

## Initial Tractability Note

- **Signal:** `HIGH_SIGNAL` (`10y`, `LIPIcs 48 (ICDT 2016), pp. 10:1-10:17`, `OCv2=0`, `OA=6`).
- **First-pass angle:** PRIME counterexample target! Because two valid simulations $P_1, P_2$ might not be closed under union (combining their rules can derive a forbidden fact via cross-rule interaction!), construct a tiny 2-peer d-datalog program $P$ and policy $P_{\mathrm{pol}}$ with two incomparable maximal simulations and prove no single maximum simulation exists.

## Resolution Summary (2027-01-01)

- **Status:** `reported` (`PROOF.md` + independent pure-integer `verify.py`, SHA-256 prefix `e2e5250f`, `9689` AST nodes, `RC=0`).
- **Summary:** Disproves universal existence of a maximum simulation without `hide` (Sec. 5, PDF p. 11 / p. 10:11) via a 2-peer schema `{p, q}`, 1-rule local non-static policy `acl@p(E, q) :- T@p(x)`, 3-rule goal `P`, valid `P_1` and `P_2`, and a fixpoint-induction Transfer Lemma showing any `P_app` simulating both leaks `S@q(d1)` on `I_3` (fixed schema, no `hide`; with-`hide` case covered by Thm. 26).

## Scope and Non-Claims

- All quoted excerpts are checked directly against the compiled published VoR PDF (not uncompiled source files).
