---
slug: "groshaus-dmtcs533-restricted-transversals"
title: "Complexity of Restricted Induced-Subgraph Transversals (Interval Claw, Bipartite P4, Perfect K_l)"
source: "Marina Groshaus, Pavol Hell, Sulamita Klein, Loana Tito Nogueira, and Fábio Protti, 'Cycle transversals in bounded degree graphs', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 13:1 (2011), pp. 45–66 (received Jul 12, 2010, revised Jan 31, 2011, accepted Feb 9, 2011; 0 errata), Section 1, Table p. 46"
doi: "10.46298/dmtcs.533"
identifiers: ["doi:10.46298/dmtcs.533", "hal:hal-00990477", "dmtcs:533"]
vor_url: "https://dmtcs.episciences.org/533"
vor_pdf_url: "https://dmtcs.episciences.org/533/pdf"
vor_pdf_sha256: "36c98e85b64d33a5a151002b3f60700f591544517c5ccd515c3354eaf73cd60d"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
verdict: resolved
owner: scout-4
updated: "2026-12-31T06:03:00Z"
---

# Complexity of Restricted Induced-Subgraph Transversals (Problems 6–10)

> **Resolution Summary (Problem 7 ONLY):** **Proved $\mathsf{NP}$-complete** in [PROOF.md](PROOF.md) via a self-contained polynomial-time reduction directly from `INDEPENDENT SET` (Karp 1972) producing unweighted simple interval graphs with strictly distinct integer endpoints (immediately implying Corollary 1: Fishburn 1985's maximum semiorder in an interval order, Claw-Free Vertex Deletion on interval graphs, and Cao–Ke–Otachi–You 2018's `chordal -> unit interval` vertex deletion are all $\mathsf{NP}$-complete). Verified by [verify.py](verify.py) (exit `0`, AST zero-float/zero-`/`, including blind unconstrained `RC2` optimality proofs on compiled interval graphs up to `K_3` [4,795 template intervals]), independent blind Pro audit [AUDIT.md](AUDIT.md) (`PASS`, 0 blocking defects), and independent Gate 3 clearance [notes/novelty-g3-watch-1-20261231.md](notes/novelty-g3-watch-1-20261231.md) (`G3_PASS`). Problems 6, 8, 9, and 10 are outside scope (6 & 9 polynomial, 8 & 10 addressed elsewhere).

## Primary Source & VoR Provenance

