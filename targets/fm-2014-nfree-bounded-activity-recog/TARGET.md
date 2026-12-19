---
id: fm-2014-nfree-bounded-activity-recog
title: "Can N-Free Orders of Bounded Activity Be Recognized in Polynomial Time?"
status: reported
owner: attack-d-1
created: 2026-12-14T10:27:00Z
updated: 2026-12-14T18:49:00Z
source_id: FM15-arXiv1311.1612
source_year: 2013
venue: "Stefan Felsner & Thibault Manneville, 'Linear Extensions of N-free Orders', Order 32(2):147–155 (2015), doi:10.1007/s11083-014-9321-0, arXiv:1311.1612v1 (Nov. 7, 2013)"
age_years: 13.1
identifiers:
  - N-free orders bounded activity
  - Felsner Manneville 2015
  - arXiv:1311.1612
  - 10.1007/s11083-014-9321-0
  - arc diagram spread activity
---

# `fm-2014-nfree-bounded-activity-recog` — Polynomial-Time Recognition of `N`-Free Orders of Bounded Activity

## Primary Source & Verbatim Open Question

From Stefan Felsner & Thibault Manneville, *"Linear Extensions of N-free Orders"*, *Order* **32**(2):147–155 (2015), `doi:10.1007/s11083-014-9321-0`, `arXiv:1311.1612v1` (Nov. 7, 2013, `n-free.tex` L629–636, **13.1 yrs open**):
> *"We have shown that the number of linear extensions of N-free orders of bounded activity can be computed in polynomial time. It would be interesting to understand the class of N-free orders of bounded activity better. Is membership in this class testable in polynomial time? Are there simple additional sufficient conditions or necessary conditions for membership in this class?"*

*(An $N$-free order $P$ is a finite poset whose Hasse diagram avoids the induced $4$-element $N$ cover pattern; equivalently it is the line digraph of a unique minimal two-terminal **arc diagram** $A(P) = (V, E)$ with unique source $\hat{0}$ and unique sink $\hat{1}$ [Habib–Jegou 1985; Sysło 1984]. Note `N`-free orders strictly generalize series-parallel orders. Felsner–Manneville show `#LE(P)` is computable in $O(n^{k+1})$ given a linear extension of activity $\le k$, and ask whether recognizing $\alpha(P) \le k$ is in `P`!)*

## Context & Pro Attack Angle
- Note **`#LE`** for fixed activity $k$ takes $O(n^{k+1})$ **given** a bounded-activity linear extension / arc-diagram ordering; recognizing whether an $N$-free poset admits an ordering of activity/spread $\le k$ is an exact **DAG layout width** problem (analogous to `cutwidth` / `bandwidth` / `directed pathwidth` on the unique minimal arc diagram $A(P)$!).
- Check `A(P)`'s exact relationship to `directed pathwidth` / `vertex separation` / `spread` (`max_{x} (|p| - |q|)`) — for fixed $k$, `directed cutwidth`/`spread <= k` may be `XP(k)`/`FPT(k)` via DP, while unbounded $k$ (given `(P, k)`) may be `NP`-complete (`Cutwidth`/`Bandwidth` reduction!).

## Gate 1 Novelty Receipt (`2026-12-14T10:23Z–10:27Z`)
- Untruncated `origin/main:RESULTS.md`: **`0` hits**.
- `targets/`: **`0` matching dirs**.
- `watch/snapshots/hexagonmath/works.json` & `isitsolved`: **`0` hits**.
- `Okidoki9903/unsolved-science` (`gh api`): **`0` PRs**.
- `google_search` (`2015–2026`): **`0` resolutions** of bounded-activity `N`-free order recognition.
- **Gate 2 flags:** Pull exact journal publication details (`Order` / `IWOCA` / `STACS` 2014–2015) and exact definition of `activity` vs `spread` from `n-free.pdf` + check `S2`/`OC` citers of Felsner–Manneville 2014.
