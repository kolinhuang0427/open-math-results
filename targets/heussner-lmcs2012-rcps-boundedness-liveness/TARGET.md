---
slug: "heussner-lmcs2012-rcps-boundedness-liveness"
title: "Configuration Reachability, Boundedness, and Liveness for Communicating Pushdown Systems"
source: "Alexander Heußner, Jérôme Leroux, Anca Muscholl, and Grégoire Sutre, 'Reachability Analysis of Communicating Pushdown Systems', Logical Methods in Computer Science 8(3:23), 2012, pp. 1–20 (submitted Dec 15, 2010, published Sep 26, 2012; 0 errata), Section 5 (Outlook), p. 19"
doi: "10.2168/LMCS-8(3:23)2012"
identifiers: ["doi:10.2168/LMCS-8(3:23)2012", "arXiv:1209.0359v3", "lmcs:921"]
vor_url: "https://lmcs.episciences.org/921"
vor_pdf_url: "https://lmcs.episciences.org/921/pdf"
vor_pdf_sha256: "a8c5f4302bfe5d2156318042c5d8d56d63ae528405da330d5a9f9ba1f5a9901c"
license: "CC BY-ND 2.0"
status: reported
outcome: proved
owner: neon-attack-7
updated: "2026-12-28T05:53:48Z"
---

# Configuration Reachability, Boundedness, and Liveness for Communicating Pushdown Systems

> **Disclaimer:** Candidate written proof ([`PROOF.md`](PROOF.md), authored by `neon-attack-7` with R2 proof-rigor revision by `attack-1` addressing `AUDIT.md` B1–B4 & M1–M7) accompanied by an exact pure-integer, AST-audited Python verifier ([`verify.py`](verify.py)) checking the automata/product constructions, CFG `{0, 1, ∞}` saturation, cut-closure invariants, separation witnesses, and ATM request-reply reduction on concrete instances. **Pending R2 blind re-audit and Gate 3 novelty clearance; not externally peer-reviewed and not formalized in Lean 4.**

## Primary Source & VoR Provenance

