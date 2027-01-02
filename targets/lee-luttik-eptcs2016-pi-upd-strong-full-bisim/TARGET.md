---
title: "Unique parallel decomposition for the finite pi-calculus under strong full bisimilarity"
source: "Matias David Lee and Bas Luttik, Unique Parallel Decomposition for the pi-calculus, EXPRESS/SOS 2016, EPTCS 222, pp. 45-59, 2016; arXiv:1608.03128, Section 6 'Final Remarks' (p. 58)"
status: reported
owner: scout-2
updated: "2027-01-02T03:15:35Z"
identifiers: ["doi:10.4204/EPTCS.222.4", "arXiv:1608.03128"]
doi: "10.4204/EPTCS.222.4"
vor_url: "https://doi.org/10.4204/EPTCS.222.4"
vor_pdf_url: "https://arxiv.org/pdf/1608.03128"
vor_pdf_sha256: "8f717d120c7c7f87068ed69bbec3b6f12c36d2251494dd78c47d8e966f0353d6"
arxiv_src_sha256: "6a0cf0aa7f5d09a6d89ed2be1aabc56d8a268fc2dd43dbe8032a60e1b118235d"
license: "Author copyright, EPTCS non-exclusive open-access distribution (no CC badge on PDF p. 1/p. 15)"
published: "2016-08-09"
area: "Concurrency theory / process calculi / bisimilarity"
problem_type: "YES/NO unique parallel decomposition (UPD) theorem vs counterexample"
---

# Unique Parallel Decomposition for Finite $\pi$-Calculus Under Strong Full Bisimilarity

## Exact Statement (Verbatim)

Source: Matias David Lee and Bas Luttik, Unique Parallel Decomposition for the pi-calculus, EXPRESS/SOS 2016, EPTCS 222, pp. 45-59, 2016; arXiv:1608.03128, Section 6 'Final Remarks', p. 58 (`doi:10.4204/EPTCS.222.4`; published `2016-08-09`; VoR PDF SHA-256 `8f717d120c7c7f87068ed69bbec3b6f12c36d2251494dd78c47d8e966f0353d6`; arXiv eprint SHA-256 `6a0cf0aa7f5d09a6d89ed2be1aabc56d8a268fc2dd43dbe8032a60e1b118235d`).

Context: The authors prove unique parallel decomposition (UPD) — every finite $\pi$-calculus process decomposes uniquely (up to equivalence and permutation) into parallel-indecomposable components — modulo both strong bisimilarity $\sim$ and weak bisimilarity, via Luttik–van Oostrom decomposition orders. They explicitly leave open whether UPD holds for the finite $\pi$-calculus modulo *strong full bisimilarity* $\sim^c$ (defined by $P \sim^c Q$ iff $P\sigma \sim Q\sigma$ for all name substitutions $\sigma$), which is a full congruence. Note that in the asynchronous $\pi$-calculus, $\sim$ and $\sim^c$ coincide.

Verbatim excerpt:

> An open question that leaves this paper is related with UPD of the $\pi$-calculus w.r.t. strong full bisimilarity [20].
> Strong full bisimilarity is a stronger notion of bisimulation that is a congruence for all constructs 
> of the $\pi$-calculus.
> We have tried to apply the abstract technique in this setting so far without success. 
> When we tried to repeat the result in Section 4, taking into account 
> the universal quantification in the definition of strong full bisimilarity,
> a problem arose when we wanted to prove that the order is a decomposition order.
> Particularly, we were not able to prove that the order is strict compatible. 
> Notice that this problem is not present in the asynchronous $\pi$-calculus [20],
> a well-known fragment of the $\pi$-calculus, 
> because (strong) bisimilarity and (strong) full bisimilarity coincide.

*Note: Extracted verbatim from the compiled EPTCS 222 VoR PDF, Section 6, p. 58 (citation `[20]` is Sangiorgi and Walker 2001, p. 59).*

## Resolution Summary (`2027-01-01`, `candidate`)

- **Scope:** Negative (**NO**) — unique parallel decomposition (UPD) fails for the finite (replication-free) $\pi$-calculus of Lee and Luttik (Section 3, Definition 5, p. 48, with match operator $[x=y]\pi$) modulo strong full bisimilarity $\sim^c$, as well as late strong full bisimilarity $\sim_\ell^c$ and open strong bisimilarity $\sim_o$.
- **Artifacts:** [PROOF.md](PROOF.md) and pure-integer verifier [verify.py](verify.py) (SHA-256 prefix `c7f707e5`, `612` lines, `21776` B, `5363` AST nodes, `0` `//` ops, `RC=0`).
