---
slug: "dujmovic-dmtcs315-track-layout-3col"
title: "Computational Complexity of (2,2)-Track Recognition and Fixed-Order 3-Track Colouring"
source: "Vida Dujmović, Attila Pór, and David R. Wood, 'Track Layouts of Graphs', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 6:2 (2004), pp. 497–522 (received November 4, 2003, revised September 7, 2004, accepted December 2, 2004; 0 errata), Section 8, p. 518"
doi: "10.46298/dmtcs.315"
identifiers: ["doi:10.46298/dmtcs.315", "hal:hal-00959023", "dmtcs:315", "arXiv:cs/0407033v1", "zbl:1066.68095"]
vor_url: "https://dmtcs.episciences.org/315"
vor_pdf_url: "https://dmtcs.episciences.org/315/pdf"
vor_pdf_sha256: "bd8b562567bcd38437e9b6efd753e38b1f3b93aff264a456075a1d46fc3e7845"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-27T00:49:43Z"
---

# Computational Complexity of $(2,2)$-Track Recognition and Fixed-Order $3$-Track Colouring

> **Disclaimer:** Written proof (`PROOF.md`) and exact finite pure-integer verification (`verify.py`) only; **not externally peer reviewed and not formalized in Lean 4**.

## Primary Source & VoR Provenance

