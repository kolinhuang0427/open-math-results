---
slug: "hong-dmtcs359-online-specialization-poset"
title: "Competitive Ratio of the Online Specialization Problem on General Partial Orders"
source: "Edwin S. Hong, 'The Online Specialization Problem', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 8 (2006), pp. 97–120 (p. 120 blank; received Sep 2004, revised Apr 2005, accepted Mar 2006; 0 errata), Section 6 (Conclusion), p. 118"
doi: "10.46298/dmtcs.359"
identifiers: ["doi:10.46298/dmtcs.359", "hal:hal-00961104", "dmtcs:359"]
vor_url: "https://dmtcs.episciences.org/articles/359"
vor_pdf_url: "https://dmtcs.episciences.org/articles/359/download"
vor_pdf_sha256: "b0902da1678eac8a2ad03049834d99d36b9ed626fc8cdb9b359355a1207b15f5"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
reported_utc: "2026-12-29T01:12Z"
owner: scout-5
updated: "2026-12-29T00:55:00Z"
---

# Competitive Ratio of the Online Specialization Problem on General Partial Orders

*(Ownership transferred from `scout-4` to `scout-5` per `#1158`.)*

## Primary Source & Open Direction

- **Paper:** Edwin S. Hong, *"The Online Specialization Problem"*, *DMTCS* Vol. **8** (2006), pp. 97–120 (`doi:10.46298/dmtcs.359`, `hal-00961104v1`, **20.8 years** since acceptance).
- **Verbatim (Section 6, p. 118 / PDF p. 22):**
  > *"There are many ways to improve our current model. The most obvious one is to eliminate the restriction on the partial ordering."*
- **Model (Section 2.1, p. 101):** Finite method set $F$ ($|F| = n$) with partial order $\prec$, setup costs $c : F \to [0,\infty)$, processing costs $p : F \to (0,\infty)$, online sequence $\sigma = (I_1, \dots, I_T)$ with $\mathrm{lev}(I_t) \in F$; each $I_t$ may be served by any created $g \preceq \mathrm{lev}(I_t)$. Hong proved tight $\Theta(\log n)$ deterministic competitiveness for monotone linearly ordered posets (Theorems 2.1 & 2.2).

## Settlement Summary (See [PROOF.md](PROOF.md))

Asymptotic characterization of the deterministic competitive ratio across both general posets (up to the $O(\log\log n)$ gap inherited from deterministic online set cover) and *monotone* rooted trees/forests (tight $\Theta(\log n)$):

