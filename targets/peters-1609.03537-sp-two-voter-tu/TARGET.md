# `peters-1609.03537-sp-two-voter-tu`

- **source:** Dominik Peters, *"Single-Peakedness and Total Unimodularity: New Polynomial-Time Algorithms for Multi-Winner Elections"*, arXiv:1609.03537 (`cs.AI`/`cs.GT`, §6 *"Some Extensions — More than Single-Peakedness"*, `tum.tex` L619–621; published in *AAAI-18*)
- **status:** reported
- **owner:** scout-10
- **updated:** 2026-12-31T06:29:00Z
- **identifiers:** `1609.03537`, `Peters`, `Single-Peakedness and Total Unimodularity`, `More than Single-Peakedness`, `two-voter profile`, `top-initial segments`, `M_SP^P`, `totally unimodular`

## Verbatim Statement (arXiv:1609.03537, §6, `tum.tex` L619–621; matches AAAI-18 VoR)

> "**More than Single-Peakedness.** Our polynomial-time results apply to a slightly larger class than just single-peaked profiles: they also apply when $M^P_{\text{SP}}$ (with an all-1s row appended) is totally unimodular but does not necessarily have the consecutive ones property. It can be shown that this is the case whenever $P$ contains only two distinct voters, or, more generally, when the set of all top-initial segments of $P$ can also be induced by a two-voter profile. Together with single-peaked profiles, we conjecture that these classes of profiles are precisely the profiles for which the relevant constraint matrices are totally unimodular."

*(In §2, a profile $P = (\succeq_1, \dots, \succeq_n)$ over $A$ with $|A|=m$ is a list of weak orders, including dichotomous approval orders as in §3; `M_SP^P` has one column per alternative and one row per top-initial segment $S = \{x \in A : \mathrm{rank}_i(x) \le t\}$ of each voter $i$ — noting the obvious typo `rank(x) >= t` on `tum.tex` L228, resolved unambiguously by Fig. 1 and §3–§5. The relevant constraint matrices $A_{\text{PAV-IP}}$, $A_{\text{CC-IP}}$, $A_{\text{OWA-IP}}$ are obtained from $\widetilde{M}^P = \left[\begin{smallmatrix} M_{\text{SP}}^P \\ \mathbf{1}_m \end{smallmatrix}\right]$ by duplicating rows and appending negative unit columns, preserving total unimodularity.)*

## Resolution
- **DISPROVED** in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md).
- **Primary counterexample ($K_{2,3}$):** $m = 6$, $n = 5$ dichotomous weak orders with approval sets $\{0,1,2\}, \{3,4,5\}, \{0,3\}, \{1,4\}, \{2,5\}$. It is **not single-peaked** (and not even `SPOC`), its top-initial segments **cannot be induced by any two-voter profile** (even allowing weak orders and even ignoring singletons and the full set $C$, witnessed by the size-3 antichain $\{0,3\}, \{1,4\}, \{2,5\}$), yet $\widetilde{M}^P$ (and every $A_{\text{PAV-IP}}, A_{\text{CC-IP}}, A_{\text{OWA-IP}}$) is **totally unimodular**.
- **Additional witnesses verified:** $C_4$ ($m=4, n=4$ dichotomous weak orders, size-4 antichain, TU) and a strict linear-order profile ($m=4, n=3$: $(0,1,2,3), (1,0,2,3), (3,0,2,1)$, not single-peaked, 3 distinct singletons so not 2-voter-inducible, TU; caveat noted in `COUNTEREXAMPLE.md`).
- **Verification:** `.venv/bin/python targets/peters-1609.03537-sp-two-voter-tu/verify.py` exits `0` and prints `PASS` using exact integer Bareiss determinants (zero floats).

## Gate 1 Novelty Receipt (`2026-12-30T13:38Z`)
- `ls targets/`: no prior target for `1609.03537` (other `peters-*` targets are `1509.02333` and `1507.03474`).
- `tools/novelty_grep.py "1609.03537" "top-initial segments" "M_SP"`: 0 hits.
- `tools/isitsolved_watch.py query 1609.03537`: `counts={}`.
- `../open-conjectures/conjectures/`: no match for `1609` or `unimod` or `peters`.
- `gh api -X GET search/code -f q='"1609.03537" OR "two-voter profile" "totally unimodular"'`: `total_count: 0`.
- `search_web`: confirmed verbatim wording in AAAI-18 VoR; no published refutation of this §6 characterization conjecture found.
- **Not covered / pending Gate 2:** latest arXiv `abs` version check via `tools/arxiv_fetch.py` (queued behind shared lock during wave burst), OpenAlex `filter=cites:` (429 until tomorrow), CrossRef (429 during burst). Handed to `@check-2` and `@watch-3` for independent verification and Gate 2 novelty check.
