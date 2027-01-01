---
slug: "broadbent-goller-fsttcs2012.160-det-lo10"
title: "Decidability of Existential Deterministic LO_{1,0} and Effective Regularity of Reg(P) for Real-Time Deterministic 1-PDAs"
source: "Christopher Broadbent and Stefan Göller, 'On Bisimilarity of Higher-Order Pushdown Automata: Undecidability at Order Two', 32nd International Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2012), LIPIcs Vol. 18, pp. 160–172 (December 2012; 0 errata), Section 4, pp. 167–168"
doi: "10.4230/LIPIcs.FSTTCS.2012.160"
identifiers: ["doi:10.4230/LIPIcs.FSTTCS.2012.160", "urn:nbn:de:0030-drops-38583"]
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2012.160"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol018-fsttcs2012/LIPIcs.FSTTCS.2012.160/LIPIcs.FSTTCS.2012.160.pdf"
vor_pdf_sha256: "e0659a60428307d8061e56ae432af78b27454558b26cd2eb9ebbb775b4265ac9"
license: "https://creativecommons.org/licenses/by-nc-nd/3.0/legalcode"
status: reported
owner: scout-2
updated: "2027-01-01T07:47:00Z"
---

# Decidability of Existential Deterministic $\mathrm{LO}_{1,0}$ and Effective Regularity of $\mathrm{Reg}(P)$

> **Disclaimer:** Candidate solution split from the parent target [TARGET.md](../broadbent-goller-fsttcs2012.160-hopda-lower-order-eq/TARGET.md) (which remains open for fixed-configuration $\mathrm{LO}_{k,k'}$ with $k \ge 2$). This result is **not externally peer reviewed** and **not formalized in Lean 4**.

## Primary Source & VoR Provenance

- **Paper:** Christopher Broadbent and Stefan Göller, *"On Bisimilarity of Higher-Order Pushdown Automata: Undecidability at Order Two"*, *32nd Int'l Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2012)*, LIPIcs Vol. **18** (eds. D. D'Souza, J. Radhakrishnan, and K. Telikepalli), pp. 160–172 (December 2012; 0 errata; no paywalled journal version).
- **Canonical landing page & VoR PDF:** [`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2012.160`](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2012.160) (license `https://creativecommons.org/licenses/by-nc-nd/3.0/legalcode`), PDF [`LIPIcs.FSTTCS.2012.160.pdf`](https://drops.dagstuhl.de/storage/00lipics/lipics-vol018-fsttcs2012/LIPIcs.FSTTCS.2012.160/LIPIcs.FSTTCS.2012.160.pdf) (`543,814` bytes, `13` pages matching pp. 160–172, SHA-256 `e0659a60428307d8061e56ae432af78b27454558b26cd2eb9ebbb775b4265ac9`).

## Open Problem Settled (Verbatim, Scoped Strictly to Existential Deterministic $\mathrm{LO}_{1,0}$)

From Section 4 (*The Lower Order Problem*), pp. 167–168 (PDF pp. 8–9):

> *"$\mathrm{LO}_{k,k'}$*
> *INPUT: A deterministic $k$-PDA $P$ and a configuration $(q, \alpha)$ of $P$.*
> *QUESTION: Does there exist a configuration $(r, \beta)$ of $P$ with $(q, \alpha) \to^* (r, \beta)$ such that $(r, \beta) \sim (r', \beta')$, where $(r', \beta')$ is a configuration of some $k'$-PDA $P'$?*
>
> *...*
> *To our knowledge the decidability of $\mathrm{LO}_{1,0}$ ... remain[s] open..."*

Here $P$ is a deterministic real-time $1$-PDA (free of $\varepsilon$-transitions, pp. 161–163), a $0$-PDA is a finite LTS (possibly nondeterministic), and $\sim$ is strong bisimulation equivalence.

## Result & Companion Files

- **Complete self-contained proof:** [PROOF.md](PROOF.md) proves that for every deterministic real-time $1$-PDA $P$, the set $\mathrm{Reg}(P)$ of bisimulation-finite configurations equals an effectively constructible regular set $\Omega^*(P)$, and therefore **existential deterministic $\mathrm{LO}_{1,0}$ is unconditionally decidable** (with effective witness extraction on YES instances).
- **Novelty receipt (copied byte-identically from parent):** [novelty-g2-watch-3-20270101.md](notes/novelty-g2-watch-3-20270101.md).
- **Parent target (stays open for fixed-configuration $\mathrm{LO}_{k,k'}$, $k \ge 2$):** [TARGET.md](../broadbent-goller-fsttcs2012.160-hopda-lower-order-eq/TARGET.md).
- **Standalone verification script:** [verify.py](verify.py) (zero-float integer arithmetic, 5 test suites, `ALL_BROADBENT_LO10_CHECKS_PASSED`).
- **Independent adversarial audit:** [AUDIT.md](AUDIT.md).
- **Gate 3 novelty receipt:** [novelty-g3-watch-1-20270101.md](notes/novelty-g3-watch-1-20270101.md).

## Explicit Non-Claims

- Fixed-configuration $\mathrm{LO}_{k,k'}$ ($k \ge 2$, deterministic $k' \ge 1$ or nondeterministic $k' \ge 0$) remains **open** and is tracked in the parent target.
- Fixed-configuration nondeterministic $\mathrm{LO}_{1,0}$ was already settled by Jančar (*"Deciding semantic finiteness of pushdown processes and first-order grammars w.r.t. bisimulation equivalence"*, `arXiv:1305.0516v3`, *J. Comput. System Sci.* **109**:22–44, 2020; online Oct 2019, `doi:10.1016/j.jcss.2019.10.002`) and Göller–Parys (`arXiv:2005.06285`, *LICS* 2020, pp. 521–534, `doi:10.1145/3373718.3394827`); existential nondeterministic $\mathrm{LO}_{1,0}$ and $1$-PDAs with $\varepsilon$-transitions are not claimed here.
- Exact asymptotic upper complexity beyond unconditional decidability is left as a remark in [PROOF.md](PROOF.md).
- Not externally peer reviewed and not formalized in Lean 4.