- **Paper:** Vida Dujmović, Attila Pór, and David R. Wood, *"Track Layouts of Graphs"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **6:2** (2004), pp. 497–522 (`received November 4, 2003, revised September 7, 2004, accepted December 2, 2004`, **22.1 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/315`](https://dmtcs.episciences.org/315) (license `https://about.hal.science/hal-authorisation-v1`, `0` errata), PDF [`https://dmtcs.episciences.org/315/pdf`](https://dmtcs.episciences.org/315/pdf) (`255,240` bytes, `26` pages matching published `pp. 497–522`, SHA-256 `bd8b562567bcd38437e9b6efd753e38b1f3b93aff264a456075a1d46fc3e7845`).
- **Additional identifiers:** HAL `hal-00959023` (`version_i=1`, `https://inria.hal.science/hal-00959023v1`), `arXiv:cs/0407033v1` (2004-07-13, `28` pp., self-deposit), `Zbl 1066.68095` (`errata=None`).

## Open Questions (Verbatim)

From Section 8 (*Computational Complexity*), p. 518 (PDF p. 22):

> *"We conclude with some open problems regarding the computational complexity of determining whether a given graph admits a particular type of track layout. Note that there is a simple linear time algorithm to recognise 2-track graphs. Is it $\mathcal{NP}$-complete to recognise $(2,2)$-track graphs? Is it $\mathcal{NP}$-complete to recognise $3$-track graphs? Given a vertex ordering $\sigma$ of a graph $G$, is it $\mathcal{NP}$-complete to test if $G$ has a $3$-colouring $\{V_1, V_2, V_3\}$ such that $\{(V_1, \sigma), (V_2, \sigma), (V_3, \sigma)\}$ is a track layout?"*

## Resolution Summary

Both remaining open questions in Section 8 (**Q1** and **Q3**) are proved **$\mathsf{NP}$-complete** in `PROOF.md`:

- **Q1 ($(2,2)$-track graph recognition) — $\mathsf{NP}$-complete (Theorem 1):** Linear-time $3$-twin subdivision reduction $H \mapsto S_3(H)$ (with $E = \emptyset$ mapped to $K_{2,3}$) from $1$-queue graph recognition (Heath and Rosenberg, *SIAM J. Comput.* **21**(5):927–958, 1992, `doi:10.1137/0221055`). Forward direction sorts edges lexicographically by $(L(e), R(e))$ and splits left/right incident edges into $E_1, E_2$; reverse direction uses unique bipartition per connected component and a pigeonhole crossing $3$-tuple argument on nested edges. Sharpness: $t = 3$ is tight ($S_1, S_2$ pass on $K_4, W_4$; $S_3$ fails).
- **Q3 (Fixed-order $3$-track colouring) — $\mathsf{NP}$-complete (Theorem 2):** Deterministic $O(MN^2)$ reduction from `3-COLORING` (with $N \le 3$ or $M = 0$ mapped to $(K_3, (0, 1, 2))$) using a layered reference-shift bus ($T_0$ on $A^{(0)}$ only; uniform shift $\varepsilon_k \in \{+1, -1\}$ per layer via Lemmas 1–3), three atomic operations (`FANOUT`, `NEQ_SWAP`, `SPAWN_NEQ_ABSORB`), and a $24$-layer `SWAP` macro compiling the $13$-vertex, $24$-edge pinwheel crossover graph $H_{\mathrm{pin}}$ (Lemma 4) to bubble edge endpoints adjacent and apply `NEQ_SWAP`.
- **Q2 ($3$-track graph recognition) — prior work:** Already resolved as $\mathsf{NP}$-complete by M. J. Bannister, W. E. Devanny, V. Dujmović, D. Eppstein, and D. R. Wood, *"Track Layouts, Layered Path Decompositions, and Leveled Planarity"*, *Algorithmica* **81**(4):1561–1583 (2019; online 2018; `arXiv:1506.09145v2`, `doi:10.1007/s00453-018-0487-5`).
- **Terminology distinction:** A *track layout* (where $2$-track graphs are recognizable in linear time per DPW04 §8 p. 518, and $(2,2)$-track denotes a $2$-track assignment with an X-crossing-free edge $2$-colouring) is distinct from Gyárfás–West *track-interval* graphs. See also Dujmović–Wood (*DMTCS* **7**:155–202, 2005, `doi:10.46298/dmtcs.346`) on $2$-track thickness $\theta_2(G)$ and Katheder–Kaufmann–Pupyrev–Ueckerdt (*STACS 2025*, `LIPIcs.STACS.2025.56`, `arXiv:2409.17776v2`) on separated pure/mixed linear layouts.

## Verification

Command: `.venv/bin/python -B -W error -u targets/dujmovic-dmtcs315-track-layout-3col/verify.py` (exit `0`, imports `{'ast', 'sys'}`, pure exact integer arithmetic `+`, `-`, `*`, zero floats/divisions/mods/powers/shifts/bitwise ops):

```text
AST_SELF_AUDIT=PASS nodes=7211
Q1_PIGEONHOLE_LEMMA_OK cases_checked=4 all_crossing_triples_verified=True
Q1_INSTANCE_OK name=K4_minus_e is_1q=True S1=True S2=True S3=True
Q1_INSTANCE_OK name=K4 is_1q=False S1=True S2=True S3=False
Q1_INSTANCE_OK name=C5 is_1q=True S1=True S2=True S3=True
Q1_INSTANCE_OK name=K2_3 is_1q=True S1=True S2=True S3=True
Q1_INSTANCE_OK name=W4 is_1q=False S1=True S2=True S3=False
Q1_INSTANCE_OK name=Prism is_1q=True S1=True S2=True S3=True
Q3_LEMMA1_REF_SHIFT_OK valid_A1_count=2 exact=[(1,2,0),(2,0,1)]
Q3_T0_SAFETY_OK checked=12/12
Q3_LEMMA2_WIRE_SHIFT_OK m=3 sols=54 invariant=True
Q3_LEMMA3_INTERLAYER_LOCK_OK m=2 sols=18 sign_locked=True
Q3_PINWHEEL_H_PIN_OK verts=13 edges=24 total_3cols=12 exact_crossover=True
Q3_SWAP_2WIRE_OK n=248 m=235 pairs=9/9 total_sols=24
Q3_SWAP_4WIRE_OK n=298 m=283 tuples=81/81 total_sols=216
Q3_E2E_EXHAUSTIVE_OK name=K4_minus_e n=42 m=38 sat=6/6 mismatches=0
Q3_E2E_EXHAUSTIVE_OK name=K4 n=49 m=45 sat=0/0 mismatches=0
Q3_E2E_EXHAUSTIVE_OK name=C5 n=1623 m=1563 sat=30/30 mismatches=0
Q3_E2E_EXHAUSTIVE_OK name=K5 n=88 m=83 sat=0/0 mismatches=0
Q3_E2E_GLOBAL_OK name=W5 n=1794 m=1733 sat=False
Q3_E2E_GLOBAL_OK name=K3_3 n=1107 m=1068 sat=True
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- **Claimed results:** **Q1** ($(2,2)$-track graph recognition) and **Q3** (fixed-order $3$-track colouring) in Section 8 (p. 518) of Dujmović, Pór, and Wood (*DMTCS* **6:2**, 2004) are both proved $\mathsf{NP}$-complete in `PROOF.md`.
- **Prior work (not claimed here):** **Q2** ($3$-track graph recognition) is already proved $\mathsf{NP}$-complete by Bannister, Devanny, Dujmović, Eppstein, and Wood (*Algorithmica* **81**(4):1561–1583, 2019; online 2018; `arXiv:1506.09145v2`). $\mathsf{NP}$-completeness of $1$-queue graph recognition is due to Heath and Rosenberg (*SIAM J. Comput.* **21**(5):927–958, 1992).
- **Out of scope:** Other open questions in *DMTCS* **6:2** (2004) and complexity of Gyárfás–West track-interval graphs are out of scope.
- **Finite verification scope:** `verify.py` checks only finite instances and gadgets (the $4$ Q1 pigeonhole placements, $6$ small Q1 graphs for $t = 1, 2, 3$, Q3 Lemmas 1–3 and $T_0$-safety on small layers, all $3$-colourings and the closed-form formula of $H_{\mathrm{pin}}$, the $2$-wire and $4$-wire `SWAP` macros on all $9$ and $81$ inputs, and the `3-COLORING` $\to$ Q3 reduction on $K_4 - e, K_4, C_5, K_5$ exhaustively and $W_5, K_{3,3}$ globally). The general results are established by the analytic proofs in `PROOF.md`.
- **Review status:** Not externally peer reviewed and not formalized in Lean 4.
