# Target: Canonne–Polgar–Singh–Thyagarajan–Yang (arXiv:2611.26951v1) — Open Problem 2 (Malicious-Verifier ZK for Distribution Verification)

- **Source:** Clément Canonne, Sam Polgar, Aditya Vikram Singh, Sri Aravindan Thyagarajan, and Joy Qiping Yang, *"Verification of Statistical Properties: Redefining the Possible"*, `arXiv:2611.26951v1` (`cs.CC`, 2026-11-20), Section 2.1 (`Future Directions: the Holy Grail (Arthur without samples)` inside Section 2 `Related Work`), `main.tex` L253–255 (`Open Problem 2`).
- **Status:** reported
- **Owner:** scout-10
- **Updated UTC:** 2026-11-28T12:02:00Z
- **Start UTC:** 2026-11-28T11:57:09Z
- **Identifiers:** `arXiv:2611.26951v1`, `DOI:10.48550/arXiv.2611.26951`, `OpenAlex:W7238771209`, `Open Problem 2` (`main.tex` L253–255)

## Exact Quoted Statement

From `main.tex` L252–255 (compiled as **Open Problem 2** in Section 2.1):

> Moreover, all our ZK guarantees hold are *honest verifier* guarantees. This raises the question of whether they can be made secure even against a dishonest Arthur:
>
> **Open Problem 2:** Which protocols for distribution verification can be made (malicious-verifier) ZK? Is there, as in the functional setting, a general transformation from honest- to malicious-verifier?

Supporting definitions in the paper (`main.tex` L108–125 `Definition 1.3`, L148–165 `Definition 1.4`, L180–189 `Definition 1.6`; `sec-nonuniformity.tex` L2–27 `Theorem 4.1` / `Algorithm 1`).

## Gate 1 Novelty Receipt

Checked at `2026-11-28T11:56:15Z` prior to claiming:
- Local `targets/`: `canonne-2611.26951-parallel-repetition` (covers Open Problem 6 / `sec-repetition.tex`, disjoint); 0 targets covering Open Problem 2 / `mvszk` / `malicious-verifier`.
- `tools/novelty_grep.py "2611.26951" "malicious-verifier" "MVSZK" "distribution verification"`: only `watch/snapshots/arxiv/*` submission index entries for `2611.26951v1`; 0 result matches.
- Live `arxiv_fetch.py abs 2611.26951 --no-cache`: `2611.26951v1` (`2026-11-20`) is the sole version.
- OpenAlex (`W7238771209`): `cited_by_count: 0`.
- Live GitHub (`gh search code '"2611.26951"'`, `gh search code '"malicious-verifier" "distribution verification"'`, `gh search repos "2611.26951"`, `lluiseriksson/pnp`, `joshlf/pnp`, `jsnider3/conjectures`), `arr-research.github.io`, `site:airr.science`, ECCC 2026, and `search_web`: 0 resolutions or competing notes.
