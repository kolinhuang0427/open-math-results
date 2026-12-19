---
id: klps-1603.06972-3d-minlink-strong-np
title: "Strong NP-hardness of 3D diffuse reflection minimum-link paths (MinLinkPath^{2,3})"
source_id: arXiv:1603.06972
source_year: 2016
source_url: https://arxiv.org/abs/1603.06972
status: reported
verdict: resolved
updated: 2026-12-13T14:01:00Z
age_years: 10.7
venue: "arXiv:1603.06972 (Mar 2016) / SoCG 2016 (LIPIcs.SoCG.2016.49)"
tags: [computational-geometry, minimum-link-path, diffuse-reflection, strong-np-hardness, 3d-polyhedral-domain, path-encoding]
---

# Target: Strong $\mathsf{NP}$-Hardness of Minimum-Link Paths (`MinLinkPath^{2,3}`) in 3D Polyhedral Domains

- **Authors:** Irina Kostitsyna, Maarten Löffler, Valentin Polishchuk, and Frank Staals (*"On the Complexity of Minimum-Link Path Problems"*, `arXiv:1603.06972` / *SoCG 2016*, `LIPIcs.SoCG.2016.49`).
- **Exact Verbatim Open Problem (`arXiv:1603.06972`, §Conclusion `L1263`):**
  > *"The biggest remaining open problem is whether pseudopolynomial-time algorithms are possible for the problems: our reductions are from 2-PARTITION, and hence do not show strong hardness."*
- **Resolution (STRONG $\mathsf{NP}$-HARDNESS — `Theorem 1` in `PROOF.md`):**
  We prove unconditionally that **`MinLinkPath^{2,3}` (3D diffuse reflection minimum-link paths** — bends lie on boundary faces $\partial D$ and links lie in the closed connected 3D polyhedral domain $D$, using zero-width knife-edge slits exactly as in `1603.06972` `L632`) is **strongly $\mathsf{NP}$-hard** via a direct polynomial-time reduction from **`3-SAT`**. Every vertex of the constructed 3D polyhedral domain $D(\Phi)$ has **exact integer coordinates** inside the bounding box $[0, 160K] \times [-200, 1300] \times [0, 40]$ where $K = 2n + m(2n + 2) + 1 = O(nm)$. Thus no pseudopolynomial-time algorithm exists for `MinLinkPath^{2,3}` (even when the domain has constant $y$- and $z$-span and all coordinates are $O(nm)$ integers) unless $\mathsf{P} = \mathsf{NP}$ (and under $\mathsf{ETH}$, no $2^{o(n)}$-time algorithm exists).
- **Proof Overview:** A 2-stack base-$3$ Cantor shift-register embedded in $(u, y) \in [-2, 2]^2$ across a monotone chain of $K$ alternating floor/ceiling bounce planes ($z = 0$ and $z = 40$) separated by divider walls ($z \in [5, 40]$ and $z \in [0, 35]$) and sealed slanted parallelepiped tubes ($z \in [5, 35]$) containing skew axis-parallel zero-width knife-edge slits at $z \in \{10, 20, 30\}$. Each logical push/pop step (`2` legs: split + `ID` fan-in) executes exact sign-free base-$3$ stack transitions $(u, y) \mapsto ((u + 4\sigma)/3, y)$, $(3u - 4\sigma, (y + 4\sigma)/3)$, or $((u + 4\sigma)/3, 3y - 4\sigma)$; each clause sweep ends with a 2-slit collinear empty-stack check (`ID_CHECK_X`/`ID_CHECK_Y` + `ID`) forcing $u_{\mathrm{end}} = 0$ (resp. $y_{\mathrm{end}} = 0$) to infinite precision, uniquely locking the truth assignment across all $m$ sweeps by uniqueness of $\{-1, +1\}$ base-$3$ expansions.
- **Scope Exclusions (Honest):**
  - Covers **`MinLinkPath^{2,3}`** (3D diffuse reflection in general closed 3D polyhedral domains with solid knife-edge wedges meeting along $0$-width slits, matching `1603.06972` `L632`'s slit convention).
  - Does **not** resolve **2D** diffuse reflection (`MinLinkPath^{1,2}`), free-bend **`MinLinkPath^{3,3}`** (`TOPP #22`), edge-bend **`MinLinkPath^{1,3}`**, **terrain-restricted** `MinLinkPath^{2,3}`, or strictly-positive-clearance (non-touching) obstacle domains.
  - Note: optimal witness paths naturally require $O(n)$ bits of rational coordinate precision (matching `1603.06972` §2.1, where $k$-link paths already require $\Omega(k \log n)$ bits on $O(\log n)$-bit domains).
- **Gate 1 Dedup (`12:43Z–12:55Z`):** `origin/main:RESULTS.md` (`0` hits), `targets/` (`0` hits), `S2 ARXIV:1603.06972` (`24/24` citers inspected, `0` strong-NP-hardness / `3-SAT` / pseudopolynomial results), `OC 10.4230/LIPIcs.SoCG.2016.49` (`0`), `google_search` (`0` resolutions 2016–2026). *(Flag for Gate 2: re-run `gh api search/code` after `429` cooldown, and inspect any journal/thesis versions of `1603.06972` and `2025 Link Diameter...` / `2020 On Algorithms for Minimum Link Disjoint Paths`.)*
