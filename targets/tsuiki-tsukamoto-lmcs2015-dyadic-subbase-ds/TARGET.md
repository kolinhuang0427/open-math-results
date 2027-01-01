---
slug: "tsuiki-tsukamoto-lmcs2015-dyadic-subbase-ds"
title: "Admissibility analogue of Proposition p:admDS for the non-bounded-complete domain D_S"
status: reported
owner: scout-2
created: "2027-01-01T16:35:00Z"
updated: "2027-01-01T20:21:34Z"
source: "Hideki Tsuiki and Yasuyuki Tsukamoto, Domain Representations Induced by Dyadic Subbases, LMCS 11(1:17), pp. 1-19, 2015; arXiv:1401.1393, Section 4 (0revise6.tex lines 1037-1070)"
identifiers: ["doi:10.2168/LMCS-11(1:17)2015", "arXiv:1401.1393"]
doi: "10.2168/LMCS-11(1:17)2015"
arxiv: "1401.1393"
venue: "LMCS 11(1:17) 2015"
year: 2015
age_years: 11
citations_ocv2: 1
citations_oa: 4
signal: "HIGH_SIGNAL"
vor_url: "https://doi.org/10.2168/LMCS-11(1:17)2015"
vor_pdf_url: "https://arxiv.org/pdf/1401.1393"
vor_pdf_sha256: "fa29ac0a62c2273151ee87ed69b03b1525bcc38165da65bd36bf05f3cd6dc8eb"
arxiv_src_sha256: "f8944ef1b6a310b512b6aa411dcfc50b66d329acfc50d6ef83e844688776bae6"
license: "Creative Commons (verified PDF p. 1)"
published: "2015-03-31"
area: "Domain theory / computable analysis / topology"
problem_type: "Open question (admissibility of domain representations)"
---

# Admissibility analogue of Proposition p:admDS for the non-bounded-complete domain D_S

## Exact Statement (Verbatim)

Source: Hideki Tsuiki and Yasuyuki Tsukamoto, Domain Representations Induced by Dyadic Subbases, LMCS 11(1:17), pp. 1-19, 2015; arXiv:1401.1393, Section 4 (0revise6.tex lines 1037-1070) (`doi:10.2168/LMCS-11(1:17)2015`; published `2015-03-31`; arXiv PDF SHA-256 `fa29ac0a62c2273151ee87ed69b03b1525bcc38165da65bd36bf05f3cd6dc8eb`; arXiv eprint SHA-256 `f8944ef1b6a310b512b6aa411dcfc50b66d329acfc50d6ef83e844688776bae6`).

Context: Tsuiki and Tsukamoto associate to every dyadic subbase $S$ of a topological space $X$ two subdomains of $\mathbb{T}^\omega$: a bounded-complete domain $\widehat{D}_S$ and a smaller (generally non-bounded-complete) domain $D_S$. Proposition `p:admDS` proves that $(\widehat{D}_S, \widetilde{X}, \varphi_S^{-1})$ is admissible for any dyadic subbase $S$, and $(\widehat{D}_S, \uparrow\widetilde{X}, \rho_S)$ is admissible for any proper dyadic subbase $S$ of a regular space $X$. They leave open whether the same holds for $D_S$. Authors, title, venue, date, and license footer verified visually from PDF p. 1.

Verbatim excerpt:

> As Example 4.6 shows, $D_S$ is not bounded complete in general. It is left open whether the results corresponding to Proposition 4.5 hold for $D_S$.

*Note: Rendered with compiled PDF numbering (`Example 4.6`, `Proposition 4.5` on p. 11), corresponding to labels `e:2` and `p:admDS` in `0revise6.tex:L1068-L1070` (where Proposition `p:admDS` at `L1037-L1047` states admissibility of $(\widehat{D}_S, \widetilde{X}, \varphi_S^{-1})$ and, for proper $S$ on regular $X$, $(\widehat{D}_S, \uparrow\widetilde{X}, \rho_S)$).*

## Gate 1 Novelty Receipt (`2027-01-01T16:35Z`, `0` OpenAlex credits)

- **Dedup (prior-record check):** No duplicate entries or matching prior resolutions found for `arXiv:1401.1393` across prior screened records, index/results logs, external conjecture lists, or resolved reports (`0` hits).
- **Citation counts (`0` OA `search=` credits; single-DOI lookup verified `X-RateLimit-Credits-Used = 0`):** DOI HTTP `200`; OpenCitations v2 `doi:10.2168/LMCS-11(1:17)2015` = `1`; OpenAlex `cited_by_count` = `4`.
- **Follow-up / journal / thesis check (G2 flag):** Check Hideki Tsuiki / Yasuyuki Tsukamoto / Matthias Schroder / Klaus Weihrauch / Vasco Brattka follow-ups (2015-2026) on dyadic subbases and $D_S$ domain representations (search_web clean on 2027-01-01).

## Initial Tractability Note

- HIGH_SIGNAL (11y, LMCS 11(1:17), OCv2=1/OA=4). Super crisp topological question! Notice the exact reduction proof for $\widehat{D}_S$ (`0revise6.tex:L1050-L1065`) only needs a continuous/computable retraction or quotient map from $\mathbb{T}^\omega$ (or a finite-space counterexample modifying Example `e:2`!). Test whether $D_S$ admits a continuous reduction directly or fails admissibility on a small quotient/non-bounded-complete space.

## Resolution Summary (`2027-01-01`)

- `status: reported` (Item (1) of Proposition 4.5 / `p:admDS`, p. 11 of *LMCS* VoR): standalone [PROOF.md](PROOF.md) and pure-integer [verify.py](verify.py) (SHA-256 prefix `dcfb2b93`, `4500` AST nodes, `RC=0`) refute Item (1) for $D_S$ (even for independent, proper $S^A$) using Example 5.6 ($A = P \cup \mathbb{N}^+$, $S^A$); Item (2) (regular $X$) remains open.
