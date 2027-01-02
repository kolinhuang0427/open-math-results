---
slug: "barbanera-deliguoro-eptcs2014-skip-subbehav"
title: "Does strong server sub-behaviour imply skip-compliant server sub-behaviour?"
status: reported
owner: scout-2
created: "2027-01-01T15:22:00Z"
updated: "2027-01-02T03:05:04Z"
source: "Franco Barbanera and Ugo de'Liguoro, Loosening the notions of compliance and sub-behaviour in client/server systems, 7th Interaction and Concurrency Experience (ICE 2014), EPTCS 166, pp. 94-110, 2014; arXiv:1311.5802, Section 4, Remark 4.2 (p. 104)"
identifiers: ["doi:10.4204/EPTCS.166.10", "arXiv:1311.5802"]
doi: "10.4204/EPTCS.166.10"
arxiv: "1311.5802"
venue: "ICE 2014, EPTCS 166"
year: 2014
age_years: 12
citations_ocv2: 6
citations_oa: 8
signal: "HIGH_SIGNAL"
vor_url: "https://doi.org/10.4204/EPTCS.166.10"
vor_pdf_url: "https://arxiv.org/pdf/1311.5802"
vor_pdf_sha256: "af0f68548a44bb7f88bdc42e706091c4012ba7168c9410998b4ce66204d45b27"
arxiv_src_sha256: "f025f5b6d98a53db4d2a97474c8cc3a69fd24fb39561e1e1686a55b6f55c5c01"
license: "CC-BY (Creative Commons Attribution License, verified PDF p. 1)"
published: "2014-10-26"
area: "Concurrency / session types / client-server contracts / sub-behaviour"
problem_type: "Explicit YES/NO inclusion conjecture"
---

# Inclusion Between Standard and Skip-Compliant Server Sub-Behaviour Preorders

## Exact Statement (Verbatim)

Source: Franco Barbanera and Ugo de'Liguoro, Loosening the notions of compliance and sub-behaviour in client/server systems, 7th Interaction and Concurrency Experience (ICE 2014), EPTCS 166, pp. 94-110, 2014; arXiv:1311.5802, Section 4, Remark 4.2 (p. 104) (`doi:10.4204/EPTCS.166.10`; published `2014-10-26`; VoR PDF SHA-256 `af0f68548a44bb7f88bdc42e706091c4012ba7168c9410998b4ce66204d45b27`; arXiv eprint SHA-256 `f025f5b6d98a53db4d2a97474c8cc3a69fd24fb39561e1e1686a55b6f55c5c01`).

Context: Barbanera and de'Liguoro weaken client/server contract compliance from $\dashv$ to skip-compliance $\dashv_{\mathrm{skip}}$ (typeset $\dashv_{\mathrm{skp}}$ in the published VoR PDF; allowing clients to skip unneeded server outputs) and induce corresponding server sub-behaviour preorders $\preceq$ and $\preceq_{\mathrm{skip}}$ (typeset $\preceq_{\mathrm{skp}}$ in the VoR PDF). They show $\preceq_{\mathrm{skip}} \not\subseteq \preceq$ via $a \preceq_{\mathrm{skip}} \overline{c}.a$ and $a \not\preceq \overline{c}.a$, and explicitly conjecture the converse inclusion $\preceq \;\subseteq\; \preceq_{\mathrm{skip}}$ in Remark 4.2 (p. 104).

Verbatim excerpt:

> It is not difficult to check that $\preceq_{\mathrm{skip}} \not\subseteq \preceq$ by means of the following easy counterexample. We have that $a \preceq_{\mathrm{skip}} \overline{c}.a$. In fact all the possible skip-compliant clients of $a$ are $\{1, \overline{a}\}$, which are trivially also skip-compliant with the server $\overline{c}.a$ by skipping the action $\overline{c}$. Without the possibilty of skipping such an action, we have that $\overline{a}$ is not a client of $\overline{c}.a$ anymore, whereas it is still so of $a$. That is $a \not\preceq \overline{c}.a$.
> For what concern the opposite inclusion, we conjecture it to hold. Of course the proof would not be immediate. By Remark 2.10, we know that $\dashv \;\subset\; \dashv_{\mathrm{skip}}$, but this fact doesn't imply that $\preceq$ is included in $\preceq_{\mathrm{skip}}$, because $\sigma \preceq_{\mathrm{skip}} \sigma'$ depends on a negative occurrence of the hypothesis $\rho \dashv_{\mathrm{skip}} \sigma$.

*Note: Extracted verbatim from the compiled EPTCS 166 VoR PDF, Section 4, Remark 4.2, p. 104 (with `skp` written `skip` for readability; original spelling `possibilty`/`concern` preserved verbatim; Remark 2.10 appears on p. 100).*

## Candidate Status (`2027-01-01T15:58Z`)

- `status: candidate` — standalone [PROOF.md](PROOF.md) and pure-integer [verify.py](verify.py) (SHA-256 prefix `3b0bfbf3`, `702` lines, `23755` B, `5233` AST nodes, `0` `//` ops, `RC=0`) establish **YES** to $\preceq \;\subseteq\; \preceq_{\mathrm{skip}}$ over $\mathcal{S}$ (`SB`, finite and recursive), directly from the coinductive semantics, while exhibiting counterexamples refuting three flawed intermediate claims in the paper (Proposition 4.8 *Duals as minima*, p. 107; Lemma 4.7 transitivity-up-to-duality, p. 106; and the Definition 2.7 synchronization-trace slip, p. 99 / Definition 3.1(ii)(a) quantifier typo, p. 100).