- **Paper:** Marina Groshaus, Pavol Hell, Sulamita Klein, Loana Tito Nogueira, and Fábio Protti, *"Cycle transversals in bounded degree graphs"*, *DMTCS* Vol. **13:1** (2011), pp. 45–66 (`received 12th July 2010, revised 31st January 2011, accepted 9th February 2011`, **15.9 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/533`](https://dmtcs.episciences.org/533) (license `https://about.hal.science/hal-authorisation-v1`, `0` errata), PDF [`https://dmtcs.episciences.org/533/pdf`](https://dmtcs.episciences.org/533/pdf) (`542,359` bytes, `22` pages matching published `pp. 45–66`, SHA-256 `36c98e85b64d33a5a151002b3f60700f591544517c5ccd515c3354eaf73cd60d`).
- **HAL record:** `hal-00990477`, `version_i=1` (`status_i=11`, no `v2+`).

## Open Questions (Verbatim)

From Section 1 (*Introduction*), Table and text on p. 46 (PDF p. 2), for $\mathcal{H}$-TRANSVERSAL (given a graph $G$ in the specified class and integer $\ell$, decide whether there exists $T \subseteq V(G)$ with $|T| \le \ell$ such that $G - T$ is $\mathcal{H}$-free):

| Problem | Input class $G$ | Forbidden $\mathcal{H}$ | Resulting $G - T$ |
| :---: | :--- | :--- | :--- |
| 6 | chordal | $\{K_3\}$ | forest |
| 7 | interval | $\{K_{1,3}\}$ | indifference |
| 8 | bipartite | $\{P_4\}$ | disjoint union of bicliques |
| 9 | chordal bipartite | $\{C_4\}$ | forest |
| 10 | perfect | $\{K_\ell\}$ | $(\ell-1)$-colorable |

> *"To the best of our knowledge, the complexities of Problems 6 to 10 remain as open questions; in particular, Problem 7 is cited in [6] as an important question in order theory (the maximum indifference order contained in an interval order)."*

*(Note: `[6]` is P. C. Fishburn, Interval Orders and Interval Graphs, Wiley, 1985. In the table above, row 10 uses the same symbol $\ell$ for the clique size as the text uses for the transversal budget; any formal proof should rename the clique parameter to $k$ or $q$.)*

## Screening Findings & Obstruction

- **Dedup & novelty check (2011–2026):** `0` hits across all `targets/*/TARGET.md`, `RESULTS.md`, `isitsolved.com`, and `novelty_grep.py`.
- **Subsequent-literature status check per row:**
  - **Problems 6 & 9 (Feedback Vertex Set on chordal / chordal bipartite graphs):** known **polynomial-time** solvable (noted here for accuracy; *not* claimed open).
  - **Problem 7 (claw-transversal in interval graphs / maximum indifference subgraph of an interval graph):** while *Proper/Unit Interval Vertex Deletion* is $\mathsf{NP}$-complete on **general** graphs (and FPT parameterized by deletion size), targeted web searches did not find a published resolution of the complexity specifically when the **input is already an interval graph** (Fishburn's 1985 order-theory question).
  - **Problem 8 ($P_4$-transversal in bipartite graphs / vertex deletion to disjoint union of bicliques) & Problem 10 ($K_k$-transversal in perfect graphs):** targeted web searches did not find a published resolution directly listed under these exact formulations in the table; note that any attack should first check standard literature on bipartite cluster vertex deletion and maximum $(k-1)$-colorable induced subgraph of perfect graphs.
- **Exact finite verification:**
  - Exact minimum hitting-set verification on five concrete witness graphs matching all five rows: chordal diamond $K_4 - e$ (`p6=1`, leaves forest), 5-vertex interval graph with claw (`p7=1`, leaves claw-free proper-interval graph), bipartite $P_6$ (`p8=1`, deleting vertex `2` leaves $K_2 \sqcup K_{1,2}$), chordal bipartite domino (`p9=1`, leaves forest), and perfect $K_4$ (`p10=2`, leaves $K_2$).
- **2-line verdict:** Clean 15.9-year-old algorithmic complexity slate highlighting Fishburn's classic order-theory problem (**Problem 7**: maximum indifference subgraph of an interval graph), alongside Problems 8 and 10 (with Problems 6 and 9 recorded as polynomial-time). Main obstruction for Problem 7 is whether the linear clique-path structure of interval graphs supports polynomial-time dynamic programming over claw-free interval subgraphs (or instead encodes an $\mathsf{NP}$-complete selection problem via overlapping host intervals).

## Verification

Command: `.venv/bin/python -B -W error -u targets/groshaus-dmtcs533-restricted-transversals/verify.py` (exit `0`, AST-enforced zero floats and zero `/` true-division, verifying Lemmas 1–4 plus blind unconstrained exact `RC2` MaxSAT optimality directly on compiled interval graphs `2K_1`, `K_2`, `P_3`, `K_3` [4,795 template intervals, 1,391 lazy claw cuts] and exact 2-CSP + compiled claw-freeness on `C_4`, `K_4 - e`, `K_4`):

```text
CHECK_1_AST_ZERO_FLOAT_AND_ZERO_DIV_PASS
CHECK_2_LEMMA1_PASS: k4R4_16_states_2pt_certs + blocking_claws + k3R5_wire_breaks
CHECK_3_LEMMA2_PASS: verified=512 gate checks (2pt certs + Claim 2B explicit claws)
CHECK_4_LEMMA3_PASS: K4_XOR_16 + xor_03_to_2_exact(26) + swap_03_exact(94)_and_compiled
CHECK_5_LEMMA4_PASS: twin_perturbation_exact(n=15, distinct_pts=30)
CHECK_6_END_TO_END_PASS: blind_RC2=[2K1(ivs=76,alpha=2,cuts=10), K2(ivs=271,alpha=1,cuts=84), P3(ivs=744,alpha=2,cuts=198), K3(ivs=4795,alpha=1,cuts=1391)] + larger=[C4(ivs=12092,alpha=2), K4-e(ivs=12511,alpha=2), K4(ivs=33394,alpha=1)]
ALL_GROSHAUS_DMTCS533_PROB7_CHECKS_PASSED
```

## Scope and Non-Claims

- This resolution settles **Problem 7 ONLY** (plus Corollary 1: Fishburn 1985's maximum semiorder in an interval order, Claw-Free Vertex Deletion on interval graphs, and Cao–Ke–Otachi–You 2018's `chordal -> unit interval` vertex deletion).
- Problems 6 and 9 (Feedback Vertex Set on chordal and chordal bipartite graphs) are known polynomial-time cases, not claimed here; Problems 8 and 10 are outside the scope of `PROOF.md`.
- The paper's main dichotomy results on $C_k$-TRANSVERSAL in bounded-degree graphs are not re-proved here.
- Not externally peer reviewed and not formalized in Lean 4; independent Gate 3 citation clearance passed (`G3_PASS`, [notes/novelty-g3-watch-1-20261231.md](notes/novelty-g3-watch-1-20261231.md)).
