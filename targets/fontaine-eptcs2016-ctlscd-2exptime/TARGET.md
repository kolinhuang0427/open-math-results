---
slug: "fontaine-eptcs2016-ctlscd-2exptime"
title: "Does full Cycle-CTL* admit a 2EXPTIME satisfiability procedure?"
status: reported
owner: scout-2
created: "2027-01-01T15:22:00Z"
updated: "2027-01-01T20:21:34Z"
source: "Gaëlle Fontaine, Fabio Mogavero, Aniello Murano, Giuseppe Perelli, and Loredana Sorrentino, Cycle Detection in Computation Tree Logic, GandALF 2016, EPTCS 226, pp. 164-177, 2016; arXiv:1609.04095, Section 4 (compiled EPTCS p. 175, PDF p. 12; SectionIII.tex lines 440-444)"
identifiers: ["doi:10.4204/EPTCS.226.12", "arXiv:1609.04095"]
doi: "10.4204/EPTCS.226.12"
arxiv: "1609.04095"
venue: "GandALF 2016, EPTCS 226"
year: 2016
age_years: 10
citations_ocv2: 0
citations_oa: 2
signal: "HIGH_SIGNAL"
vor_url: "https://doi.org/10.4204/EPTCS.226.12"
vor_pdf_url: "https://arxiv.org/pdf/1609.04095"
vor_pdf_sha256: "68d02a4f51185c3dfc781b225465a38e43e05b34bece2288128eae9f160c4127"
arxiv_src_sha256: "34a7e118fc183e28a91154ae09fd2c752c5a6e5232925aaf47b3bf21a24ce73a"
license: "CC-BY (Creative Commons Attribution License, verified PDF p. 1)"
published: "2016-09-13"
area: "Temporal logic / CTL* / satisfiability / automata / complexity"
problem_type: "Exact complexity / YES-NO upper bound (2EXPTIME satisfiability)"
---

# 2EXPTIME Satisfiability for Full $\mathrm{Cycle}\text{-}\mathrm{CTL}^*$

## Exact Statement (Verbatim)

Source: Gaëlle Fontaine, Fabio Mogavero, Aniello Murano, Giuseppe Perelli, and Loredana Sorrentino, Cycle Detection in Computation Tree Logic, GandALF 2016, EPTCS 226, pp. 164-177, 2016; arXiv:1609.04095, Section 4 (compiled EPTCS p. 175, PDF p. 12; SectionIII.tex lines 440-444) (`doi:10.4204/EPTCS.226.12`; published `2016-09-13`; VoR PDF SHA-256 `68d02a4f51185c3dfc781b225465a38e43e05b34bece2288128eae9f160c4127`; arXiv eprint SHA-256 `34a7e118fc183e28a91154ae09fd2c752c5a6e5232925aaf47b3bf21a24ce73a`).

Context: Fontaine, Mogavero, Murano, Perelli, and Sorrentino introduce $\mathrm{Cycle}\text{-}\mathrm{CTL}^*$ extending $\mathrm{CTL}^*$ with existential and universal cycle quantifiers, show model checking is PSPACE-complete, and prove satisfiability of the existential-cycle fragment is 2EXPTIME-complete via simple-cycle automata. They explicitly leave open whether a 2EXPTIME satisfiability procedure exists for the full logic including universal cycle quantifiers. Authors verified from PDF p. 1 (all 5 authors; OpenAlex omits Loredana Sorrentino).

Verbatim excerpt:

> Unfortunately, the same idea cannot be exploited for the verification of the universal looping quantifiers $\mathrm{A}^{\circlearrowleft} \psi$, as we have to check the property $\psi$ on all cycle paths and not only on those that are simple. At the moment, it is left open whether a 2EXPTIME satisfiability procedure for the whole $\mathrm{CTL}^{\star}_{\circlearrowleft}$ logic exists.

*Note: Extracted verbatim from `SectionIII.tex:L440-L444` (matching compiled *EPTCS* **226** p. 175: `\cycA` expands to $\mathrm{A}^{\circlearrowleft}$, `\ExpTime` to `2EXPTIME`, and `\CTLSCD` to $\mathrm{CTL}^{\star}_{\circlearrowleft}$, denoted $\mathrm{C}_{\mathrm{A}}$ and $\mathrm{Cycle}\text{-}\mathrm{CTL}^*$ elsewhere in this note).*

## Gate 1 Novelty Receipt (`2027-01-01T15:22Z`, `0` OpenAlex credits)

- **Dedup (prior-record check):** No duplicate entries or matching prior resolutions found across prior screened records, index/results logs, external conjecture lists, or novelty watch records (`0` hits).
- **Citation counts (`0` OA `search=` credits; free single-DOI lookup verified `X-RateLimit-Credits-Used = 0`, `rem = 802`):** DOI HTTP `200`; OpenCitations v2 `doi:10.4204/EPTCS.226.12` = `0`; OpenAlex `cited_by_count` = `2`.
- **Follow-up / journal / thesis check:** Check Fontaine-Mogavero-Murano-Perelli-Sorrentino journal version and follow-ups (2017-2026, e.g., *I&C*, *LMCS*, *TOCL*, *GandALF*, *LICS*, *CONCUR*) on Cycle-CTL* / CTL* with cycle quantifiers.

## Status Update (`2027-01-01T16:21Z`)

- **`status: reported`:** Full `Cycle-CTL*` satisfiability is `2EXPTIME`-complete (improving the `3EXPTIME` bound reported in GandALF 2016 and *I&C* **262**:265–279, 2018, `doi:10.1016/j.ic.2018.09.007`). See `PROOF.md` and `verify.py` (SHA-256 prefix `4936c52e`, `8579` AST nodes, `RC=0`). All 5 authors verified from PDF p. 1 (including 5th author Loredana Sorrentino).

## Initial Tractability Note

- HIGH_SIGNAL (`10y`, EPTCS GandALF 2016, `OCv2=0/OA=2`). Super crisp complexity question: check first if full $\mathrm{Cycle}\text{-}\mathrm{CTL}^*$ satisfiability is even decidable / `2EXPTIME`-complete (or `3EXPTIME`-hard / undecidable!) because universal cycle quantification over *non-simple* cycles interacts with tree-like unwindings (can a finite formula force unboundedly many cycle visits or encode a counter/grid, or collapse to simple+figure-8 cycles?)!
