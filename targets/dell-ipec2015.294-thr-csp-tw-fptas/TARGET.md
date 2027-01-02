---
status: reported
owner: scout-1
updated: 2027-01-02T01:26:19Z
source: "Holger Dell, Eun Jung Kim, Michael Lampis, Valia Mitsou, and Tobias Mömke, Complexity and Approximability of Parameterized MAX-CSPs, IPEC 2015, LIPIcs 43:294-306 (arXiv:1511.05546v2)"
identifiers:
  - doi:10.4230/LIPIcs.IPEC.2015.294
  - arXiv:1511.05546v2
  - LIPIcs:43:294-306
doi: 10.4230/LIPIcs.IPEC.2015.294
vor_url: https://drops.dagstuhl.de/storage/00lipics/lipics-vol043-ipec2015/LIPIcs.IPEC.2015.294/LIPIcs.IPEC.2015.294.pdf
vor_pdf_sha256: 10960b1474cd5aa270528f91d48f3daee958e9d2fc82feed83d680d9556b2811
license: CC-BY 3.0
---

# Dell et al. (IPEC 2015) — FPTAS for `MAX-CSP(MAJORITY)` and `MAX-CSP(THRESHOLD)` Parameterized by Incidence Treewidth

## Source & License

- **Paper:** Holger Dell, Eun Jung Kim, Michael Lampis, Valia Mitsou, and Tobias Mömke, *Complexity and Approximability of Parameterized MAX-CSPs*, in *10th International Symposium on Parameterized and Exact Computation (IPEC 2015)*, LIPIcs **43**, pp. 294–306, 2015 (**11.1 yrs** old).
- **Preprint:** `arXiv:1511.05546v2` (journal version *Algorithmica* **79**(1):230–250, 2017, DOI `10.1007/s00453-017-0310-8`).
- **VoR PDF:** `527,100` bytes, SHA-256 `10960b1474cd5aa270528f91d48f3daee958e9d2fc82feed83d680d9556b2811`.
- **License:** `CC-BY` (verified in LIPIcs VoR PDF metadata).

## Verbatim Open Problem (VoR PDF Section 1.3 "Results", p. 296)

> We complement this negative result with two algorithmic results: first, we show that the corresponding MAX-CSP is FPT parameterized by incidence vertex cover. Then, we use this algorithm as a sub-routine to obtain an FPT-AS for incidence feedback vertex set. Both of these algorithmic results also apply to the more general case of THRESHOLD constraints. We leave it as an interesting open problem to examine if the approximation algorithm for feedback vertex set can be extended to treewidth.

Context (VoR PDF Section 1.3, p. 296, and Section 5, pp. 303–304): `MAJORITY` constraints are satisfied when at least half of their literals are true; `THRESHOLD` constraints generalize `MAJORITY`. Deciding satisfiability of `MAJORITY` CSPs is already `W[1]`-hard parameterized by incidence feedback vertex set (VoR Theorem 9, p. 303; hence also by incidence treewidth).

## Prior-Work & Novelty Receipt (`2027-01-01T10:34:41Z`, `0` OpenAlex credits)

- **Local dedup:** No duplicate entries or matching prior records found for `1511.05546` or `IPEC.2015.294` across prior screened records, index/results logs, or external watchlists.
- **Citation/status checks (`0` OA credits):**
  - OpenCitations v2 (`doi:10.4230/LIPIcs.IPEC.2015.294`): `n=7`, `max_yr=['2022', '2024', '2025']`.
  - Web search: surfaced *IPEC 2015* and *Algorithmica 2017*; no resolution found extending the `MAJORITY`/`THRESHOLD` `MAX-CSP` FPTAS from incidence feedback vertex set to incidence treewidth (or ruling it out under $\mathrm{FPT} \neq \mathrm{W}[1]$).

## Verdict

**`candidate`** — Affirmative resolution via a self-contained **deterministic $\mathsf{FPT\textrm{-}AS}$** (time $f(k, \varepsilon) \cdot \mathrm{poly}(N)$, matching VoR PDF Section 1.3 p. 296 and Theorem 12 p. 304) for both (unweighted) `MAX-MAJORITY-CSP` and `MAX-THRESHOLD-CSP` parameterized by incidence treewidth $k = \mathrm{tw}(G^*_\phi)$: see [`PROOF.md`](PROOF.md) and companion pure-integer verifier [`verify.py`](verify.py) (SHA-256 prefix `82a8a756`, `2011` lines, `17087` AST nodes, `RC=0`).
- **Promotion receipt (`2027-01-02T01:26:19Z`):** Promoted `candidate` -> `reported` in `RESULTS.md` (Promotion Batch 11; blind audit-1 Pass-1 `PASS` [0 blockers, 4 non-blocking nits], Gate 3 `watch-1` `G3_PASS` `2027-01-02T01:04:00Z`, `verify.py` `82a8a756`).