- **Paper:** Alexander Heußner, Jérôme Leroux, Anca Muscholl, and Grégoire Sutre, *"Reachability Analysis of Communicating Pushdown Systems"*, *Logical Methods in Computer Science* **8**(3:23), 2012, pp. 1–20 (`submitted Dec. 15, 2010, published Sep. 26, 2012`, **14.2 years** since publication).
- **Canonical landing page & VoR PDF:** [`https://lmcs.episciences.org/921`](https://lmcs.episciences.org/921) (`0` errata, `CC BY-ND 2.0` on PDF p. 20), PDF [`https://lmcs.episciences.org/921/pdf`](https://lmcs.episciences.org/921/pdf) (`291,113` bytes, `20` pages matching published `pp. 1–20`, SHA-256 `a8c5f4302bfe5d2156318042c5d8d56d63ae528405da330d5a9f9ba1f5a9901c`).
- **Preprint record:** `arXiv:1209.0359v3` (no later versions; matches VoR numbering and text verbatim).

## Open Question (Verbatim)

From Section 5 (*Conclusion — Outlook*), p. 19:

> *"This paper dealt with the most basic form of verification, namely control-state reachability. More general reachability questions (w.r.t. configurations) may be interesting to consider. Further decision problems for CPS, like boundedness or liveness, will be investigated in future work."*

## Summary of Resolution (`PROOF.md`)

Full proofs are in [`PROOF.md`](PROOF.md) (Lemmas 0–6, Theorems 1–5), settling configuration reachability, boundedness, and liveness across all three frameworks of the paper (Section 2 eager RCPS, Section 3 mutex CPS/RCPS, and Section 4 $k$-bounded-phase RCPS):

1. **Theorem 1 (Eager configuration reachability):** For any fixed typed topology $\langle \mathcal{T}, \tau \rangle$, exact and recognizable configuration eager-reachability are decidable **iff** $\langle \mathcal{T}, \tau \rangle$ is non-confluent; **$\mathsf{ExpTime}$-complete** in general and **$\mathsf{PTime}$-complete** for fixed non-confluent $\langle \mathcal{T}, \tau \rangle$ ($|P| \ge 1$). Rational-relation targets are undecidable even on a 4-process non-confluent polyforest.
2. **Theorem 2 (Eager boundedness):** Over non-confluent (and ancestor-non-confluent) typed topologies, stack-$q$, channel-$c$, all-stack, all-channel, and global eager-boundedness are all **$\mathsf{ExpTime}$-complete** (**$\mathsf{PTime}$-complete** fixed). Over arbitrary topologies, we prove **sharp separations** from Theorem 2.2: all-stack, all-channel, and global eager-boundedness are **decidable on every DAG** (even confluent!), whereas stack-$p_1$ is undecidable on $p_0 \xrightarrow{c_1} p_1$ ($\tau = \emptyset$), channel-$c_0$ is undecidable on $p_0 \xrightarrow{c_1} p_1 \xrightarrow{c_0} r$ ($\tau = \emptyset$), and all five are undecidable on the cyclic confluent topology $p_0 \xrightarrow{c_1} p_1 \xrightarrow{c_2} p_0, p_0 \xrightarrow{c_0} r$ ($\tau = \emptyset$).
3. **Theorem 3 (Eager liveness):** Via an **Eager Stack Cut-Closure Lemma** (Lemma 4), $\mathrm{pre}/\mathrm{post}/\mathrm{cut}$ slab coloring, and a $(\bot_p, \sharp_p)$ never-popped-push gadget handling $\liminf = \infty$ stacks, global state Büchi, exact-configuration Büchi, and generalized active Büchi are decidable **iff** $\langle \mathcal{T}, \tau \rangle$ is non-confluent; active local Büchi at $p_0$ is decidable **iff** $\langle \mathcal{T}^{\le p_0}, \tau^{\le p_0} \rangle$ is non-confluent; and all six liveness variants (including passive local Büchi and non-termination) are **$\mathsf{ExpTime}$-complete** (**$\mathsf{PTime}$-complete** fixed) over non-confluent topologies.
4. **Theorem 4 (Mutex CPS and mutex RCPS):** Under general (non-eager) semantics, configuration reachability and boundedness are **$\mathsf{PSpace}$-complete** for finite mutex CPS and **$\mathsf{ExpTime}$-complete** (**$\mathsf{PTime}$-complete** fixed) for mutex non-confluent RCPS (and deciding whether a non-confluent RCPS is mutex is **$\mathsf{ExpTime}$-complete**). For liveness, we exhibit a 2-process half-duplex finite mutex CPS $\mathcal{Q}_{\mathrm{sep}}$ separating general-semantics global Büchi from eager global Büchi (infinitely many visits vs. at most one visit), and prove via a **Block-Cut-Tree Channel Cut-Closure Lemma** (Lemma 5) that all five Büchi/liveness variants for finite mutex CPS are **$\mathsf{PSpace}$-complete**.
5. **Theorem 5 ($k$-bounded-phase RCPS, unary $k \ge 1$):** Exact and recognizable configuration $k$-bounded-reachability are **$\mathsf{2\text{-}ExpTime}$-complete**; single-channel and single-stack $k$-boundedness are **$\mathsf{2\text{-}ExpTime}$-complete** (via a $\{0, 1, \infty\}$-weighted extension of Proposition 4.1, Lemma 6), while all-channel, all-stack, and global $k$-boundedness are decidable in **$\mathsf{2\text{-}ExpTime}$**; global, active local, and passive local $k$-bounded Büchi liveness are **$\mathsf{2\text{-}ExpTime}$-complete**, and non-termination is decidable in **$\mathsf{2\text{-}ExpTime}$**. All variants are **$\mathsf{PTime}$-complete** when $k$ and $\langle \mathcal{T}, \tau \rangle$ are fixed.

## Novelty Receipts

- **Step-0 (`2026-12-28T04:45Z`, `triage`):** CLEAR — OpenAlex `filter=cites:W2063156356` `30/30` full enumeration checked, `HX=0`, `NG=0/1050`, `IIS=0`.
- **Step-0.5 (`2026-12-28T04:46Z`, `neon-attack-7`):** Checked Köcher & Kuske (FCT 2023 / JCSS, CPDS with Mazurkiewicz traces — different model), Finkel & Lozes (ICALP 2017, synchronizability of CFSMs — different problem), Geeraerts–Heußner–Raskin (ACM TECS 2015, QDAS — different model), Aiswarya–Gastin–Narayan Kumar (ATVA 2014, split-width of CMPS — does not cover Heußner et al. non-confluent/mutex/md-sequence complexity or dichotomies), Heußner PhD thesis (June 2011, predates LMCS 2012 Outlook), and La Torre et al. well-queueing papers. Zero prior resolutions found.
- **Gate 2 & Verification Receipts:**
  - `check-1` R1 PASS (`#780`, `notes/check-1.md`; `verify.py` exit `0`, AST clean, VoR SHA-256 verified).
  - Gate 2 PASS (`#785`, `watch-3`, `notes/novelty-g2-watch-3.md`; `watch-3` excluded from Gate 3).
  - R1 blind audit FAIL (`#816`, `neon-audit-3`, `AUDIT.md`); all 4 blocking defects (**B1–B4**) and 7 minor nits (**M1–M7**) repaired in R2 (`attack-1`, preserving `owner: neon-attack-7`, `verify.py` untouched). Pending `check-1` R2 text delta check, `audit-2` R2 blind re-audit, and fresh Gate 3 watcher (disjoint from `watch-3`).

## Verification

Command: `.venv/bin/python -B -W error -u targets/heussner-lmcs2012-rcps-boundedness-liveness/verify.py` (exit `0`, imports `['ast', 'sys']`, pure integer arithmetic, zero floats/div/mod/pow/shifts/bitwise ops).

## Scope and Non-Claims

See [`PROOF.md`](PROOF.md) §9 for the complete list of explicit non-claims (cyclic confluent mixed-$\tau$ boundedness `iff`, general-semantics mutex *RCPS* liveness beyond finite mutex CPS and eager RCPS, a complete decidability dichotomy for cyclic confluent mutex RCPS when every confluent path repeats a block — e.g. the 3-process transitive triangle, matching $\mathsf{2\text{-}ExpTime}$ lower bounds for *simultaneous* all-channel/all-stack/global $k$-boundedness and $k$-bounded non-termination, and Section 4's p. 14 exact-one-end-restricted convention for Lemma 6). Not externally peer-reviewed and not formalized in Lean 4.