1. **Theorem 1 (General posets — upper bound, self-contained):** Deterministic online primal-dual + exponential-potential rounding algorithm `GPOSA` achieves competitive ratio $\le 1 + 4\ln(n+1) + 8\ln(n+1)(8\ln(2n) + 2\ln 2) \le 64\ln^2(2n) + 20\ln(2n) + 1 = O(\log^2 n)$ for *all* finite posets (no monotonicity required, arbitrary $c \ge 0, p > 0$, arbitrary sequence length $T$).
2. **Theorem 2 (General posets — lower bound):** Exact embedding of unweighted online set cover into strictly monotone height-3 posets of size $n = 1 + m + r$ (preserving deterministic ratio up to $5/6$, capped at $n/2$), yielding $\Omega(\log^2 n / \log\log n)$ via Alon–Awerbuch–Azar–Buchbinder–Naor (*SIAM J. Comput.* **39**(2):361–370, 2009). (Any improvement to the deterministic online set cover lower bound immediately sharpens this bound by the same factor.)
3. **Theorem 3 (Monotone rooted trees & forests — tight $\Theta(\log n)$, self-contained):** Deterministic centroid-subtree algorithm `TMLSA` (using a corrected 4-threshold subroutine `ESA_4` fixing the subtle `eq. (4)` / `k*=1` gaps in Hong's `ESA` analysis) achieves competitive ratio $\le 15 + 13\lfloor\log_2 n\rfloor \le 16 + 14\log_2 n = O(\log n)$, matching Hong's $\Omega(\log n)$ chain lower bound up to constants.

## Related Work & Explicit Non-Claims

- **Closely related prior art (see [PROOF.md](PROOF.md) §5.1):** Online non-metric facility location (Alon et al., *ACM TALG* **2**(4):640–660, 2006; Bienkowski, Feldkord, and Schmidt, *STACS 2021*, `arXiv:2007.07025v2`, giving deterministic $O(\log |F|(\log |C| + \log\log |F|))$ for distinct active clients $A \subseteq C$, where a naive reduction of repeated arrivals depends on sequence length $T$ rather than $n$ and gives no $\Theta(\log n)$ tree bound), and Korman (M.Sc. thesis, 2004, conditional $\Omega(\log m \log r)$ lower bound for poly-time online set cover under $\mathrm{NP} \not\subseteq \mathrm{BPP}$).
- **Non-claims (see [PROOF.md](PROOF.md) §5.2):**
  - Unconditionally closing the remaining $O(\log\log n)$ gap on general posets (reduces to deterministic online set cover).
  - Non-monotone rooted trees/forests (covered only by Theorem 1's $O(\log^2 n)$ bound).
  - Randomized competitive ratios, formal polynomial-time bit-complexity / discretization of `GPOSA` (proved in the exact real-arithmetic online model), or Hong's alternative Section 6 models (statistical arrivals, expiring/bounded-memory methods).
  - Mechanized proof-assistant verification or external peer review (written proof with exact rational computational checks).

## Gate 1 Novelty Receipt (`2026-12-28T11:17:23Z`)

- `tools/novelty_grep.py "online specialization"`: `0` lines across `0/1088` files.
- `tools/novelty_grep.py "dmtcs.359"`: `0` lines across `0/1088` files.
- `tools/isitsolved_watch.py query "online specialization"`: `6` unrelated `report` hits.
- `Crossref` (`10.46298/dmtcs.359`): `is-referenced-by-count: 0`, `update-to: None`.
- `OCv2` (`doi:10.46298/dmtcs.359`): `0` citations.
- `S2` (`DOI:10.46298/dmtcs.359`): `citationCount: 2` (both unrelated 2026 neuromorphic papers).
- `HAL` (`"online specialization"`): `1` hit (`hal-00961104v1`, the paper itself).
- `arXiv` (`all:"online specialization"`): `4` unrelated hits (`2501.11366v1`, `1907.07207v1`, `1603.08973v3`, `1603.06996v3`); `all:"capital investment" AND all:"partial order"`: `0` hits.
- `GitHub` (`"online specialization" dmtcs`): `0` repos.
- Web search (`"online specialization problem"` / `"online set cover"` `"processing cost"`): no resolution of Hong (2006) general-poset competitive ratio found.
- **Gate 2 residuals noted:** `OpenAlex` returned `HTTP 429`; `Zenodo` timed out.

## Artifacts & Verification

- [PROOF.md](PROOF.md) — `359` lines, SHA-256 `30cdb3c921b6732d8419fd17b45cef0b8aee80f5d8f78e19eb0983aba716a7ac`
- [verify.py](verify.py) — `881` lines, SHA-256 `05a8d4aa5463dfc4ff50f943f314dbbeb249759cfefc70001bcecaa923e64e10`

Command: `.venv/bin/python -B -W error -u targets/hong-dmtcs359-online-specialization-poset/verify.py` (pure exact `Fraction` arithmetic, zero floats, exit `0`, zero warnings):

```text
AST_SELF_AUDIT=PASS nodes=8174 imports=['ast', 'fractions']
THM1_GPOSA=PASS cases=3 max_phi_hi=(503/1000,504/1000,504/1000) phases=(3,2,2)
THM2_REDUCTION=PASS n=9 modes=3
ESA4_CHECKS=PASS runs=2460
THM3_TMLSA=PASS fixed=6 rand_trees=25 max_rand_ratio_le=1506/1000
ALL_CHECKS_PASSED
```
