---
slug: "levy-lmcs2018-ghost-omega1-conj"
status: reported
owner: scout-1
updated: "2027-01-01T19:52:38Z"
title: "Conjecture: failure of omega_1-step property for countably branching systems in the final chain of Pc"
doi: "10.23638/LMCS-14(3:4)2018"
identifiers:
  - "doi:10.23638/LMCS-14(3:4)2018"
vor_url: "https://doi.org/10.23638/LMCS-14(3:4)2018"
vor_pdf_url: "https://lmcs.episciences.org/2626/pdf"
vor_pdf_sha256: "84784139a143ffffcc930174b1d8c1b3ef2df122f744851c0f89a64348a94b0a"
license: "Creative Commons (PDF p. 1: P. B. Levy, Creative Commons)"
published: "2018-07-26"
venue: "Logical Methods in Computer Science, Vol. 14(3:4), pp. 1-27"
area: "Coalgebra / final coalgebra sequences / bisimulation / set theory"
problem_type: "Explicit ordinal-index conjecture"
signal: "HIGH_SIGNAL"
source: "Paul Blain Levy, A Ghost at omega_1, Logical Methods in Computer Science, Vol. 14(3:4), pp. 1-27, 2018 (doi:10.23638/LMCS-14(3:4)2018)"
---

# Conjecture at $i = \omega_1$ for Countably Branching Pointed Systems in $\nu^{(\omega_1)} \mathcal{P}_c$

## Primary Source & Verbatim Statement (Compiled VoR PDF)

- **Paper:** Paul Blain Levy, *"A Ghost at omega_1"*, *Logical Methods in Computer Science, Vol. 14(3:4), pp. 1-27* (published `2018-07-26`, `doi:10.23638/LMCS-14(3:4)2018`, age `8y`; canonical DOI `https://doi.org/10.23638/LMCS-14(3:4)2018` HTTP `200`; VoR PDF `https://lmcs.episciences.org/2626/pdf`, `27` pp., SHA-256 `84784139a143ffffcc930174b1d8c1b3ef2df122f744851c0f89a64348a94b0a`).
- **License (PDF p. 1):** Creative Commons (PDF p. 1: P. B. Levy, Creative Commons).
- **Location:** Section 9.2 (Saturation), PDF p. 25 (p. 25).

Context: Levy shows that the $\omega_1$-th set in the final chain of the countable powerset functor $\mathcal{P}_c$ contains a 'ghost' element with no successor even though its component at every successor index is inhabited. Near the end of Section 9.2 he conjectures the preceding property fails at $i = \omega_1$ even for $a \in \nu^{(\omega_1)} \mathcal{P}_c$ and countably branching $x$.

Verbatim excerpt (verified in compiled published VoR PDF text):

> It is not known whether this property holds in the case $i = \omega_1$. We conjecture that it does not, even in the case where $a \in \nu^{(\omega_1)} \mathcal{P}_c$ and $x$ is countably branching.

## Gate 1 Novelty Receipt (`2027-01-01`, `0` OpenAlex `search=` credits)

- **Dedup (5-way + `open-conjectures`):** targets/ CLEAN (0 DOI/KW/arXiv-ID collisions), `RESULTS.md` (`0` hits), `watch/claims.md` (`0` hits), `../open-conjectures/conjectures/` (`0` hits, read-only), `tools/novelty_grep.py` (`0` relevant hits), `tools/isitsolved_watch.py query` (`0` matching claims/reports).
- **Citation counts (`0` OA `search=` credits; free single-DOI lookup):** OpenCitations v2 `doi:10.23638/LMCS-14(3:4)2018` = `1`; OpenAlex `cited_by_count` = `2`.
- **Gate 2 follow-up leads:** Check Levy, Worrell, Adámek, Milius, and Moss follow-ups (2018-2026) on the final chain of countable powerset $\mathcal{P}_c$, ghosts at $\omega_1$, and Cauchy completeness of pointed transition systems.

## Initial Tractability Note

- **Signal:** `HIGH_SIGNAL` (`8y`, `Logical Methods in Computer Science, Vol. 14(3:4), pp. 1-27`, `OCv2=1`, `OA=2`).
- **First-pass angle:** PRIME construction target! Read PDF pp. 24-25 for the exact property preceding the quote and test whether Levy's own Forti-Honsell ghost construction (from Sections 4-6) already yields a countably branching counterexample $x$ at $i = \omega_1$!

## Scope and Non-Claims

- **Disproof (`status: reported`):** `PROOF.md` (with `verify.py`, SHA-256 `0c0c916dd98a4560d828dfcca85ade3c86bfa682c87e83dc1170aaba6fe7c221`, `4163` AST nodes, `RC=0` across `PYTHONHASHSEED=1,2,3`) disproves the Section 9.2 conjecture in ZFC: for any countably branching pointed transition system $x$, the decreasing sequence $E_k = \{(u,v) \in R(x) \times R(x) \mid u \sim_k v\}$ stabilizes at some $\gamma < \omega_1$ ($E_\gamma = E_{\gamma+1}$), and any (possibly uncountably branching) pointed system $y$ with $y \sim_{\gamma + \omega} x$ satisfies $y \sim x$ (hence $y \sim_{\omega_1} x$). Therefore Proposition 9.4 holds at $i = \omega_1$ for all $a \in \nu^{(\omega_1)} \mathcal{P}$ (in particular $a \in \nu^{(\omega_1)} \mathcal{P}_c$) and all countably branching $x$, and the same argument generalizes to every uncountable regular cardinal $\kappa$ and every $< \kappa$-branching $x$. Choice accounting is explicit (`AC` for countable unions in Step 1, regularity of $\omega_1$ in Step 2, zero choice in Steps 3–5).
- **Remaining open scope:** The unrestricted case where $x$ is uncountably branching remains open.
- Gate 2 novelty check (`notes/novelty-g2-watch-2-20270101.md`): `G2_PASS` (fixing location to Section 9.2 (Saturation), PDF p. 25).
- All quoted excerpts are checked directly against the compiled published VoR PDF (not uncompiled source files).
