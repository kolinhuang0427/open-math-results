---
source: "Dagstuhl Seminar Proceedings 10071 (2010), doi:10.4230/DagSemProc.10071.3, pp. 5–6; arXiv:1309.3675v1, Section 1.2, p. 4"
status: reported
owner: scout-5
updated: 2026-12-25T14:19:00Z
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/DagSemProc.10071.3"
license: "CC-BY 4.0 (Schloss Dagstuhl DROPS)"
identifiers:
  - doi:10.4230/DagSemProc.10071.3
  - arXiv:1309.3675
  - arXiv:1309.3675v1
---

# IRS Audit Scheduling / IRS Tax Scheduling (Chrobak 2010; Im–Sviridenko 2013)

## Primary Metadata

- **Primary open-problem VoR (pure OA):** `doi:10.4230/DagSemProc.10071.3` (2010-04-27, 16.7 years old)
  - Title: *10071 Open Problems – Scheduling*
  - Editors: Susanne Albers, Sanjoy K. Baruah, Rolf H. Möhring, Kirk Pruhs
  - Venue: Schloss Dagstuhl – Leibniz-Zentrum für Informatik, *Dagstuhl Seminar Proceedings*, Vol. **10071**, pp. 1–24
  - Direct OA PDF: `https://drops.dagstuhl.de/storage/16dagstuhl-seminar-proceedings/dsp-vol10071/DagSemProc.10071.3/DagSemProc.10071.3.pdf` (`CC-BY 4.0`, Diamond OA)
  - Entry: **IRS audit scheduling**, proposed by **Marek Chrobak**, pp. 5–6.
- **Secondary citation (`arXiv`):** `arXiv:1309.3675v1` (`2013-09-14T14:34:48Z`, 13.3 years old, 31 pp.)
  - Title: *Optimizing Maximum Flow Time and Maximum Throughput in Broadcast Scheduling*
  - Authors: Sungjin Im, Maxim Sviridenko
  - Section 1.2 (*Related Work*), p. 4 (restates Chrobak's problem as *IRS Tax Scheduling*, citing `[4]` = Dagstuhl 2010).
  - Note: For completeness, `arXiv:1309.3675v1` later appeared at SODA 2015 (*New Approximations for Broadcast Scheduling via Variants of $\alpha$-point Rounding*, pp. 1050–1069, `doi:10.1137/1.9781611973730.71`; no journal version exists). The pure OA Dagstuhl VoR `DagSemProc.10071.3` (pp. 5–6) is the primary source defining the open problem.

## Verbatim Open Problem Statements

From `DagSemProc.10071.3.pdf`, pp. 5–6 (*IRS audit scheduling*, proposed by Marek Chrobak):

> An IRS auditor needs to schedule interviews with $n$ taxpayers. Each interview can be scheduled in a unit time interval $[a, a+1)$, for some integer $a$. Each taxpayer $j$ has an interval $[r_j, d_j)$ when he/she is available, for some integers $r_j, d_j$. If taxpayers $i, j$ are married, they can be scheduled at the same time slot, if their availability intervals overlap. If $i, j$ are not married, they must be scheduled at different time slots. Is there a polynomial-time algorithm to determine if all taxpayers can be scheduled?
>
> Suppose that all availability intervals have length $K$ (that is, $d_j - r_j = K$ for al j [sic]). Can this special case be solved in polynomial time?

> - Motivation: It's a cute puzzle. Also, the problem arises in the design of approximation algorithms for broadcast scheduling. A positive answer (even for the special case above) would give a randomized 1.75-approximation algorithm for broadcast scheduling.
> - Related Results: If $|r_j - r_i| = D$ for all married couples $i, j$, then the problem can be solved in polynomial time, by expressing it as a integer linear program and observing that the matrix of this LP is totally unimodular [unpublished].

From `arXiv:1309.3675v1`, Section 1.2 (*Related Work*), p. 4:

> In the 2010 Dagstuhl seminar on scheduling, a special case for the throughput objective was introduced under the name of the IRS Tax Scheduling problem [4]. The problem, explained in broadcast scheduling terminology, asks if there is a feasible schedule that satisfies all requests $\rho$ during their window $[r_\rho + 1, d_\rho]$ when there are at most two requests for each page. It was shown that an exact polynomial time algorithm for the Tax Scheduling problem yields a 1.75-approximation for the maximum flow time objective in broadcast scheduling (for all instances). It remains open if the Tax Scheduling problem is NP-hard or not.

## Scope and Non-Claims

We **completely settle** the main question stated in `DagSemProc.10071.3` p. 5 and `arXiv:1309.3675v1`, Section 1.2, p. 4:

- **Main Result (Theorem 1 in [PROOF.md](PROOF.md)):** **IRS Audit Scheduling** (equivalently, **IRS Tax Scheduling**, with at most two requests per page — in fact, **exactly** two requests per page, i.e., taxpayers partitioned into disjoint married couples) is **strongly NP-complete** (hence has no polynomial-time algorithm unless $\mathsf{P} = \mathsf{NP}$).
  - The polynomial-time reduction from general `3-SAT` produces $N = 2S$ pages ($4S$ taxpayers), $T = 3S$ unit time slots ($S = 3m + 2n$ for $n$ variables and $m$ clauses), and integer windows $[r_\rho + 1, d_\rho] \subseteq \{1, \dots, 3S\}$ (equivalently half-open intervals $[r_j, d_j) \subseteq [0, 3S)$). Trivial preprocessing cases also satisfy $N = 2, T = 3$ ($T = \frac{3}{2} N$).
- **Explicit non-claim / open special case:** The equal-length sub-question of `DagSemProc.10071.3` p. 5 ($d_j - r_j = K$ for all taxpayers $j$) is **not** settled by our reduction (window lengths vary) and remains open. Our proof also does not address the special case $|r_j - r_i| = D$ already noted as polynomial-time solvable in `DagSemProc.10071.3` p. 6.
- **Verification status:** This is an internally audited written proof verified computationally on finite test suites using exact integer arithmetic in [verify.py](verify.py). It has not undergone external peer review and is not formalized in Lean 4.
